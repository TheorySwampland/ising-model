# 非作者独审：第三法向剪切的 Hankel–Hardy 接口

日期：2026-10-09 UTC。Ising 3.3.10，第六批。审阅者：/root/retained_transport；不是主稿作者 /root/spectral_boundary。  
完整审阅 [shear-spectral-boundary.md](shear-spectral-boundary.md) 的 SB1–SB26、全部范围和来源声明。  
**结论：批准主稿所列全部已证结论。没有本次发现而尚未修正的数学问题。**

批准的是：原临界自由态中、原同一 plaquette shear、全部有限严格正侧 complex/signed profiles、合法 coordinate site/bond 反射面的真实 OS Dirichlet 与边界权重上界；其整个 off-diagonal sector 的同一 OS 范数推广；以及在已给定 cross-form 和正尾表示下，三次质量与第三法向全 profile OS 界的等价。没有批准 ordinary multiplier 的无对数二次模、对角应力的同级 OS 界、raw O(1) 应力、非零 Ward 幅度或原完整题面。

此审查按解析证明完成，不通过重跑第五批 checker 或有限截断数值谱来代替临界论证。

## 1. 对象与输入确实是原同一个 shear

本次完整读 SB 主稿；另读回 [shear-spectral-estimate.md](shear-spectral-estimate.md) S1–S28 的谱、原生反射和 OS 推导，核对：

- q 的真实 anchor 与四个原自旋端点；
- 普通乘子 F 有界、K 只在第三坐标卷积、S5 是双线性 cross-form；
- 前两个法向的 S6 支撑条件包含所有端点，且涵盖合法 site/bond 反射；
- Q^0_{12}=-βq/2，完整对称收缩确实把非对角项计两次。

另读回 [shear-contact-spectrum.md](shear-contact-spectrum.md) C4–C14 的规范尾构造和 ordinary modulus 等价，以及 [shear-transverse-response.md](shear-transverse-response.md) ST32–ST39 的 cubic bound 输出和证明步骤。此次没有宣称重新完成第五批全部 mixed-polarization bootstrap 的独立证明；采用其已发表、已独审的原态结论。该采用量词足够供应 SB4–SB6。

尾表示只有 n≥4。主稿先用真实 cubic mass 得安全大 lag 的 O(n^{-3})，再用 κ 的有界性吸收有限短 lag。短 lag 可以有不同符号，证明没有给它们追加正性或删除它们。SB10 使用绝对值，恰好允许这种真实范围。

## 2. 独立重建半轴矩阵估计

对 τ=0、1，核的最小分母 n+m-τ 分别为二、一。取绝对值并对称使用
\[
2|u_nu_m|\le |u_n|^2+|u_m|^2
\]
给
\[
\left|\sum_{n,m}\overline u_nu_m b_{n+m-\tau}\right|
\le A\sum_n|u_n|^2
\sum_{m\ge1}(n+m-\tau)^{-3}.
\]
尾和满足
\[
\sum_{\ell\ge n}\ell^{-3}
\le n^{-3}+\int_n^\infty x^{-3}dx
\le\frac{3}{2n^2}.
\]
这个估计包含 n=1 的最邻近层和全部短 lag，常数独立于 profile 长度；不需要 Hankel 矩阵为正。复系数同样成立。

主稿没有将离散 Hardy 当作缺少边界条件的口号。独立重建其矩阵
\[
H_{nj}=n^{-1}\mathbf1_{j\le n},\qquad w_n=n^{-1/2}
\]
后，weighted row 与 column bounds 分别是 2w_n 和 3w_j。加权 Schur 给 \(\|H\|^2\le6\)。取 \(d_j=u_j-u_{j-1}\)、u_0=0，就有 Hd=(u_n/n)，从而 SB12。

有限 u 的 d 在最后一个非零值之后还有回到零的跳跃；这个项属于 \(\sum_{j\ge1}|d_j|^2\)。若删掉它或者把 u 延拓为非零常数，证明都会变更。主稿保留了它，并只把这个完成解释为 OS vector completion。

关键区别确实在 n+m 而非 |n-m|。前者产生边界距离 n^{-2}；通常卷积核的 row sum 不会随 n 衰减。故本论证可以得到正半轴 form 的 Dirichlet bound，同时保留 ordinary Fourier 模连续性的 logarithm，并无矛盾。

## 3. Site/bond 反射几何及 cross-form 的位置

第三坐标反射对 q12 没有 shear 符号，因为其四个端点第三坐标相同。反射面 x3=c/2、m_c=floor(c/2) 时，严格正侧恰好是 x3≥m_c+1。写原层 m_c+m、反射层 c-(m_c+n)，差为
\[
n+m-(c-2m_c)=n+m-\tau_c.
\]
因此：

- site 面 τ_c=0：最小反射距离二；
- bond 面 τ_c=1：最小反射距离一；
- c0 不出现，但 c1、c2、c3 不能省去。

K 在前两坐标为 identity，故其 reflected form 真正沿每条固定横向格点的法向半线分解成上述 Hankel form。Fourier 约定带来的正负指标由 κ 的实偶性吸收。

实际 OS form 和该 K form 之差，用已证 ordinary S5 对 R_cg,g 比较。反射保持 D12，因而余项是 C D12(g)。没有把 F−κ 作为正测度或正算子，也没有同时使用不同法向的 OS 形式。真实 μ 的 RP 只负责整个左侧非负。

把每条半线零延拓至 n≤0 后，
\[
\sum_{x_\perp,n\ge1}|u(n)-u(n-1)|^2=D_3(g)
\]
是准确的重编号。两个端点的跳跃都在同一个完整单位差分和内。因此 SB16 加 Hardy 直接给 SB8、SB9，没有 a-dependent 常数或缺失的靠面层。

## 4. Arbitrary 外态和完整非对角部分

SB18 只是同一个已构造 OS Hilbert 空间的 Cauchy–Schwarz，保留外态真实范数。SB19 由 n≥L 时 n^{-2}≤L^{-2} 得到，不要求法向 profile 光滑；第五批固定 shape/positive-gap 的 O(R) body bound 确实是其特例。

原 q12 的前两法向已由 S6 给 C D12。与新第三法向结合后，在任意一个固定 coordinate OS 空间中，q12、q13、q23 各有 C D 的 bound。完整非对角 tensor 为
\[
-\beta_c\sum_{i<j}q_{ij}(E_{ij}),
\]
所以三项 triangle/Cauchy–Schwarz 就给 SB20。这里既没有遗漏 off-diagonal factor two，也没有要求不同分量 ordinary covariance 为零。

各 profile 的差分作用在自己的真实 anchor 格点。固定半格中心平移不改变该差分，但正侧条件仍须以四个端点核查。主稿明确保留此项，未扩大到仅中心在正侧的源。

对角 \(E_g\) 只有旧 ordinary 方差结论，不能由 SB20 的三项相加补齐。主稿的限制正确；其 OS completion 也没有被误写为无限自旋和的 ordinary L² 收敛。

## 5. 必要性：限序和正尾种子均合法

反向证明使用固定 nonnegative bump u∈Cc∞((1,2))。对足够大整数 R，Riemann 和给 \(\sum a_R\ge cR\)；法向平方差为 O(R^{-1})。作者最终正文把这一范围写作 R≥R_u≥4，避免对可能没有任何非零采样的任意小 R 作错误下界。

固定这个 R 后再取横向归一化 bump v_L。准确有
\[
D_{12}(v_La_R)=O(RL^{-2}),\qquad
D_3(v_La_R)=O(R^{-1}).
\]
S5 的 reflected error 也是 O(RL^{-2})，因此令 L→∞ 后从假定 OS bound 得 SB22。没有构造 sharp p=0 的 OS 状态，也没有同时令两个尺度发散而遗漏常数。

n,m∈(R,2R) 使 n+m 严格超过安全尾起点四。有限双和故可逐项用 C7，正谱表达按多项式 \(\sum a_na_m\lambda^{n+m-4}\) 理解 λ=0。写作 λ^{-4} 倍平方只是记号；没有真的在 λ=0 除以零。

限制 λ≥1−1/R 后，R≥4 且 n≤2R 给统一下界 λ^n≥e^{-4}，而 \(\sum a_n\ge cR\)。于是正 form 至少 cR² times 低能质量，和 CR^{-1} 上界合并即 SB23。最后取 R=floor(ε^{-1})，用 ε≤1/R、R≥(2ε)^{-1} 和单调性，得到全部小实 ε 的三次界；固定较大 ε 用有限总质量吸收。

这证明必要性所需的全部尺度，而非仅沿某个特殊 R 序列。它依赖已固定的 S5/C7 结构；没有宣称每个任意 RP 模型的 OS bound 都具有相同谱表述。

## 6. Poisson 校准和 ordinary modulus 的区分

SB25 的 κ 是非负 Poisson mixture。其 s=0 值的 integrand 为
\((1+\lambda)(1-\lambda)\)，所以统一有界；其 Fourier coefficient 是
\(\int\lambda^{|n|}(1-\lambda)^2d\lambda\)。定义 σ0=λ^4ν 后，n≥4 的正确尾起点完整保留。

σ0 的低能质量确为三次，逆三次矩却含 \(\int_0^{1/2}\delta^{-1}d\delta\) 而发散。直接从 Poisson kernels 相减，正好得到 SB26 的
\[
s\int_{1/2}^1
\frac{2\lambda(1+\lambda)\delta}{\delta^2+2\lambda s}\,d\lambda.
\]
在 λ∈[1/2,1] 的上下常数比较后，这是
\(s\int_0^{1/2}\delta/(\delta^2+s)d\delta\)，与 s log(1/s) 同阶。与此同时 c_n=O(n^{-3}) 已足以支付半轴 Hankel–Hardy 界。

因此本校准确实区分两个接口。但它只是指定标量谱，不满足原 Ising 全 tensor RP 的构造要求；主稿没有越过这一边界。旧 C12 的逆三次矩等价只针对 ordinary Fourier 二次模，仍然正确。新结果改变的是“必须先关闭它才能获得全 profile OS Dirichlet”这一过强接续要求。

作者随后将 SB §6 的失败记录明确绑定到实际旧文本；审阅者已读回其最终修订和 [open-estimate.md](open-estimate.md) §11.1 原句：“要获得无对数的任意 profile 第三法向 Dirichlet 界，需要越过这个边界”。这确实是本 unit 先前接续判断的过强必要前置，不应归因于读者的一种误解。SB8–SB17 与 SB21–SB23 正面提供更正依据；C12–C14 和旧 ST 的数学证明仍在准确范围内成立。本项修订只明确历史错误与来源，没有改变 SB1–SB26 的公式或此次批准范围。

## 7. 批准范围与研究意义

本次独立重建支持 SB1–SB26 在主稿范围内成立。新增工作有真实意义：第五批已经取得的 cubic mass，现在供应任意形状、符号、支撑和深度的第三法向 OS source 接口，不再只供应固定 smooth body，也不必等待尚未证明的逆三次矩有限。

它仍给 raw body 的平方范数 O(R)，不会自动变成 raw O(1) 应力。原张量对角部分、非零统一 Z_T、trace/Weyl、canonical stress contacts、SCT 连接区域和原纯幂全网格非 Gaussian 标度极限仍需独立估计。本审查不将 source Sobolev bound 当作这些 Ward 结论。

