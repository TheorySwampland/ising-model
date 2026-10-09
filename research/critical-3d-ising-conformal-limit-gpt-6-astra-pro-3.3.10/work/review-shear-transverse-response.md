# Independent review: the actual third-normal cubic shear tail

日期：2026-10-09。审阅者：/root，与作者 /root/spectral_completion 不同。  
审阅范围：[shear-transverse-response.md](shear-transverse-response.md) 全文 ST1–ST45，及本次 §8 的小尺度量词修订。  
结论：**批准原态三次轴质量、五次 joint mass 与第三坐标法向 raw body 平方 OS 范数 \(O(R)\)**。这些结论不依赖原场矩前提 \(M\)。

这是一项新的实际估计。审阅者完整重建了两次 RP 的几何与不等式、真实 cube-center 的尾起点、有限宽 source 的归一化和有限最大值 bootstrap。没有将两个不同 OS 形式相乘，没有使用 sharp \(p=0\) 向量，也没有借助 continuum rotational covariance。

## 1. 采用的原态输入

第三批 shear-spectral-estimate.md 已审的 ordinary covariance multiplier 给
\[
0\le F(p,t)\le C,\qquad |F(p,t)-\kappa(t)|\le C s(p),
\quad s(p)=\sum_{i=1}^2(1-\cos p_i).
\tag{RS1}
\]
同一原 \(q_{12}\) 在 \(e_1,e_2\) 法向、实际自旋支撑严格位于正侧时有 \(C D_{12}\) 的 OS source bound。这一界可以作用于任意合法 site/bond 平移的 plane；并非只在原点或某个特定 profile 成立。

第四批 shear-contact-spectrum.md 与其独审已经从正第三法向 transfer 和全部 ordinary tail coefficients 构造了唯一 Hausdorff measure
\[
\widehat\kappa_n=\int\lambda^{n-4}\,\sigma_0(d\lambda),\qquad n\ge4,
\]
以及 almost-everywhere fibers \(\sigma_p\) 与 uniform finite total mass。root 在第四批已完整审核，本次只重新核对当前推导的尾起点和 cross-form 使用条件，不无目的重复旧有限 tube / plaquette checks。

所有这些输入是题面原临界自由态的已审结论。native diagonal plane \(x_1+x_3=0\) 对最近邻格点合法：该 plane 固定其上的格点，两侧在固定 plane spins 后无直接 crossing interaction。所需有限自由反射正性与无限原态传递已在原来源链中成立；不涉及任意角度的反射。

## 2. Cube-centered averaging 与符号

未平均的两个 face plaquettes 的物理中心不同，不能直接套用一张 scalar Gram 矩阵。ST9 只沿各自缺失方向做两项平均，三者准确位于
\(x+(1/2,1/2,1/2)\)，支持仍是同一个真实立方体的顶点。

逐配置计算给：反射在 plaquette 的一个方向为奇，在缺失方向为偶；交换一、三坐标将 \(\bar q_{12}\) 与 \(\bar q_{23}\) 互换而无负号。对
\(\vartheta(x)=(-x_3,x_2,-x_1)\)，恰有一个 plaquette 方向翻转，因此
\[
\vartheta\bar q_{12}(x)=-\bar q_{23}(-x_3-1,x_2,-x_1-1),
\]
另一个分量相同。主稿 ST10 的两个负号正确。

普通 covariance multiplier 被乘以
\(\cos^2(t/2)=(2+e^{it}+e^{-it})/4\)，故在 \(n\ge5\) 的准确尾变为
\[
\widehat{\bar\kappa}_n
=\int\lambda^{n-5}\frac{(1+\lambda)^2}{4}\,\sigma_0(d\lambda).
\tag{RS2}
\]
因 \(n-1\ge4\)，不会调用未有正 moment 表示的短 lag。乘数在整个 \([0,1]\) 上介于 \(1/4\) 与 \(1\)，不仅在低能端非零。因此 averaged measure 的三次估计准确传回原测度。

## 3. 第一次对角 RP 的 Gram entries

ST13 的 bump 在 \([-1/2,1/2]\) 严格正，保证所有整数 \(R\ge2\) 都有
\(a_R\asymp R\)。于是 \(v_R\) 的 L² norm 为一、L¹ norm 为 \(O(\sqrt R)\)，差分平方和为 \(O(R^{-2})\)。真实 half-center identity 是
\(v_R(-j-1)=v_R(j)\)。

三个方向乘积给三维 L² norm 一的 \(h_R\)。所以此处 \(D_{12}(h_R)=O(R^{-2})\)，不能误用 raw source 的 \(O(R)\) 数值。

对 ST18 的两种 polarizations，有
\[
\vartheta F_3(n)=-F_1(-n),\qquad
\vartheta F_1(n)=-F_3(-n).
\]
其所有 endpoint spins 在 \(n>2R+2\) 时严格位于对角正侧；主稿最终统一取 \(n=8R\)，有充分余量。

在同一 diagonal OS 空间中，两个 diagonal entries 都是
\[
D_R(n)=-E[F_1(-n)F_3(n)].
\]
它们相等靠原格点置换 \(x_1\leftrightarrow x_3\)，不是未证明的 continuum isotropy。两个 off-diagonal entries 均为 \(-N_R(n)\)，其中
\(N_R(n)=E[F_3(-n)F_3(n)]\ge0\) 是缺失方向的 coordinate OS norm。故
\[
\begin{pmatrix}D_R(n)&-N_R(n)\\-N_R(n)&D_R(n)\end{pmatrix}\succeq0,
\qquad 0\le N_R(n)\le D_R(n).
\tag{RS3}
\]
此处若漏掉 ST10 的负号，就会对后续量的正性作出错误解释；主稿没有遗漏。

## 4. 第二次坐标 RP 与 n/2

选 plane \(x_1=-n/2\)，且 \(n\) 为偶数。它是合法的 integer site plane。
\(\bar q_{23}\) 在第一方向为偶，故
\(\theta F_1(0)=F_1(-n)\)。\(F_1(0)\) 与 \(F_3(n)\) 的第一坐标支撑都在零附近，\(n/2>R+1\) 保证它们位于同一正侧。

对具体 ordinary cross expectation \(D_R(n)\) 作该 OS 空间的 Cauchy–Schwarz，得到
\[
D_R(n)^2
\le E[F_1(-n)F_1(0)]\,
\|\bar q_{12}(h_R(\cdot-ne_3))\|_\theta^2 .
\tag{RS4}
\]
第一因子平移 \(ne_1/2\)，再交换坐标一、三，准确成为 \(N_R(n/2)\)。第二因子用已知 \(e_1\) 的 \(D_{12}\) bound；第三方向的平均与切向 Dirichlet 差分交换且为 L² contraction，所以为 \(O(R^{-2})\)。得到
\[
0\le N_R(n)\le D_R(n)\le C R^{-1}\sqrt{N_R(n/2)} .
\tag{RS5}
\]

两次 RP 的合法性不同：第一次给同一 Gram 中的普通数值不等式，第二次重新表示这个特定普通 covariance 后才用另一个 OS Cauchy–Schwarz。没有在不同 Hilbert spaces 之间作未经证明的乘积运算。

## 5. Uniform transverse error 与半格 normal polynomial

把 covariance 替为 \(\bar\kappa(t)\) 的 ordinary convolution operator，在切向为恒等，记为 \(N_R^0(n)\)。RS1 给差 multiplier 的模不超过 \(C s(p)\)。
两个 source 的 Fourier 模相同，平移只加 unit phase，因此
\[
|N_R(n)-N_R^0(n)|\le C R^{-2}
\tag{RS6}
\]
对全部 \(n\) 一致。这里不要求差测度正，也不要求在第三方向有任何先验 regularity。

normal sum 的准确表达为
\[
N_R^0(n)=\int\lambda^{2n-5}A_R(\lambda)^2\,d\bar\sigma_0,\qquad
A_R(\lambda)=\sum_jv_R(j)\lambda^{j+1/2}.
\tag{RS7}
\]
审阅者独立算得
\(\sum_i v_R(i)\lambda^{-i}=\lambda^{1/2}A_R(\lambda)\)，
\(\sum_jv_R(j)\lambda^j=\lambda^{-1/2}A_R(\lambda)\)，两半幂准确抵消。切向 L² norms 为一，所以没有额外 \(R^2\)。虽然 \(A_R\) 单独含负幂，有限 source 的总指数均非负，\(\lambda=0\) 必须按原 finite polynomial 延拓；主稿如此处理。

当 \(n=8R\)、\(\delta=1-\lambda\le R^{-1}\) 时，normal kernel 至少为 \(cR\)；在 \(n=4R\) 时至多
\(C R e^{-3R\delta}\)。最后一步用 \(6R-5\ge3R\) 对 \(R\ge2\) 成立。故
\[
\begin{split}
N_R^0(8R)&\ge cR M(R^{-1}),\\
N_R^0(4R)&\le CR\int e^{-3R\delta}\,d\bar\sigma_0.
\end{split}
\tag{RS8}
\]
正常数可以很小，但对 \(R\) 统一。

合并 RS5–RS8：先在平方根内加入 \(CR^{-2}\)，再用
\(\sqrt{x+y}\le\sqrt x+\sqrt y\)。除掉 RS8 的 \(R\) 后，准确得到
\[
M(R^{-1})
\le C R^{-3/2}\left(\int e^{-3R\delta}\,d\bar\sigma_0\right)^{1/2}
+CR^{-3}.
\tag{RS9}
\]
这一步的 \(R^{-3/2}\) 与 additive \(R^{-3}\) 都已重算。

## 6. Bootstrap 不循环使用未知小尺度界

取 \(R=\lfloor r^{-1}\rfloor\) 将 RS9 扩到任意 \(0<r\le1/2\)，有
\[
M(r)\le C r^{3/2}J(r)^{1/2}+Cr^3.
\]
对每个 \(\varepsilon>0\)，
\(B_\varepsilon=\sup_{\varepsilon\le r\le1}M(r)/r^3\)
在证明任何幂律之前就有限，粗界为 \(\bar\sigma_0([0,1])\varepsilon^{-3}\)。

对 \(r\ge\varepsilon\)，按 \(\delta\le r\) 与 dyadic annuli 求和，仅调用半径至少 \(r\) 的 \(M\)，所以
\[
J(r)\le C B_\varepsilon r^3.
\]
高能端 \(\delta\asymp1\) 由同一定义中的 \(M(1)\) 支付。没有漏掉一个会破坏缩放的常数 tail，也没有在小于 \(\varepsilon\) 的尺度偷用待证三次界。

于是
\[
B_\varepsilon\le
\max\{8\bar\sigma_0([0,1]),\,C\sqrt{B_\varepsilon}+C\}.
\tag{RS10}
\]
它是有限实数之间的二次不等式，给统一上界，再让任意 \(r\) 选择 \(\varepsilon=r\) 即得 \(M(r)\le Cr^3\)。由 RS2 返回原 \(\sigma_0\)。这个闭合没有丢失 log，也不需要先证明某个较弱 power 再无限迭代。

## 7. 对数边界、band transfer 与 raw body

三次质量使 \(n\)-th 正尾 coefficient 为 \(O(n^{-3})\)，因而绝对一阶导数 Fourier 级数收敛，\(\kappa\) 有 C¹ even representative。把
\(1-\cos nt\) 在 \(n\le|t|^{-1}\) 与其补集分别估计，得到
\[
|\kappa(t)-\kappa(0)|
\le C(1-\cos t)\log\frac4{1-\cos t}.
\]
有限早期 even Fourier terms 只给 \(O(t^2)\)。逆 \(q<3\) 矩有限，逆三次只给 truncated logarithm；没有推出旧 C12 的有限逆三次前提。

对原未平均的 \(\sigma_p\)，正间隙 kernel
\(\lambda^{2m}/(1-r\lambda)^2\) 的横向误差仍是
\(Cs(p)/(1-r^2)\)。在 \(0<\varepsilon\le1/2\)、\(r=1-\varepsilon\)、
\(m=\lfloor\varepsilon^{-1}\rfloor\) 时，三次轴质量给 kernel integral \(I_0=O(\varepsilon)\)，低能带上的 kernel 下界是 \(c\varepsilon^{-2}\)。所以
\[
\sigma_p([1-\varepsilon,1])
\le C\varepsilon^3+C\varepsilon s(p).
\]
对 \(|p|\le\varepsilon\) 积分，两项都为五次。**审查发现并已修正一处量词**：上述 kernel 下界不能用于 \(\varepsilon=1,\lambda=0\)。作者已把该步骤限制到小尺度，再用已知 uniform fiber total mass 扩到 \(1/2<\varepsilon\le1\)；root 已读回实际修订。

对固定 smooth raw source、严格正的法向物理 gap，finite normal summation 和切向离散分部给
\[
|A_R(\lambda,p)|\le C_N R^3 e^{-cR\delta}(1+R|p|)^{-N}.
\]
在 joint dyadic boxes 上用五次质量，平方 amplitude 的 \(R^6\) 与 mass 的 \(R^{-5}\) 准确给 \(O(R)\)。法向指数依赖正的 gap，不能将此结论扩大为所有 profile 的无对数 Dirichlet multiplier inequality。

## 8. 已批准的推进和没有批准的外推

此次新证据真正关闭的是上一批尚开放的原第三法向低能预算：
\[
\sigma_0([1-\varepsilon,1])\le C\varepsilon^3,\qquad
\Sigma\{\delta\le\varepsilon,\ |p|\le\varepsilon\}\le C\varepsilon^5,
\qquad
\|q_{12}(h_R)\|_{\theta_3}^2\le C_hR.
\]

没有证明四次轴质量、六次 joint mass、raw 应力 \(O(1)\) 范数或任意外态的 bounded mixed response。三次 upper bound 也不是实际发散 lower bound。密度 \(c\delta^2d\delta\) 只校准 scalar bootstrap 的边界，不能宣称为 Ising 反例。

全部计算针对原 \(q_{12}\) 以及同一 \(Q^0_{12}=-\beta_cq_{12}/2\)。该第三法向结果可以与已证两个法向并用，但不确定一个共同 \(Z_T\)，更不支付 trace/Weyl 与 SCT 条件。主稿已正确保留这些界限；除前述已修正的小尺度量词外，没有发现未解决的证明问题。

