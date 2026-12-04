"""Chặng 4 · phân nhóm người học và chọn pro user. Chạy sau stage2.py:
    python work/analysis/stage4.py
Ghi ra work/analysis/out/segments_*.csv (chỉ số đã tổng hợp) và in danh sách ứng viên pro user.
"""
import json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
D, OUT = ROOT / "data", ROOT / "work" / "analysis" / "out"
rd = lambda n: pd.read_csv(D / n, encoding="utf-8-sig")
EXCL = {"dev", "labcoach-k3"}
W, LAUNCH = pd.Timestamp("2026-10-07"), pd.Timestamp("2026-11-17")
BTN = "giải thích giúp mình đoạn này trong bài giảng"

L = rd("01_learners.csv"); grp = L.set_index("ma_hv").nhom_lop
S, V, C, M, NB, NE = (rd(n) for n in ("02_app_sessions.csv", "04_video_events.csv", "05_tutor_chat.csv",
                                    "06_ai_classmate_messages.csv", "07_notebook_entries.csv", "08_notebook_events.csv"))
for df in (S, V, C, M, NE):
    df["t"] = pd.to_datetime(df.thoi_diem_vn)
NB["t"] = pd.to_datetime(NB.tao_luc_vn)
msg = C.cau_hoc_vien_viet.fillna("")
C["bam_nut"] = msg.str.startswith(BTN) | msg.str.contains("Vì sao mình chọn sai câu này", regex=False)
P = pd.read_csv(OUT / "pairs_person_video.csv")

# người hoạt động: giống stage2 (dấu vết học tập trong 07/10–30/11, đã lọc)
V["learn"] = V.cac_doan_da_xem.notna()
act = set(V[(V.t >= W) & V.learn].ma_hv) | set(C[C.t >= W].ma_hv) | set(NB.ma_hv)
act = sorted(i for i in act if grp[i] not in EXCL)
since = set(V[(V.t >= LAUNCH) & V.learn].ma_hv) | set(C[C.t >= LAUNCH].ma_hv) | set(NB.ma_hv)

days = pd.concat([df[df.t >= W][["ma_hv", "t"]] for df in (S, V, C, NE, M)])
days["d"] = days.t.dt.date
Cw = C[C.t >= W]
f = pd.DataFrame(index=pd.Index(act, name="ma_hv"))
z = lambda s: s.reindex(f.index).fillna(0).astype(int)
f["nhom_lop"] = [grp[i] for i in f.index]
f["so_ngay"] = z(days.groupby("ma_hv").d.nunique())                       # trục 1: độ đều đặn
f["tin_tu_viet"] = z(Cw[~Cw.bam_nut].groupby("ma_hv").size())             # trục 2: chủ động với AI
f["tra_loi_ban_ai"] = z(Cw[(Cw.kieu == "reply") & ~Cw.bam_nut].groupby("ma_hv").size())
f["y_trong_so"] = z(NB.groupby("ma_hv").size())                           # trục 3: sổ hiểu bài
f["nho_nhan_xet"] = z(NE[NE.su_kien == "so_hieu_bai_reviewed"].groupby("ma_hv").size())
# chỉ số để SO SÁNH (không dùng để chia nhóm)
f["cap_mo"] = z(P.groupby("ma_hv").size())
f["video_xem_het"] = z(P[P.done].groupby("ma_hv").size())
f["tin_bam_nut"] = z(Cw[Cw.bam_nut].groupby("ma_hv").size())
f["nghe_lai"] = z(NE[NE.su_kien == "so_hieu_bai_nghe_lai"].groupby("ma_hv").size())

pro = (f.so_ngay >= 3) & ((f.tin_tu_viet >= 10) | (f.tra_loi_ban_ai >= 3) | (f.y_trong_so >= 3))
f["nhom"] = "1 · Ghé qua"
f.loc[f.so_ngay >= 3, "nhom"] = "2 · Học đều"
f.loc[pro, "nhom"] = "3 · Học chủ động"

# retention kỳ 1 theo nhóm (dấu vết học tập, như stage2)
le = pd.concat([V[V.learn & (V.t >= W)][["ma_hv", "t"]], Cw[["ma_hv", "t"]], NB[["ma_hv", "t"]]])
le["w"] = le.t.dt.to_period("W-SUN").dt.start_time
fw = le.groupby("ma_hv").w.min(); ws = le.groupby("ma_hv").w.apply(set)
end = pd.Timestamp("2026-12-01")
f["ret_du_dk"] = [fw.get(i) is not None and fw[i] + pd.Timedelta(days=14) <= end for i in f.index]
f["ret_quay_lai"] = [bool(r) and (fw[i] + pd.Timedelta(days=7)) in ws[i] for i, r in zip(f.index, f.ret_du_dk)]

rows = []
for g, x in f.groupby("nhom"):
    xs = x[x.index.isin(since)]
    pp = P[P.ma_hv.isin(x.index)]
    rows.append({
        "nhom": g, "so_nguoi": len(x), "pct_nguoi_hoat_dong": round(100 * len(x) / len(f), 1),
        "trung_vi_so_ngay*": x.so_ngay.median(),
        "video_pct_cap_xem_het": round(100 * pp.done.mean(), 1) if len(pp) else None,
        "video_pct_nguoi_co_1_video_het": round(100 * (x.video_xem_het > 0).mean(), 1),
        "video_trung_vi_xem_het": x.video_xem_het.median(),
        "ai_pct_co_tin_tu_viet*": round(100 * (x.tin_tu_viet > 0).mean(), 1),
        "ai_tong_tin_tu_viet*": int(x.tin_tu_viet.sum()),
        "ai_tong_tra_loi_ban_ai*": int(x.tra_loi_ban_ai.sum()),
        "ai_tin_bam_nut": int(x.tin_bam_nut.sum()),
        "ai_pct_bam_nut_tren_tong_tin": round(100 * x.tin_bam_nut.sum() / max(1, x.tin_bam_nut.sum() + x.tin_tu_viet.sum()), 1),
        "so_nguoi_hd_tu_17_11": len(xs),
        "so_pct_viet_trong_nguoi_tu_17_11*": round(100 * (xs.y_trong_so > 0).mean(), 1) if len(xs) else None,
        "retention_ky1_pct": round(100 * x.ret_quay_lai.sum() / max(1, x.ret_du_dk.sum()), 1),
        "retention_mau_so": int(x.ret_du_dk.sum()),
        "nhom_lop_chinh": x.nhom_lop.value_counts().head(2).to_dict(),
    })
seg = pd.DataFrame(rows)
seg.to_csv(OUT / "segments_compare.csv", index=False)
print(seg.T.to_string())

# kiểm nhóm pro: nhóm lớp, tài khoản lạ
pr = f[f.nhom == "3 · Học chủ động"]
print("\npro theo nhom_lop:", pr.nhom_lop.value_counts().to_dict())
print("pro có tỷ lệ bấm nút > 50%:", int((pr.tin_bam_nut > pr.tin_tu_viet).sum()))
pr = pr.assign(score=pr.tin_tu_viet + 2 * pr.tra_loi_ban_ai + 2 * pr.y_trong_so).sort_values("score", ascending=False)
print(pr.drop(columns=["ret_du_dk", "ret_quay_lai"]).head(15).to_string())
f.drop(columns=[]).to_csv(OUT / "segments_learners.csv")
json.dump({"n_active": len(f)}, open(OUT / "segments_meta.json", "w"))
