# CẨM NANG ÔN THI CUỐI KỲ: CƠ SỞ ĐIỆN TỬ CÔNG SUẤT (EE2021)
*(Hệ thống hóa Lý thuyết & Phương pháp giải trọn vẹn 100 câu Lý thuyết + 100 Bài tập ôn tập)*

---

# PHẦN 1: CHƯƠNG 1 – BỘ BIẾN ĐỔI DC-DC

## A. LÝ THUYẾT CỐT LÕI (Phủ trọn Câu 001 – 050)

### 1. Khái niệm, Phân loại, Góc phần tư và Ứng dụng (Câu 001, 002, 029, 030, 049)
* **Chức năng:** Biến đổi điện áp một chiều không đổi $V_s$ thành điện áp một chiều $V_o$ có giá trị trung bình điều khiển được bằng cách đóng/ngắt khóa bán dẫn (MOSFET, IGBT) ở tần số cao $f_s$.
* **Tiêu chí phân loại:**
  * *Theo chiều truyền năng lượng:* Một chiều (Buck, Boost, Buck-Boost) hoặc hai chiều (Buck/Boost hai chiều, cầu H).
  * *Theo cực tính điện áp ra:* Không đảo cực (Buck, Boost) hoặc đảo cực (Buck-Boost).
  * *Theo mức điện áp:* Giảm áp ($V_o < V_s$), tăng áp ($V_o > V_s$), tăng-giảm áp.
  * *Theo số góc phần tư trên mặt phẳng $V-I$:*
    * **Góc I ($V_o > 0, I_o > 0$):** Công suất $P = V_o I_o > 0$, nguồn cấp cho tải (chế độ động cơ – Buck).
    * **Góc IV ($V_o > 0, I_o < 0$):** Công suất $P < 0$, tải trả năng lượng về nguồn (hãm tái sinh – Boost).
    * **2 góc phần tư (I & IV):** Bộ đảo dòng (Buck/Boost hai chiều) cho phép dòng đảo chiều, áp giữ nguyên cực tính.
    * **4 góc phần tư (I, II, III, IV):** Cầu H tổng quát, cả áp và dòng đều đảo dấu được.
* **Ứng dụng tiêu biểu:**
  1. *Nguồn máy tính / thiết bị điện tử (SMPS):* Cần ổn áp chính xác, gợn nhỏ, hiệu suất cao.
  2. *Hệ thống năng lượng mặt trời (PV) & lưu trữ pin (BESS):* Kết nối pin với DC-bus, yêu cầu truyền công suất hai chiều (nạp/xả pin) và bám điểm công suất cực đại (MPPT).
  3. *Truyền động xe điện / động cơ DC:* Điều chỉnh tốc độ, mô-men và thu hồi năng lượng khi hãm tái sinh.

### 2. Nguyên lý 2 định luật vàng ở trạng thái xác lập (Câu 008, 009, 039, 040, 041)
* **Cân bằng Volt-Second (trên cuộn cảm $L$):** Ở trạng thái xác lập tuần hoàn, dòng cuộn cảm đầu và cuối chu kỳ bằng nhau ($i_L(T_s) = i_L(0)$), do đó điện áp trung bình trên cuộn cảm trong 1 chu kỳ bằng 0:
  $$\langle v_L \rangle = \frac{1}{T_s}\int_{0}^{T_s} v_L(t)\,dt = 0 \implies V_{L,\text{on}} \cdot D + V_{L,\text{off}} \cdot (1-D) = 0$$
  *(Dùng để suy ra hệ số truyền đạt điện áp $M(D) = V_o/V_s$).*
* **Cân bằng Điện lượng / Ampere-Second (trên tụ điện $C$):** Ở trạng thái xác lập, điện áp trên tụ lặp lại sau mỗi chu kỳ, nên dòng trung bình qua tụ bằng 0:
  $$\langle i_C \rangle = \frac{1}{T_s}\int_{0}^{T_s} i_C(t)\,dt = 0 \implies I_{C,\text{on}} \cdot D + I_{C,\text{off}} \cdot (1-D) = 0$$
  *(Dùng để suy ra quan hệ dòng $I_L$ và $I_o$).*
* **Mô hình trung bình:** Thay các đại lượng đóng ngắt nhanh bằng giá trị trung bình trong 1 chu kỳ $T_s$ để đơn giản hóa việc phân tích điểm làm việc DC và thiết kế bộ điều khiển vòng kín.

### 3. Bảng tổng hợp 3 Topology cơ bản ở chế độ CCM lý tưởng (Câu 003–005, 010–011, 017–021, 042)

| Thông số | Buck (Giảm áp) | Boost (Tăng áp) | Buck-Boost (Đảo cực) |
| :--- | :---: | :---: | :---: |
| **Cực tính $V_o$** | Dương ($+$) | Dương ($+$) | Âm ($-$) (đảo cực) |
| **Hệ số truyền đạt $V_o/V_s$** | $D$ | $\dfrac{1}{1-D}$ | $-\dfrac{D}{1-D}$ |
| **Áp cuộn cảm $v_L$ (ON / OFF)** | $V_s - V_o$ / $-V_o$ | $V_s$ / $V_s - V_o$ | $V_s$ / $V_o$ (với $V_o < 0$) |
| **Dòng cuộn cảm TB $I_L$** | $I_o = \dfrac{V_o}{R}$ | $\dfrac{I_o}{1-D} = \dfrac{V_o}{R(1-D)}$ | $\dfrac{I_o}{1-D} = \dfrac{|V_o|}{R(1-D)}$ |
| **Dòng Diode TB $I_D$** | $(1-D)I_L$ | $(1-D)I_L = I_o$ | $(1-D)I_L = I_o$ |
| **Gợn dòng $\Delta i_L$ (đỉnh-đỉnh)** | $\dfrac{(V_s - V_o)D}{L f_s} = \dfrac{V_o(1-D)}{L f_s}$ | $\dfrac{V_s D}{L f_s}$ | $\dfrac{V_s D}{L f_s}$ |
| **Gợn áp $\Delta V_o$ (bỏ qua ESR)** | $\dfrac{\Delta i_L}{8 C f_s}$ | $\dfrac{I_o D}{C f_s} = \dfrac{V_o D}{R C f_s}$ | $\dfrac{I_o D}{C f_s} = \dfrac{|V_o| D}{R C f_s}$ |
| **Áp khóa cực đại ($V_{S,\max}, V_{D,\max}$)** | $V_s$ | $V_o$ | $V_s + |V_o|$ |
| **Dạng dòng nguồn $i_s$** | Gián đoạn (xung) | Liên tục ($i_s = i_L$) | Gián đoạn (xung) |

### 4. Chế độ CCM, DCM và Biên giới hạn (Câu 006, 007, 024)
* **CCM (Continuous Conduction Mode):** Dòng cuộn cảm luôn dương trong suốt chu kỳ ($i_{L,\min} > 0$). Điện áp ra $V_o$ chỉ phụ thuộc $V_s$ và $D$, không phụ thuộc tải $R$.
* **DCM (Discontinuous Conduction Mode):** Dòng cuộn cảm giảm về 0 trước khi hết chu kỳ và duy trì bằng 0 trong khoảng thời gian còn lại. Khi đó, $V_o$ phụ thuộc cả vào tải $R$, $L$, $f_s$ (và tăng cao hơn giá trị CCM).
* **Điều kiện biên CCM/DCM:** Xảy ra khi dòng đáy cuộn cảm vừa chạm 0:
  $$I_{L,\min} = I_L - \frac{\Delta i_L}{2} = 0 \iff I_L = \frac{\Delta i_L}{2}$$
  * **Buck:** $L_{\text{crit}} = \dfrac{(1-D)R}{2 f_s}$ (CCM khi $L > L_{\text{crit}}$ hoặc $I_o > \dfrac{\Delta i_L}{2}$).
  * **Boost:** $L_{\text{crit}} = \dfrac{D(1-D)^2 R}{2 f_s}$ hoặc $R_{\text{crit}} = \dfrac{2 L f_s}{D(1-D)^2}$ (CCM khi $R < R_{\text{crit}}$).

### 5. Vai trò linh kiện, Gợn sóng, Điều khiển & Thực tế (Câu 012–016, 022–028, 031–038, 043–050)
* **Vai trò linh kiện:**
  * *Cuộn cảm $L$:* Tích trữ/truyền năng lượng từ trường, làm phẳng dòng điện. Chọn $L$ lớn $\rightarrow$ $\Delta i_L$ nhỏ, dễ vào CCM nhưng kích thước lớn, tổn hao đồng tăng, đáp ứng quá độ chậm.
  * *Tụ điện $C$:* Tích trữ năng lượng điện trường, lọc phẳng điện áp ra. Dòng qua tụ $i_C$ thay đổi theo trạng thái khóa để bù trừ phần chênh lệch giữa dòng cấp (từ $L$ hoặc $D$) và dòng tải $I_o$. Chọn $C$ lớn $\rightarrow$ $\Delta V_o$ nhỏ nhưng cồng kềnh, dòng nạp khởi động lớn.
  * *Diode tự do (Freewheeling diode):* Tạo đường khép kín cho dòng cuộn cảm khi khóa chính ngắt, tránh quá áp cảm ứng $L\frac{di}{dt}$ đánh thủng khóa.
* **Ảnh hưởng của $f_s$ và ESR:**
  * Tăng $f_s \rightarrow$ giảm $\Delta i_L, \Delta V_o$, giảm kích thước $L, C$; **nhưng** tăng tổn hao chuyển mạch ($P_{sw} \propto f_s$) và nhiễu EMI.
  * **ESR của tụ:** Gây thêm thành phần gợn áp $\Delta V_{\text{ESR}} = \Delta i_C \cdot R_{\text{ESR}}$, đôi khi lớn hơn cả gợn áp điện dung.
* **Điều khiển:**
  * *Vòng hở:* Đơn giản nhưng không ổn định được $V_o$ khi nguồn $V_s$ hoặc tải $R$ thay đổi.
  * *Vòng kín:* Đo hồi tiếp $V_o$, so sánh với $V_{\text{ref}}$, qua bộ điều khiển (PI/PID) tạo $u_{dk}$ điều chỉnh $D$ để giữ $V_o$ ổn định. Cần xét tính ổn định (biên độ, pha) để tránh dao động hoặc mất ổn định khi tải thay đổi đột ngột.
  * *PWM tần số cố định vs tần số thay đổi (Hysteresis):* Tần số cố định dễ thiết kế bộ lọc EMI; tần số thay đổi đáp ứng nhanh nhưng phổ nhiễu trải rộng, khó lọc.
* **Tổn hao & Hiệu suất:**
  * *Tổn hao dẫn:* $P_{\text{cond,MOSFET}} = I_{S,\text{rms}}^2 R_{DS(\text{on})}$, $P_{\text{cond,D}} = V_F I_{D,\text{avg}}$, $P_{L} = I_{L,\text{rms}}^2 R_L$. (Sụt áp thuận $V_F$ và $R_{DS(\text{on})}$ làm giảm $V_o$ thực tế).
  * *Tổn hao chuyển mạch:* Xảy ra trong thời gian bật/tắt ($t_{\text{on}}, t_{\text{off}}$) khi áp và dòng trùng lấp nhau, tỉ lệ thuận với $f_s$.
  * *Hiệu suất:* $\eta = \dfrac{P_{\text{out}}}{P_{\text{in}}} = \dfrac{P_{\text{out}}}{P_{\text{out}} + P_{\text{loss}}}$.
* **An toàn, EMI & Đo kiểm:**
  * Chọn định mức khóa: $V_{\text{đm}} \ge (1.5 \div 2) V_{S,\max}$, $I_{\text{đm}} \ge (1.5 \div 2) I_{S,\text{peak}}$.
  * *Nhiễu EMI:* Do tốc độ biến thiên $dv/dt$ và $di/dt$ rất lớn ở cạnh chuyển mạch. Biện pháp giảm: thêm mạch snubber, lọc EMI đầu vào, bố trí mạch in (layout) gọn giảm diện tích vòng dòng cao tần, giảm tốc độ kích cổng.
  * *Đo kiểm phòng thí nghiệm:* Đo $V_s, V_o$ (DC + gợn AC coupling), dòng $i_L$ (current probe), tín hiệu kích $v_{GS}$, điện áp $v_{DS}$ và nhiệt độ linh kiện.

---

## B. CÁC DẠNG BÀI TẬP CỐT LÕI CHƯƠNG 1 (Đủ giải trọn Bài 001 – 050)

### Dạng 1: Buck lý tưởng CCM (Áp dụng cho Bài 001 – 010)
* **Công thức:**
  1. $V_o = D \cdot V_s$
  2. $I_o = I_L = \dfrac{V_o}{R}$
  3. $\Delta i_L = \dfrac{(V_s - V_o)D}{L f_s}$
  4. $\Delta V_o = \dfrac{\Delta i_L}{8 C f_s}$
* **Ví dụ mẫu (Bài 001):** $V_s = 36\text{ V}, D = 0.25, L = 2.20\text{ mH}, C = 220\text{ }\mu\text{F}, f_s = 20\text{ kHz}, R = 12\text{ }\Omega$.
  * $V_o = 0.25 \times 36 = 9\text{ V}$.
  * $I_o = I_L = \dfrac{9}{12} = 0.75\text{ A}$.
  * $\Delta i_L = \dfrac{(36 - 9) \times 0.25}{2.2 \times 10^{-3} \times 20 \times 10^3} = \dfrac{6.75}{44} \approx 0.1534\text{ A}$.
  * $\Delta V_o = \dfrac{0.1534}{8 \times 220 \times 10^{-6} \times 20 \times 10^3} = \dfrac{0.1534}{35.2} \approx 4.36\text{ mV}$.
  * **Cách vẽ giản đồ 1 chu kỳ ($T_s = 50\text{ }\mu\text{s}, DT_s = 12.5\text{ }\mu\text{s}$):**
    * $v_L$: Bằng $+27\text{ V}$ trong $[0, DT_s]$; bằng $-9\text{ V}$ trong $[DT_s, T_s]$.
    * $i_L$: Dạng tam giác quanh $0.75\text{ A}$, tăng tuyến tính từ $I_{\min} = 0.75 - 0.0767 = 0.673\text{ A}$ lên $I_{\max} = 0.827\text{ A}$ trong $[0, DT_s]$, sau đó giảm tuyến tính về $0.673\text{ A}$.
    * $i_C = i_L - I_o$: Dạng tam giác quanh $0$, đi từ $-0.0767\text{ A}$ lên $+0.0767\text{ A}$ rồi về $-0.0767\text{ A}$.

### Dạng 2: Boost lý tưởng CCM (Áp dụng cho Bài 011 – 020)
* **Công thức:**
  1. $V_o = \dfrac{V_s}{1-D}$
  2. $I_o = \dfrac{V_o}{R}$; $I_L = \dfrac{I_o}{1-D}$; $I_{D,\text{avg}} = I_o$
  3. $\Delta i_L = \dfrac{V_s D}{L f_s}$
  4. $\Delta V_o = \dfrac{I_o D}{C f_s}$
  5. Điện áp khóa cực đại trên MOSFET và Diode: $V_{S,\max} = V_{D,\max} = V_o$.
* **Ví dụ mẫu (Bài 011):** $V_s = 18\text{ V}, D = 0.3, L = 0.47\text{ mH}, C = 330\text{ }\mu\text{F}, f_s = 25\text{ kHz}, R = 12\text{ }\Omega$.
  * $V_o = \dfrac{18}{1 - 0.3} = 25.71\text{ V}$.
  * $I_o = \dfrac{25.71}{12} = 2.14\text{ A} \implies I_{D,\text{avg}} = 2.14\text{ A}$.
  * $I_L = \dfrac{2.14}{1 - 0.3} = 3.06\text{ A}$.
  * $\Delta i_L = \dfrac{18 \times 0.3}{0.47 \times 10^{-3} \times 25 \times 10^3} = 0.460\text{ A}$.
  * $\Delta V_o = \dfrac{2.14 \times 0.3}{330 \times 10^{-6} \times 25 \times 10^3} = 0.0778\text{ V} = 77.8\text{ mV}$.
  * Điện áp khóa linh kiện: $V_{S,\max} = V_{D,\max} = 25.71\text{ V}$.

### Dạng 3: Buck-Boost đảo cực lý tưởng CCM (Áp dụng cho Bài 021 – 030)
* **Công thức:**
  1. $V_o = -V_s \dfrac{D}{1-D}$ (có dấu âm); $|V_o| = V_s \dfrac{D}{1-D}$
  2. $I_o = \dfrac{|V_o|}{R}$; $I_L = \dfrac{I_o}{1-D}$
  3. $\Delta i_L = \dfrac{V_s D}{L f_s}$
  4. Đường dòng: Khi khóa ON ($0 \to DT_s$), dòng qua khóa $i_S = i_L$, $i_D = 0$ (cuộn cảm tích năng lượng từ nguồn). Khi khóa OFF ($DT_s \to T_s$), $i_S = 0$, dòng qua diode $i_D = i_L$ (cuộn cảm xả năng lượng sang tụ và tải).

### Dạng 4: Kiểm tra biên CCM/DCM (Áp dụng cho Bài 031 – 040)
* **Phương pháp chung:** Giả sử mạch chạy CCM $\rightarrow$ tính $I_L$ và $\Delta i_L \rightarrow$ tính $I_{L,\min} = I_L - \dfrac{\Delta i_L}{2}$.
  * Nếu $I_{L,\min} > 0 \implies$ **CCM**. Nếu $I_{L,\min} \le 0 \implies$ **DCM** (mô hình CCM không còn đúng).
* **Ví dụ Buck (Bài 031):** $V_s = 24\text{ V}, D = 0.25, L = 1\text{ mH}, f_s = 20\text{ kHz}, R = 8\text{ }\Omega$.
  * $V_o = 6\text{ V} \implies I_L = I_o = 6/8 = 0.75\text{ A}$.
  * $\Delta i_L = \dfrac{(24-6)\times 0.25}{10^{-3}\times 20\times 10^3} = 0.225\text{ A}$.
  * $I_{L,\min} = 0.75 - 0.225/2 = 0.6375\text{ A} > 0 \implies$ **CCM**.
  * $L_{\text{crit}} = \dfrac{(1-D)R}{2 f_s} = \dfrac{0.75 \times 8}{2 \times 20 \times 10^3} = 0.15\text{ mH}$.
* **Ví dụ Boost (Bài 036):** $V_s = 18\text{ V}, D = 0.35, L = 0.56\text{ mH}, f_s = 30\text{ kHz}, R = 6\text{ }\Omega$.
  * $V_o = 18/0.65 = 27.69\text{ V} \implies I_o = 4.615\text{ A} \implies I_L = 4.615/0.65 = 7.10\text{ A}$.
  * $\Delta i_L = \dfrac{18 \times 0.35}{0.56 \times 10^{-3} \times 30 \times 10^3} = 0.375\text{ A}$.
  * $I_{L,\min} = 7.10 - 0.1875 = 6.91\text{ A} > 0 \implies$ **CCM**.
  * Tải tới hạn: $R_{\text{crit}} = \dfrac{2 L f_s}{D(1-D)^2} = \dfrac{2 \times 0.56\times 10^{-3} \times 30\times 10^3}{0.35 \times 0.65^2} = 227.2\text{ }\Omega$.

### Dạng 5: Phân tích gợn áp Buck-Boost & Giảm gợn 30% (Áp dụng cho Bài 041 – 045)
* Tính $V_o, I_o, I_L, \Delta i_L$ như Dạng 3, và $\Delta V_o = \dfrac{I_o D}{C f_s}$.
* **Để giảm $\Delta V_o$ đi 30%** (tức $\Delta V_o' = 0.7 \Delta V_o$): Vì $\Delta V_o \propto \dfrac{1}{C f_s}$, ta cần **tăng $C$ hoặc tăng $f_s$** lên $\dfrac{1}{0.7} \approx 1.429$ lần (tăng thêm $42.9\%$).

### Dạng 6: Lập phương trình trạng thái & Chứng minh hệ số truyền đạt (Áp dụng cho Bài 046 – 050)
* **Trình tự chuẩn (với Buck):**
  * *Trạng thái 1 ($S$ ON, $0 \to DT_s$):* $L\dfrac{di_L}{dt} = V_s - v_C$; $C\dfrac{dv_C}{dt} = i_L - \dfrac{v_C}{R}$.
  * *Trạng thái 2 ($S$ OFF, $DT_s \to T_s$):* $L\dfrac{di_L}{dt} = -v_C$; $C\dfrac{dv_C}{dt} = i_L - \dfrac{v_C}{R}$.
  * *Cân bằng Volt-Second:* $(V_s - V_o)D + (-V_o)(1-D) = 0 \implies \dfrac{V_o}{V_s} = D$.
  * *Cân bằng Điện lượng:* $(I_L - I_o)D + (I_L - I_o)(1-D) = 0 \implies I_L = I_o = \dfrac{V_o}{R}$.
  * Thay số của đề bài để đối chiếu $V_o, I_L$.

---

# PHẦN 2: CHƯƠNG 2 – BỘ NGHỊCH LƯU DC-AC

## A. LÝ THUYẾT CỐT LÕI (Phủ trọn Câu 051 – 100)

### 1. Định nghĩa, Phân loại & Ứng dụng (Câu 051, 052, 091–094)
* **Định nghĩa:** Biến đổi nguồn một chiều (DC) thành nguồn xoay chiều (AC) có biên độ, tần số và góc pha điều khiển được.
* **Phân loại:**
  * *VSI (Nghịch lưu nguồn áp):* Nguồn vào là nguồn áp cứng (tụ $C_{dc}$ lớn song song). Áp ra có dạng xung vuông/PWM, dòng ra phụ thuộc tải.
  * *CSI (Nghịch lưu nguồn dòng):* Nguồn vào là nguồn dòng cứng (cuộn cảm $L_{dc}$ lớn nối tiếp). Dòng ra có dạng xung, áp ra phụ thuộc tải.
  * *Theo số pha:* 1 pha (nửa cầu, cầu H) cho công suất nhỏ/dân dụng (UPS, PV áp mái); 3 pha cho công suất trung bình/lớn (biến tần động cơ VFD, lưới điện 3 pha, xe điện).
* **Ứng dụng:**
  * *PV nối lưới:* Chuyển DC từ pin mặt trời thành AC sin, yêu cầu đồng bộ tần số, pha, biên độ với lưới (PLL) và $THD_I < 5\%$.
  * *Truyền động động cơ AC:* Thay đổi tần số $f_1$ để chỉnh tốc độ ($n \propto f_1$), kết hợp chỉnh biên độ áp theo luật $V/f = \text{const}$ để giữ từ thông không đổi.

### 2. Nghịch lưu 1 pha: Cấu trúc, Trạng thái, Dead-time & Tải RL (Câu 053–060, 088, 098)
* **Nửa cầu (Half-bridge):** 2 khóa ($S_1, S_4$) + 2 tụ chia áp ($C_1 = C_2$). Áp ra chỉ có 2 mức $\pm V_{dc}/2$. Nhược điểm: áp ra chỉ bằng nửa cầu H, tụ chia áp phải rất lớn.
* **Cầu H (Full-bridge):** 4 khóa ($S_1, S_4$ nhánh A; $S_3, S_2$ nhánh B).
  * *4 trạng thái:* $(S_1, S_2) = (1,1) \to +V_{dc}$; $(0,0) \to -V_{dc}$; $(1,0)$ và $(0,1) \to 0$ (trạng thái tự do).
* **Khóa bổ sung & Shoot-through:** Hai khóa cùng một nhánh phải kích đối nghịch ($S_1 + S_4 = 1$). Tuyệt đối không đóng đồng thời 2 khóa cùng nhánh vì sẽ gây ngắn mạch nguồn DC (**shoot-through**), phá hủy linh kiện.
* **Dead-time (Thời gian chết):** Khoảng thời gian trễ ngắn chèn vào khi chuyển mạch (cả 2 khóa cùng nhánh đều tắt) để khóa đang dẫn kịp tắt hẳn trước khi khóa kia bật. *Ảnh hưởng:* Gây méo dạng điện áp ra (giảm biên độ cơ bản, sinh hài bậc thấp 3, 5, 7 tùy chiều dòng tải).
* **Diode song song ngược & Tải RL:** Với tải RL, dòng $i$ trễ pha áp $u$ một góc $\varphi_1 = \arctan(\omega L / R)$. Khi điện áp cầu đổi dấu nhưng dòng cảm chưa kịp đổi chiều, dòng tải sẽ chạy qua **diode ngược** để trả năng lượng từ cuộn cảm về nguồn DC (tạo đường dòng hồi tiếp).

### 3. Kỹ thuật điều khiển Nghịch lưu 1 pha (Câu 061–070, 095, 096)
* **Điều khiển sóng vuông (Square-wave):** $S_1, S_2$ dẫn $180^\circ$ đầu ($+V_{dc}$), $S_3, S_4$ dẫn $180^\circ$ sau ($-V_{dc}$).
  * Vì sóng vuông đối xứng nửa chu kỳ ($u(\omega t + \pi) = -u(\omega t)$), khai triển Fourier **chỉ có hài bậc lẻ ($1, 3, 5, 7\dots$), không có hài chẵn và DC**:
    $$u_{AB}(t) = \sum_{n=1,3,5\dots} \frac{4 V_{dc}}{n\pi}\sin(n\omega t)$$
  * Không chỉnh được biên độ áp ra nếu $V_{dc}$ cố định; $THD_U = 48.3\%$.
* **Điều khiển SinPWM:** So sánh sóng sin tham chiếu $u_{\text{ref}}$ (tần số $f_1$, biên độ $U_{\text{ref},m}$) với sóng mang tam giác $u_{\text{tri}}$ (tần số $f_c$, biên độ $U_{\text{tri},m}$). Giao điểm xác định thời điểm bật/tắt khóa.
  * **Chỉ số điều biên:** $M = m_a = \dfrac{U_{\text{ref},m}}{U_{\text{tri},m}}$.
  * **Tỷ số tần số:** $m_f = \dfrac{f_c}{f_1}$. Tăng $m_f$ đẩy các nhóm hài lên tần số cao, dễ lọc nhưng tăng tổn hao đóng cắt.
  * **Vùng tuyến tính ($0 \le M \le 1$):** Biên độ hài cơ bản tỉ lệ tuyến tính với $M$: $U_{1m} = M \cdot V_{dc}$ (cầu H).
  * **Quá điều chế ($M > 1$):** Sóng sin vượt đỉnh sóng mang $\rightarrow$ mất xung, quan hệ phi tuyến, xuất hiện hài bậc thấp (3, 5, 7...), dần tiến tới dạng sóng vuông ($U_{1m,\max} = \frac{4}{\pi}V_{dc}$).
* **So sánh Bipolar PWM vs Unipolar PWM (Cầu H):**
  * *Bipolar (Lưỡng cực):* $S_1=S_2$, áp ra 2 mức $\pm V_{dc}$. Bước nhảy $2V_{dc}$, nhóm hài đầu tiên quanh $m_f$ (tần số xung ra $f_c$).
  * *Unipolar (Đơn cực):* Dùng thêm mức 0, áp ra 3 mức ($+V_{dc}, 0, -V_{dc}$). Bước nhảy $V_{dc}$, với kiểu phase-shift/dual tần số xung ra nhân đôi ($2f_c$), nhóm hài đầu tiên dịch lên quanh $2m_f \pm 1 \implies$ nhấp nhô dòng giảm 4 lần, phổ hài tốt hơn hẳn.
* **Chỉnh áp bằng $M$ vs chỉnh $V_{dc}$:** Chỉnh bằng $M$ nhanh, không cần thêm mạch công suất, nhưng $M$ quá nhỏ làm tăng $THD_U$. Chỉnh bằng $V_{dc}$ giữ được $M$ tối ưu nhưng cần thêm tầng DC-DC hoặc chỉnh lưu có điều khiển (tốn kém, chậm hơn).

### 4. Nghịch lưu áp 3 pha 2 mức (Câu 071–079)
* **Cấu trúc:** 3 nhánh A ($S_1, S_4$), B ($S_3, S_6$), C ($S_5, S_2$) nối tải sao (Y) cân bằng có điểm trung tính $n$ cô lập (không nối nguồn DC).
* **Các loại điện áp:**
  * *Điện áp cực (so với điểm giữa $O$ hoặc cực âm $N$):* $v_{AO} \in \{\pm V_{dc}/2\}$, $v_{AN} \in \{0, V_{dc}\}$.
  * *Điện áp dây:* $v_{AB} = v_{AO} - v_{BO} = v_{AN} - v_{BN}$ (3 mức: $+V_{dc}, 0, -V_{dc}$).
  * *Điện áp pha tải sao:* $v_A = v_{AO} - v_{nO} = \dfrac{2v_{AO} - v_{BO} - v_{CO}}{3}$ (5 mức: $0, \pm V_{dc}/3, \pm 2V_{dc}/3$).
  * *Dịch chuyển trung tính tải ($v_{nO} = v_{\text{com}}$):* $v_{nO} = \dfrac{v_{AO} + v_{BO} + v_{CO}}{3}$.
* **Six-step (Điều khiển 6 bước):** Mỗi khóa dẫn $180^\circ$, 3 nhánh lệch nhau $120^\circ$. Trình tự 6 trạng thái tích cực: $101 \to 100 \to 110 \to 010 \to 011 \to 001$. Đổi thứ tự pha điều khiển (VD: A-C-B) sẽ đảo chiều quay từ trường động cơ.
* **SinPWM 3 pha:** Dùng 3 sóng sin tham chiếu lệch nhau $120^\circ$ so sánh với chung 1 sóng mang tam giác.
* **Hài bội ba (Triplen harmonics: $3, 9, 15\dots$):** Đồng pha ở cả 3 nhánh nên khi lấy hiệu tạo điện áp dây ($v_{AB} = v_{AO} - v_{BO}$), mọi hài bội 3 đều **tự triệt tiêu hoàn toàn**. Do đó nên chọn $m_f$ là số lẻ, bội của 3.

### 5. Chất lượng điện năng, Công suất & Thực tế (Câu 080–087, 089–090, 097, 099–100)
* **Độ méo hài tổng (THD):**
  $$THD_U = \frac{\sqrt{\sum_{h \ge 2} U_h^2}}{U_1} = \sqrt{\frac{U_{\text{rms}}^2}{U_1^2} - 1}, \qquad THD_I = \frac{\sqrt{\sum_{h \ge 2} I_h^2}}{I_1}$$
* **Tải cảm & Hài dòng:** Trở kháng tải ở hài bậc $n$ là $Z_n = \sqrt{R^2 + (n\omega_1 L)^2}$. Vì $Z_n$ tăng theo $n$, cuộn cảm tự đóng vai trò bộ lọc thông thấp, làm $THD_I$ nhỏ hơn nhiều so với $THD_U$.
* **Bộ lọc LC / LCL:** Lọc bỏ hài tần số chuyển mạch để áp/dòng ra gần sin. Cần cân nhắc tần số cắt (xa $f_1$ và $f_c$), độ sụt áp cơ bản, cộng hưởng và kích thước.
* **Công suất & Hệ số công suất:**
  * Công suất tác dụng cơ bản (1 pha): $P_1 = U_1 I_1 \cos\varphi_1 = I_1^2 R$.
  * Khi dòng méo, hệ số công suất tổng: $PF = \dfrac{I_1}{I_{\text{rms}}} \cos\varphi_1 = \dfrac{\cos\varphi_1}{\sqrt{1 + THD_I^2}} < \cos\varphi_1$.
* **Tổn hao & Hiệu suất:** Gồm tổn hao dẫn ($\propto I^2$) và tổn hao chuyển mạch ($\propto f_c$). $\eta = P_{\text{out}}/P_{\text{in}}$.
* **Hậu quả của sóng hài:** Tăng tổn hao đồng/sắt, gây nóng động cơ/máy biến áp, tạo mô-men đập mạch (rung ồn), gây nhiễu điện từ (EMI).
* **Đo kiểm an toàn bằng Oscilloscope:** Không nối trực tiếp mass của que đo vào điểm có điện thế cao (dễ ngắn mạch qua đất); phải dùng **que đo vi sai cách ly (differential probe)** hoặc máy hiện sóng cách ly kênh.
* **Sai khác mạch thực tế vs lý tưởng:** Do dead-time, sụt áp thuận trên khóa/diode, dao động điện áp $V_{dc}$, điện cảm/điện dung ký sinh gây vọt lố (overshoot) khi chuyển mạch.

---

## B. CÁC DẠNG BÀI TẬP CỐT LÕI CHƯƠNG 2 (Đủ giải trọn Bài 051 – 100)

### Dạng 7: Cầu H 1 pha sóng vuông Bipolar tải RL (Áp dụng cho Bài 051 – 060)
* **Công thức:**
  1. Mức điện áp đầu ra: $+V_{dc}$ và $-V_{dc}$.
  2. Trị hiệu dụng điện áp ra: $U_{\text{rms}} = V_{dc}$.
  3. Thành phần cơ bản RMS: $U_{1,\text{rms}} = \dfrac{2\sqrt{2}}{\pi} V_{dc} \approx 0.9003 \, V_{dc}$.
  4. Hài bậc $n$ ($n = 3, 5\dots$): $U_{n,\text{rms}} = \dfrac{U_{1,\text{rms}}}{n}$.
  5. Trở kháng ở bậc $n$: $Z_n = \sqrt{R^2 + (n \cdot 2\pi f_1 L)^2} \implies I_{n,\text{rms}} = \dfrac{U_{n,\text{rms}}}{Z_n}$.
* **Ví dụ mẫu (Bài 051):** $V_{dc} = 220\text{ V}, f_1 = 50\text{ Hz}, R = 8\text{ }\Omega, L = 15\text{ mH}$.
  * Mức áp ra: $\pm 220\text{ V}$; $U_{\text{rms}} = 220\text{ V}$.
  * $U_{1,\text{rms}} = \dfrac{2\sqrt{2}}{\pi}(220) = 198.07\text{ V}$.
  * $\omega_1 L = 2\pi(50)(0.015) = 4.712\text{ }\Omega \implies Z_1 = \sqrt{8^2 + 4.712^2} = 9.285\text{ }\Omega \implies I_{1,\text{rms}} = \dfrac{198.07}{9.285} = 21.33\text{ A}$.
  * Bậc 3: $U_3 = 198.07/3 = 66.02\text{ V}$; $Z_3 = \sqrt{8^2 + (3\times 4.712)^2} = 16.24\text{ }\Omega \implies I_3 = \dfrac{66.02}{16.24} = 4.07\text{ A}$.
  * Bậc 5: $U_5 = 198.07/5 = 39.61\text{ V}$; $Z_5 = \sqrt{8^2 + (5\times 4.712)^2} = 24.88\text{ }\Omega \implies I_5 = \dfrac{39.61}{24.88} = 1.59\text{ A}$.

### Dạng 8: Cầu H 1 pha SinPWM tuyến tính (Áp dụng cho Bài 061 – 070)
* **Công thức:**
  1. $U_{1,\text{rms}} = \dfrac{M \cdot V_{dc}}{\sqrt{2}}$.
  2. $Z_1 = \sqrt{R^2 + (2\pi f_1 L)^2}$, $\varphi_1 = \arctan\left(\dfrac{2\pi f_1 L}{R}\right)$.
  3. $I_{1,\text{rms}} = \dfrac{U_{1,\text{rms}}}{Z_1}$.
  4. $m_f = \dfrac{f_c}{f_1}$.
* **Ví dụ mẫu (Bài 061):** $V_{dc} = 300\text{ V}, M = 0.65, f_1 = 50\text{ Hz}, f_c = 2.0\text{ kHz}, R = 2\text{ }\Omega, L = 12\text{ mH}$.
  * $U_{1,\text{rms}} = \dfrac{0.65 \times 300}{\sqrt{2}} = 137.89\text{ V}$.
  * $X_1 = 2\pi(50)(0.012) = 3.770\text{ }\Omega \implies Z_1 = \sqrt{2^2 + 3.770^2} = 4.268\text{ }\Omega$.
  * $\varphi_1 = \arctan(3.770/2) = 62.05^\circ$ (dòng trễ pha áp).
  * $I_{1,\text{rms}} = \dfrac{137.89}{4.268} = 32.31\text{ A}$; $m_f = \dfrac{2000}{50} = 40$.
  * *Vẽ giản đồ:* Vẽ sóng tam giác biên độ $\pm 1$ (tần số $f_c$) và sóng sin biên độ $M = 0.65$ (tần số $f_1$). Đánh dấu giao điểm: khi $u_{\text{ref}} > u_{\text{tri}} \to u_{AB} = +V_{dc}$, ngược lại $u_{AB} = -V_{dc}$.

### Dạng 9: Thành phần cơ bản 1 pha cấp tải RL (Áp dụng cho Bài 071 – 080)
* **Công thức:**
  1. $|Z_1| = \sqrt{R^2 + (2\pi f_1 L)^2}$; $\varphi_1 = \arctan\left(\dfrac{2\pi f_1 L}{R}\right)$.
  2. $I_{1,\text{rms}} = \dfrac{U_{1,\text{rms}}}{|Z_1|}$.
  3. Hệ số công suất cơ bản: $\cos\varphi_1 = \dfrac{R}{|Z_1|}$.
  4. Công suất tác dụng cơ bản: $P_1 = U_{1,\text{rms}} I_{1,\text{rms}} \cos\varphi_1 = I_{1,\text{rms}}^2 R$.
* **Ví dụ mẫu (Bài 071):** $U_1 = 230\text{ V}, f_1 = 50\text{ Hz}, R = 3\text{ }\Omega, L = 12\text{ mH}$.
  * $X_1 = 3.770\text{ }\Omega \implies |Z_1| = \sqrt{3^2 + 3.770^2} = 4.818\text{ }\Omega$.
  * $\varphi_1 = \arctan(3.770/3) = 51.49^\circ$; $\cos\varphi_1 = 3/4.818 = 0.623$.
  * $I_1 = 230 / 4.818 = 47.74\text{ A}$; $P_1 = 47.74^2 \times 3 = 6837\text{ W} \approx 6.84\text{ kW}$.

### Dạng 10: Nghịch lưu 3 pha 2 mức Six-step, tải sao (Áp dụng cho Bài 081 – 090)
* **Công thức:**
  1. Áp dây cơ bản RMS: $V_{LL,1,\text{rms}} = \dfrac{\sqrt{6}}{\pi} V_{dc} \approx 0.7797 \, V_{dc}$.
  2. Áp pha cơ bản RMS: $V_{ph,1,\text{rms}} = \dfrac{V_{LL,1,\text{rms}}}{\sqrt{3}} = \dfrac{\sqrt{2}}{\pi} V_{dc} \approx 0.4502 \, V_{dc}$.
  3. Dòng pha cơ bản RMS: $I_{ph,1,\text{rms}} = \dfrac{V_{ph,1,\text{rms}}}{\sqrt{R^2 + (2\pi f_1 L)^2}}$.
* **Bảng 6 trạng thái điện áp cực ($v_{AO}, v_{BO}, v_{CO}$) và áp pha ($v_A, v_B, v_C$) chuẩn:**

| Khoảng ($60^\circ$) | $S_A S_B S_C$ | $v_{AO}, v_{BO}, v_{CO}$ | $v_A$ | $v_B$ | $v_C$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| I ($0^\circ\text{–}60^\circ$) | `101` | $+, -, + \ (V_{dc}/2)$ | $+V_{dc}/3$ | $-2V_{dc}/3$ | $+V_{dc}/3$ |
| II ($60^\circ\text{–}120^\circ$) | `100` | $+, -, - \ (V_{dc}/2)$ | $+2V_{dc}/3$ | $-V_{dc}/3$ | $-V_{dc}/3$ |
| III ($120^\circ\text{–}180^\circ$) | `110` | $+, +, - \ (V_{dc}/2)$ | $+V_{dc}/3$ | $+V_{dc}/3$ | $-2V_{dc}/3$ |
| IV ($180^\circ\text{–}240^\circ$) | `010` | $-, +, - \ (V_{dc}/2)$ | $-V_{dc}/3$ | $+2V_{dc}/3$ | $-V_{dc}/3$ |
| V ($240^\circ\text{–}300^\circ$) | `011` | $-, +, + \ (V_{dc}/2)$ | $-2V_{dc}/3$ | $+V_{dc}/3$ | $+V_{dc}/3$ |
| VI ($300^\circ\text{–}360^\circ$) | `001` | $-, -, + \ (V_{dc}/2)$ | $-V_{dc}/3$ | $-V_{dc}/3$ | $+2V_{dc}/3$ |

* **Ví dụ mẫu (Bài 081):** $V_{dc} = 540\text{ V}, f_1 = 50\text{ Hz}, R = 2\text{ }\Omega, L = 12\text{ mH}$.
  * $V_{LL,1} = 0.7797 \times 540 = 421.0\text{ V}$; $V_{ph,1} = 0.4502 \times 540 = 243.1\text{ V}$.
  * $Z_1 = \sqrt{2^2 + (3.770)^2} = 4.268\text{ }\Omega \implies I_{ph,1} = \dfrac{243.1}{4.268} = 56.96\text{ A}$.
  * Các mức áp pha trong 1 chu kỳ: $\pm \frac{540}{3} = \pm 180\text{ V}$ và $\pm \frac{2\times 540}{3} = \pm 360\text{ V}$.

### Dạng 11: Nghịch lưu 3 pha SinPWM, tải sao (Áp dụng cho Bài 091 – 100)
* **Công thức (vùng tuyến tính $M \le 1$):**
  1. Áp pha cơ bản RMS: $V_{ph,1,\text{rms}} = \dfrac{M \cdot V_{dc}}{2\sqrt{2}} \approx 0.3536 \, M V_{dc}$.
  2. Áp dây cơ bản RMS: $V_{LL,1,\text{rms}} = \sqrt{3} \, V_{ph,1,\text{rms}} = \dfrac{\sqrt{3}}{2\sqrt{2}} M V_{dc} \approx 0.6124 \, M V_{dc}$.
  3. Dòng pha cơ bản RMS: $I_{ph,1,\text{rms}} = \dfrac{V_{ph,1,\text{rms}}}{\sqrt{R_{\text{pha}}^2 + (2\pi f_1 L_{\text{pha}})^2}}$, góc $\varphi = \arctan\left(\dfrac{2\pi f_1 L_{\text{pha}}}{R_{\text{pha}}}\right)$.
* **Ví dụ mẫu (Bài 091):** $V_{dc} = 600\text{ V}, M = 0.7, f_1 = 50\text{ Hz}, m_f = 15, R = 1.5\text{ }\Omega, L = 12\text{ mH}$.
  * $V_{ph,1} = \dfrac{0.7 \times 600}{2\sqrt{2}} = 148.49\text{ V}$; $V_{LL,1} = \sqrt{3} \times 148.49 = 257.20\text{ V}$.
  * $X_1 = 3.770\text{ }\Omega \implies Z_1 = \sqrt{1.5^2 + 3.770^2} = 4.057\text{ }\Omega$.
  * $I_{ph,1} = \dfrac{148.49}{4.057} = 36.60\text{ A}$; $\varphi = \arctan(3.770/1.5) = 68.30^\circ$.
  * *Vẽ giản đồ:* Vẽ 3 sóng sin $u_{dkA}, u_{dkB}, u_{dkC}$ biên độ $M = 0.7$ lệch nhau $120^\circ$ trên cùng sóng mang tam giác biên độ $\pm 1$ (có $m_f = 15$ chu kỳ sóng mang trong 1 chu kỳ sin). Xung nhánh A ($S_1$): mức 1 khi $u_{dkA} > u_{\text{tri}}$, mức 0 khi $u_{dkA} < u_{\text{tri}}$.

---

# PHẦN 3: LỘ TRÌNH ÔN TẬP NHANH TRƯỚC KỲ THI

1. **Bước 1 – Thuộc lòng 2 bảng công thức vàng:** Bảng 3 Topology DC-DC (Buck, Boost, Buck-Boost) và Bảng công thức DC-AC (1 pha sóng vuông/SinPWM, 3 pha Six-step/SinPWM).
2. **Bước 2 – Luyện bấm máy 11 dạng bài tập:** Làm mỗi dạng 2 bài trong ngân hàng `CK_DTCS.pdf` (tổng cộng 22 bài) để quen tay với đơn vị ($\text{mH} = 10^{-3}$, $\mu\text{F} = 10^{-6}$, $\text{kHz} = 10^3$) và cách trình bày.
3. **Bước 3 – Quét nhanh 100 câu lý thuyết:** Đối chiếu từng câu hỏi trong đề cương với mục lý thuyết tương ứng ở Phần 1A và Phần 2A để đảm bảo không bỏ sót ý nào.