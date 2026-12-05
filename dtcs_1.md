# TÀI LIỆU ÔN THI CUỐI KỲ HỌC PHẦN EE2021 – CƠ SỞ ĐIỆN TỬ CÔNG SUẤT

**Phạm vi:** Phủ trọn **100% Ngân hàng 200 câu ôn tập** (100 câu lý thuyết + 100 bài tập ôn tập) đối chiếu trực tiếp với hệ thống bài giảng của **PGS.TS Nguyễn Văn Nhờ** (Chương 3 Phần 1 & 2: DC–DC & SMPS; Nghịch lưu áp một pha; Nghịch lưu áp ba pha).

---

## 0. LỘ TRÌNH HỌC & BẢNG ĐỐI CHIẾU KÝ HIỆU

### 0.1. Cách học tài liệu này để làm trọn 200 câu
1. **Học chắc bảng đối chiếu ký hiệu** bên dưới vì ngân hàng đề dùng chuẩn tiếng Anh quốc tế ($V_s, V_{dc}, M, f_c, f_s$), còn slide thầy dùng ký hiệu Việt hóa ($U, U_d, m_a, f_s, f$).
2. **Phần I (Lý thuyết):** Học theo 11 chuyên đề cốt lõi đã gắn mã `[LT xxx]`, sau đó rà lại **Bảng Checklist 100 câu lý thuyết** ở cuối Phần I để tự kiểm tra khả năng trả lời đủ ý ăn điểm.
3. **Phần II (Bài tập):** Toàn bộ 100 bài tập của thầy thực chất quy về **12 dạng bài chuẩn** (7 dạng DC–DC, 5 dạng DC–AC). Với mỗi dạng, học thuộc **quy trình trình bày từng bước** (đề yêu cầu *"trình bày quá trình giải, không chỉ ghi kết quả cuối cùng"*), làm kỹ **bài mẫu**, vẽ lại **giản đồ chuẩn**, rồi tự làm các bài chọn lọc và đối chiếu với **Phụ lục đáp số 100 bài**.

### 0.2. Bảng đối chiếu ký hiệu (Ngân hàng đề $\leftrightarrow$ Slide thầy Nhờ)

| Đại lượng | Ký hiệu trong Ngân hàng đề (200 câu) | Ký hiệu trong Slide PGS.TS Nguyễn Văn Nhờ | Ghi chú khi làm bài |
| :--- | :---: | :---: | :--- |
| Nguồn DC đầu vào (DC–DC) | $V_s$ | $U$ (Phần 1) / $V_s$ (Phần 2) | Ghi thống nhất theo đề bài ($V_s$) |
| Nguồn DC-link (Nghịch lưu) | $V_{dc}$ | $U_d$ | Trong công thức có thể viết $V_{dc}$ |
| Điện áp ra trung bình (DC–DC) | $V_o$ | $U_t$ (Phần 1) / $V_o$ (Phần 2) | Buck–Boost đảo cực: $V_o < 0$ |
| Tỷ số đóng (duty ratio) | $D$ | $D = T_1/T$ | $0 \le D \le 1$, $T = 1/f_s$ |
| Tần số chuyển mạch (DC–DC) | $f_s$ | $f$ | Chu kỳ $T = 1/f_s$ |
| Tần số cơ bản (DC–AC) | $f_1$ | $f_1$ | Tần số góc $\omega_1 = 2\pi f_1$ |
| Tần số sóng mang (DC–AC) | $f_c$ | $f_s$ | Tỷ số tần số $m_f = f_c / f_1$ |
| Chỉ số điều biên (SinPWM) | $M$ | $m_a$ (vùng tuyến tính $m = m_a \le 1$) | $M = U_{\text{đkm}} / U_{\text{tri}}$ |
| Gợn dòng đỉnh–đỉnh | $\Delta i_L$ | $\Delta i_L$ hay $\Delta I_{pp}$ | $\Delta i_L = I_{L,\max} - I_{L,\min}$ |
| Gợn áp đầu ra đỉnh–đỉnh | $\Delta V_o$ | $\Delta V_o$ | Bỏ qua ESR nếu đề không cho $r_C$ |
| Điện áp cực / dây / pha (3 pha) | $v_{AO}, v_{BO}, v_{CO}$ / $v_{AB}$ / $v_A$ | $v_{AO}$ (áp nghịch lưu) / $v_{AB}$ / $v_A$ | Trung tính nguồn $O$, cực âm $N$, trung tính tải $n$ |

---

# PHẦN I: LÝ THUYẾT CẦN HỌC (PHỦ 100% CÂU 001–100)

## CHƯƠNG 1. BỘ BIẾN ĐỔI DC–DC (Phủ Câu LT 001–050)

### Chuyên đề 1.1. Khái niệm, phân loại, mặt phẳng $V\text{–}A$ và ứng dụng
*(Phủ các câu LT: `001`, `002`, `029`, `030`, `049`)*

1. **Khái niệm bộ biến đổi DC–DC dạng xung (Chopper / SMPS):** Biến đổi một nguồn điện áp một chiều không đổi $V_s$ thành điện áp một chiều có trị trung bình $V_o$ điều chỉnh được thông qua đóng–ngắt liên tục khóa bán dẫn tự chuyển mạch (MOSFET, IGBT, BJT, GTO) ở tần số cao $f_s$.
2. **Tiêu chí phân loại bộ biến đổi DC–DC `[LT 001]`:**
   - **Theo chiều truyền năng lượng:**
     - *Một chiều:* chỉ truyền nguồn $\to$ tải ($P > 0$, như Buck, Boost cơ bản, Buck–Boost) hoặc chỉ tải $\to$ nguồn (Boost hãm tái sinh).
     - *Hai chiều:* truyền được cả hai hướng nguồn $\leftrightarrow$ tải (Bộ đảo dòng 2 khóa, cầu H 4 khóa, Buck/Boost hai chiều cho pin–DC bus).
   - **Theo cực tính điện áp đầu ra:**
     - *Giữ nguyên cực tính:* $V_o$ cùng dấu với $V_s$ (Buck, Boost).
     - *Đảo cực tính:* $V_o$ ngược dấu với $V_s$ (Buck–Boost đảo cực, Cuk).
     - *Đổi dấu hai chiều:* $V_o$ có thể dương hoặc âm (Bộ đảo áp 2 góc, cầu H 4 góc).
   - **Theo số góc phần tư trên mặt phẳng $V\text{–}I$ ($u_t\text{–}i_t$):**
     - *1 góc phần tư (bộ biến đổi đơn):* Góc I (Buck: $U_t > 0, I_t > 0$) hoặc Góc IV (Boost hãm tái sinh: $U_t > 0, I_t < 0$).
     - *2 góc phần tư (bộ biến đổi kép):* Góc I–IV (Bộ đảo dòng: $U_t \ge 0$, $I_t \gtrless 0$) hoặc Góc I–II (Bộ đảo áp cầu không đối xứng: $U_t \gtrless 0$, $I_t \ge 0$).
     - *4 góc phần tư:* Cầu H tổng quát ($U_t \gtrless 0$, $I_t \gtrless 0$).
   - *(Mở rộng theo cách ly từ bài giảng):* Không cách ly (Buck, Boost, Buck–Boost, Cuk) và có cách ly bằng biến áp tần số cao (Flyback, Forward, Push–Pull, Half/Full-Bridge).
3. **Ý nghĩa các góc phần tư trên mặt phẳng $V\text{–}I$ `[LT 029]`:**
   Dấu của $U_t$ và $I_t$ quyết định chiều công suất $P_t = U_t I_t$:
   - **Góc I** ($U_t > 0, I_t > 0 \implies P_t > 0$): Nguồn cấp năng lượng cho tải (động cơ quay thuận).
   - **Góc II** ($U_t < 0, I_t > 0 \implies P_t < 0$): Tải trả năng lượng về nguồn (hãm tái sinh bằng cách đảo cực áp).
   - **Góc III** ($U_t < 0, I_t < 0 \implies P_t > 0$): Nguồn cấp cho tải (động cơ quay ngược).
   - **Góc IV** ($U_t > 0, I_t < 0 \implies P_t < 0$): Tải trả năng lượng về nguồn (hãm tái sinh bằng cách đảo chiều dòng).
4. **Bộ Buck/Boost hai chiều (Bộ đảo dòng) `[LT 030]`:**
   - Cấu tạo gồm 1 nhánh cầu 2 khóa $S_1$ (trên) và $S_4$ (dưới) có diode ngược $D_1, D_4$, kích đối nghịch ($S_1 + S_4 = 1$, có dead-time); cuộn cảm $L$ nối với tải/pin $E$.
   - **Chiều thuận ($I_t > 0$, góc I — chế độ Buck):** $S_1$ đóng cắt PWM; khi $S_1$ dẫn, nguồn $U$ cấp năng lượng qua $S_1$ cho $L, E$ ($i_t$ tăng); khi $S_1$ ngắt, dòng duy trì qua $D_4$ ($i_t$ giảm). Năng lượng truyền từ nguồn áp cao $U$ sang tải áp thấp $E$.
   - **Chiều ngược ($I_t < 0$, góc IV — chế độ Boost):** $S_4$ đóng cắt PWM; khi $S_4$ dẫn, $E$ đẩy dòng ngược qua $S_4$ để tích năng lượng vào $L$; khi $S_4$ ngắt, $E$ và $L$ cùng đẩy dòng qua $D_1$ trả về cực dương của nguồn $U$ (hãm tái sinh / xả pin lên DC bus).
5. **Ứng dụng thực tế & yêu cầu điều chỉnh áp `[LT 002, 049]`:**
   - *Truyền động động cơ DC / Xe điện, tàu điện:* điều chỉnh $U_t$ tỉ lệ với tốc độ quay $\omega$ ($U_t = R_u I_t + E$, $E = K\omega$), giữ dòng khởi động/mômen ổn định, và thực hiện hãm tái sinh trả năng lượng về pin khi giảm tốc.
   - *Hệ thống PV & Lưu trữ năng lượng (Pin – DC bus):* Boost/Buck–Boost làm bộ bám điểm công suất cực đại MPPT cho tấm pin PV khi bức xạ thay đổi; bộ DC–DC hai chiều kết nối pin với DC bus cố định (ví dụ 400 V) vì áp pin biến thiên theo mức sạc (SOC), yêu cầu điều khiển dòng nạp/xả chính xác theo chế độ CC–CV và trao đổi công suất hai chiều linh hoạt.
   - *Nguồn điện tử / vi xử lý (POL, VRM), driver LED:* dùng Buck giảm áp từ bus 12 V–48 V xuống 1–5 V với độ ổn định cao, gợn áp nhỏ bất chấp tải biến thiên nhanh.

---

### Chuyên đề 1.2. Nguyên lý phân tích mạch xác lập & Chế độ CCM / DCM
*(Phủ các câu LT: `006`, `007`, `008`, `009`, `024`, `039`, `040`, `041`)*

1. **Giả thiết phân tích lý tưởng:** Linh kiện đóng cắt không sụt áp dẫn, không tổn hao chuyển mạch; nguồn $V_s$ phẳng; tụ $C$ đủ lớn nên $v_o(t) \approx V_o = \text{const}$ (độ gợn nhỏ tính riêng sau); trạng thái xác lập tuần hoàn với chu kỳ $T = 1/f_s$, khóa đóng trong $DT$, ngắt trong $(1-D)T$.
2. **Nguyên lý cân bằng Volt–Second trên cuộn cảm `[LT 008]`:**
   - Từ $v_L(t) = L \frac{di_L}{dt}$, tích phân trên 1 chu kỳ xác lập ($i_L(T) = i_L(0)$):
     $$\int_0^T v_L(t)\,dt = L\big[i_L(T) - i_L(0)\big] = 0 \implies \langle v_L \rangle = \frac{1}{T}\int_0^T v_L(t)\,dt = 0$$
   - Ý nghĩa: Tổng biến thiên dòng cuộn cảm trong khoảng đóng và khoảng ngắt triệt tiêu nhau: $(\Delta i_L)_{\text{on}} + (\Delta i_L)_{\text{off}} = 0$ (diện tích phần dương của $v_L$ bằng diện tích phần âm). Dùng trực tiếp để tìm hệ số truyền đạt $V_o/V_s$.
3. **Nguyên lý cân bằng điện lượng (Ampere–Second) trên tụ điện `[LT 009]`:**
   - Từ $i_C(t) = C \frac{dv_C}{dt}$, tích phân trên 1 chu kỳ xác lập ($v_C(T) = v_C(0)$):
     $$\int_0^T i_C(t)\,dt = C\big[v_C(T) - v_C(0)\big] = 0 \implies \langle i_C \rangle = \frac{1}{T}\int_0^T i_C(t)\,dt = 0$$
   - Cách dùng để suy ra dòng/áp DC: Áp dụng KCL tại nút tụ đầu ra, trị trung bình dòng nạp vào nút bằng dòng tải $I_o = V_o/R$ (tức $\langle i_L \rangle = I_o$ với Buck; $\langle i_D \rangle = I_o$ với Boost và Buck–Boost). Trong mô hình có tải $R$ hoặc khi tìm $V_o$ ở DCM/có tổn hao, kết hợp cân bằng điện lượng với cân bằng volt–second giải ra $V_o, I_L$. Lượng điện tích nạp dương $\Delta Q$ trong phần $i_C > 0$ cho phép tính gợn áp $\Delta V_o = \Delta Q / C$.
4. **Chế độ CCM vs DCM & Biên giới CCM/DCM `[LT 006, 007, 024]`:**
   - **CCM (Continuous Conduction Mode – dòng liên tục):** $i_L(t) > 0$ suốt cả chu kỳ $T$. Nhận biết trên dạng sóng: $i_L$ là hình tam giác nâng cao trên trục $0$, đáy $I_{L,\min} = I_L - \frac{\Delta i_L}{2} > 0$. Mạch chỉ có 2 trạng thái đóng/ngắt; hệ số truyền đạt $M(D)$ chỉ phụ thuộc $D$, không phụ thuộc tải.
   - **DCM (Discontinuous Conduction Mode – dòng gián đoạn):** Dòng $i_L(t)$ tăng từ $0$ khi $S$ đóng, giảm về $0$ tại thời điểm $t_2 = (D + D_2)T < T$ rồi giữ $i_L = 0$ đến hết chu kỳ $T$. Mạch có 3 trạng thái; $M(D)$ phụ thuộc cả tải $R, L, f_s$ (với Boost/Buck–Boost, tải càng nhẹ $R$ càng lớn thì $V_o$ càng vọt cao; với tải $RLE$ ở chopper, khi $i_t = 0$ thì $u_t = E$ nên $U_t > D U$).
   - **Xác định dòng tải tới hạn phân cách CCM và DCM `[LT 024]`:**
     Tại biên CCM/DCM, đáy dòng chạm $0$:
     $$I_{L,\min} = I_L - \frac{\Delta i_L}{2} = 0 \iff I_{L,\text{crit}} = \frac{\Delta i_L}{2}$$
     Từ quan hệ giữa $I_L$ và $I_o$ suy ra dòng tải tới hạn $I_{o,\text{crit}}$ (tải nặng hơn tức $I_o > I_{o,\text{crit}}$ hay $R < R_{\text{crit}}$ thì CCM; nhẹ hơn thì DCM), hoặc suy ra $L_{\min}$ ($L > L_{\min}$ thì CCM).
5. **Mô hình trung bình theo chu kỳ, Hệ số truyền đạt & Trình tự lập phương trình trạng thái `[LT 039, 040, 041]`:**
   - **Mục đích mô hình trung bình `[LT 039]`:** Loại bỏ gợn chuyển mạch tần số cao bằng phép lấy trung bình trượt $\langle x \rangle_{T_s} = \frac{1}{T_s}\int_t^{t+T_s} x(\tau)\,d\tau$, biến mạch chuyển mạch phi tuyến rời rạc thành hệ phương trình vi phân liên tục để tìm điểm làm việc DC và tuyến tính hóa thiết kế bộ điều khiển.
   - **Hệ số truyền đạt điện áp `[LT 040]`:** $M(D) = \frac{V_o}{V_s}$. Trong CCM lý tưởng: Buck $M(D) = D$; Boost $M(D) = \frac{1}{1-D}$; Buck–Boost $M(D) = -\frac{D}{1-D}$.
   - **Trình tự lập phương trình trạng thái `[LT 041]`:**
     1. Chọn biến trạng thái: $i_L(t)$ (dòng cuộn cảm) và $v_o(t) = v_C(t)$ (áp tụ).
     2. Vẽ mạch tương đương ở **Trạng thái 1** ($S$ đóng, $0 < t < DT$) $\to$ viết KVL cho $L\frac{di_L}{dt}$ và KCL cho $C\frac{dv_o}{dt}$.
     3. Vẽ mạch tương đương ở **Trạng thái 2** ($S$ ngắt, $DT < t < T$) $\to$ viết KVL cho $L\frac{di_L}{dt}$ và KCL cho $C\frac{dv_o}{dt}$.
     4. Lấy trung bình theo trọng số $D$ và $(1-D)$: $\dot{x} = D f_1(x, u) + (1-D) f_2(x, u)$, cho bằng $0$ ở xác lập để giải $V_o, I_L$.

---

### Chuyên đề 1.3. Phân tích chi tiết 3 bộ DC–DC cơ bản (Buck, Boost, Buck–Boost)
*(Phủ các câu LT: `003`, `004`, `005`, `010`, `011`, `013`, `014`, `015`, `017`, `018`, `019`, `020`, `021`, `022`, `023`, `042`)*

1. **Vai trò của các phần tử trong mạch `[LT 013, 014, 015]`:**
   - **Cuộn cảm $L$ `[LT 013]`:** Tích trữ năng lượng từ trường khi áp đặt dương, giải phóng khi áp đặt âm; làm phẳng dòng điện (hạn chế $di_L/dt$), truyền năng lượng trung gian (Boost, Buck–Boost) hoặc lọc dòng tải (Buck).
   - **Tụ điện đầu ra $C$ `[LT 014]`:** Tích trữ năng lượng điện trường, làm phẳng điện áp ra $v_o \approx V_o$ và cấp dòng cho tải trong khoảng diode tắt (Boost, Buck–Boost). Dòng qua tụ $i_C$ thay đổi theo từng khoảng chuyển mạch vì khi khóa đóng/ngắt, dòng cấp vào nút tụ thay đổi (Buck: $i_C = i_L - I_o$ là tam giác; Boost/Buck–Boost: $i_C = -I_o$ khi $S$ đóng và $i_C = i_L - I_o$ khi $S$ ngắt).
   - **Diode tự do (hồi tiếp) $D$ trong Buck `[LT 015]`:** Khi khóa $S$ ngắt, cuộn cảm $L$ duy trì dòng $i_L$ theo chiều cũ bằng cách đảo cực áp $v_L = -V_o$, phân cực thuận cho diode $D$, tạo đường dòng khép kín $L \to C \parallel R \to D \to L$ để $L$ xả năng lượng ra tải và tránh quá áp đánh thủng khóa $S$.
2. **Cơ chế hoạt động & Dạng sóng chi tiết:**
   - **Buck (Giảm áp) `[LT 003, 010, 017, 020]`:**
     - $S$ đóng ($0 < t < DT$): $D$ tắt ($v_D = -V_s$), $v_L = V_s - V_o > 0$, độ dốc $i_L$ là $+\frac{V_s - V_o}{L} > 0$, $i_S = i_L$, $i_D = 0$.
     - $S$ ngắt ($DT < t < T$): $D$ dẫn ($v_S = V_s$), $v_L = -V_o < 0$, độ dốc $i_L$ là $-\frac{V_o}{L} < 0$, $i_S = 0$, $i_D = i_L$.
     - Vì $L$ nối trực tiếp vào nút ra và $\langle i_C \rangle = 0 \implies I_L = I_o = V_o/R$. $V_o = D V_s$ tăng tuyến tính từ $0$ đến $V_s$ khi $D$ tăng từ $0$ đến $1$.
   - **Boost (Tăng áp) `[LT 004, 011, 018, 021]`:**
     - $S$ đóng ($0 < t < DT$): $v_S = 0, i_S = i_L$; $D$ phân cực ngược ($v_D = -V_o, i_D = 0$); $v_L = V_s > 0$ nên $i_L$ tăng tuyến tính (nạp năng lượng vào $L$); tụ $C$ một mình cấp tải ($i_C = -I_o$).
     - $S$ ngắt ($DT < t < T$): $v_S = V_o, i_S = 0$; $L$ đảo cực áp nối tiếp cùng nguồn $V_s$ đẩy dòng qua $D$ ($i_D = i_L$ giảm tuyến tính) nạp tụ và cấp tải, $v_L = V_s - V_o < 0 \implies V_o = \frac{V_s}{1-D} > V_s$. Khi $D \to 1$, độ tăng áp lý thuyết tiến ra vô cùng nhưng thực tế sụt mạnh do tổn hao điện trở ký sinh.
     - **Dòng nguồn `[LT 021]`:** Vì $L$ mắc nối tiếp ngay sau nguồn $V_s$, dòng nguồn của Boost chính là $i_s = i_L$ (**liên tục**, dạng tam giác), khác hẳn dòng nguồn của Buck là $i_s = i_S$ (**gián đoạn** xung chữ nhật/hình thang vì khóa $S$ đóng ngắt trực tiếp nhánh nguồn).
   - **Buck–Boost đảo cực `[LT 005, 019]`:**
     - $S$ đóng ($0 < t < DT$): $v_L = V_s > 0$, $i_L$ tăng tuyến tính từ $I_{L,\min}$ lên $I_{L,\max}$; $D$ khóa ($v_D = V_o - V_s = -(|V_o|+V_s)$); tụ phóng cấp tải $i_C = -I_o$.
     - $S$ ngắt ($DT < t < T$): dòng $i_L$ chảy qua $D$ đi vào đầu dưới của tải/tụ và quay về $L$ $\implies$ cực dương thực ở đầu dưới, nên theo quy ước đầu trên dương thì $V_o = -V_s \frac{D}{1-D} < 0$. $v_L = V_o = -|V_o| < 0$ nên $i_L$ giảm tuyến tính; $i_C = i_L - I_o$ (nạp lại tụ). Quy ước cực tính giúp xác định đúng chiều phân cực diode và điện áp chịu đựng của linh kiện ($v_{S,\max} = v_{D,\max} = V_s + |V_o|$).
3. **Gợn dòng, gợn áp và ảnh hưởng của ESR `[LT 022, 023]`:**
   - **Các yếu tố quyết định $\Delta i_L$ `[LT 022]`:** Điện áp đặt lên $L$ ($V_s, V_o$), tỷ số đóng $D$, điện cảm $L$ và tần số chuyển mạch $f_s$ ($\Delta i_L \propto \frac{1}{L f_s}$).
   - **Gợn áp đầu ra $\Delta V_o$ & ảnh hưởng ESR `[LT 023]`:**
     - Thành phần dung kháng lý tưởng: $\Delta V_{o,C} = \frac{\Delta Q}{C}$ (Buck: $\frac{\Delta i_L}{8 C f_s}$; Boost/Buck–Boost: $\frac{I_o D}{C f_s}$).
     - Thành phần ESR ($r_C$): dòng xoay chiều của tụ chạy qua điện trở nối tiếp tương đương $r_C$ tạo gợn áp $\Delta V_{o,\text{ESR}} = \Delta i_C \cdot r_C$ (với Buck là $\Delta i_L \cdot r_C$; với Boost/Buck–Boost khi chuyển từ $S$ đóng sang $S$ ngắt, dòng tụ nhảy bậc từ $-I_o$ lên $I_{L,\max}-I_o$ nên bước nhảy bằng $I_{L,\max}$, gây $\Delta V_{o,\text{ESR}} \approx I_{L,\max} r_C$). Ở mạch thực tế tần số cao, gợn do ESR thường lớn hơn thành phần dung kháng và lệch pha so với sóng tam giác/răng cưa lý tưởng.

4. **Bảng tổng hợp so sánh 3 topology cơ bản (CCM lý tưởng) `[LT 042]`:**

| Tiêu chí | Buck (Giảm áp) | Boost (Tăng áp) | Buck–Boost (Tăng–giảm áp) |
| :--- | :---: | :---: | :---: |
| **Hệ số truyền đạt $M(D) = V_o/V_s$** | $D$ ($0 \le V_o \le V_s$) | $\dfrac{1}{1-D}$ ($V_o \ge V_s$) | $-\dfrac{D}{1-D}$ ($|V_o| \lessgtr V_s$) |
| **Cực tính đầu ra** | Giữ nguyên ($+$) | Giữ nguyên ($+$) | **Đảo cực tính ($-$)** |
| **Dòng nguồn / Dòng tải** | Gián đoạn / Liên tục | Liên tục / Gián đoạn | Gián đoạn / Gián đoạn |
| **Dòng $I_L$ trung bình** | $I_o = \dfrac{V_o}{R}$ | $\dfrac{I_o}{1-D} = \dfrac{V_s}{(1-D)^2 R}$ | $\dfrac{I_o}{1-D} = \dfrac{V_s D}{(1-D)^2 R}$ |
| **Độ gợn dòng $\Delta i_L$** | $\dfrac{(V_s - V_o)D}{L f_s} = \dfrac{V_o(1-D)}{L f_s}$ | $\dfrac{V_s D}{L f_s}$ | $\dfrac{V_s D}{L f_s}$ |
| **$L_{\text{tới hạn}}$ (biên CCM)** | $\dfrac{(1-D)R}{2 f_s}$ | $\dfrac{D(1-D)^2 R}{2 f_s}$ | $\dfrac{(1-D)^2 R}{2 f_s}$ |
| **Độ gợn áp $\Delta V_o$ (bỏ qua ESR)** | $\dfrac{\Delta i_L}{8 C f_s} = \dfrac{V_o(1-D)}{8 L C f_s^2}$ | $\dfrac{I_o D}{C f_s} = \dfrac{V_o D}{R C f_s}$ | $\dfrac{I_o D}{C f_s} = \dfrac{|V_o| D}{R C f_s}$ |
| **Áp khóa cực đại $v_{S,\max}, v_{D,\max}$** | $V_s$ | $V_o$ | $V_s + |V_o|$ |

---

### Chuyên đề 1.4. Điều khiển PWM, vòng hở / vòng kín, đáp ứng quá độ và ổn định
*(Phủ các câu LT: `025`, `026`, `027`, `028`, `037`, `038`, `047`, `048`)*

1. **Điều chế độ rộng xung PWM `[LT 025]`:** Giữ chu kỳ $T_s = 1/f_s$ cố định, so sánh điện áp điều khiển $u_{\text{đk}}$ với sóng mang răng cưa/tam giác biên độ $U_{pM}$: khi $u_{\text{đk}} > u_p$ thì $S = 1$, ngược lại $S = 0$. Tỷ số đóng $D = \frac{u_{\text{đk}}}{U_{pM}}$, từ đó điều chỉnh điện áp trung bình đầu ra (ở Buck $V_o = D V_s = \frac{V_s}{U_{pM}} u_{\text{đk}}$ tỉ lệ tuyến tính).
2. **Điều khiển vòng hở vs vòng kín `[LT 026, 027]`:**
   - **Vòng hở `[LT 026]`:** Đặt cố định $D$ theo công thức lý tưởng. *Ưu điểm:* đơn giản, rẻ, không cần cảm biến, không tự dao động mất ổn định. *Hạn chế:* $V_o$ bị trôi khi nguồn $V_s$ biến thiên, khi tải thay đổi (sụt áp linh kiện thực hoặc nhảy sang DCM làm $V_o$ vọt lên ở Boost/Buck–Boost).
   - **Vòng kín `[LT 027]`:** Cảm biến đo $v_o$ hồi tiếp về so sánh với $V_{\text{ref}}$ tạo sai số $e = V_{\text{ref}} - v_o$, đưa qua bộ điều khiển (PI/PID) tự động chỉnh $u_{\text{đk}}$ (tức chỉnh $D$) để triệt tiêu sai lệch xác lập, giữ $V_o$ ổn định trước nhiễu nguồn và biến thiên tải.
3. **So sánh PWM tần số cố định vs điều khiển tần số thay đổi (Hysteresis / PFM) `[LT 047]`:**
   - *PWM $f_s$ cố định:* phổ hài rời rạc tại $f_s, 2f_s\dots \implies$ rất dễ thiết kế mạch lọc LC và EMI; nhưng ở tải nhẹ hiệu suất giảm vì tổn hao đóng cắt không giảm theo tải.
   - *Tần số thay đổi (ví dụ điều khiển dòng có trễ $\pm \varepsilon$, PFM):* đáp ứng quá độ tức thời rất nhanh (hysteresis), hoặc tiết kiệm tổn hao ở tải nhẹ (PFM); nhưng phổ nhiễu trải rộng khó lọc, tần số thay đổi theo $E$ và tải, dễ gây ồn âm thanh nếu $f_s < 20\text{ kHz}$.
4. **Ảnh hưởng tải thuần trở $R$, tải động & Đáp ứng quá độ `[LT 028, 037, 038]`:**
   - *Tải thuần trở $R$ `[LT 037]`*: Quyết định dòng tải $I_o = V_o/R$ và điểm làm việc DC ($I_L$). Khi $R$ giảm (tải nặng): $I_o, I_L$ tăng $\to$ giữ vững CCM nhưng tăng sụt áp ký sinh và tổn hao. Khi $R$ tăng (tải nhẹ): $I_o$ giảm $\to$ nếu $R > R_{\text{crit}}$ mạch rơi vào DCM.
   - *Tải động (tải tăng nhanh đột ngột $\Delta I_o > 0$) `[LT 038]`*: Vì dòng qua $L$ không thể tăng tức thời, lượng dòng tăng thêm tức thì do tụ $C$ xả bù ($i_C$ âm đột ngột) $\to$ **điện áp ra $v_o$ bị sụt tức thời (undershoot)**; bộ điều khiển vòng kín tăng $D$ để tăng $i_L$ (và $i_s$) theo độ dốc $v_L/L$ cho tới khi đạt mức cân bằng mới và hồi phục $v_o = V_{\text{ref}}$.
   - *Các yếu tố ảnh hưởng thời gian xác lập `[LT 028]`*: giá trị $L$ (quyết định tốc độ tăng dòng $di_L/dt = v_L/L$), giá trị $C$ và ESR tụ, băng thông/hệ số bộ điều khiển PID, tần số $f_s$, và giới hạn bão hòa $D \in [0, 1]$.
5. **Tính ổn định vòng điều khiển `[LT 048]`:** Bộ lọc $LC$ tạo 2 cực gây trễ pha tới $180^\circ$; riêng Boost và Buck–Boost còn có điểm không nửa mặt phẳng phải (RHP zero) do khi $D$ tăng đột ngột, khoảng $(1-D)T$ cấp dòng sang tải bị co ngắn trước khi $i_L$ kịp tăng, khiến $V_o$ ban đầu tụt xuống rồi mới tăng. Nếu bộ điều khiển không được bù pha (Phase Margin $\ge 45^\circ\text{–}60^\circ$), hệ sẽ tự kích dao động hoặc mất ổn định.

---

### Chuyên đề 1.5. Tần số, thiết kế $L\text{–}C$, linh kiện thực tế, tổn hao, hiệu suất, EMI & đo kiểm
*(Phủ các câu LT: `012`, `016`, `031`, `032`, `033`, `034`, `035`, `036`, `043`, `044`, `045`, `046`, `050`)*

1. **Ảnh hưởng của tần số chuyển mạch $f_s$ `[LT 012]`:** Tăng $f_s$ làm giảm tuyến tính độ gợn dòng $\Delta i_L \propto 1/f_s$, giảm mạnh độ gợn áp ($\propto 1/f_s^2$ ở Buck, $\propto 1/f_s$ ở Boost/Buck–Boost), cho phép giảm kích thước $L, C$ (mạch gọn nhẹ); nhưng đánh đổi là **tổn hao chuyển mạch $P_{sw} \propto f_s$** và **nhiễu EMI** tăng lên, làm giảm hiệu suất nếu đẩy $f_s$ quá cao.
2. **Đánh đổi khi chọn $L$ và $C$ `[LT 035, 036]`:**
   - **Chọn $L$ `[LT 035]`:** $L$ lớn $\implies \Delta i_L$ nhỏ, giảm dòng đỉnh qua khóa, giữ CCM ở tải nhẹ, giảm gợn áp tụ; nhưng lõi to/nặng/đắt, điện trở cuộn dây $r_L$ tăng (tăng tổn hao đồng), và làm chậm đáp ứng quá độ dòng. $L$ nhỏ $\implies$ gọn nhẹ, đáp ứng nhanh; nhưng gợn dòng lớn, dễ vào DCM, dòng đỉnh và tổn hao lõi/ESR tăng.
   - **Chọn $C$ `[LT 036]`:** $C$ lớn $\implies \Delta V_o$ nhỏ, giữ áp tốt khi tải nhảy bậc; nhưng kích thước lớn, đắt, dòng nạp khởi động (inrush) lớn, ảnh hưởng băng thông vòng điều khiển. $C$ nhỏ $\implies$ gọn rẻ nhưng gợn áp lớn và sụt/vọt áp mạnh khi tải động (luôn kiểm tra thêm ESR $r_C$ và dòng gợn $I_{C,\text{rms}}$).
3. **Yêu cầu khóa lý tưởng & Định mức linh kiện thực tế `[LT 016, 034]`:**
   - *Lý tưởng `[LT 016]`*: Khi dẫn $v_{\text{on}} = 0, R_{\text{on}} = 0$; khi ngắt $i_{\text{off}} = 0$, chịu được áp khóa cực đại; chuyển mạch tức thời ($t_{\text{on}} = t_{\text{off}} = 0$).
   - *Chọn định mức `[LT 034]`*: Chọn $V_{DS,\max}$ (và $V_{RRM}$ diode) $\ge (1,5\text{–}2) \times v_{\max}$ lý tưởng để dự phòng gai áp do điện cảm rò/ký sinh ($V_s$ ở Buck, $V_o$ ở Boost, $V_s+|V_o|$ ở Buck–Boost); chọn dòng chịu đựng theo $I_{L,\max}$ (dòng đỉnh) và $I_{\text{rms}} / I_{\text{tb}}$ để đảm bảo tản nhiệt.
4. **Ảnh hưởng của linh kiện thực tế `[LT 045, 046]`:**
   - **Sụt áp thuận diode $V_f$ `[LT 045]`:** Làm giảm điện áp hiệu dụng đặt lên tải/cuộn cảm trong khoảng $(1-D)T$, dẫn đến $V_o$ thực nhỏ hơn lý tưởng:
     - Buck: $V_o = D V_s - (1-D) V_f$.
     - Boost: $V_o = \frac{V_s}{1-D} - V_f$ (chính xác hơn nếu kể thêm sụt áp khóa).
     - Buck–Boost: $|V_o| = V_s \frac{D}{1-D} - V_f$.
   - **Điện trở dẫn MOSFET $R_{DS(\text{on})}$ `[LT 046]`:** Khi khóa dẫn gây sụt áp $v_{DS} = i_S R_{DS(\text{on})}$ làm giảm nhẹ điện áp đặt lên $L$ (giảm $V_o$) và gây tổn hao dẫn $P_{\text{cond},S} = I_{S,\text{rms}}^2 R_{DS(\text{on})}$, làm nóng MOSFET và giảm hiệu suất.
5. **Tổn hao & Hiệu suất `[LT 031, 032, 033]`:**
   - **Tổn hao dẫn `[LT 031]`:** $P_{\text{cond}} = I_{S,\text{rms}}^2 R_{DS(\text{on})} + (I_{D,\text{tb}} V_f + I_{D,\text{rms}}^2 r_D) + I_{L,\text{rms}}^2 r_L + I_{C,\text{rms}}^2 r_C$. Các nguồn này tỉ lệ theo bình phương dòng (tăng mạnh khi tải nặng) và làm giảm $\eta$.
   - **Tổn hao chuyển mạch `[LT 032]`:** Xuất hiện trong lúc bật/tắt khóa do sự chồng lấn giữa điện áp $v_S$ và dòng $i_S$ trong thời gian chuyển trạng thái ($t_{\text{on}}, t_{\text{off}}$), cộng xả tụ ký sinh $C_{\text{oss}}$ và phục hồi ngược diode $Q_{rr}$: $P_{sw} \approx \left[\frac{1}{2} V_S I_S (t_{\text{on}} + t_{\text{off}}) + \frac{1}{2} C_{\text{oss}} V_S^2\right] f_s \implies$ tỉ lệ thuận với tần số chuyển mạch $f_s$.
   - **Hiệu suất `[LT 033]`:** $\eta = \frac{P_{\text{out}}}{P_{\text{in}}} = \frac{P_{\text{out}}}{P_{\text{out}} + P_{\text{loss}}}$, với $P_{\text{in}} = V_s I_{s,\text{tb}}$ (công suất cấp từ nguồn), $P_{\text{out}} = V_o I_o$ (công suất hữu ích ra tải), $P_{\text{loss}} = P_{\text{in}} - P_{\text{out}}$ (tổng tổn hao dẫn, chuyển mạch, lõi từ, mạch điều khiển).
6. **An toàn vận hành, Nhiễu EMI & Đo kiểm phòng thí nghiệm `[LT 043, 044, 050]`:**
   - **Điều kiện cần tránh `[LT 043]`:** Bão hòa lõi cuộn cảm ($I_{L,\max} > I_{\text{sat}}$ làm $L$ sụt đột ngột, dòng tăng vọt); quá áp đánh thủng khóa khi tắt; trùng dẫn (shoot-through) ở bộ đồng bộ 2 khóa; chạy không tải ở Boost không có mạch bảo vệ áp; quá nhiệt MOSFET/diode.
   - **Nhiễu EMI & 2 biện pháp giảm `[LT 044]`:** Cạnh chuyển mạch rất nhanh tạo $dv/dt$ và $di/dt$ cực lớn kích thích điện dung ký sinh (nhiễu common-mode) và điện cảm ký sinh (dao động ringing tần số cao / nhiễu differential-mode). *Hai biện pháp giảm:* (1) Lắp mạch snubber RC/RCD hoặc tăng điện trở cổng $R_g$ để làm dịu cạnh chuyển mạch; (2) Dùng bộ lọc EMI đầu vào/ra (cuộn cảm common-mode + tụ X/Y), tối ưu layout PCB rút ngắn vòng dòng chuyển mạch và nối mass/bọc chắn hợp lý.
   - **Các phép đo kiểm tra phòng thí nghiệm `[LT 050]`:** (1) Đo $V_s, V_o$ (DC) và $\Delta V_o$ (chế độ AC coupling trên oscilloscope, đo gần chân tụ đầu ra); (2) Đo xung kích cổng $v_{GS}$ kiểm tra $f_s, D$; (3) Đo $v_{DS}$ kiểm tra gai áp đỉnh khi ngắt; (4) Đo $i_L$ (qua current probe hoặc điện trở shunt) kiểm tra dạng tam giác CCM/DCM, $\Delta i_L$ và không bị cong vọt (dấu hiệu bão hòa lõi); (5) Đo $P_{\text{in}}, P_{\text{out}}$ tính hiệu suất $\eta$.

---

## CHƯƠNG 2. BỘ NGHỊCH LƯU DC–AC (Phủ Câu LT 051–100)

### Chuyên đề 2.1. Định nghĩa, phân loại và cấu trúc nghịch lưu một pha
*(Phủ các câu LT: `051`, `052`, `053`, `054`, `091`, `092`)*

1. **Định nghĩa & chức năng `[LT 051]`:** Bộ nghịch lưu DC–AC biến đổi nguồn điện một chiều ($V_{dc}$) thành điện áp/dòng điện xoay chiều có **biên độ, tần số và góc pha điều khiển được**; cho phép trao đổi công suất hai chiều (4 góc phần tư, vừa làm nghịch lưu vừa có thể làm chỉnh lưu PWM/hãm tái sinh).
2. **Phân loại nghịch lưu `[LT 052]`:**
   - *Theo đặc tính nguồn DC:* Nghịch lưu nguồn áp (**VSI** — dùng tụ DC-link lớn giữ áp cứng) và Nghịch lưu nguồn dòng (**CSI** — dùng cuộn cảm DC lớn giữ dòng cứng).
   - *Theo số pha:* 1 pha (nửa cầu, cầu H) và 3 pha (2 bậc 6 khóa, đa bậc NPC/ANPC/CHB/MMC).
   - *Theo cấu trúc tải:* Tải độc lập (R, RL, động cơ) hoặc nối lưới (qua lọc L/LC/LCL); tải 3 pha đấu sao (Y) hoặc tam giác ($\Delta$).
3. **Phân biệt VSI và CSI `[LT 091]`:**
   - **VSI:** Nguồn vào là nguồn áp cứng (tụ $C_{dc}$ mắc song song); đầu ra tạo xung điện áp xác định, dòng phụ thuộc tải; khóa chỉ chịu áp thuận (cần diode song song ngược dẫn dòng tải cảm); **cấm ngắn mạch nhánh** (không bật 2 khóa cùng nhánh).
   - **CSI:** Nguồn vào là nguồn dòng cứng (cuộn cảm $L_{dc}$ mắc nối tiếp); đầu ra tạo xung dòng điện xác định, áp phụ thuộc tải; khóa phải chịu được điện áp ngược (ví dụ GTO/SCR hoặc IGBT nối tiếp diode) và không cần diode song song ngược; **cấm hở mạch dòng DC** (luôn phải có 1 khóa trên và 1 khóa dưới dẫn).
4. **Cấu trúc nửa cầu & cầu H một pha `[LT 053, 054]`:**
   - **Nghịch lưu nửa cầu `[LT 054]`:** Dùng 2 tụ chia áp $C_1 = C_2$ tạo điểm giữa $O$ có áp $\pm V_{dc}/2$; 1 nhánh gồm 2 khóa $S_1, S_4$ có diode ngược $D_1, D_4$, kích đối nghịch ($S_1 + S_4 = 1$). Khi $S_1 = 1 \implies u_{AO} = +V_{dc}/2$; khi $S_4 = 1 \implies u_{AO} = -V_{dc}/2$. Tạo điện áp 2 mức $\pm V_{dc}/2$ (bằng $1/2$ cầu H, nhược điểm là dòng tải $f_1$ chạy qua tụ chia áp nên tụ phải rất lớn).
   - **Nghịch lưu cầu H một pha `[LT 053]`:** Gồm 2 nhánh (nhánh A: $S_1$ trên, $S_4$ dưới; nhánh B: $S_3$ trên, $S_2$ dưới), 4 khóa bán dẫn có diode song song ngược $D_1\text{–}D_4$. Cặp chéo $(S_1, S_2)$ tạo $+V_{dc}$; cặp chéo $(S_3, S_4)$ tạo $-V_{dc}$; cặp cùng phía $(S_1, S_3)$ hoặc $(S_4, S_2)$ tạo mức $0$; các diode $D_1\text{–}D_4$ dẫn dòng ngược chiều áp (trả năng lượng về nguồn DC hoặc dẫn dòng quẩn tải cảm). Áp ra 2 hoặc 3 mức ($\pm V_{dc}, 0$), gấp đôi nửa cầu.
5. **So sánh nghịch lưu 1 pha và 3 pha `[LT 092]`:**
   - *1 pha:* Áp ra 2 mức ($\pm V_{dc}/2$ hoặc $\pm V_{dc}$) hoặc 3 mức ($0, \pm V_{dc}$); dùng cho công suất nhỏ–trung bình (vài trăm W đến ~10 kW): UPS gia dụng, PV chuỗi nhỏ, gia nhiệt cảm ứng, sạc xe điện OBC.
   - *3 pha:* 3 nhánh tạo 3 điện áp lệch $120^\circ$ (áp dây 3 mức $0, \pm V_{dc}$, áp pha 6 mức/5 mức $0, \pm V_{dc}/3, \pm 2V_{dc}/3$); tự triệt tiêu hài bội 3 trong áp dây, truyền công suất không đổi; dùng cho công suất lớn (vài kW – MW): biến tần động cơ 3 pha, xe điện, PV/BESS công nghiệp, UPS công suất lớn.

---

### Chuyên đề 2.2. Trạng thái đóng cắt, Dead-time, Diode ngược và Dòng tải RL
*(Phủ các câu LT: `055`, `056`, `057`, `058`, `059`, `060`, `088`, `098`)*

1. **Bảng 4 trạng thái đóng cắt cầu H (`S1 + S4 = 1`, `S3 + S2 = 1`) `[LT 055]`:**
   Công thức tổng quát: $u_{AB} = (S_1 + S_2 - 1)V_{dc}$.

| $(S_1, S_2)$ | Khóa được kích | $u_{AO}$ | $u_{BO}$ | $u_{AB}$ | Linh kiện dẫn khi $i > 0$ | Linh kiện dẫn khi $i < 0$ | Trạng thái |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| $(1, 1)$ | $S_1, S_2$ | $+V_{dc}/2$ | $-V_{dc}/2$ | $+V_{dc}$ | $S_1, S_2$ (nguồn $\to$ tải) | $D_1, D_2$ (tải $\to$ nguồn) | Tích cực dương |
| $(1, 0)$ | $S_1, S_3$ | $+V_{dc}/2$ | $+V_{dc}/2$ | $0$ | $S_1, D_3$ (dòng quẩn trên) | $S_3, D_1$ (dòng quẩn trên) | Tự do trên |
| $(0, 1)$ | $S_4, S_2$ | $-V_{dc}/2$ | $-V_{dc}/2$ | $0$ | $D_4, S_2$ (dòng quẩn dưới) | $S_4, D_2$ (dòng quẩn dưới) | Tự do dưới |
| $(0, 0)$ | $S_3, S_4$ | $-V_{dc}/2$ | $+V_{dc}/2$ | $-V_{dc}$ | $D_3, D_4$ (tải $\to$ nguồn) | $S_3, S_4$ (nguồn $\to$ tải) | Tích cực âm |

2. **Điều khiển bổ sung, Shoot-through & Cấm nối 2 khóa cùng nhánh `[LT 056, 098]`:**
   Hai khóa trên cùng một nhánh mắc nối tiếp giữa thanh cái dương $P$ và âm $N$ của nguồn áp cứng $V_{dc}$ (có tụ DC-link lớn). Do đó bắt buộc kích bổ sung/đối nghịch ($S_1 + S_4 = 1$, $S_3 + S_2 = 1$). Nếu nối/kích đồng thời cả hai khóa cùng nhánh (hoặc do khóa trước tắt chậm hơn khóa sau bật), xảy ra **ngắn mạch trực tiếp nguồn DC (shoot-through / trùng dẫn)** làm dòng tăng vọt tức thời phá hủy khóa bán dẫn.
3. **Mục đích chèn Dead-time & Ảnh hưởng `[LT 057]`:**
   - *Mục đích:* Chèn một khoảng thời gian trễ $t_d$ (vài trăm ns – vài $\mu\text{s}$) mà cả hai khóa cùng nhánh đều ở trạng thái ngắt trước khi bật khóa đối diện, đảm bảo khóa cũ tắt hoàn toàn, chống shoot-through.
   - *Ảnh hưởng:* Trong khoảng $t_d$, đầu ra thả nổi theo chiều dòng tải qua diode ngược (nếu $i > 0$ diode dưới dẫn kéo cực ra về $N$; nếu $i < 0$ diode trên dẫn kéo về $P$) $\implies$ làm sai lệch độ rộng xung so với lý tưởng, làm giảm nhẹ biên độ hài cơ bản (khi chuyển mạch không lý tưởng), gây méo dạng áp và sinh **hài bậc thấp** (đặc biệt quanh điểm dòng qua $0$).
4. **Vai trò diode song song ngược, Quan hệ pha tải RL & Đường dòng hồi tiếp `[LT 058, 059, 060]`:**
   - *Vai trò diode `[LT 058]`*: Khi tải có tính cảm $L$, dòng tải không thể đổi chiều đột ngột theo điện áp. Diode ngược giúp dòng tải cảm luôn có đường khép kín (trả năng lượng về DC-link hoặc chạy quẩn ở mức $0$), tránh quá áp $L\,di/dt$.
   - *Quan hệ pha tải RL `[LT 059]`*: Ở thành phần cơ bản, dòng $i_{(1)}$ **trễ pha sau điện áp $u_{(1)}$** một góc $\varphi_1 = \arctan\left(\frac{\omega_1 L}{R}\right)$.
   - *Đường dòng khi áp đổi dấu nhưng dòng chưa đổi chiều `[LT 060]`*: Ví dụ khi cầu chuyển từ $+V_{dc}$ sang $-V_{dc}$ (kích $S_3, S_4$) lúc dòng vẫn đang dương ($i > 0$, từ $A \to B$): $S_3, S_4$ chưa dẫn được vì dòng đi ngược chiều transistor; thay vào đó dòng dương đi qua **$N \to D_4 \to A \to \text{tải} \to B \to D_3 \to P$** (trả năng lượng từ $L$ về cực dương nguồn $V_{dc}$). Khi $i$ giảm về $0$ rồi đổi dấu ($i < 0$), dòng mới chuyển sang chạy qua $S_3, S_4$.
5. **Các điều kiện chuyển mạch an toàn của nhánh nghịch lưu `[LT 088]`:** (1) Kích đối nghịch kèm dead-time đủ lớn; (2) Có diode hồi tiếp ngược đủ nhanh; (3) Không vượt $V_{dc,\max}$ (có tụ snubber/layout thấp cảm kháng giảm overshoot); (4) Không vượt dòng đỉnh/nhiệt độ; (5) Chống nhiễu $dv/dt$ kích bật giả cổng (Miller clamp / nguồn lái âm).

---

### Chuyên đề 2.3. Điều khiển nghịch lưu một pha: Sóng vuông, SinPWM (Bipolar & Unipolar)
*(Phủ các câu LT: `061`, `062`, `063`, `064`, `065`, `066`, `067`, `068`, `069`, `070`, `084`, `095`, `096`)*

1. **Điều khiển sóng vuông (Square-wave / Điều biên PAM) `[LT 061, 062]`:**
   - *Nguyên lý `[LT 061]`*: Cặp $(S_1, S_2)$ dẫn $0 \to \pi$, cặp $(S_3, S_4)$ dẫn $\pi \to 2\pi$ với tần số $f_s = f_1$. Áp đầu ra $u_{AB}$ là sóng vuông 2 mức $\pm V_{dc}$ nên trị hiệu dụng tổng $V_{o,\text{rms}} = V_{dc}$; hài cơ bản $V_{1,\text{rms}} = \frac{2\sqrt{2}}{\pi}V_{dc} \approx 0,9003 V_{dc}$. Chỉ điều chỉnh được tần số qua chu kỳ kích, muốn chỉnh biên độ phải thay đổi $V_{dc}$.
   - *Hài sóng vuông `[LT 062]`*: Do sóng vuông đối xứng qua gốc (hàm lẻ: $u(-\theta) = -u(\theta)$) và đối xứng nửa sóng ($u(\theta + \pi) = -u(\theta)$), trong khai triển Fourier triệt tiêu toàn bộ thành phần DC và **mọi hài bậc chẵn**; chỉ tồn tại các **hài bậc lẻ** $n = 1, 3, 5, 7\dots$ với biên độ $V_{n,m} = \frac{4 V_{dc}}{n\pi} = \frac{V_{1,m}}{n}$, dẫn đến $\text{THD}_U = 48,3\%$.
2. **Nguyên lý SinPWM, Chỉ số $M$, Tỷ số $m_f$, Vùng tuyến tính & Quá điều chế `[LT 063, 064, 065, 066, 067, 084, 096]`:**
   - *So sánh sóng sin & sóng mang `[LT 063, 096]`*: Sóng tham chiếu hình sin $u_{\text{đk}} = U_{\text{đkm}}\sin(\omega_1 t)$ so sánh với sóng mang tam giác $u_{\text{tri}}$ biên độ $U_{\text{tri}}$, tần số $f_c$. Tại mỗi điểm: nếu $u_{\text{đk}} > u_{\text{tri}} \implies$ khóa trên dẫn ($S=1$); nếu $u_{\text{đk}} < u_{\text{tri}} \implies$ khóa dưới dẫn. Trong 1 chu kỳ sóng mang $T_c$, tỉ số dẫn là $D = \frac{1}{2}\left(1 + \frac{u_{\text{đk}}}{U_{\text{tri}}}\right)$, khoảng dẫn đối xứng quanh $T_c/2$.
   - *Phân biệt $f_1$ và $f_c$ ($f_s$) `[LT 084]`*: $f_1$ là tần số cơ bản của sóng sin ngõ ra (ví dụ 50/60 Hz); $f_c$ ($f_s$) là tần số sóng mang đóng cắt khóa (kHz – trăm kHz) quyết định tổn hao chuyển mạch và kích thước bộ lọc.
   - *Chỉ số điều biên $M$ (`m_a`) `[LT 064]`*: $M = \frac{U_{\text{đkm}}}{U_{\text{tri}}}$. Trong vùng tuyến tính ($0 \le M \le 1$), biên độ hài cơ bản tỉ lệ thuận với $M$.
   - *Tỷ số tần số $m_f$ `[LT 065]`*: $m_f = \frac{f_c}{f_1}$. Các nhóm hài bậc cao tập trung xung quanh các bội số của $m_f$: $h = j m_f \pm k$. Tăng $m_f$ đẩy hài lên tần số cao giúp bộ lọc nhỏ gọn; nên chọn $m_f$ **lẻ** (để triệt tiêu hài chẵn), **nguyên** (sóng mang đồng bộ với $f_1$, tránh hài tần số dưới cơ bản sub-harmonics).
   - *Vùng tuyến tính `[LT 066]`*: Điều kiện $0 \le M \le 1$. Khi $M$ tăng trong $[0, 1]$, áp cơ bản tăng tuyến tính, không sinh hài bậc thấp ($3, 5, 7\dots$) và $\text{THD}_U$ giảm dần.
   - *Quá điều chế ($M > 1$) `[LT 067]`*: Sóng sin vượt đỉnh sóng mang ($|u_{\text{đk}}| > U_{\text{tri}}$) làm mất các giao điểm $\to$ khóa bão hòa dẫn liên tục (mất xung). Quan hệ $V_1(M)$ trở thành **phi tuyến**, xuất hiện lại các **hài bậc thấp ($3, 5, 7\dots$)**, và khi $M$ tăng rất lớn dạng sóng tiến dần sang **sóng vuông** (giới hạn $V_{1,m} \to \frac{4 V_{dc}}{\pi}$).
3. **PWM Lưỡng cực (Bipolar) vs PWM Đơn cực (Unipolar) & Thành phần cơ bản `[LT 068, 069, 070]`:**
   - **Bipolar PWM `[LT 068]`:** Dùng chung 1 sóng tham chiếu và 1 sóng mang kích đồng thời $S_1 = S_2$ (chỉ dùng trạng thái $(1,1)$ và $(0,0)$). Áp đầu ra chỉ có **2 mức $\pm V_{dc}$** (bước nhảy $2V_{dc}$), tần số xung $f_c$, nhóm hài đầu tiên quanh $m_f$ ($m_f, m_f \pm 2$). Ưu điểm: $v_{cm,O} = 0$ (không đổi, dòng rò thấp).
   - **Unipolar PWM `[LT 069]`:** Hai nhánh điều chế độc lập (ví dụ *Dual modulation* dùng $u_{\text{đk}}$ và $-u_{\text{đk}}$ với 1 sóng mang, hoặc *Phase-shift* dùng 2 sóng mang lệch $180^\circ$, hoặc *Level-shift* dùng 2 sóng mang dịch mức). Dùng cả trạng thái $0$ nên áp ra có **3 mức $\{+V_{dc}, 0, -V_{dc}\}$** (bước nhảy $V_{dc}$).
     *So sánh phổ hài:* Unipolar (phase-shift/dual) **triệt tiêu hoàn toàn nhóm hài quanh $m_f$** (và các bội lẻ của $m_f$), đẩy nhóm hài đầu tiên lên **$2m_f \pm 1$** với tần số xung áp ra gấp đôi ($2f_c$), biên độ hài và nhấp nhô dòng giảm còn **$1/4$** so với bipolar ở cùng $f_c$! (Nhược điểm: $v_{cm}$ dao động ở tần số $f_c$).
   - **Công thức thành phần cơ bản (vùng tuyến tính $M \le 1$) `[LT 070]`:**
     - Cầu H 1 pha (cả Bipolar và Unipolar): $V_{1,m} = M V_{dc} \implies V_{1,\text{rms}} = \dfrac{M V_{dc}}{\sqrt{2}}$.
     - Nửa cầu 1 pha: $V_{1,m} = M \dfrac{V_{dc}}{2} \implies V_{1,\text{rms}} = \dfrac{M V_{dc}}{2\sqrt{2}}$.
4. **So sánh chỉnh áp bằng $M$ vs chỉnh bằng $V_{dc}$ `[LT 095]`:**
   - *Chỉnh $M$:* Nhanh, không cần tầng DC–DC điều áp trước; nhưng khi $M$ nhỏ, tỉ lệ méo hài $\text{THD}_U$ tăng cao, khai thác kém áp DC-link.
   - *Chỉnh $V_{dc}$:* Giữ $M$ cao (hoặc sóng vuông 6 bước) nên $\text{THD}_U$ giữ thấp, độ phân giải xung tốt; nhưng phải thêm bộ biến đổi điều chỉnh $V_{dc}$ (tăng chi phí, tổn hao tầng trước, đáp ứng chậm hơn do tụ DC-link).

---

### Chuyên đề 2.4. Nghịch lưu áp ba pha hai mức (Six-step & SinPWM 3 pha)
*(Phủ các câu LT: `071`, `072`, `073`, `074`, `075`, `076`, `077`, `078`, `079`)*

1. **Cấu trúc nghịch lưu áp 3 pha 2 mức & tải sao `[LT 071]`:** Gồm 3 nhánh A ($S_1\text{–}S_4$), B ($S_3\text{–}S_6$), C ($S_5\text{–}S_2$) chung thanh cái $P, N$, mỗi khóa có diode ngược và kích bù từng nhánh ($S_1+S_4=1, S_3+S_6=1, S_5+S_2=1$). Đặt hàm đóng cắt $S_A = S_1, S_B = S_3, S_C = S_5 \in \{0, 1\}$, tạo $2^3 = 8$ trạng thái (6 tích cực + 2 không `000`, `111`). Tải 3 pha đối xứng nối sao có trung tính $n$ cô lập (không nối về nguồn DC).
2. **Các định nghĩa điện áp & dịch chuyển trung tính `[LT 073, 074, 075, 076]`:**
   - **Điện áp cực nhánh `[LT 073]`:** Là áp từ điểm giữa nhánh $A, B, C$ đến cực tham chiếu DC:
     - So với trung tính nguồn $O$ (ảo hoặc thực): $v_{XO} = (S_X - \frac{1}{2})V_{dc} \in \{+\frac{V_{dc}}{2}, -\frac{V_{dc}}{2}\}$ (2 mức).
     - So với cực âm $N$: $v_{XN} = S_X V_{dc} \in \{0, V_{dc}\}$ (2 mức).
   - **Điện áp dây `[LT 074]`:** Hiệu hai điện áp cực, không phụ thuộc điểm tham chiếu và triệt tiêu common-mode:
     $$v_{AB} = v_{AO} - v_{BO} = v_{AN} - v_{BN} = (S_A - S_B)V_{dc} \in \{0, \pm V_{dc}\}$$
   - **Điện áp pha tải sao (trung tính cô lập) & Dịch chuyển trung tính `[LT 075, 076]`:**
     Vì tải sao cân bằng ($i_A + i_B + i_C = 0 \implies v_A + v_B + v_C = 0$) và $v_{XO} = v_X + v_{nO}$, cộng 3 pha ta được **điện thế dịch chuyển trung tính (áp common-mode) `[LT 076]`**:
     $$v_{cm} = v_{nO} = \frac{v_{AO} + v_{BO} + v_{CO}}{3} = \left(\frac{S_A + S_B + S_C}{3} - \frac{1}{2}\right)V_{dc} \in \left\{\pm\frac{V_{dc}}{6}, \pm\frac{V_{dc}}{2}\right\}$$
     Suy ra **điện áp pha tải `[LT 075]`**:
     $$v_A = v_{AO} - v_{nO} = \frac{2v_{AO} - v_{BO} - v_{CO}}{3} = \frac{2S_A - S_B - S_C}{3} V_{dc} \in \left\{0, \pm\frac{V_{dc}}{3}, \pm\frac{2V_{dc}}{3}\right\}$$
3. **Chuyển mạch Six-step (6 bước, dẫn $180^\circ$) & Trình tự pha `[LT 072, 077]`:**
   - *Nguyên lý `[LT 072]`*: Mỗi khóa dẫn liên tục $180^\circ$ ($T/2$), ba nhánh lệch nhau $120^\circ$ ($S_1$ bật tại $0^\circ$, $S_3$ tại $120^\circ$, $S_5$ tại $240^\circ$). Chu kỳ chia thành 6 bước (mỗi bước $60^\circ$) đi qua 6 trạng thái tích cực: **`101` $\to$ `100` $\to$ `110` $\to$ `010` $\to$ `011` $\to$ `001`**.
   - Bảng 6 bước chuẩn:

| Bước (Góc $\omega t$) | $S_A S_B S_C$ | Khóa kích | $v_{AO}, v_{BO}, v_{CO}$ | $v_A$ | $v_B$ | $v_C$ | $v_{AB}$ | $v_{nO}$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| I ($0^\circ\text{–}60^\circ$) | `101` | $S_1, S_6, S_5$ | $+\frac{V_{dc}}{2}, -\frac{V_{dc}}{2}, +\frac{V_{dc}}{2}$ | $+\frac{V_{dc}}{3}$ | $-\frac{2V_{dc}}{3}$ | $+\frac{V_{dc}}{3}$ | $+V_{dc}$ | $+\frac{V_{dc}}{6}$ |
| II ($60^\circ\text{–}120^\circ$) | `100` | $S_1, S_6, S_2$ | $+\frac{V_{dc}}{2}, -\frac{V_{dc}}{2}, -\frac{V_{dc}}{2}$ | $+\frac{2V_{dc}}{3}$ | $-\frac{V_{dc}}{3}$ | $-\frac{V_{dc}}{3}$ | $+V_{dc}$ | $-\frac{V_{dc}}{6}$ |
| III ($120^\circ\text{–}180^\circ$) | `110` | $S_1, S_3, S_2$ | $+\frac{V_{dc}}{2}, +\frac{V_{dc}}{2}, -\frac{V_{dc}}{2}$ | $+\frac{V_{dc}}{3}$ | $+\frac{V_{dc}}{3}$ | $-\frac{2V_{dc}}{3}$ | $0$ | $+\frac{V_{dc}}{6}$ |
| IV ($180^\circ\text{–}240^\circ$) | `010` | $S_4, S_3, S_2$ | $-\frac{V_{dc}}{2}, +\frac{V_{dc}}{2}, -\frac{V_{dc}}{2}$ | $-\frac{V_{dc}}{3}$ | $+\frac{2V_{dc}}{3}$ | $-\frac{V_{dc}}{3}$ | $-V_{dc}$ | $-\frac{V_{dc}}{6}$ |
| V ($240^\circ\text{–}300^\circ$) | `011` | $S_4, S_3, S_5$ | $-\frac{V_{dc}}{2}, +\frac{V_{dc}}{2}, +\frac{V_{dc}}{2}$ | $-\frac{2V_{dc}}{3}$ | $+\frac{V_{dc}}{3}$ | $+\frac{V_{dc}}{3}$ | $-V_{dc}$ | $+\frac{V_{dc}}{6}$ |
| VI ($300^\circ\text{–}360^\circ$) | `001` | $S_4, S_6, S_5$ | $-\frac{V_{dc}}{2}, -\frac{V_{dc}}{2}, +\frac{V_{dc}}{2}$ | $-\frac{V_{dc}}{3}$ | $-\frac{V_{dc}}{3}$ | $+\frac{2V_{dc}}{3}$ | $0$ | $-\frac{V_{dc}}{6}$ |

   - *Trình tự pha `[LT 077]`*: Thứ tự $A \to B \to C$ (chậm pha lần lượt $0^\circ, 120^\circ, 240^\circ$) làm vector điện áp không gian quay theo chiều thuận ($V_6 \to V_1 \to V_2 \to V_3 \to V_4 \to V_5$). Đảo thứ tự kích 2 pha bất kỳ (ví dụ hoán đổi $B \leftrightarrow C$) làm đảo chiều quay trường điện áp (đảo chiều quay động cơ).
4. **SinPWM ba pha & Đặc điểm hài Triplen `[LT 078, 079]`:**
   - *SinPWM 3 pha `[LT 078]`*: Dùng chung 1 sóng mang tam giác $u_{\text{tri}} \in [-1, +1]$ tần số $f_c$ so sánh với 3 sóng sin tham chiếu biên độ $M$ lệch nhau $120^\circ$: $u_{\text{đk}A} = M\sin(\omega_1 t)$, $u_{\text{đk}B} = M\sin(\omega_1 t - 120^\circ)$, $u_{\text{đk}C} = M\sin(\omega_1 t + 120^\circ)$. Trong vùng tuyến tính ($M \le 1$):
     $$V_{\text{pha},1,\text{rms}} = \frac{M V_{dc}}{2\sqrt{2}} \approx 0,3536\,M V_{dc}, \qquad V_{\text{dây},1,\text{rms}} = \frac{\sqrt{3} M V_{dc}}{2\sqrt{2}} \approx 0,6124\,M V_{dc}$$
   - *Hài bội ba (triplen: $3, 9, 15\dots$ và $m_f$ nếu $m_f$ là bội 3) `[LT 079]`*: Do $3 \times 120^\circ = 360^\circ \equiv 0^\circ$, các hài bội ba ở ba điện áp cực $v_{AO}, v_{BO}, v_{CO}$ hoàn toàn **đồng pha và bằng biên độ**. Khi lấy hiệu $v_{AB} = v_{AO} - v_{BO}$ và với tải sao cô lập $v_{An} = v_{AO} - v_{nO}$, toàn bộ hài bội ba **tự triệt tiêu hoàn toàn** khỏi áp dây và áp pha tải! Vì vậy luôn ưu tiên chọn $m_f$ **lẻ và là bội của 3** (vd $m_f = 15, 21, 27\dots$) để triệt tiêu hài tại chính tần số $m_f$.

---

### Chuyên đề 2.5. Phổ hài Fourier, $\text{THD}_U$, $\text{THD}_I$, công suất và bộ lọc
*(Phủ các câu LT: `080`, `081`, `082`, `083`, `085`, `086`, `087`, `099`)*

1. **Khai triển Fourier `[LT 080]`:** Biểu diễn sóng tuần hoàn $v(\theta)$ ($\theta = \omega_1 t$) thành chuỗi $a_0 + \sum_{n=1}^\infty (a_n \cos n\theta + b_n \sin n\theta)$. Với sóng lẻ và đối xứng nửa sóng: $a_0 = a_n = 0$, $b_n = \frac{2}{\pi}\int_0^\pi v(\theta)\sin(n\theta)\,d\theta$ (chỉ còn $n$ lẻ):
   - Sóng vuông 1 pha: $u_{AB}(\theta) = \sum_{n=1,3,5\dots} \frac{4 V_{dc}}{n\pi}\sin(n\theta) \implies V_{n,\text{rms}} = \frac{2\sqrt{2}V_{dc}}{n\pi}$.
   - Six-step 3 pha: áp pha $v_A(\theta) = \sum_{n=6k\pm 1} \frac{2 V_{dc}}{n\pi}\sin(n\theta)$ (dịch trục phù hợp), áp dây $v_{AB}(\theta) = \sum_{n=6k\pm 1} \frac{2\sqrt{3} V_{dc}}{n\pi}\sin\big(n(\theta + \frac{\pi}{6})\big)$ (chỉ có hài $n = 6k\pm 1$: $1, 5, 7, 11, 13\dots$; không có hài chẵn và không có hài bội 3).
2. **$\text{THD}_U$, $\text{THD}_I$ và ảnh hưởng của cảm kháng tải `[LT 081, 082, 085]`:**
   - **$\text{THD}_U$ `[LT 081]`:** $\text{THD}_U = \frac{\sqrt{\sum_{h\ge 2} V_{h,\text{rms}}^2}}{V_{1,\text{rms}}} = \frac{\sqrt{V_{\text{rms}}^2 - V_{1,\text{rms}}^2}}{V_{1,\text{rms}}}$. Đo độ méo dạng điện áp so với sóng sin thuần túy (1 pha sóng vuông: $48,3\%$; 3 pha six-step: $31,1\%$).
   - **$\text{THD}_I$ & Ảnh hưởng cảm kháng `[LT 082, 085]`:** $\text{THD}_I = \frac{\sqrt{\sum_{h\ge 2} I_{h,\text{rms}}^2}}{I_{1,\text{rms}}}$, với $I_{h,\text{rms}} = \frac{V_{h,\text{rms}}}{\sqrt{R^2 + (h\omega_1 L)^2}}$. Do cảm kháng $h\omega_1 L$ tăng tuyến tính theo bậc hài $h$, tải cảm hoạt động như **bộ lọc thông thấp** làm biên độ dòng hài bậc cao suy giảm rất nhanh (nếu $h\omega_1 L \gg R$ và $V_h \propto 1/h$ thì $I_h \propto 1/h^2$). Vì vậy $\text{THD}_I$ phụ thuộc cả phổ áp hài và tỷ số $L/R$ của tải ($\text{THD}_I \ll \text{THD}_U$).
3. **Công suất tải RL & Hệ số công suất ($\cos\varphi_1$ vs $PF$) `[LT 086, 087]`:**
   - *Công suất tác dụng cơ bản `[LT 086]`*:
     - 1 pha: $P_1 = I_{1,\text{rms}}^2 R = V_{1,\text{rms}} I_{1,\text{rms}} \cos\varphi_1$.
     - 3 pha sao cân bằng: $P_1 = 3 I_{\text{pha},1,\text{rms}}^2 R = 3 V_{\text{pha},1,\text{rms}} I_{\text{pha},1,\text{rms}} \cos\varphi_1 = \sqrt{3} V_{\text{dây},1,\text{rms}} I_{\text{dây},1,\text{rms}} \cos\varphi_1$.
     - (Nếu tính đủ mọi bậc hài: $P = \sum_n I_{n,\text{rms}}^2 R$; hài áp chỉ sinh công suất nếu có dòng cùng tần số tương ứng).
   - *Phân biệt $\cos\varphi_1$ và $PF$ tổng `[LT 087]`*: $\cos\varphi_1 = \text{DPF}$ chỉ đo độ lệch pha của thành phần cơ bản. Khi áp sin nhưng dòng bị méo ($I_{\text{rms}} = I_{1,\text{rms}}\sqrt{1+\text{THD}_I^2}$):
     $$PF = \frac{P}{S} = \frac{I_{1,\text{rms}}}{I_{\text{rms}}}\cos\varphi_1 = \frac{1}{\sqrt{1+\text{THD}_I^2}}\cos\varphi_1 = \text{DF}\cdot\text{DPF}$$
     Vì vậy khi dòng méo, $PF$ luôn nhỏ hơn $\cos\varphi_1$.
4. **Bộ lọc đầu ra LC/LCL & Hệ quả chất lượng điện năng `[LT 083, 099]`:**
   - *Bộ lọc LC / LCL `[LT 083]`*: Lọc LC (cho tải độc lập/UPS) và LCL (cho nối lưới đạt chuẩn $\text{THD}_I < 5\%$ theo IEEE 1547) loại bỏ hài xung PWM quanh $f_c$. Cần cân nhắc: chọn tần số cắt $f_{\text{cut}}$ nằm giữa $10 f_1$ và $f_c / 10$; sụt áp trên cuộn cảm tại $f_1$; dòng phản kháng qua tụ $C$; điện trở/thuật toán giảm chấn (damping) tránh cộng hưởng tại $f_{\text{res}}$; kích thước & tổn hao.
   - *Hệ quả của hài đối với tải `[LT 099]`*: Tăng $I_{\text{rms}}$ làm tăng tổn hao đồng ($I^2R$, hiệu ứng bề mặt) và tổn hao sắt (dòng xoáy, từ trễ), gây **quá nhiệt** động cơ/biến áp; hài bậc $5, 7, 11, 13$ trong động cơ AC sinh **mômen đập mạch (torque ripple), rung và ồn**; hài tần số cao gây **nhiễu EMI**, dòng rò và quá áp phản xạ đầu cáp động cơ.

---

### Chuyên đề 2.6. Tổn hao, hiệu suất, ứng dụng thực tế & đo kiểm nghịch lưu
*(Phủ các câu LT: `089`, `090`, `093`, `094`, `097`, `100`)*

1. **Tổn hao & Hiệu suất nghịch lưu `[LT 089, 090]`:**
   - *Tổn hao chính `[LT 089]`*: Tổn hao dẫn ($P_{\text{cond}}$ trên khóa và diode $\to$ tăng mạnh theo dòng tải, ít phụ thuộc $f_s$); tổn hao chuyển mạch ($P_{sw}$ bật/tắt khóa và phục hồi ngược diode $\to$ tỉ lệ thuận với $f_s, V_{dc}$ và dòng tải); tổn hao mạch lái cổng và bộ lọc.
   - *Hiệu suất & phép đo `[LT 090]`*: $\eta = \frac{P_{AC,\text{out}}}{P_{DC,\text{in}}}$. Cần đo $V_{dc}, I_{dc,\text{tb}}$ ở ngõ vào và đo công suất tác dụng AC thực ở ngõ ra bằng power analyzer / phương pháp 2–3 wattmét (lấy trung bình $v(t)i(t)$ để tính đúng cả khi sóng chứa hài).
2. **Ứng dụng PV nối lưới & Truyền động động cơ AC `[LT 093, 094]`:**
   - *PV nối lưới `[LT 093]`*: Nghịch lưu bơm công suất $P$ (từ MPPT) và điều khiển $Q$ vào lưới điện với $\text{THD}_I < 5\%$. Bắt buộc **đồng bộ** chính xác với lưới về **tần số**, **góc pha** (dùng PLL) và **biên độ**, kèm bảo vệ chống phát độc lập (anti-islanding) và hạn chế dòng rò common-mode.
   - *Truyền động động cơ AC `[LT 094]`*: Điều chỉnh tốc độ đồng bộ $n_s = \frac{60 f_1}{p}$ bằng cách thay đổi tần số $f_1$ của áp nghịch lưu; phải phối hợp điều chỉnh biên độ $V_1$ theo quy luật **$V_1 / f_1 = \text{const}$** để giữ từ thông và mômen cực đại không đổi, tránh bão hòa lõi thép khi giảm $f_1$.
3. **Đo kiểm Oscilloscope an toàn & Sai khác thực tế vs lý tưởng `[LT 097, 100]`:**
   - *Đo oscilloscope an toàn `[LT 097]`*: Điểm $B$ hoặc cực âm $N$ của cầu H không phải đất PE! Nếu kẹp mass đầu đo thường trực tiếp vào mạch công suất có thể gây **ngắn mạch qua dây đất PE của oscilloscope**. Phải dùng **đầu đo vi sai cách ly (differential probe)** cho áp tải $u_{AB}$ và xung kích khóa trên (high-side), dùng **current probe** cho dòng tải, tuyệt đối không tháo tiếp địa an toàn của máy hiện sóng.
   - *Nguyên nhân sai khác thực tế vs lý tưởng `[LT 100]`*: (1) Dead-time và trễ đóng cắt làm méo xung; (2) Sụt áp dẫn $V_{CE(\text{sat})}, R_{DS(\text{on})}, V_f$ làm biên độ áp nhỏ hơn $V_{dc}$; (3) Nguồn DC-link có gợn áp $2f_1$ (1 pha) hoặc $6f_1$ (sau chỉnh lưu 3 pha); (4) Điện cảm và điện dung ký sinh gây gai áp overshoot và dao động ringing tại cạnh xung.

---

### 📌 Ghi chú phần mở rộng trong Slide PGS.TS Nguyễn Văn Nhờ (Nên biết để không bất ngờ)
*(Trong ngân hàng 200 câu tập trung vào DC–DC cơ bản và VSI 2 bậc sóng vuông / SinPWM, nhưng bài giảng của thầy có mở rộng thêm các phần sau — học lướt bảng tóm tắt này là đủ phòng hờ):*
- **SMPS cách ly (Slide Chương 3 Phần 2):** Flyback ($\frac{V_o}{V_s}=\frac{N_2}{N_1}\frac{D}{1-D}$, $L_m$ tích năng lượng có khe hở, $P \le 150\text{ W}$), Forward ($\frac{V_o}{V_s}=\frac{N_2}{N_1}D$, cần cuộn khử từ $N_3$ hoặc 2 khóa $D \le 0,5$), Push–Pull / Cầu toàn phần ($\frac{V_o}{V_s}=2\frac{N_s}{N_p}D$, $D<0,5$), Nửa cầu ($\frac{V_o}{V_s}=\frac{N_s}{N_p}D$).
- **Nghịch lưu 1 pha nâng cao:** Điều khiển dịch pha $\varphi$ ($U_{AB(1)m} = \frac{4V_{dc}}{\pi}\cos(\varphi/2)$, triệt hài 3 tại $\varphi = 60^\circ, \delta = 120^\circ \implies \text{THD}_U = 31,1\%$); Cầu H cải tiến cho PV không biến áp (HERIC, H5, H6) để vừa có 3 mức áp vừa giữ $v_{cm}$ hằng.
- **Nghịch lưu 3 pha nâng cao:** Bơm thành phần thứ tự không $v_{com}$ (THIPWM, Min–max $\equiv$ SVPWM, DPWM) mở rộng biên độ áp pha tuyến tính từ $V_{dc}/2$ lên $V_{dc}/\sqrt{3}$ (**tăng 15,5%**, $V_{AB(1)\max} = 0,707 V_{dc}$); Nghịch lưu 3 bậc **NPC** ($3^3=27$ trạng thái, mỗi khóa chịu $V_{dc}/2$, bước nhảy áp giảm một nửa).

---

### ✅ CHECKLIST TRẢ LỜI NHANH 100 CÂU LÝ THUYẾT (001–100)

| Câu | Từ khóa câu hỏi | Ý cốt lõi phải viết để ăn trọn điểm |
| :---: | :--- | :--- |
| **001** | Phân loại DC–DC | Theo chiều NL (1 chiều/2 chiều); cực tính (cùng dấu/đảo cực/2 dấu); số góc phần tư (1, 2, 4 góc). |
| **002** | 3 ứng dụng DC–DC | (1) Động cơ DC/xe điện (chỉnh tốc độ, tái sinh); (2) PV/BESS (MPPT, ghép pin–bus); (3) POL/LED (hạ áp ổn định). |
| **003** | Buck 2 trạng thái | $S$ đóng: $D$ tắt, $v_L=V_s-V_o>0$, $i_L\uparrow$; $S$ ngắt: $D$ dẫn tự do, $v_L=-V_o<0$, $i_L\downarrow$. |
| **004** | Cơ chế tăng áp Boost | $S$ đóng: $L$ tích NL từ $V_s$ ($v_L=V_s$), $C$ cấp tải; $S$ ngắt: $L$ đảo cực nối tiếp $V_s$ đẩy qua $D$ $\implies V_o = \frac{V_s}{1-D} > V_s$. |
| **005** | Buck–Boost đảo cực | $S$ ngắt: $i_L$ qua $D$ đi vào đầu dưới tải/tụ $\implies$ cực dương ở dưới $\implies V_o = -V_s\frac{D}{1-D} < 0$. |
| **006** | Chế độ CCM | $i_L(t) > 0$ suốt cả chu kỳ $T$; nhận biết: $I_{L,\min} = I_L - \Delta i_L/2 > 0$ (không chạm trục 0). |
| **007** | Chế độ DCM vs CCM | DCM: $i_L$ về 0 tại $t_2 < T$ (3 trạng thái), $V_o$ phụ thuộc tải $R, L, f_s$; CCM: 2 trạng thái, $V_o/V_s$ chỉ phụ thuộc $D$. |
| **008** | Cân bằng volt–second | Xác lập $i_L(T)=i_L(0) \implies \langle v_L \rangle = \frac{1}{T}\int_0^T v_L dt = 0$ (diện tích $v_L^+$ = diện tích $v_L^-$). |
| **009** | Cân bằng điện lượng | Xác lập $v_C(T)=v_C(0) \implies \langle i_C \rangle = 0$; dùng KCL nút tụ suy ra $I_L$ hoặc $I_D = I_o = V_o/R$, kết hợp giải $V_o$. |
| **010** | Tỷ số đóng Buck | $V_o = D V_s$: tăng tuyến tính theo $D \in [0,1]$; ảnh hưởng $\Delta i_L \propto D(1-D)$ (cực đại tại $D=0,5$). |
| **011** | Tỷ số đóng Boost | $V_o/V_s = \frac{1}{1-D}$ (CCM lý tưởng): $D\to 1 \implies V_o$ tăng mạnh (thực tế giới hạn do tổn hao ký sinh). |
| **012** | Tần số chuyển mạch $f_s$ | Tăng $f_s \implies$ giảm $\Delta i_L, \Delta V_o$, thu nhỏ $L, C$; nhưng tăng $P_{sw} \propto f_s$ và nhiễu EMI. |
| **013** | Vai trò cuộn cảm | Tích/xả năng lượng từ trường; chống biến thiên dòng đột ngột, làm phẳng dòng điện. |
| **014** | Vai trò tụ đầu ra | Lọc phẳng $V_o$, cấp tải khi diode tắt; $i_C$ biến thiên theo từng khoảng do dòng cấp vào nút tụ đổi giữa $0$ và $i_L$. |
| **015** | Diode tự do Buck | Khi $S$ ngắt, tạo vòng $L \to C\parallel R \to D \to L$ duy trì $i_L$ liên tục, tránh quá áp đánh thủng $S$. |
| **016** | Khóa lý tưởng | Dẫn: $R_{\text{on}}=0, V_{\text{on}}=0$; Ngắt: $i_{\text{off}}=0$, chịu áp đỉnh; Chuyển mạch tức thời ($t_{\text{on}}=t_{\text{off}}=0$). |
| **017** | Dạng sóng $v_L, i_L$ Buck | $0\text{–}DT$: $v_L=V_s-V_o$, dốc $+(V_s-V_o)/L$; $DT\text{–}T$: $v_L=-V_o$, dốc $-V_o/L$. |
| **018** | Dạng sóng $i_D, v_S$ Boost | $0\text{–}DT$: $i_D=0, v_D=-V_o, v_S=0$; $DT\text{–}T$: $i_D=i_L\downarrow, v_D=0, v_S=V_o$. |
| **019** | $i_L, i_C$ Buck–Boost | $0\text{–}DT$: $i_L\uparrow$ (dốc $V_s/L$), $i_C=-I_o$; $DT\text{–}T$: $i_L\downarrow$ (dốc $-|V_o|/L$), $i_C=i_L-I_o$. |
| **020** | $I_L$ và $I_o$ ở Buck | $L$ nối trực tiếp nút ra: $i_L = i_C + i_o \implies$ lấy TB với $\langle i_C \rangle = 0$ được $I_L = I_o$. |
| **021** | Dòng nguồn Boost vs Buck | Boost có $L$ đầu vào $\implies i_s = i_L$ liên tục; Buck có $S$ đầu vào $\implies i_s = i_S$ gián đoạn dạng xung. |
| **022** | Yếu tố quyết định $\Delta i_L$ | Điện áp đặt lên $L$ ($V_s, V_o$), $D$, điện cảm $L$ và tần số $f_s$ ($\Delta i_L \propto 1/(Lf_s)$). |
| **023** | Gợn áp & ESR tụ | $\Delta V_o$ gồm phần dung kháng ($\Delta Q/C$) và phần ESR ($\Delta i_C \cdot r_C$); tần số cao ESR thường chi phối. |
| **024** | Biên CCM/DCM | Đặt $I_{L,\min} = I_L - \Delta i_L/2 = 0 \implies I_{L,\text{crit}} = \Delta i_L/2 \implies$ suy ra $I_{o,\text{crit}}, R_{\text{crit}}, L_{\min}$. |
| **025** | Điều khiển PWM | Giữ $f_s$ cố định, so sánh $u_{\text{đk}}$ với sóng mang $U_{pM}$ tạo $D = u_{\text{đk}}/U_{pM}$ chỉnh $V_o$. |
| **026** | Điều khiển vòng hở | Ưu: đơn giản, luôn ổn định vòng; Nhược: không tự bù khi $V_s$, tải $R$ đổi hoặc rơi vào DCM. |
| **027** | Điều khiển vòng kín | Đo $v_o$ so với $V_{\text{ref}}$, qua bộ điều khiển (PI/PID) chỉnh $D$ giữ $V_o$ ổn định trước nhiễu. |
| **028** | Thời gian xác lập | Phụ thuộc $L, C$ (tốc độ $di_L/dt$), tham số PI/PID, $f_s$, giới hạn bão hòa $D \in [0,1]$. |
| **029** | Góc phần tư $V\text{–}I$ | $P_t=U_t I_t > 0$ (góc I, III: nguồn$\to$tải); $P_t < 0$ (góc II, IV: tải$\to$nguồn, hãm tái sinh). |
| **030** | Buck/Boost hai chiều | Nhánh 2 khóa $S_1, S_4$ đối nghịch: $S_1$ PWM chạy Buck (góc I, nguồn$\to$tải); $S_4$ PWM chạy Boost (góc IV, tải$\to$nguồn). |
| **031** | Tổn hao dẫn | $I_{S,\text{rms}}^2 R_{DS(\text{on})} + I_{D,\text{tb}} V_f + I_{L,\text{rms}}^2 r_L + I_{C,\text{rms}}^2 r_C \implies$ nóng, giảm $\eta$. |
| **032** | Tổn hao chuyển mạch | Chồng lấn $v_S \cdot i_S$ khi bật/tắt + $C_{\text{oss}}$ + $Q_{rr}$; tỉ lệ thuận với $f_s$. |
| **033** | Hiệu suất DC–DC | $\eta = P_{\text{out}}/P_{\text{in}}$; $P_{\text{in}}=V_s I_{s,\text{tb}}$, $P_{\text{out}}=V_o I_o$, $P_{\text{loss}}=P_{\text{in}}-P_{\text{out}}$. |
| **034** | Định mức linh kiện | Áp $\ge (1,5\text{–}2) v_{\max}$ ($V_s$, $V_o$, hoặc $V_s+|V_o|$); dòng theo $I_{L,\max}$ và $I_{\text{rms}}/I_{\text{tb}}$. |
| **035** | Đánh đổi chọn $L$ | $L$ lớn: $\Delta i_L$ nhỏ, giữ CCM, nhưng to, $r_L$ lớn, chậm; $L$ nhỏ: gọn, nhanh, nhưng dễ DCM, đỉnh dòng cao. |
| **036** | Đánh đổi chọn $C$ | $C$ lớn: $\Delta V_o$ nhỏ, chịu tải động tốt, nhưng to, dòng nạp đầu lớn; $C$ nhỏ: gọn nhưng gợn/sụt áp lớn. |
| **037** | Ảnh hưởng tải $R$ | $I_o = V_o/R$: $R$ giảm $\implies I_L$ tăng (CCM, tăng tổn hao); $R$ tăng quá $R_{\text{crit}} \implies$ sang DCM. |
| **038** | Phản ứng tải tăng nhanh | $C$ xả bù $\implies v_o$ sụt tức thời ($i_C < 0$); vòng kín tăng $D \implies i_L, i_s$ tăng dần hồi phục $v_o$. |
| **039** | Mô hình trung bình | Khử gợn $f_s$ bằng trung bình chu kỳ, tạo hệ liên tục để tìm điểm DC và thiết kế vòng điều khiển. |
| **040** | Hệ số truyền đạt | $M(D) = V_o/V_s$: Buck $D$; Boost $\frac{1}{1-D}$; Buck–Boost $-\frac{D}{1-D}$. |
| **041** | Lập PT trạng thái | Chọn $(i_L, v_o) \to$ viết KVL/KCL cho 2 trạng thái $\to$ trung bình theo $D, (1-D) \to$ cho bằng 0 ở xác lập. |
| **042** | So sánh 3 topology | Lập bảng so sánh $V_o/V_s$, cực tính, dòng vào/ra, áp khóa tối đa $v_{S,\max}$. |
| **043** | An toàn vận hành | Tránh bão hòa lõi $L$, quá áp $v_{DS}$, shoot-through nhánh đồng bộ, hở tải ở Boost, quá nhiệt. |
| **044** | Nhiễu EMI & giảm nhiễu | $dv/dt, di/dt$ cao kích ký sinh; giảm bằng (1) snubber / tăng $R_g$, (2) lọc EMI + layout PCB gọn. |
| **045** | Diode thực $V_f$ | Sụt áp $V_f$ làm $V_o$ giảm so với lý tưởng (Buck: $D V_s - (1-D)V_f$; Boost: $\frac{V_s}{1-D} - V_f$). |
| **046** | MOSFET thực $R_{DS(\text{on})}$ | Gây sụt áp $i_S R_{DS(\text{on})}$ khi dẫn (giảm nhẹ $V_o$) và tổn hao dẫn $I_{S,\text{rms}}^2 R_{DS(\text{on})}$. |
| **047** | PWM $f_s$ cố định vs đổi | Cố định: dễ lọc, phổ gọn; thay đổi (hysteresis/PFM): đáp ứng nhanh hoặc hiệu suất tải nhẹ, khó lọc. |
| **048** | Ổn định vòng điều khiển | Cực kép $LC$ (+ RHP zero ở Boost/BB) gây trễ pha $\ge 180^\circ$; cần bù pha tránh tự kích dao động. |
| **049** | Kết nối pin – DC bus | DC–DC 2 chiều ghép áp pin (đổi theo SOC) với bus cố định; nạp/xả CC–CV, giữ bus ổn định. |
| **050** | Đo kiểm thí nghiệm | Đo $V_s, V_o, \Delta V_o$ (AC coupling), $v_{GS}$ ($D, f_s$), $v_{DS}$ (gai áp), $i_L$ (CCM/bão hòa), tính $\eta$. |
| **051** | Định nghĩa nghịch lưu | Biến đổi DC $\to$ AC có biên độ, tần số, pha điều khiển được; truyền công suất 2 chiều. |
| **052** | Phân loại nghịch lưu | Theo nguồn (VSI/CSI); số pha (1 pha/3 pha, 2 bậc/đa bậc); tải (độc lập/nối lưới, Y/$\Delta$). |
| **053** | Cầu H 1 pha | 2 nhánh, 4 khóa + 4 diode ngược; $(S_1, S_2)$ tạo $+V_{dc}$, $(S_3, S_4)$ tạo $-V_{dc}$, cùng phía tạo $0$, diode hồi tiếp. |
| **054** | Nghịch lưu nửa cầu | 2 tụ $C_1=C_2$ tạo điểm giữa $O$; $S_1+S_4=1$ đóng cắt luân phiên tạo $u_{AO}=\pm V_{dc}/2$. |
| **055** | Trạng thái cầu H | $(1,1)\to +V_{dc}$; $(0,0)\to -V_{dc}$; $(1,0)\text{ và }(0,1)\to 0$ (tự do trên/dưới). |
| **056** | Khóa bổ sung & shoot-through | $S_1+S_4=1, S_3+S_2=1$; nếu 2 khóa cùng nhánh bật đồng thời $\implies$ ngắn mạch trực tiếp nguồn $V_{dc}$. |
| **057** | Dead-time | Trễ $t_d$ cả 2 khóa tắt chống shoot-through; làm lệch xung theo chiều dòng, giảm nhẹ $V_1$, sinh hài bậc thấp. |
| **058** | Diode song song ngược | Dẫn dòng tải cảm khi khóa tắt hoặc dòng ngược chiều áp, tránh quá áp $L\,di/dt$. |
| **059** | Tải RL thành phần cơ bản | Dòng cơ bản $i_{(1)}$ trễ pha sau áp $u_{(1)}$ góc $\varphi_1 = \arctan(\omega_1 L / R)$. |
| **060** | Đường dòng hồi tiếp | Áp đảo dấu sang $-V_{dc}$ khi $i>0$: dòng từ $N\to D_4 \to A \to \text{tải} \to B \to D_3 \to P$ trả về nguồn. |
| **061** | Square-wave 1 pha | $(S_1,S_2)$ và $(S_3,S_4)$ dẫn mỗi nửa chu kỳ ($f_s=f_1$), áp $\pm V_{dc}$, chỉnh biên độ bằng $V_{dc}$. |
| **062** | Hài sóng vuông | Hàm lẻ + đối xứng nửa sóng $\implies$ không DC, không hài chẵn; chỉ có hài lẻ $1, 3, 5\dots$ ($V_n = V_1/n$). |
| **063** | Nguyên lý SinPWM | So sánh sóng sin $u_{\text{đk}}$ với sóng mang tam giác $u_{\text{tri}}$: $u_{\text{đk}} > u_{\text{tri}} \implies$ khóa trên dẫn. |
| **064** | Chỉ số điều biên $M$ | $M = U_{\text{đkm}}/U_{\text{tri}}$; trong vùng tuyến tính $M \le 1$, hài cơ bản tỉ lệ thuận với $M$. |
| **065** | Tỷ số tần số $m_f$ | $m_f = f_c/f_1$; đẩy hài lên quanh $j m_f \pm k$; nên chọn $m_f$ nguyên, lẻ (và bội 3 ở 3 pha). |
| **066** | Vùng tuyến tính | $0 \le M \le 1$; tăng $M$ tăng tuyến tính $V_1$, không sinh hài bậc thấp, $\text{THD}_U$ giảm. |
| **067** | Quá điều chế ($M>1$) | Đỉnh sin vượt sóng mang $\implies$ mất xung, quan hệ $V_1(M)$ phi tuyến, xuất hiện hài thấp, tiến về sóng vuông. |
| **068** | PWM lưỡng cực | $S_1=S_2$ dùng chung 1 sóng mang & tham chiếu; áp 2 mức $\pm V_{dc}$, hài quanh $m_f$, $v_{cm}=0$. |
| **069** | PWM đơn cực vs lưỡng cực | 2 nhánh điều chế riêng $\implies$ áp 3 mức $\{0, \pm V_{dc}\}$; (phase-shift/dual) triệt hài quanh $m_f$, dời lên $2m_f\pm 1$, ripple còn $1/4$. |
| **070** | Áp cơ bản từ $V_{dc}, M$ | Cầu H: $V_{1,\text{rms}} = M V_{dc}/\sqrt{2}$; Nửa cầu / 3 pha pha: $M V_{dc}/(2\sqrt{2})$; 3 pha dây: $\frac{\sqrt{3}}{2\sqrt{2}}M V_{dc}$. |
| **071** | Nghịch lưu 3 pha 2 mức | 3 nhánh $A,B,C$ (6 khóa + 6 diode), $S_X\in\{0,1\}$; tải sao cô lập nối vào $A, B, C$. |
| **072** | Six-step 3 pha | Mỗi khóa dẫn $180^\circ$, lệch $120^\circ$; 6 bước $60^\circ$: `101`$\to$`100`$\to$`110`$\to$`010`$\to$`011`$\to$`001`. |
| **073** | Điện áp cực nhánh | Áp đầu ra nhánh so với DC: $v_{XO} \in \{\pm V_{dc}/2\}$ (so với $O$) hoặc $v_{XN} \in \{0, V_{dc}\}$ (so với $N$). |
| **074** | Điện áp dây | $v_{AB} = v_{AO} - v_{BO} = (S_A - S_B)V_{dc} \in \{0, \pm V_{dc}\}$, độc lập điểm tham chiếu và triệt $v_{cm}$. |
| **075** | Điện áp pha tải sao | Trung tính cô lập ($v_A+v_B+v_C=0$): $v_A = \frac{2v_{AO}-v_{BO}-v_{CO}}{3} = \frac{2S_A-S_B-S_C}{3}V_{dc}$. |
| **076** | Dịch chuyển trung tính | $v_{nO} = \frac{v_{AO}+v_{BO}+v_{CO}}{3} \in \{\pm V_{dc}/6, \pm V_{dc}/2\}$ (tần số $3f_1$ ở six-step); triệt tiêu trên tải cân bằng. |
| **077** | Trình tự pha | Thứ tự $A\to B\to C$ quyết định chiều quay vector áp; đảo 2 pha bất kỳ làm đảo chiều quay. |
| **078** | PWM 3 pha | 1 sóng mang chung so sánh với 3 sóng sin tham chiếu biên độ $M$ lệch nhau $120^\circ$. |
| **079** | Hài triplen (bội 3) | Hài bội 3 ở 3 nhánh đồng pha $\implies$ triệt tiêu hoàn toàn trong áp dây $v_{AB}$ và áp pha tải sao cô lập. |
| **080** | Khai triển Fourier | Tìm $a_0, a_n, b_n$ trên 1 chu kỳ (dùng đối xứng lẻ/nửa sóng), suy ra biên độ & $V_{n,\text{rms}} = \sqrt{a_n^2+b_n^2}/\sqrt{2}$. |
| **081** | $\text{THD}_U$ | $\text{THD}_U = \sqrt{V_{\text{rms}}^2 - V_{1,\text{rms}}^2}/V_{1,\text{rms}}$; đánh giá mức độ méo dạng điện áp. |
| **082** | $\text{THD}_I$ | $\text{THD}_I = \sqrt{\sum_{h\ge 2} I_h^2}/I_1$ với $I_h = V_h/|Z_h| \implies$ phụ thuộc cả phổ áp hài và tải $R, L$. |
| **083** | Bộ lọc LC / LCL | Lọc hài chuyển mạch tạo áp/dòng sin ($\text{THD}_I < 5\%$); cân nhắc $f_{\text{cut}}$, sụt áp, damping cộng hưởng, cỡ L/C. |
| **084** | $f_1$ vs $f_c$ ($f_s$) | $f_1$: tần số sin cơ bản ngõ ra; $f_c$: tần số sóng mang chuyển mạch quyết định tổn hao & vị trí hài. |
| **085** | Tải cảm và hài | $|Z_n| = \sqrt{R^2 + (n\omega_1 L)^2}$ tăng theo $n \implies$ suy giảm mạnh dòng hài bậc cao như lọc thông thấp. |
| **086** | Công suất tải RL | $P_1 = I_{1,\text{rms}}^2 R = V_{1,\text{rms}} I_{1,\text{rms}} \cos\varphi_1$ (3 pha nhân 3 với giá trị pha). |
| **087** | $\cos\varphi_1$ vs $PF$ tổng | $\cos\varphi_1$ chỉ xét cơ bản; khi dòng méo $PF = \frac{I_1}{I_{\text{rms}}}\cos\varphi_1 = \frac{\cos\varphi_1}{\sqrt{1+\text{THD}_I^2}} < \cos\varphi_1$. |
| **088** | Chuyển mạch an toàn | Đối nghịch + dead-time; diode ngược; không quá áp/dòng/nhiệt; chống nhiễu $dv/dt$ bật giả cổng. |
| **089** | Tổn hao nghịch lưu | $P_{\text{cond}}$ (tăng theo $I$); $P_{sw}$ (tăng theo $f_s, V_{dc}, I$); tổn hao lái cổng và bộ lọc. |
| **090** | Hiệu suất & phép đo | $\eta = P_{AC,\text{out}}/P_{DC,\text{in}}$; đo $V_{dc}I_{dc}$ và đo $P_{AC}$ thực (power analyzer / 2–3 wattmét). |
| **091** | CSI vs VSI | VSI: tụ DC, nguồn áp, cấm ngắn mạch nhánh; CSI: cuộn cảm DC, nguồn dòng, cấm hở mạch, khóa chịu áp ngược. |
| **092** | 1 pha vs 3 pha | 1 pha: $\pm V_{dc}/0$, công suất nhỏ–TB; 3 pha: áp 3 pha $120^\circ$, hết hài bội 3, công suất lớn. |
| **093** | Ứng dụng PV nối lưới | Bơm dòng sin $P, Q$ lên lưới ($\text{THD}_I < 5\%$); phải đồng bộ tần số, góc pha (PLL), biên độ, chống islanding. |
| **094** | Truyền động động cơ AC | $n_s = 60 f_1 / p \implies$ đổi $f_1$ chỉnh tốc độ; giữ tỉ lệ $V_1/f_1 = \text{const}$ tránh bão hòa từ. |
| **095** | Chỉnh $M$ vs chỉnh $V_{dc}$ | Chỉnh $M$: nhanh, không cần tầng trước, $\text{THD}_U$ tăng khi $M$ nhỏ; chỉnh $V_{dc}$: $\text{THD}$ thấp, cần thêm mạch DC–DC. |
| **096** | Khoảng dẫn từ giao điểm | $u_{\text{đk}} > u_{\text{tri}} \implies$ khóa trên dẫn; $D = \frac{1}{2}(1 + u_{\text{đk}}/U_{\text{tri}})$, đối xứng quanh $T_c/2$. |
| **097** | Đo Oscilloscope an toàn | Không kẹp mass đầu đo thường vào $B$ hay $N$ gây ngắn mạch PE; dùng differential probe & current probe. |
| **098** | Cấm bật 2 khóa cùng nhánh | Nối tắt nguồn DC-link qua 2 khóa tạo dòng ngắn mạch shoot-through cực lớn phá hỏng linh kiện. |
| **099** | Hệ quả hài điện năng | Tăng $I^2 R$, tổn hao lõi $\implies$ nóng tải; sinh torque ripple, rung ồn động cơ; nhiễu EMI & dòng rò. |
| **100** | Sai khác thực tế | Dead-time, trễ đóng cắt, sụt áp $V_{\text{sat}}/V_f$, gợn áp DC-link, điện cảm/điện dung ký sinh (ringing). |

---

# PHẦN II: CÁC DẠNG BÀI TẬP & BÀI LUYỆN TẬP (PHỦ 100% BÀI 001–100)

> **Quy tắc trình bày khi đi thi (bắt buộc theo đề):** Luôn ghi rõ công thức tổng quát trước khi thay số; nêu giả thiết CCM (và kiểm chứng $I_{L,\min} > 0$); với bài vẽ phải ghi rõ **trục thời gian** ($0, DT, T$), **mức điện áp/dòng** và **trạng thái khóa/diode** trên từng khoảng.

---

## CHƯƠNG 1. BÀI TẬP BỘ BIẾN ĐỔI DC–DC (Bài 001–050)

### Dạng 1 (Bài 001–010): Buck lý tưởng làm việc CCM & vẽ giản đồ $v_L, i_L, i_C$

#### 1. Phương pháp giải 5 bước
1. **Điện áp ra trung bình:** $V_o = D V_s$.
2. **Dòng tải & dòng cuộn cảm trung bình:** Do $\langle i_C \rangle = 0$ nên $I_L = I_o = \dfrac{V_o}{R}$.
3. **Độ gợn dòng đỉnh–đỉnh & kiểm tra CCM:**
   $$\Delta i_L = \frac{(V_s - V_o)D}{L f_s} = \frac{V_o(1 - D)}{L f_s}, \qquad I_{L,\max} = I_L + \frac{\Delta i_L}{2}, \qquad I_{L,\min} = I_L - \frac{\Delta i_L}{2}$$
   *(Kiểm tra $I_{L,\min} > 0 \implies$ thỏa CCM).*
4. **Ước lượng độ gợn áp đầu ra (bỏ qua ESR):**
   $$\Delta V_o = \frac{\Delta Q}{C} = \frac{T\,\Delta i_L}{8C} = \frac{\Delta i_L}{8 C f_s} = \frac{V_o(1 - D)}{8 L C f_s^2}$$
5. **Vẽ giản đồ $v_L, i_L, i_C$ trong 1 chu kỳ $T = 1/f_s$:**
   - Khoảng $(0 \to DT)$: $S$ đóng, $D_0$ tắt $\implies v_L = V_s - V_o > 0$; $i_L$ tăng tuyến tính từ $I_{L,\min}$ lên $I_{L,\max}$; $i_C = i_L - I_o$ tăng tuyến tính từ $-\Delta i_L/2$ lên $+\Delta i_L/2$.
   - Khoảng $(DT \to T)$: $S$ ngắt, $D_0$ dẫn $\implies v_L = -V_o < 0$; $i_L$ giảm tuyến tính từ $I_{L,\max}$ về $I_{L,\min}$; $i_C = i_L - I_o$ giảm tuyến tính từ $+\Delta i_L/2$ về $-\Delta i_L/2$.

#### 2. Bài mẫu giải chi tiết — **Bài 001**
> **Đề:** Buck lý tưởng làm việc CCM: $V_s = 36\text{ V}$, $D = 0,25$, $L = 2,20\text{ mH}$, $C = 220\text{ }\mu\text{F}$, $f_s = 20\text{ kHz}$, $R = 12\text{ }\Omega$. Xác định $V_o, I_o, I_L$ trung bình, $\Delta i_L$ đỉnh–đỉnh và ước lượng $\Delta V_o$ bỏ qua ESR; vẽ giản đồ $v_L, i_L, i_C$ trong một chu kỳ.

**Lời giải:**
- Chu kỳ chuyển mạch: $T = \dfrac{1}{f_s} = \dfrac{1}{20 \cdot 10^3} = 50\text{ }\mu\text{s}$; thời gian khóa đóng: $DT = 0,25 \cdot 50 = 12,5\text{ }\mu\text{s}$.
- Điện áp đầu ra trung bình:
  $$V_o = D V_s = 0,25 \cdot 36 = 9,00\text{ V}$$
- Dòng tải trung bình và dòng cuộn cảm trung bình (do $\langle i_C \rangle = 0$):
  $$I_o = \frac{V_o}{R} = \frac{9}{12} = 0,75\text{ A} \implies I_L = I_o = 0,75\text{ A}$$
- Độ gợn dòng cuộn cảm đỉnh–đỉnh:
  $$\Delta i_L = \frac{(V_s - V_o)D}{L f_s} = \frac{(36 - 9) \cdot 0,25}{2,20 \cdot 10^{-3} \cdot 20 \cdot 10^3} = \frac{6,75}{44} \approx 0,1534\text{ A}$$
  Suy ra $I_{L,\max} = 0,75 + \frac{0,1534}{2} = 0,8267\text{ A}$ và $I_{L,\min} = 0,75 - \frac{0,1534}{2} = 0,6733\text{ A} > 0$ (thỏa CCM).
- Độ gợn điện áp đầu ra (bỏ qua ESR):
  $$\Delta V_o = \frac{\Delta i_L}{8 C f_s} = \frac{0,1534}{8 \cdot 220 \cdot 10^{-6} \cdot 20 \cdot 10^3} \approx 4,358 \cdot 10^{-3}\text{ V} = 4,36\text{ mV}$$
- **Giản đồ $v_L, i_L, i_C$ trong một chu kỳ ($T = 50\text{ }\mu\text{s}, DT = 12,5\text{ }\mu\text{s}$):**

```text
Trạng thái: |  S đóng, D0 tắt  |        S ngắt, D0 dẫn        |
vL (V)      |                  |                              |
 +27 V  ----+------------------+                              |
            |                  |                              |
   0 V  ----+------------------+------------------------------+----> t (us)
  -9 V  ----|                  +------------------------------+
            0                12,5                             50
iL (A)      |                  |                              |
0,827 A ----|                 / \                             |
0,750 A ----| - - - - - - - -/- - \- - - - - - - - - - - - - -| (IL trung bình)
0,673 A ----|---------------/     \---------------------------/
            0             12,5                               50
iC (A)      |                  |                              |
+0,077 A ---|                 / \                             |
   0 A  ----+--------/-------+---\----------------------------+----> t (us)
-0,077 A ---|-------/             \---------------------------/
            0      6,25     12,5   31,25                     50
```

> **Bài cần tự làm (Dạng 1):** Tự giải và vẽ cho **Bài 002, 005, 008** (đối chiếu Phụ lục đáp số).

---

### Dạng 2 (Bài 011–020): Boost lý tưởng CCM & điện áp khóa linh kiện

#### 1. Phương pháp giải chuẩn
1. **Điện áp ra trung bình:** $V_o = \dfrac{V_s}{1 - D}$.
2. **Dòng tải & dòng diode trung bình:** $I_o = \dfrac{V_o}{R}$. Vì khi $S$ đóng thì $i_D = 0$, khi $S$ ngắt thì $i_D = i_L$ và $\langle i_C \rangle = 0 \implies I_{D,\text{tb}} = I_o$.
3. **Dòng cuộn cảm trung bình:** $I_{D,\text{tb}} = (1 - D)I_L \implies I_L = \dfrac{I_o}{1 - D} = \dfrac{V_s}{(1 - D)^2 R}$.
4. **Độ gợn dòng:** $\Delta i_L = \dfrac{V_s D}{L f_s}$ (kiểm tra $I_{L,\min} = I_L - \Delta i_L/2 > 0$).
5. **Độ gợn áp xấp xỉ:** $\Delta V_o = \dfrac{I_o D}{C f_s} = \dfrac{V_o D}{R C f_s}$.
6. **Điện áp khóa cực đại của linh kiện:** Khi $S$ ngắt và $D$ dẫn, khóa $S$ chịu áp thuận $v_{S,\max} = V_o$; khi $S$ đóng và $D$ tắt, diode $D$ chịu áp ngược $v_{D,\max} = V_o$ (tức $v_D = -V_o$).

#### 2. Bài mẫu giải chi tiết — **Bài 011**
> **Đề:** Boost lý tưởng CCM: $V_s = 18\text{ V}$, $D = 0,3$, $L = 0,47\text{ mH}$, $C = 330\text{ }\mu\text{F}$, $f_s = 25\text{ kHz}$, $R = 12\text{ }\Omega$. Tính $V_o, I_o, I_L$ trung bình, dòng diode trung bình, $\Delta i_L$ và độ gợn áp xấp xỉ; xác định điện áp khóa của linh kiện.

**Lời giải:**
- Điện áp đầu ra: $V_o = \dfrac{V_s}{1 - D} = \dfrac{18}{1 - 0,3} = \dfrac{18}{0,7} \approx 25,714\text{ V}$.
- Dòng tải trung bình và dòng diode trung bình:
  $$I_o = \frac{V_o}{R} = \frac{25,714}{12} \approx 2,143\text{ A} \implies I_{D,\text{tb}} = I_o \approx 2,143\text{ A}$$
- Dòng cuộn cảm trung bình:
  $$I_L = \frac{I_o}{1 - D} = \frac{2,143}{0,7} \approx 3,061\text{ A}$$
- Độ gợn dòng cuộn cảm:
  $$\Delta i_L = \frac{V_s D}{L f_s} = \frac{18 \cdot 0,3}{0,47 \cdot 10^{-3} \cdot 25 \cdot 10^3} = \frac{5,4}{11,75} \approx 0,4596\text{ A}$$
  Kiểm tra CCM: $I_{L,\min} = 3,061 - 0,4596/2 = 2,831\text{ A} > 0$ (thỏa CCM).
- Độ gợn áp đầu ra xấp xỉ:
  $$\Delta V_o = \frac{I_o D}{C f_s} = \frac{2,143 \cdot 0,3}{330 \cdot 10^{-6} \cdot 25 \cdot 10^3} \approx 0,0779\text{ V} = 77,9\text{ mV}$$
- Điện áp khóa của linh kiện:
  - Khóa $S$ (khi ngắt): $v_{S,\max} = V_o \approx 25,71\text{ V}$.
  - Diode $D$ (khi phân cực ngược lúc $S$ đóng): $v_{D,\text{ngược,max}} = V_o \approx 25,71\text{ V}$.

> **Bài cần tự làm (Dạng 2):** **Bài 012, 015, 019**.

---

### Dạng 3 (Bài 021–030): Buck–Boost đảo cực CCM & vẽ đường dòng ở 2 trạng thái

#### 1. Phương pháp giải chuẩn
1. **Điện áp đầu ra có dấu & trị tuyệt đối:** Với quy ước đầu trên ngõ ra dương ($+$), $V_o = -V_s \dfrac{D}{1 - D} < 0$; độ lớn $|V_o| = V_s \dfrac{D}{1 - D}$.
2. **Dòng tải & dòng cuộn cảm trung bình:** $I_o = \dfrac{|V_o|}{R}$ (theo chiều dương tải từ cực $+$ thực ở dưới lên cực $-$ thực ở trên, hay chiều mũi tên trên sơ đồ); $I_{D,\text{tb}} = (1-D)I_L = I_o \implies I_L = \dfrac{I_o}{1-D} = \dfrac{V_s D}{(1-D)^2 R}$.
3. **Độ gợn dòng:** $\Delta i_L = \dfrac{V_s D}{L f_s}$.
4. **Vẽ sơ đồ đường dòng qua khóa và diode ở 2 trạng thái:** Vẽ tách 2 mạch tương đương (Trạng thái 1: $S$ đóng, $D$ tắt; Trạng thái 2: $S$ ngắt, $D$ dẫn), tô đậm và đánh mũi tên rõ vòng dòng điện ở từng trạng thái.

#### 2. Bài mẫu giải chi tiết — **Bài 021**
> **Đề:** Buck–Boost đảo cực lý tưởng CCM: $V_s = 24\text{ V}$, $D = 0,3$, $L = 1,00\text{ mH}$, $C = 220\text{ }\mu\text{F}$, $f_s = 25\text{ kHz}$, $R = 12\text{ }\Omega$. Tính $V_o$ có dấu, $|V_o|, I_o, I_L$ trung bình và $\Delta i_L$; vẽ đường dòng qua khóa và diode ở hai trạng thái.

**Lời giải:**
- Điện áp đầu ra có dấu (cực $+$ quy ước ở đầu trên ngõ ra):
  $$V_o = -V_s \frac{D}{1 - D} = -24 \cdot \frac{0,3}{1 - 0,3} = -\frac{7,2}{0,7} \approx -10,29\text{ V} \implies |V_o| \approx 10,29\text{ V}$$
- Dòng tải trung bình (chạy qua $R$ từ đầu dưới $+$ lên đầu trên $-$):
  $$I_o = \frac{|V_o|}{R} = \frac{10,2857}{12} \approx 0,857\text{ A}$$
- Dòng cuộn cảm trung bình:
  $$I_L = \frac{I_o}{1 - D} = \frac{0,8571}{0,7} \approx 1,224\text{ A}$$
- Độ gợn dòng cuộn cảm:
  $$\Delta i_L = \frac{V_s D}{L f_s} = \frac{24 \cdot 0,3}{1,00 \cdot 10^{-3} \cdot 25 \cdot 10^3} = \frac{7,2}{25} = 0,288\text{ A}$$
  (Kiểm tra CCM: $I_{L,\min} = 1,224 - 0,288/2 = 1,080\text{ A} > 0$).
- **Đường dòng qua khóa và diode ở 2 trạng thái:**

```text
(1) Trạng thái 1 (0 < t < DT): S đóng, D phân cực ngược (tắt)
    Vòng sơ cấp (tích NL vào L): (+) Vs ---> [S đóng] ---> [L xuống] ---> (-) Vs  (iS = iL tăng)
    Vòng thứ cấp (C cấp tải):    C (đầu dưới +) ---> [R] ---> C (đầu trên -)      (iD = 0, iC = -Io)

    (+) ──[ S đóng ]──┬──|<| D (Tắt) ──┬──────┬─── (+) quy ước (âm thực)
     Vs               │                │      │
                      L (iL ↓)         C      R (dòng Io đi lên ↑)
                      │                │      │
    (-) ──────────────┴────────────────┴──────┴─── (-) quy ước (dương thực)

(2) Trạng thái 2 (DT < t < T): S ngắt, D dẫn thuận
    Nguồn bị cắt (iS = 0). Cuộn cảm L xả năng lượng qua D nạp tụ và cấp tải:
    [L xuống] ---> (dây dưới sang phải) ---> [C // R đi lên] ---> [D từ phải sang trái] ---> [L]
    Dòng iD = iL giảm tuyến tính; đầu dưới của C//R nhận dòng vào nên có cực tính (+) thực => Vo < 0.
```

> **Bài cần tự làm (Dạng 3):** **Bài 022, 025, 029**.

---

### Dạng 4 (Bài 031–035): Kiểm tra biên CCM của Buck & tìm $L_{\text{tới hạn}}$

#### 1. Công thức chuẩn
1. $V_o = D V_s$, $I_o = I_L = \dfrac{V_o}{R}$.
2. $\Delta i_L = \dfrac{V_o(1 - D)}{L f_s}$.
3. Dòng cuộn cảm nhỏ nhất: $I_{L,\min} = I_L - \dfrac{\Delta i_L}{2}$.
4. Kết luận: Nếu $I_{L,\min} > 0 \implies$ **CCM**; nếu $I_{L,\min} = 0 \implies$ **tại biên CCM/DCM**; nếu tính ra $I_{L,\min} < 0 \implies$ thực tế làm việc ở **DCM**.
5. $L_{\text{tới hạn}}$ (từ điều kiện $I_{L,\min} = 0$):
   $$L_{\text{tới hạn}} = L_{\min} = \frac{(1 - D)R}{2 f_s}$$

#### 2. Bài mẫu giải chi tiết — **Bài 031**
> **Đề:** Kiểm tra biên CCM của Buck: $V_s = 24\text{ V}$, $D = 0,25$, $L = 1,00\text{ mH}$, $f_s = 20\text{ kHz}$, tải $R = 8\text{ }\Omega$. Tính $\Delta i_L$, dòng tải trung bình, dòng cuộn cảm nhỏ nhất và kết luận CCM/DCM; tìm $L$ tới hạn.

**Lời giải:**
- Điện áp ra & dòng tải trung bình:
  $$V_o = D V_s = 0,25 \cdot 24 = 6,00\text{ V}, \qquad I_o = I_L = \frac{V_o}{R} = \frac{6}{8} = 0,75\text{ A}$$
- Độ gợn dòng cuộn cảm:
  $$\Delta i_L = \frac{V_o(1 - D)}{L f_s} = \frac{6 \cdot (1 - 0,25)}{1,00 \cdot 10^{-3} \cdot 20 \cdot 10^3} = \frac{4,5}{20} = 0,225\text{ A}$$
- Dòng cuộn cảm nhỏ nhất:
  $$I_{L,\min} = I_L - \frac{\Delta i_L}{2} = 0,75 - \frac{0,225}{2} = 0,6375\text{ A}$$
- **Kết luận:** Vì $I_{L,\min} = 0,6375\text{ A} > 0$ nên mạch làm việc ở chế độ **CCM (dòng liên tục)**.
- Điện cảm tới hạn phân cách CCM/DCM:
  $$L_{\text{tới hạn}} = \frac{(1 - D)R}{2 f_s} = \frac{0,75 \cdot 8}{2 \cdot 20 \cdot 10^3} = 1,50 \cdot 10^{-4}\text{ H} = 150\text{ }\mu\text{H} = 0,15\text{ mH}$$
  *(Kiểm tra chéo: $L = 1,00\text{ mH} > L_{\text{tới hạn}} = 0,15\text{ mH} \implies$ đúng CCM).*

> **Bài cần tự làm (Dạng 4):** **Bài 032, 034, 035**.

---

### Dạng 5 (Bài 036–040): Boost – đánh giá dòng liên tục & tải tới hạn

#### 1. Công thức chuẩn
1. Từ mô hình CCM: $V_o = \dfrac{V_s}{1 - D}$, $I_L = \dfrac{V_s}{(1 - D)^2 R}$, $\Delta i_L = \dfrac{V_s D}{L f_s}$.
2. Dòng đáy cuộn cảm (theo mô hình CCM): $I_{L,\min} = I_L - \dfrac{\Delta i_L}{2}$.
3. Tải tới hạn tương ứng (khi $I_{L,\min} = 0$ với $L, D, f_s$ không đổi):
   $$\frac{V_s}{(1 - D)^2 R_{\text{th}}} = \frac{V_s D}{2 L f_s} \implies R_{\text{tới hạn}} = R_{\max} = \frac{2 L f_s}{D(1 - D)^2}$$
   *(Và dòng tải tới hạn tương ứng: $I_{o,\text{tới hạn}} = \dfrac{V_o}{R_{\text{th}}} = \dfrac{V_s D(1 - D)}{2 L f_s}$. Mạch giữ CCM khi $R \le R_{\text{tới hạn}}$ hay $I_o \ge I_{o,\text{tới hạn}}$).*

#### 2. Bài mẫu giải chi tiết — **Bài 036**
> **Đề:** Boost – đánh giá dòng liên tục: $V_s = 18\text{ V}$, $D = 0,35$, $L = 0,56\text{ mH}$, $f_s = 30\text{ kHz}$, $R = 6\text{ }\Omega$. Từ mô hình CCM tính $V_o, I_L$ trung bình và $\Delta i_L$; xác định dòng đáy cuộn cảm và tải tới hạn tương ứng.

**Lời giải:**
- Điện áp ra và dòng cuộn cảm trung bình (mô hình CCM):
  $$V_o = \frac{V_s}{1 - D} = \frac{18}{1 - 0,35} \approx 27,692\text{ V}$$
  $$I_L = \frac{V_s}{(1 - D)^2 R} = \frac{18}{0,65^2 \cdot 6} = \frac{18}{2,535} \approx 7,101\text{ A}$$
- Độ gợn dòng cuộn cảm:
  $$\Delta i_L = \frac{V_s D}{L f_s} = \frac{18 \cdot 0,35}{0,56 \cdot 10^{-3} \cdot 30 \cdot 10^3} = \frac{6,3}{16,8} = 0,375\text{ A}$$
- Dòng đáy cuộn cảm:
  $$I_{L,\min} = I_L - \frac{\Delta i_L}{2} = 7,101 - \frac{0,375}{2} = 6,913\text{ A} > 0 \implies \text{Mạch làm việc ở CCM}$$
- Tải tới hạn tương ứng (tại biên $I_{L,\min} = 0$):
  $$R_{\text{tới hạn}} = \frac{2 L f_s}{D(1 - D)^2} = \frac{2 \cdot 0,56 \cdot 10^{-3} \cdot 30 \cdot 10^3}{0,35 \cdot 0,65^2} = \frac{33,6}{0,147875} \approx 227,22\text{ }\Omega$$
  Dòng tải tới hạn tương ứng: $I_{o,\text{tới hạn}} = \dfrac{V_o}{R_{\text{tới hạn}}} = \dfrac{27,692}{227,22} \approx 0,1219\text{ A}$.

> **Bài cần tự làm (Dạng 5):** **Bài 037, 038, 040**.

---

### Dạng 6 (Bài 041–045): Phân tích gợn của Buck–Boost & giảm gợn áp 30%

#### 1. Công thức chuẩn & lập luận giảm gợn áp
1. $V_o = -V_s \dfrac{D}{1 - D}$, $I_o = \dfrac{|V_o|}{R}$, $I_L = \dfrac{I_o}{1 - D}$, $\Delta i_L = \dfrac{V_s D}{L f_s}$.
2. Gợn áp đầu ra (bỏ qua ESR): $\Delta V_o = \dfrac{I_o D}{C f_s} = \dfrac{|V_o| D}{R C f_s}$.
3. **Phân tích giảm $\Delta V_o$ đi 30%** (tức $\Delta V_{o,\text{mới}} = 0,7\,\Delta V_o$ khi giữ nguyên $V_s, D, R$):
   - Vì $\Delta V_o = \dfrac{|V_o| D}{R C f_s}$ tỉ lệ nghịch với $C$ và $f_s$ (không phụ thuộc $L$ trong mô hình tụ lý tưởng CCM):
   - **Cách 1 (khuyến nghị, giữ nguyên tần số & tổn hao chuyển mạch):** **Tăng điện dung tụ $C$** lên $\dfrac{1}{0,7} \approx 1,429$ lần (tăng thêm $42,9\%$), tức $C_{\text{mới}} = C / 0,7$.
   - **Cách 2:** **Tăng tần số chuyển mạch $f_s$** lên $\dfrac{1}{0,7} \approx 1,429$ lần (tăng thêm $42,9\%$) — đồng thời làm giảm $\Delta i_L$ đi $30\%$, nhưng làm tăng tổn hao chuyển mạch.
   - *(Mở rộng nếu xét thêm ESR $r_C$ thực tế: $\Delta V_{o,\text{ESR}} \approx I_{L,\max} r_C$, khi đó cần giảm $r_C$ hoặc ghép song song tụ để giảm cả phần dung kháng lẫn ESR).*

#### 2. Bài mẫu giải chi tiết — **Bài 041**
> **Đề:** Phân tích gợn của Buck–Boost: $V_s = 28\text{ V}$, $D = 0,3$, $L = 0,68\text{ mH}$, $C = 220\text{ }\mu\text{F}$, $f_s = 30\text{ kHz}$, $R = 10\text{ }\Omega$. Tính điện áp và dòng trung bình, $\Delta i_L$, ước lượng $\Delta V_o$, rồi xác định đại lượng nào cần tăng/giảm để giảm gợn áp 30%.

**Lời giải:**
- Điện áp đầu ra: $V_o = -28 \cdot \dfrac{0,3}{0,7} = -12,00\text{ V}$ ($|V_o| = 12,00\text{ V}$).
- Dòng tải & dòng cuộn cảm trung bình:
  $$I_o = \frac{|V_o|}{R} = \frac{12}{10} = 1,20\text{ A}, \qquad I_L = \frac{I_o}{1 - D} = \frac{1,20}{0,7} \approx 1,714\text{ A}$$
- Độ gợn dòng cuộn cảm:
  $$\Delta i_L = \frac{V_s D}{L f_s} = \frac{28 \cdot 0,3}{0,68 \cdot 10^{-3} \cdot 30 \cdot 10^3} = \frac{8,4}{20,4} \approx 0,4118\text{ A}$$
- Ước lượng độ gợn áp đầu ra (bỏ qua ESR):
  $$\Delta V_o = \frac{I_o D}{C f_s} = \frac{1,20 \cdot 0,3}{220 \cdot 10^{-6} \cdot 30 \cdot 10^3} = \frac{0,36}{6,6} \approx 0,0545\text{ V} = 54,5\text{ mV}$$
- **Để giảm $\Delta V_o$ đi 30%** (còn $\Delta V_{o,\text{mới}} = 0,7 \cdot 54,5 = 38,2\text{ mV}$):
  Từ $\Delta V_o = \dfrac{|V_o| D}{R C f_s}$, giữ nguyên điểm làm việc ($V_s, D, R$):
  - **Tăng $C$** lên $\frac{1}{0,7} \approx 1,429$ lần $\implies C_{\text{mới}} = \frac{220}{0,7} \approx 314,3\text{ }\mu\text{F}$ (cách tối ưu vì không tăng tổn hao chuyển mạch), **hoặc**
  - **Tăng $f_s$** lên $\frac{1}{0,7} \approx 1,429$ lần $\implies f_{s,\text{mới}} = \frac{30}{0,7} \approx 42,86\text{ kHz}$ (hoặc tăng tích $C \cdot f_s$ lên $1,429$ lần). Lưu ý việc thay đổi $L$ không làm thay đổi $\Delta V_o$ lý tưởng ở Buck–Boost CCM.

> **Bài cần tự làm (Dạng 6):** **Bài 042, 043, 045**.

---

### Dạng 7 (Bài 046–050): Lập 2 phương trình trạng thái cho Buck & tìm $M(D)$

#### 1. Trình tự chuẩn (dùng biến trạng thái $i_L, v_o$)
1. **Trạng thái 1 ($S$ đóng, $D_0$ tắt, $0 < t < DT$):**
   $$L\frac{di_L}{dt} = V_s - v_o, \qquad C\frac{dv_o}{dt} = i_L - \frac{v_o}{R}$$
2. **Trạng thái 2 ($S$ ngắt, $D_0$ dẫn, $DT < t < T$):**
   $$L\frac{di_L}{dt} = -v_o, \qquad C\frac{dv_o}{dt} = i_L - \frac{v_o}{R}$$
3. **Áp dụng cân bằng volt–second** (xấp xỉ $v_o \approx V_o$ không đổi trong chu kỳ):
   $$\langle v_L \rangle = (V_s - V_o)D + (-V_o)(1 - D) = 0 \implies V_o = D V_s \implies M(D) = \frac{V_o}{V_s} = D$$
4. **Áp dụng cân bằng điện tích trên tụ:**
   $$\langle i_C \rangle = \left(I_L - \frac{V_o}{R}\right)D + \left(I_L - \frac{V_o}{R}\right)(1 - D) = I_L - \frac{V_o}{R} = 0 \implies I_L = \frac{V_o}{R} = \frac{D V_s}{R}$$
5. **Đối chiếu số với topology Buck:** Thay các thông số đề bài ($V_s, D, L, f_s, R$) để tính giá trị số $M(D), V_o, I_o = I_L, \Delta i_L, I_{L,\min}$ và khẳng định khớp với mô hình Buck CCM.

#### 2. Bài mẫu giải chi tiết — **Bài 046**
> **Đề:** Bộ biến đổi DC–DC lý tưởng CCM với $V_s = 24\text{ V}$, $D = 0,35$, $L = 1,00\text{ mH}$, $f_s = 25\text{ kHz}$, $R = 12\text{ }\Omega$. Lập hai phương trình trạng thái theo trạng thái khóa, áp dụng cân bằng volt–second và cân bằng điện tích để tìm hệ số truyền đạt; đối chiếu với mô hình topology được chỉ định trong đề bài: Buck.

**Lời giải:**
- Chọn biến trạng thái là dòng cuộn cảm $i_L(t)$ và điện áp tụ đầu ra $v_o(t)$.
- **Trạng thái 1 ($S$ đóng, $D_0$ tắt, $0 < t < DT$):**
  $$\begin{cases} L\dfrac{di_L}{dt} = V_s - v_o \\ C\dfrac{dv_o}{dt} = i_L - \dfrac{v_o}{R} \end{cases}$$
- **Trạng thái 2 ($S$ ngắt, $D_0$ dẫn, $DT < t < T$):**
  $$\begin{cases} L\dfrac{di_L}{dt} = -v_o \\ C\dfrac{dv_o}{dt} = i_L - \dfrac{v_o}{R} \end{cases}$$
- **Cân bằng volt–second trên $L$** (với giả thiết $v_o \approx V_o$):
  $$\langle v_L \rangle = (V_s - V_o)D + (-V_o)(1 - D) = 0 \iff D V_s - V_o = 0 \implies M(D) = \frac{V_o}{V_s} = D$$
- **Cân bằng điện tích trên $C$:**
  $$\langle i_C \rangle = I_L - \frac{V_o}{R} = 0 \implies I_L = I_o = \frac{V_o}{R} = \frac{D V_s}{R}$$
- **Đối chiếu với topology Buck bằng số liệu đề bài:**
  - Hệ số truyền đạt: $M(D) = D = 0,35 \implies V_o = 0,35 \cdot 24 = 8,40\text{ V}$.
  - Dòng trung bình: $I_L = I_o = \dfrac{8,40}{12} = 0,70\text{ A}$.
  - Độ gợn dòng: $\Delta i_L = \dfrac{V_o(1 - D)}{L f_s} = \dfrac{8,40 \cdot 0,65}{1,00\cdot 10^{-3} \cdot 25\cdot 10^3} = 0,2184\text{ A}$.
  - $I_{L,\min} = 0,70 - 0,2184/2 = 0,5908\text{ A} > 0 \implies$ thỏa CCM, hoàn toàn phù hợp mô hình Buck chuẩn.

> **Bài cần tự làm (Dạng 7):** **Bài 047, 048, 050**.

---

## CHƯƠNG 2. BÀI TẬP BỘ NGHỊCH LƯU DC–AC (Bài 051–100)

### Dạng 8 (Bài 051–060): Cầu H một pha điều khiển sóng vuông bipolar

#### 1. Công thức chuẩn
1. **Mức điện áp đầu ra $u_{AB}$:** 2 mức $+V_{dc}$ và $-V_{dc}$.
2. **Trị hiệu dụng điện áp đầu ra:** $V_{o,\text{rms}} = V_{dc}$.
3. **Thành phần cơ bản (hài bậc 1):**
   $$V_{1,m} = \frac{4 V_{dc}}{\pi} \implies V_{1,\text{rms}} = \frac{2\sqrt{2}}{\pi} V_{dc} \approx 0,9003\,V_{dc}$$
4. **Trở kháng tải ở hài bậc $n$ ($n = 1, 3, 5\dots$):**
   $$\omega_1 = 2\pi f_1, \qquad |Z_n| = \sqrt{R^2 + (n \omega_1 L)^2}$$
5. **Dòng cơ bản RMS và dòng hài bậc 3, bậc 5:**
   $$I_{1,\text{rms}} = \frac{V_{1,\text{rms}}}{|Z_1|}, \qquad V_{n,\text{rms}} = \frac{V_{1,\text{rms}}}{n}, \qquad I_{n,\text{rms}} = \frac{V_{n,\text{rms}}}{|Z_n|} \quad \big(I_{n,m} = \sqrt{2}\,I_{n,\text{rms}}\big)$$

#### 2. Bài mẫu giải chi tiết — **Bài 051**
> **Đề:** Cầu H một pha điều khiển sóng vuông bipolar: $V_{dc} = 220\text{ V}$, $f_1 = 50\text{ Hz}$, tải nối tiếp $R = 8\text{ }\Omega$, $L = 15\text{ mH}$. Xác định mức điện áp đầu ra, trị hiệu dụng điện áp, thành phần cơ bản RMS và dòng cơ bản RMS; tính độ lớn dòng các hài bậc 3 và 5 từ trở kháng tải.

**Lời giải:**
- **Mức điện áp đầu ra:** Khi $(S_1, S_2)$ dẫn thì $u_{AB} = +220\text{ V}$; khi $(S_3, S_4)$ dẫn thì $u_{AB} = -220\text{ V}$ $\implies$ 2 mức $\pm 220\text{ V}$.
- **Trị hiệu dụng điện áp đầu ra:** $V_{o,\text{rms}} = V_{dc} = 220\text{ V}$.
- **Thành phần cơ bản RMS:**
  $$V_{1,\text{rms}} = \frac{2\sqrt{2}}{\pi} V_{dc} = \frac{2\sqrt{2}}{\pi} \cdot 220 \approx 198,07\text{ V}$$
- **Tần số góc cơ bản:** $\omega_1 = 2\pi f_1 = 2\pi \cdot 50 = 100\pi \approx 314,16\text{ rad/s}$.
- **Dòng cơ bản RMS:**
  $$|Z_1| = \sqrt{R^2 + (\omega_1 L)^2} = \sqrt{8^2 + (314,16 \cdot 0,015)^2} = \sqrt{64 + 4,7124^2} \approx 9,285\text{ }\Omega$$
  $$I_{1,\text{rms}} = \frac{V_{1,\text{rms}}}{|Z_1|} = \frac{198,07}{9,285} \approx 21,33\text{ A}$$
- **Độ lớn dòng hài bậc 3 ($n = 3$):**
  $$V_{3,\text{rms}} = \frac{V_{1,\text{rms}}}{3} = \frac{198,07}{3} \approx 66,02\text{ V}, \qquad |Z_3| = \sqrt{8^2 + (3 \cdot 4,7124)^2} = \sqrt{64 + 14,137^2} \approx 16,244\text{ }\Omega$$
  $$I_{3,\text{rms}} = \frac{V_{3,\text{rms}}}{|Z_3|} = \frac{66,02}{16,244} \approx 4,065\text{ A} \quad (\text{biên độ đỉnh } I_{3,m} = \sqrt{2}\cdot 4,065 \approx 5,75\text{ A})$$
- **Độ lớn dòng hài bậc 5 ($n = 5$):**
  $$V_{5,\text{rms}} = \frac{V_{1,\text{rms}}}{5} = \frac{198,07}{5} \approx 39,61\text{ V}, \qquad |Z_5| = \sqrt{8^2 + (5 \cdot 4,7124)^2} = \sqrt{64 + 23,562^2} \approx 24,883\text{ }\Omega$$
  $$I_{5,\text{rms}} = \frac{V_{5,\text{rms}}}{|Z_5|} = \frac{39,61}{24,883} \approx 1,592\text{ A} \quad (\text{biên độ đỉnh } I_{5,m} = \sqrt{2}\cdot 1,592 \approx 2,25\text{ A})$$

> **Bài cần tự làm (Dạng 8):** **Bài 052, 055, 060**.

---

### Dạng 9 (Bài 061–070): Cầu H một pha SinPWM tuyến tính ($M \le 1$) & vẽ giản đồ

#### 1. Công thức chuẩn & lưu ý vẽ giản đồ
1. **Điện áp cơ bản RMS (cầu H bipolar, vùng tuyến tính $M \le 1$):**
   $$V_{1,m} = M V_{dc} \implies V_{1,\text{rms}} = \frac{M V_{dc}}{\sqrt{2}}$$
2. **Trở kháng cơ bản & góc lệch pha:**
   $$\omega_1 = 2\pi f_1, \qquad |Z_1| = \sqrt{R^2 + (\omega_1 L)^2}, \qquad \varphi_1 = \arctan\left(\frac{\omega_1 L}{R}\right)$$
3. **Dòng cơ bản RMS:** $I_{1,\text{rms}} = \dfrac{V_{1,\text{rms}}}{|Z_1|}$ (dòng $i_1$ trễ pha sau áp $v_1$ góc $\varphi_1$).
4. **Tỉ số tần số:** $m_f = \dfrac{f_c}{f_1}$. *(Lưu ý: nếu $m_f$ không nguyên như ở Bài 063 [$m_f=37,5$] hay Bài 065 [$m_f=66,67$] thì gọi là **điều chế không đồng bộ**).*
5. **Cách vẽ giản đồ sóng tham chiếu và sóng mang:**
   - Vẽ sóng mang tam giác $u_{\text{tri}}$ biên độ chuẩn hóa $[-1, +1]$, chu kỳ $T_c = 1/f_c$.
   - Vẽ sóng sin tham chiếu $u_{\text{đk}} = M \sin(\omega_1 t)$ (biên độ $[-M, +M]$ nằm gọn trong $[-1, +1]$ vì $M \le 1$), chu kỳ $T_1 = 1/f_1$ (ghi chú có $m_f$ chu kỳ sóng mang trong $1\,T_1$).
   - Vẽ thêm hàng xung kích $S_1 = S_2$ bên dưới: mức $1$ khi $u_{\text{đk}} > u_{\text{tri}}$, mức $0$ khi $u_{\text{đk}} < u_{\text{tri}}$; và áp ra $u_{AB} \in \{+V_{dc}, -V_{dc}\}$.

#### 2. Bài mẫu giải chi tiết — **Bài 061**
> **Đề:** Cầu H một pha SinPWM tuyến tính: $V_{dc} = 300\text{ V}$, $M = 0,65$, $f_1 = 50\text{ Hz}$, $f_c = 2,0\text{ kHz}$, tải $R = 2\text{ }\Omega$ và $L = 12\text{ mH}$. Tính điện áp cơ bản RMS theo quy ước cầu H bipolar, dòng cơ bản RMS và góc lệch pha; xác định $m_f$ và vẽ giản đồ sóng tham chiếu, sóng mang.

**Lời giải:**
- **Điện áp cơ bản RMS (cầu H bipolar, $M = 0,65 \le 1$):**
  $$V_{1,m} = M V_{dc} = 0,65 \cdot 300 = 195\text{ V} \implies V_{1,\text{rms}} = \frac{195}{\sqrt{2}} \approx 137,89\text{ V}$$
- **Trở kháng cơ bản và góc lệch pha:**
  $$\omega_1 = 2\pi \cdot 50 = 100\pi \approx 314,16\text{ rad/s}, \qquad X_1 = \omega_1 L = 314,16 \cdot 0,012 \approx 3,770\text{ }\Omega$$
  $$|Z_1| = \sqrt{2^2 + 3,770^2} \approx 4,268\text{ }\Omega, \qquad \varphi_1 = \arctan\left(\frac{3,770}{2}\right) \approx 62,05^\circ$$
- **Dòng cơ bản RMS:**
  $$I_{1,\text{rms}} = \frac{V_{1,\text{rms}}}{|Z_1|} = \frac{137,89}{4,268} \approx 32,31\text{ A} \quad (\text{trễ pha sau } v_1 \text{ góc } 62,05^\circ)$$
- **Tỷ số tần số:**
  $$m_f = \frac{f_c}{f_1} = \frac{2000}{50} = 40 \quad (T_1 = 20\text{ ms},\; T_c = 0,5\text{ ms})$$
- **Giản đồ sóng tham chiếu, sóng mang và xung kích (minh họa vùng $\theta \in [0, 2\pi]$, $m_f = 40$):**

```text
+1.0 |  /\    /\    /\    /\    /\    /\    /\    /\     <-- Sóng mang utri (±1, fc = 2 kHz, Tc = 0,5 ms)
+0.65| /  \../--\../--\../  \  /  \  /  \  /  \  /  \    <-- Sóng tham chiếu uđk = 0,65 sin(100πt)
   0 |/----\/----\/----\/----\/----\/----\/----\/----\---> t (T1 = 20 ms, có mf = 40 chu kỳ Tc)
-0.65|                        \    /\    /\    /\    /
-1.0 |                         \__/  \__/  \__/  \__/

S1=S2|  _   ___   ___   ___   _     _     _     _        (S1=S2=1 khi uđk > utri; =0 khi uđk < utri)
(uAB)|_| |_|   |_|   |_|   |_| |___| |___| |___| |___    (+300 V khi S1=S2=1; -300 V khi S1=S2=0)
     0              5 ms      10 ms       15 ms     20 ms
```

> **Bài cần tự làm (Dạng 9):** **Bài 062, 063** *(lưu ý $m_f = 37,5$ không đồng bộ)*, **069**.

---

### Dạng 10 (Bài 071–080): Thành phần cơ bản điện áp nghịch lưu 1 pha cấp tải RL

#### 1. Công thức chuẩn
1. $\omega_1 = 2\pi f_1$, $X_1 = \omega_1 L$.
2. $|Z_1| = \sqrt{R^2 + X_1^2}$.
3. Góc lệch pha: $\varphi_1 = \arctan\left(\dfrac{X_1}{R}\right)$.
4. Dòng cơ bản RMS: $I_{1,\text{rms}} = \dfrac{V_{1,\text{rms}}}{|Z_1|}$.
5. Công suất tác dụng cơ bản: $P_1 = I_{1,\text{rms}}^2 R = V_{1,\text{rms}} I_{1,\text{rms}} \cos\varphi_1$.
6. Hệ số công suất cơ bản: $\cos\varphi_1 = \dfrac{R}{|Z_1|}$.

#### 2. Bài mẫu giải chi tiết — **Bài 071**
> **Đề:** Thành phần cơ bản của điện áp nghịch lưu một pha có trị RMS $230\text{ V}$ tại $50\text{ Hz}$ cấp tải RL nối tiếp $R = 3\text{ }\Omega$, $L = 12\text{ mH}$. Tính $|Z_1|$, góc $\varphi_1$, $I_1$ RMS, công suất tác dụng cơ bản và hệ số công suất cơ bản.

**Lời giải:**
- Tần số góc & cảm kháng cơ bản:
  $$\omega_1 = 2\pi \cdot 50 = 100\pi \approx 314,16\text{ rad/s}, \qquad X_1 = \omega_1 L = 314,16 \cdot 0,012 \approx 3,770\text{ }\Omega$$
- Tổng trở cơ bản:
  $$|Z_1| = \sqrt{R^2 + X_1^2} = \sqrt{3^2 + 3,770^2} \approx 4,818\text{ }\Omega$$
- Góc lệch pha $\varphi_1$:
  $$\varphi_1 = \arctan\left(\frac{3,770}{3}\right) \approx 51,49^\circ \quad (\text{dòng } I_1 \text{ trễ pha sau } V_1)$$
- Dòng điện cơ bản RMS:
  $$I_{1,\text{rms}} = \frac{V_{1,\text{rms}}}{|Z_1|} = \frac{230}{4,818} \approx 47,74\text{ A}$$
- Công suất tác dụng cơ bản:
  $$P_1 = I_{1,\text{rms}}^2 R = 47,739^2 \cdot 3 \approx 6836,9\text{ W} \approx 6,84\text{ kW}$$
- Hệ số công suất cơ bản:
  $$\cos\varphi_1 = \frac{R}{|Z_1|} = \frac{3}{4,818} \approx 0,6227 \quad (\text{chậm sau})$$

> **Bài cần tự làm (Dạng 10):** **Bài 072, 074, 080**.

---

### Dạng 11 (Bài 081–090): Nghịch lưu áp ba pha two-level six-step, tải Y trung tính cô lập

#### 1. Công thức chuẩn
1. **Điện áp dây cơ bản RMS:** $V_{\text{dây},1,\text{rms}} = \dfrac{\sqrt{6}}{\pi} V_{dc} \approx 0,7797\,V_{dc}$.
2. **Điện áp pha cơ bản RMS:** $V_{\text{pha},1,\text{rms}} = \dfrac{\sqrt{2}}{\pi} V_{dc} \approx 0,4502\,V_{dc} = \dfrac{V_{\text{dây},1,\text{rms}}}{\sqrt{3}}$.
3. **Dòng pha cơ bản RMS:** $|Z_1| = \sqrt{R^2 + (2\pi f_1 L)^2}$, $I_{\text{pha},1,\text{rms}} = \dfrac{V_{\text{pha},1,\text{rms}}}{|Z_1|}$.
4. **Bảng 6 trạng thái điện áp cực & các mức điện áp pha trong 1 chu kỳ:** Dùng bảng 6 bước chuẩn (`101`, `100`, `110`, `010`, `011`, `001`), ghi rõ $v_{AO}, v_{BO}, v_{CO} \in \{\pm V_{dc}/2\}$, $v_{nO} \in \{\pm V_{dc}/6\}$, và mức áp pha $v_A \in \{+\frac{V_{dc}}{3}, +\frac{2V_{dc}}{3}, +\frac{V_{dc}}{3}, -\frac{V_{dc}}{3}, -\frac{2V_{dc}}{3}, -\frac{V_{dc}}{3}\}$.

#### 2. Bài mẫu giải chi tiết — **Bài 081**
> **Đề:** Nghịch lưu áp ba pha two-level six-step, tải sao cân bằng trung tính cô lập: $V_{dc} = 540\text{ V}$, $f_1 = 50\text{ Hz}$, mỗi pha $R = 2\text{ }\Omega$, $L = 12\text{ mH}$. Tính điện áp dây cơ bản RMS, điện áp pha cơ bản RMS, dòng pha cơ bản RMS; lập bảng 6 trạng thái điện áp cực (điện áp pha – trung tính nguồn) và xác định mức điện áp pha trong một chu kỳ.

**Lời giải:**
- **Điện áp dây cơ bản RMS:**
  $$V_{\text{dây},1,\text{rms}} = \frac{\sqrt{6}}{\pi} V_{dc} = \frac{\sqrt{6}}{\pi} \cdot 540 \approx 421,04\text{ V}$$
- **Điện áp pha cơ bản RMS:**
  $$V_{\text{pha},1,\text{rms}} = \frac{\sqrt{2}}{\pi} V_{dc} = \frac{\sqrt{2}}{\pi} \cdot 540 \approx 243,09\text{ V} \quad \left(= \frac{421,04}{\sqrt{3}}\right)$$
- **Dòng pha cơ bản RMS:**
  $$\omega_1 = 2\pi \cdot 50 \approx 314,16\text{ rad/s}, \qquad |Z_1| = \sqrt{2^2 + (314,16 \cdot 0,012)^2} = \sqrt{4 + 3,770^2} \approx 4,268\text{ }\Omega$$
  $$I_{\text{pha},1,\text{rms}} = \frac{V_{\text{pha},1,\text{rms}}}{|Z_1|} = \frac{243,09}{4,268} \approx 56,96\text{ A}$$
- **Bảng 6 trạng thái điện áp cực (so với trung tính nguồn $O$, với $V_{dc}/2 = 270\text{ V}$) và điện áp pha ($v_A = \frac{2v_{AO}-v_{BO}-v_{CO}}{3}$):**

| Bước ($\omega t$) | $S_A S_B S_C$ | Khóa kích | $v_{AO}$ (V) | $v_{BO}$ (V) | $v_{CO}$ (V) | $v_{nO}$ (V) | $v_A$ (V) | $v_B$ (V) | $v_C$ (V) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| I ($0^\circ\text{–}60^\circ$) | `101` | $S_1,S_6,S_5$ | $+270$ | $-270$ | $+270$ | $+90$ | $+180$ | $-360$ | $+180$ |
| II ($60^\circ\text{–}120^\circ$) | `100` | $S_1,S_6,S_2$ | $+270$ | $-270$ | $-270$ | $-90$ | $+360$ | $-180$ | $-180$ |
| III ($120^\circ\text{–}180^\circ$) | `110` | $S_1,S_3,S_2$ | $+270$ | $+270$ | $-270$ | $+90$ | $+180$ | $+180$ | $-360$ |
| IV ($180^\circ\text{–}240^\circ$) | `010` | $S_4,S_3,S_2$ | $-270$ | $+270$ | $-270$ | $-90$ | $-180$ | $+360$ | $-180$ |
| V ($240^\circ\text{–}300^\circ$) | `011` | $S_4,S_3,S_5$ | $-270$ | $+270$ | $+270$ | $+90$ | $-360$ | $+180$ | $+180$ |
| VI ($300^\circ\text{–}360^\circ$) | `001` | $S_4,S_6,S_5$ | $-270$ | $-270$ | $+270$ | $-90$ | $-180$ | $-180$ | $+360$ |

- **Các mức điện áp pha trong một chu kỳ:** Mỗi điện áp pha ($v_A, v_B, v_C$) có dạng bậc thang 6 bước với 4 mức giá trị: $\pm \frac{V_{dc}}{3} = \pm 180\text{ V}$ và $\pm \frac{2V_{dc}}{3} = \pm 360\text{ V}$ (cụ thể $v_A$ đi qua: $+180 \to +360 \to +180 \to -180 \to -360 \to -180\text{ V}$).

> **Bài cần tự làm (Dạng 11):** **Bài 082, 085, 090**.

---

### Dạng 12 (Bài 091–100): Nghịch lưu áp ba pha SinPWM, tải sao cân bằng & vẽ giản đồ

#### 1. Công thức chuẩn
1. **Điện áp pha cơ bản RMS (vùng tuyến tính $M \le 1$):**
   $$V_{\text{pha},1,m} = M \frac{V_{dc}}{2} \implies V_{\text{pha},1,\text{rms}} = \frac{M V_{dc}}{2\sqrt{2}} \approx 0,3536\,M V_{dc}$$
2. **Điện áp dây cơ bản RMS:**
   $$V_{\text{dây},1,\text{rms}} = \sqrt{3}\,V_{\text{pha},1,\text{rms}} = \frac{\sqrt{3} M V_{dc}}{2\sqrt{2}} \approx 0,6124\,M V_{dc}$$
3. **Tổng trở pha, góc lệch pha & dòng pha cơ bản RMS:**
   $$|Z_1| = \sqrt{R_{\text{pha}}^2 + (2\pi f_1 L_{\text{pha}})^2}, \qquad \varphi_1 = \arctan\left(\frac{2\pi f_1 L_{\text{pha}}}{R_{\text{pha}}}\right), \qquad I_{\text{pha},1,\text{rms}} = \frac{V_{\text{pha},1,\text{rms}}}{|Z_1|}$$
4. **Vẽ giản đồ 3 sóng tham chiếu lệch $120^\circ$ & xung nhánh A:**
   - Vẽ sóng mang tam giác chung $u_{\text{tri}} \in [-1, +1]$ tần số $f_c = m_f f_1$.
   - Vẽ 3 sóng sin tham chiếu biên độ $M$: $u_{\text{đk}A} = M\sin(\theta)$, $u_{\text{đk}B} = M\sin(\theta - 120^\circ)$, $u_{\text{đk}C} = M\sin(\theta + 120^\circ)$.
   - Vẽ xung nhánh A ($S_1 = [u_{\text{đk}A} > u_{\text{tri}}]$, $S_4 = \bar{S}_1$): xung rộng nhất quanh đỉnh dương của pha A ($\theta = 90^\circ$) và hẹp nhất quanh đỉnh âm ($\theta = 270^\circ$).

#### 2. Bài mẫu giải chi tiết — **Bài 091**
> **Đề:** Nghịch lưu áp ba pha SinPWM, tải sao cân bằng: $V_{dc} = 600\text{ V}$, $M = 0,7$, $f_1 = 50\text{ Hz}$, $m_f = 15$ (sóng mang đồng bộ), $R_{\text{pha}} = 1,5\text{ }\Omega$, $L_{\text{pha}} = 12\text{ mH}$. Tính điện áp pha cơ bản RMS, điện áp dây cơ bản RMS, dòng pha cơ bản RMS và góc $\varphi$; vẽ giản đồ tín hiệu tham chiếu ba pha lệch $120^\circ$ cùng xung nhánh A.

**Lời giải:**
- **Điện áp pha cơ bản RMS ($M = 0,7 \le 1$):**
  $$V_{\text{pha},1,m} = M \frac{V_{dc}}{2} = 0,7 \cdot 300 = 210\text{ V} \implies V_{\text{pha},1,\text{rms}} = \frac{210}{\sqrt{2}} \approx 148,49\text{ V}$$
- **Điện áp dây cơ bản RMS:**
  $$V_{\text{dây},1,\text{rms}} = \sqrt{3} \cdot 148,49 \approx 257,20\text{ V} \quad (\text{hay } 0,6124 \cdot 0,7 \cdot 600 = 257,2\text{ V})$$
- **Tổng trở pha và góc lệch pha $\varphi_1$:**
  $$\omega_1 = 2\pi \cdot 50 \approx 314,16\text{ rad/s}, \qquad X_1 = 314,16 \cdot 0,012 \approx 3,770\text{ }\Omega$$
  $$|Z_1| = \sqrt{1,5^2 + 3,770^2} \approx 4,057\text{ }\Omega, \qquad \varphi_1 = \arctan\left(\frac{3,770}{1,5}\right) \approx 68,30^\circ$$
- **Dòng pha cơ bản RMS:**
  $$I_{\text{pha},1,\text{rms}} = \frac{V_{\text{pha},1,\text{rms}}}{|Z_1|} = \frac{148,49}{4,057} \approx 36,60\text{ A}$$
- **Giản đồ 3 tín hiệu tham chiếu lệch $120^\circ$ và xung nhánh A ($m_f = 15$, $f_c = 750\text{ Hz}$, $T_1 = 20\text{ ms}$):**

```text
+1.0 | /\  /\  /\  /\  /\  /\  /\  /\  /\  /\  /\  /\  /\  /\  /\   <-- utri (±1, mf = 15 chu kỳ/T1)
+0.7 |  .--A--.           .--C--.           .--B--.                 <-- biên độ M = 0,7
   0 |-/-------\---------/-------\---------/-------\---------/-----> θ (0° -> 360°, T1 = 20 ms)
-0.7 |          '--B--'           '--A--'           '--C--'
-1.0 |/  \/  \/  \/  \/  \/  \/  \/  \/  \/  \/  \/  \/  \/  \/  \
     0°       90°       180°      270°      360°
Xung nhánh A (S1 = 1 khi uđkA > utri; S4 = 1 - S1):
S1   |  _  ___  ____  ___  _   _   _   _   _   _   _   _   _  _
     |_| |_|  |_|   |_|  |_| |_| |_| |_| |_| |_| |_| |_| |_| |_| |_
     (Xung rộng dần quanh 90° khi uđkA = +0,7; hẹp dần quanh 270° khi uđkA = -0,7)
```

> **Bài cần tự làm (Dạng 12):** **Bài 092, 095, 100**.

---

# PHỤ LỤC: BẢNG ĐÁP SỐ THAM KHẢO CHO ĐỦ 100 BÀI TẬP (001–100)

*(Toàn bộ đáp số dưới đây đã được tính kiểm chứng bằng Python để bạn tự luyện bất kỳ câu nào trong 100 bài và đối chiếu ngay kết quả.)*

### A. Đáp số Chương 1: DC–DC (Bài 001–050)

**1. Bài 001–010 (Buck CCM):**

| Bài | $V_o$ (V) | $I_o = I_L$ (A) | $\Delta i_L$ (A) | $I_{L,\min}$ (A) | $\Delta V_o$ (mV) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **001** | $9,00$ | $0,750$ | $0,1534$ | $0,673$ | $4,36$ |
| **002** | $16,80$ | $2,100$ | $0,2912$ | $1,954$ | $4,41$ |
| **003** | $9,60$ | $2,400$ | $0,2118$ | $2,294$ | $1,41$ |
| **004** | $12,00$ | $0,800$ | $0,0970$ | $0,752$ | $2,69$ |
| **005** | $17,60$ | $2,933$ | $0,1584$ | $2,854$ | $1,80$ |
| **006** | $12,60$ | $1,260$ | $0,2205$ | $1,150$ | $13,78$ |
| **007** | $12,60$ | $2,520$ | $0,2415$ | $2,399$ | $2,61$ |
| **008** | $30,00$ | $1,500$ | $0,1481$ | $1,426$ | $1,87$ |
| **009** | $6,00$ | $0,600$ | $0,0756$ | $0,562$ | $0,80$ |
| **010** | $36,00$ | $2,000$ | $0,0769$ | $1,962$ | $1,60$ |

**2. Bài 011–020 (Boost CCM):**

| Bài | $V_o$ (V) | $I_o = I_{D,\text{tb}}$ (A) | $I_L$ (A) | $\Delta i_L$ (A) | $\Delta V_o$ (mV) | $v_{S,\max}=v_{D,\max}$ (V) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **011** | $25,71$ | $2,143$ | $3,061$ | $0,4596$ | $77,92$ | $25,71$ |
| **012** | $40,00$ | $2,000$ | $3,333$ | $0,3200$ | $121,21$ | $40,00$ |
| **013** | $48,00$ | $2,000$ | $2,667$ | $0,1500$ | $83,33$ | $48,00$ |
| **014** | $96,00$ | $3,200$ | $6,400$ | $0,5455$ | $800,00$ | $96,00$ |
| **015** | $30,00$ | $3,750$ | $9,375$ | $0,4364$ | $95,74$ | $30,00$ |
| **016** | $46,15$ | $3,077$ | $4,734$ | $0,3659$ | $139,86$ | $46,15$ |
| **017** | $36,36$ | $3,636$ | $6,612$ | $0,3571$ | $110,19$ | $36,36$ |
| **018** | $52,50$ | $1,875$ | $2,344$ | $0,1867$ | $150,00$ | $52,50$ |
| **019** | $35,56$ | $5,926$ | $13,169$ | $0,3761$ | $79,88$ | $35,56$ |
| **020** | $85,71$ | $2,143$ | $3,061$ | $0,1364$ | $107,14$ | $85,71$ |

**3. Bài 021–030 (Buck–Boost đảo cực CCM):**

| Bài | $V_o$ có dấu (V) | $|V_o|$ (V) | $I_o$ (A) | $I_L$ (A) | $\Delta i_L$ (A) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **021** | $-10,29$ | $10,29$ | $0,857$ | $1,224$ | $0,2880$ |
| **022** | $-24,00$ | $24,00$ | $1,333$ | $2,222$ | $0,3200$ |
| **023** | $-16,00$ | $16,00$ | $0,800$ | $1,067$ | $0,1364$ |
| **024** | $-20,00$ | $20,00$ | $2,000$ | $4,000$ | $0,3571$ |
| **025** | $-45,00$ | $45,00$ | $3,000$ | $7,500$ | $1,0976$ |
| **026** | $-8,08$ | $8,08$ | $1,346$ | $2,071$ | $0,2991$ |
| **027** | $-34,36$ | $34,36$ | $1,432$ | $2,603$ | $0,3000$ |
| **028** | $-7,00$ | $7,00$ | $0,875$ | $1,094$ | $0,1373$ |
| **029** | $-61,11$ | $61,11$ | $2,037$ | $4,527$ | $0,4074$ |
| **030** | $-12,00$ | $12,00$ | $1,333$ | $2,222$ | $0,3830$ |

**4. Bài 031–035 (Biên CCM của Buck):**

| Bài | $V_o$ (V) | $\Delta i_L$ (A) | $I_o$ (A) | $I_{L,\min}$ (A) | Kết luận | $L_{\text{tới hạn}}$ ($\mu\text{H}$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **031** | $6,00$ | $0,2250$ | $0,750$ | $0,6375$ | CCM | $150,00$ |
| **032** | $14,40$ | $0,3176$ | $1,200$ | $1,0412$ | CCM | $90,00$ |
| **033** | $14,40$ | $0,2688$ | $0,900$ | $0,7656$ | CCM | $224,00$ |
| **034** | $10,00$ | $0,2128$ | $2,000$ | $1,8936$ | CCM | $25,00$ |
| **035** | $12,00$ | $0,1455$ | $0,480$ | $0,4073$ | CCM | $333,33$ |

**5. Bài 036–040 (Boost – dòng liên tục & tải tới hạn):**

| Bài | $V_o$ (V) | $I_L$ (A) | $\Delta i_L$ (A) | $I_{L,\min}$ (A) | $R_{\text{tới hạn}}$ ($\Omega$) | $I_{o,\text{tới hạn}}$ (A) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **036** | $27,69$ | $7,101$ | $0,3750$ | $6,913$ | $227,22$ | $0,1219$ |
| **037** | $43,64$ | $7,934$ | $0,2927$ | $7,788$ | $542,15$ | $0,0805$ |
| **038** | $42,67$ | $4,741$ | $0,2667$ | $4,607$ | $426,67$ | $0,1000$ |
| **039** | $80,00$ | $8,000$ | $0,2778$ | $7,861$ | $1152,00$ | $0,0694$ |
| **040** | $30,00$ | $18,750$ | $0,3636$ | $18,568$ | $412,50$ | $0,0727$ |

**6. Bài 041–045 (Phân tích gợn Buck–Boost & giảm 30% $\Delta V_o$):**

| Bài | $V_o$ (V) | $I_o$ (A) | $I_L$ (A) | $\Delta i_L$ (A) | $\Delta V_o$ (mV) | Tăng $C$ lên ($\mu\text{F}$) hoặc tăng $f_s$ lên (kHz) |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **041** | $-12,00$ | $1,200$ | $1,714$ | $0,4118$ | $54,55$ | $C_{\text{mới}} = 314,3\;\mu\text{F}$ hoặc $f_{s,\text{mới}} = 42,86\text{ kHz}$ |
| **042** | $-28,00$ | $1,556$ | $2,593$ | $0,3200$ | $118,52$ | $C_{\text{mới}} = 214,3\;\mu\text{F}$ hoặc $f_{s,\text{mới}} = 50,00\text{ kHz}$ |
| **043** | $-16,00$ | $2,667$ | $5,333$ | $0,4103$ | $56,74$ | $C_{\text{mới}} = 671,4\;\mu\text{F}$ hoặc $f_{s,\text{mới}} = 71,43\text{ kHz}$ |
| **044** | $-18,00$ | $0,750$ | $1,000$ | $0,2455$ | $75,00$ | $C_{\text{mới}} = 142,9\;\mu\text{F}$ hoặc $f_{s,\text{mới}} = 35,71\text{ kHz}$ |
| **045** | $-36,00$ | $4,500$ | $11,250$ | $0,4390$ | $204,55$ | $C_{\text{mới}} = 471,4\;\mu\text{F}$ hoặc $f_{s,\text{mới}} = 57,14\text{ kHz}$ |

**7. Bài 046–050 (Phương trình trạng thái Buck & đối chiếu số):**

| Bài | $M(D) = D$ | $V_o$ (V) | $I_L = I_o$ (A) | $\Delta i_L$ (A) | $I_{L,\min}$ (A) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **046** | $0,35$ | $8,40$ | $0,700$ | $0,2184$ | $0,5908$ |
| **047** | $0,50$ | $18,00$ | $1,200$ | $0,1500$ | $1,1250$ |
| **048** | $0,25$ | $12,00$ | $0,600$ | $0,1111$ | $0,5444$ |
| **049** | $0,60$ | $10,80$ | $1,350$ | $0,1838$ | $1,2581$ |
| **050** | $0,40$ | $12,00$ | $1,200$ | $0,2509$ | $1,0746$ |

---

### B. Đáp số Chương 2: DC–AC (Bài 051–100)

**8. Bài 051–060 (Cầu H 1 pha sóng vuông bipolar):**

| Bài | Mức áp (V) | $V_{o,\text{rms}}$ (V) | $V_{1,\text{rms}}$ (V) | $I_{1,\text{rms}}$ (A) | $I_{3,\text{rms}}$ / Đỉnh (A) | $I_{5,\text{rms}}$ / Đỉnh (A) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **051** | $\pm 220$ | $220$ | $198,07$ | $21,33$ | $4,065$ / $5,748$ | $1,592$ / $2,251$ |
| **052** | $\pm 300$ | $300$ | $270,09$ | $19,06$ | $3,516$ / $4,973$ | $1,365$ / $1,931$ |
| **053** | $\pm 180$ | $180$ | $162,06$ | $23,93$ | $4,835$ / $6,838$ | $1,928$ / $2,726$ |
| **054** | $\pm 280$ | $280$ | $252,09$ | $22,97$ | $4,985$ / $7,049$ | $2,039$ / $2,883$ |
| **055** | $\pm 240$ | $240$ | $216,08$ | $13,79$ | $3,561$ / $5,035$ | $1,592$ / $2,252$ |
| **056** | $\pm 360$ | $360$ | $324,11$ | $15,08$ | $3,496$ / $4,944$ | $1,471$ / $2,080$ |
| **057** | $\pm 200$ | $200$ | $180,06$ | $32,18$ | $6,634$ / $9,382$ | $2,663$ / $3,766$ |
| **058** | $\pm 320$ | $320$ | $288,10$ | $16,29$ | $3,466$ / $4,902$ | $1,407$ / $1,990$ |
| **059** | $\pm 250$ | $250$ | $225,08$ | $22,89$ | $5,035$ / $7,121$ | $2,070$ / $2,928$ |
| **060** | $\pm 400$ | $400$ | $360,13$ | $13,48$ | $3,181$ / $4,498$ | $1,350$ / $1,909$ |

**9. Bài 061–070 (Cầu H 1 pha SinPWM tuyến tính):**

| Bài | $V_{1,\text{rms}}$ (V) | $|Z_1|$ ($\Omega$) | $I_{1,\text{rms}}$ (A) | $\varphi_1$ ($^\circ$) | $m_f = f_c/f_1$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **061** | $137,89$ | $4,268$ | $32,31$ | $62,05^\circ$ | $40$ |
| **062** | $203,65$ | $6,927$ | $29,40$ | $54,73^\circ$ | $50$ |
| **063** | $141,42$ | $5,389$ | $26,24$ | $21,91^\circ$ | $37,5$ (không đồng bộ) |
| **064** | $140,01$ | $4,344$ | $32,23$ | $46,32^\circ$ | $50$ |
| **065** | $178,19$ | $9,636$ | $18,49$ | $51,49^\circ$ | $66,67$ (không đồng bộ) |
| **066** | $178,19$ | $7,951$ | $22,41$ | $28,31^\circ$ | $100$ |
| **067** | $108,89$ | $4,345$ | $25,06$ | $22,98^\circ$ | $40$ |
| **068** | $108,19$ | $10,490$ | $10,31$ | $40,31^\circ$ | $60$ |
| **069** | $176,78$ | $12,716$ | $13,90$ | $38,15^\circ$ | $90$ |
| **070** | $192,33$ | $4,624$ | $41,60$ | $49,55^\circ$ | $55$ |

**10. Bài 071–080 (Thành phần cơ bản tải RL 1 pha):**

| Bài | $|Z_1|$ ($\Omega$) | $\varphi_1$ ($^\circ$) | $I_{1,\text{rms}}$ (A) | $P_1$ (W) | $\cos\varphi_1$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **071** | $4,818$ | $51,49^\circ$ | $47,74$ | $6836,9$ | $0,6227$ |
| **072** | $5,010$ | $37,02^\circ$ | $35,93$ | $5164,2$ | $0,7985$ |
| **073** | $8,030$ | $51,49^\circ$ | $32,38$ | $5242,1$ | $0,6227$ |
| **074** | $4,524$ | $56,45^\circ$ | $46,42$ | $5388,0$ | $0,5527$ |
| **075** | $7,086$ | $32,14^\circ$ | $45,16$ | $12236,1$ | $0,8467$ |
| **076** | $2,842$ | $50,70^\circ$ | $52,78$ | $5014,8$ | $0,6334$ |
| **077** | $6,794$ | $48,52^\circ$ | $41,22$ | $7644,3$ | $0,6624$ |
| **078** | $4,462$ | $44,18^\circ$ | $53,78$ | $9256,2$ | $0,7171$ |
| **079** | $9,837$ | $44,64^\circ$ | $35,58$ | $8861,3$ | $0,7116$ |
| **080** | $5,644$ | $69,25^\circ$ | $35,44$ | $2511,3$ | $0,3544$ |

**11. Bài 081–090 (Nghịch lưu 3 pha six-step):**

| Bài | $V_{\text{dây},1,\text{rms}}$ (V) | $V_{\text{pha},1,\text{rms}}$ (V) | $|Z_1|$ ($\Omega$) | $I_{\text{pha},1,\text{rms}}$ (A) | Mức $v_{\text{pha}}$ ($\pm\frac{V_{dc}}{3}, \pm\frac{2V_{dc}}{3}$) (V) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **081** | $421,04$ | $243,09$ | $4,268$ | $56,96$ | $\pm 180;\; \pm 360$ |
| **082** | $467,82$ | $270,09$ | $6,401$ | $42,19$ | $\pm 200;\; \pm 400$ |
| **083** | $374,25$ | $216,08$ | $2,927$ | $73,83$ | $\pm 160;\; \pm 320$ |
| **084** | $545,79$ | $315,11$ | $7,448$ | $42,31$ | $\pm 233,3;\; \pm 466,7$ |
| **085** | $280,69$ | $162,06$ | $3,733$ | $43,41$ | $\pm 120;\; \pm 240$ |
| **086** | $506,80$ | $292,60$ | $7,135$ | $41,01$ | $\pm 216,7;\; \pm 433,3$ |
| **087** | $405,44$ | $234,08$ | $5,621$ | $41,65$ | $\pm 173,3;\; \pm 346,7$ |
| **088** | $327,47$ | $189,07$ | $4,721$ | $40,05$ | $\pm 140;\; \pm 280$ |
| **089** | $584,77$ | $337,62$ | $11,173$ | $30,22$ | $\pm 250;\; \pm 500$ |
| **090** | $311,88$ | $180,06$ | $2,235$ | $80,58$ | $\pm 133,3;\; \pm 266,7$ |

**12. Bài 091–100 (Nghịch lưu 3 pha SinPWM):**

| Bài | $V_{\text{pha},1,\text{rms}}$ (V) | $V_{\text{dây},1,\text{rms}}$ (V) | $|Z_1|$ ($\Omega$) | $I_{\text{pha},1,\text{rms}}$ (A) | $\varphi_1$ ($^\circ$) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **091** | $148,49$ | $257,20$ | $4,057$ | $36,60$ | $68,30^\circ$ |
| **092** | $152,74$ | $264,54$ | $4,268$ | $35,79$ | $62,05^\circ$ |
| **093** | $152,74$ | $264,54$ | $5,854$ | $26,09$ | $59,17^\circ$ |
| **094** | $152,74$ | $264,54$ | $5,059$ | $30,19$ | $60,39^\circ$ |
| **095** | $114,90$ | $199,02$ | $7,877$ | $14,59$ | $59,48^\circ$ |
| **096** | $106,07$ | $183,71$ | $2,891$ | $36,69$ | $51,49^\circ$ |
| **097** | $183,85$ | $318,43$ | $8,530$ | $21,55$ | $54,12^\circ$ |
| **098** | $70,71$ | $122,47$ | $6,828$ | $10,36$ | $62,05^\circ$ |
| **099** | $204,35$ | $353,95$ | $4,392$ | $46,53$ | $59,94^\circ$ |
| **100** | $87,50$ | $151,56$ | $3,979$ | $21,99$ | $45,28^\circ$ |
