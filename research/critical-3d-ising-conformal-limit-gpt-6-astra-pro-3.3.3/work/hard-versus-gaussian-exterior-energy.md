# 硬边界与 Gaussian 记录的有限能量差：DSS 补揭公式、FKG 衰减及空间尾

Adopted in Ising 3.3.3, batch 53, after the [complete independent review](review-hard-versus-gaussian-exterior-energy.md). The original finite model, full hard boundary, target support, and fixed-R order are retained. Historical author text below is unchanged; this is not scale-uniform hard-strip recovery. [Sources and participation](../input/hard-boundary-and-peer-source-audit.md).

2026-10-08 UTC。Ising 3.3.3，作者 retained_profile_continuation。新有限推导候选，待非作者复核。本文保留原 ferromagnetic couplings 与观察域，不假设 uniform Gibbs spectral gap。得到显式有限上界；现有 SQ 预算仍不能给 strip 外目标所需的尺度统一大强度恢复。已发表 RP / UE 不作任何修改。

## 1. 原有限模型与准确比较

令 \(\Lambda\) 为有限图，原 prior 是有限耦合、零场 pair-ferromagnetic Ising。固定观察集 \(I\subset\Lambda\)，硬记录为 \(\mathsf H=\sigma_I\)，Gaussian 记录为
\[
Y_i=\sqrt{s_i}\sigma_i+N_i,\quad i\in I,\qquad
N_i\text{ 独立标准正态},\quad s_i\ge0.
\tag{HG1}
\]
噪声独立于全部 spins。目标可以是正线性 \(X=\sum_jb_j\sigma_j\)、\(b_j\ge0\)，或者
\(F=\Phi(A_1,\ldots,A_m)\)、\(A_a=\sum_j a_{a,j}\sigma_j\)，其中 \(\Phi\) 对 Euclidean 范数 one-Lipschitz。定义正 envelope
\[
Z=\sum_j b_j\sigma_j,\qquad
b_j=\|(a_{1,j},\ldots,a_{m,j})\|_2,\qquad
\Delta_s(F)=E[E(F\mid\mathsf H)^2]-E[E(F\mid Y)^2].
\tag{HG2}
\]
正线性目标直接取 F=Z=X。令 \(g=E[F\mid\mathsf H]\)、\(h=E[Z\mid\mathsf H]\)。虽 \(\mathsf H\) 不包含独立 Gaussian 噪声，\(\sigma(Y)\subset\sigma(Y,\mathsf H)\) 真正嵌套，且 \(E[F\mid Y,\mathsf H]=g\)。故
\[
\Delta_s(F)=E\operatorname{Var}(g\mid Y)\ge0 .
\tag{HG3}
\]
这不是把两个原记录的 sigma-fields 错认成直接嵌套。

以下“外部目标”指所有 \(a_{a,j}\)（或 \(b_j\)）在 I 上为零。置
\(B=\{i\in I:\exists j\in\Lambda\setminus I,\ J_{ij}>0\}\)。
有限 Gibbs Markov 性给 \(g,h\) 只依赖 \(\sigma_B\)，且 \(E[F\mid Y,\sigma_B]=g(\sigma_B)\)。因此只补揭完整内边界 B 就能达到硬记录的目标能量。这里 Y 仍包含 I 的全部 Gaussian 坐标。对一般非外部目标，下节改用 B=I 也成立。

## 2. 精确补揭恒等式与标量残余

以确定顺序 \(i_1,\ldots,i_n\) 揭示 B。令
\(\mathcal O_k=(Y_{I\setminus\{i_k\}},\sigma_{i_1},\ldots,\sigma_{i_{k-1}})\)，
\[
m_k=E[\sigma_{i_k}\mid\mathcal O_k],\qquad
a_k=\frac{E[F\mid\mathcal O_k,\sigma_{i_k}=+1]
-E[F\mid\mathcal O_k,\sigma_{i_k}=-1]}2.
\tag{HG4}
\]
不包含本点 Gaussian channel 是关键：本点 likelihood 在固定 \(\sigma_{i_k}\) 后为常数，所以 \(a_k\) 确实不依赖 \(Y_{i_k}\)；且本点噪声在给定 \(\mathcal O_k\) 后仍是独立 BPSK channel。记
\(v_s(m)=E\operatorname{Var}(\sigma\mid\sqrt s\,\sigma+N)\)，其中 \(E\sigma=m\)。二值回归与 martingale 正交精确给
\[
\boxed{\ \Delta_s(F)=\sum_{k=1}^n E[a_k^2 v_{s_{i_k}}(m_k)]\ }.
\tag{HG5}
\]
证明时先在 \((Y,\sigma_{i_1},\ldots,\sigma_{i_{k-1}})\) 下计算新增 pin 的条件方差，再对本点 Gaussian noise 条件积分。它不是一次把不同背景下的增量相加。

Bayes quadratic risk 是先验概率的凹函数，且在 \(m\mapsto-m\) 下对称，故 \(v_s(m)\le v_s(0)\)。平衡先验的直接 density 计算给
\[
k(s):=v_s(0)=e^{-s/2}E[\operatorname{sech}(\sqrt s\,N)]
\le e^{-s/2}\min\{1,\sqrt{\pi/(2s)}\}\ (s>0),\quad k(0)=1.
\tag{HG6}
\]
积分 \(\int_{\mathbb R}\operatorname{sech}x\,dx=\pi\) 给第二界；标量线性预测还给 \(k(s)\le(1+s)^{-1}\)。然而不能使用 \(v_s(m)\le(1-m^2)k(s)\)：直接对 Gaussian 密度对称化可得
\[
\frac{v_s(m)}{1-m^2}
=e^{-s/2}E\frac{\cosh(\sqrt s N)}
{1+(1-m^2)\sinh^2(\sqrt s N)}
\longrightarrow1\quad(|m|\to1,\ s\text{ 固定}).
\tag{HG7}
\]
因此不能把每个未知偏置背景下的 hard increment 统一乘一个小于一的平衡先验残余因子。

给定 \(\mathcal O_k\)，原模型只增加任意实外场与已有 pins，没有新增 pair coupling。DSS Theorem 1.1 的 normalized single-pin 形式，加上有限有序 spin coupling，给
\[
|a_k|\le C_{i_k}:=\sum_j b_jG_\Lambda(i_k,j),\qquad
\boxed{\ \Delta_s(F)\le\sum_{i\in B}C_i^2 k(s_i)\ }.
\tag{HG8}
\]
对 Lipschitz 目标，有序 coupling 下
\(|F(\sigma^+)-F(\sigma^-)|\le\sum_jb_j(\sigma_j^+-\sigma_j^-)\)，再用逐 spin DSS 即可。可将 \(G_\Lambda\) 换成删除已揭 pins 后的 free induced graph covariance，得到顺序相关但确定的更小预算。没有需要下界的 \(1-m_k^2\) 分母。

## 3. 正 envelope 支配全部 Lipschitz 目标的硬／软能量差

对任意两个有序 hard configurations \(u\le v\)，有限 ferromagnetic Gibbs laws 在这两个 pin patterns 下有有序 coupling。由同一系数范数不等式，
\[
|g(v)-g(u)|\le h(v)-h(u).
\tag{HG9}
\]
这种 coupling 可用共同 heat-bath uniforms 构造；有限链的平稳极限足够，不需要任何尺度统一混合速率。于是 \(h+g\) 与 \(h-g\) 都递增。给定 Y 后，完整 spin law 仍是原 ferromagnet 加实外场；其 I 边缘保留 FKG association。所以
\[
\operatorname{Cov}(h+g,h-g\mid Y)\ge0,\qquad
\boxed{\ \Delta_s(F)\le\Delta_s(Z)\ }.
\tag{HG10}
\]
这一步不要求 \(\Phi\) 单调。它把 BL 外部目标的恢复准确归约到同支持的正线性 envelope，而没有把支持移入观察 strip。

## 4. FKG 与 Gaussian filtering 的有限 Riccati 界

取 \(s_i=tq_i\)、\(q_i>0\)。外部目标时，记 \(D=\Lambda\setminus I\)，并定义确定的 free exterior 势
\[
c_i=\sum_{j\in D}b_jG_{D\cup\{i\}}(i,j),\quad i\in B,\qquad
c_i=0\ (i\in I\setminus B),\qquad
K=\sum_{i\in B}\frac{c_i^2}{q_i}.
\tag{HG11}
\]
所有 \(G_{D\cup\{i\}}\) 保留 induced 原 couplings。固定其余 hard spins 后，翻转 i 只在外部邻居上改变 field；DSS 在 \(D\cup\{i\}\) 上给 h 的每点 half-oscillation 至多 \(c_i\)。故 \(\ell=\sum_i c_i\sigma_i\) 满足 h 与 \(\ell-h\) 递增。在任意 Gaussian 后验下，FKG 给
\[
\operatorname{Var}(h\mid Y_t)
\le\sum_i c_i\operatorname{Cov}(h,\sigma_i\mid Y_t),\qquad
\operatorname{Var}(h\mid Y_t)^2
\le K\sum_iq_i\operatorname{Cov}(h,\sigma_i\mid Y_t)^2.
\tag{HG12}
\]
只在这里用正线性 envelope 的单调性；对一般 \(\Phi\) 不能直接把 g 代入第一式。

用等价连续记录 \(dO_{i,t}=\sqrt{q_i}\sigma_i\,dt+dB_{i,t}\)。终点充分，归一化后即 HG1。有限 Bayes formula 和 Itô 给
\[
dE[h\mid O_{[0,t]}]
=\sum_i\sqrt{q_i}\operatorname{Cov}(h,\sigma_i\mid O_{[0,t]})\,dW_{i,t},
\]
其中 W 是 innovation Brownian motion，所有有限 spin 函数有界。对 \(i\in I\)，\(\operatorname{Cov}(h,\sigma_i\mid Y_t)=\operatorname{Cov}(Z,\sigma_i\mid Y_t)\)，所以这是原目标在实际 Gibbs 后验下的 covariance。令 \(D_Z(t)=E\operatorname{Var}(h\mid Y_t)\)，martingale isometry、HG12 与 Jensen 给
\[
D_Z'(t)=-\sum_iq_iE\operatorname{Cov}(h,\sigma_i\mid Y_t)^2
\le-D_Z(t)^2/K .
\tag{HG13}
\]
因此若 \(K>0\)，
\[
\boxed{\ \Delta_{tq}(F)\le D_Z(t)
\le\frac{D_Z(0)}{1+tD_Z(0)/K}\le\min\{D_Z(0),K/t\}\ }.
\tag{HG14}
\]
\(K=0\) 时 h 是常数，HG10 给两种目标的差都为零。这里使用的是后验 association 和可观察 Gaussian filter；没有引入 Gibbs Poincaré 或 spectral-gap 假设。

对平直单侧 boundary，i 在 \(D\cup\{i\}\) 中是只有一个外部邻居 \(i^\uparrow\) 的叶子，直接求和给
\[
c_i=\tanh\beta\sum_{j\in D}b_jG_D(i^\uparrow,j).
\tag{HG15}
\]
这是既有 SH11—SH12 的 free-halfspace response，不能换成未证明的 critical killed-walk kernel 或表面幂律。

## 5. 同 SQ 的有界硬观察域：可得什么强度窗口

这段仅处理固定有界 \(0\le r\le L\) 的完整硬观察域 \(I_R=\{i:r(i/R)>0\}\) 本身有界于一个固定 \(O(R)\) 容器，其完整内边界 \(|B_R|\le C R^2\)，并有
\(\inf_{i\in B_R}w_i r(i/R)\ge a_*>0\)。
例如 \(r=\mathbf1_\Omega\)、\(\Omega\) 为固定有界多面体的硬区域；不是把无限 strip 擅自截为一个 patch。取原 bulk normalization
\[
q_i=w_i r(i/R)/\lambda_R,\quad
a_{a,j}=w_j\phi_a(j/R)/\sqrt{V_R},\quad
B_0=\sum_a\|\phi_a\|_\infty^2.
\tag{HG16}
\]
所有 \(\phi_a\) 在观察域上为零。同一 SQ 的 \(W_R\asymp R^3\)、\(V_R\asymp W_R\lambda_R\)、\(F_i\le\lambda_R\) 给
\(C_i^2,c_i^2\le B_0\lambda_R^2/V_R\lesssim B_0\lambda_R/R^3\)，以及 \(D_Z(0)\le\operatorname{Var}Z\le B_0\)。所以 HG8、HG14 给
\[
\Delta_{\alpha q}(F)\le
\min\left\{B_0,\ C B_0\frac{\lambda_R}{R}
k(a_*\alpha/\lambda_R),\quad
C B_0\frac{\lambda_R^2}{\alpha R}\right\}.
\tag{HG17}
\]
其中第二项是乘积 \((\lambda_R/R)\,k(a_*\alpha/\lambda_R)\)。应用时先固定 R、有限 \(I_R\) 与有限 source，过 outer free-volume 极限后才恢复固定可和 source；GKS 给同一无限态 covariance 上包络。本段没有无穷观察集。若 profile 在其边界趋零，上述正下界可能失败，必须保留实际 \(q_i\)，不能默认 \(a_*>0\)。

HG17 保证的一个明确大精度区间为
\[
\frac{a_*\alpha_R}{\lambda_R}
-2\log(\lambda_R/R)\longrightarrow+\infty.
\tag{HG18}
\]
特别是足够大的 \(\alpha_R\) 为 \(\lambda_R\log R\) 量级时可以使用。它不是必要强度阈值。对所需顺序
\(\lim_{M\to\infty}\limsup_{R\in{\rm SQ}}\sup_{\alpha\ge M}\Delta_{\alpha q}(F)\)，固定 M 时各原 site precision 仍趋零，而 \(\lambda_R/R\gtrsim R^{1/2}\)；HG17 只留下平凡 \(B_0\) 上界。故这些原零场 envelope 预算尚不能证明尺度统一的 \(\alpha\)-tail，即使另沿同 SQ 的 \(\delta_R\to0\) 子列也没有现成改善。

## 6. 完整 Gaussian strip 的空间尾与剩余量

若 I 是切向无限的 strip，\(q_i=w_i r_i/\lambda_R\)、\(0<r_i\le L\)，HG11 的 K 一般不能由有界 patch 估计。考虑原统一 \(\beta>0\) 的坐标平行 strip，选择其外侧半空间包含某个 \(b_x>0\) 的完整平直边界。HG15 与沿该外部半空间最近邻路径的 GKS comparison 给 \(c_z\ge b_x(\tanh\beta)^{C_R+|z|_1}\)，其中 \(C_R\) 对固定 R 和该目标点有限。于是每个固定 R 上，沿切向 \(|z|\to\infty\)，
\[
\frac{c_z^2}{q_z}\ge
\frac{\lambda_R b_x^2}{L}
(\tanh\beta)^{2C_R+2|z|_1}e^{|z|_2^2/(2R^2)}
\longrightarrow+\infty.
\tag{HG19}
\]
这些路径都可先放入有限 free graph，再单调穷尽成 free exterior covariance；无需构造一个新的无穷条件 hard law。因此这个明确的 free-exterior envelope 给 \(K=\infty\)。这是 HG14 预算的严格空间尾障碍；没有证明真实能量差不趋零。HG8 的不加 \(1/q_i\) 的边界和则未被此论证判为发散，但现有 full-space infrared 上界也不能自动给其整个无穷边界的一致可和性。

若只补揭有限 patch \(B'\subset B\)，其精确 martingale 和只等于
\(P_{Y,\sigma_{B'}}(F)-P_Y(F)\)；还留下
\[
P_{\mathsf H}(F)-P_{Y,\sigma_{B'}}(F)\ge0.
\tag{HG20}
\]
没有估计该项就不能声称原整面恢复。固定 finite I 时令所有 \(s_i\to\infty\) 的极限当然由 HG8 成立；这不能交换成 R 先趋∞的大 bulk-strength 极限。

需要继续控制的原有限量仍是 HG5：保留整个 Gaussian 背景后的随机半差 \(a_k\) 与偏置 \(m_k\)。把 \(a_k\) 全部换成零场上界会丢掉 interior Gaussian 记录对外部目标的累计屏蔽；DSS 给逐场上界，没有给这项累计衰减。本文提供有限恒等式、明确的已有预算与其失效位置，不宣称 strip 外恢复、microscopic-plane CP17、正 Binder 幅度或完整共形极限。

## 来源与本次检查范围

Normalized DSS 与 scalar innovation 的旧基础来自 [EG §2—3](https://github.com/TheorySwampland/ising-model/blob/be8662c23dbeedba636d306c348553edc22e64d7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/complete-posterior-energy-comparison.md)，此次读取 published LF 1—122；有序 coupling / BL envelope 基础是 [BL §1](https://github.com/TheorySwampland/ising-model/blob/be8662c23dbeedba636d306c348553edc22e64d7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/bounded-lipschitz-posterior-pruning.md)，此次 published LF 1—49，另先读过 local LF 1—125。SH 全文 222 LF 已读，HG15 与其已有叶子恒等式相同；SQ245 LF 在本人的 WF 独审中全文读过，当前重新核对同一 blob。

[DSS primary](https://arxiv.org/html/2107.09243v3) 此次重新打开 setup / Theorem 1.1 / Corollary 1.3 的 LF 48—81，允许任意实场和既有 signed pins；没有新作整篇证明审核。其 Corollary 1.8（此次 LF 89—109）只在 \(\beta<\beta_c\) 给 uniform strong mixing，不能在这里调用。HG5—HG14 的当前组合、biased MMSE 检查、几何与空间尾推导均在本文写出。Root 冻结前重算过 Riccati 主链，并要求核清 patch / whole-plane 范围；这些交流不计为完整非作者审稿。本文仍等待独立完整复核。没有新数值测试、变更原耦合、边界 replacement、其他 unit 修改或未经证的极限状态替换。
