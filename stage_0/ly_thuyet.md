# Giai đoạn 0: Toán nền tảng (Tuần 1–2)

## 1. Đại số tuyến tính
Công cụ để lưu trữ và biến đổi dữ liệu nhiều chiều cùng lúc.

* **Vector:** Là một trạng thái và mỗi phần tử trong vector là một đặc trưng cấu thành nên trạng thái đó.
* **Ma trận:** Là một tập hợp gồm nhiều vector trạng thái xếp cạnh nhau $\rightarrow$ vừa là đầu vào, vừa là phép biến đổi tuyến tính tác động lên vector.
* **Nhân ma trận:** Là bẻ cong, dịch chuyển không gian (xoay, co giãn, chiếu), ghép nối liên tiếp nhiều hành động (đây chính là nền tảng của mạng nơ-ron nhiều lớp).
* **Nghịch đảo ma trận:** Là đảo ngược phép bẻ cong, dịch chuyển không gian giúp đảo ngược phép biến đổi quay về.
* **Ý nghĩa hình học:** Nhân một vector với một ma trận tương đương với việc biến đổi không gian chứa vector đó — xoay (*rotation*), co giãn (*scaling*), hoặc kéo nghiêng (*shearing*) — mà vẫn giữ các đường thẳng song song và gốc tọa độ cố định.

---

## 2. Giải tích
Giải tích giúp mô hình biết cách tự điều chỉnh tham số để giảm thiểu sai số.

* **Đạo hàm riêng:** Khi một hàm số phụ thuộc vào nhiều biến thì đạo hàm riêng tức là tốc độ thay đổi của hàm số khi thay đổi một biến mà ta xét (giữ cố định các biến còn lại).
* **Gradient:** Là một vector mà các phần tử của nó là tập hợp tất cả các đạo hàm riêng của hàm số theo từng biến. Về mặt hình học, vector gradient luôn chỉ theo hướng làm hàm số tăng nhanh nhất. Do đó, trong thuật toán tối ưu (*Gradient Descent*), ta đi ngược hướng gradient để tìm điểm cực tiểu của hàm mất mát.
* **Quy tắc chuỗi (Chain Rule):** Là quy tắc tính đạo hàm của hàm hợp, bằng tích các mức độ ảnh hưởng trung gian (tức là tích các đạo hàm). Trong mạng nơ-ron sâu gồm nhiều lớp nối tiếp, sai số ở đầu ra cuối cùng được truyền ngược về từng trọng số ở các lớp đầu thông qua việc nhân liên tiếp các đạo hàm riêng theo quy tắc chuỗi — cơ chế này chính là **lan truyền ngược (Backpropagation)**.
* **Ma trận jacobian:** Khi dữ liệu vào là phi tuyến thì bộ lọc kalman filter không tính toán được khi đó ma trận jacobian sẽ đóng vai trò là 1 công cụ biến phi tuyến thành tuyến tính cục bộ (cực nhỏ ngay tại điểm đang xét) để bộ lọc kalman filter có thể làm công việc của mình.

---

## 3. Xác suất thống kê cơ bản
Giúp xử lý sự bất định (*uncertainty*) trong dữ liệu thực tế và đo lường từ cảm biến.

* **Trung bình:** Là giá trị kỳ vọng, mong muốn, hay trọng tâm phân bố của tập dữ liệu và được tính bằng tổng các giá trị chia cho số lượng mẫu.
* **Phương sai (Variance):** Độ phân tán của dữ liệu xung quanh giá trị trung bình. Phương sai nhỏ nghĩa là dữ liệu tập trung sát giá trị trung bình (độ ổn định cao); phương sai lớn nghĩa là dữ liệu trải rộng và dao động mạnh.
* **Phân phối chuẩn:** Là phân phối xác suất liên tục có đồ thị hình chuông đối xứng qua giá trị trung bình $\mu$. Rất nhiều hiện tượng tự nhiên và sai số đo lường đều tuân theo phân phối này.
* **Nhiễu (Noise):** Là những sai lệch ngẫu nhiên, không mong muốn làm biến dạng tín hiệu hoặc dữ liệu gốc (ví dụ: rung động cơ khí làm sai lệch số đọc từ cảm biến gia tốc, hoặc dữ liệu gán nhãn sai). Trong mô hình hóa, nhiễu thường được giả định là **nhiễu trắng Gaussian** có trung bình bằng $0$ và phương sai $\sigma^2$ đặc trưng cho độ nhiễu của hệ thống.
* **Ma trận hiệp phương sai:** Khi hệ thống của nhiều biến trạng thái thì người ta sẽ gom nó lại thành 1 ma trận hiệp phương sai với đường chéo chính chứa các phần tử var chính là độ mờ, nhiễu hay còn gọi là độ tự tin, khi var càng nhỏ thì độ mờ nhiễu càng ít và độ tự tin càng cao