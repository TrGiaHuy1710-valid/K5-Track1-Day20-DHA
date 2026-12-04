# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| Đăng nhập và mở một màn trong app | `02_app_sessions.csv`: `logged_in`, `view_opened` | `ma_hv`, `thoi_gian`, `su_kien`, `man_hinh` | Cho biết tài khoản đã đăng nhập và mở màn nào; không chứng minh người học đã đọc hoặc hiểu nội dung trên màn. |
| Mở video bài giảng | `04_video_events.csv`: `video_opened` | `ma_hv`, `video`, `thoi_gian`, `mo_tu_giay` | Cho biết video được mở và vị trí bắt đầu; không chứng minh người học thực sự tập trung xem. |
| Xem, dừng hoặc chuyển tab video | `04_video_events.csv`: `video_segments_flushed` | `cac_doan_da_xem`, `ma_hv`, `video` | Cho biết những đoạn trình phát ghi nhận đã chạy; cần gộp các đoạn trùng, và vẫn không biết người học có chú ý hay không. |
| Hỏi Snoop một câu | `05_tutor_chat.csv`: một dòng tin người học gửi và câu AI trả lời | `ma_tin`, `kenh`, `kieu`, `cau_hoc_vien_viet`, `cau_ai_tra_loi` | Cho biết người học gửi tin gì và AI trả lời gì; không tự chứng minh câu trả lời chính xác hoặc người học đã hiểu. |
| Viết một ý trong Sổ hiểu bài và nhờ nhận xét | `07_notebook_entries.csv`; có thể đối chiếu `08_notebook_events.csv`: `so_hieu_bai_reviewed` | `module`, `y_chinh`, `che_do`, `so_lan_nho_nhan_xet` | Cho biết người học đã lưu ý chính và có nhờ Snoop nhận xét; không chắc bản viết thể hiện mức hiểu sâu nếu chưa xem nội dung theo tiêu chí. |
| Trả lời một bạn học AI | `05_tutor_chat.csv`: tin có `kieu` là `reply` | `kieu`, `dang_tra_loi_loi_ai_ma`, `cau_hoc_vien_viet` | Cho biết người học gửi tin trả lời; cần xem ngữ cảnh để hiểu đó có phải câu trả lời có ý nghĩa hay chỉ là phản hồi ngắn. |

**Câu hỏi Snoop và câu trả lời** (ảnh chụp): ![](./img/snoop-1.png)

**Câu hỏi thật trên app:** *"Theo thầy thì trong phần này nên đánh giá thế nào để sử dụng HITL để giảm thiểu rủi ro lớn nhất khi giao quyền cho agent"*

**Câu trả lời đó có giúp bạn hiểu không, vì sao:**  
**Có.** Snoop trả lời đúng trọng tâm cách đặt Human-in-the-Loop (HITL) an toàn gồm 4 cơ chế cụ thể: dựng màn duyệt từ hành động thật của tool kèm nguồn gốc giá trị, tránh "duyệt mù" câu tóm tắt do model tự viết, chốt & lấy hash mô tả hành động trước khi lên màn, và tính gánh nặng duyệt / đặt trần số lần duyệt mỗi ticket; đồng thời dẫn đúng mốc bài giảng Phần 5 (`02:58`–`03:22`) kèm nút nhảy nhanh tới từng đoạn video.

## Core Action Card (Bước 2)

**Core job của người học:** Chuẩn bị trước buổi học để hiểu bài và có thể tham gia học chủ động hơn.

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | Người học chuẩn bị một nội dung bài học trước buổi lớp, bằng cách xem và xử lý các ý chính; hoàn thành khi có thể tự trình bày lại điều đã học hoặc xác định rõ điều còn chưa hiểu. | Có bằng chứng người học xử lý nội dung, chẳng hạn xem các phần bài và tự viết lại ý chính. Đây chỉ là dấu hiệu gần đúng, không phải bằng chứng chắc chắn rằng đã hiểu. | Mở app hoặc mở bài chỉ là bắt đầu; giá trị là sự chuẩn bị và hiểu biết người học mang đến buổi học. |
| Xem video | Người học xem nội dung của một bài đến mức đủ để nắm các ý chính; có thể trả lời câu hỏi trong bài hoặc ghi lại điều chưa hiểu. | Các đoạn video đã xem, kết hợp với việc trả lời câu hỏi hoặc ghi lại ý chính. | `video_opened` chỉ xác nhận video được mở. Kể cả `video_ended` cũng chưa chắc chứng minh người học chú ý hoặc hiểu. |
| Trợ giảng AI | Người học hỏi Snoop về một điểm chưa hiểu, tiếp nhận giải thích, rồi có thể tự trả lời hoặc diễn đạt lại điểm đó. | Người học thể hiện được cách hiểu sau lượt hỏi đáp; log tin nhắn chỉ là dấu hiệu thay thế gần nhất nếu không có đo lường hiểu biết trực tiếp. | “AI đã trả lời” là output. Chỉ gửi câu hỏi cũng chưa cho biết vấn đề đã được giải quyết. |
| Sổ hiểu bài | Người học tự viết lại ý chính bằng lời của mình, xem nhận xét và chỉnh sửa hoặc ôn lại khi cần. | Một ý được viết lại và người học sử dụng nhận xét để cải thiện hoặc củng cố cách hiểu. | Mở sổ hay bấm nhờ nhận xét chỉ là thao tác; giá trị nằm ở việc người học tự xử lý và củng cố kiến thức. |

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action **chuẩn bị và xử lý nội dung bài học** thường xảy ra **theo nhịp học hoặc trước buổi học**, vì người học cần chuẩn bị cho từng nội dung/buổi lớp chứ không nhất thiết cần mở app mỗi ngày. Vì vậy nhịp đo hợp có thể là **theo ngày học hoặc theo tuần học**, không mặc định là DAU. Cần đối chiếu với lịch học và phân bố ngày truy cập trong data trước khi chốt.

**Quan sát từ `02_app_sessions.csv`:**  
Trong `02_app_sessions.csv` (1.939 `session_started` từ 583 tài khoản, giai đoạn `2026-10-06` đến `2026-11-30`), lưu lượng tập trung vào đầu và giữa/cuối tuần làm việc (Thứ 2: 440 phiên, Thứ 3: 382 phiên, Thứ 6: 325 phiên) và giảm vào cuối tuần (Thứ 7: 163, Chủ nhật: 112); khung giờ phổ biến nhất là 8–9h sáng, 14h chiều và 22–23h tối. Số ngày hoạt động/người có trung vị = 1 ngày (p75 = 3 ngày, tối đa = 22 ngày), các màn mở nhiều nhất là `classroom` (484), `courses` (430) và `home` (358). *(Lưu ý: đây chỉ là quan sát dấu vết truy cập trên data, không tự kết luận người học đã học hiệu quả.)*
