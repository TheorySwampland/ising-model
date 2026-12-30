# Third-normal shear spectrum: canonical fiber, contact moments, and the missing transverse order

日期：2026-10-09。Ising 3.3.10，第四批。作者：/root/reflection_stress。
状态：作者证明闭合；[root 的完整独立复核](review-shear-contact-spectrum.md)通过，包括按反馈补严后的字符、支撑量词和谱块必要性。本稿没有证明 raw stress 的 \(O(1)\) 范数。

## 1. 对象与新增范围

仍在原题的三维最近邻临界自由态 \(\mu_c\) 中取
\[
q(x)=Q_{12}(x)=
\sigma_x\sigma_{x+e_1+e_2}
-\sigma_{x+e_1}\sigma_{x+e_2}.
\tag{C1}
\]
实际能量候选的同中心非对角量为 \(Q^0_{12}=-\beta_c q/2\)。以下所有平方界可按该常数转换。

第三批 [shear-spectral-estimate.md](shear-spectral-estimate.md) 及两份独审已经证明，\(q\) 的普通 covariance 有非负有界乘子 \(F(p,t)\)，其中 \(p=(k_1,k_2)\)、\(t=k_3\)，并有
\[
0\le F\le M,\qquad
|F(p,t)-\kappa(t)|\le C s(p)
\quad\hbox{a.e.},\qquad
s(p)=(1-\cos p_1)+(1-\cos p_2).
\tag{C2}
\]
\(\kappa\) 起初只是在几乎处处 \(t\) 上，通过二维规范代表定义的 bounded measurable function。它不被假定为常数。

本稿新增如下实际接口：

1. 由 (C2) 的统一误差和第三法向的正转移，严格构造零横动量的**规范尾谱测度** \(\sigma_0\)，而非选择一个任意坏纤维。
2. \(\kappa(t)-\kappa(0)=O(1-\cos t)\) 当且仅当 \(\sigma_0\) 的逆三次矩有限；进一步减去准确二次 contact 后的 \(O(|t|^3)\) 当且仅当其低能质量为 \(O(\varepsilon^4)\)。
3. 后一个轴向条件即使成立，现有横向预算仍只给
   \[
   \sigma_p([1-\varepsilon,1])
   \le C\varepsilon^4+C\varepsilon s(p).
   \tag{C3}
   \]
   在 \(|p|\le\varepsilon\) 积分得到 \(O(\varepsilon^5)\)，尚非 raw stress 需要的 \(O(\varepsilon^6)\)。
4. 任意固定 local heat-bath score subtraction 只改变有限距离 covariance，故上述低能条件保持不变；范围 \(o(R)\) 的增长局部 subtraction 也不能改变尺度 \(R^{-1}\) 的尾质量阶数。
5. 一个真正最近邻 Ising、有限周期横截面的 tube 具有严格正的全部法向分离 shear covariance。这排除从局部反射几何自动宣布“精确有限 contact”的普遍推理，**不**否定原 \(\mathbb Z^3\) 临界态中的 \(\kappa\) 可能为常数。

本稿采用第三批原模型 RP、正转移和 signed covariance 的范围不变；没有导入 CFT、旋转极限或应力 matching。

## 2. 把正第三法向谱传到规范零纤维

令 \(T_3\) 为第三法向实际 OS 空间中平移 \(e_3\) 的正自伴收缩。第三坐标反射保持 \(q\)，种子
\(\xi=[q(2e_3)]\) 的端点严格在正侧，且
\[
\langle \xi,T_3^{\,n-4}U_z\xi\rangle_\theta
=\mathbb E[q(0)q(ne_3+z)],
\qquad n\ge4,\quad z_3=0.
\tag{C4}
\]
这里 \(U_z\) 是同一 OS 空间中的切向酉平移。联合谱的切向边缘等于有界 Fourier coefficient \(c_4(p)\,dp/(2\pi)^2\)。因此有几乎处处 \(p\) 的正测度 \(\sigma_p\) 满足
\[
c_n(p):=\int_{\mathbb T}e^{int}F(p,t)\frac{dt}{2\pi}
=\int_{[0,1]}\lambda^{n-4}\sigma_p(d\lambda),
\quad n\ge4,\quad \sigma_p([0,1])\le M.
\tag{C5}
\]
选择所有整数 \(n\) 的共同好集合。

设 \(\widehat\kappa_n\) 是 \(\kappa\) 的 Fourier coefficients。由 (C2)，对每个整数 \(n\)，
\[
|c_n(p)-\widehat\kappa_n|\le C s(p).
\tag{C6}
\]
取好点 \(p_j\to0\)。紧区间上的有界正测度 \(\sigma_{p_j}\) 有弱子极限，而 (C6) 固定它的全部 Hausdorff 矩：
\[
\boxed{\quad
\widehat\kappa_n=\int_{[0,1]}
\lambda^{n-4}\sigma_0(d\lambda),\qquad n\ge4.
\quad}
\tag{C7}
\]
\([0,1]\) 上多项式稠密性使这个有限正测度唯一。因此任何好点序列的弱极限都相同；无需选取特殊零频原始 disintegration 值。

\(\sigma_0\) 是由实际 covariance 唯一确定的规范尾谱。它**不**被称作某个 sharp \(p=0\) 向量的 OS 谱：无限横截面的平面波未被证明属于 OS Hilbert 空间。

第三批的标量 Poisson 尾引理可用于 (C7)，其必要细节如下。在 \([1/2,1]\) 上设
\[
\nu(d\lambda)=\lambda^{-4}\sigma_0(d\lambda).
\]
低于 \(1/2\) 的尾 coefficients 几何衰减，低阶 coefficients 只有有限个。因此存在实偶光滑余项 \(R(t)=\mathcal R(s)\)、\(s=1-\cos t\)，其任意固定阶 \(s\)-导数有有限界，使
\[
\boxed{\quad
\kappa(t)=\mathcal R(s)+
\int_{[1/2,1)}
\frac{1-\lambda^2}{(1-\lambda)^2+2\lambda s}\,\nu(d\lambda).
\quad}
\tag{C8}
\]
\(\lambda=1\) 的 Poisson kernel 按 Dirac 质量处理：若 \(\sigma_0\{1\}>0\)，会产生原 bounded density 与光滑余项都无法消去的正原子。故 \(\sigma_0\{1\}=0\)。\(\lambda=0\) 完全保留在光滑有限/快速衰减余项中，没有除零。

积分项随 \(s\) 递减，其 \(s\downarrow0\) 极限由 bounded \(\kappa-\mathcal R\) 控制。因此 \(\kappa\) 现在有全圆周的规范连续代表，并且
\[
\int_{[1/2,1)}\frac{1+\lambda}{1-\lambda}\,\nu(d\lambda)<\infty.
\tag{C9}
\]
这只是逆一次矩，不能直接升级为下面的逆三次矩。

## 3. 第三轴二次 contact 的必要充分准则

记 \(\delta=1-\lambda\)。由 (C8) 精确有
\[
\begin{aligned}
\kappa(0)-\kappa(t)
={}&\mathcal R(0)-\mathcal R(s)\\
&+s\int_{[1/2,1)}
\frac{2\lambda(1+\lambda)}
{\delta(\delta^2+2\lambda s)}\,\nu(d\lambda).
\end{aligned}
\tag{C10}
\]
当 \(s\downarrow0\)，第二行除以 \(s\) 后的非负积分单调增加到
\[
I_3=\int_{[1/2,1)}
\frac{2\lambda(1+\lambda)}{(1-\lambda)^3}\,\nu(d\lambda).
\tag{C11}
\]

所以准确等价：
\[
\boxed{
|\kappa(t)-\kappa(0)|\le C(1-\cos t)
\quad\Longleftrightarrow\quad
\int_{[1/2,1)}(1-\lambda)^{-3}\sigma_0(d\lambda)<\infty .
}
\tag{C12}
\]
充分性由 (C10) 直接控制；必要性由 \(\mathcal R'\) 有界及单调收敛给出。换用 \(\nu\) 不改变有限性，因为 \(\lambda^{-4}\) 在该区间有界上下界。

若条件成立，准确的二次 coefficient 为
\[
a=\partial_s\kappa(0)
=\mathcal R'(0)-I_3.
\tag{C13}
\]
若逆三次矩发散，则 \((\kappa(t)-\kappa(0))/s\to-\infty\)，有限二次 contact coefficient 不存在。

(C12) 成立时，(C2) 升级为完整三维
\[
|F(k)-\kappa(0)|\le C\sum_{i=1}^3(1-\cos k_i).
\tag{C14}
\]
这会补齐第三坐标法向的 ordinary-contact-to-OS Dirichlet 接口：严格正支撑使常数 contact 消失，真正的平方 OS 范数至多 \(C D(h)\)。它对 raw smooth body source仍只给 \(O(R)\)，没有直接支付 \(O(1)\)。

## 4. 减二次 contact 后的三次余项

这里所有条件都针对同一个实际 \(\sigma_0\)。以下等价：
\[
\boxed{
\begin{array}{c}
\text{存在有限 }a,\quad
|\kappa(t)-\kappa(0)-a(1-\cos t)|\le C|t|^3
\quad (|t|\text{ 小})\\[2mm]
\Longleftrightarrow\\[2mm]
\sigma_0([1-\varepsilon,1])\le C'\varepsilon^4
\quad(0<\varepsilon\text{ 小}).
\end{array}}
\tag{C15}
\]

**正向。** 上行先给 (C12)，且 \(a\) 必为 (C13)。扣去常数与线性 \(s\) 项后，Poisson 部分的余项精确是非负的
\[
J(s)=
\int_{[1/2,1)}
\frac{4\lambda^2(1+\lambda)s^2}
{\delta^3(\delta^2+2\lambda s)}\,\nu(d\lambda).
\tag{C16}
\]
光滑部分余项为 \(O(s^2)\)，故上行意味着 \(J(s)\le C s^{3/2}\)。取 \(s=\varepsilon^2\)，在 \(0<\delta\le\varepsilon\) 上被积 kernel 至少为 \(c/\varepsilon\)。从而
\(\nu\{\delta\le\varepsilon\}\le C\varepsilon^4\)，也给 \(\sigma_0\) 的同阶 bound。单位端点原子已由 §2 排除。

**反向。** 低能质量四次界首先给逆三次矩有限。例如 dyadic 分层或 Stieltjes 分部积分给
\(\int_{\delta\le\varepsilon}\delta^{-3}d\nu\le C\varepsilon\)。
在 (C16) 取 \(s=\varepsilon^2\)，小 \(\delta\) 部分至多
\(C\varepsilon^2\int_{\delta\le\varepsilon}\delta^{-3}d\nu
\le C\varepsilon^3\)。
大 \(\delta\) 部分至多
\(C\varepsilon^4\int_{\delta\ge\varepsilon}\delta^{-5}d\nu
\le C\varepsilon^3\)，固定远离一的谱区只给 \(O(\varepsilon^4)\)。
所以 \(J(s)=O(s^{3/2})\)，加回 \(\mathcal R\) 的 \(O(s^2)\) 余项并用 \(s\asymp t^2\)，完成证明。

只需减有限距离的 normal contact polynomial
\(\kappa(0)+a(1-\cos t)\)。其 covariance 支撑在时间距离零、一，不是某个未构造的局部 observable；在固定正间隙反射配对中可准确删除，但不为减后 ordinary covariance 赋予正性。

## 5. 正 normal gap 检验揭示缺失的横向阶数

下面的比较不对 \(\sigma_p-\sigma_0\) 假定正性。对任意 \(0<r<1\)、整数 \(m\ge0\)，取 normal profile 在层 \(2+m+n\) 的系数为 \(r^n\)，\(n\ge0\)。先作有限截断，再由 bounded ordinary covariance 及 \(\ell^2\) 收敛去掉截断。它与反射 profile 的 covariance 正好给
\[
I_p(r,m)=\int_{[0,1]}
\frac{\lambda^{2m}}{(1-r\lambda)^2}\,\sigma_p(d\lambda).
\tag{C17}
\]
式中的尾起点是四，已由两边的层 \(2\) 支付。

在固定好 \(p\) 的 normal ordinary covariance 中，(C2) 给 multiplier norm
\(\|F(p,\cdot)-\kappa(\cdot)\|_\infty\le Cs(p)\)。
反射不改变序列的 \(\ell^2\) 范数，因此
\[
\boxed{\quad
|I_p(r,m)-I_0(r,m)|
\le \frac{Cs(p)}{1-r^2}.
\quad}
\tag{C18}
\]
这是一条真实 cross-form bound，来自 ordinary operator norm，不是把 signed spectral difference 当正测度。

现在额外假定 (C15) 的四次轴质量条件，取
\[
r=1-\varepsilon,\qquad m=\lfloor\varepsilon^{-1}\rfloor,
\qquad 0<\varepsilon<1/4.
\]
在 \(\lambda\ge1-\varepsilon\) 上，(C17) 的 kernel 不小于 \(c\varepsilon^{-2}\)。
另一方面，\(\lambda^{2m}\le e^{-c\delta/\varepsilon}\)，
\(1-r\lambda\ge c(\varepsilon+\delta)\)，故四次轴质量的分层求和给
\[
I_0(r,m)
\le C\int\frac{e^{-c\delta/\varepsilon}}
{(\varepsilon+\delta)^2}\,d\sigma_0
\le C\varepsilon^2.
\]
正 gap \(m\asymp\varepsilon^{-1}\) 是必要的；若省略它，高能轴谱会留下 \(O(1)\) 并破坏该结论。因此
\[
\boxed{\quad
\sigma_p([1-\varepsilon,1])
\le C\varepsilon^4+C\varepsilon s(p)
\quad\hbox{a.e. }p.
\quad}
\tag{C19}
\]
常数独立于 \(p,\varepsilon\)。

实际 joint OS measure 为
\(\Sigma(d\lambda,dp)=\sigma_p(d\lambda)\,dp/(2\pi)^2\)。
在 \(|p|\le\varepsilon\) 积分：
\[
\boxed{\quad
\Sigma\{\delta\le\varepsilon,\ |p|\le\varepsilon\}
\le C(\varepsilon^6+\varepsilon^5)
=O(\varepsilon^5).
\quad}
\tag{C20}
\]
第二项来自 \(\varepsilon\int_{|p|\le\varepsilon}|p|^2dp\)，不是 \(\varepsilon^6\)。这精确说明：即使把第三轴改进到三次 contact remainder，现有二维二次误差仍可留下五次 joint mass。

对深度 \(cR\)、尺度 \(R\) 的光滑体源，实际 spectral profile 的大小有
\[
|A_R(\lambda,p)|\le C_N R^3
e^{-cR(1-\lambda)}(1+R|p|)^{-N}.
\]
由 lattice Fourier 求和分部及 normal 支撑间隙可直接得到此界。若 isotropic low block mass 为 \(O(\varepsilon^\alpha)\)，dyadic 分层便给其平方 OS 范数 \(O(R^{6-\alpha})\)。所以五次质量仍是 \(O(R)\)；六次才足够给 \(O(1)\)。

六次低块质量对于要求所有这类体源具有统一 \(O(1)\) 平方范数也是必要的。取一个非负、非零、紧支撑的 product smooth bump，normal 支撑在 \([cR,CR]\)，横向支撑在固定倍数的 \(R\)-盒内。选充分小的固定 \(c'>0\)，则在 \(\lambda\ge1-c'/R\)、\(|p|\le c'/R\) 上，各项横向 phase 的实部统一为正，normal 因子统一有正下界，故 \(|A_R(\lambda,p)|\ge c''R^3\)。正联合谱立即给低块质量 \(O(R^{-6})\)。这里的必要性针对上述全体源预算，不是从 (C20) 的五次上界推断实际范数必定发散。

一个明确的充分横向增量是：在同一 normal cross-form 中，合法删去有限距离 polynomial contacts 后，把 (C18) 右端的 \(s(p)\) 改为 \(O(|p|^3)\)，并保持 normal source 的相同 \(\ell^2\) 预算。那才把横向贡献改为
\(\varepsilon\int_{|p|\le\varepsilon}|p|^3dp=O(\varepsilon^6)\)。
本稿未证明这条原模型估计，也不将轴向 (C15) 偷换成它。

## 6. 局部 heat-bath contact 不能改变这些尾条件

本节的热浴生成元记为 \(\mathcal H\)，与空间 OS 转移 \(T_3\) 完全区分。固定 local potential \(\psi\) 有真实 Gibbs 积分分部
\[
\langle\mathcal H\psi,A\rangle
=\tfrac12\sum_x\mathbb E[
r_x\delta_x\psi\,\delta_x A].
\tag{C21}
\]
若 \(A\) 不依赖 \(\psi\) 的翻转支撑，则配对为零。两个固定 local potentials 的 score covariance 也只有有限平移可以非零。

因此对
\[
q'=q-\mathcal H\psi
\]
而言，\(q'\)-\(q'\) 与 \(q\)-\(q\) 的 ordinary covariance 差是有限支撑核。对 normal displacement 超过该支撑范围的所有 \(n\)，所有横向位移上的两核准确相同。故其 Fourier 乘子只差有限 Fourier polynomial；对应规范 \(\kappa'\) 也只差 normal Fourier polynomial。

下面讨论正空间尾谱时，明确要求 \(q'\) 保持 \(q\) 的第三坐标反射偶性及横向反射字符。具体地，先对 \(\psi\) 作以 plaquette 中心为固定点的相关有限反射群字符投影，再定义 \(q'=q-\mathcal H\psi\)；\(\mathcal H\) 与这些格点对称交换，因此该投影准确保留所需字符。未经此投影或其他同等字符保证，前述 ordinary covariance 尾等式仍成立，但不能据此把 \(q'\) 直接当作同一反射偶 OS 向量。选择足够大的偶数安全 tail start \(N'\ge4\)，使移至层 \(N'/2\) 的剩余场支撑严格位于正半空间，且所有 \(n\ge N'\) 都超出有限 contact 支撑。Hausdorff 矩唯一性给相应尾测度
\[
\boxed{\quad
\sigma'_p(d\lambda)=
\lambda^{N'-4}\sigma_p(d\lambda),
\quad\text{以及}\quad
\sigma'_0(d\lambda)=
\lambda^{N'-4}\sigma_0(d\lambda).
\quad}
\tag{C22}
\]
这里 measure 的 shift 因子不能漏掉。\(\lambda=0\) 的质量可能被安全延迟删去，恰属于有限距离 contact；近 \(\lambda=1\) 的逆三次矩有限性和四次质量条件均保持等价。

对于范围 \(L_R=o(R)\) 的增长局部 scores，每个 \(R\) 都保持上述反射字符，并选择满足同样正支撑及 covariance 尾条件的安全偶整数 \(N'_R\ge4\)，可使 \(N'_R=O(L_R+1)\)。在 \(\lambda\ge1-R^{-1}\) 的窗口中，
\[
(1-R^{-1})^{N'_R-4}\sigma_0([1-R^{-1},1])
\le \sigma'_{0,R}([1-R^{-1},1])
\le \sigma_0([1-R^{-1},1]).
\tag{C23}
\]
左侧乘数趋一。因此任意大的 score 系数仍不能在这个保持局部性的范围内改变原来的宏观低能质量阶数。若范围达到 \(R\) 甚至更大，则支撑和正间隙本身必须重新支付，不能沿用这项结论。

与此同时，给定物理正间隙，local score 的所有负侧外态配对都准确为零，故剩余场与原场具有相同 OS 范数及分离线性响应。这一事实已在 peer SS47–SS49 明确证明；本稿没有把它改名为新 OS 收益。这里新增的是它与规范 \(\sigma_0\)、shift 因子及具体低能准则的直接连接。

固定来源为
[3.3.5 slow-spectrum-response.md](https://github.com/TheorySwampland/ising-model/blob/3a3508a4335e81173eb42b3517cce6b2e4fddad2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/slow-spectrum-response.md)，
commit \(3a3508a4335e81173eb42b3517cce6b2e4fddad2\)，
blob \(4d52eee2ad9e8e595c8a98e7dc64acbcfe6a2854\)。
本批全文读取了其 SS1–SS60、局部积分分部、全部谱矩层次和明确失败范围；仅采用局部 score 接触及分离响应等式。其 \(\mathcal H\) 的 slow spectral atom 或 Gaussian contact budget **不是**本稿空间 \(T_3\) 的 \(\sigma_0\)，两种谱没有被识别，也未把它对 \(E_g\) 键源的 Gaussian law 输入到本 \(T_{2g}\) shear。

## 7. 实际有限横截面 Ising 的严格非 contact 证据

下面模型用于检验普遍的“局部几何自动产生 exact contact”说法，**不是原题 \(\mathbb Z^3\) 无限自由临界态**。

取 tube
\[
(\mathbb Z/L\mathbb Z)^2\times\mathbb Z,\qquad
L\ge4\text{ 为偶数},
\]
原生最近邻、同一任意有限 \(\beta>0\)，横截面周期、纵向取 free thermodynamic limit。可以令参数数值恰为三维 \(\beta_c\)，但这不使 tube 变成三维临界模型。

设一层 spins 为 \(s\)，内层 Gibbs 指数为 \(K_\perp(s)\)。其真实 transfer matrix 是
\[
\mathsf T(s,t)=
\exp\!\left[
\tfrac12K_\perp(s)+\beta\sum_xs_xt_x+\tfrac12K_\perp(t)
\right].
\tag{C24}
\]
它等于正对角矩阵两侧夹住
\[
\begin{pmatrix}e^\beta&e^{-\beta}\\e^{-\beta}&e^\beta\end{pmatrix}^{\otimes L^2}.
\]
单自旋矩阵两特征值 \(2\cosh\beta,2\sinh\beta\) 都严格正；故 \(\mathsf T\) 正定且全部 entries 为正。除以 Perron 值得 \(0<T_L\le I\)，其 Perron 单位向量 \(\Omega_L\) 每项严格正。

取平面总剪切
\[
A_L(s)=\frac1L\sum_{x\in(\mathbb Z/L\mathbb Z)^2}q(x;s).
\tag{C25}
\]
坐标反射使 \(A_L\mapsto-A_L\)，故
\(\langle\Omega_L,A_L\Omega_L\rangle=0\)。
它不恒为零：全正配置中只把 \(0\) 和 \(e_1+e_2\) 两个 spins 设为负。将 \(\sigma=1-2\eta\) 代入平面和，常数项和一次项准确相消，正对角的负负 pair 恰一个，负对角没有，故
\[
\sum_xq(x)=4,\qquad A_L=4/L.
\]
因此 \(\xi_L=A_L\Omega_L\ne0\)，且 \(\xi_L\perp\Omega_L\)。

对每个有限 \(n\ge0\)，
\[
\boxed{\quad
\mathbb E[A_L(0)A_L(n)]
=\langle\xi_L,T_L^n\xi_L\rangle>0.
\quad}
\tag{C26}
\]
严格性来自正定 \(T_L\)，不靠数值枚举或临界近似。其谱在 \((0,1)\) 上有非零质量，因此 normal Fourier density
\[
\kappa_L(t)=
\int_{(0,1)}
\frac{1-\lambda^2}{1-2\lambda\cos t+\lambda^2}\,\mu_L(d\lambda)
\]
对 \(s=1-\cos t\) 严格递减，非有限 Fourier polynomial。平面剪切不是 finite-range covariance contact，也不能等于一个固定 finite-support normal heat-bath score；后者会由 (C21) 使全部足够远的 (C26) 精确为零。

有限横截面有自己的正 gap，故全部逆谱矩在每个固定 \(L\) 都有限。本例没有给 \(L\to\infty\) 的统一下界或阶数，也没有证明原题的 \(\kappa\) 非常数。它只排除不使用临界无限模型额外信息的局部恒等式和 exact-contact shortcut。尤其不能把 (C26) 外推为宏观应力的非零幅度。

## 8. 下一项真正的估计

当前可直接验证的对象是规范尾测度的
\[
\int(1-\lambda)^{-3}d\sigma_0,\qquad
\sup_{\varepsilon>0}\varepsilon^{-4}
\sigma_0([1-\varepsilon,1]),
\]
以及 (C18) 中允许合法有限距离 contact 后的 transverse remainder。第一项补第三法向 Dirichlet；第二项关闭轴向三次 remainder；只有与更强横向控制合用，才有希望支付 raw \(O(1)\) body-source 范数。

本稿没有证明其中任何一个新临界数值界成立。它给必要充分的实际谱测试、合法的 zero-fiber construction、精确的 normal-gap band transfer，以及 local heat-bath 无法改变尾阶的范围限制。所有原题量词、全部外态、固定/增长支持及空间谱与动态谱的区别保留。

