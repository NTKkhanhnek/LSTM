# Báo cáo HW2

### 1. $f(x) = (3x^2 - 4x + 1)^4$

* Đặt $u = 3x^2 - 4x + 1$, $v = u^4$, $f(v) = v$

$$
\begin{aligned}
\frac{df}{dx} &= \frac{df}{dv} \times \frac{dv}{du} \times \frac{du}{dx} \\
&= 1 \times 4u^3 \times (6x - 4) \\
&= 4(6x - 4)(3x^2 - 4x + 1)^3
\end{aligned}
$$

---

### 2. $f(x) = e^{\sin(2x)}$

* Đặt $u = \sin(2x)$, $v = e^u$, $f(v) = v$

$$
\begin{aligned}
\frac{df}{dx} &= \frac{df}{dv} \times \frac{dv}{du} \times \frac{du}{dx} \\
&= 1 \times e^u \times 2\cos(2x) \\
&= e^{\sin(2x)} \cdot 2\cos(2x)
\end{aligned}
$$

---

### 3. $f(x) = \frac{1}{1 + e^{-(2x^3 - 5x)}}$

* Đặt $u = -(2x^3 - 5x)$, $v = 1 + e^u$, $f(v) = \frac{1}{v}$

$$
\begin{aligned}
\frac{df}{dx} &= \frac{df}{dv} \times \frac{dv}{du} \times \frac{du}{dx} \\
&= -\frac{1}{v^2} \times e^u \times -(6x^2 - 5) \\
&= \frac{(6x^2 - 5)e^{-(2x^3 - 5x)}}{\left(1 + e^{-(2x^3 - 5x)}\right)^2}
\end{aligned}
$$

---

### 4. $f(x) = \ln\left(1 + \cos^2(3x)\right)$

* Đặt $u = \cos(3x)$, $v = 1 + u^2$, $f(v) = \ln(v)$

$$
\begin{aligned}
\frac{df}{dx} &= \frac{df}{dv} \times \frac{dv}{du} \times \frac{du}{dx} \\
&= \frac{1}{v} \times 2u \times (-3\sin(3x)) \\
&= \frac{-6\cos(3x)\sin(3x)}{1 + \cos^2(3x)}
\end{aligned}
$$

---

### 5. $f(x) = -\ln\left(\frac{1}{1 + e^{-2x}}\right)$

* Đặt $u = 1 + e^{-2x}$, $v = \frac{1}{u}$, $f(v) = -\ln(v)$

$$
\begin{aligned}
\frac{df}{dx} &= \frac{df}{dv} \times \frac{dv}{du} \times \frac{du}{dx} \\
&= -\frac{1}{v} \times \left(-\frac{1}{u^2}\right) \times (-2e^{-2x}) \\
&= \frac{-2e^{-2x}}{1 + e^{-2x}}
\end{aligned}
$$