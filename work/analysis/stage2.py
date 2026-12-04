"""Chặng 2 · tính metric, 5 ngã rẽ, phiếu kiểm tay, số liệu cho dashboard.

Chạy từ thư mục gốc repo:
    python work/analysis/stage2.py

Chỉ đọc data/ (không sửa). Ghi kết quả đã tổng hợp vào work/analysis/out/.
Không ghi chữ của người học ra file nào.
"""
from __future__ import annotations

import json
import random
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
OUT = ROOT / "work" / "analysis" / "out"
OUT.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------- luật chung
INTERNAL_A = {"dev", "labcoach-k3"}                      # N1 phương án chọn
INTERNAL_B = INTERNAL_A | {"(không ghi)"}                 # N1 phương án bỏ
WIN_START = pd.Timestamp("2026-10-07")                    # mọi file 02,04,05,06 đều đang ghi
WIN_END = pd.Timestamp("2026-12-01")                      # hết ngày 30/11
NB_LAUNCH = pd.Timestamp("2026-11-17")
DONE = 0.90                                               # ngưỡng "xem hết"
ACT_VIDEO = 0.50                                          # ngưỡng activation
BUTTON_PREFIX = "giải thích giúp mình đoạn này trong bài giảng"
BUTTON_WRONG = "Vì sao mình chọn sai câu này"

R: dict = {}  # mọi con số, ghi ra results.json


def rd(name: str) -> pd.DataFrame:
    return pd.read_csv(DATA / name, encoding="utf-8-sig")


def pct(a, b):
    return round(100 * a / b, 1) if b else None


# ---------------------------------------------------------------- đọc data
L = rd("01_learners.csv")
S = rd("02_app_sessions.csv")
VD = rd("03_videos.csv")
V = rd("04_video_events.csv")
C = rd("05_tutor_chat.csv")
NB = rd("07_notebook_entries.csv")
NE = rd("08_notebook_events.csv")

for df, col in [(S, "thoi_diem_vn"), (V, "thoi_diem_vn"), (C, "thoi_diem_vn"), (NE, "thoi_diem_vn")]:
    df["t"] = pd.to_datetime(df[col])
NB["t"] = pd.to_datetime(NB["tao_luc_vn"])
grp = L.set_index("ma_hv")["nhom_lop"]
for df in (S, V, C, NB, NE):
    df["nhom_lop"] = df["ma_hv"].map(grp)

DUR = VD.set_index("video")["do_dai_giay"]

# tin bấm nút
msg = C["cau_hoc_vien_viet"].fillna("")
C["bam_nut"] = msg.str.startswith(BUTTON_PREFIX) | msg.str.contains(BUTTON_WRONG, regex=False)
R["chat_total"] = len(C)
R["chat_button"] = int(C["bam_nut"].sum())
R["chat_button_pct"] = pct(C["bam_nut"].sum(), len(C))
R["chat_button_explain"] = int(msg.str.startswith(BUTTON_PREFIX).sum())
R["chat_button_wrong"] = int(msg.str.contains(BUTTON_WRONG, regex=False).sum())


# ---------------------------------------------------------------- đoạn xem
def parse(s, dur):
    if not isinstance(s, str) or not s.strip():
        return []
    out = []
    for part in s.split(";"):
        part = part.strip()
        if "-" not in part:
            continue
        a, b = part.split("-", 1)
        try:
            a, b = float(a), float(b)
        except ValueError:
            continue
        if not np.isnan(dur):
            a, b = max(0.0, a), min(dur, b)
        if b > a:
            out.append((a, b))
    return out


def union_len(iv):
    if not iv:
        return 0.0
    iv = sorted(iv)
    tot, (ca, cb) = 0.0, iv[0]
    for a, b in iv[1:]:
        if a <= cb:
            cb = max(cb, b)
        else:
            tot += cb - ca
            ca, cb = a, b
    return tot + cb - ca


def merge(iv):
    if not iv:
        return []
    iv = sorted(iv)
    out = [list(iv[0])]
    for a, b in iv[1:]:
        if a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return [tuple(x) for x in out]


V = V.sort_values(["ma_hv", "video", "t"]).reset_index(drop=True)
V["dur"] = V["video"].map(DUR)
V["seg"] = [parse(s, d) for s, d in zip(V["cac_doan_da_xem"], V["dur"])]
V["open_idx"] = V.groupby(["ma_hv", "video"])["su_kien"].transform(lambda s: (s == "video_opened").cumsum())
V["learn"] = V["seg"].map(bool)  # flush có đoạn mới = thật sự có phát


def pair_table(Vsub: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for (hv, vid), g in Vsub.groupby(["ma_hv", "video"], sort=False):
        dur = g["dur"].iat[0]
        segs, cur = [], []
        t50 = t90 = pd.NaT
        for t, sg in zip(g["t"], g["seg"]):
            if not sg:
                continue
            segs.extend(sg)
            cur = merge(cur + sg)
            if not np.isnan(dur):
                cov = sum(b - a for a, b in cur) / dur
                if pd.isna(t50) and cov >= ACT_VIDEO:
                    t50 = t
                if pd.isna(t90) and cov >= DONE:
                    t90 = t
        raw = sum(b - a for a, b in segs)
        uni = union_len(segs)
        rows.append(dict(
            ma_hv=hv, video=vid, dur=dur, n_open=int((g["su_kien"] == "video_opened").sum()),
            ended=bool((g["su_kien"] == "video_ended").any()),
            n_seek=int((g["su_kien"] == "video_seeked").sum()),
            seek_to_end=bool(((g["su_kien"] == "video_seeked") & (g["tua_den_giay"] >= 0.9 * dur)).any()) if not np.isnan(dur) else False,
            raw=raw, uni=uni,
            cover=uni / dur if dur and not np.isnan(dur) else np.nan,
            raw_cov=raw / dur if dur and not np.isnan(dur) else np.nan,
            t_first=g["t"].min(), t50=t50, t90=t90,
            segs=merge(segs),
        ))
    return pd.DataFrame(rows)


# ================================================================ N1 lọc tài khoản
def active_ids(excl, start=WIN_START, end=WIN_END, learning_only=True):
    """N2 phương án chọn: có dấu vết học tập (đoạn video có phát, tin chat, ý trong sổ) trong cửa sổ."""
    ids = set()
    vv = V[(V.t >= start) & (V.t < end)]
    ids |= set(vv[vv["learn"]].ma_hv) if learning_only else set(vv.ma_hv)
    ids |= set(C[(C.t >= start) & (C.t < end)].ma_hv)
    ids |= set(NB[(NB.t >= start) & (NB.t < end)].ma_hv)
    if not learning_only:
        ids |= set(S[(S.t >= start) & (S.t < end)].ma_hv)
        ids |= set(NE[(NE.t >= start) & (NE.t < end)].ma_hv)
    return {i for i in ids if grp.get(i) not in excl}


R["accounts_total"] = len(L)
R["groups"] = L["nhom_lop"].value_counts().to_dict()
ever = set(S.ma_hv) | set(V.ma_hv) | set(C.ma_hv) | set(NB.ma_hv) | set(NE.ma_hv)
R["accounts_with_any_trace"] = len(ever)
R["accounts_no_trace"] = len(L) - len(ever)
R["group_active_any"] = {g: int(L[(L.nhom_lop == g) & L.ma_hv.isin(ever)].shape[0]) for g in L.nhom_lop.unique()}
R["chat_by_group"] = C.groupby("nhom_lop").size().to_dict()
R["chat_users_by_group"] = C.groupby("nhom_lop").ma_hv.nunique().to_dict()
R["dev_chat_share_pct"] = pct((C.nhom_lop == "dev").sum(), len(C))
R["dev_first_chat"] = C.sort_values("t").iloc[0][["ma_tin", "nhom_lop", "thoi_diem_vn"]].to_dict()
R["video_events_by_group"] = V.groupby("nhom_lop").size().to_dict()

pairs_all = pair_table(V[(V.t >= WIN_START)])
pairs_all["nhom_lop"] = pairs_all["ma_hv"].map(grp)


def headline(excl, tag):
    act = active_ids(excl)
    p = pairs_all[pairs_all.ma_hv.isin(act) & pairs_all.dur.notna()]
    cw = C[(C.t >= WIN_START) & C.ma_hv.isin(act)]
    self_users = set(cw[~cw.bam_nut].ma_hv)
    since = active_ids(excl, start=NB_LAUNCH)
    writers = set(NB.ma_hv) & since
    return {
        f"{tag}_active": len(act),
        f"{tag}_pairs": len(p),
        f"{tag}_pair_done_pct": pct((p.cover >= DONE).sum(), len(p)),
        f"{tag}_learners_done1_pct": pct(p[p.cover >= DONE].ma_hv.nunique(), len(act)),
        f"{tag}_chat_self_users_pct": pct(len(self_users), len(act)),
        f"{tag}_chat_msgs": len(cw),
        f"{tag}_nb_writers_pct": pct(len(writers), len(since)),
    }


R.update(headline(INTERNAL_A, "N1A"))
R.update(headline(INTERNAL_B, "N1B"))
R.update(headline(set(), "N1none"))
EXCL = INTERNAL_A

# ================================================================ N2 ai là người hoạt động
actA = {i for i in ever if grp.get(i) not in EXCL}                     # có bất kỳ dấu vết, toàn bộ data
actB = active_ids(EXCL)                                                # dấu vết học tập, 07/10–30/11
ACT = actB
R["N2A_any_trace_all_time"] = len(actA)
R["N2B_learning_in_window"] = len(actB)
R["N2_any_trace_in_window"] = len(active_ids(EXCL, learning_only=False))
pre = {i for i in set(C[C.t < WIN_START].ma_hv) if grp.get(i) not in EXCL}
R["N2_chat_users_before_window"] = len(pre)
R["N2_chat_users_before_window_not_later"] = len(pre - actB)
chat_ids = {i for i in set(C.ma_hv) if grp.get(i) not in EXCL}
R["N2_chat_users_no_session"] = len(chat_ids - set(S.ma_hv))
R["N2_chat_users"] = len(chat_ids)
login_only = {i for i in set(S[(S.t >= WIN_START)].ma_hv) if grp.get(i) not in EXCL} - actB
R["N2_login_only_in_window"] = len(login_only)
# mẫu số dùng cho 1 tỷ lệ: % dùng AI (tin tự viết) theo hai cách N2
cw_all = C[~C.nhom_lop.isin(EXCL)]
selfA = set(cw_all[~cw_all.bam_nut].ma_hv)
cwB = cw_all[cw_all.t >= WIN_START]
selfB = set(cwB[~cwB.bam_nut].ma_hv) & actB
R["N2A_chat_self_pct"] = pct(len(selfA & actA), len(actA))
R["N2B_chat_self_pct"] = pct(len(selfB), len(actB))
R["active_by_group"] = pd.Series([grp[i] for i in ACT]).value_counts().to_dict()

# ================================================================ N3 xem hết
P = pairs_all[pairs_all.ma_hv.isin(ACT)].copy()
R["pairs_total"] = len(P)
R["pairs_no_duration"] = int(P.dur.isna().sum())
R["videos_no_duration"] = int(VD.do_dai_giay.isna().sum())
Pd = P[P.dur.notna()].copy()
R["pairs_with_duration"] = len(Pd)
R["N3_pair_ended_pct"] = pct(Pd.ended.sum(), len(Pd))
for th in (0.8, 0.9, 0.95):
    R[f"N3_pair_union_{int(th*100)}_pct"] = pct((Pd.cover >= th).sum(), len(Pd))
R["N3_pair_raw_90_pct"] = pct((Pd.raw_cov >= DONE).sum(), len(Pd))
R["N3_pairs_raw_over_100"] = int((Pd.raw_cov > 1.0001).sum())
R["N3_pairs_raw_over_100_pct"] = pct((Pd.raw_cov > 1.0001).sum(), len(Pd))
R["N3_max_raw_cov"] = round(float(Pd.raw_cov.max()), 2)
e = Pd[Pd.ended]
R["N3_ended_pairs"] = len(e)
R["N3_ended_but_union_lt50"] = int((e.cover < 0.5).sum())
R["N3_ended_but_union_lt90"] = int((e.cover < DONE).sum())
R["N3_ended_but_union_lt90_pct"] = pct((e.cover < DONE).sum(), len(e))
R["N3_ended_lt90_with_seek_to_end"] = int(((e.cover < DONE) & e.seek_to_end).sum())
R["N3_union90_without_ended"] = int(((Pd.cover >= DONE) & ~Pd.ended).sum())
R["N3_agree_ended_vs_union90_pct"] = pct(((Pd.cover >= DONE) == Pd.ended).sum(), len(Pd))
# theo lượt mở (mỗi video_opened là một lượt)
Vw = V[(V.t >= WIN_START) & V.ma_hv.isin(ACT) & V.dur.notna() & (V.open_idx > 0)]
op = Vw.groupby(["ma_hv", "video", "open_idx"]).agg(dur=("dur", "first"), seg=("seg", lambda s: sum(s, [])),
                                                    ended=("su_kien", lambda s: (s == "video_ended").any()))
op["cov"] = [union_len(sg) / d for sg, d in zip(op.seg, op.dur)]
R["N3_opens"] = len(op)
R["N3_open_union90_pct"] = pct((op["cov"] >= DONE).sum(), len(op))
R["N3_open_ended_pct"] = pct(op.ended.sum(), len(op))
R["N3_open_zero_play_pct"] = pct((op["cov"] == 0).sum(), len(op))
# mức người học
R["N3_learner_done1_pct"] = pct(Pd[Pd.cover >= DONE].ma_hv.nunique(), len(ACT))
R["N3_learner_ended1_pct"] = pct(Pd[Pd.ended].ma_hv.nunique(), len(ACT))
R["N3_video_learners"] = int(Pd.ma_hv.nunique())
R["N3_learner_done1_of_video_learners_pct"] = pct(Pd[Pd.cover >= DONE].ma_hv.nunique(), Pd.ma_hv.nunique())
Pd["done"] = Pd.cover >= DONE

# ================================================================ N4 người dùng Sổ hiểu bài
since = active_ids(EXCL, start=NB_LAUNCH)
openers = {i for i in set(NE[NE.su_kien == "so_hieu_bai_opened"].ma_hv) if grp.get(i) not in EXCL}
writers = {i for i in set(NB[NB.hoc_vien_viet.fillna("").str.strip() != ""].ma_hv) if grp.get(i) not in EXCL}
reviewed2 = {i for i in set(NE[(NE.su_kien == "so_hieu_bai_reviewed") & (NE.lan_nho_nhan_xet >= 2)].ma_hv) if grp.get(i) not in EXCL}
nonint_accounts = int((~L.nhom_lop.isin(EXCL)).sum())
R["N4_openers"] = len(openers)
R["N4_writers"] = len(writers)
R["N4_rewriters"] = len(reviewed2)
R["N4_active_total"] = len(ACT)
R["N4_active_since_launch"] = len(since)
R["N4_accounts"] = nonint_accounts
for tag, num in (("open", openers), ("write", writers)):
    R[f"N4_{tag}_of_accounts_pct"] = pct(len(num), nonint_accounts)
    R[f"N4_{tag}_of_active_pct"] = pct(len(num & ACT), len(ACT))
    R[f"N4_{tag}_of_since_pct"] = pct(len(num & since), len(since))
R["N4_open_not_write"] = len(openers - writers)
R["N4_entries"] = len(NB[NB.ma_hv.isin(writers)])
R["N4_writers_by_group"] = pd.Series([grp[i] for i in writers]).value_counts().to_dict()
R["N4_since_by_group"] = pd.Series([grp[i] for i in since]).value_counts().to_dict()

# ================================================================ N5 quay lại
learn_ev = pd.concat([
    V[V["learn"]][["ma_hv", "t"]],
    C[["ma_hv", "t"]],
    NB[["ma_hv", "t"]],
])
learn_ev = learn_ev[(learn_ev.t >= WIN_START) & (learn_ev.t < WIN_END) & ~learn_ev.ma_hv.map(grp).isin(EXCL)]
learn_ev["day"] = learn_ev.t.dt.normalize()
learn_ev["week"] = learn_ev.t.dt.to_period("W-SUN").dt.start_time
ses = S[(S.su_kien == "session_started") & (S.t >= WIN_START) & ~S.nhom_lop.isin(EXCL)].copy()
ses["day"] = ses.t.dt.normalize()
ses["week"] = ses.t.dt.to_period("W-SUN").dt.start_time
days_per = learn_ev.groupby("ma_hv").day.nunique()
ses_per = ses.groupby("ma_hv").size()
cmp = pd.DataFrame({"days": days_per, "sessions": ses_per}).fillna(0)
cmp = cmp[cmp.index.isin(ACT)]
R["N5_median_active_days"] = float(cmp.days.median())
R["N5_median_sessions"] = float(cmp.sessions.median())
R["N5_users_learning_but_0_session"] = int(((cmp.sessions == 0) & (cmp.days > 0)).sum())
R["N5_users_days_gt_sessions"] = int((cmp.days > cmp.sessions).sum())
ud = learn_ev[["ma_hv", "day"]].drop_duplicates()
sd = ses[["ma_hv", "day"]].drop_duplicates().assign(s=1)
j = ud.merge(sd, on=["ma_hv", "day"], how="left")
R["N5_learning_days"] = len(j)
R["N5_learning_days_without_session_pct"] = pct(j.s.isna().sum(), len(j))

weeks = sorted(learn_ev.week.unique())
last_week = weeks[-1]
R["weeks"] = [str(w.date()) for w in weeks]
first_w = learn_ev.groupby("ma_hv").week.min()
wk_learn = learn_ev.groupby("ma_hv").week.apply(set)
wk_ses = ses.groupby("ma_hv").week.apply(set)


def retention(active_sets):
    rows = []
    for w in weeks:
        if w + pd.Timedelta(days=14) > WIN_END:   # tuần kế tiếp phải có đủ 7 ngày data
            continue
        coh = [h for h, fw in first_w.items() if fw == w]
        nxt = w + pd.Timedelta(days=7)
        ret = [h for h in coh if nxt in active_sets.get(h, set())]
        rows.append(dict(week=str(w.date()), cohort=len(coh), retained=len(ret), pct=pct(len(ret), len(coh))))
    df = pd.DataFrame(rows)
    return df, pct(df.retained.sum(), df.cohort.sum()), int(df.cohort.sum())


retB, retB_all, retB_n = retention(wk_learn.to_dict())   # chọn: quay lại = có dấu vết học tập ở tuần kế
retA, retA_all, retA_n = retention(wk_ses.to_dict())     # bỏ: quay lại = có session_started ở tuần kế
R["N5B_W1_retention_learning_pct"] = retB_all
R["N5A_W1_retention_session_pct"] = retA_all
R["N5_W1_cohort_n"] = retB_n
R["N5_weeks_excluded"] = [str(w.date()) for w in weeks if w + pd.Timedelta(days=14) > WIN_END]
retB.to_csv(OUT / "retention_w1_learning.csv", index=False)
retA.to_csv(OUT / "retention_w1_session.csv", index=False)

# ================================================================ Activation
starts = pd.concat([learn_ev[["ma_hv", "t"]],
                    S[(S.t >= WIN_START) & ~S.nhom_lop.isin(EXCL)][["ma_hv", "t"]],
                    V[(V.t >= WIN_START) & ~V.nhom_lop.isin(EXCL)][["ma_hv", "t"]]]).groupby("ma_hv").t.min()
act_t50 = Pd.groupby("ma_hv").t50.min()
nb_first = NB.groupby("ma_hv").t.min()
act_ev = pd.concat([act_t50, nb_first], axis=1).min(axis=1)
starts = starts[starts.index.isin(ACT)]
# chỉ tính người có đủ 7 ngày quan sát
eligible = starts[starts <= WIN_END - pd.Timedelta(days=7)]
hit = [(h) for h, t0 in eligible.items() if h in act_ev.index and pd.notna(act_ev[h]) and act_ev[h] <= t0 + pd.Timedelta(days=7)]
R["activation_eligible"] = len(eligible)
R["activation_hit"] = len(hit)
R["activation_pct"] = pct(len(hit), len(eligible))
classroom = set(S[(S.su_kien == "view_opened") & (S.man_hinh == "classroom")].ma_hv) & ACT
R["activation_users_with_classroom_view"] = len(classroom)

# ================================================================ metric 3, 4
cwA = C[(C.t >= WIN_START) & C.ma_hv.isin(ACT)]
R["M3_chat_users_any_pct"] = pct(cwA.ma_hv.nunique(), len(ACT))
R["M3_chat_users_self_pct"] = pct(cwA[~cwA.bam_nut].ma_hv.nunique(), len(ACT))
R["M3_chat_users_any"] = int(cwA.ma_hv.nunique())
R["M3_chat_users_self"] = int(cwA[~cwA.bam_nut].ma_hv.nunique())
R["M3_msgs_window"] = len(cwA)
R["M3_msgs_window_self"] = int((~cwA.bam_nut).sum())
ex = C[C.dang_lam_bai.notna() & C.ma_hv.isin(ACT)]
R["M4_users_ask_while_doing"] = int(ex.ma_hv.nunique())
R["M4_users_reask"] = int(ex[ex.lan_hoi_thu_ve_cung_cau >= 2].ma_hv.nunique())
R["M4_reask_pct"] = pct(R["M4_users_reask"], R["M4_users_ask_while_doing"])
R["M4_rows_with_lan"] = int(C.lan_hoi_thu_ve_cung_cau.notna().sum())

# ================================================================ North Star theo tuần
ns_v = Pd[Pd.t90.notna()].assign(week=lambda x: x.t90.dt.to_period("W-SUN").dt.start_time)[["ma_hv", "week"]]
ns_n = NB[NB.ma_hv.isin(ACT)].assign(week=lambda x: x.t.dt.to_period("W-SUN").dt.start_time)[["ma_hv", "week"]]
ns = pd.concat([ns_v, ns_n]).drop_duplicates()
wa = learn_ev[learn_ev.ma_hv.isin(ACT)].groupby("week").ma_hv.nunique()
nsw = ns.groupby("week").ma_hv.nunique().reindex(wa.index, fill_value=0)
ns_tab = pd.DataFrame({"week": [str(w.date()) for w in wa.index], "active_learning": wa.values, "prepared": nsw.values})
ns_tab["pct"] = (100 * ns_tab.prepared / ns_tab.active_learning).round(1)
ns_tab.to_csv(OUT / "north_star_weekly.csv", index=False)
R["north_star_weekly"] = ns_tab.to_dict("records")

# ================================================================ so trước / sau 17/11
def period_stats(a, b):
    act = active_ids(EXCL, start=a, end=b)
    pp = Pd[(Pd.t_first >= a) & (Pd.t_first < b)]
    cc = C[(C.t >= a) & (C.t < b) & C.ma_hv.isin(act)]
    return dict(active=len(act), pairs=len(pp), done_pct=pct(pp.done.sum(), len(pp)),
                learner_done_pct=pct(pp[pp.done].ma_hv.nunique(), len(act)),
                chat_self_pct=pct(cc[~cc.bam_nut].ma_hv.nunique(), len(act)))


R["period_before"] = period_stats(WIN_START, NB_LAUNCH)
R["period_after"] = period_stats(NB_LAUNCH, WIN_END)
R["by_cohort"] = {}
for g in ["AI20K Level 3-4", "3A", "3B", "AI20K Level 2", "(không ghi)"]:
    ids = {i for i in ACT if grp[i] == g}
    pp = Pd[Pd.ma_hv.isin(ids)]
    R["by_cohort"][g] = dict(active=len(ids), pairs=len(pp), done_pct=pct(pp.done.sum(), len(pp)))

# ================================================================ insight: giả thuyết 1
since_ids = since
w = Pd[Pd.ma_hv.isin(since_ids)].groupby("ma_hv").done.sum().reindex(list(since_ids), fill_value=0)
wr = w[w.index.isin(writers)]
nw = w[~w.index.isin(writers)]
R["H1_writers_n"] = len(wr)
R["H1_nonwriters_n"] = len(nw)
R["H1_writers_median_done"] = float(wr.median())
R["H1_nonwriters_median_done"] = float(nw.median())
R["H1_writers_mean_done"] = round(float(wr.mean()), 1)
R["H1_nonwriters_mean_done"] = round(float(nw.mean()), 1)
R["H1_writers_any_done_pct"] = pct((wr > 0).sum(), len(wr))
R["H1_nonwriters_any_done_pct"] = pct((nw > 0).sum(), len(nw))
# giả thuyết 3: tuần có học (chat/video/sổ) vs chỉ đăng nhập -> tuần sau có học
rows = []
login_w = ses.groupby("ma_hv").week.apply(set).to_dict()
lw = wk_learn.to_dict()
for h in ACT | {i for i in login_w if grp.get(i) not in EXCL}:
    for wk in weeks:
        if wk + pd.Timedelta(days=14) > WIN_END:
            continue
        nxt = wk + pd.Timedelta(days=7)
        L_ = wk in lw.get(h, set())
        S_ = wk in login_w.get(h, set())
        if L_ or S_:
            rows.append(dict(kind="learn" if L_ else "login_only", back=nxt in lw.get(h, set())))
h3 = pd.DataFrame(rows).groupby("kind").back.agg(["size", "sum"])
h3["pct"] = (100 * h3["sum"] / h3["size"]).round(1)
R["H3"] = h3.reset_index().to_dict("records")

# ================================================================ phần B: video bỏ dở ở đâu
grid = np.arange(0, 101)
covered = np.zeros(len(grid))
for segs, d in zip(Pd.segs, Pd.dur):
    pts = grid / 100 * d
    m = np.zeros(len(grid), dtype=bool)
    for a, b in segs:
        m |= (pts >= a) & (pts <= b)
    covered += m
drop = pd.DataFrame({"pct_of_video": grid, "pairs_covering": covered.astype(int)})
drop["share"] = (100 * drop.pairs_covering / len(Pd)).round(1)
drop.to_csv(OUT / "video_dropoff.csv", index=False)
R["drop_at"] = {int(k): float(drop.share[k]) for k in (0, 5, 10, 25, 50, 75, 90, 100)}
played = int((Pd.uni > 0).sum())
drop["share_of_played"] = (100 * drop.pairs_covering / played).round(1)
drop.to_csv(OUT / "video_dropoff.csv", index=False)
R["pairs_played"] = played
R["pairs_played_pct"] = pct(played, len(Pd))
R["drop_at_played"] = {int(k): float(drop.share_of_played[k]) for k in (0, 5, 10, 25, 50, 75, 90, 100)}
R["done_of_played_pct"] = pct(Pd.done.sum(), played)

# hoàn thành theo ngày học
byday = Pd.merge(VD[["video", "ngay_hoc"]], on="video").groupby("ngay_hoc").agg(pairs=("done", "size"), done=("done", "sum"))
byday["pct"] = (100 * byday.done / byday.pairs).round(1)
byday.reset_index().to_csv(OUT / "video_done_by_day.csv", index=False)

# phần B: trợ giảng AI hỏi ở đâu (chỉ tin tự viết)
C["vcode"] = C.video.fillna("").str.extract(r"/(d\d\d-[^.]+)\.txt", expand=False)
R["chat_rows_video_code_in_catalog"] = int(C.vcode.isin(VD.video).sum())
R["chat_rows_with_video"] = int(C.vcode.notna().sum())
R["chat_rows_video_code_in_catalog_pct"] = pct(C.vcode.isin(VD.video).sum(), C.vcode.notna().sum())
cs = C[C.ma_hv.isin(ACT) & (C.t >= WIN_START)].copy()
cs["dur"] = cs.vcode.map(DUR)
cs["pos_pct"] = (100 * cs.vi_tri_trong_video_giay / cs.dur).clip(upper=100)
cs["hour"] = cs.t.dt.hour
cs[["ngay_hoc", "pos_pct", "vi_tri_trong_video_giay", "bam_nut", "kenh", "hour"]].to_csv(OUT / "chat_positions.csv", index=False)
top_v = cs.groupby("vcode").size().sort_values(ascending=False)
R["chat_top_videos"] = top_v.head(5).to_dict()
R["chat_top1_share_pct"] = pct(top_v.iloc[0], len(cs))
R["chat_hour_peak"] = cs.groupby("hour").size().sort_values(ascending=False).head(3).to_dict()
R["chat_kenh_window"] = cs.kenh.value_counts().to_dict()
R["chat_self_share_window_pct"] = pct((~cs.bam_nut).sum(), len(cs))
R["chat_reply_share_window_pct"] = pct((cs.kieu == "reply").sum(), len(cs))

# phần B: sổ hiểu bài theo ngày
ne = NE[~NE.nhom_lop.isin(EXCL)].assign(day=lambda x: x.t.dt.date)
nb = NB[~NB.nhom_lop.isin(EXCL)].assign(day=lambda x: x.t.dt.date)
nbd = pd.DataFrame({
    "open": ne[ne.su_kien == "so_hieu_bai_opened"].groupby("day").ma_hv.nunique(),
    "write": nb.groupby("day").ma_hv.nunique(),
    "rewrite": ne[(ne.su_kien == "so_hieu_bai_reviewed") & (ne.lan_nho_nhan_xet >= 2)].groupby("day").ma_hv.nunique(),
}).fillna(0).astype(int)
nbd.index = [str(x) for x in nbd.index]
nbd.reset_index(names="day").to_csv(OUT / "notebook_daily.csv", index=False)
R["N4_funnel"] = dict(active_since=len(since), open=len(openers & since), write=len(writers & since),
                      rewrite=len(reviewed2 & since))
R["N4_listen_again_users"] = int(ne[ne.su_kien == "so_hieu_bai_nghe_lai"].ma_hv.nunique())
R["N4_review_cards_shown"] = int((ne.su_kien == "so_hieu_bai_on_tap_shown").sum())
R["N4_review_cards_clicked"] = int((ne.su_kien == "so_hieu_bai_on_tap_clicked").sum())

# ================================================================ phiếu kiểm tay 10 cặp
random.seed(20)
sample = random.sample(list(Pd.index), 10)
lines = ["# Phiếu kiểm tay 10 cặp người × video (Chặng 2, Bước 4)", "",
         "Chọn ngẫu nhiên 10 cặp (seed 20) trong các cặp của người hoạt động, video có độ dài, từ 07/10.",
         "Đọc từng dòng dấu vết, tự kết luận **xem hết hay không** (luật: phần video đã phát, gộp đoạn trùng, ≥ 90%),",
         "rồi điền cột *Kết luận tay* trong bảng tổng ở `2-metrics-dashboard.md`. Đừng nhìn cột *Luật* trước khi tự kết luận.", ""]
summary = []
for k, ix in enumerate(sample, 1):
    r = Pd.loc[ix]
    g = V[(V.ma_hv == r.ma_hv) & (V.video == r.video) & (V.t >= WIN_START)]
    lines += [f"## {k}. {r.ma_hv} × {r.video} (dài {r.dur:.1f} giây)", "",
              "| Thời điểm | Sự kiện | Mở từ giây | Đoạn đã xem | Lý do ghi | Tua từ → đến |", "|---|---|---|---|---|---|"]
    for _, e_ in g.iterrows():
        tua = f"{e_.tua_tu_giay:g} → {e_.tua_den_giay:g}" if pd.notna(e_.tua_tu_giay) else ""
        lines.append(f"| {e_.thoi_diem_vn} | {e_.su_kien} | {'' if pd.isna(e_.mo_tu_giay) else f'{e_.mo_tu_giay:g}'} | "
                     f"{'' if pd.isna(e_.cac_doan_da_xem) else e_.cac_doan_da_xem} | {'' if pd.isna(e_.ly_do_ghi) else e_.ly_do_ghi} | {tua} |")
    lines.append("")
    summary.append(dict(stt=k, ma_hv=r.ma_hv, video=r.video, dur=round(r.dur, 1), raw_pct=round(100 * r.raw_cov, 1),
                        union_pct=round(100 * r.cover, 1), ended=r.ended, rule=bool(r.cover >= DONE)))
(OUT / "handcheck_10.md").write_text("\n".join(lines), encoding="utf-8")
pd.DataFrame(summary).to_csv(OUT / "handcheck_10_rule.csv", index=False)

# ================================================================ lưu
def conv(o):
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, (pd.Timestamp,)):
        return str(o)
    return str(o)


(OUT / "results.json").write_text(json.dumps(R, ensure_ascii=False, indent=1, default=conv), encoding="utf-8")
Pd.drop(columns=["segs"]).assign(dur=lambda x: x.dur.round(1)).to_csv(OUT / "pairs_person_video.csv", index=False)
print(json.dumps(R, ensure_ascii=False, indent=1, default=conv))
