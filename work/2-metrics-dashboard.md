## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | Activation | Trong 7 ngày kể từ lần đầu mở màn Lớp học AI, người học xem ít nhất 50% độ dài riêng biệt của một video **hoặc** viết ít nhất một ý trong Sổ hiểu bài. | `02_app_sessions.csv`: `ma_hv`, `thoi_gian`, `su_kien`, `man_hinh`; `04_video_events.csv`: sự kiện và các đoạn đã xem; `07_notebook_entries.csv`: `ma_hv`, `hoc_vien_viet` | Outcome gần đúng | Đo người học đã bắt đầu học nội dung, không chỉ tạo tài khoản hay đăng nhập. Đây là proxy, không chứng minh họ đã hiểu bài. |
| 2 | Tỷ lệ hoàn thành video | Số cặp người học × video có ít nhất 90% thời lượng được xem, chia cho tổng số cặp người học × video có mở video. Gộp đoạn trùng khi tính thời lượng. | `04_video_events.csv`: `ma_hv`, `video`, `su_kien`, `cac_doan_da_xem`; `03_videos.csv`: `video`, `do_dai_giay` | Output / tín hiệu học tập | Cho biết người học đi được bao xa trong bài giảng; không đồng nghĩa với tập trung hay hiểu bài. |
| 3 | Người học hỏi trợ giảng AI | Số người học hoạt động có ít nhất một câu hỏi tự viết cho Snoop, chia cho số người học hoạt động trong cùng kỳ. Tạm ghi nhận đây là số sơ bộ; cần áp dụng bộ nhãn để loại câu do app tự điền. | `05_tutor_chat.csv`: `ma_hv`, `kenh`, `kieu`, `cau_hoc_vien_viet` | Output | Đo mức sử dụng trợ giảng. Không dùng số câu hỏi làm bằng chứng trực tiếp rằng AI đã giải quyết được vấn đề. |
| 4 | Có dấu hiệu hỏi lại | Trong số người học hỏi AI về bài tập, tỷ lệ có lượt hỏi tiếp về cùng câu/bước. Diễn giải thận trọng: hỏi lại có thể do bài khó, câu trả lời chưa rõ hoặc người học đang đào sâu. | `05_tutor_chat.csv`: `ma_hv`, `dang_lam_bai`, `lan_hoi_thu_ve_cung_cau` | Chỉ số canh chừng | Giúp kiểm tra liệu tăng sử dụng AI có đi kèm dấu hiệu người học vẫn cần hỏi tiếp hay không; không tự kết luận AI trả lời kém. |
| 5 | Người học viết trong Sổ hiểu bài | Số người học có ít nhất một ý do mình viết, chia cho số người học hoạt động từ ngày Sổ hiểu bài ra mắt. Không tính riêng việc mở tab là đã sử dụng có giá trị. | `07_notebook_entries.csv`: `ma_hv`, `che_do`, `hoc_vien_viet`; ngày ra mắt đối chiếu trong mô tả data | Output / tín hiệu học tập | Đo hành vi tự diễn đạt lại kiến thức; cần xem đây là dấu hiệu gần đúng, không phải phép đo chắc chắn về mức độ hiểu. |
| 6 | Retention theo tuần học | Trong nhóm người học có hoạt động học tập ở tuần đầu quan sát được, tỷ lệ có hoạt động học tập ở tuần kế tiếp. Hoạt động học tập được định nghĩa là xem video hoặc gửi tin cho trợ giảng hoặc viết ý trong Sổ hiểu bài. | `04_video_events.csv`, `05_tutor_chat.csv`, `07_notebook_entries.csv`; nối theo `ma_hv` và ngày/giờ | Outcome gần đúng | Phản ánh người học có quay lại học hay không. Không dùng số phiên đăng nhập đơn thuần làm bằng chứng họ tiếp tục nhận giá trị. |
| 7 | Người học có dấu hiệu chuẩn bị bài | Số người học trong tuần có ít nhất một video đạt ngưỡng xem đã chọn **hoặc** viết ít nhất một ý trong Sổ hiểu bài. Theo dõi theo tuần; đây là North Star tạm thời cho giá trị học tập có thể đo bằng log. | `04_video_events.csv`, `03_videos.csv`, `07_notebook_entries.csv`; nối theo `ma_hv`, video và ngày/tuần | Outcome gần đúng | Gần với mục tiêu giúp người học chuẩn bị trước buổi học hơn số lượt mở app hay số câu AI trả lời. Log không đo trực tiếp việc hiểu bài. |

**Activation:** lần đầu mở màn Lớp học AI · đạt một hành vi học tập có ý nghĩa như định nghĩa ở metric 1 · trong 7 ngày kể từ lần đầu mở màn đó.

**Retention (6 thành phần):**
1. **Ai:** người học thuộc nhóm lớp hợp lệ sau khi nhóm kiểm tra và lọc tài khoản test/UAT.
2. **Mốc bắt đầu:** tuần đầu tiên có hoạt động học tập quan sát được.
3. **Hành vi tính là quay lại:** có xem video, gửi tin cho trợ giảng AI hoặc viết ý trong Sổ hiểu bài.
4. **Nhịp:** theo tuần học.
5. **Kỳ đo:** tuần kế tiếp sau tuần đầu có hoạt động.
6. **Mẫu số:** người học đủ điều kiện và có dữ liệu quan sát cho cả tuần bắt đầu lẫn tuần kế tiếp.

**North Star:** số người học mỗi tuần có ít nhất một dấu hiệu chuẩn bị bài (metric 7).  
**Chỉ báo sớm:** tỷ lệ người học hoạt động xem ít nhất 50% một video hoặc viết một ý.  
**Chỉ số canh chừng:** tỷ lệ người học đang làm bài phải hỏi lại về cùng câu/bước; cần diễn giải cùng ngữ cảnh, không xem là bằng chứng AI sai.

## Ba giả thuyết

1. Người học xem được nhiều nội dung video hơn thì có khả năng viết ý trong Sổ hiểu bài cao hơn, vì họ có thêm cơ hội tiếp nhận và tự diễn đạt lại kiến thức.
2. Người học hỏi Snoop về một đoạn bài giảng có thể xem video lâu hơn hoặc quay lại học nội dung đó, vì câu hỏi phát sinh khi họ gặp điểm chưa rõ. Data chỉ cho thấy mối liên hệ, không chứng minh AI gây ra việc quay lại.
3. Người học có hành vi học tập chủ động trong một tuần có khả năng quay lại ở tuần sau cao hơn người chỉ đăng nhập hoặc mở app, vì họ có thể đã nhận được giá trị từ việc chuẩn bị bài.
