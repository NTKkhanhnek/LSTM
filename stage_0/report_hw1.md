# Báo cáo HW1

Sau khi so sánh thời gian chạy của hàm nhân ma trận bằng vòng lặp `for` và thư viện **NumPy** thì:

* **Đối với ma trận nhỏ (như $3 \times 3$):** Thời gian xử lý là như nhau vì quá đơn giản.
* **Đối với ma trận vừa (như $500 \times 500$):** Vòng lặp `for` mất tận hơn $10\text{ giây}$ để xử lý, trong khi thư viện **NumPy** xử lý chưa đến $0.1\text{ giây}$.

**Kết luận:** Ta thấy thư viện **NumPy** xử lý nhanh gấp hàng trăm lần so với vòng lặp `for` vì thư viện NumPy được code bằng ngôn ngữ C.

## Kết quả thực nghiệm (Terminal Output)

```text
Nhap hang, cot A:
500
500
Nhap hang, cot B:
500
500

--- Dang tinh toan ma tran 500x500 ---

==============================
Ket qua thoi gian:
- Vong lap FOR: 10.644092 giay
- Dung NUMPY  : 0.047391 giay
--> Numpy nhanh gap: 224.6 lan!
Hai cach co ra cung ket qua khong? True
```