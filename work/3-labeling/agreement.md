# Độ khớp (Chặng 3)

| So sánh | Khớp / 30 | % |
|---|---|---|
| Người 1 với người 2 (trước khi chốt) | | |
| Model (prompt v1) với nhãn chốt | | |
| Model (prompt v2) với nhãn chốt | | |

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | | | | | | | |
| ngoai_bai | | | | | | | |
| bam_nut | | | | | | | |
| dap_ngan | | | | | | | |
| tu_hoi | | | | | | | |
| hoi_sau | | | | | | | |
| neu_y_rieng | | | | | | | |

## Ba tin model gắn sai
| Mã tin | Nhãn chốt | Model gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| | | | |

## Phân bố nhãn trên toàn bộ (hoặc mẫu)

Phân bố trên **mẫu ngẫu nhiên 300 tin** (`work/3-labeling/labels.csv`, `random.seed(2026)`, sau khi lọc `dev` và `labcoach-k3` theo đúng ngã rẽ N1 của nhóm, còn 2.079 tin):

- **Bộ nhãn A (mức chủ động ICAP):**
  - `tu_hoi`: **166** (55.3%)
  - `bam_nut`: **71** (23.7%)
  - `dap_ngan`: **29** (9.7%)
  - `coc_loc`: **12** (4.0%)
  - `neu_y_rieng`: **10** (3.3%)
  - `hoi_sau`: **8** (2.7%)
  - `ngoai_bai`: **4** (1.3%)
  → **Tổng kết:** Nhóm không về bài & bị động (`bam_nut`, `dap_ngan`, `coc_loc`, `ngoai_bai`) chiếm **38.7%**, hỏi chủ động đơn lẻ (`tu_hoi`) chiếm **55.3%**, còn **hỏi đào sâu & kiến tạo (`hoi_sau` + `neu_y_rieng`) chỉ chiếm 6.0%**.
- **Bộ nhãn B (nhu cầu người học):**
  - `giai_thich_khai_niem`: **198** (66.0%)
  - `trao_doi_phan_bien`: **42** (14.0%)
  - `ho_tro_lam_bai`: **32** (10.7%)
  - `khac`: **12** (4.0%)
  - `tom_tat_tong_hop`: **11** (3.7%)
  - `dinh_huong_he_thong`: **5** (1.7%)

> **Phần còn chờ gắn tay 30 tin:** Trịnh Gia Huy (Người 1) và Nguyễn Thành Tâm (Người 2) tự gắn độc lập vào `data/hand_label_sheet.csv` (không dùng AI), sau đó Nguyễn Thành Tâm chốt `nhan_chot`, chép sang `work/3-labeling/hand-labels.csv` và chạy `score_hand_labels.py` để điền bảng độ khớp & bảng nhầm lẫn ở trên.
