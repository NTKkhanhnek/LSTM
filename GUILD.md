# Lộ trình học LSTM/AI cho điều khiển (ANN → RNN → LSTM → ứng dụng)

> **Dành cho:** Nguyễn Tuấn Khanh, sinh viên năm 3 Tự động hóa  
> **Cập nhật:** 28/11/2026

---

## 0. Nguyên tắc và giả định

* **Quỹ thời gian giả định:** 8–10 giờ/tuần, tổng 26 tuần (khoảng 6 tháng). Nếu em có ít hoặc nhiều thời gian hơn thì kéo giãn hoặc nén các giai đoạn, giữ nguyên thứ tự.
* **Quy tắc học:** Mỗi chủ đề đi theo vòng **hiểu ý tưởng → tự code → ghi chú bằng lời của mình**. Không có sản phẩm code thì coi như chưa học xong.
* **Sản phẩm hàng tuần:** Mỗi tuần có một sản phẩm nhỏ (notebook chạy được, một hình vẽ, một trang ghi chú). Tất cả đẩy lên một repo GitHub riêng của em. Sau 6 tháng đó chính là hồ sơ năng lực.
* **Mức độ hiểu:** Không cần hiểu hoàn toàn ngay lập tức. Mục tiêu từng giai đoạn là tự giải thích được và tự code được, phần hiểu sâu sẽ đến dần khi làm nghiên cứu.
* **Tính linh hoạt:** Lộ trình này là khung chính, không phải bản án. Sau khi gặp anh trong lab, em điều chỉnh Giai đoạn 4–5 theo thiết bị và đề tài thật của lab (xem mục 9).

---

## 1. Bản đồ tổng quan

| Giai đoạn | Tuần | Mục tiêu | Sản phẩm đầu ra |
| :--- | :--- | :--- | :--- |
| **0. Nền tảng** | 1–2 | Toán, Python, công cụ | Môi trường chạy được, repo GitHub |
| **1. ANN** | 3–5 | Hiểu và tự cài MLP, backprop | MLP NumPy + PyTorch |
| **2. RNN** | 6–8 | Hiểu chuỗi thời gian, trạng thái ẩn, vì sao RNN quên | RNN dự đoán chuỗi, thí nghiệm gradient |
| **3. LSTM/GRU** | 9–12 | Hiểu cổng, tự cài LSTM cell | LSTM tự cài, so sánh RNN/LSTM/GRU |
| **4. Nhận dạng hệ thống** | 13–17 | Dùng LSTM mô hình hóa hệ động học | Báo cáo so sánh LSTM với ARX |
| **5. LSTM trong điều khiển** | 18–22 | Ghép LSTM với PID/MPC | Mô phỏng điều khiển có so sánh |
| **6. Nghiên cứu và viết bài** | 23–26 | Tổng quan tài liệu, thí nghiệm, bản thảo | Bản thảo bài báo, slide |

---

## 2. Giai đoạn 0: Nền tảng (Tuần 1–2)

### Toán cần có
* **Đại số tuyến tính:** vector, ma trận, nhân ma trận, chuyển vị, ý nghĩa hình học.
* **Giải tích:** đạo hàm riêng, gradient, quy tắc chuỗi (nền của lan truyền ngược).
* **Xác suất thống kê cơ bản:** trung bình, phương sai, phân phối chuẩn, nhiễu.

### Lập trình và công cụ
* Python 3.10 trở lên, NumPy, Pandas, Matplotlib, Jupyter hoặc Google Colab (có GPU miễn phí).
* Git và GitHub: tạo repo, commit, push.

### Tài liệu gợi ý
* Kênh **3Blue1Brown**: loạt *Essence of Linear Algebra* và *Essence of Calculus*.
* Tài liệu chính thức của NumPy và Matplotlib.

### Bài tập
1. Viết hàm nhân ma trận bằng vòng `for`, rồi so với NumPy.
2. Tự tính đạo hàm của hàm hợp bằng tay, rồi kiểm tra bằng đạo hàm số.
3. Vẽ một tín hiệu $\sin$ có nhiễu, tính trung bình và độ lệch chuẩn.

> **Mốc kiểm tra:** Chạy được notebook trên máy hoặc Colab, có repo GitHub đầu tiên.

---

## 3. Giai đoạn 1: ANN (Tuần 3–5)

### Nội dung
* Nơ-ron, trọng số, độ lệch (bias), hàm kích hoạt ($\text{sigmoid}$, $\tanh$, $\text{ReLU}$).
* Mạng nhiều lớp (MLP), lan truyền tiến.
* Hàm mất mát: MSE cho hồi quy, cross-entropy cho phân loại.
* Lan truyền ngược (backpropagation) và gradient descent, SGD, Adam; learning rate; batch, epoch.
* Overfitting và cách chống: tập validation, dừng sớm (early stopping), regularization $L_2$, dropout.
* Chuẩn hóa dữ liệu; chia tập train/validation/test.

### Tài liệu gợi ý
* **3Blue1Brown**: loạt *Neural Networks*.
* **Andrej Karpathy**: *Neural Networks: Zero to Hero* (phần `micrograd` rất hợp để hiểu backprop).
* **Sách:** *Dive into Deep Learning* (`d2l.ai`), chương MLP.
* Phần ANN trong slide của thầy Phạm Việt Cường (nếu có).

### Bài tập theo tuần
* **Tuần 3:** Tự viết MLP bằng NumPy thuần (cả backprop) để xấp xỉ $y = \sin(x)$.
* **Tuần 4:** Làm lại đúng bài đó bằng PyTorch; viết vòng huấn luyện hoàn chỉnh (`forward`, `loss`, `backward`, `optimizer step`).
* **Tuần 5:** Làm một bài phân loại nhỏ (ví dụ MNIST hoặc dữ liệu bảng); cố tình overfit rồi dùng dropout/dừng sớm để sửa; vẽ đường cong loss của train và validation.

> **Mốc kiểm tra:**
> * Giải thích được backprop trên một trang giấy bằng quy tắc chuỗi.
> * Viết được vòng huấn luyện PyTorch mà không cần xem lại ví dụ.
> * Nhìn đường cong loss biết đang overfit hay underfit.

---

## 4. Giai đoạn 2: RNN (Tuần 6–8)

### Nội dung
* Dữ liệu chuỗi thời gian; cách tạo mẫu bằng cửa sổ trượt (sliding window).
* RNN cơ bản: trạng thái ẩn $h(t) = \tanh(W_h \cdot h(t-1) + W_x \cdot x(t) + b)$. Liên hệ với điều khiển: đây giống phương trình trạng thái $x(k+1) = f(x(k), u(k))$ nhưng $f$ do mạng tự học.
* Mở chuỗi theo thời gian (unrolling) và BPTT (lan truyền ngược qua thời gian).
* Vanishing/exploding gradient: vì sao RNN quên khi chuỗi dài; gradient clipping.
* Các kiểu bài toán: chuỗi $\rightarrow$ một giá trị, chuỗi $\rightarrow$ chuỗi; huấn luyện với teacher forcing; BPTT cắt cụt.

### Tài liệu gợi ý
* Slide RNN của thầy Cường (đang có sẵn).
* *Dive into Deep Learning*, chương RNN.
* Bài blog của Karpathy: *The Unreasonable Effectiveness of Recurrent Neural Networks*.
* Bài báo Pascanu và cộng sự (2013): *On the difficulty of training recurrent neural networks* (đọc phần ý tưởng, không cần đọc hết công thức).

### Bài tập theo tuần
* **Tuần 6:** Tự cài lan truyền tiến của một RNN nhỏ bằng NumPy, tay tính vài bước để hiểu luồng trạng thái ẩn.
* **Tuần 7:** Dùng `nn.RNN` của PyTorch dự đoán bước kế tiếp của chuỗi $\sin$ có nhiễu.
* **Tuần 8:** Thí nghiệm quên: tăng dần độ dài cần nhớ (ví dụ nhớ giá trị cách $10, 30, 100$ bước) và vẽ biểu đồ độ chính xác giảm; in chuẩn gradient theo từng bước thời gian để thấy nó biến mất.

> **Mốc kiểm tra:**
> * Giải thích được vì sao RNN thường quên bằng toán (tích các ma trận nhỏ hơn 1) và bằng hình vẽ.
> * Tự tạo được tập dữ liệu cửa sổ trượt đúng, không rò rỉ dữ liệu giữa train và test.

---

## 5. Giai đoạn 3: LSTM và GRU (Tuần 9–12)

### Nội dung
* Ô nhớ $c(t)$ và trạng thái ẩn $h(t)$.
* Ba cổng: quên (forget), nhập (input), xuất (output); mỗi cổng nhận gì, quyết định gì; vì sao đường truyền ô nhớ giúp gradient ổn định hơn.
* GRU: phiên bản gọn hơn của LSTM (hai cổng); khi nào dùng cái nào.
* Biến thể: LSTM nhiều lớp (stacked); hai chiều (bidirectional). *Lưu ý:* hai chiều cần dữ liệu tương lai nên không dùng cho điều khiển thời gian thực.
* Siêu tham số: số nơ-ron ẩn, số lớp, độ dài chuỗi, dropout, learning rate, batch size.
* Mẹo huấn luyện: Adam, gradient clipping, lịch giảm learning rate, chuẩn hóa dữ liệu vào.

### Tài liệu gợi ý
* Slide LSTM của thầy Cường.
* Bài blog Christopher Olah: *Understanding LSTM Networks* (hình minh họa rất dễ hiểu).
* Bài báo gốc Hochreiter và Schmidhuber (1997) và bài về GRU của Cho và cộng sự (2014): đọc phần động cơ và ý tưởng.
* Tài liệu PyTorch cho `nn.LSTM` và `nn.GRU`, chú ý dạng tensor (`batch_first`).

### Bài tập theo tuần
* **Tuần 9:** Tự cài một LSTM cell bằng tensor PyTorch, sau đó kiểm tra kết quả khớp với `nn.LSTM` khi dùng cùng trọng số.
* **Tuần 10:** So sánh RNN, LSTM, GRU trên bài toán nhớ xa (ví dụ bài adding problem hoặc nhớ giá trị cách $N$ bước), lặp lại ít nhất 3 lần với seed khác nhau.
* **Tuần 11:** Dự đoán một chuỗi thời gian thật (dữ liệu công khai về nhiệt độ, tiêu thụ điện hoặc chuyển động), có baseline đơn giản (ví dụ lấy giá trị trước đó, hoặc trung bình trượt).
* **Tuần 12:** Viết báo cáo 2–3 trang tóm tắt thí nghiệm và bài học; ôn lại toàn bộ lý thuyết ANN đến LSTM, tự giải thích bằng lời.

> **Mốc kiểm tra:**
> * Vẽ được sơ đồ LSTM cell và nói được vai trò từng cổng không cần xem tài liệu.
> * Có bảng so sánh RNN/LSTM/GRU với kết quả nhiều lần chạy ($\text{trung bình} \pm \text{độ lệch chuẩn}$).

---

## 6. Giai đoạn 4: Chuỗi thời gian và nhận dạng hệ thống (Tuần 13–17)

> *Đây là cầu nối từ AI sang chuyên ngành điều khiển của em.*

### Nội dung
* **Tiền xử lý:** chuẩn hóa (fit trên tập train rồi áp lên val/test), lọc nhiễu, chọn tần số lấy mẫu.
* **Cách chia dữ liệu chuỗi thời gian:** chia theo thời gian, không xáo trộn ngẫu nhiên, để tránh rò rỉ.
* **Dự đoán một bước (one-step-ahead) và chạy tự do nhiều bước (free-run/multi-step):** Mô hình tốt ở một bước chưa chắc tốt khi chạy tự do, đây là điểm hay bị bỏ qua.
* **Chỉ số đánh giá:** $\text{RMSE}$, $\text{MAE}$, $\text{NRMSE}$, $R^2$.
* **Nhận dạng hệ thống cổ điển:** tín hiệu kích thích (PRBS, chirp, bước nhảy), mô hình ARX/NARX, kiểm tra phần dư. Dùng MATLAB System Identification Toolbox hoặc thư viện Python tương đương.
* LSTM làm mô hình vào–ra của hệ động học, so với ARX/NARX làm baseline.

### Dữ liệu để thực hành
* Các bộ dữ liệu benchmark nhận dạng hệ phi tuyến công khai (ví dụ Silverbox, Cascaded Tanks, Wiener-Hammerstein, tìm theo từ khóa `nonlinear system identification benchmark`).
* Hoặc tự đo từ một hệ thật nhỏ (động cơ DC, mạch RC, cảm biến) bằng vi điều khiển như ESP32 em đang có. Dữ liệu tự đo có giá trị nghiên cứu cao hơn dữ liệu có sẵn.

### Bài tập
* **Tuần 13:** Học nhận dạng hệ thống cơ bản; nhận dạng ARX trên một bộ dữ liệu, ghi lại sai số.
* **Tuần 14–15:** Huấn luyện LSTM trên cùng bộ dữ liệu, so với ARX ở cả one-step và free-run.
* **Tuần 16:** Thí nghiệm có kiểm soát (ablation): thay đổi độ dài cửa sổ, số nơ-ron, mức nhiễu; ghi lại tác động.
* **Tuần 17:** Viết báo cáo 3–5 trang: bài toán, phương pháp, kết quả, hạn chế.

> **Mốc kiểm tra:**
> * Có một bảng kết quả LSTM so với ARX, có nhiều lần chạy, có cả free-run.
> * Nêu được ít nhất hai trường hợp LSTM không thắng và giải thích lý do.

---

## 7. Giai đoạn 5: LSTM trong điều khiển (Tuần 18–22)

### Nội dung
* **MPC cơ bản:** mô hình dự báo, hàm mục tiêu, ràng buộc, cửa sổ dự báo, bài toán tối ưu. Công cụ gợi ý: `CasADi` hoặc `do-mpc`.
* **Các cách đặt LSTM vào vòng điều khiển:**
  * LSTM làm mô hình dự báo trong MPC.
  * LSTM bù phần phi tuyến hoặc chỉnh tham số PID.
  * LSTM làm soft sensor/ước lượng đại lượng không đo được.
  * LSTM mô hình hóa hysteresis (SMA, piezo), so với mô hình cổ điển như Preisach hoặc Prandtl-Ishlinskii nếu lab có đối tượng này.
* **Giới hạn cần hiểu:** LSTM không bảo đảm ổn định, nặng khi chạy thời gian thực, nên thường kết hợp với khung điều khiển có lý thuyết.
* **Tùy chọn:** giới thiệu học tăng cường (RL) cho điều khiển.

### Tài liệu gợi ý
* Sách Brunton và Kutz: *Data-Driven Science and Engineering* (phần nhận dạng và điều khiển dựa trên dữ liệu).
* Giáo trình MPC (ví dụ Rawlings và Mayne) hoặc bài giảng MPC công khai.
* Tìm bài tổng quan bằng từ khóa: `LSTM model predictive control`, `deep learning system identification`, `LSTM hysteresis`.

### Bài tập
* **Tuần 18:** Dựng mô phỏng một đối tượng phi tuyến (ví dụ hệ hai bồn nước, con lắc ngược hoặc mô hình hysteresis) trong Python hoặc Simulink.
* **Tuần 19:** Thu dữ liệu từ mô phỏng, huấn luyện LSTM nhận dạng đối tượng.
* **Tuần 20–21:** Thiết kế PID làm chuẩn và MPC dùng mô hình LSTM; so sánh sai số bám, năng lượng điều khiển, thời gian tính, độ bền khi có nhiễu.
* **Tuần 22:** Nếu có điều kiện, chạy một phiên bản trên phần cứng nhỏ để có kết quả thực nghiệm.

> **Mốc kiểm tra:**
> * Có đồ thị so sánh PID, MPC-LSTM (và baseline khác nếu có) trên cùng điều kiện.
> * Trả lời được câu hỏi: khi nào LSTM đáng dùng và khi nào PID đã đủ.

---

## 8. Giai đoạn 6: Nghiên cứu và viết bài (Tuần 23–26)

* **Tổng quan tài liệu:** Đọc khoảng 20 bài (ưu tiên 3–5 năm gần đây, 1–2 bài survey). Ghi vào bảng: tên bài, năm, đối tượng, phương pháp, kết quả, hạn chế. Mục *Future work* và *Limitations* là nơi gợi ý khoảng trống nghiên cứu.
* **Chọn đề tài:** Một đối tượng cụ thể + một phương pháp LSTM + so sánh với baseline. Tránh đề tài quá rộng.
* **Thí nghiệm nghiêm túc:** Nhiều seed, báo cáo $\text{trung bình} \pm \text{độ lệch chuẩn}$, có ablation, lưu cấu hình và code để người khác chạy lại được.
* **Viết bài:** Cấu trúc *Giới thiệu, Phương pháp, Thí nghiệm, Kết quả, Thảo luận, Kết luận*. Dùng Overleaf (LaTeX) và Zotero quản lý tài liệu tham khảo. Trích dẫn đầy đủ, tuyệt đối không sao chép.
* **Đầu ra:** Bản thảo bài báo gửi hội nghị sinh viên hoặc hội nghị chuyên ngành trong nước, kèm slide trình bày 10 phút.

---

## 9. Điều chỉnh sau khi gặp lab

Khi gặp anh, em nên hỏi và ghi lại:
1. Lab có đối tượng hoặc thiết bị gì (SMA, piezo, drone, xe, hệ process control)?
2. Lab có GPU hoặc máy tính cho huấn luyện không?
3. Anh mong em làm đề tài theo hướng nào, đã có dữ liệu nào chưa?
4. Anh gợi ý tài liệu nền nào nên đọc trước?

Sau đó nén hoặc mở rộng Giai đoạn 4–5 cho khớp với đối tượng thật của lab. Phần lõi $\text{ANN} \rightarrow \text{RNN} \rightarrow \text{LSTM}$ (Giai đoạn 0–3) giữ nguyên vì áp dụng cho mọi hướng.

---

## 10. Nhánh mở rộng (làm sau phần lõi, hoặc khi đề tài cần)

* **CNN và vision:** Khóa Stanford CS231n, sau đó CNN-LSTM cho bám mục tiêu, dự đoán quỹ đạo từ ảnh.
* **Transformer cho chuỗi thời gian:** Để biết xu hướng hiện nay và so sánh với LSTM.
* **Ước lượng trạng thái cổ điển:** Bộ lọc Kalman, EKF, để so sánh với LSTM trong ước lượng/dự đoán vị trí.
* **Triển khai trên thiết bị:** TinyML, ONNX, TensorFlow Lite, Jetson hoặc Raspberry Pi cho xe/drone thật.
* **Học tăng cường (RL):** Cho điều khiển nâng cao.

---

## 11. Nhịp học mỗi tuần (mẫu)

| Thời điểm | Việc | Thời lượng |
| :--- | :--- | :--- |
| **Thứ 2–3** | Học lý thuyết, đọc, xem bài giảng | khoảng 3 giờ |
| **Thứ 4–6** | Tự code và thí nghiệm | khoảng 4 giờ |
| **Thứ 7** | Viết ghi chú, vẽ hình, commit lên GitHub | khoảng 2 giờ |
| **Chủ nhật** | Ôn nhanh, lên kế hoạch tuần sau | khoảng 1 giờ |

---

## 12. Công cụ nên có

* **Lập trình & AI:** Python, PyTorch, NumPy, Pandas, scikit-learn, Matplotlib, Jupyter/Colab
* **Quản lý mã nguồn & Tài liệu:** Git/GitHub, Zotero, Overleaf
* **Mô phỏng điều khiển:** MATLAB/Simulink (cho nhận dạng và mô phỏng điều khiển)

---

## 13. Sai lầm thường gặp cần tránh

1. Học lý thuyết quá lâu mà không viết code.
2. Chép code mà không hiểu dạng tensor và luồng dữ liệu.
3. Xáo trộn ngẫu nhiên dữ liệu chuỗi thời gian hoặc chuẩn hóa trên toàn bộ dữ liệu (rò rỉ thông tin từ test sang train).
4. Chỉ đánh giá dự đoán một bước, không thử chạy tự do nhiều bước.
5. Không có baseline (ARX, PID, giá trị trước đó) nên không biết LSTM có thật sự tốt hơn.
6. Chỉ chạy một lần với một seed rồi kết luận.
7. Chọn đề tài quá lớn, không có dữ liệu thật hoặc đối tượng cụ thể.
8. So sánh không công bằng (mô hình mới tinh chỉnh kỹ, baseline để mặc định).

---

## 14. Danh sách mốc tổng kết

- [ ] **Tuần 2:** Môi trường và repo GitHub sẵn sàng
- [ ] **Tuần 5:** Tự cài và giải thích được MLP, backprop
- [ ] **Tuần 8:** Hiểu và chứng minh bằng thí nghiệm vì sao RNN quên
- [ ] **Tuần 12:** Tự cài LSTM cell, có bảng so sánh RNN/LSTM/GRU
- [ ] **Tuần 17:** Báo cáo nhận dạng hệ thống LSTM so với ARX
- [ ] **Tuần 22:** Mô phỏng điều khiển PID so với MPC-LSTM
- [ ] **Tuần 26:** Bản thảo bài báo và slide trình bày