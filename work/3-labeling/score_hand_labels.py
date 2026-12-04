"""Chặng 3 · tính độ khớp nhãn A trên 30 tin gắn tay.

    python work/3-labeling/score_hand_labels.py

Đọc nhãn tay từ data/hand_label_sheet.csv, chép 3 cột nhãn sang work/3-labeling/hand-labels.csv
(chỉ mã tin và nhãn), so với nhãn model trong model-labels-30.csv, rồi điền hai bảng đầu
và danh sách tin model gắn sai vào agreement.md.
"""
import re
import sys
from pathlib import Path
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / "work" / "3-labeling"
LABELS = ["coc_loc", "ngoai_bai", "bam_nut", "dap_ngan", "tu_hoi", "hoi_sau", "neu_y_rieng"]

sheet = pd.read_csv(ROOT / "data" / "hand_label_sheet.csv", encoding="utf-8-sig")
hand = sheet[["stt", "ma_tin", "nhan_nguoi_1", "nhan_nguoi_2", "nhan_chot", "ghi_chu"]].copy()
for c in ("nhan_nguoi_1", "nhan_nguoi_2", "nhan_chot"):
    hand[c] = hand[c].astype("string").str.strip().str.lower()
missing = hand[["nhan_nguoi_1", "nhan_nguoi_2", "nhan_chot"]].isna().sum()
if missing.any():
    raise SystemExit(f"Phiếu chưa đủ nhãn: {missing.to_dict()}")
bad = set(hand.nhan_nguoi_1) | set(hand.nhan_nguoi_2) | set(hand.nhan_chot)
if bad - set(LABELS):
    raise SystemExit(f"Nhãn lạ: {bad - set(LABELS)}")
hand.to_csv(HERE / "hand-labels.csv", index=False, encoding="utf-8")

m = hand.merge(pd.read_csv(HERE / "model-labels-30.csv"), on="ma_tin")
n = len(m)
k12 = int((m.nhan_nguoi_1 == m.nhan_nguoi_2).sum())
k1 = int((m.nhan_A_v1 == m.nhan_chot).sum())
k2 = int((m.nhan_A_v2 == m.nhan_chot).sum())
pct = lambda k: f"{100 * k / n:.1f}%".replace(".", ",")
t1 = ("| So sánh | Khớp / 30 | % |\n|---|---|---|\n"
      f"| Người 1 với người 2 (trước khi chốt) | {k12} | {pct(k12)} |\n"
      f"| Model (prompt v1) với nhãn chốt | {k1} | {pct(k1)} |\n"
      f"| Model (prompt v2) với nhãn chốt | {k2} | {pct(k2)} |\n")
cm = pd.crosstab(m.nhan_chot, m.nhan_A_v1).reindex(index=LABELS, columns=LABELS, fill_value=0)
t2 = "| | " + " | ".join(LABELS) + " |\n|" + "---|" * (len(LABELS) + 1) + "\n"
t2 += "".join(f"| {r} | " + " | ".join(str(v) if v else "" for v in cm.loc[r]) + " |\n" for r in LABELS)

doc = (HERE / "agreement.md").read_text(encoding="utf-8")
doc = re.sub(r"\| So sánh \| Khớp / 30 \| % \|\n(?:\|.*\|\n)+", t1, doc, count=1)
doc = re.sub(r"(## Bảng nhầm lẫn[^\n]*\n\n)(?:\|.*\|\n)+", lambda x: x.group(1) + t2, doc, count=1)
(HERE / "agreement.md").write_text(doc, encoding="utf-8")

print(t1)
print("Người 1 lệch người 2:", m[m.nhan_nguoi_1 != m.nhan_nguoi_2][["ma_tin", "nhan_nguoi_1", "nhan_nguoi_2", "nhan_chot"]].to_string(index=False))
print("\nModel v1 gắn sai:", m[m.nhan_A_v1 != m.nhan_chot][["ma_tin", "nhan_chot", "nhan_A_v1", "nhan_A_v2"]].to_string(index=False))
print("\nModel v2 gắn sai:", m[m.nhan_A_v2 != m.nhan_chot][["ma_tin", "nhan_chot", "nhan_A_v2"]].to_string(index=False))
