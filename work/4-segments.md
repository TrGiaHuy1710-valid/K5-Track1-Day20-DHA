# Chặng 4 · Phân nhóm, pro user, trả lời sếp

*(Tính trên đúng tập **446 người hoạt động** trong khoảng `07/10–30/11/2026` theo quy ước N1–N3 của Chặng 2: đã lọc `dev` và `labcoach-k3`, ngưỡng xem hết video `≥ 90%`.)*

## Định nghĩa nhóm

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---|---|
| **Ghé qua** | Chỉ có 1 ngày hoạt động học tập (`learning_days == 1`) và `0` video xem hết (`≥ 90%`) | 179 | 40.1% |
| **Học đều** | Không thuộc nhóm Pro, và (`learning_days ≥ 2` hoặc xem hết `≥ 1` video) | 220 | 49.3% |
| **Học chủ động (Pro)** | `learning_days ≥ 3` và (`self_typed_chats ≥ 5` hoặc `notebook_entries ≥ 2`) | 47 | 10.5% |

Đã kiểm nhóm pro user không lẫn tài khoản test, UAT, nội bộ: Toàn bộ 47 pro user đều thuộc lớp học thật (`46` người lớp `AI20K Level 3-4` tạo ngày `05/11/2026` và `1` người lớp `3B` tạo ngày `10/09/2026`), không có tài khoản nào thuộc `dev`, `labcoach-k3` hay `(không ghi)`.

## So sánh ba tính năng giữa các nhóm

| Nhóm | Video (số video xem hết…) | Trợ giảng AI (tin tự viết, trả lời bạn học AI…) | Sổ hiểu bài |
|---|---|---|---|
| **Ghé qua** (179) | TB **0.0** video xem hết (0.0% đạt ≥1 video) | TB **0.9** tin tự viết; **0.0** lượt trả lời bạn học AI | **3.4%** có viết ít nhất 1 ý |
| **Học đều** (220) | TB **6.2** video xem hết (**70.5%** đạt ≥1 video) | TB **1.6** tin tự viết; **0.2** lượt trả lời bạn học AI | **5.0%** có viết ít nhất 1 ý |
| **Học chủ động (Pro)** (47) | TB **14.1** video xem hết (**89.4%** đạt ≥1 video) | TB **13.3** tin tự viết; **2.7** lượt trả lời bạn học AI | **19.1%** có viết ít nhất 1 ý |

## Chân dung 4 pro user (mỗi người đọc 2)

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| `HVFE6ABE` | 13 ngày học trong khung (`10/11–24/11`), học rải sáng–trưa–tối muộn | Hoàn thành 53 video, viết 19 ý Sổ hiểu bài; hỏi sâu gốc rễ bài toán (`T00830`), hiệu ứng tâm lý (`T00832`) | 51 tin: `bam_nut`: 28, `tu_hoi`: 17, `hoi_sau`: 3, `neu_y_rieng`: 2, `dap_ngan`: 1 | **Sâu thật:** kết hợp xem video, viết sổ và tự hỏi đào sâu (`T00831`) | Chủ yếu **để hiểu** bản chất và xin ví dụ thực tế | **3/5 đạt:** `T00830`, `T00831`, `T00902` rõ và gợi mở; **2/5 lỗi (`T00833`, `T00834`)** từ chối nhầm vì gắn sai ngữ cảnh bài giới thiệu lớp | Nguyễn Thành Tâm |
| `HV2CCF09` | 4 ngày học (`11/11–15/11`), khung sáng (9–10h) và tối (22–23h) | Hoàn thành 21 video; hỏi & phản biện nhiều ở Day 3 về Agent và Day 5 về lỗi AI | 38 tin: `neu_y_rieng`: 19, `dap_ngan`: 11, `tu_hoi`: 8 | **Rất sâu:** 50% tin là `neu_y_rieng`, tự diễn đạt lại cơ chế (`T00981`) | **Để hiểu** & tự kiểm chứng suy luận | **5/5 đạt:** Snoop và bạn học AI chỉ đúng điểm thiếu ("hụt phần quan sát" ở `T00981`, giải thích ngưỡng vòng lặp ở `T00980`) | Nguyễn Thành Tâm |

## So với số đông
Nhóm **Học chủ động (Pro)** chỉ chiếm **10.5%** người hoạt động (`47 / 446`), nhưng hoàn thành trung bình **14.1** video (gấp **2.3 lần** nhóm Học đều với 6.2 video), tự viết **13.3** tin AI (gấp **8.3 lần** nhóm Học đều) và viết Sổ hiểu bài gấp **3.8 lần** (**19.1%** vs **5.0%**). Điểm khác biệt cốt lõi không chỉ là "hỏi nhiều" mà là dùng AI để **tự diễn đạt lại và kiểm chứng hiểu biết** thay vì chỉ tra cứu định nghĩa.

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)
1. **Pro user dùng AI như người phản biện để tự kiểm chứng cách hiểu:** Cả `HV2CCF09` (`T00981`: tự diễn đạt cơ chế agent + vòng lặp để nhờ AI soát lỗi) và `HV949369` (`T00660`, `T00662`: tự tóm tắt AI/ML/DL và 3 loại AI để AI chỉnh chỗ lệch) đều chủ động nêu cách hiểu riêng và nhận phản hồi sửa lỗi ngay trong lúc học.
2. **Trợ giảng AI còn lỗi "từ chối nhầm ngữ cảnh" (false refusal) với người học nghiêm túc:** `HVFE6ABE` hỏi tiếp ví dụ ở Day 2 (`T00833`, `T00834`) bị Snoop từ chối do grounding nhầm sang bài giới thiệu lớp; tương tự `HVDEC27B` hỏi khái niệm (`T01963`) bị từ chối vì hệ thống tưởng đang làm quiz, rồi câu sau (`T01966`) lại trả lời bình thường.

**Đề xuất cho sản phẩm:** Sửa lỗi grounding / quiz-lock của Snoop để không từ chối nhầm câu hỏi khái niệm hợp lệ, và thêm gợi ý **"Tự diễn đạt lại ý vừa xem để Snoop chấm"** dưới video nhằm nhân rộng hành vi học sâu của Pro user sang nhóm Học đều.

**Sự kiện còn thiếu:** Thiếu log **kết quả đúng/sai của Checkpoint, Quiz giữa bài và Mini lab** theo từng người học nên chưa đo trực tiếp được mức độ hiểu bài sau khi dùng video và AI.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận:** **Có tín hiệu tích cực ở nhóm học đều & pro user, và tính năng AI đáng đầu tư tiếp có chọn lọc**, nhưng **chưa đủ chứng cứ khẳng định trực tiếp về mức hiểu bài** vì log thiếu điểm Checkpoint/Quiz.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **44.8%** cặp `(người × video)` hoàn thành `≥ 90%`, và **34.1%** quay lại học ở tuần kế tiếp (`W+1`) | Tỷ lệ cặp phát đoạn duy nhất `≥ 90%` `do_dai_giay`; tỷ lệ người có dấu vết học tập ở tuần tiếp theo | 4.537 cặp video / 381 người đủ điều kiện tuần `05/10–16/11` |
| **39.9%** người hoạt động tự viết câu hỏi AI, nhưng chỉ **6.0%** tin mẫu 300 đạt mức đào sâu/kiến tạo (`hoi_sau` + `neu_y_rieng`) | Người có `≥ 1` tin tự viết (bỏ 24.4% tin bấm nút); tỷ lệ nhãn sâu trên mẫu 300 tin | 446 người hoạt động (`07/10–30/11`) / 300 tin mẫu |
| **12.1%** người hoạt động từ 17/11 viết Sổ hiểu bài, và nhóm **Pro (10.5%)** xem hết TB **14.1** video | Người viết `≥ 1` ý trong `07_notebook_entries.csv`; nhóm `learning_days ≥ 3` và tự viết `≥ 5` tin hoặc `≥ 2` ý sổ | 214 người hoạt động từ `17/11` / 446 người hoạt động |

**Một đề xuất cho đội sản phẩm:** Đầu tư vào **chất lượng phản hồi chủ động** (khắc phục lỗi Snoop từ chối nhầm ở `T00833`/`T01963`, bổ sung gợi ý tự diễn đạt lại ý chính thay vì chỉ để nút bấm hỏi thụ động) và tối ưu đoạn mở đầu video để giảm tỷ lệ rơi rụng.

**Một điều tracking còn thiếu:** Bổ sung bảng log **điểm số / kết quả đúng-sai lần đầu của Checkpoint và Mini lab** để nối trực tiếp hành vi xem video và chat AI với **outcome hiểu bài thật sự**.
