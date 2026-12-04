"""Dựng dashboard từ các bảng đã tổng hợp trong work/analysis/out/ (chạy stage2.py trước).

    python work/analysis/build_dashboard.py

Ra: work/dashboard/dashboard.html và work/dashboard/dashboard.png (chụp bằng Edge/Chrome headless).
File HTML chỉ chứa số đã tổng hợp, không có data gốc hay chữ người học.
"""
from __future__ import annotations

import io
import json
import shutil
import subprocess
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "work" / "analysis" / "out"
DASH = ROOT / "work" / "dashboard"
R = json.loads((OUT / "results.json").read_text(encoding="utf-8"))

S1, S2, S3 = "#257de0", "#f47230", "#00b894"
TXT, TXT2, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": TXT2,
    "xtick.color": TXT2, "ytick.color": TXT2, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True,
    "svg.fonttype": "none",
})


def svg(fig) -> str:
    buf = io.StringIO()
    fig.savefig(buf, format="svg", bbox_inches="tight")
    plt.close(fig)
    s = buf.getvalue()
    return s[s.index("<svg"):]


def fmt(x):
    return f"{x:.1f}".replace(".", ",") if isinstance(x, float) else f"{x:,}".replace(",", ".")


# ---------------------------------------------------------------- B · video
drop = pd.read_csv(OUT / "video_dropoff.csv")
fig, ax = plt.subplots(figsize=(5.6, 3.0))
ax.plot(drop.pct_of_video, drop.share_of_played, color=S1, lw=2)
ax.plot(drop.pct_of_video, drop.share, color=S2, lw=2)
ax.text(101, drop.share_of_played.iat[-1], f" có phát ({R['pairs_played']})", color=TXT, va="center", fontsize=9)
ax.text(101, drop.share.iat[-1], f" có mở ({R['pairs_with_duration']})", color=TXT, va="center", fontsize=9)
ax.set_xlim(0, 100); ax.set_ylim(0, 100)
ax.set_xlabel("Vị trí trong video (% độ dài)"); ax.set_ylabel("% cặp người × video đã phát tới đây")
v_drop = svg(fig)

byday = pd.read_csv(OUT / "video_done_by_day.csv")
fig, ax = plt.subplots(figsize=(5.6, 3.0))
ax.bar(byday.ngay_hoc.astype(str), byday.pct, color=S1, width=0.7)
for x, p, n in zip(byday.ngay_hoc.astype(str), byday.pct, byday.pairs):
    if n in (byday.pairs.max(),) or p == byday.pct.max() or p == byday.pct.min():
        ax.text(x, p + 1.5, f"{p:.0f}%", ha="center", fontsize=8, color=TXT)
ax.set_ylim(0, 75); ax.set_xlabel("Ngày học của khoá"); ax.set_ylabel("% cặp xem hết (≥ 90%)")
ax.grid(axis="x", visible=False)
v_day = svg(fig)

# ---------------------------------------------------------------- B · trợ giảng AI
cp = pd.read_csv(OUT / "chat_positions.csv")
pos = cp[cp.pos_pct.notna()]
fig, ax = plt.subplots(figsize=(5.6, 3.2))
for flag, col, lab in ((False, S1, "tự viết"), (True, S2, "bấm nút")):
    d = pos[pos.bam_nut == flag]
    ax.scatter(d.pos_pct, d.ngay_hoc, s=14, color=col, alpha=0.45, edgecolors="none", label=f"{lab} ({len(d)})")
ax.set_xlim(0, 100); ax.invert_yaxis()
ax.set_xlabel("Vị trí trong video khi gửi tin (% độ dài)"); ax.set_ylabel("Ngày học")
ax.legend(frameon=False, fontsize=8, loc="lower right")
c_scatter = svg(fig)

hr = cp.groupby("hour").size().reindex(range(24), fill_value=0)
fig, ax = plt.subplots(figsize=(5.6, 2.6))
ax.bar(hr.index, hr.values, color=S1, width=0.75)
for h in hr.sort_values().index[-2:]:
    ax.text(h, hr[h] + 3, f"{h}h", ha="center", fontsize=8, color=TXT)
ax.set_xticks(range(0, 24, 3)); ax.set_xlabel("Giờ trong ngày (giờ Việt Nam)"); ax.set_ylabel("Số tin gửi AI")
ax.grid(axis="x", visible=False)
c_hour = svg(fig)

# ---------------------------------------------------------------- B · sổ hiểu bài
nbd = pd.read_csv(OUT / "notebook_daily.csv")
nbd["d"] = pd.to_datetime(nbd.day).dt.strftime("%d/%m")
fig, ax = plt.subplots(figsize=(5.6, 3.0))
for col, c, lab in (("open", S1, "mở sổ"), ("write", S2, "viết ≥ 1 ý"), ("rewrite", S3, "nhờ nhận xét lại")):
    ax.plot(nbd.d, nbd[col], color=c, lw=2, marker="o", ms=4, label=lab)
ax.legend(frameon=False, fontsize=8)
ax.set_ylabel("Số người trong ngày"); ax.tick_params(axis="x", rotation=45, labelsize=8)
n_daily = svg(fig)

f = R["N4_funnel"]
stages = [("Hoạt động từ 17/11", f["active_since"]), ("Mở sổ", f["open"]), ("Viết ≥ 1 ý", f["write"]),
          ("Viết lại sau nhận xét", f["rewrite"])]
fig, ax = plt.subplots(figsize=(5.6, 2.4))
ax.barh([s for s, _ in stages][::-1], [v for _, v in stages][::-1], color=S1, height=0.6)
for i, (s, v) in enumerate(stages[::-1]):
    ax.text(v + 3, i, f"{v} ({100 * v / f['active_since']:.0f}%)", va="center", fontsize=9, color=TXT)
ax.set_xlim(0, f["active_since"] * 1.25); ax.grid(axis="y", visible=False); ax.set_xlabel("Số người học")
n_funnel = svg(fig)

# ---------------------------------------------------------------- thẻ KPI
ns = {r["week"]: r for r in R["north_star_weekly"]}
pb, pa = R["period_before"], R["period_after"]
cards = [
    dict(kind="Outcome · North Star", value=f"{ns['2026-11-23']['prepared']} người",
         sub=f"= {fmt(ns['2026-11-23']['pct'])}% của {ns['2026-11-23']['active_learning']} người có học tuần 23–29/11",
         defn="Người học trong tuần có ≥ 1 video xem hết (phát ≥ 90% độ dài, gộp đoạn trùng) hoặc viết ≥ 1 ý trong Sổ hiểu bài.",
         denom="Người có dấu vết học tập trong tuần đó.",
         cmp=f"Tuần 16–22/11: {ns['2026-11-16']['prepared']} người ({fmt(ns['2026-11-16']['pct'])}%) · tuần 9–15/11: {ns['2026-11-09']['prepared']} ({fmt(ns['2026-11-09']['pct'])}%)"),
    dict(kind="Outcome gần đúng · Activation", value=f"{fmt(R['activation_pct'])}%",
         sub=f"{R['activation_hit']} / {R['activation_eligible']} người học",
         defn="Trong 7 ngày kể từ dấu vết đầu tiên, phát ≥ 50% một video hoặc viết ≥ 1 ý trong sổ.",
         denom="Người hoạt động có dấu vết đầu tiên trước 24/11 (đủ 7 ngày quan sát).",
         cmp="Mốc bắt đầu là dấu vết đầu tiên, không dùng ngày tạo tài khoản (tạo hàng loạt)."),
    dict(kind="Output · Video", value=f"{fmt(R['N3_pair_union_90_pct'])}%",
         sub=f"cặp người × video xem hết, trên {fmt(R['pairs_with_duration'])} cặp có mở",
         defn="Cặp người × video có phần đã phát (gộp đoạn trùng) ≥ 90% độ dài. Không dùng sự kiện video_ended.",
         denom=f"Cặp người × video đã mở, video có độ dài. Chỉ tính cặp có phát: {fmt(R['done_of_played_pct'])}%.",
         cmp=f"Trước 17/11: {fmt(pb['done_pct'])}% → từ 17/11: {fmt(pa['done_pct'])}%"),
    dict(kind="Output · Trợ giảng AI", value=f"{fmt(R['M3_chat_users_self_pct'])}%",
         sub=f"{R['M3_chat_users_self']} / {R['N2B_learning_in_window']} người hoạt động",
         defn=f"Có ≥ 1 tin tự viết gửi AI. Đã bỏ {R['chat_button']} tin do bấm nút ({fmt(R['chat_button_pct'])}% tổng tin).",
         denom="Người hoạt động 07/10–30/11 (đã lọc dev, labcoach-k3).",
         cmp=f"Tính cả tin bấm nút: {fmt(R['M3_chat_users_any_pct'])}% · trước 17/11: {fmt(pb['chat_self_pct'])}% → từ 17/11: {fmt(pa['chat_self_pct'])}%"),
    dict(kind="Outcome gần đúng · Sổ hiểu bài", value=f"{fmt(R['N4_write_of_since_pct'])}%",
         sub=f"{R['N4_funnel']['write']} / {R['N4_active_since_launch']} người hoạt động từ 17/11",
         defn="Viết ≥ 1 ý chính bằng lời mình trong Sổ hiểu bài (mở tab không tính).",
         denom="Người hoạt động từ ngày sổ ra mắt 17/11.",
         cmp=f"Chỉ mở sổ: {fmt(R['N4_open_of_since_pct'])}% · chia cho mọi người hoạt động: {fmt(R['N4_write_of_active_pct'])}%"),
    dict(kind="Outcome gần đúng · Retention", value=f"{fmt(R['N5B_W1_retention_learning_pct'])}%",
         sub=f"quay lại học ở tuần kế tiếp, nhóm {R['N5_W1_cohort_n']} người",
         defn="Người có dấu vết học tập ở tuần đầu (thứ 2–CN) còn có dấu vết học tập ở tuần ngay sau.",
         denom="Người hoạt động có tuần đầu từ 05/10 đến 16/11 (tuần sau có đủ 7 ngày data).",
         cmp=f"Nếu đếm phiên mở app: {fmt(R['N5A_W1_retention_session_pct'])}% · tuần đầu 9/11: 38,8% · tuần đầu 16/11: 28,9%"),
]

card_html = "\n".join(f"""
<div class="card">
  <div class="kind">{c['kind']}</div>
  <div class="val">{c['value']}</div>
  <div class="sub">{c['sub']}</div>
  <div class="row"><b>Định nghĩa:</b> {c['defn']}</div>
  <div class="row"><b>Mẫu số:</b> {c['denom']}</div>
  <div class="row cmp"><b>So với:</b> {c['cmp']}</div>
</div>""" for c in cards)


def panel(title, q, body):
    return f'<div class="panel"><h3>{title}</h3><div class="q">{q}</div>{body}</div>'


html = f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><title>Preclass · Dashboard Chặng 2</title>
<style>
:root {{ --text:{TXT}; --text2:{TXT2}; --line:#e2e2e2; --bg:#f6f6f4; --surface:#ffffff; }}
* {{ box-sizing:border-box; }}
body {{ margin:0; background:var(--bg); color:var(--text); font:14px/1.45 "Segoe UI", "DejaVu Sans", sans-serif; }}
.wrap {{ width:1400px; margin:0 auto; padding:28px 32px 40px; }}
header h1 {{ margin:0; font-size:24px; }}
header p {{ margin:4px 0 0; color:var(--text2); }}
h2 {{ font-size:17px; margin:28px 0 10px; padding-bottom:6px; border-bottom:2px solid var(--text); }}
h2 small {{ font-weight:400; color:var(--text2); font-size:13px; }}
.cards {{ display:grid; grid-template-columns:repeat(3, 1fr); gap:14px; }}
.card {{ background:var(--surface); border:1px solid var(--line); border-radius:8px; padding:14px 16px; }}
.kind {{ font-size:12px; color:var(--text2); text-transform:uppercase; letter-spacing:.03em; }}
.val {{ font-size:34px; font-weight:700; margin:2px 0 0; }}
.sub {{ color:var(--text2); margin-bottom:8px; }}
.row {{ font-size:12.5px; margin-top:4px; }}
.cmp {{ border-top:1px solid var(--line); padding-top:6px; margin-top:8px; }}
.grid3 {{ display:grid; grid-template-columns:repeat(3, 1fr); gap:14px; }}
.panel {{ background:var(--surface); border:1px solid var(--line); border-radius:8px; padding:12px 14px; }}
.panel h3 {{ margin:0; font-size:15px; }}
.q {{ color:var(--text2); font-size:12.5px; margin:2px 0 6px; }}
.panel svg {{ width:100%; height:auto; display:block; }}
.panel svg text {{ font-family:"Segoe UI", sans-serif !important; }}
.note {{ font-size:12.5px; color:var(--text2); margin-top:6px; }}
.placeholder {{ background:var(--surface); border:1px dashed #b5b5b5; border-radius:8px; padding:26px; color:var(--text2); text-align:center; }}
footer {{ margin-top:22px; font-size:12px; color:var(--text2); }}
</style></head>
<body><div class="wrap">
<header>
  <h1>Preclass · Người học có chuẩn bị bài trước buổi lớp không?</h1>
  <p>Data 07/10–30/11/2026 (khoảng mọi file đều ghi) · {R['N2B_learning_in_window']} người hoạt động = có dấu vết học tập (phát video, nhắn AI hoặc viết sổ) ·
  đã lọc nhóm <b>dev</b> (5 tài khoản nội bộ) và <b>labcoach-k3</b> (21 tài khoản trợ giảng) · {fmt(R['accounts_no_trace'])}/{fmt(R['accounts_total'])} tài khoản chưa từng có dấu vết.</p>
</header>

<h2>A · Tổng quan <small>— 6 thẻ, mỗi thẻ ghi định nghĩa và mẫu số</small></h2>
<div class="cards">{card_html}</div>

<h2>B · Theo tính năng</h2>
<div class="grid3">
  {panel("Video · người học bỏ dở ở đâu", "Đường tụt mạnh chỗ nào thì chỗ đó có chuyện.", v_drop +
         f'<div class="note">{fmt(100 - R["pairs_played_pct"])}% cặp có mở video nhưng không phát giây nào. Trong số cặp có phát, {fmt(100 - R["drop_at_played"]["10"])}% dừng trước mốc 10%.</div>')}
  {panel("Trợ giảng AI · người học hỏi ở đoạn nào", "Mỗi chấm là một tin; chỗ chấm dồn lại là chỗ người học vướng.", c_scatter +
         f'<div class="note">{len(pos)} tin nối được với độ dài video (mã video trong file 05 trùng file 03 ở {fmt(R["chat_rows_video_code_in_catalog_pct"])}% tin).</div>')}
  {panel("Sổ hiểu bài · từ 17/11, ai dùng, dùng tới đâu", "Bao nhiêu người đi hết từ mở sổ tới viết lại.", n_funnel +
         f'<div class="note">Mở sổ mà không viết ý nào: {R["N4_open_not_write"]} người. Thẻ nhắc ôn: hiện {R["N4_review_cards_shown"]} lần, bấm {R["N4_review_cards_clicked"]} lần.</div>')}
  {panel("Video · xem hết theo ngày học", "Bài nào người học bỏ dở nhiều?", v_day)}
  {panel("Trợ giảng AI · hỏi lúc nào trong ngày", "Người học dùng AI vào giờ nào?", c_hour)}
  {panel("Sổ hiểu bài · theo từng ngày", "Số người mở, viết, viết lại mỗi ngày.", n_daily +
         '<div class="note">Ngày 27/11 tăng vọt lên 45 người mở sổ; cần hỏi đội lớp hôm đó có giao việc dùng sổ không.</div>')}
</div>

<h2>C · Phân nhóm người dùng <small>— Chặng 4</small></h2>
<div class="placeholder">Phần C sẽ được điền ở Chặng 4: các nhóm theo mức chủ động và khác biệt giữa họ ở ba tính năng.</div>

<footer>Nguồn: work/analysis/stage2.py → work/analysis/out/*.csv. Chỉ chứa số đã tổng hợp. Luật tính từng số ghi trong work/2-metrics-dashboard.md.</footer>
</div></body></html>"""

DASH.mkdir(parents=True, exist_ok=True)
html_path = DASH / "dashboard.html"
html_path.write_text(html, encoding="utf-8")
print("wrote", html_path)

# ---------------------------------------------------------------- chụp PNG
browsers = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Google\Chrome\Application\chrome.exe"]
exe = next((b for b in browsers if Path(b).exists()), None) or shutil.which("msedge") or shutil.which("chrome")
if exe:
    png = DASH / "dashboard.png"
    subprocess.run([exe, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={ROOT / 'work' / 'analysis' / '.chrome'}", "--force-device-scale-factor=1",
                    f"--screenshot={png}", "--window-size=1400,1720", html_path.as_uri()], check=False, timeout=120)
    print("wrote", png, png.exists())
