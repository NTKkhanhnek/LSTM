# Lộ trình LSTM cho dự đoán vị trí và ước lượng trạng thái (phiên bản 2)

> **Dành cho:** Nguyễn Tuấn Khanh, sinh viên năm 3 Tự động hóa
> **Mục tiêu cuối:** một bài nghiên cứu khoa học và một đồ án về **LSTM ứng dụng trong dự đoán vị trí / ước lượng trạng thái**, có so sánh công bằng với bộ lọc Kalman/EKF.
> **Thời lượng:** 26 tuần (chia thành 7 giai đoạn).

---


## 1. Nguyên tắc làm việc

* **Vòng học:** hiểu ý tưởng → tự code → ghi chú bằng lời của mình. Chưa có code chạy được thì coi như chưa học xong.
* **Sản phẩm hàng tuần:** mỗi tuần có một thứ cụ thể (notebook chạy được, một hình vẽ, một trang ghi chú). Tất cả đẩy lên một repo GitHub riêng.
* **Mức độ hiểu:** mỗi giai đoạn chỉ cần *tự giải thích được và tự code được*. Phần hiểu sâu sẽ đến dần khi làm nghiên cứu.
* **Baseline trước, LSTM sau:** luôn có một baseline cổ điển (lấy giá trị trước đó, Kalman/EKF) trước khi dùng LSTM, nếu không sẽ không biết LSTM có thật sự tốt hơn.
* **Ghi lại mọi thí nghiệm:** cấu hình, seed, phiên bản code, kết quả. Mục tiêu là người khác (và chính em sau 3 tháng) chạy lại được.

---

## 2. Bản đồ tổng quan

| Giai đoạn | Tuần | Mục tiêu | Sản phẩm đầu ra |
| :--- | :--- | :--- | :--- |
| **0. Nền tảng** | 1–2 | Toán, Python, công cụ | Môi trường chạy được, repo GitHub |
| **1. ANN** | 3–5 | Hiểu và tự cài MLP, backprop | MLP NumPy + PyTorch |
| **2. RNN** | 6–8 | Hiểu chuỗi thời gian, trạng thái ẩn, vì sao RNN quên | RNN dự đoán chuỗi, thí nghiệm gradient |
| **3. LSTM/GRU** | 9–12 | Hiểu cổng, tự cài LSTM cell | LSTM tự cài, so sánh RNN/LSTM/GRU |
| **4. Ước lượng trạng thái cổ điển** | 13–16 | Hiểu và cài Kalman/EKF, chốt dữ liệu | Bộ lọc Kalman/EKF chạy trên dữ liệu thật, bảng baseline |
| **5. LSTM cho ước lượng trạng thái** | 17–21 | Dùng LSTM dự đoán vị trí, so sánh và kết hợp với EKF | Bảng so sánh LSTM / EKF / hybrid, có ablation |
| **6. Nghiên cứu và viết bài** | 22–26 | Chốt thí nghiệm, viết bản thảo | Bản thảo bài báo, slide, báo cáo đồ án |
| **Song song** | 8–26 | Đọc và tổng hợp tài liệu | Bảng tổng quan khoảng 20 bài |

---

## 3. Giai đoạn 0: Nền tảng (Tuần 1–2)

### Toán cần có
* **Đại số tuyến tính:** vector, ma trận, nhân ma trận, chuyển vị, nghịch đảo, ý nghĩa hình học.
* **Giải tích:** đạo hàm riêng, gradient, quy tắc chuỗi (nền của lan truyền ngược), ma trận Jacobian (sẽ cần cho EKF).
* **Xác suất thống kê:** kỳ vọng, phương sai, hiệp phương sai, phân phối chuẩn nhiều chiều, nhiễu trắng.

### Lập trình và công cụ
* Python 3.10 trở lên, NumPy, Pandas, Matplotlib, Jupyter hoặc Google Colab.
* Git và GitHub: tạo repo, commit, push.

### Tài liệu gợi ý
* 3Blue1Brown: *Essence of Linear Algebra*, *Essence of Calculus*.
* Tài liệu chính thức của NumPy và Matplotlib.

### Bài tập
1. Viết hàm nhân ma trận bằng vòng `for`, rồi so với NumPy.
2. Tự tính đạo hàm của hàm hợp bằng tay, kiểm tra bằng đạo hàm số.
3. Vẽ tín hiệu sin có nhiễu, tính trung bình và độ lệch chuẩn.
4. Sinh nhiễu Gauss nhiều chiều, tính hiệp phương sai mẫu và so với giá trị đặt.

> **Mốc kiểm tra (Tuần 2):** chạy được notebook trên máy hoặc Colab, có repo GitHub đầu tiên.

---

## 4. Giai đoạn 1: ANN (Tuần 3–5)

### Nội dung
* Nơ-ron, trọng số, bias, hàm kích hoạt (sigmoid, tanh, ReLU).
* Mạng nhiều lớp (MLP), lan truyền tiến.
* Hàm mất mát: MSE cho hồi quy, cross-entropy cho phân loại.
* Lan truyền ngược, gradient descent, SGD, Adam; learning rate; batch, epoch.
* Overfitting và cách chống: tập validation, dừng sớm, regularization L2, dropout.
* Chuẩn hóa dữ liệu; chia tập train/validation/test.

### Tài liệu gợi ý
* 3Blue1Brown: loạt *Neural Networks*.
* Andrej Karpathy: *Neural Networks: Zero to Hero* (phần `micrograd`).
* *Dive into Deep Learning* (`d2l.ai`), chương MLP.
* Phần ANN trong slide của thầy Phạm Việt Cường.

### Bài tập theo tuần
* **Tuần 3:** tự viết MLP bằng NumPy thuần (cả backprop) để xấp xỉ y = sin(x).
* **Tuần 4:** làm lại bằng PyTorch; viết vòng huấn luyện hoàn chỉnh (`forward`, `loss`, `backward`, `optimizer step`).
* **Tuần 5:** làm một bài phân loại nhỏ (MNIST hoặc dữ liệu bảng); cố tình overfit rồi sửa bằng dropout/dừng sớm; vẽ đường cong loss train và validation.

> **Mốc kiểm tra (Tuần 5):**
> * Giải thích được backprop trên một trang giấy bằng quy tắc chuỗi.
> * Viết được vòng huấn luyện PyTorch không cần xem lại ví dụ.
> * Nhìn đường cong loss biết đang overfit hay underfit.

---

## 5. Giai đoạn 2: RNN (Tuần 6–8)

### Nội dung
* Dữ liệu chuỗi thời gian; cửa sổ trượt (sliding window).
* RNN cơ bản: h(t) = tanh(W_h · h(t−1) + W_x · x(t) + b). Liên hệ điều khiển: giống phương trình trạng thái x(k+1) = f(x(k), u(k)) nhưng f do mạng tự học.
* Mở chuỗi theo thời gian và BPTT.
* Vanishing/exploding gradient, gradient clipping.
* Các kiểu bài toán: chuỗi → một giá trị, chuỗi → chuỗi; teacher forcing; BPTT cắt cụt.

### Tài liệu gợi ý
* Slide RNN của thầy Cường.
* *Dive into Deep Learning*, chương RNN.
* Karpathy: *The Unreasonable Effectiveness of Recurrent Neural Networks*.
* Pascanu và cộng sự (2013): *On the difficulty of training recurrent neural networks* (đọc phần ý tưởng).

### Bài tập theo tuần
* **Tuần 6:** tự cài lan truyền tiến của một RNN nhỏ bằng NumPy, tay tính vài bước.
* **Tuần 7:** dùng `nn.RNN` của PyTorch dự đoán bước kế tiếp của chuỗi sin có nhiễu.
* **Tuần 8:** thí nghiệm quên: tăng dần độ dài cần nhớ (10, 30, 100 bước), vẽ độ chính xác giảm; in chuẩn gradient theo từng bước thời gian để thấy nó biến mất. **Bắt đầu bảng tổng quan tài liệu** (xem mục 11).

> **Mốc kiểm tra (Tuần 8):**
> * Giải thích được vì sao RNN quên bằng toán (tích các ma trận nhỏ hơn 1) và bằng hình vẽ.
> * Tự tạo được tập dữ liệu cửa sổ trượt đúng, không rò rỉ giữa train và test.

---

## 6. Giai đoạn 3: LSTM và GRU (Tuần 9–12)

### Nội dung
* Ô nhớ c(t) và trạng thái ẩn h(t).
* Ba cổng: quên, nhập, xuất; mỗi cổng nhận gì, quyết định gì; vì sao đường truyền ô nhớ giúp gradient ổn định hơn.
* GRU: phiên bản gọn hơn; khi nào dùng cái nào.
* Biến thể: LSTM nhiều lớp; hai chiều. *Lưu ý:* hai chiều cần dữ liệu tương lai nên không dùng cho ước lượng thời gian thực (online).
* Siêu tham số: số nơ-ron ẩn, số lớp, độ dài chuỗi, dropout, learning rate, batch size.
* Mẹo huấn luyện: Adam, gradient clipping, lịch giảm learning rate, chuẩn hóa dữ liệu vào.

### Tài liệu gợi ý
* Slide LSTM của thầy Cường.
* Christopher Olah: *Understanding LSTM Networks*.
* Hochreiter và Schmidhuber (1997); Cho và cộng sự (2014) về GRU (đọc phần động cơ và ý tưởng).
* Tài liệu PyTorch cho `nn.LSTM`, `nn.GRU`, chú ý dạng tensor (`batch_first`).

### Bài tập theo tuần
* **Tuần 9:** tự cài một LSTM cell bằng tensor PyTorch, kiểm tra khớp với `nn.LSTM` khi dùng cùng trọng số.
* **Tuần 10:** so sánh RNN, LSTM, GRU trên bài toán nhớ xa (adding problem hoặc nhớ giá trị cách N bước), lặp lại ít nhất 3 seed.
* **Tuần 11:** dự đoán một chuỗi thời gian thật (nhiệt độ, tiêu thụ điện hoặc chuyển động) có baseline đơn giản (giá trị trước đó, trung bình trượt).
* **Tuần 12:** viết báo cáo 2–3 trang tóm tắt thí nghiệm; ôn lại toàn bộ lý thuyết ANN đến LSTM bằng lời của mình.

> **Mốc kiểm tra (Tuần 12):**
> * Vẽ được sơ đồ LSTM cell và nói được vai trò từng cổng không cần xem tài liệu.
> * Có bảng so sánh RNN/LSTM/GRU với kết quả nhiều lần chạy (trung bình ± độ lệch chuẩn).

---

## 7. Giai đoạn 4: Ước lượng trạng thái cổ điển (Tuần 13–16)

> *Đây là cầu nối từ AI sang chuyên ngành, và cũng là phần tạo baseline cho cả bài nghiên cứu.*

### Nội dung
* **Mô hình không gian trạng thái:** x(k+1) = f(x(k), u(k)) + w(k), y(k) = h(x(k)) + v(k); nhiễu quá trình w và nhiễu đo v.
* **Quan sát được (observability):** khi nào đo y thì suy ra được x.
* **Bộ lọc Kalman (tuyến tính):** bước dự báo và bước cập nhật, hiệp phương sai P, độ lợi Kalman K, ma trận Q và R (ý nghĩa và cách chỉnh).
* **EKF:** tuyến tính hóa bằng Jacobian; hạn chế khi phi tuyến mạnh. UKF để biết (không bắt buộc cài).
* **Mô hình chuyển động thường dùng:** vận tốc không đổi, gia tốc không đổi, mô hình xe (bicycle/unicycle).
* **Cảm biến:** IMU (gia tốc kế, con quay), GPS, encoder, đo khoảng cách; đặc điểm nhiễu và độ trôi (bias drift).
* **Chỉ số đánh giá cho ước lượng:**
  * RMSE và MAE của vị trí/vận tốc.
  * ATE (sai số quỹ đạo tuyệt đối) và RPE (sai số tương đối), nếu dùng dữ liệu quỹ đạo.
  * NEES và NIS: kiểm tra bộ lọc có nhất quán không (sai số có khớp với hiệp phương sai ước lượng).
  * Phần dư đổi mới (innovation) phải gần như nhiễu trắng.
* **Dự đoán một bước và dự đoán nhiều bước (multi-step):** mô hình tốt một bước chưa chắc tốt khi dự đoán xa; đây là điểm hay bị bỏ qua.
* **Cách chia dữ liệu chuỗi thời gian:** chia theo thời gian, không xáo trộn; chuẩn hóa fit trên train rồi áp lên val/test.

### Dữ liệu để thực hành (chọn một trong các hướng, chốt trước tuần 14)
* **Dữ liệu công khai về chuyển động/quán tính:** ví dụ EuRoC MAV (drone, có IMU và ground truth), KITTI (xe, có GPS/IMU và quỹ đạo), các bộ dữ liệu inertial odometry (OxIOD, RoNIN...). Nên kiểm tra lại giấy phép và định dạng trước khi dùng.
* **Dữ liệu từ lab:** hỏi lab xem có quỹ đạo xe/drone/robot hoặc dữ liệu cảm biến sẵn không; đây là lựa chọn tốt nhất nếu có.
* **Tự đo:** ESP32 + IMU (ví dụ MPU6050), nhưng cần có **ground truth** (vị trí thật từ camera, thước, encoder...). Không có ground truth thì không đánh giá được sai số. Nếu tự đo, nên dùng làm thí nghiệm phụ bên cạnh bộ dữ liệu công khai.

### Tài liệu gợi ý
* R. Labbe: *Kalman and Bayesian Filters in Python* (miễn phí, có code, rất hợp để bắt đầu).
* D. Simon: *Optimal State Estimation*; T. Barfoot: *State Estimation for Robotics* (tra cứu khi cần).
* Bài giảng Kalman/EKF công khai của các trường (tìm theo từ khóa `Kalman filter lecture`, `extended Kalman filter tutorial`).

### Bài tập theo tuần
* **Tuần 13:** học lý thuyết Kalman; cài Kalman 1D rồi 2D (vị trí + vận tốc) bằng NumPy trên dữ liệu mô phỏng; vẽ ước lượng so với giá trị thật và bề rộng khoảng tin cậy.
* **Tuần 14:** chỉnh Q và R, quan sát ảnh hưởng; **chốt bộ dữ liệu chính** và viết một trang mô tả (cảm biến, tần số lấy mẫu, ground truth, cách chia train/val/test).
* **Tuần 15:** cài EKF cho mô hình phi tuyến (ví dụ mô hình xe với đo khoảng cách/góc), kiểm tra NEES/NIS và phần dư đổi mới.
* **Tuần 16:** chạy các baseline trên bộ dữ liệu chính (giá trị trước đó, vận tốc không đổi, Kalman/EKF), ghi bảng kết quả.

> **Mốc kiểm tra (Tuần 16):**
> * Tự cài được Kalman/EKF và giải thích được vai trò của Q, R.
> * Có bảng baseline trên dữ liệu chính, kèm NEES/NIS hoặc kiểm tra phần dư.
> * Đã chốt bộ dữ liệu và cách chia dữ liệu.

---

## 8. Giai đoạn 5: LSTM cho dự đoán vị trí và ước lượng trạng thái (Tuần 17–21)

### Nội dung: các cách đặt LSTM vào bài toán
Chọn **một đến hai** hướng sau làm trọng tâm (đừng làm hết):

* **Hướng A: LSTM thay thế bộ lọc.** Đầu vào là chuỗi đo (IMU, GPS...), đầu ra là vị trí/vận tốc. Dễ cài, nhưng đóng góp nghiên cứu thường yếu nếu chỉ dừng ở đây.
* **Hướng B: Hybrid LSTM + EKF.** LSTM học phần sai số hoặc hiệu chỉnh cho bộ lọc (ví dụ ước lượng bias cảm biến, hoặc điều chỉnh Q/R theo ngữ cảnh), EKF vẫn giữ khung toán học. Thường dễ có đóng góp rõ ràng nhất.
* **Hướng C: LSTM dự đoán quỹ đạo nhiều bước phía trước.** Dự đoán vị trí trong tương lai gần từ lịch sử chuyển động; so sánh với mô hình vận tốc không đổi và dự đoán từ Kalman.

### Thiết kế thí nghiệm
* **Đầu vào:** chuỗi đo thô so với chuỗi đã lọc.
* **Đầu ra:** trạng thái trực tiếp so với sai số cần bù (residual).
* **Chiến lược huấn luyện:** one-step so với multi-step (free-run); độ dài cửa sổ.
* **Ablation:** độ dài cửa sổ, số nơ-ron, số lớp, mức nhiễu thêm vào, LSTM so với GRU.
* **Độ bền:** thử khi cảm biến nhiễu hơn, mất mẫu, hoặc dữ liệu test khác phân phối với train.
* **Chi phí tính toán:** thời gian suy luận mỗi bước, số tham số (quan trọng nếu hướng tới chạy thật trên thiết bị nhỏ).

### Giới hạn cần hiểu
* LSTM không có bảo đảm lý thuyết như Kalman (không có hiệp phương sai sẵn, khó biết độ tin cậy). Nên cân nhắc báo cáo độ bất định (ví dụ chạy nhiều seed hoặc dùng dropout lúc suy luận).
* LSTM có thể tốt trên dữ liệu giống train nhưng kém khi điều kiện thay đổi.
* Nên nêu rõ trong bài **khi nào Kalman/EKF đã đủ** và khi nào LSTM mới đáng dùng.

### Tài liệu gợi ý
* Các bài báo về inertial odometry bằng học sâu và hybrid với bộ lọc (tìm theo từ khóa `learned inertial odometry`, `AI-IMU dead-reckoning`, `deep Kalman filter`, `KalmanNet`, `LSTM state estimation`, `LSTM trajectory prediction`). Nên đọc kỹ phần thí nghiệm và hạn chế của từng bài.
* Haarnoja và cộng sự (2016) về Backprop KF; Revach và cộng sự (2022) về KalmanNet (đọc để hiểu cách kết hợp học sâu với bộ lọc).
* Brunton và Kutz: *Data-Driven Science and Engineering* (phần nhận dạng và dữ liệu động học).

### Bài tập theo tuần
* **Tuần 17:** dựng pipeline dữ liệu (cửa sổ trượt, chuẩn hóa, chia theo thời gian) trên bộ dữ liệu chính; huấn luyện LSTM cơ bản (Hướng A) và so với baseline ở tuần 16.
* **Tuần 18:** đánh giá one-step và multi-step/free-run; vẽ sai số tăng theo độ dài dự đoán cho LSTM, Kalman/EKF và vận tốc không đổi.
* **Tuần 19:** cài hướng trọng tâm (B hoặc C); chạy nhiều seed.
* **Tuần 20:** ablation và thí nghiệm độ bền (nhiễu, mất mẫu, đổi phân phối).
* **Tuần 21:** tổng hợp bảng kết quả cuối, chọn ít nhất hai trường hợp LSTM không thắng và giải thích nguyên nhân; nếu có điều kiện, chạy thử trên phần cứng nhỏ.

> **Mốc kiểm tra (Tuần 21):**
> * Bảng so sánh LSTM / Kalman-EKF / hybrid (nếu chọn B), trung bình ± độ lệch chuẩn, có cả multi-step.
> * Có đồ thị quỹ đạo dự đoán so với ground truth.
> * Trả lời được: khi nào LSTM đáng dùng, khi nào Kalman/EKF đã đủ.

---

## 9. Giai đoạn 6: Nghiên cứu và viết bài (Tuần 22–26)

* **Chốt thí nghiệm:** khóa cấu hình, chạy lại toàn bộ với nhiều seed, lưu code và cấu hình để người khác chạy lại được.
* **Chốt tổng quan tài liệu:** hoàn thiện bảng khoảng 20 bài (đã làm dần từ tuần 8), xác định rõ khoảng trống mà bài của em lấp.
* **Phát biểu đóng góp:** viết ra 1–3 câu "bài này đóng góp gì" (ví dụ: đề xuất hybrid LSTM–EKF cho đối tượng X và chứng minh bằng thí nghiệm giảm Y% sai số so với EKF).
* **Viết bài:** cấu trúc *Giới thiệu, Các nghiên cứu liên quan, Phương pháp, Thí nghiệm, Kết quả, Thảo luận, Kết luận*. Dùng Overleaf (LaTeX) và Zotero. Trích dẫn đầy đủ, không sao chép.
* **Đồ án:** dùng chung dữ liệu, thí nghiệm và hình vẽ với bài báo; thêm phần cơ sở lý thuyết và mô tả chi tiết hệ thống.
* **Đầu ra:**
  * Bản thảo bài báo (hội nghị sinh viên hoặc hội nghị chuyên ngành trong nước).
  * Slide trình bày 10 phút.
  * Báo cáo đồ án hoàn chỉnh.

---

## 10. Điều chỉnh sau khi gặp lab

Khi gặp lab, hỏi và ghi lại:
1. Lab có đối tượng hoặc thiết bị gì (xe, drone, robot, hệ cảm biến)?
2. Lab có dữ liệu sẵn không (IMU, GPS, quỹ đạo, ảnh) và có ground truth không?
3. Lab có GPU hoặc máy tính cho huấn luyện không?
4. Thầy/anh mong em làm theo hướng nào (A, B hay C), và có bài báo nền nào nên đọc trước?
5. Hạn nộp đồ án và hội nghị nhắm tới là khi nào (để chỉnh lại mốc tuần 22–26)?

Sau đó chỉnh giai đoạn 4–5 cho khớp đối tượng thật. **Không cần chờ đến tuần 12:** chỉ cần chốt đề tài là có thể viết lại ngay hai giai đoạn này. Nếu đến khoảng tuần 8–10 vẫn chưa chốt được, tự chọn một bộ dữ liệu công khai làm hướng tạm để không bị trống.

---

## 11. Đọc tài liệu song song (từ tuần 8)

* **Nhịp đọc:** mỗi tuần 1–2 bài, tăng dần khi gần giai đoạn 5.
* **Nguồn:** Google Scholar, IEEE Xplore, arXiv; ưu tiên 3–5 năm gần đây và 1–2 bài khảo sát (survey).
* **Từ khóa gợi ý:** `LSTM state estimation`, `LSTM Kalman filter hybrid`, `learned inertial odometry`, `trajectory prediction LSTM`, `deep learning sensor fusion`.
* **Bảng ghi chép:** tên bài, năm, đối tượng, dữ liệu, phương pháp, baseline so sánh, kết quả, hạn chế.
* **Mẹo:** đọc mục *Limitations* và *Future work* để tìm khoảng trống nghiên cứu; đọc kỹ phần thí nghiệm để biết họ so sánh có công bằng không.

---

## 12. Nhịp học mỗi tuần (mẫu)

| Thời điểm | Việc | Thời lượng |
| :--- | :--- | :--- |
| **Thứ 2–3** | Học lý thuyết, đọc, xem bài giảng | khoảng 3 giờ |
| **Thứ 4–6** | Tự code và thí nghiệm | khoảng 4 giờ |
| **Thứ 7** | Viết ghi chú, vẽ hình, commit lên GitHub | khoảng 2 giờ |
| **Chủ nhật** | Ôn nhanh, lên kế hoạch tuần sau | khoảng 1 giờ |

Từ tuần 8: thêm khoảng 1–2 giờ/tuần cho đọc tài liệu.

---

## 13. Công cụ nên có

* **Lập trình và AI:** Python, PyTorch, NumPy, SciPy, Pandas, scikit-learn, Matplotlib, Jupyter/Colab.
* **Ước lượng trạng thái:** `filterpy` hoặc tự cài bằng NumPy (nên tự cài để hiểu); MATLAB/Simulink nếu lab dùng.
* **Quản lý:** Git/GitHub, Zotero, Overleaf.
* **Theo dõi thí nghiệm:** file cấu hình (YAML/JSON), có thể thêm TensorBoard hoặc Weights & Biases.

---

## 14. Sai lầm thường gặp cần tránh

1. Học lý thuyết quá lâu mà không viết code.
2. Chép code mà không hiểu dạng tensor và luồng dữ liệu.
3. Xáo trộn ngẫu nhiên dữ liệu chuỗi thời gian, hoặc chuẩn hóa trên toàn bộ dữ liệu (rò rỉ từ test sang train).
4. Chỉ đánh giá dự đoán một bước, không thử multi-step/free-run.
5. **Không so sánh với Kalman/EKF** (hoặc để Q, R mặc định trong khi LSTM được tinh chỉnh kỹ).
6. Không có ground truth nên không đánh giá được sai số thật.
7. Chỉ chạy một lần với một seed rồi kết luận.
8. Chọn đề tài quá rộng hoặc không có dữ liệu cụ thể.
9. Dùng LSTM hai chiều cho ước lượng online (dùng dữ liệu tương lai).
10. Đánh giá trên dữ liệu quá giống tập train (cùng phiên đo, cùng điều kiện) rồi kết luận mô hình tổng quát.

---

## 15. Danh sách mốc tổng kết

- [ ] **Tuần 2:** Môi trường và repo GitHub sẵn sàng
- [ ] **Tuần 5:** Tự cài và giải thích được MLP, backprop
- [ ] **Tuần 8:** Chứng minh bằng thí nghiệm vì sao RNN quên; bắt đầu bảng tổng quan tài liệu
- [ ] **Tuần 12:** Tự cài LSTM cell, có bảng so sánh RNN/LSTM/GRU
- [ ] **Tuần 14:** Chốt bộ dữ liệu chính và cách chia dữ liệu
- [ ] **Tuần 16:** Có Kalman/EKF chạy được và bảng baseline (kèm NEES/NIS hoặc phần dư)
- [ ] **Tuần 21:** Bảng so sánh LSTM / EKF / hybrid, có multi-step và ablation
- [ ] **Tuần 26:** Bản thảo bài báo, slide, báo cáo đồ án

---

## 16. Nhánh mở rộng (làm sau phần lõi hoặc khi đề tài cần)

* **CNN và vision:** Stanford CS231n, sau đó CNN-LSTM cho bám mục tiêu, dự đoán quỹ đạo từ ảnh.
* **Transformer cho chuỗi thời gian:** để biết xu hướng hiện nay và so sánh với LSTM.
* **UKF và bộ lọc hạt (particle filter):** baseline mạnh hơn cho hệ phi tuyến.
* **Triển khai trên thiết bị:** ONNX, TensorFlow Lite, Raspberry Pi, Jetson cho xe/drone thật.
* **MPC và học tăng cường:** nếu sau này muốn mở rộng sang điều khiển (đã bỏ khỏi lộ trình chính ở phiên bản này).
