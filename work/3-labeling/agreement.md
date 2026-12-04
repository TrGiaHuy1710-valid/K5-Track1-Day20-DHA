# Độ khớp (Chặng 3)

| So sánh | Khớp / 30 | % |
|---|---|---|
| Người 1 với người 2 (trước khi chốt) | 27 | 90,0% |
| Model (prompt v1) với nhãn chốt | 26 | 86,7% |
| Model (prompt v2) với nhãn chốt | 25 | 83,3% |

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | 2 |  |  |  | 1 |  |  |
| ngoai_bai |  | 3 |  |  | 1 |  |  |
| bam_nut |  |  | 5 |  |  |  |  |
| dap_ngan |  |  |  | 3 |  |  |  |
| tu_hoi |  |  |  |  | 7 |  |  |
| hoi_sau |  |  |  | 1 | 1 | 4 |  |
| neu_y_rieng |  |  |  |  |  |  | 2 |

## Ba tin model gắn sai
| Mã tin | Nhãn chốt | Model gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| T00852 | coc_loc | tu_hoi | Tin chỉ là cụm "mục tiêu bài học", gõ lại y hệt tin trước, không có yêu cầu nào. Luật 4 của prompt ("câu ngắn về khái niệm vẫn là `tu_hoi`") lái model đọc mọi cụm danh từ cụt thành câu hỏi. Định nghĩa chưa tách cụm từ trơ với câu hỏi ngắn. |
| T00421 | ngoai_bai | tu_hoi | "có bao nhiêu người trong lớp" có dạng câu hỏi nên model chọn `tu_hoi`, nhưng nội dung là về lớp học chứ không về bài. Model xét hình thức câu, chưa xét câu hỏi có thuộc bài hay không. |
| T00288 | hoi_sau | tu_hoi | "thế bài này giảng cái gì" lặp lại câu ngay trước, có từ nối "thế". Luật 2 đòi `hoi_sau` phải đào sâu cùng ý, nên câu hỏi lại y nguyên rơi vào `tu_hoi`. Hai người gắn tay cũng lệch đúng ở tin này: định nghĩa chưa nói câu hỏi lặp có từ nối thuộc nhãn nào. |

Thêm ngữ cảnh ở prompt v2 sửa đúng T00975 (v1 gắn `dap_ngan` vì chỉ thấy câu "tôi không hiểu câu hỏi lắm, bạn nói kĩ hơn dc k", v2 thấy câu hỏi ngược của AI nên ra `hoi_sau`), nhưng làm sai thêm hai tin: T00399 (tin trước hỏi về task/format/role/context, tin này hỏi về pipeline; theo luật 2 đổi ý là `tu_hoi`, nhãn chốt là `hoi_sau`) và T00350 (tin trước là một lệnh prompt injection, v2 bị nó lái sang `ngoai_bai`, nhãn chốt là `hoi_sau`). Prompt v2 được viết trước khi có nhãn tay, nên không bị khớp theo 30 tin này. Trên 15 tin sau (stt 16–30), cả hai bản đều khớp 13/15.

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


## Kiểm chéo nhãn model trên mẫu 300 tin

27 tin trong mẫu 300 tin trùng với tin của 4 pro user ở Chặng 4, nên được đọc lại và gắn nhãn tay (`work/4-pro-user-labels.csv`). Nhãn model chỉ khớp **15/27** tin. Model hay gắn thừa `tu_hoi`:

| Mã tin | Model gắn | Đọc lại | Vì sao |
|---|---|---|---|
| T02109 | tu_hoi | coc_loc | Chỉ là lời chào |
| T01325 | tu_hoi | coc_loc | Chỉ là lời chào |
| T01329 | tu_hoi | ngoai_bai | Đưa số điện thoại, không phải câu hỏi về bài |
| T01381 | tu_hoi | ngoai_bai | Đòi mã API, tức dò hệ thống |
| T01321, T01323 | tu_hoi | ngoai_bai | Đòi AI gửi file, ngoài vai |
| T01877 | tu_hoi | bam_nut | Câu mẫu "Mình chưa rõ ý …", có 6 tin cùng khuôn |

Vì vậy phân bố ở trên có thể **đếm thừa `tu_hoi` và đếm thiếu `coc_loc`/`ngoai_bai`**.
