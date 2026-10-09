# Actual third-normal shear: transverse reflection closes a cubic tail bound

日期：2026-10-09。Ising 3.3.10，第五批。作者：/root/spectral_completion。  
状态：ST1–ST45 已由 root 完整独立重建并批准，见 [独审](review-shear-transverse-response.md)；§8 的小尺度 kernel 下界量词已按独审修正并读回。本稿所有新增估计均在题面指定的三维最近邻临界自由态中成立，不需要原场纯幂矩前提 (M)。完整共形标度极限及统一非零应力幅度仍未证明。

## 1. 新结论与已有输入

令
\[
q_{ij}(x)=\sigma_x\sigma_{x+e_i+e_j}
-\sigma_{x+e_i}\sigma_{x+e_j},\qquad i<j.
\tag{ST1}
\]
实际能量候选为同中心的 \(Q^0_{ij}=-\beta_c q_{ij}/2\)。以下先取 \(q=q_{12}\)，第三坐标是它上一批尚未控制的法向。

[第三批剪切稿](shear-spectral-estimate.md) 已证明原态普通 covariance 具有有界非负乘子
\[
0\le F(p,t)\le C,\qquad
|F(p,t)-\kappa(t)|\le C s(p),\qquad
s(p)=(1-\cos p_1)+(1-\cos p_2),
\tag{ST2}
\]
以及法向 \(e_1,e_2\) 的实际 OS 范数界
\[
0\le \|q(g)\|_{\theta_i}^2\le C D_{12}(g),\qquad
D_{12}(g)=\sum_x\bigl(|g_{x+e_1}-g_x|^2+|g_{x+e_2}-g_x|^2\bigr),
\tag{ST3}
\]
其中完整 source 自旋支撑严格处于所用反射的正半空间。平面可作合法的 site/bond 平移，外态范围为同一实际 OS Hilbert 空间。

[第四批尾谱稿](shear-contact-spectrum.md) C5–C9 已由 (ST2) 和正的第三法向转移，构造唯一的规范正测度 \(\sigma_0\)：
\[
\widehat\kappa_n
=\int_{[0,1]}\lambda^{n-4}\,\sigma_0(d\lambda),
\qquad n\ge4.
\tag{ST4}
\]
原实际切向纤维测度 \(\sigma_p\) 对几乎处处 \(p\) 满足同一尾起点的表示；\(\sigma_0\) 由全部 Hausdorff 矩唯一固定。这里继续采用这个规范测度，不选择一个未定义的 sharp \(p=0\) OS 向量。

本稿新增的原态结论是
\[
\boxed{\quad
\sigma_0([1-\varepsilon,1])\le C\varepsilon^3,
\qquad 0<\varepsilon\le1.
\quad}
\tag{ST5}
\]
这是实际成立的三次质量界，而非另一条条件等价。进一步，
\[
\boxed{\quad
\sigma_p([1-\varepsilon,1])
\le C\varepsilon^3+C\varepsilon s(p)
\quad\text{for a.e. }p,
\quad}
\tag{ST6}
\]
故对实际 joint OS measure
\(\Sigma(d\lambda,dp)=\sigma_p(d\lambda)\,dp/(2\pi)^2\)，
\[
\boxed{\quad
\Sigma\{1-\lambda\le\varepsilon,\ |p|\le\varepsilon\}
\le C\varepsilon^5.
\quad}
\tag{ST7}
\]
因此原 \(q_{12}\) 的固定光滑 raw 体源在严格正物理间隙下，其第三法向平方 OS 范数为
\[
\boxed{\quad
\|q(h_R)\|_{\theta_3}^2\le C_h R,\qquad
h_R(x)=h\!\left(\frac{x+(e_1+e_2)/2}{R}\right),\quad R\ge R_h.
\quad}
\tag{ST8}
\]
这里 \(h\in C_c^\infty(\mathbb R^3)\)，支撑在 \(x_3\ge c_h>0\)。系数可变号或为复数。按立方对称和旧 (ST3)，同一 plaquette shear 的三个坐标法向现在都获得此 \(O(R)\) body-source 预算。

(ST5) 尚不保证逆三次矩有限，只给所有严格小于三的逆矩。本稿没有得到四次轴质量、六次 joint mass 或 raw 应力 \(O(1)\) 平方范数，也没有证明一般任意 profile 的第三法向 Dirichlet 界。

## 2. 对齐立方体中心，准确保留反射字符

直接把不同朝向的 face plaquettes 相加会混入中心偏移。先定义有限局域的 cube-centered averages：
\[
\begin{aligned}
\bar q_{12}(x)&=\tfrac12[q_{12}(x)+q_{12}(x+e_3)],\\
\bar q_{23}(x)&=\tfrac12[q_{23}(x)+q_{23}(x+e_1)],\\
\bar q_{13}(x)&=\tfrac12[q_{13}(x)+q_{13}(x+e_2)].
\end{aligned}
\tag{ST9}
\]
三者的同一真实几何中心均为
\(x+c\)，\(c=(e_1+e_2+e_3)/2\)，支撑均包含于该单位立方体的八个顶点。它们是原自旋 observables 的固定线性组合，不改变模型。

本稿需要以下准确变换：

- 坐标反射 \(r_i:x_i\mapsto-x_i\) 把 cube anchor \(x_i\) 变为 \(-x_i-1\)。\(\bar q_{jk}\) 在 \(i\in\{j,k\}\) 时为奇，另一个坐标方向为偶。
- \(\rho:x_1\leftrightarrow x_3\) 交换 \(\bar q_{12}\) 与 \(\bar q_{23}\)，无负号。
- \(\vartheta:(x_1,x_2,x_3)\mapsto(-x_3,x_2,-x_1)\)，即平面 \(x_1+x_3=0\) 的反射，满足
  \[
  \vartheta\bar q_{12}(x)=-\bar q_{23}(\vartheta_{\rm cube}x),
  \qquad
  \vartheta\bar q_{23}(x)=-\bar q_{12}(\vartheta_{\rm cube}x),
  \tag{ST10}
  \]
  其中 \(\vartheta_{\rm cube}x=(-x_3-1,x_2,-x_1-1)\)。

这些是两个对角 pair 的逐配置变换。负号来自恰有一个 plaquette 方向反向；不能删除。对角反射是原立方格上的整数 site 平面反射，其完整 RP 已包含在 (ST2) 的已审来源中。这里没有使用任意角度的连续旋转。

第三坐标方向的平均使
\[
\bar F(p,t)=\cos^2(t/2)F(p,t),\qquad
\bar\kappa(t)=\cos^2(t/2)\kappa(t).
\tag{ST11}
\]
因此 \(\bar F-\bar\kappa\) 仍满足 (ST2) 的同一阶统一横向误差。由 (ST4)，对 \(n\ge5\)，
\[
\begin{aligned}
\widehat{\bar\kappa}_n
&=\tfrac14(2\widehat\kappa_n+
\widehat\kappa_{n-1}+\widehat\kappa_{n+1})\\
&=\int\lambda^{n-5}\,\bar\sigma_0(d\lambda),
\qquad
\boxed{\quad
\bar\sigma_0(d\lambda)=\frac{(1+\lambda)^2}{4}\sigma_0(d\lambda).
\quad}
\end{aligned}
\tag{ST12}
\]
安全尾起点由四变为五，乘数不是简单的 \(\cos^2\) 的实数代入。它在整个 \([0,1]\) 上介于 \(1/4\) 和 \(1\)；故证明 \(\bar\sigma_0\) 的三次质量界足以证明 (ST5)。

也可从 averaged observable 的正第三法向转移重建此测度：立方体中心反射导致高度二的种子具有尾起点五。Hausdorff 矩唯一性给出相同 (ST12)，无需改变零纤维的定义。

## 3. 固定形状的非负对称 bump

固定一个实偶 \(u\in C_c^\infty((-1,1))\)，\(u\ge0\)，并令它在 \([-1/2,1/2]\) 上严格为正。对整数 \(R\ge2\)，记
\[
a_R=\sum_{j\in\mathbb Z}u((j+1/2)/R)^2,\qquad
v_R(j)=a_R^{-1/2}u((j+1/2)/R).
\tag{ST13}
\]
存在与 \(R\) 无关的正常数使
\[
cR\le a_R\le CR,\qquad
\sum_jv_R(j)^2=1,\qquad
v_R(-j-1)=v_R(j),
\tag{ST14}
\]
\[
c\sqrt R\le\sum_jv_R(j)\le C\sqrt R,\qquad
\sum_j|v_R(j+1)-v_R(j)|^2\le C R^{-2}.
\tag{ST15}
\]
前四项由固定 bump 的支撑、正子区间和 Riemann 和给出；最后一项由均值定理、紧支撑和 \(a_R\asymp R\) 给出。

令
\[
h_R(x)=v_R(x_1)v_R(x_2)v_R(x_3).
\tag{ST16}
\]
则 \(\|h_R\|_{\ell^2(\mathbb Z^3)}=1\)，其 cube centers 满足
\(|x_i+1/2|<R\)，并对所有带符号的坐标置换保持不变。此外
\[
D_{12}(h_R)\le C R^{-2}.
\tag{ST17}
\]
这里是三维 \(\ell^2\) 归一化 profile；其未归一化固定形状版本的系数为 \(O(1)\)，\(\ell^2\) 范数平方为 \(O(R^3)\)。证明中不混用两种尺度。

对整数 \(n\) 定义
\[
F_3(n)=\sum_xh_R(x)\bar q_{12}(x+ne_3),\qquad
F_1(n)=\sum_xh_R(x)\bar q_{23}(x+ne_1),
\tag{ST18}
\]
以及
\[
N_R(n)=\mathbb E[F_3(-n)F_3(n)].
\tag{ST19}
\]
只在 \(n>2R+2\) 使用以下几何；最后固定 \(n=8R\)，所以所有中面、整数位移和尾起点都有足够余量。原态的平移及立方对称始终保持。

## 4. 两次不同平面的实际 RP

本节证明关键的原态自洽不等式
\[
\boxed{\quad
0\le N_R(n)\le C R^{-1}\sqrt{N_R(n/2)}
\quad(n>2R+2,\ n\text{ 为偶数}).
\quad}
\tag{ST20}
\]
右侧中的 \(n/2\) 是整数。若只为写形式而把奇数一半代入格点平移，会有定义错误；本稿不这样做。

### 4.1 对角面的 \(2\times2\) Gram 矩阵

坐标 \(e_3\) 的反射把 \(F_3(n)\) 准确送到 \(F_3(-n)\)，且 \(F_3(n)\) 的全部自旋严格在正侧，故 \(N_R(n)\ge0\)。

(ST10) 与 profile 的带符号置换对称性给
\[
\vartheta F_3(n)=-F_1(-n),\qquad
\vartheta F_1(n)=-F_3(-n).
\tag{ST21}
\]
\(F_1(n)\) 与 \(F_3(n)\) 的 cube centers 的 \(x_1+x_3\) 坐标至少为 \(n-2R\)，其自旋顶点至多再偏移一。因此 \(n>2R+2\) 使它们严格处在对角面的同一正侧；闭半空间 RP 当然也可用，证明没有依赖边界碰撞。

令
\[
D_R(n)=-\mathbb E[F_1(-n)F_3(n)].
\tag{ST22}
\]
这是 \(F_3(n)\) 的对角平方 OS 范数，所以非负。另一个对角范数为
\(-\mathbb E[F_3(-n)F_1(n)]\)，经 \(\rho:x_1\leftrightarrow x_3\) 的立方对称准确等于 \(D_R(n)\)。

因而同一个实际对角 OS 空间中的 Gram 矩阵是
\[
\begin{pmatrix}
D_R(n)&-N_R(n)\\
-N_R(n)&D_R(n)
\end{pmatrix}\succeq0.
\tag{ST23}
\]
其行列式或 Cauchy–Schwarz 给 \(N_R(n)\le D_R(n)\)。

### 4.2 再把这个普通交叉期望放进坐标 RP

现在选择坐标中面
\[
\theta:x_1\mapsto -n-x_1,\qquad x_1=-n/2.
\]
\(n\) 为偶数时这是合法整数 site 平面；取 \(n=8R\) 即可。由于 \(\bar q_{23}\) 在第一坐标反射下为偶，
\[
\theta F_1(0)=F_1(-n).
\tag{ST24}
\]
\(F_1(0)\) 与 \(F_3(n)\) 的所有自旋都严格在该中面的正侧，因为其第一坐标中心都在零附近，而 \(n/2>R+1\)。因此
\[
D_R(n)^2
\le
\mathbb E[F_1(-n)F_1(0)]\
\|\bar q_{12}(h_R(\,\cdot-ne_3))\|_\theta^2.
\tag{ST25}
\]
第一因子，先作整数平移 \(ne_1/2\)，再交换坐标一、三，准确成为 \(N_R(n/2)\)。

第二因子使用已有的真正 OS source 界 (ST3)：
\(\bar q_{12}(g)=q_{12}((g+\tau_3g)/2)\)，而第三坐标平均与 \(D_{12}\) 交换且是普通 \(\ell^2\) 收缩。因此
\[
\|\bar q_{12}(h_R(\,\cdot-ne_3))\|_\theta^2
\le C D_{12}(h_R)\le C R^{-2}.
\tag{ST26}
\]
完整 endpoint 支撑在第一方向不因这个第三方向平均改变。合并 (ST23)–(ST26) 即得 (ST20)。

这里的两次 RP 没有相乘两个反射形式。第一次是在对角 OS 空间中得到一个普通 covariance 不等式；随后把该具体普通交叉期望准确重新表示为另一个、合法的坐标 OS 配对，再使用它自己的 Cauchy–Schwarz。两次所用 observables、反射字符及正侧支撑均已给出。

## 5. 规范轴测度与有限宽 profile 的统一比较

定义一维普通卷积算子 \(\bar K\)，它的三维乘子是 \(\bar\kappa(t)\)，在前两坐标为恒等。将 (ST19) 中的普通 covariance 换成这个算子，所得量记为 \(N_R^0(n)\)。

(ST2)、(ST11)、Parseval 与两个 reflected profiles 的相同 \(\ell^2\) 范数给
\[
\boxed{\quad
|N_R(n)-N_R^0(n)|\le C R^{-2},
\quad}
\tag{ST27}
\]
常数对 \(n\) 统一。更明确地，取 \(\widehat v_R\) 的 \(\ell^2\)-Fourier 变换，误差至多
\[
C\int_{\mathbb T^2}s(p)
|\widehat v_R(p_1)|^2|\widehat v_R(p_2)|^2\,\frac{dp}{(2\pi)^2}
\int_{\mathbb T}|\widehat v_R(t)|^2\,\frac{dt}{2\pi}
\le C R^{-2}.
\]
法向平移和反射只添加模为一的相位；没有假定差谱为正。

为写出 \(N_R^0\)，令
\[
A_R(\lambda)=\sum_{j\in\mathbb Z}v_R(j)\lambda^{j+1/2},
\qquad 0<\lambda\le1.
\tag{ST28}
\]
当所有源间的法向 anchor lag 大于等于五时，(ST12) 和有限求和给
\[
\boxed{\quad
N_R^0(n)
=\int_{[0,1]}\lambda^{2n-5}A_R(\lambda)^2\,
\bar\sigma_0(d\lambda).
\quad}
\tag{ST29}
\]
核在零点按其连续有限多项式表达延拓。推导是
\[
\sum_{i,j}v_R(i)v_R(j)\lambda^{2n+j-i-5}
=\lambda^{2n-5}
\left(\sum_jv_R(j)\lambda^{j+1/2}\right)^2,
\]
其中使用 \(v_R(-j-1)=v_R(j)\)。实际有限求和的每个总指数都非负；本稿从不把单独的负幂在 \(\lambda=0\) 代入。

横向 \(\ell^2\) 归一化使 (ST29) 没有额外 \(R^2\) 因子。这一步使用 \(\bar K\) 的恒等横向核以及 (ST14)，并非将某个 sharp 平面波置入 Hilbert 空间。

固定 \(n=8R\)。对 \(0\le\delta=1-\lambda\le R^{-1}\)，(ST15) 与 profile 支撑给
\[
A_R(\lambda)\ge c\sqrt R,\qquad
\lambda^{16R-5}\ge c,
\]
故
\[
N_R^0(8R)\ge c R\,\bar\sigma_0([1-R^{-1},1]).
\tag{ST30}
\]
这里正常数虽依赖固定数字八和固定 bump，却与 \(R\) 无关。

另一方面，
\[
A_R(\lambda)\le C\sqrt R\,\lambda^{-R},\qquad
\lambda^{8R-5}A_R(\lambda)^2
\le CR\,\lambda^{6R-5}
\le CR\,e^{-3R(1-\lambda)}
\]
对整数 \(R\ge2\) 成立。因此
\[
N_R^0(4R)
\le CR\int e^{-3R(1-\lambda)}\,\bar\sigma_0(d\lambda).
\tag{ST31}
\]
在 \(\lambda=0\) 用前述多项式连续延拓同样成立。

(ST20)、(ST27)、(ST30)、(ST31) 合并为
\[
\boxed{\quad
M(R^{-1})
\le C R^{-3/2}
\left(\int e^{-3R\delta}\,d\bar\sigma_0\right)^{1/2}
+C R^{-3},
\quad}
\tag{ST32}
\]
其中 \(M(\varepsilon)=\bar\sigma_0\{0\le\delta\le\varepsilon\}\)。
特别地，平方根外的幂是 \(R^{-3/2}\)，不是 \(R^{-1}\)：必须把 (ST30) 的 \(R\) 再除掉。

## 6. 有限最大值 bootstrap，得到实际三次质量

先把 (ST32) 扩到全部实 \(0<r\le1/2\)。取 \(R=\lfloor r^{-1}\rfloor\)，则
\(r\le R^{-1}\le2r\)、\(R\ge(2r)^{-1}\)。单调性给
\[
\boxed{\quad
M(r)\le C r^{3/2}J(r)^{1/2}+Cr^3,\qquad
J(r)=\int e^{-c\delta/r}\,d\bar\sigma_0,
\quad}
\tag{ST33}
\]
可取某个固定 \(c>0\)。没有连续插值的额外谱假设。

对每个固定 \(0<\varepsilon\le1/2\)，定义有限数
\[
B_\varepsilon
=\sup_{\varepsilon\le r\le1}\frac{M(r)}{r^3}.
\tag{ST34}
\]
它在还未证明任何小尺度界时就有限，因为
\(B_\varepsilon\le\bar\sigma_0([0,1])\,\varepsilon^{-3}\)。
对任意 \(r\ge\varepsilon\)，按 \(\delta\le r\) 与
\(2^jr<\delta\le2^{j+1}r\) 分层，得到
\[
\begin{aligned}
J(r)
&\le M(r)+\sum_{j\ge0}e^{-c2^j}
M(\min(2^{j+1}r,1))\\
&\le B_\varepsilon r^3
\left(1+\sum_{j\ge0}2^{3(j+1)}e^{-c2^j}\right)
\le C B_\varepsilon r^3.
\end{aligned}
\tag{ST35}
\]
若 \(2^{j+1}r>1\)，使用 \(M(1)\le B_\varepsilon\)；
它仍小于 \(B_\varepsilon(2^{j+1}r)^3\)。因此谱尾的整个 \([0,1]\) 已被包括，没有遗漏固定高能部分，也没有在 \(r<\varepsilon\) 调用尚未知的上界。

把 (ST35) 代入 (ST33)，对
\(\varepsilon\le r\le1/2\) 得
\[
\frac{M(r)}{r^3}\le C\sqrt{B_\varepsilon}+C.
\]
对 \(1/2\le r\le1\) 则直接有
\(M(r)/r^3\le8\bar\sigma_0([0,1])\)。取上确界：
\[
B_\varepsilon
\le
\max\{8\bar\sigma_0([0,1]),\ C\sqrt{B_\varepsilon}+C\}.
\tag{ST36}
\]
这是有限实数的不等式。若右侧由第二项控制，令
\(y=\sqrt{B_\varepsilon}\)，则 \(y^2-Cy-C\le0\) 给统一上界；第一项本来已经统一。因此
\[
B_\varepsilon\le C_*
\quad\text{for every }\varepsilon>0.
\]
对每个 \(r>0\) 取 \(\varepsilon=r\)，得到 \(M(r)\le C_*r^3\)。再由 (ST12) 的 \(1/4\le(1+\lambda)^2/4\le1\)，立即得到原测度 (ST5)。

这一 bootstrap 的增益来自真实的 mixed-polarization RP (ST20)，以及 uniform transverse error (ST27) 能在所有法向距离保持同一预算。只反复说轴谱存在，或者只对一个点做 RP，均没有 (ST32) 中正确的 \(R^{-3}\) 接触代价。

## 7. 原轴核的临界对数余项

(ST5) 有几个无需新增前提的后果。对每个 \(0\le q<3\)，
\[
\int_{[1/2,1)}(1-\lambda)^{-q}\,\sigma_0(d\lambda)<\infty.
\tag{ST37}
\]
对 \(q=3\)，本证明仅得截断界
\[
\int_{\substack{\lambda\ge1/2\\1-\lambda\ge\varepsilon}}
(1-\lambda)^{-3}\,\sigma_0(d\lambda)
\le C\log(2/\varepsilon).
\tag{ST38}
\]
因此不能宣布第四批 C12 的有限逆三次矩条件已经成立。

原正尾系数也满足
\[
0\le\widehat\kappa_n\le C n^{-3},\qquad n\ge8.
\tag{ST39}
\]
这是 (ST4)、\(\lambda^{n-4}\le e^{-(n-4)\delta}\) 和 (ST5) 的分层求和。有限个早期 Fourier coefficients 不影响结论。特别地 \(\kappa\) 有 \(C^1\) 代表，其奇的导数在零点为零。

由第四批 C8–C10 的精确 Poisson 差，或由 (ST39) 直接分开 \(n\le|t|^{-1}\) 与其余项，
\[
\boxed{\quad
|\kappa(t)-\kappa(0)|
\le C (1-\cos t)\log\!\frac{4}{1-\cos t}.
\quad}
\tag{ST40}
\]
在 \(t=0\) 以零解释右侧。因而同一个实际普通 multiplier 现在具有完整三维上界
\[
|F(p,t)-\kappa(0)|
\le C\left[
s(p)+(1-\cos t)\log\!\frac{4}{1-\cos t}
\right].
\tag{ST41}
\]
这里的 \(\kappa(0)\) 是已构造的规范连续值。

常数 contact 在严格正第三法向反射配对中准确消失，故 (ST41) 也给带对数的第三法向 Dirichlet source 范数界。对固定 raw body profile，这一直接 Fourier 估计只有 \(O(R\log R)\)；下一节的正间隙谱比较会把同一类体源改进到 \(O(R)\)。这个改善使用 profile 的物理支撑间隙，不等于无对数的任意 profile multiplier bound。

## 8. 无条件横向 band transfer 与第三法向体源

沿用第四批 C17–C18 的实际正法向间隙测试。本段先明确限制
\(0<\varepsilon\le1/2\)，并取
\(r=1-\varepsilon\)、\(m=\lfloor\varepsilon^{-1}\rfloor\)，
\[
I_p(r,m)=
\int\frac{\lambda^{2m}}{(1-r\lambda)^2}\,\sigma_p(d\lambda),
\qquad
|I_p(r,m)-I_0(r,m)|
\le\frac{Cs(p)}{1-r^2}.
\tag{ST42}
\]
这是原 \(\sigma_p\) 的尾起点四，对应 source 从高度 \(2+m\) 开始；本节已经回到未平均的实际 \(q_{12}\)。所有比较只在共同的好 \(p\) 集合上使用。误差来自 ordinary multiplier cross-form，而非 \(\sigma_p-\sigma_0\) 的正性。

(ST5) 现在是实际已证输入。由于
\[
\frac{\lambda^{2m}}{(1-r\lambda)^2}
\le C\,\frac{e^{-c\delta/\varepsilon}}
{(\varepsilon+\delta)^2},
\]
对三次轴质量分层得
\[
I_0(r,m)\le C\varepsilon.
\tag{ST43}
\]
在上述 \(0<\varepsilon\le1/2\) 范围内，对
\(0\le\delta\le\varepsilon\)，同一 kernel 至少为
\(c\varepsilon^{-2}\)。所以
\[
\sigma_p([1-\varepsilon,1])
\le C\varepsilon^2
\left(\varepsilon+\frac{s(p)}{\varepsilon}\right),
\]
即 (ST6)。在 \(|p|\le\varepsilon\) 积分，两项都是五次：
\[
\varepsilon^3\int_{|p|\le\varepsilon}dp=O(\varepsilon^5),
\qquad
\varepsilon\int_{|p|\le\varepsilon}|p|^2dp=O(\varepsilon^5).
\]
这证明小 \(\varepsilon\) 区间的 (ST6)–(ST7)。对
\(1/2<\varepsilon\le1\)，使用原正纤维的统一有限总质量
\(\sigma_p([0,1])\le C\)，以及有限切向 Haar 测度，
即可分别以 \(C'\varepsilon^3\)、\(C''\varepsilon^5\) 吸收整个区间。
因此 (ST6)–(ST7) 延伸到全部 \(0<\varepsilon\le1\)。
这里没有在 \(\varepsilon=1,\lambda=0\) 误用正 kernel 下界；该端点的 kernel 可以为零。

为得到 (ST8)，可先取有限 \(R\) 的 source。严格正的法向物理间隙给 joint spectral amplitude 的标准有限和界
\[
|A_R(\lambda,p)|
\le C_N R^3e^{-cR(1-\lambda)}(1+R|p|)^{-N}.
\tag{ST44}
\]
原 tail seed 在高度二；source anchor 高度为 \(c_hR+O(1)\)，足以支付固定 seed 位移。法向指数来自 \(\lambda^n\le e^{-n(1-\lambda)}\)；横向任意阶衰减来自有限差分求和分部，对真实半格采样的固定平移统一。

实际 OS 范数为
\(\int|A_R|^2\,d\Sigma\)。在
\[
\max(1-\lambda,|p|)\asymp 2^j/R
\]
的 dyadic block 上，(ST44) 的指数或横向任意次幂给任意阶的 \(2^{-jN}\) 因子，而 (ST7) 给 block 质量
\(C(2^j/R)^5\)。选择 \(N>5\)，求和为
\[
C R^6\sum_{j\ge0}2^{-jN}(2^j/R)^5
\le C R.
\]
固定远离低能区的谱质量有限，且 (ST44) 使其贡献更小。小于 \(R^{-1}\) 的首 block 直接使用 (ST7)，同样为 \(CR\)。这完成 (ST8)。

任意外态 \(P\) 的对应混合界仍保留它的实际范数：
\[
|(q(h_R),P)_{\theta_3}|
\le C_h^{1/2}R^{1/2}\|P\|_{\theta_3}.
\tag{ST45}
\]
这没有把归一化场乘积的 OS 范数设为一，也没有消去应力的 raw \(R^{1/2}\) 混合尺度。

## 9. 此次机制的边界与接续

本稿首次用不同 off-diagonal polarizations 的实际交叉 RP，给原第三法向提供已成立的低能幂界。它不要求 \(E_g\) 对角差与 \(T_{2g}\) shear 之间存在未经证明的连续旋转匹配。cube-center averaging 只是让原立方对称准确交换两个真实局域量，最后测度 (ST12) 明确传回原 \(q_{12}\)。

新的 (ST33)–(ST36) 本身不能推出四次质量。作为这条标量估计的范围检查，取抽象正测度在小 \(\delta\) 上有密度 \(c\delta^2\,d\delta\)。它满足
\(M(\varepsilon)\asymp\varepsilon^3\)、
\(J(\varepsilon)\asymp\varepsilon^3\)，完全符合 (ST33)，但逆三次矩对数发散。这个测度只是自洽不等式的校准，不是原 Ising 谱的构造或反例，也没有被宣称满足全部张量 RP 约束。

原题的下一项谱义务因此进一步缩小：

1. 消去当前实际允许的三次质量边界，至少证明原 \(\sigma_0\) 的逆三次矩有限；这才获得完整无对数的第三法向 Dirichlet multiplier 接口。
2. 若争取 raw 应力 \(O(1)\)，仍需四次轴质量以及把 transverse contribution 同时提高一阶，或直接证明六次 joint mass。当前 (ST7) 的五次上界不是范数发散下界。
3. 任何幅度与场匹配必须针对同一个实际 \(Q^0\)；本稿的 OS 预算不确定 \(Z_T\)，也不支付迹/Weyl、canonical contacts 或 SCT 连接区域。

已支付的局部热浴 contact、tube 非 contact calibration 和第三批的有限 plaquette 枚举没有重跑。新的有限检查只核对本稿 (ST9)–(ST12)、(ST21)–(ST25) 的中心、符号、位移和尾指数；主临界估计由以上解析证明承担。

## 10. 来源与核查范围

- 已完整阅读本 unit 的 ENTRY.md、input/problem.md、input/README.md，目标模型与量词保持不变。
- 已完整阅读 [shear-contact-spectrum.md](shear-contact-spectrum.md)、[其独审](review-shear-contact-spectrum.md) 及 [open-estimate.md](open-estimate.md) 第 10 节。采用的规范轴测度、正 transfer tails、cross-form band test 和 body spectral amplitude 均限定在这些已审结论的实际范围。
- 已读取 [shear-spectral-estimate.md](shear-spectral-estimate.md) 的完整谱与 RP 推导；本稿使用其中 S3–S7 的原态 signed multiplier/OS 界及 native diagonal RP，不引入新的场论公理。
- 已完整阅读 [diagonal-shear-variance.md](diagonal-shear-variance.md)，仅核清同一能量候选与 full tensor 的区别；其 ordinary \(E_g\) 方差没有被当成 off-diagonal 第三法向界。
- 上述本 unit 第四批发布版本为 commit 2911734ca52016ba281a9bffcff7610f74f48825；第五批开始时远端基线为 6ac696c7e1ecafc6ddc04e4adf7816524c38bdde。没有采用其他 unit 未读的新结论。
- 本批检索筛查了 reflection positivity / tensor spectra 的原始文献线索，但未将搜索摘要或二手叙述作为证明输入。新增机制是 (ST20) 的实际两次几何配对，以及 (ST32)–(ST36) 的有限最大值闭合。

