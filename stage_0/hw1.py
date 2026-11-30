import random
import time
import numpy as np

# 1. NHẬP KÍCH THƯỚC
print("Nhap hang, cot A: ")
rows_A = int(input())
cols_A = int(input()) 

print("Nhap hang, cot B: ")
while True:
    rows_B = int(input())
    if rows_B == cols_A: 
        break
    print("So hang B phai bang so cot A. Nhap lai hang B:")
cols_B = int(input()) 

# 2. KHỞI TẠO MA TRẬN A VÀ B VỚI DỮ LIỆU NGẪU NHIÊN
A = [[random.randint(1, 10) for _ in range(cols_A)] for _ in range(rows_A)]
B = [[random.randint(1, 10) for _ in range(cols_B)] for _ in range(rows_B)]

print(f"\n--- Dang tinh toan ma tran {rows_A}x{cols_B} ---")

# 3. CÁCH 1: NHÂN BẰNG VÒNG LẶP FOR THUẦN (Dùng bộ số A, B)
start_for = time.time()
C_for = []
for i in range(rows_A):
    new_row = []
    for j in range(cols_B):
        sum_val = 0
        for k in range(cols_A):
            sum_val += A[i][k] * B[k][j]
        new_row.append(sum_val)
    C_for.append(new_row)
end_for = time.time()

# 4. CÁCH 2: NHÂN BẰNG NUMPY (Dùng đúng bộ số A, B đó)
# Chuyển A và B sang dạng numpy array để tính
np_A = np.array(A)
np_B = np.array(B)

start_numpy = time.time()
C_numpy = np.dot(np_A, np_B) # Phép nhân ma trận của Numpy
end_numpy = time.time()

# 5. IN KẾT QUẢ SO SÁNH
print("\n" + "="*30)
print(f"Ket qua thoi gian:")
print(f"- Vong lap FOR: {end_for - start_for:.6f} giay")
print(f"- Dung NUMPY  : {end_numpy - start_numpy:.6f} giay")

# Tỷ lệ chênh lệch
if (end_numpy - start_numpy) > 0:
    speedup = (end_for - start_for) / (end_numpy - start_numpy)
    print(f"--> Numpy nhanh gap: {speedup:.1f} lan!")

# Kiểm tra xem 2 cách có ra cùng kết quả không
is_same = np.allclose(np.array(C_for), C_numpy)
print(f"Hai cach co ra cung ket qua khong? {is_same}")
print("="*30)

# Lưu ý: Chỉ in ma trận nếu kích thước nhỏ để tránh rác màn hình
if rows_A <= 5 and cols_B <= 5:
    print("\nMa tran ket qua C:")
    for r in C_for: print(r)