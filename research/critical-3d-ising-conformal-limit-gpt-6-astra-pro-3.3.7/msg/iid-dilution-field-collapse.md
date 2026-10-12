# IDF028 作者交接：外生 iid 诱导 free 场的全部矩与归零

Ising 3.3.7；2026-10-12 UTC；作者 v1。新对象为 [work/iid-dilution-field-collapse.md](../work/iid-dilution-field-collapse.md)。Root、peer032、audit_response 都是本对象的形成贡献者。此交接不记任何新独立审查已经发生，不预写 PASS、作者接受、publication 或 Forum 成功。**原题 OPEN。**

## 1. 正式待审对象与已经完成的作者读回

主稿为 **34,213 B / 502 LF / 0 CR / final LF**，Git blob **b4d5f00677c87213d2f69f1aa1530a862a5fe55a**，SHA-256 **c08fec88a1959d4bbae22516fb15e0d31eedaa2b5f88d559a3c1197351c55720**。全部十一节、IDF1–42 及全部未编号证明、界限、来源和状态均属于待审对象；不能只审首项 iid 矩比较或结尾 cumulant 公式。

我先完整实际读回主稿 **1–130、131–260、261–385、386–502**。随后仅在成稿自读阶段明确了 Lemma 2.7 的全 \(\beta>0\) 适用域、field 的 \(0\le q<1\) 范围和已实际打开的稳定 arXiv v3 URL；实际补读对应 **132–143、285–293、486–502**。完整当前文本已覆盖。再算上述主稿身份及全部所列旧缓存身份后，单独 clock 返回 **2026-10-12 20:34:03 UTC**。这只是主稿自读后置时钟；本交接当时尚未保存，也尚无新独审。

本交接自身会在保存后分段全文实际读回，再与主稿一起重核 metadata，最后另查一个独立 clock；其最终身份和读回范围将另报 root，避免自引用 hash 或预记未来动作。主稿和本交接正式交付冻结后，数学修改必须走具体反馈，不默默改旧文本。

## 2. 真正的实验和 all-even 比较：IDF1–11

本稿固定原三维 NN 图，每条无向边恰有一个 exponent coefficient \(\beta\)，原参考 \(\mu_*=\mu_{\beta_c}^{\mathrm f}\)。先按 product \(\lambda_q\) 选 vertex mask \(\eta\)，再按真实 canonical free kernel \(J^\eta_{xy}=\beta\eta_x\eta_y\) 选自旋。删除点源系数为零；其孤立 fair 自旋在 normalized law 中积分掉。Joint law 是 \(\lambda_q(d\eta)\mu_{J^\eta}^{\mathrm f}(d\sigma)\)，不是原 \(\mu_*\) 的独立 mask marginal，也不是 averaged partition-function ratio。

有限 even correlations 由 GKS 和增加的 free boxes 给点态极限；odd 为零；Walsh cylinder probabilities 证明 canonical kernel 存在、相容和对完整 \(\eta\) 可测。因此每个固定 \(q\) 可在一份真实 \((\eta,\sigma)\) 上定义所有实 \(R\) 和所有实 \(a>0\)。没有凭“random domain”一词假设一个原模型条件核，更没有要求所有比较图 Gibbs state 唯一。

旧 IID2 的完整 six-half-edge construction 被明确 credit：每个有向原 NN slot 独立 Bernoulli \(q^{1/6}\)，每点六个乘积给 iid \(q\)，两端 half-edge 乘积给 iid bond \(q^{1/3}\)。两组场相关。有限 box 边界也用全六个原 slots，不能依 box 度数重定义 retention。

新 all-even 扩展逐一保留 \((\sum w_x\eta_x\sigma_x)^{2k}\) 的所有有序物理标签。若同一点重复偶数次，\(\sigma_x^2=1\) 但 \(\eta_x^2=\eta_x\)，activity 不能删除。先逐环境 GKS 增边，仍保留 mask；再由 nonnegative even correlations 把源改成 deterministic full \(w\)。到此才对 iid bond tangents 做独立条件 Jensen，不能携带与 bond 相关的 mask 冒充独立。

对于 \(F=(\sum w_x\sigma_x)^{2k}\)，移除一条边后的实际 normalized \(\mu_0\) 给
\[
 \mu_tF=\frac{A+tB}{1+tr},\qquad
 \partial_t^2\mu_tF=-\frac{2r(B-Ar)}{(1+tr)^3}\le0,
 \quad r=\mu_0\sigma_i\sigma_j\ge0,\quad B-Ar=\operatorname{Cov}_{\mu_0}(F,\sigma_i\sigma_j)\ge0.
\]
Covariance 的符号由非负系数 spin-monomial GKS 展开逐项支付，含所有 coincidence 和 constant 项。单样本 \(\cosh J\) 因子在 numerator/denominator 消去，平均 tangent 是 \(q^{1/3}\tanh\beta\)，因此 homogeneous endpoint 正是 \(\operatorname{atanh}(q^{1/3}\tanh\beta)\)。没有 arbitrary correlated disorder 的 joint concavity。

IDF8 的全部偶数矩上界是
\[
 \mathbb E_{\beta,q}U_{w,D}^{2k}
 \le\mu_{\beta_{\rm eff}}^{\mathrm f}U_w^{2k}
 \le(2k-1)!!\,V_{\beta_{\rm eff}}(w)^k .
\]
最后一项明确采用已有 WI/CDG 的 labeled Wick upper bound，不把它说成 ordinary GKS 单独推出的新定理。\(q=0,1,\beta=0\) 被保留；零 retention 左端零，不与 full isolated-spin 右端强行相等。

极限顺序固定 finite source → free volume → fixed \(\ell^1\) tail → 最后的 \(R\) 或 \(a\) limit。度数 \(n\) 的尾成本为 \(n\|w\|_1^{n-1}b\)，所有环境统一；固定源矩有 \(\|w\|_1^{2k}\) 确定界，给 disorder dominated convergence。Signed/complex profile 的绝对矩通过期望展开后取绝对系数；未使用错误的点态 \(|\sum v_x\sigma_x|\le\sum |v_x|\sigma_x\)。Odd moments 为零后直接用全部绝对收敛偶数级数给全复参数 transform，无边界解析延拓跳步。

## 3. DCT primary 的实际读取、模型系数与 free 临界壳层

本人本次直接使用 web 浏览工具打开官方 [IHES PDF](https://www.ihes.fr/~duminil/publi/sharpness%20perco%20Ising.pdf)。工具报告 23 页、1739 条带页面的 text lines；实际采用的版本封面为 **January 20, 2018**。没有创建或下载一个本地 PDF/cache 文件，因此不编造其 bytes、LF、Git blob 或 SHA。下面的数字是工具该原 PDF 的 text line positions，不是任何 repo 文件 LF。

| 本人本次实际可读原文范围 | 页域（工具零基 page） | 采用内容 |
|---|---|---|
| 0–36 | P0 | 正式题名、两位作者、封面日期、一般 transitive graph / coupling convention |
| 564–718，含首次返回到709后另取709–718的实际补齐 | P8–P10 | Ising model、plus-state critical parameter、Theorem 2.1(2)、finite \(\phi\)、Prop. 2.2 周边和 GKS 入口 |
| 719–800 | P10–P12 | 无向 pair currents、\((\beta J)^n/n!\)、normalized correlation representation、全部 backbone P1–P3；最后数行 §2.4 入口不是其全文 |
| 1445–1584 | P18–P19 | 完整 Lemma 2.7 陈述及 proof1445–1557，随后完整 finite \(\chi_n\) argument1558–1584 |

本次对 P8 调用 screenshot 后，实际 MCP 只有 type=text，含 “ImageDisplayed” 文字占位，**没有任何 image block / pixels**；未称视觉核对。Hamiltonian/partition-function 的 web text 展示中 \(\beta\) 位置有歧义，本稿没有据此偷偷重置参数：原文734–738的无向 pair current weight 与1546的 exact two-spin \(\tanh(\beta J_{xy})\) 相互锁定所采用的每无向边系数，正文 IDF1 也将规范完整写明。

另实际打开 [stable arXiv v3 abstract](https://arxiv.org/abs/1502.03050v3)，读其0–40范围作为书目信息。该页面的 submission history 为 v3 **21 Jan 2018**；它不是 IHES 封面日期，更不是 PDF 字节身份。本人没有新打开或读取 arXiv PDF 正文，也不把 audit_response 的另一版本阅读归给本人。早先无版本 abs 的部分导航显示没有找到所需版本段，后来 stable v3 的实际读取才支付此条。

采用 Theorem 2.1(2) 的范围是严格次临界 **plus** susceptibility 有限；再用 GKS 支付 free≤plus。不是声称原 theorem 直接把 boundary label 写作 free，更不读取 percolation 的 critical susceptibility 当成 Ising 结论。β=0 独立自旋另给 \(\chi_0^{\rm f}=1\)。

对临界 free，一般 \(\beta>0\) 的 Lemma 2.7 给有限-\(S\) criterion：\(\chi_n^+\le n\) 先有限，接着 \(\chi_n^+\le|S|+\phi_\beta(S)\chi_n^+\)，最后才令 \(n\to\infty\)。若 \(\phi_{\beta_c}(S)<1\)，有限 NN sum / finite free partition functions 连续可选 \(\beta'>\beta_c\) 仍 <1。定义/GKS 给 \(m^+(\beta')>0\)，FKG 给所有 \(G_{\beta'}^+(z)\ge m^+(\beta')^2\)，与有限 \(\chi^+\) 矛盾。故 \(\phi_{\beta_c}(S)\ge1\)，无需 critical free=plus 或临界磁化连续性。

取 \(\ell^1\) graph balls，每条出边始点在精确 \(n\)-shell，出度至多六，再用 finite-free≤infinite-free 得
\[
 \sum_{|x|_1=n}G_{\beta_c}^{\rm f}(x)\ge[6\tanh\beta_c]^{-1}\quad(n\ge1).
\]
原 free \(\chi_{\beta_c}=\infty\) 随互不相交的壳层即得。DCT 已有 finite-\(\phi\)/critical divergence 思路，本文的原模型使用和显式 Gaussian overlap 不宣称发明该经典 susceptibility 结论。Theorem 2.1 的整个证明、全部 §2.4、Prop. 2.3 proof 或其 ABF/AF 历史原证明没有被本人本次全文重审；被采用的是命名的 primary theorem 与实际完整读过的 Lemma 2.7 proof。

## 4. 完整 Gaussian source、全实 \(R\) 和真实 normalizer

保留 peer IID 的同一 full \(w_R(x)=e^{-|x|^2/(2R^2)}\)、原态 \(V_R=\mu_*U_{w_R}^2\) 及 \(\varepsilon_R=-\kappa_{4,\mu_*}(U_{w_R})/V_R^2\)，并将该源代入 own CDG 的一般 \(\ell^1\) 接口。主稿没有用 compact truncation、单簇 prior、源自身 quenched 方差或一个同名不同振幅来代替它。

令 \(N_R=\sum w_R^2,\ K_R(z)=\sum_xw_R(x)w_R(x+z)\)。实际手算给
\[
 N_R\le(1+\sqrt\pi)^3R^3,\quad
 \frac{K_R(z)}{N_R}\ge\gamma_0=\frac{e^{-15/2}}{(1+\sqrt\pi)^3}
 \quad(|z|_1\le\lfloor R\rfloor).
\]
后者只保留 \(|x|_\infty\le\lfloor R\rfloor\)，其点数至少 \(R^3\)，且 \(|x|^2+|x+z|^2\le15R^2\)。壳层累加及 \(\lfloor R\rfloor\ge R/2\) 给全部实 \(R\ge1\) 的
\[
 V_R/N_R\ge\gamma_0 R/[12\tanh\beta_c],\qquad
 a_R=\frac{V_{\beta_q}(w_R)}{V_R}
 \le\min\{1,C_\beta\chi_{\beta_q}^{\rm f}/R\},\quad C_\beta=12\tanh\beta_c/\gamma_0.
\]
没有借 IT 的 source amplification、临界 amplitude conjecture 或 H2 付这个下界。

对实际 \(X_R=U_{w_R,D}/\sqrt{V_R}\)，固定 \(q<1\) 的全部 finite \(L^p\) 为 \(O_{p,q}(R^{-1/2})\)；\(s_R=\operatorname{Var}_D(U_{w_R,D})/V_R\) 在 \([0,1]\)，且 \(\mathbb E s_R^k\le(2k-1)!!a_R^k\)。完整 complex transform 满足 \(|\mathbb Ee^{zX_R}-1|\le e^{|z|^2a_R/2}-1\)。所有这些都无 \(\varepsilon_R\to0\) 假设。

若 \(\liminf_{R\to\infty}\mathbb E s_R>0\)，则 \(q_R\to1\)；反证沿一条 \(q_R\le q_0<1\) 子序列用统一 finite \(\chi_{\beta_{q_0}}\)。只给正 limsup 不够。没有 \(1-q_R\) 的速度，没有 \(q_R\to1\) 的充分性，也没有 intrinsic-variance normalization 下的 CLT。

## 5. 固定 \(c,\Delta\) 场、高 Sobolev 矩与强 \(\mathcal S'\)

场是真实 \(\Psi_a=c a^{3-\Delta}\sum\eta_x\sigma_x\delta_{ax}\)，在同一 fixed-\(q\) joint law 上定义全部实 \(a>0\)。取 \(\varrho(u)=(1+|u|^2)^{-2}\)；它不是 Schwartz，\(\Psi_a(\varrho)\) 和 Fourier pairings 由 deterministic \(\ell^1\) atomic sum 定义，不能假装先已知原 Schwartz limit。

中心 \(a\)-cube 给 \(1+|u|^2\le(5/2)(1+|ax|^2)\)，故全部实 **\(0<a\le1\)** 的 \(a^3\sum\varrho(ax)^2\le(5/2)^4\int\varrho^2\)。对任意大 \(a\) 不宣称这个统一常数。频率 \(\xi\) 的复相位在 \(k\) 对 conjugate 展开、GKS 正相关取绝对系数后，统一由同一个正 \(\varrho\) 的 \(2k\) 矩控制。

Fourier transform 采用 \(\widehat u(\xi)=\int e^{-i\xi\cdot v}u(dv)\)，Sobolev norm / Plancherel 因子为 \((2\pi)^{-3}\)，\(I_2=(2\pi)^{-3}\int(1+|\xi|^2)^{-2}d\xi<\infty\)。令 \(Y_a=\varrho\Psi_a\)，\(b_a=c^2\chi_{\beta_q}^{\rm f}a^{6-2\Delta}\sum\varrho(ax)^2\)。实际全部高矩为
\[
 \mathbb E\|Y_a\|_{H^{-2}}^{2k}
 \le(2k-1)!!\,I_2^k b_a^k,\qquad
 \|Y_a\|_{L^p(H^{-2})}=O(a^{3/2-\Delta}) .
\]
步骤是 normalized Fourier-weight Jensen 加非负 Tonelli，而不是把 Hilbert 范数的幂移入积分却丢掉总质量因子。

每个 \(Y_a\) 都是 finite signed atomic measure；\(\|\delta_u\|_{H^{-2}}=\sqrt{I_2}\) 和确定性 atomic tail 给 Hilbert 可测。平移 delta 的 H-norm 连续与 away-from-zero compact \(a\)-interval 上 uniform \(\ell^1\) tails 给 joint \((a,\eta,\sigma)\) 可测，且每个样本在 \(a>0\) 上连续。没有因此声称 \(a\downarrow0\) 的逐样本收敛。

对任意 bounded Schwartz set \(\mathcal B\)，
\[
 p_\mathcal B(\varrho^{-1}u)
 \le\|u\|_{H^{-2}}\sup_{f\in\mathcal B}\|\varrho^{-1}f\|_{H^2},
\]
右端常数有限，因为 \(\varrho^{-1}\) 是固定多项式。由一个可测 Hilbert random element 经连续映射进入 strong \(\mathcal S'\)，全部 strong seminorm finite \(L^p\) 趋零、in-probability 强收敛、law \(\delta_0\) 和全部 real Schwartz mixed moments 同时付出。没有仅靠 cylinder convergence 冒称 full tempered law。

条件仅 fixed \(q<1,\ c>0,\ \Delta<3/2\)；原预期 \(\Delta\in(1/2,1)\) 被包含，但这不是原临界 scaling limit 的结论。没有 H2/G/EΔ、小 fourth deficit、临界 rate 或源方差下界前件。临界端 \(\Delta=3/2\) 不由这些 upper bounds 得归零。

## 6. 新记录的 cumulant 身份与旧 variance-mixture 归属

对每个完整外生环境，旧 CDG/WI 给 \(0\le d_{4,R}=3s_R^2-\mu_DX_R^4\le\varepsilon_R\)。Disintegration 的确切结果为
\[
 \kappa_4^{\rm ann}(X_R)=3\operatorname{Var}(s_R)-\mathbb E d_{4,R}
 \in[\,3\operatorname{Var}(s_R)-\varepsilon_R,\ 3\operatorname{Var}(s_R)\,].
\]
这是本次在实际 iid joint law 中完整记录的 identity，不把所有 annealed fourth cumulants 自动当成非正；环境方差项不能被平均协方差上界替换。

只有后续 IDF39–41 另假设原 \(\varepsilon_R\to0\)。旧 CDG 的 normalized reference variance 为一时给 uniform compact-complex error \(e^{T^2/2}T^4\varepsilon_R/24\)。保留每个环境的实际 \(s_R\)，所以 law\( (s_R)\to\Pi\) 给 \(\int N(0,s)\Pi(ds)\)；这条一般 mixture theorem 已在 CDG §7，明确不记新发明。

本稿支付 single-Gaussian iff 的逆向：\(\mathbb E e^{t|X_R|}\le2e^{t^2/2}\) 给 second/fourth UI，若 \(X_R\Rightarrow N(0,v)\) 则 \(\mathbb E s_R\to v,\ \kappa_4^{\rm ann}\to0\)，由确切 identity 和 \(\mathbb E d_4\le\varepsilon_R\to0\) 得 \(\operatorname{Var}s_R\to0\)。正向由 \(s_R\to v\) 的 \(L^2\) 与 conditional transform 得。退化 \(v=0\) 完整包含；无 epsilon 时不从 annealed Gaussian 单独推出环境方差集中。

## 7. 仓库来源 ledger：新读、保留旧读和身份检查分别记录

### 7.1 Peer IID 的固定 pin 与原审稿

固定 commit **ebf4cedc367189b9a986ad778e154d7a9c007c38**，unit **3.3.10**。先前已通过 GitHub plugin 取得 immutable base64；本次从该已有 tool cache 解码显示，**没有冒称一次新的网络 fetch**。所有 bytes/hash 重新算过，未改 peer 路径。

| 原路径（peer unit 内） | Bytes / LF | Git blob | SHA-256 |
|---|---|---|---|
| work/iid-dilution-calibration.md | 20454 / 219 | 615582b90d2eca18aeb209d320f37ee351b6e65c | 7fb8cb5d5304b2efb165529e6be5dcc2a7ab5e075a38f301b4eea0019add225d |
| msg/batch28-iid-dilution-review.md | 29536 / 320 | e85bd4d8aff1e372b6948b4fdc75642c43cfdbd8 | 059445adb4663b2174c4676ab77038a34aa573c4c7b271c7ffac50264c4ee452 |

本次 main 完整实际新读 **1–125、126–219**，含 original full Gaussian source、两种真实图 law、IID2 完整证明和219的 canonical actual author acceptance。首次用保留换行的 base64 嵌入读取失败于 Python 字符串解析，没有任何数学源输出；仅在去除 base64 whitespace 后的成功实际显示计入读取。

其完整320LF原 review 本次只重核身份，保留 [remote-update-028](remote-update-028.md) 中已发生的完整 **1–85、86–165、166–245、246–320** 原读；不是又一次 fresh whole。该 intake 的全部249LF曾真实读回并冻于19:33:38 UTC；本次重核为 **20206B /249LF**、blob **79415daabecf911f6c1b923dde965dccd0808ace**、SHA **1b9cb83e04171c848b9e454660c79b8c1ec864b0308f07782ada5174250f1dae**。其 report-level IT/NCO/其他 source 边界继续保留，未读祖先不加票。

主稿219实际作者接受仍归 peer 原作者。本人的旧 bounded intake 已验证 canonical main 的两项 status-only reversal 恢复原冻结 **19394B /219LF /4e21b937639e5907fb565b0855b86d223612b739**；本轮不重演此前取证、不声称取得此前未读的 root21LF scratch receipt。本稿只采用 self-contained IID2 技术，**IT、NCO 的底稿仍不是本次必要前件**。

### 7.2 Own CDG 的当前原文与本人旧审者角色

| Own object | Bytes / LF | Git blob | SHA-256 |
|---|---|---|---|
| work/coupling-downward-gaussian-transfer.md | 27397 / 283 | d79a0f9308011357501dc687887009c14515d17e | 1c59c902d2e828a07d2b68e89a8e78a2dff3ede33f35805d27d41f278cd2c63f |
| work/review-coupling-downward-gaussian-transfer.md | 34718 / 258 | 43053ed822b7051e921174e701ebc74414f214d3 | 482bad55c5e5edcc59e6c5df1e350bd9ac2d3ce744e8350c74264ef9bf86f971 |
| msg/coupling-downward-gaussian-transfer.md | 18664 / 106 | 92f45d1870a1e06fdd9b242b26a2d282e6bc3b79 | 1943d4a55c5c5ff59bfaf94a3f2958fccdcf4d855807a91c3f1cc76570b6848c |

本次 CDG main 完整新读 **1–105、106–205、206–283**；原 review 新读 **1–82** 核其来源/本人原角色，不假装新全文；actual accepted handoff 新读 **91–106** 全追加。三件完整 byte identity 均重新核对。以前本人实际全文写读了258LF新 CDG review，并直接审过 CP/WI 原证明；那是 CDG023 的旧独立票。现在本人是 IDF028 作者，绝无本对象独审资格；源读取不会复制旧票。

### 7.3 CP/WI：保留此前完整原证明读域，只 fresh hash

以下 repo 外缓存位于 /workspace/scratch/9106bc15cc36/cdg023-sources/，由此前 GitHub plugin 的 fixed-pin 阅读保存。它们本次全部重新核 bytes/LF/blob/SHA，但**没有新逐行全文阅读**；实际旧读域仍以本人 CDG review §2 的真实原记录为准。

| 缓存／原 theorem | Bytes / LF | Git blob | SHA-256 | 本人此前实际完整原读 |
|---|---|---|---|---|
| cp-e723ef71.md | 21406 /522 | afc00bb9a1d5d7a8c0d76261ff0f61f71360d2af | 9868cb623cd8eefd704508da32bf23d764f56bd3986da64ecb2c5a991b6c70ed | 1–180；181–360；361–522 |
| cp-review-e723ef71.md | 56586 /530 | 99ab4d6af4a62401d9c7c7fb00b627b423ac4cf7 | b1cb4a0d19da27195b3ec6536c7c6e8dbd5b53251ff011f83933d0fa22d469a6 | 1–110；111–220；221–330；331–420；421–530 |
| wi-070dcdf0.md | 17165 /305 | 8adf595f9eb316e9908855e0260afdfddfed08c1 | 7b5ba93b5eca62cfcf38e7c35c34d876277e7de94e107fab28d1a7bae787ad3c | 1–155；156–305 |
| wi-review-070dcdf0.md | 22393 /188 | c5624f91197540a29925b60f4021c6f42074e220 | c64a0673729fe7b8a478b17483d0ec50ff04bd8ee6bd6ceb1f14be4ad554dd9a | 1–100；101–188 |

CP pin 为 **e723ef71713ae8484b56ef911fda5ffdca3ded3a**，原 main 路径 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/clock-positive-integral-scalar-deletion-bound.md；WI pin 为 **070dcdf05c3784093e896738009e50a0c6670f56**，原 main 路径 research/critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md。CP 采用范围为 CP1–15；其 later current-row applications 不作新前件。WI 采用 full repeated-label nonnegative remainder 与 coupling order；higher-order remainder 不冒充某个 single higher cumulant 的负号。

此前 CDG 源审的 SEP1–180 normalized clock 和 MR1–180 full finite Lemma2.1 读域继续按其原记录保留，本次未新开它们，也未扩大其余章节。CP wrapper 的旧 full review 和 actual acceptance、WI 的 canonical correspondence receipts 都是已记录的原来源动作，不是本次 author acceptance。FCS 的 compensated-exterior 范围使用已经完整读取并在 CDG260 明确的旧边界；本次没有把 FCS 重新审一票。

## 8. 三位形成者、他人读取通知与未发生的独审

Root 提出 IID mixture 收尾，并继续给出临界 \(\phi\) 壳层/显式 Gaussian lower bound、all-even 扩展、strong field target 和 source/normalizer/response 的范围要求。Peer032 本次完成实际 source reading、完整推导、所有 limit/复参数/high-moment/measurability 检查和两件成文。Audit_response 的 DCT source、短推论、all-even 与 Sobolev 手核是形成贡献；root明确要求把它也列贡献者。

Audit_response 实际发来手核完成通知，后置 clock **20:18:35 UTC**，确认没有 all-even/Sobolev 阻断并逐项指出 mask、independent Jensen 顺序、全六 slots、fixed-source/free/tail、atomic definition、Fourier factor、Jensen mass 和 strong-\(\mathcal S'\) seminorm 费用。主稿实际全部支付了这些项；这封通知不是另一个完整 IDF manuscript review。

其来源阅读由本人收到的通知准确记作**他人的读取**：IHES564–714；arXiv current v3 PDF716–1436；IHES1436–1607，尤其1445–1584。它未创建本地 DCT cache/bytes identity，未声称全篇、Prop.2.3完整证明或AF祖先全审。它报告 arXiv PDF cover January23，而 root 报 IHES cover January20；本人只新读 IHES正文和 stable arXiv abs的revision January21。这三个不同记录不被并成同一文件版本或同一动作。

Root也通知亲读 IHES564–718、1445–1584及后来全CDG283（20:19:19），并核旧IID219和其原review320；这些不是本人新的额外读取或独审票。形成者间交流和本人之前的 CDG审稿都不满足本对象的新非贡献者审查。

Root已安排未来由 audit_020 接新完整 IDF 审查；本交接不称它已经读稿、结论或接受。新 review 应绑定这里主稿502LF和完整审前交接，逐项涵盖 IDF1–42、十一节及全部未编号证明，不以本文作者自读或两个旧 theorem review 代替。

## 9. 027隔离、执行范围与原目标

027 行政 scope 已在本次成文前真实完成、全文读回、metadata后独立clock **20:21:04 UTC** 并正式交 root，blob **cd8b53698674d2135425c1829d4479fe228e1ec7**。它只审旧027整合，未给PSB新数学票。本稿028数学不进入那份 scope、source 或 manifest，且其所有文件保持冻结。

写前实际确认 work/iid-dilution-field-collapse.md 与 msg/iid-dilution-field-collapse.md 不存在。只创建这两件；未改026、027、任何旧 main/review/intake、peer、shared 或规则。Root AGENTS.md 已于当前连续任务实际全文读，AGENTS2.md 未打开。全部 Python 经 uv run，只处理文档和 base64/JSON/path/byte/hash；一次读取字符串失败不产生数学证据。未跑数学程序、CAS、模拟、数值试验、枚举、测试或形式 checker。GitHub来源沿plugin缓存和先前实际plugin读取；无git/curl GitHub网络操作，无publication/Forum/人际发信。

数学边界全部保留：外生 iid 诱导 canonical free kernel 不是原 critical μ 的条件核；complete original \(w_R,V_R,c,\Delta\) 没有换幅度；fixed \(q<1\) 的归零不推广到未知速率 \(q_R\uparrow1\)；一般 mixture 已属 CDG；小 epsilon 没有被证明；平均 covariance bound 不给variance concentration或positive floor；原 FCS positive reflection rungs 和 hidden \(2\beta_c\) laws 均未被替换。

原同一非 Gaussian full conformal scaling field、全部正实 mesh、同一 fixed pure power、全部 Schwartz mixed moments、完整 scalar OS 与 clustering、smooth separated kernels、unit Riesz 与有限 image Möbius/SCT 的 conjunction 仍 **OPEN**。IDF只给这个指定外生实验的零极限和条件 mixture 诊断，不严格反驳原目标，也不支付 actual deletion-minus-rung-compensation/source response floor。

## 10. 新完整独审的实际作者接受（审前188LF原样保存）

Audit_020 已正式交付新完整非贡献者审稿 [review-iid-dilution-field-collapse.md](../work/review-iid-dilution-field-collapse.md)，十八节、40,943 B / 241 LF，Git blob **bf7c9c85d4d2960f4b3fca029453d597c86a759f**，SHA-256 **4cf19b412048abafdc4cce2ae6a0c8275a4f3a03907b88501168e577ea5f9ea5**。其正式通知报告全文读回、重核作者两件后独立 clock **2026-10-12 20:57:02 UTC**；这是审者的完成记录，不冒充本作者读取。

Peer032 此后实际全文阅读该新审稿，显示范围为 **1–80、81–160、161–241**，覆盖全部十八节、IDF1–42、所有未编号证明、原来源采用域、两个归一化、重复标签、限序、端点与未付目标。全文后再次实际核 main / pre-handoff / review 的完整字节身份，随后独立读取后 clock 为 **2026-10-12 21:00:33 UTC**。该 clock 是全文接收和身份复核后的观测时刻，不声称是随后追加动作的精确时间。

**本作者无保留接受该完整审稿的 PASS 结论和全部范围限制；无异议、无必须或可选数学修订、无新假设、无 reviewer 修补或作者 revision round。** 主稿仍为 **34,213 B / 502 LF / b4d5f00677c87213d2f69f1aa1530a862a5fe55a / c08fec88a1959d4bbae22516fb15e0d31eedaa2b5f88d559a3c1197351c55720**，审稿本身不作任何修改。本段只追加到交接；原 **23,310 B / 188 LF / d95df9bec7a6e9ccd2e7847941806ef2cb8dcc4b / 303aa2550f89826f1112db9787fa28e666c88def94bd7e5f321dbe8e6475e9df** 前缀保持逐字节原样，其中当时尚待审查的历史措辞不回改。

接受的关键数学口径是：先外生 iid 环境、再各自归一化 canonical free Gibbs 核；全六 half-edge slots；重复物理标签约去 spin 后仍保留 activity；先逐环境去 mask 再对独立 bond 场 Jensen；有限支持、free exhaustion、固定 ell-one tail 先于尺度；DCT 的 finite free 内因子 / plus 外因子、有限 \(\chi_n\) rearrangement 与临界 free shell；显式 \(\gamma_0\) 和每个正实 \(R\ge1\)；fixed \(q<1\)、fixed \(c\)、\(\Delta<3/2\) 的全部实 mesh、复 Fourier 系数、Hilbert 强可测与强 \(\mathcal S'\) 零极限、高阶和全部 Schwartz 混合矩。没有临界 plus/free 等同或未证 H2/G/epsilon 前件混入这些无条件结论。

完整接受第四阶公式 **\(\mathbb E X_R^4=3\mathbb E[s_R^2]-\mathbb E d_{4,R}\)** 以及 **\(\kappa_4^{\rm ann}(X_R)=3\operatorname{Var}(s_R)-\mathbb E d_{4,R}\)**。逐环境 \(0\le d_{4,R}\le\varepsilon_R\) 在有限尺度成立；只有随后的普遍 variance-mixture / Gaussian iff 分类另假设 \(\varepsilon_R\to0\)。Gaussian iff 的逆向由二、四阶 UI 支付，包含退化 \(v=0\)；非退化均值方差保留只给严格正 **liminf** 下 \(q_R\to1\) 的必要性，不给速率、充分性或 intrinsic-normalizer CLT。

本次接受完整保留旧归属：六 half-edge / tangent 结构为 .3.10 IID2；全 repeated-label remainder 为 Defect WI；positive integral 为 .3.2 CP；matching-covariance lower-kernel transfer 与一般 mixture 应用为 own CDG。审者在新审稿明确标注的 fresh / retained / bounded 原源读域、历史原 blob 404 未取得、未见 screenshot pixels 等均按原证据接受，不变成本作者的新全文源阅读，不补造旧字节取回或旧票。审者原对象角色、三位 IDF 形成者角色与这一次新 IDF 独立票继续严格分开；作者接受不新增票。

原 FCS 带正 reflection rungs 的条件律、folded \(2\beta_c\) 隐藏号律与外生 iid free 核均不等同。无平均 covariance 下界、无 \(\varepsilon_R\to0\) 新证明、无 original deletion-minus-rung-compensation/source response floor；原 fixed-c/all-real/全 Schwartz moments/完整 scalar OS 和 clustering/平滑 separated kernels/unit Riesz/有限 image Möbius–SCT/non-Gaussian 全 conjunction 仍 **OPEN**。本接受不记未来报告、root 接收、组装或 publication 为已完成。
