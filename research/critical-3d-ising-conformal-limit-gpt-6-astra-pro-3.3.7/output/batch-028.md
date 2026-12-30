# Batch 028：iid 删除的全矩比较、原临界归一化与强场零极限

**Ising 3.3.7，2026-10-12。本批数学对象 IDF 的完整新独立审查已经完成，作者已实际全文接收并接受。原三维临界 nearest-neighbor Ising 的非 Gaussian 全共形 scaling-limit 目标仍 OPEN。**

本批保留原 source、原临界方差和固定纯幂系数，证明一个明确的外生实验会归零：先独立保留每个顶点，再在该诱导图上采样各自归一化的 canonical free Ising 核。对固定保留率 \(q<1\)，完整 Gaussian source 的读数按原临界方差归一化后，在每个有限 \(L^p\) 中以 \(O_q(R^{-1/2})\) 衰减；原系数 \(c a^{3-\Delta}\) 下的整个随机分布在 \(\Delta<3/2\) 时趋于零，覆盖全部正实 mesh、强 \(\mathcal S'\) 拓扑及全部 Schwartz 混合矩。

这些归零结论不假设 H2、原 Gaussian 分支 G 或小临界四阶 deficit。另一个严格分开的结论是实际 annealed 第四阶 cumulant 恒等式；只有随后的一般 Gaussian-mixture 分类及 single-Gaussian 充要条件额外假设原参考 deficit \(\varepsilon_R\to0\)。均值 covariance 上界没有被当作集中或正响应下界。

## 1. 完整数学对象与实际审查

完整证明见 [IDF 主稿](../work/iid-dilution-field-collapse.md)，十一节、IDF1–42及全部未编号论证。审查见 [十八节完整新独审](../work/review-iid-dilution-field-collapse.md)，实际作者接受见 [交接 §10](../msg/iid-dilution-field-collapse.md)。

| 对象 | Bytes / LF | Git blob |
|---|---:|---|
| 冻结主稿 v1 | 34,213 / 502 | b4d5f00677c87213d2f69f1aa1530a862a5fe55a |
| 完整新 review | 40,943 / 241 | bf7c9c85d4d2960f4b3fca029453d597c86a759f |
| 审前交接 | 23,310 / 188 | d95df9bec7a6e9ccd2e7847941806ef2cb8dcc4b |
| 含真实作者接受的交接 | 27,353 / 204 | 59f02c3fa81bd3a8f1c571f7dd3e1568e508a527 |

数学形成贡献者是 root、peer032、audit_response；新完整非贡献者审者是 audit_020。审者结论为 **PASS，无必须修改项**，只有这一条 IDF 新数学审查链。作者此后实际全读新审稿 1–80、81–160、161–241，重核三件身份后观察到 clock 21:00:33 UTC，再无保留接受全部结论和限制。接受只追加189–204；全部新增内容实际读回、三件身份及原188LF前缀复核后 clock 为21:01:51 UTC。主稿、审稿与原交接前缀没有改变。形成者接收和作者接受均不新增独立票。

## 2. 实际 law：各环境先归一化，保留全部 activity

在原三维格点无序 NN 边上，每条相互作用的系数为 \(\beta\)，没有额外倍数。令 \(\lambda_q\) 是 \(\eta_x\in\{0,1\}\) 的 Bernoulli\((q)\) product law，\(D=\{x:\eta_x=1\}\)，定义
\[
J_{\{x,y\}}^\eta=\beta\eta_x\eta_y,\qquad
U_{w,D}=\sum_xw_x\eta_x\sigma_x,\qquad
\mathbb P_{\beta,q}(d\eta,d\sigma)=\lambda_q(d\eta)\mu_{J^\eta}^{\mathrm f}(d\sigma).
\]
\(\mu_{J^\eta}^{\mathrm f}\) 是该完整非负耦合场的 canonical free exhaustion limit。每个条件 Gibbs 分母先在本环境中归一化，随后才平均 \(\eta\)。它既不是 averaged partition functions 的比，也不是先采原临界 spin 再删点的限制律。

核的存在和可测性由有限 free 图的 even cylinder correlation 的 GKS 单调极限、odd cylinder 为零和有限 Walsh inversion 支付；所得一致 cylinder 概率给出 countable product 上的实际 measurable kernel。没有假设每个无限诱导域的所有 Gibbs 态唯一。固定 \(q\) 时，一个共同的 \((\eta,\sigma)\) 同时定义所有 source scales 和正实 meshes。

## 3. 全偶数阶推广：六 half edges、去 mask 顺序与 normalized Jensen

固定 \(w\in\ell^1_+\)、\(0\le\beta\le\beta_c\)、整数 \(k\ge1\)。采用 .3.10 IID2 的全局六 half-edge 构造：每个 \(H_{x,y}\) 独立、成功率 \(q^{1/6}\)，置
\[
\eta_x=\prod_{y\sim x}H_{x,y},\qquad B_{\{x,y\}}=H_{x,y}H_{y,x}.
\]
顶点场恰为 iid 保留率 \(q\)；bond 场恰为 iid 保留率 \(q^{1/3}\)。两场彼此相关。有限盒边界顶点也使用原 lattice 的完整六个 slots。每条真实诱导边都属于 \(B\)。

对 \(U_{w,D}^{2k}\) 展开全部 ordered physical labels。重复 spin 可以约掉，但 \(\eta_x^2=\eta_x\) 不可约成一。先在每个 half-edge 样本中保留 masks 并用 GKS 增大到 \(B\)-边耦合，再因 even correlations 非负把 source 增大为确定的完整 \(w\)。完成此步之后，才平均独立的 \(B\)：
\[
\mu_{\beta,D\cap\Lambda}^{\mathrm f}U_{w,D\cap\Lambda}^{2k}
\le \mu_{\beta B,E(\Lambda)}^{\mathrm f}
       \left(\sum_{x\in\Lambda}w_x\sigma_x\right)^{2k}.
\]
这一步同时保留 diagonal、重复 activity 和 comparison law 的 isolated-site 项。

对右侧固定 \(F=(\sum w_x\sigma_x)^{2k}\)，移去单边 \(e=\{i,j\}\)，记 \(A=\mu_0F\)、\(B_0=\mu_0(F\sigma_i\sigma_j)\)、\(r=\mu_0(\sigma_i\sigma_j)\)。GKS 逐 monomial 给 \(r\ge0\)、\(B_0-Ar\ge0\)。以 \(t=\tanh J_e\) 为坐标，
\[
\mu_tF=\frac{A+tB_0}{1+tr},\qquad
\frac{d^2}{dt^2}\mu_tF=-\frac{2r(B_0-Ar)}{(1+tr)^3}\le0.
\]
\(\cosh J_e\) 在同一环境的分子分母内取消。这是 separate concavity；只有已经去掉相关 masks 的 iid bond 场可以逐坐标 Jensen。得到原无序边系数
\[
\beta_{\mathrm{eff}}(\beta,q)=\operatorname{atanh}(q^{1/3}\tanh\beta).
\]
记 \(V_\gamma(w)=\mu_\gamma^{\mathrm f}(\sum_xw_x\sigma_x)^2\)。再使用既有全 repeated-label Wick 上界，得到
\[
\boxed{\ \mathbb E_{\beta,q}U_{w,D}^{2k}
\le\mu_{\beta_{\mathrm{eff}}}^{\mathrm f}U_w^{2k}
\le(2k-1)!!\,V_{\beta_{\mathrm{eff}}}(w)^k.\ }
\]
\(k=1\) 的比较属于旧 IID2；本批完整证明全偶数阶推广。最后的 Wick 项来自 Defect WI / own CDG，不是仅凭 fourth cumulant 负号推出所有阶。

所有极限先固定 source：有限支持先作 free exhaustion，然后以 \(|X^n-X_{\rm tr}^n|\le nW^{n-1}b\) 去掉 \(\ell^1\) tail（\(W\) 是完整绝对质量，\(b\) 是 tail）。该确定界对环境一致，之后才取 \(R\to\infty\) 或 \(a\downarrow0\)。对复 source，展开 \(k\) 个变量与 \(k\) 个共轭后，对非负 spin-product expectation 的系数取绝对值；这不是 pointwise signed-spin 比较。实 source 的 odd moments 为零，绝对收敛级数还给整个复参数平面的 exponential envelope。\(q=0\) 时实际 source 为零，比较端点仍是完整 independent-spin source；不错误宣称两者相等。

## 4. DCT finite criterion 支付临界 free 壳层质量

原状态写为 \(\mu_*=\mu_{\beta_c}^{\mathrm f}\)。所需 primary 是 Duminil-Copin–Tassion 的 [sharpness 原文](https://www.ihes.fr/~duminil/publi/sharpness%20perco%20Ising.pdf)，Theorem 2.1(2) 和完整 Lemma 2.7。对有限 \(S\ni0\)，令
\[
\phi_\beta(S)=\tanh\beta
\sum_{\substack{x\in S,\ y\notin S\\x\sim y}}
\mu_{S,\beta}^{\mathrm f}(\sigma_0\sigma_x).
\]
Lemma 2.7 的内因子是有限 free correlation，外因子和左侧是 plus correlation；这个区别保持原样。对有限上界
\(\chi_n^+=\sup_{|A|\le n}\sum_{z\in A}G_\beta^+(z)\le n\)，原式给
\[
\chi_n^+\le |S|+\phi_\beta(S)\chi_n^+,\qquad
\phi_\beta(S)<1\Longrightarrow
\chi_\beta^+\le |S|/(1-\phi_\beta(S))<\infty.
\]
先在有限 \(\chi_n^+\) 上 rearrange，再送 \(n\to\infty\)。

若 \(\phi_{\beta_c}(S)<1\)，有限 NN 图连续性会给某个 \(\beta'>\beta_c\) 仍小于一。由临界点的 plus magnetization 定义和 GKS，\(m^+(\beta')>0\)；FKG 给 \(G_{\beta'}^+(z)\ge m^+(\beta')^2\)，与有限 susceptibility 矛盾。所以 \(\phi_{\beta_c}(S)\ge1\)。

取 graph-distance 球 \(B_n=\{|x|_1\le n\}\)，每个 outgoing 边从 exact \(n\)-shell 出发，每顶点至多六条；finite free 到 infinite free 的单调性于是给
\[
\boxed{\ \sum_{|x|_1=n}G_{\beta_c}^{\mathrm f}(x)
\ge\frac1{6\tanh\beta_c}\quad(n\ge1),\qquad
\chi_{\beta_c}^{\mathrm f}=\infty.\ }
\]
没有使用临界 plus/free 等同或临界 magnetization continuity。另一方面，Theorem 2.1(2) 在 \(0<\gamma<\beta_c\) 给有限 plus susceptibility，free-to-plus order 给 \(\chi_\gamma^{\mathrm f}<\infty\)；\(\chi_0^{\mathrm f}=1\)。未证明趋近 \(\beta_c\) 时的 divergence rate。

## 5. 完整 Gaussian source 与每个实 \(R\) 的原方差费用

以下实际诱导核取 \(\beta=\beta_c\)，仍取原完整 source 和原临界分母
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
N_R=\sum_xw_R(x)^2,\quad K_R(z)=\sum_xw_R(x)w_R(x+z),\quad
V_R=\mu_*U_{w_R}^2=\sum_zG_{\beta_c}^{\mathrm f}(z)K_R(z).
\]
不按随 \(R\) 变化的 cutoff 改 source。对所有实 \(R\ge1\)，有 \(V_R\ge N_R>0\) 及 \(N_R\le(1+\sqrt\pi)^3R^3\)。

当 \(|z|_1\le\lfloor R\rfloor\)，仅在 \(|x|_\infty\le\lfloor R\rfloor\) 求 overlap，就有 \(|x|^2\le3R^2\)、\(|x+z|^2\le12R^2\)；每项至少 \(e^{-15/2}\)，这样的点至少 \(R^3\) 个。令
\[
\gamma_0=\frac{e^{-15/2}}{(1+\sqrt\pi)^3}.
\]
因此 \(K_R(z)/N_R\ge\gamma_0\)。累加前 \(\lfloor R\rfloor\) 个壳层并用 \(\lfloor R\rfloor\ge R/2\)，得到
\[
\boxed{\ \frac{V_R}{N_R}\ge\frac{\gamma_0R}{12\tanh\beta_c}
\quad\text{对每个实 }R\ge1.\ }
\]
这不是只沿整数或某条 mesh 序列的渐近 Riemann-sum 结论。

固定 \(q<1\)，写 \(\beta_q=\operatorname{atanh}(q^{1/3}\tanh\beta_c)\)、\(a_R(q)=V_{\beta_q}(w_R)/V_R\)、\(C_\beta=12\tanh\beta_c/\gamma_0\)。平移 Cauchy–Schwarz 给 \(K_R(z)\le N_R\)，所以
\[
0<a_R(q)\le\min\{1,C_\beta\chi_{\beta_q}^{\mathrm f}/R\}.
\]
这里的 \(\chi\) 是严格较低同质系数的 free susceptibility，常数可在 \(q\uparrow1\) 时发散。

## 6. 实际 normalized iid 读数归零及必要保留率

令 \(X_R=U_{w_R,D}/\sqrt{V_R}\)、\(s_R(\eta)=\mu_{J^\eta}^{\mathrm f}X_R^2\in[0,1]\)。全偶数阶比较和条件 Jensen 给
\[
\mathbb E|X_R|^{2k}\le(2k-1)!!a_R(q)^k,\qquad
\mathbb E_{\lambda_q}s_R^k\le(2k-1)!!a_R(q)^k.
\]
因此固定 \(q<1\) 时，所有有限 \(p\ge1\) 均有
\(\|X_R\|_p=O_{p,q}(R^{-1/2})\)，且 \(\|s_R\|_k=O_{k,q}(R^{-1})\)。实 source 的整个 complex-transform 误差是
\[
|\mathbb E e^{zX_R}-1|\le e^{|z|^2a_R(q)/2}-1\qquad(z\in\mathbb C),
\]
对 compact 参数集一致归零。以上不使用 \(\varepsilon_R\)、H2 或 G。

若 \(q_R\) 可变，每个尺度仍用自己的实际 joint law。任意 \(q_0<1\) 上 susceptibility 常数一致，所以
\[
\liminf_{R\to\infty}\mathbb E_{\lambda_{q_R}}s_R>0
\quad\Longrightarrow\quad q_R\to1.
\]
若不趋一，可取 \(R_j\to\infty\) 且 \(q_{R_j}\le q_0\)，此时均值被 \(O(1/R_j)\) 压到零，与严格正 liminf 矛盾。正 limsup 不够；没有 \(1-q_R\) 速率、趋一的充分性、正方差 floor 或 intrinsic-normalizer CLT。

## 7. 原 fixed coefficient 下的整个强 \(\mathcal S'\) 零极限

固定 \(q<1\)、\(c>0\)、\(\Delta<3/2\)，在同一实际 \((\eta,\sigma)\) 上定义全部实 \(a>0\) 的
\[
\Psi_a=c\,a^{3-\Delta}\sum_x\eta_x\sigma_x\delta_{ax}.
\]
原拟定 \(1/2<\Delta<1\) 包含在此范围；这里没有确定原 Ising scaling dimension。对每个 Schwartz test，和在每个配置下绝对收敛。

取 \(\varrho(u)=(1+|u|^2)^{-2}\)、\(P=\varrho^{-1}\)。\(\varrho\) 不是 Schwartz，但其 lattice source 属于 \(\ell^1\)，所以由原子公式定义。中心 \(a\)-cube 上 \(1+|u|^2\le(5/2)(1+|ax|^2)\)，给
\[
a^3\sum_x\varrho(ax)^2\le C_\varrho
:=(5/2)^4\int_{\mathbb R^3}(1+|u|^2)^{-4}\,du<\infty
\quad(0<a\le1).
\]
对 \(M_f=\sup|f|/\varrho\)，非负 kernel 与复系数 moment 比较给
\[
\mathbb E|\Psi_a(f)|^{2k}
\le(2k-1)!![c^2\chi_{\beta_q}^{\mathrm f}M_f^2C_\varrho
a^{3-2\Delta}]^k.
\]

要支付强拓扑，令 \(Y_a=\varrho\Psi_a\)，采用未缩放 Fourier transform 和
\[
\|u\|_{H^{-2}}^2=(2\pi)^{-3}\int(1+|\xi|^2)^{-2}|\widehat u(\xi)|^2\,d\xi,\qquad
I_2=(2\pi)^{-3}\int(1+|\xi|^2)^{-2}\,d\xi<\infty.
\]
每个配置的 \(Y_a\) 都是有限 total-variation measure，故已属于可分 Hilbert 空间 \(H^{-2}\)。有限原子和的确定 tail bound
\(c a^{3-\Delta}\sqrt{I_2}\sum_{\rm tail}\varrho(ax)\)
给强可测性。位移 \(\delta_u\) 的 Hilbert 连续性与每个正 \(a\) 紧区间上一致的原子 tail 给 joint measurability 和 \(a>0\) 的逐样本连续性；没有声称 \(a=0\) 的逐样本极限。

每个频率的 source 模为 \(c a^{3-\Delta}\varrho(ax)\)，所以 conjugate-pair 展开给
\(\mathbb E|\widehat Y_a(\xi)|^{2k}\le(2k-1)!!b_a^k\)，其中
\[
b_a=c^2\chi_{\beta_q}^{\mathrm f}a^{6-2\Delta}\sum_x\varrho(ax)^2
\le c^2\chi_{\beta_q}^{\mathrm f}C_\varrho a^{3-2\Delta}.
\]
在总质量 \(I_2\) 的标准化 Fourier 权重上 Jensen，再 Tonelli，得到
\[
\boxed{\ \mathbb E\|Y_a\|_{H^{-2}}^{2k}
\le(2k-1)!!I_2^kb_a^k,\qquad
\|Y_a\|_{L^p(H^{-2})}=O(a^{3/2-\Delta}).\ }
\]
复相位的比较在 expectation 展开之后，非 pointwise 正 spin 假设；Jensen/Tonelli 积分非负，所有 \((2\pi)^{-3}\) 和 \(I_2\) 因子保留。

对任意有界 Schwartz 集 \(\mathcal B\)，
\[
p_{\mathcal B}(Pu)\le\|u\|_{H^{-2}}\sup_{f\in\mathcal B}\|Pf\|_{H^2}
=C_{\mathcal B}\|u\|_{H^{-2}},\qquad C_{\mathcal B}<\infty.
\]
所以 \(P:H^{-2}\to\mathcal S'_{\rm strong}\) 连续且 \(PY_a=\Psi_a\)。一个 Hilbert 范数同时控制每个强邻域的有限 seminorm 交，给强 \(\mathcal S'\) 中依概率趋零和 law 趋于 \(\delta_0\)。对任意 \(n\ge1\) 及固定 Schwartz 列表，Hölder 进一步给
\[
\mathbb E\prod_{j=1}^n|\Psi_a(f_j)|
\le C\,a^{n(3/2-\Delta)}\to0.
\]
这覆盖所有正实 \(a\downarrow0\) 及全部非恒定 mixed moments。没有把 cylindrical convergence 直接升级成强收敛；没有推出 \(\Delta=3/2\) 端点或 \(a=0\) 的 almost-sure limit。

## 8. 精确第四阶恒等式与另加条件的 Gaussian 判据

回到完整 \(w_R,V_R\)，定义原参考
\[
\varepsilon_R=-\kappa_{4,\mu_*}(U_{w_R})/V_R^2
=3-\mu_*(U_{w_R}/\sqrt{V_R})^4\ge0,\qquad
d_{4,R}(\eta)=3s_R(\eta)^2-\mu_{J^\eta}^{\mathrm f}X_R^4.
\]
由既有 CDG 的原 repeated-label contraction，逐完整环境均有
\(0\le d_{4,R}(\eta)\le\varepsilon_R\)。这保留原 mask、源幅度和 edge coefficient，不需 typical-domain 或绝对连续前件。

因为全部条件均值为零，\(\mathbb E X_R^2=\mathbb E s_R\) 且
\(\mathbb E X_R^4=3\mathbb E[s_R^2]-\mathbb E d_{4,R}\)，所以精确地
\[
\boxed{\ \kappa_4^{\rm ann}(X_R)=3\operatorname{Var}(s_R)-\mathbb E d_{4,R},\qquad
3\operatorname{Var}(s_R)-\varepsilon_R
\le\kappa_4^{\rm ann}(X_R)\le3\operatorname{Var}(s_R).\ }
\]
这是实际 annealed law 的有限尺度恒等式，没有假设小 \(\varepsilon_R\)。Annealed 四阶 cumulant 不必非正；平均 covariance 上界不能消除 variance-of-variance 项。

**只从这里开始另假设 \(\varepsilon_R\to0\)**，允许任意确定 \(q_R\in[0,1]\)。既有 CP positive integral / CDG entire comparison 给
\[
\sup_{\eta,\ |z|\le T}
|\mu_{J^\eta}^{\mathrm f}e^{zX_R}-e^{z^2s_R(\eta)/2}|
\le e^{T^2/2}T^4\varepsilon_R/24.
\]
Gaussian 匹配每个环境的实际 \(s_R\)；transform 是 \(z^2\)，\(|z|^2\) 只用于误差 envelope。可先乘任意有界环境 test 再平均，不把环境与 spin 推成独立。

若 \(s_R\) 的 law 沿一子序列趋于 \(\Pi\in\mathcal P([0,1])\)，annealed 极限为
\(\int N(0,s)\Pi(ds)\)。这是旧 CDG §7 的既有 general-mixture 应用。全序列满足
\[
\mathcal L(X_R)\Rightarrow N(0,v)
\quad\Longleftrightarrow\quad
\mathbb E s_R\to v,\quad\operatorname{Var}(s_R)\to0,\qquad 0\le v\le1.
\]
右到左由 \(s_R\to v\) 于 \(L^2\) 和 conditional characteristic estimate；左到右用
\(\mathbb E e^{t|X_R|}\le2e^{t^2/2}\)（\(t\ge0\)）支付二、四阶 UI，再用精确第四阶公式。退化 \(v=0\) 包含在内。小 \(\varepsilon_R\) 未证明；固定 \(q<1\) 的零极限早已无条件得到，不依赖本分类。

## 9. 来源、实际读域与本批归属

六 half-edge / normalized tangent 祖先是 [unit 3.3.10 IID main](https://github.com/TheorySwampland/ising-model/blob/ebf4cedc367189b9a986ad778e154d7a9c007c38/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/iid-dilution-calibration.md)，blob615582b90d2eca18aeb209d320f37ee351b6e65c，219LF；[原完整 review](https://github.com/TheorySwampland/ising-model/blob/ebf4cedc367189b9a986ad778e154d7a9c007c38/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/batch28-iid-dilution-review.md) blob e85bd4d8aff1e372b6948b4fdc75642c43cfdbd8，320LF。作者原 intake 全读两件及原实际接受；IDF形成时 fresh 重读 main1–125/126–219，原review只重核身份、保留先前全文范围。IT、NCO、interlacement 等条目未作本稿前件。

DCT 使用 IHES 官方 PDF 的可读原文，封面 January20,2018。作者实际读0–36、564–718（其中709–718补读）、719–800、完整Lemma2.7及其 \(\chi_n\) 论证1445–1584。无序 current 权重与两 spin 的 \(\tanh(\beta J)\) 固定 coefficient，不凭有歧义的 OCR 分母猜测。官方 [arXiv v3 record](https://arxiv.org/abs/1502.03050v3) 只用于bibliographic metadata；IHES、arXiv record/reported PDF 的不同日期没有被并成同一 bytes。Screenshot 请求只有文字占位，没有可检查图像；未声称视觉读公式、whole-paper 审计或下载 PDF hash。

全 pairing order、低耦合 transfer 与 mixture 来自 [own CDG](../work/coupling-downward-gaussian-transfer.md)，blob d79a0f9308011357501dc687887009c14515d17e。作者 IDF形成时完整新读1–105/106–205/206–283；其旧 review 新读1–82来源/角色，actual accepted handoff 新读91–106。CP/WI 的此前完整原证明读域及 exact缓存身份保留，只作新 hash 核对；不虚写第二次全文。精确 ranges、pin、SHA 及 source ownership 全见交接§7。WI repeated-label remainder、CP positive integral、CDG general mixture 都保留原归属。

Root 提出本批 cumulant、critical-shell、explicit overlap、all-even 与强场目标；peer032 全部成文和推导；audit_response 的原 DCT、短推论、all-even/Sobolev核对属于形成贡献。Audit_020 后来独立全审两件作者对象及所列必要源。它的鲜读和保留读域只按新review§§2–5采用，不继承成其他作者的读取，也不扩成祖先新票。作者本次为写报告再次完整读取冻结main1–165/166–335/336–502，未改其数学正文。

## 10. 对原任务的意义与尚未支付项

本批证明：在指定外生 iid induced-free 实验中，固定删除密度会丧失原临界 full-source 方差，并在保留原 fixed coefficient 后得到零场。它使“低耦合近 Gaussian”与“原归一化仍有非退化质量”之间的区别成为明确估计；后者不能由均值上界或任意 variance mixture 自动取得。

原 FCS 条件外部模型有真实正 reflection rungs，folded hidden-sign 模型含 \(2\beta_c\) 耦合；二者都不满足这里的外生 iid / canonical free law 同一性。没有把原 current prior、conditional geometry 或 source law 换成 iid，也没有把原方差换成每个环境的 intrinsic variance。

没有新临界指数，没有原 \(\varepsilon_R\to0\) 证明，没有 \(q_R\uparrow1\) 的充分速率，没有正 covariance 或 response floor，没有 actual deletion-minus-rung-compensation 下界。原 fixed-pure-power、全部正实 mesh、同一 non-Gaussian \(\mathcal S'\) limit、全部 Schwartz mixed moments、完整 scalar OS及clustering、smooth separated kernels、unit Riesz normalization和full finite-image Möbius/SCT covariance的 conjunction 仍 **OPEN**。本批是已完整审查的外生实验定理，不是原目标的证明或反证。

