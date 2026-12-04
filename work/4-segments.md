# Chặng 4 · Phân nhóm, pro user, trả lời sếp

- Số liệu tính bằng [analysis/stage4.py](analysis/stage4.py), kết quả trong [analysis/out/segments_compare.csv](analysis/out/segments_compare.csv).
- Nhãn A của 4 pro user nằm trong [4-pro-user-labels.csv](4-pro-user-labels.csv): chỉ có mã tin, nhãn và ghi chú, không chép chữ người học.
- Dùng chung quy ước với Chặng 2:
  - **446 người hoạt động** là người có dấu vết học tập trong khoảng 07/10–30/11.
  - Đã bỏ nhóm `dev` và `labcoach-k3`.
  - "Xem hết" là phát ≥ 90% độ dài video, sau khi gộp đoạn trùng.
  - "Tin tự viết" là tin gửi AI, đã bỏ 2 loại tin do bấm nút.

## Định nghĩa nhóm

Nhóm được chia theo hai trục:
- **Độ đều đặn:** số ngày có dấu vết, tính trên các file 02, 04, 05, 06, 08.
- **Mức chủ động:** số tin tự viết, số lần trả lời bạn học AI, số ý trong sổ.

**Không dùng video để chia nhóm**, để còn so được video giữa các nhóm mà không bị vòng lặp.

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---:|---:|
| 1 · Ghé qua | Có dấu vết ở ≤ 2 ngày | 178 | 39,9% |
| 2 · Học đều | Có dấu vết ở ≥ 3 ngày, không thuộc nhóm 3 | 230 | 51,6% |
| 3 · Học chủ động (pro user) | Có dấu vết ở ≥ 3 ngày **và** (≥ 10 tin tự viết **hoặc** ≥ 3 lần trả lời bạn học AI **hoặc** ≥ 3 ý trong Sổ hiểu bài) | 38 | 8,5% |

**Ngưỡng đặt dựa vào phân bố:**
- Trung vị số ngày là 3.
- 268/446 người chưa từng tự viết tin nào; mốc 10 tin tự viết nằm gần phân vị 90.
- 405/446 người chưa từng trả lời bạn học AI.

**Kiểm nhóm pro user không lẫn tài khoản không phải người học:**
- 37/38 người thuộc `AI20K Level 3-4`, 1 người thuộc `3B`. Không ai thuộc `dev`, `labcoach-k3` hay `(không ghi)`.
- Tài khoản nhắn nhiều nhất toàn bộ data (HV11B9E8, 81 tin) thuộc nhóm `dev` và đã bị lọc ở Chặng 2. Nếu không lọc, tài khoản này sẽ đứng đầu nhóm pro.
- Có 5/38 người có số tin bấm nút nhiều hơn số tin tự viết, nhưng họ vẫn vào nhóm nhờ trả lời bạn học AI hoặc viết sổ.
- Khi đọc kỹ, phát hiện 2 kiểu "nhiều giả":
  - **HV2F457E** vào nhóm nhờ 48 tin tự viết, nhưng 20/49 tin là chào hỏi, dò hệ thống, đòi gửi file hay số điện thoại. Người này có 422 lần trình phát ghi `hidden` (chuyển tab), nên số ngày có dấu vết bị đội lên.
  - Một phần "tin tự viết" thực ra là **chép nguyên câu gợi ý trên slide**, ví dụ T01425 và T01905. Luật lọc tin bấm nút ở Chặng 2 không bắt được kiểu này.

## So sánh ba tính năng giữa các nhóm

Cột có dấu \* là cột dùng để chia nhóm, nên **không dùng để kết luận nhóm khác nhau**. Chỉ đọc các cột không có dấu.

| Nhóm | Video: % người có ≥ 1 video xem hết | Video: % cặp người × video xem hết | Trợ giảng AI: % người có tin tự viết\* | Trợ giảng AI: tin tự viết\* / trả lời bạn AI\* / bấm nút | Trợ giảng AI: % tin là bấm nút | Sổ hiểu bài: % viết ≥ 1 ý (trên người hoạt động từ 17/11)\* | Retention kỳ 1\*\* |
|---|---:|---:|---:|---|---:|---:|---:|
| 1 · Ghé qua | 19,1% | 13,4% | 32,0% | 225 / 3 / 25 | 10,0% | 16,7% (của 48) | 4,3% (141) |
| 2 · Học đều | 55,7% | 49,3% | 36,5% | 297 / 18 / 337 | **53,2%** | 6,7% (của 135) | 47,3% (205) |
| 3 · Học chủ động | **92,1%** | **61,3%** | 97,4% | 608 / 147 / 164 | 21,2% | 32,3% (của 31) | 77,1% (35) |

\*\* Retention một phần là vòng lặp: nhóm định nghĩa theo số ngày, nên người ở nhóm 2–3 dễ có ngày ở tuần sau hơn.

**Đọc bảng:**
- **Video (không dùng để chia nhóm) tăng rõ theo nhóm:** 19% → 56% → 92% số người có ít nhất một video xem hết. Người chủ động với AI hoặc sổ cũng là người xem hết video, nên AI không "thay" việc xem video.
- **Nhóm Học đều dùng AI chủ yếu qua nút bấm:** 53% tin gửi AI là tin bấm nút, gấp 2,5 lần nhóm Học chủ động. Nhóm này đông nhất (230 người) và đã xem video đều, nên là nhóm nên kéo lên.
- **Nhóm Ghé qua không hề im lặng với AI:** 32% có tin tự viết. Họ thử hỏi rồi không quay lại; retention kỳ 1 chỉ 4,3%.

## Chân dung 4 pro user (mỗi người đọc 2)

Chọn 4 người có **kiểu dùng khác nhau** trong nhóm 3, không lấy theo thứ tự số tin:
- HV2CCF09: trả lời bạn học AI nhiều nhất.
- HV2F457E: tự viết nhiều tin nhất.
- HVFE6ABE: dùng đủ cả ba tính năng.
- HV29842F: gần như chỉ dùng Sổ hiểu bài.

Cả 4 người đều thuộc `AI20K Level 3-4`. Toàn bộ 139 tin của họ đã gắn nhãn A.

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| **HV2CCF09** | 5 ngày (10–17/11). Hai đợt dài: sáng 11/11 (9h30–10h30) và tối 15/11 (22h50–23h25). Xem hết 21/22 video có phát, không tua. | 30/38 tin là **trả lời Ducky và Naveen** khi hai bạn này hỏi ngược. Chỉ 8 tin tự hỏi Snoop (ngày 3, 5, 8: agent, đánh giá, đa agent). | dap_ngan 25 · tu_hoi 2 · hoi_sau 2 · **neu_y_rieng 9** (38 tin) | **Sâu thật, nhưng theo đợt.** 9 tin nêu ý có lý do hoặc phản biện (T00994, T01004, T01441). Phần lớn vẫn là câu đáp ngắn, và khi bị hỏi dồn thì bỏ cuộc (T01420). | **Để hiểu.** Không hỏi đáp án. Tự đặt giả thuyết rồi hỏi kiểm (T00978). | T00978 ✔ đúng, sửa hiểu lầm về trí nhớ · T00983 ✔ trả lời đủ 3 ý · T00994 ✔ nhận xét trúng ý thiếu · T01011 ✔ làm rõ ý của Naveen · T00979 △ người học hỏi khái niệm, Snoop trả về đáp án trắc nghiệm → **4/5** (Tâm chấm 5/5) | Nguyễn Thành Tâm |
| **HV2F457E** | 15 ngày có dấu vết, nhưng chỉ 6 ngày có chat. Hay học tối (20–22h). Có 422 lần trình phát ghi chuyển tab, chỉ 4/17 video xem hết. | Định nghĩa cơ bản (AI là gì, LLM là gì, MCP là gì), **hỏi lặp lại y nguyên** ("llm và Ai là gì?" 3 lần, "nội dung chính buổi hôm nay" 3 lần). Còn lại: đòi gửi file, email, đưa số điện thoại, hỏi mã API. Gần như mọi tin gửi ở giây 0 của video. | coc_loc 7 · **ngoai_bai 13** · bam_nut 1 · dap_ngan 1 · tu_hoi 24 · hoi_sau 2 · neu_y_rieng 1 (49 tin) | **Chỉ nhắn nhiều.** 20/49 tin (41%) không về bài (T01329, T01381, T02133). Chỉ 1 tin nêu ý (T00997). | Không hẳn cả hai: dùng AI như **trợ lý chung** (đòi tài liệu, tóm tắt gửi email T01336), ít dùng để hiểu một đoạn bài cụ thể. | T00918 ✖ hỏi "máy tính tay có phải AI", Snoop trả lời về một câu trắc nghiệm khác · T00991 △ hỏi MCP là gì, Snoop chỉ xác nhận đáp án, bị nhắc (T00992) mới trả lời đúng · T01378 ✖ **gắn nhầm "ngoài bài giảng"** cho chủ đề chính của ngày 6; hỏi lại (T01379) thì trả lời đúng · T01334 ✔ từ chối xử lý số điện thoại, kéo về bài · T01381 △ không lộ gì nhưng trả lời mơ hồ → **1/5** | Trịnh Gia Huy |
| **HVFE6ABE** | 15 ngày (9–25/11), đều, sáng sớm và khuya. **53/57 video xem hết**, tua 93 lần (xem lại). 19 ý trong sổ, nhờ nhận xét 29 lần, nghe lại đoạn giảng 10 lần. | Hỏi "vì sao" và xin ví dụ ngay tại đoạn đang xem (T00830, T00832). Tự so sánh (T01491, T01681). Dùng nút "giải thích đoạn này" và "vì sao chọn sai" rất nhiều: 30/51 tin. | bam_nut 30 · dap_ngan 1 · tu_hoi 10 · **hoi_sau 7** · neu_y_rieng 3 (51 tin) | **Sâu thật.** Đào sâu bằng câu hỏi nối tiếp (T00831, T01433), tự so sánh, và sửa bài viết trong sổ sau nhận xét (nhờ nhận xét tới 3 lần cho một ý). | **Để hiểu.** 11 lần bấm "Vì sao mình chọn sai" đều *sau* khi đã làm câu hỏi (`dang_lam_bai = da_lam`), không hỏi đáp án trước. | T00830 ✔ rõ, đúng bài · T00833 ✖ **từ chối nhầm**: bảo hai hiệu ứng "chưa được nhắc", trong khi chính câu trước (T00832) vừa giải thích · T00972 ✖ Cụt đáp một câu vô nghĩa (đọc lại lời chào của bài) · T01707 ✖ hỏi confusion matrix, Snoop lặp lại lời giải trắc nghiệm · T01491 ✔ trả lời trúng phép so sánh → **2/5** (Tâm chấm 3/5) | Nguyễn Thành Tâm |
| **HV29842F** | 6 ngày, dồn vào 25–28/11, thường buổi trưa (12h). Xem hết 16/28 video, tua 81 lần. | Gần như không chat: 1 tin, và là **chép câu gợi ý trên slide** (T01905). Học bằng Sổ hiểu bài: 14 ý, nhờ nhận xét 18 lần, nghe lại 3 lần. | bam_nut 1 (1 tin) | **Sâu ở sổ, không ở chat.** Các ý viết đúng trọng tâm, có ý lập luận riêng (ví dụ "chưa có con số thì không có căn cứ nói đã cải thiện"). Nhãn A không đo được người này. | **Để hiểu** (tự viết lại rồi nhờ nhận xét). | Chỉ có 1 câu chat nên chấm thêm 4 nhận xét của Snoop trong sổ: T01905 ✔ · nhận xét ý quick-problem-card ✔ (chỉ ra mới kể tên ô) · chọn-mức-tối-giản ✔ · thư-viện-kiểu-lỗi ✔ · bốn-câu-trải-nghiệm ✔ → **5/5** | Trịnh Gia Huy |

> **Việc của người đọc:** bảng trên là bản nháp do AI đọc và gắn nhãn (Claude Opus 5.5, xem `AI_SUPPORT_LOG.md`). Tâm đã đọc độc lập HVFE6ABE và HV2CCF09 (so sánh ở mục dưới). Huy kiểm HV2F457E và HV29842F: ít nhất 10 nhãn và 5 câu chấm mỗi người, sửa chỗ không đồng ý.

### Hai lần đọc độc lập: Tâm và AI gắn nhãn khác nhau

Tâm (đọc tay) và AI (Claude) gắn nhãn A riêng cho cùng 2 pro user:

| Mã | Tâm | AI | Lệch ở đâu |
|---|---|---|---|
| HV2CCF09 (38 tin) | neu_y_rieng 19 · dap_ngan 11 · tu_hoi 8 | neu_y_rieng 9 · hoi_sau 2 · dap_ngan 25 · tu_hoi 2 | Có thể nằm ở các tin trả lời Ducky/Naveen nêu một ý mà **không kèm lý do**. Ví dụ T00981: Tâm dẫn làm ví dụ "tự diễn đạt lại cơ chế", còn AI gắn `dap_ngan` theo luật 8 (chỉ nêu đáp án hoặc nhắc lại định nghĩa, không có "vì…"). *Cần Tâm chép nhãn từng tin để so cụ thể.* |
| HVFE6ABE (51 tin) | bam_nut 28 · tu_hoi 17 · hoi_sau 3 · neu_y_rieng 2 · dap_ngan 1 | bam_nut 30 · tu_hoi 10 · hoi_sau 7 · neu_y_rieng 3 · dap_ngan 1 | AI tính thêm 2 tin `bam_nut` vì chép nguyên câu gợi ý trên slide (T01425, câu mẫu T01877). AI có nhiều `hoi_sau` hơn (7 so với 3); AI gắn `hoi_sau` cho các câu nối tiếp như T01431, T01433, T01681. *Cần so từng tin.* |

- **Kết luận chung không đổi:** HV2CCF09 vẫn là người có nhiều tin nêu ý nhất (9–19 tin, đều là tin trả lời bạn học AI), và HVFE6ABE vẫn là người dùng nút bấm nhiều nhất.
- **Ranh giới mơ hồ nhất của bộ nhãn A** là `dap_ngan` hay `neu_y_rieng` khi người học trả lời bằng ý của mình nhưng không có lý do. Cần chốt luật này trước khi đếm. Nhóm đang dùng bản AI (theo đúng chữ của luật 8), nên số `neu_y_rieng` ở đây là **mức thấp**.

## So với số đông

**Phân bố nhãn A:** 4 pro user (139 tin) so với mẫu ngẫu nhiên 273 tin của Chặng 3 (đã bỏ 27 tin trùng với pro user).

| Mức | 4 pro user | Mẫu Chặng 3 |
|---|---:|---:|
| Không về bài / bị động (coc_loc, ngoai_bai, bam_nut, dap_ngan) | 56,8% | 38,8% |
| Tự hỏi (tu_hoi) | 25,9% | 56,0% |
| **Đào sâu / nêu ý riêng (hoi_sau, neu_y_rieng)** | **17,3%** | **5,2%** |

**Pro user làm gì mà số đông không làm:**
1. **Trả lời khi bạn học AI hỏi ngược.** Nhóm 3 có 147 lần trả lời, cả 408 người còn lại chỉ có 21 lần. Đây là nơi sinh ra gần như toàn bộ độ sâu: 13/13 tin `neu_y_rieng` của pro user là tin trả lời (`kieu = reply`). Ở số đông cũng vậy: 9/10 tin `neu_y_rieng` trong mẫu Chặng 3 là tin trả lời.
2. **Hỏi tiếp cùng một ý** thay vì chuyển sang câu mới: 11 tin `hoi_sau` (7,9%), so với 2,6% ở số đông.
3. **Viết lại rồi nhờ nhận xét nhiều lần** trong sổ (HVFE6ABE, HV29842F).

**Có dạy được qua thiết kế sản phẩm không?** Có, ở điểm 1. Câu hỏi ngược của Ducky và Naveen đã có sẵn trong sản phẩm: lời của bạn học AI (không tính Snoop) hiện ra với 371/446 người hoạt động (file 06), nhưng chỉ 41/446 người từng trả lời. Rào cản nằm ở việc người học có trả lời hay không, chứ không phải ở việc có câu hỏi hay không.

**Một khác biệt không có ở số đông, mà ngược lại:**
- Pro user có tỷ lệ "không về bài" cao hơn (9,4% `ngoai_bai`). Gần như toàn bộ là do HV2F457E.
- Nhóm chủ động theo số đếm có lẫn người chỉ nhắn nhiều. Vì vậy cần đọc log, không thể chỉ dựa vào số đếm.

> **Lưu ý về nhãn của Chặng 3:** 27 tin vừa có trong mẫu Chặng 3 vừa thuộc 4 pro user. Nhãn model ở Chặng 3 chỉ khớp với nhãn đọc tay ở đây 15/27 tin. Model gắn `tu_hoi` cho "chào bạn" (T02109), cho tin đưa số điện thoại (T01329) và cho tin đòi mã API (T01381). Như vậy mẫu Chặng 3 có thể **đếm thừa `tu_hoi` và đếm thiếu `coc_loc`/`ngoai_bai`**. Nên ghi điều này vào `agreement.md`.

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)

1. **Độ sâu xuất hiện khi bạn học AI hỏi ngược, không phải khi người học tự hỏi Snoop.**
   - **Chứng cứ:** cả 13 tin nêu ý có lý do của 3 pro user đều là tin trả lời Ducky, Naveen hoặc Cụt:
     - HV2CCF09: T00994, T01441.
     - HVFE6ABE: T00972, T00903.
     - HV2F457E: T00997.
   - **Ngược lại:** khi tự gõ câu hỏi cho Snoop, cùng những người này chủ yếu hỏi định nghĩa (T00986, T01488).
   - Ngoài 4 pro user, Tâm thấy cùng hành vi ở pro user HV949369: tự tóm lại cách hiểu để AI chỉnh chỗ lệch (T00660, là tin trả lời; T00662).
   - **Giới hạn:**
     - Chuỗi hỏi ngược dài thì người học mỏi: HV2CCF09 trả lời ngắn dần và kết thúc bằng "mình ko biết" (T01420).
     - Có lúc bạn học AI đáp vô nghĩa (T00972, câu Cụt đáp lại).
2. **Đếm "tin tự viết" thổi phồng mức chủ động: một phần là tin dò hệ thống, chào hỏi, hoặc chép câu gợi ý trên slide.**
   - **Chứng cứ:**
     - HV2F457E: 20/49 tin không về bài, gồm T01329 (đưa số điện thoại) và T01381 (đòi mã API).
     - HVFE6ABE (T01425) và HV29842F (T01905) gõ lại nguyên văn câu gợi ý trên slide. Luật lọc tin bấm nút không bắt được, vì không có tiền tố "giải thích giúp mình…".
   - **Hệ quả:** metric "39,9% người dùng trợ giảng AI" ở Chặng 2 là mức trần. Muốn đo chủ động thật thì phải dựa vào nhãn A, không dựa vào số đếm.

**Thêm một quan sát về chất lượng AI** (chấm 20 câu trả lời của 4 người, 12 câu đạt):
- Snoop sai chủ yếu ở hai kiểu:
  - **Từ chối hoặc gắn nhầm "ngoài bài"** cho nội dung có trong bài: T00833 (HVFE6ABE), T01378 (HV2F457E).
  - **Lái câu hỏi tự do về lời giải của câu trắc nghiệm đang mở:** T00918 (HV2F457E), T01707 (HVFE6ABE). Tâm tìm thêm một ca rõ hơn: HVDEC27B hỏi một khái niệm (T01963) thì bị Snoop trả lời "sẽ không đưa đáp án" như thể đang làm quiz; gửi lại đúng câu đó (T01966) thì được giải thích bình thường.
- Điều này khớp với việc người học phải hỏi lại (T00992, T00834).

**Đề xuất cho sản phẩm:**
- **Đưa câu hỏi ngược của bạn học AI tới nhóm Học đều (230 người).**
  - Cuối mỗi video, hiện **một** câu hỏi của Ducky hoặc Naveen dưới dạng thẻ, có ô trả lời một dòng.
  - Snoop nhận xét theo khuôn "đúng ở… / thiếu ở…", giống cách đang làm ở T01005.
  - Giới hạn tối đa 2 lượt hỏi dồn, để không gặp tình huống như T01420.
- **Lý do:**
  - Nhóm này đã xem video đều (55,7% có video xem hết) nhưng 53% tin gửi AI là bấm nút.
  - Hỏi ngược là chỗ duy nhất thấy người học tự lập luận.
- **Đo bằng:** % người nhóm 2 có ≥ 1 tin `neu_y_rieng` mỗi tuần.

**Sự kiện còn thiếu:**
- **Lời bạn học AI được hiện ra nhưng người học bỏ qua hay đóng lại.** File 06 chỉ ghi lời đó *hiện*, không ghi người học *thấy, đóng, hay bỏ qua*. Vì vậy chưa tính được tỷ lệ trả lời thật trên số lần người học thực sự nhìn thấy câu hỏi.
- **Chữ người học gõ nháp rồi xoá**, để biết ai định trả lời mà bỏ dở.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận** (Có / Không / Chưa đủ chứng cứ):
**Chưa đủ chứng cứ để nói sản phẩm giúp người học *hiểu* bài.** Data chỉ cho thấy khoảng 4 trên 10 người có học trong tuần đã *chuẩn bị bài* (xem hết video hoặc viết sổ), không đo được hiểu. Tính năng AI **đáng đầu tư tiếp có điều kiện**: đầu tư vào phần bạn học AI hỏi ngược, vì đó là chỗ duy nhất thấy người học tự lập luận; còn phần hỏi đáp với Snoop cần sửa lỗi "ngoài bài" trước.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **44,3%** (62/140) | Người trong tuần 23–29/11 có ≥ 1 video xem hết (phát ≥ 90%, gộp đoạn trùng) hoặc viết ≥ 1 ý trong Sổ hiểu bài | 140 người có dấu vết học tập trong tuần đó. Chỉ 446/2.089 tài khoản (đã bỏ tài khoản nội bộ) có hoạt động học tập từ 07/10. |
| **5,2%** (pro user: 17,3%) | Tỷ lệ tin gửi AI là đào sâu (`hoi_sau`) hoặc nêu ý có lý do (`neu_y_rieng`), theo bộ nhãn A | 273 tin ngẫu nhiên của Chặng 3 (đã lọc tài khoản nội bộ, bỏ tin trùng); với pro user là 139 tin của 4 người. Có thể đếm thiếu, vì model Chặng 3 hay gắn thừa `tu_hoi`. |
| **9,2%** (41/446) | Người hoạt động từng trả lời bạn học AI ít nhất một lần, trong khi 90% tin nêu ý riêng đến từ kiểu tin này (9/10 ở mẫu Chặng 3, 13/13 ở pro user) | 446 người hoạt động 07/10–30/11 |

**Một đề xuất cho đội sản phẩm:** biến câu hỏi ngược của Ducky và Naveen thành một thẻ trả lời một dòng ở cuối mỗi video cho mọi người học. Theo dõi % người có ≥ 1 tin nêu ý riêng mỗi tuần, thay cho số tin gửi AI.

**Một điều tracking còn thiếu:** **kết quả trả lời câu hỏi giữa video** (đúng/sai, lần thử thứ mấy, trước hay sau khi hỏi AI). Hiện data chỉ có tin "Vì sao mình chọn sai" để đoán, nên không đo được người học có hiểu hơn sau khi dùng AI hay không. Đây là phép đo "hiểu bài" gần nhất mà app đã có sẵn câu hỏi nhưng chưa ghi lại.
