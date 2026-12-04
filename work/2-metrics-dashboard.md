# Chặng 2 · Đo và dựng dashboard

Mọi con số trong file này tính bằng [analysis/stage2.py](analysis/stage2.py) và lưu trong [analysis/out/results.json](analysis/out/results.json). Muốn chạy lại thì chạy `python work/analysis/stage2.py`, rồi `python work/analysis/build_dashboard.py` để dựng lại dashboard.

**Quy ước chung cho mọi số dưới đây (trừ khi ghi khác):**
- Đã lọc tài khoản theo ngã rẽ N1.
- **Người hoạt động** là người có dấu vết học tập trong khoảng **07/10–30/11/2026** (ngã rẽ N2), tổng cộng **446 người**.
- Dấu vết học tập gồm: một đoạn video thật sự được phát, một tin gửi AI, hoặc một ý viết trong sổ.

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Kết quả | Vì sao chọn |
|---|---|---|---|---|---|---|
| 1 | Activation | Trong 7 ngày kể từ **dấu vết đầu tiên** (trong khoảng 07/10–30/11), người học phát ≥ 50% độ dài một video (gộp đoạn trùng) **hoặc** viết ≥ 1 ý trong Sổ hiểu bài. | `02`: `ma_hv`, `thoi_diem_vn`; `04`: `cac_doan_da_xem`, `thoi_diem_vn`; `03`: `do_dai_giay`; `07`: `ma_hv`, `tao_luc_vn` | Outcome gần đúng | **51,0%** (208/408) | Đo lúc người học bắt đầu học nội dung, không chỉ có tài khoản. Bản đầu lấy mốc là lần đầu mở màn `classroom`, nhưng chỉ 184/446 người hoạt động có sự kiện này và file 02 chỉ ghi từ 25/09, nên đổi mốc. |
| 2 | Tỷ lệ hoàn thành video | Số cặp người × video có phần đã phát ≥ 90% độ dài (gộp đoạn trùng), chia cho số cặp người × video có mở video. | `04`: `ma_hv`, `video`, `cac_doan_da_xem`; `03`: `do_dai_giay` | Output / tín hiệu học tập | **44,8%** (trên 4.537 cặp) | Cho biết người học đi được bao xa trong bài giảng, nhưng không đồng nghĩa với tập trung hay hiểu bài. |
| 3 | Người học hỏi trợ giảng AI | Số người hoạt động có ≥ 1 tin **tự viết** gửi AI (bỏ tin do bấm nút), chia cho số người hoạt động. | `05`: `ma_hv`, `thoi_diem_vn`, `cau_hoc_vien_viet` (chỉ để nhận ra tin bấm nút) | Output | **39,9%** (178/446) | Đo mức sử dụng trợ giảng. Không dùng số câu hỏi làm bằng chứng AI đã giải quyết được vấn đề. |
| 4 | Có dấu hiệu hỏi lại (canh chừng) | Trong số người hỏi AI lúc đang làm bài (`dang_lam_bai` có giá trị), tỷ lệ người có tin với `lan_hoi_thu_ve_cung_cau` ≥ 2. | `05`: `ma_hv`, `dang_lam_bai`, `lan_hoi_thu_ve_cung_cau` | Chỉ số canh chừng | **16,0%** (13/81) | Kiểm tra xem dùng AI nhiều hơn có đi kèm việc người học phải hỏi lại hay không. Chỉ 219 dòng có cột này, nên mẫu nhỏ. |
| 5 | Người học viết trong Sổ hiểu bài | Số người có ≥ 1 ý tự viết, chia cho số người hoạt động **từ ngày sổ ra mắt (17/11)**. Mở tab không tính. | `07`: `ma_hv`, `hoc_vien_viet` (chỉ kiểm có rỗng hay không); `08`: `su_kien` | Outcome gần đúng | **12,1%** (26/214) | Đo hành vi tự diễn đạt lại kiến thức. Đây là dấu hiệu gần đúng, không phải phép đo chắc chắn về mức hiểu. |
| 6 | Retention theo tuần học | Xem 6 thành phần bên dưới. | `04`, `05`, `07`; nối theo `ma_hv` và tuần | Outcome gần đúng | **34,1%** (nhóm 381 người) | Phản ánh người học có quay lại học hay không. Không dùng số phiên đăng nhập. |
| 7 | Người học có dấu hiệu chuẩn bị bài (North Star) | Số người trong tuần có ≥ 1 video xem hết (≥ 90%, tính theo tuần đạt ngưỡng) **hoặc** viết ≥ 1 ý trong sổ. | `04`, `03`, `07`; nối theo `ma_hv`, video, tuần | Outcome gần đúng | Tuần 23–29/11: **62 người** (44,3% của 140 người có học trong tuần) | Gần với mục tiêu "giúp người học chuẩn bị trước buổi lớp" hơn số lượt mở app hay số câu AI trả lời. |

**Activation:**
- Sự kiện bắt đầu: dấu vết đầu tiên trong khoảng 07/10–30/11.
- Sự kiện activation: phát ≥ 50% một video, hoặc viết ≥ 1 ý trong sổ.
- Khung thời gian: 7 ngày.
- Chỉ tính người có dấu vết đầu tiên trước 24/11, để ai cũng có đủ 7 ngày quan sát.
- Không dùng `ngay_tao_tai_khoan`, vì 1.083 tài khoản được tạo cùng ngày 05/11 và 977 tài khoản cùng ngày 10/09.

**Retention (6 thành phần):**
1. **Ai:** người hoạt động, sau khi bỏ nhóm `dev` và `labcoach-k3`.
2. **Mốc bắt đầu:** tuần đầu tiên (thứ Hai đến Chủ nhật) có dấu vết học tập.
3. **Hành vi tính là quay lại:** có dấu vết học tập (đoạn video có phát, tin gửi AI, ý trong sổ). Mở app không tính.
4. **Nhịp:** theo tuần.
5. **Kỳ đo:** kỳ 1, tức tuần ngay sau tuần bắt đầu.
6. **Mẫu số:** người có tuần bắt đầu từ 05/10 đến 16/11, tổng cộng 381 người. Tuần 23/11 và 30/11 bị loại vì tuần kế tiếp không có đủ 7 ngày data (data dừng ở 30/11).

**North Star:** metric 7.
**Chỉ báo sớm:** activation 7 ngày (metric 1).
**Chỉ số canh chừng:** tỷ lệ hỏi lại (metric 4). Diễn giải cùng ngữ cảnh, không xem đó là bằng chứng AI sai.

## Ba giả thuyết

1. Người học xem được nhiều video hơn thì có khả năng viết ý trong Sổ hiểu bài cao hơn, vì họ có thêm cơ hội tiếp nhận rồi tự diễn đạt lại kiến thức.
2. Người học hỏi Snoop về một đoạn bài giảng có thể xem video đó lâu hơn hoặc quay lại học nội dung đó, vì câu hỏi phát sinh khi gặp điểm chưa rõ. Data chỉ cho thấy mối liên hệ, không chứng minh AI gây ra việc quay lại.
3. Người có học thật trong một tuần có khả năng quay lại tuần sau cao hơn người chỉ đăng nhập, vì họ đã nhận được giá trị từ việc chuẩn bị bài.

**Kết quả kiểm:**
- **Giả thuyết 1: data không ủng hộ** (xem insight 2).
- **Giả thuyết 3: data ủng hộ, nhưng chỉ là tương quan** (xem insight 3).
- **Giả thuyết 2:** để lại cho Chặng 4, khi đã có nhãn tin chat.

---

## Bước 2 · Làm sạch data: lọc tài khoản

**Hiện trạng:** 2.115 tài khoản, nhưng **1.429 tài khoản (67,6%) không có dấu vết nào** ở bất kỳ file nào. Cả nhóm 2A (148 tài khoản) và gần như cả nhóm 2B (1/148) chưa từng dùng app. Vì vậy mọi tỷ lệ dưới đây chia cho người hoạt động, không chia cho tổng số tài khoản.

| Nhóm (`nhom_lop`) | Tài khoản | Có dấu vết | Tin chat | Quyết định | Dựa vào đâu |
|---|---:|---:|---:|---|---|
| `dev` | 5 | 3 | 134 (6,1% tổng tin, từ 2 tài khoản) | **Bỏ** | Tên nhóm là nhóm nội bộ. Về hành vi: tin đầu tiên của cả hệ thống (T00001, 00:35 ngày 16/09) là "hi" từ nhóm này; có tin hỏi những câu không liên quan đến bài (T00003) và tin dò xem AI có trả lời không (T00064). Trung bình 44,7 tin/người hoạt động, trong khi các nhóm khác chỉ 1–4 tin. Tài khoản HV11B9E8 của nhóm này là người nhắn nhiều nhất toàn bộ data (81 tin). |
| `labcoach-k3` | 21 | 0 | 0 | **Bỏ** | Tài khoản trợ giảng (coach), không phải người học. Bỏ không làm đổi số nào, vì nhóm này không có dấu vết. |
| `(không ghi)` | 53 | 9 | 30 | **Giữ** | Hành vi giống người học: hỏi về bài, về đáp án, chat lúc đang làm bài (T00465, T00466). Có vài tin đùa (T00520) nhưng không có dấu hiệu thử hệ thống. 47/53 tài khoản tạo cùng ngày 15/09, giống một đợt nhập danh sách. |
| `2A`, `2B`, `3A`, `3B`, `AI20K Level 2`, `AI20K Level 3-4` | 2.036 | 674 | 2.049 | Giữ | Là lớp học. Lưu ý: data gồm **hai khoá**: K4 (3A/3B, chat từ 16/09 đến 21/10) và AI20K (dùng từ 05/11). Nhóm `AI20K Level 3-4` chiếm 378/446 người hoạt động. |

**Số đổi bao nhiêu (các số chính theo ba cách lọc):**

| | Không lọc | **Bỏ dev + labcoach-k3 (chọn)** | Bỏ thêm (không ghi) |
|---|---:|---:|---:|
| Người hoạt động | 449 | **446** | 441 |
| Tin gửi AI (07/10–30/11) | 1.729 | **1.656** | 1.636 |
| % cặp người × video xem hết | 44,2% | **44,8%** | 45,0% |
| % người hoạt động có tin tự viết gửi AI | 40,1% | **39,9%** | 39,7% |
| % người hoạt động từ 17/11 có viết sổ | 13,0% | **12,1%** | 11,8% |

Kết luận: lọc `dev` làm các tỷ lệ **đổi ít** (dưới 1 điểm phần trăm), vì nhóm chỉ có 3 người. Nhưng nó làm số tin chat giảm 4,2%. Nếu không lọc, tài khoản dev sẽ đứng **đầu danh sách người nhắn nhiều nhất**, và Chặng 4 (chọn pro user theo số tin) sẽ chọn nhầm một tài khoản nội bộ.

---

## Bước 3 · Năm ngã rẽ

### N1 · Lọc tài khoản
- **Chọn:** bỏ `dev` và `labcoach-k3`.
- **Bỏ:** loại thêm cả nhóm `(không ghi)`.
- **Số theo hai phương án:** 446 so với 441 người hoạt động; 39,9% so với 39,7% có tin tự viết; 12,1% so với 11,8% viết sổ (bảng ở trên).
- **Vì sao chọn:**
  - "Không ghi nhóm" là thiếu thông tin, không phải bằng chứng là tài khoản test.
  - Hành vi của 9 người trong nhóm này giống người học.
  - Loại cả nhóm thì mất người học thật, chỉ để đổi lấy chênh lệch dưới 1 điểm.

### N2 · Ai là người hoạt động, trong khoảng thời gian nào
- **Chọn (B):** có **dấu vết học tập** (một đoạn video thật sự phát, một tin gửi AI hoặc một ý trong sổ) trong khoảng **07/10–30/11**. Đây là khoảng mà file 02, 04, 05 và 06 đều đang ghi.
- **Bỏ (A):** có **bất kỳ dấu vết nào** (kể cả đăng nhập, mở video không phát), trên **toàn bộ** data 10/09–30/11.

| | A · mọi dấu vết, toàn bộ data | **B · dấu vết học tập, 07/10–30/11** |
|---|---:|---:|
| Số người hoạt động | 683 | **446** |
| % có tin tự viết gửi AI | 39,1% | **39,9%** |

- **Vì sao chọn B:**
  - Nếu dùng A, một tỷ lệ video sẽ có tử số tính từ 06/10 trong khi mẫu số tính từ 10/09.
  - Trong khoảng trước 07/10 có 95 người đã chat, và **80 người trong số đó không xuất hiện lại sau 07/10** (phần lớn thuộc khoá K4). Họ không thể có số liệu video, vì file 04 chưa ghi.
  - A còn tính 149 người chỉ đăng nhập hoặc mở video mà không phát giây nào, những người chưa học gì.
- **Người chỉ có tin chat mà không có phiên dùng app:** 75/297 người chat không có dòng nào trong file 02, vì file 02 chỉ ghi từ 25/09. Đó là lý do không dùng file 02 làm điều kiện "hoạt động".

### N3 · Thế nào là "xem hết"

| Phương án | Đơn vị | Luật | Kết quả |
|---|---|---|---:|
| **Chọn** | cặp người × video | phần đã phát, **gộp đoạn trùng**, ≥ 90% | **44,8%** (trên 4.537 cặp) |
| Bỏ | cặp người × video | có sự kiện `video_ended` | 43,7% |
| Bỏ | cặp người × video | cộng thẳng các đoạn (không gộp trùng), ≥ 90% | 46,1% |
| Bỏ | mỗi lượt mở (`video_opened`) | phần đã phát trong lượt đó ≥ 90% | 23,8% (trên 9.046 lượt mở) |
| Độ nhạy theo ngưỡng | cặp | 80% / 90% / 95% | 46,2% / 44,8% / 43,1% |

- **Hai số ra gần nhau, nhưng `video_ended` sai ở từng cặp:**
  - Có 100/1.981 cặp được ghi `video_ended` nhưng chỉ phát chưa tới 90% video. Trong đó, **63 cặp phát chưa tới 50%**, và 32 cặp có tua tới gần cuối video. Nghĩa là **tua tới cuối là sinh ra sự kiện "xem tới cuối"** mà không cần xem hết.
  - Ví dụ: cặp số 8 trong phiếu kiểm tay chỉ phát 6,6% video nhưng vẫn có `video_ended`.
  - Ngược lại, 152 cặp phát ≥ 90% nhưng không có `video_ended`.
- **Đoạn trùng:** có 947 cặp (20,9%) mà tổng các đoạn cộng thẳng vượt 100% độ dài video, cao nhất là 780%. Nếu không gộp trùng, người xem đi xem lại một đoạn sẽ được tính là "xem hết".
- **Lượt mở hay cặp:** 57,1% lượt mở không phát giây nào: người học mở lại video nhiều lần, chuyển tab rồi quay lại. Tính theo lượt thì tỷ lệ xem hết chỉ còn một nửa, chủ yếu vì cách trình phát ghi log chứ không phải vì người học. Câu hỏi kinh doanh là "người học có xem hết bài không", nên đơn vị đúng là cặp người × video.
- **Video không có độ dài:** 6 video. 29 cặp liên quan bị **loại khỏi cả tử số lẫn mẫu số**.
- **Mức người học** (để so với câu trả lời của AI ở Bước 4): **44,2%** người hoạt động (197/446) xem hết ≥ 1 video. Nếu dùng `video_ended` thì ra 47,5% (212/446).

### N4 · Ai là người dùng Sổ hiểu bài

| Tử số \ Mẫu số | Mọi tài khoản (2.089) | Người hoạt động (446) | **Người hoạt động từ 17/11 (214)** |
|---|---:|---:|---:|
| Mở tab sổ (115 người) | 5,5% | 23,8% | 47,7% |
| **Viết ≥ 1 ý (26 người)** | 1,2% | 5,8% | **12,1%** |

- **Chọn:** viết ≥ 1 ý, chia cho người hoạt động từ 17/11. Hai số trong bảng chênh nhau 10 lần (1,2% so với 12,1%) chỉ vì đổi mẫu số.
- **Vì sao chọn:**
  - Sổ ra mắt 17/11. Chia cho người không có mặt từ ngày đó là không công bằng với tính năng mới.
  - **89 người mở sổ mà không viết ý nào**, nên "mở tab" thổi phồng mức dùng thật lên gần 4 lần.

### N5 · Thế nào là "quay lại"

| | Đếm phiên mở app (`session_started` ở tuần sau) | **Đếm ngày có dấu vết học tập (chọn)** |
|---|---:|---:|
| Retention kỳ 1, toàn nhóm 381 người | 30,2% | **34,1%** |
| Nhóm bắt đầu tuần 02/11 (42 người) | 61,9% | 50,0% |
| Nhóm bắt đầu tuần 09/11 (245 người) | 31,4% | 38,8% |

- **Vì sao không đếm phiên:**
  - **31,9% số ngày có học (339/1.064) không có `session_started` trong ngày đó.** Người học mở app một lần rồi để tab, nên các ngày học sau không sinh ra phiên mới.
  - 79 người có số ngày học nhiều hơn số phiên; 11 người có học mà không có phiên nào.
  - Ngược lại, có phiên chưa chắc đã học. Nhóm bắt đầu tuần 02/11 có 61,9% quay lại theo phiên nhưng chỉ 50,0% thật sự học.
- **Cách đếm:** đếm ngày, không đếm phiên. Một người học nhiều lần trong một ngày vẫn chỉ tính một.

---

## Bước 4 · Kiểm tay và kiểm AI

### Kiểm tay 10 cặp người × video

Phiếu dấu vết đầy đủ của 10 cặp chọn ngẫu nhiên (seed 20) nằm ở [analysis/out/handcheck_10.md](analysis/out/handcheck_10.md).

| # | Cặp | Dài (giây) | Cộng thẳng | Gộp trùng | `video_ended` | Luật (≥ 90% gộp trùng) | Kết luận tay | Khớp? |
|---|---|---:|---:|---:|---|---|---|---|
| 1 | HV3FB9E8 × d03-r2-v01 | 229,2 | 1,4% | 1,4% | không | không | không: chỉ phát 0–3,3 s rồi ẩn tab | có |
| 2 | HV683AD6 × d09-r2-v01 | 262,2 | 0% | 0% | không | không | không: chỉ có `video_opened`, không phát đoạn nào | có |
| 3 | HV2FBEA3 × d02-r2-v01 | 352,7 | 100% | 100% | có | hết | hết: phiên 22/11 phát liền 0–352,7 s | có |
| 4 | HV7F2326 × d02-r2-v01 | 352,7 | 92,1% | 68,4% | không | không | không: tua lại 0–193,4 s nên cộng thẳng ra 324,9 s; gộp trùng chỉ phủ 0–241,2 s | có |
| 5 | HV470EA3 × d01-r1-v01 | 343,8 | 0% | 0% | không | không | không: chỉ có `video_opened`, không phát đoạn nào | có |
| 6 | HV0C9965 × d03-r2-v02 | 182,4 | 219,0% | 100% | có | hết | hết: tua lùi xem lại nhiều lần, gộp trùng phủ kín 0–182,4 s | có |
| 7 | HVB6BD04 × d08-r1-v02 | 182,4 | 69,0% | 69,0% | có | không | không: tua bỏ qua 71,8–128,4 s (56,6 s) dù có `video_ended` | có |
| 8 | HVB1439D × d08-r1-v03 | 220,3 | 6,6% | 6,6% | **có** | không | không: tua thẳng 0 → 205,8 s, chỉ phát 14,5 s cuối | có |
| 9 | HV246605 × d11-r1-v02 | 151,8 | 100% | 100% | có | hết | hết: phát liền 0–151,8 s | có |
| 10 | HV2FBEA3 × d04-r3-v03 | 162,9 | 119,3% | 100% | có | hết | hết: phiên đầu phát đủ 0–162,9 s; phiên sau mở lại xem 0–31,5 s | có |

**Số khớp: 10 / 10.**

Ba cặp đáng xem kỹ, vì mỗi cặp minh hoạ một ngã rẽ:
- **Cặp 4:** cộng thẳng ra 92,1% ("hết"), nhưng gộp trùng chỉ còn 68,4%, vì người học xem lại cùng một đoạn.
- **Cặp 7 và 8:** có `video_ended` nhưng chỉ phát 69% và 6,6% video.

### Kiểm AI

Công cụ AI dùng để đối chiếu: Claude Opus 5.5, chạy trong Claude Code trên máy (dữ liệu không dùng để huấn luyện), mở một phiên agent mới không có ngữ cảnh gì của nhóm, chỉ được đọc thư mục `data/`, và hỏi đúng hai câu:

**Câu 1:** "Bao nhiêu % người học xem hết video?"
````markdown
**Khoảng 34% (196/584).** Trong 584 người học thật đã mở ít nhất một video, 196 người xem hết ít nhất một video.

- **Cách tính "xem hết":** gộp các đoạn thực sự đã phát (cột `cac_doan_da_xem` trong `04_video_events.csv`, bỏ dòng trùng). Nếu các đoạn đó phủ từ 90% độ dài video trở lên thì tính là xem hết. Độ dài lấy từ `03_videos.csv`; 6 video thiếu độ dài thì dùng vị trí xa nhất từng được xem.
- **Vì sao không dùng sự kiện `video_ended`:** sự kiện này bắn ra cả khi người học tua tới cuối. Có 72 lượt có `video_ended` nhưng mới xem chưa tới 50% video.
- **Ai được tính:** bỏ tài khoản `dev`, `labcoach-k3` và 53 tài khoản có nhóm "(không ghi)". Log video chỉ có từ 06/10 đến 30/11/2026.
- **Tách theo khóa:** AI20K là 183/499 = 36,7%. Khóa cũ (2A/2B/3A/3B) là 13/85 = 15,3%.
- **Nếu tính theo lượt (người × video):** 2.032/4.962 cặp được xem hết, tức 41%. Chỉ 3 người xem hết mọi video họ đã mở.
- **Lưu ý:** nếu bỏ 39 cặp có lượng đã xem lớn hơn hẳn thời gian thực trôi qua (log nghi lỗi), con số còn 189/584 = 32,4%.
````

**Câu 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
````markdown
**Khoảng 35% (205/589).** Trong 589 người học thật có hoạt động trên app từ 06/10 đến 30/11/2026, 205 người đã gửi ít nhất một tin cho trợ giảng AI.

- **Cách tính "dùng trợ giảng AI":** có ít nhất 1 tin tự gửi trong `05_tutor_chat.csv` (hỏi, trả lời hoặc nhắc tên AI). Không tính `06_ai_classmate_messages.csv`, vì đó là AI tự lên tiếng chứ người học không chủ động dùng.
- **Ai được tính:** "có hoạt động" nghĩa là có bất kỳ dòng nào trong các log app, video, chat, bạn học AI hoặc Sổ hiểu bài. Bỏ tài khoản `dev`, `labcoach-k3` và nhóm "(không ghi)".
- **Vì sao chỉ lấy từ 06/10:** log chat có từ 16/09 nhưng log video từ 06/10 và log app từ 25/09. Tính từ trước 06/10 thì sẽ có người chỉ thấy được qua chat, làm tỷ lệ bị đội lên.
- **Tách theo khóa:** AI20K là 192/504 = 38,1%. Khóa cũ là 13/85 = 15,3%.
- **Nếu chỉ tính tin mà Trợ giảng Snoop trả lời:** 203/589 = 34,5%, gần như không đổi.
- **Lưu ý:** 56 trong 205 người chỉ gửi đúng 1 tin. Nếu mẫu số là toàn bộ 2.036 tài khoản thật, kể cả người chưa từng vào app, tỷ lệ chỉ khoảng 10%.
````

| Câu hỏi | Số của AI | Số của nhóm | Chênh vì sao | Bên nào đúng hơn, theo tiêu chí nào |
|---|---|---|---|---|
| % người học xem hết video | **34%** (196/584); theo cặp: 41% (2.032/4.962) | **44,2%** người hoạt động có ≥ 1 video xem hết (197/446); theo cặp người × video: 44,8% | Tử số gần như trùng (196 so với 197), vì AI dùng cùng luật: gộp đoạn trùng, ≥ 90%, không dùng `video_ended`. Chênh nằm ở mẫu số: AI chia cho mọi người có `video_opened` (584), trong đó **164 người mở video mà không phát đoạn nào**; nhóm chia cho 446 người có dấu vết học tập (N2). AI còn bỏ nhóm `(không ghi)`, nhóm giữ (N1). | Cùng luật "xem hết" nên tử số đúng như nhau. Nhóm đúng hơn theo tiêu chí **mẫu số chung**: mọi thẻ KPI chia cho cùng 446 người, nên so được với nhau; mẫu số của AI đổi theo từng câu (584 ở câu 1, 589 ở câu 2). Số 34% của AI vẫn đúng nếu câu hỏi là "trong những người đã bấm mở video". |
| % người học dùng trợ giảng AI | **35%** (205/589) | **39,9%** người hoạt động có ≥ 1 tin tự viết (178/446); tính cả tin bấm nút: 46,6% (208/446) | Tử số của AI (205) tính cả tin bấm nút, nên gần với 208 của nhóm khi cũng tính tin bấm nút. Mẫu số của AI (589) là mọi người có bất kỳ dòng log nào, kể cả chỉ mở app hay mở video mà không học; nhóm chỉ tính người có dấu vết học tập. | Nhóm đúng hơn theo tiêu chí **tách tin bấm nút**: AI không tách 539 tin bấm nút khỏi tin tự viết, nên "dùng trợ giảng" của AI gồm cả người chỉ bấm nút giải thích slide. AI đúng ở chỗ nêu rõ khoảng thời gian, bỏ `dev` và không tính tin của bạn học AI. |

Tiêu chí đối chiếu: mẫu số (2.115 tài khoản hay 446 người hoạt động), dùng `video_ended` hay phần đã phát, có gộp đoạn trùng không, có bỏ 539 tin bấm nút và tài khoản `dev` không, có nêu khoảng thời gian không.
