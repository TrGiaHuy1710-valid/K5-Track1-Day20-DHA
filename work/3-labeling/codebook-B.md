# Bộ nhãn B · Người học cần gì khi nhắn AI

Cách lấy 50 tin (đã lọc gì, chọn ngẫu nhiên thế nào): Theo đúng ngã rẽ N1 của nhóm, lọc bỏ `dev` và `labcoach-k3` khỏi `05_tutor_chat.csv` (còn 2.079 tin), sau đó lấy mẫu ngẫu nhiên 50 tin với `random.seed(123)`.

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào |
|---|---|---|---|---|
| `giai_thich_khai_niem` | Hỏi để hiểu một khái niệm, thuật ngữ, công thức hoặc đoạn nội dung cụ thể trong bài giảng (kể cả bấm nút giải thích đoạn slide). | `T00256` | `T01229` | Dễ nhầm với `tom_tat_tong_hop`: `giai_thich_khai_niem` hỏi vào 1 ý/thuật ngữ cụ thể, còn `tom_tat_tong_hop` yêu cầu khái quát cả phần hoặc cả bài. |
| `tom_tat_tong_hop` | Nhờ tóm tắt toàn bộ video, một phần bài học hoặc hệ thống lại các ý chính. | `T00198` | `T00013` | Dễ nhầm với `giai_thich_khai_niem`: chọn `tom_tat_tong_hop` khi người học muốn bức tranh tổng thể ("tóm tắt", "bài này giảng gì"). |
| `ho_tro_lam_bai` | Hỏi gợi ý, kiểm tra đáp án hoặc giải thích vì sao sai/đúng khi đang làm câu hỏi hoặc mini lab. | `T01224` | `T01493` | Dễ nhầm với `giai_thich_khai_niem`: chọn `ho_tro_lam_bai` khi câu hỏi gắn với một câu trắc nghiệm, bài tập hoặc tình huống làm bài cụ thể. |
| `trao_doi_phan_bien` | Trả lời câu hỏi ngược của bạn học AI, nêu quan điểm riêng hoặc kiểm chứng lại suy luận của bản thân. | `T00785` | `T01328` | Dễ nhầm với `ho_tro_lam_bai`: `trao_doi_phan_bien` mang tính thảo luận mở/kiểm chứng hiểu biết với AI, không phải xin gợi ý giải một câu bài tập. |
| `dinh_huong_he_thong` | Hỏi về cách dùng lớp học, các bạn AI, hoặc nói chuyện ngoài bài học / thử phá hệ thống. | `T00034` | `T00261` | Dễ nhầm với `khac`: chọn `dinh_huong_he_thong` khi câu có nội dung/yêu cầu rõ ràng về hệ thống hoặc ngoài bài; câu chào hỏi cụt lủn mới xếp vào `khac`. |
| `khac` | Chào hỏi ngắn, cảm thán hoặc tin quá ngắn chưa thể hiện nhu cầu học tập hay hệ thống cụ thể. | `T01921` | `T00221` | Dễ nhầm với `dinh_huong_he_thong`: chỉ xếp vào `khac` khi không có yêu cầu hay chủ đề rõ ràng. |

Nhãn "khác" chiếm bao nhiêu % trong 50 tin: **4%** (2 / 50 tin: `T01921`, `T00221`).
