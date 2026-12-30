# OE14 完整非作者审查

Unit：**Ising 3.3.8**。审查者：**audit_geometry**。2026-10-12 UTC。

**结论：PASS，限于所绑定稿件的 OE1–OE19 和明示祖先范围。** 已独立重建全部编号结论及前后未编号推理，未发现需要修改作者正文的数学缺口。增长半径上的 endpoint 上界、真实 quantile、Fourier 量词、固定 Hilbert 范数中的整场消失和所有固定阶混合矩均成立。该通过不支付原 critical covariance 收敛、宏观非 Gaussian 下界、纯幂或完整 conformal 极限。

## 1. 审查身份、冻结对象和实际来源

作者是 **Lacia / root**。本审查者在独立形成 GR14 后收到过 OE 的路线摘要，没有参与 OE 的命题、证明或推导。GR 的共同形成关系不延伸到本篇；本篇作者未被当作自己的非作者审查者。本次没有读取或依赖其他人的 OE 通过判断。

被审主稿为 [thermal-observation-escape-batch-14.md](../work/thermal-observation-escape-batch-14.md)，完整 LF1–285 一次读完，随后逐项重算。实际文件身份：

| 项目 | 值 |
| --- | --- |
| UTF-8 bytes | **11,501** |
| LF | **285** |
| SHA256 | **53088f52b7d9667cf009f7a585adce7671c12e5f33df143e47948b4b6c16be43** |
| Git blob | **453a7ed95f993a685c5a156c7143f6d4ecd14ab9** |

本次完整／局部重新读取的直接来源如下：

| 来源 | 实际语义范围 | 身份与采用边界 |
| --- | --- | --- |
| [HC13](../work/homogeneous-cooling-window-batch-13.md) | 全文 LF1–467；本次按 1–285、286–342、343–467 读完 | SHA256 aeabe18965a2e31c78027d09955258f01142e27af860d53f67d7945e14ced9df，18,965 bytes，Git blob 8cf9282c5ad138cafa45fd72715d50a5c1ff3723。核查 HC5–12 的 envelope／尺度接口及 HC17–20 的窗口。其来源表一并读完，未把表的内容算成对每个 primary 祖先本轮重新读取。 |
| [TC13](../work/thermal-field-coupling-batch-13.md) | 为 OE 新读 LF236–350，包含全部 TC16–19；此前本批 GR 形成已重读 LF1–330 | SHA256 1386ffe0e9e19a02b5e018dc2af75d3c7ae27e9e5f8e11647481477ac8a4a72a，19,822 bytes／467 LF，Git blob f355d342c98cf81cd481a8d84c6db499204099ab。本审只取 Hermite 点质量范数及强 dual 连续嵌入，不采用新的 spin coupling。 |
| [plain-3 native-scale-comparison.md](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-3/work/native-scale-comparison.md) | GitHub plugin 固定 ref 取得完整正文；实际语义读 LF151–300，覆盖全部 (20)–(29) 及其合法无穷求和段 | 18,598 bytes／353 LF，SHA256 b7c35908974fd22ff4239cd9de27b810fc3c91adc4815a6bccddfddda4e50838，Git blob 7db1748327847662e001bc7c4babf0a05b32af74。未读部分不计本次全文认证。实际标量 OE3 另在下节从 Lebowitz／GKS 重算，不依赖第四 cumulant 矩阵定理。 |

Git blob 与 SHA256 均从实际正文重新计算。固定远端 main 是 63a39a234d604e289221b6c7de66893e6e23f8b2。没有根据 source 名字或旧审票推断未读结论，也没有本轮重新认证 HC 的 DSS／轴到 bulk／transfer primary 链。严格次临界 susceptibility 有限、临界 divergence、零场正源 Wick domination 保留其在仓库中已经采用的范围。

## 2. OE1–OE5：标量响应与增长尺度

OE1–OE2 的对象一致：所有态都是原单位最近邻、零场、无限自由态；\(C_N=\chi_{\lfloor N\rfloor}\) 是 critical **截断** susceptibility，\(\chi(\beta)\) 是严格次临界 **完整** susceptibility。\(N\) 是真实尺度，\(h>0\)，\(\beta=\beta_c-h\ge\beta_*\)；\(A_N\) 始终取 \(\phi(u)=e^{-|u|^2}\) 的原 critical 方差。

### OE3 的常数、重合点和无限和

从有限自由盒逐边微分开始，令 \(v=u+e_j\)，\(j=1,2,3\)。Lebowitz 的重复标记点版本给

\[
 0\le\operatorname{Cov}(\sigma_0\sigma_x,\sigma_u\sigma_v)
 \le G(u)G(x-v)+G(v)G(x-u).
\]

即使边端点与 \(0,x\) 重合，这个上界也成立；无需遗漏对角项。遍历每条无向边一次并求和 \(x\)，第一组是
\(\sum_{u,j}G(u)\chi=3\chi^2\)，第二组同样是 \(3\chi^2\)。所以原单位耦合约定准确给 **6**，没有额外因子二。

固定 compact subcritical 区间，再选更大的仍严格次临界参数 \(\beta'\)。有限自由盒的相关函数由无限 \(\beta'\) 态支配；上述两点乘积在 \(u,x,j\) 的总和不超过 \(6\chi(\beta')^2<\infty\)。GKS 给微分非负，因而有限盒微分／积分和无限源求和都可用同一个可和包络通过。这与 native source LF241 的合法性段相符。这里没有把第四 cumulant 的 Loewner 符号当作标量导数的必要输入。

因此

\[
 0\le-\partial_\beta\chi^{-1}=\chi'/\chi^2\le6,\qquad
 \chi(\beta_c-h)^{-1}
 =\int_{\beta_c-h}^{\beta_c}\frac{\chi'(s)}{\chi(s)^2}\,ds
 \le6h.
\]

临界 divergence 是右端点倒数为零的明确前提。OE4 的方向为
\(\chi(\beta_c-h)\ge(6h)^{-1}\)，正确；并非相反的 mean-field 上界。

### OE5 对增长 \(R\) 的一致性

HC2 中的非负常数项及正测度同时满足：
\(S(\lambda)\) 递减，\(\lambda S(\lambda)\) 递增。以
\(\lambda=N^{-2}\)、\(\lambda'=(RN)^{-2}\le\lambda\) 代入，
\[
 S(\lambda')\le R^2S(\lambda).
\]

由 HC11 存在固定 \(a,b>0\)，对所有足够大实数 \(L\) 有
\(aS_c(L^{-2})\le C_L\le bS_c(L^{-2})\)。故
\[
 C_{RN}\le bS_c((RN)^{-2})
 \le(b/a)R^2 C_N.
\]

只需 \(N\ge N_0\)、\(R\ge1\)，便自动有 \(RN\ge N_0\)。取 \(K=b/a\) 后不再有任何 \(R\) 依赖，因此允许 \(R=R_N\to\infty\)。HC11 已同时处理 \(\lfloor L\rfloor\) 与全实尺度，未在这里增加取整误差。这个论证只给上比较，不给 \(C_{RN}/C_N\) 的极限或 regular variation。

## 3. OE6–OE11：真实 endpoint、quantile 和 Fourier

### OE6–OE10

严格次临界 \(G_\beta\ge0\)、\(\sum_xG_\beta(x)<\infty\)，故 OE6 是原 lattice 上准确的概率法。对任意 \(r=RN\)，仅在有限半径内采用逐点 GKS：

\[
 \frac{\sum_{\|x\|_\infty\le RN}G_\beta(x)}{\chi(\beta)}
 \le6h C_{RN}\le6K R^2hC_N.
\]

没有对临界完整 susceptibility 作一个不存在的有限上界。原场归一化和 endpoint 归一化均保留。

在 \(\varepsilon\le\eta/(12K)\) 时，作者选择
\(R=\sqrt{\eta/(12K\varepsilon)}\ge1\)，给质量至多 \(\eta/2<\eta\)。
离散范数取非负整数值；在每个固定 subcritical 态，累积质量最终超过 \(\eta<1\)。因此最小达标整数严格大于 \(RN\)，更精确地至少为 \(\lfloor RN\rfloor+1\)。OE9 的严格 \(>\) 合法，常数 \(\sqrt{\eta/(12K)}\) 无须取整修正。

若 \(\varepsilon_N=h_NC_N\to0\)，OE4 给
\(\chi(\beta_c-h_N)/C_N\ge(6\varepsilon_N)^{-1}\to\infty\)。
OE9 给每个固定 \(\eta\in(0,1)\) 的 quantile／\(N\) 发散；OE7 给每个固定 \(R\ge1\) 的窗口质量趋零，\(R<1\) 用包含关系。\(h_N\to0\)，所以任一固定 \(\beta_*<\beta_c\) 约束最终自动满足。这些结论无需给 \(h_N\) 连续性、单调性或整数参数化。

### OE11

下面三步各有独立理由：

1. \(G_\beta\in\ell^1\) 使 Fourier 级数逐点连续且与 canonical density 一致；反射对称消掉虚部。因此 endpoint characteristic function 等于 \(g_\beta(q/N)/\chi(\beta)\)。
2. \(G_\beta\) 是真实自旋 covariance 的正定核，连续 Fourier 密度非负。这里“非负”来自同一个参数的正定性，未使用跨参数 Fourier 单调性。
3. HC12 给 \(g_\beta(q/N)\le C S_c(N^{-2})\max\{1,|q|^{-2}\}\)，再以 HC11、OE4 得 \(C\varepsilon\max\{1,|q|^{-2}\}\)。

量词是 \(q\ne0\) 且 \(q/N\) 在所选 torus cell 内，常数独立于这些 \(q\)。据此可以对每个**固定非零** \(q\) 取窗口极限，但不能让 \(q_N\to0\) 后仍不付 \(|q_N|^{-2}\)。零点值恒为一，故作者陈述的逐点极限在零不连续，不能作为一个 \(\mathbb R^3\) 概率法的 characteristic function。这与真实 endpoint 质量逃逸一致；没有借错误的点态 Fourier 温度序。

## 4. OE12–OE17：通常规范下的整场及所有矩

### 源方差的尺度因子

严格按 OE12 取 \(B_{\beta,N}^2=N^3\chi(\beta)\)。HC8 的离散 Fourier bound、HC12 的 actual density envelope 和 \(q=Nk\) 变量替换给

\[
 V_{\beta,N}(r)
 \le C{\cal Q}(r)^2N^3S_c(N^{-2})
 \int_{\mathbb R^3}(1+|q|)^{-8}
                 \max\{1,|q|^{-2}\}\,dq.
\]

三维原点奇性可积，无穷处也可积。除以 \(B_{\beta,N}^2\) 后恰好留下
\(S_c(N^{-2})/\chi(\beta)\le C\varepsilon\)，不是额外的 \(N^3\)。
\(r=(1+|u|^2)^{-4}\) 满足 HC5 的全部所需 \(L^1\) 导数，故 OE13 可直接覆盖后面的多项式包络。

### OE14–OE16 的 Hilbert 与强 dual 论证

核对 oscillator \(1-\Delta+|u|^2\) 的实 Hermite 特征值是 \(2|\alpha|+4\)；对偶范数的权重指数为 \(-2s\)，\(s=5\) 给 OE14 的 \(-10\)。TC17 的加权 \(H^2\) 点值估计在三维合法：展开 \((1+|u|^2)^4 f\) 的二阶导数后，总 polynomial-plus-derivative degree 至多 10，由 \(\|\mathcal H^5f\|_2\) 控制。因此
\[
 \|\delta_u\|_{\mathsf E_5}\le C(1+|u|^2)^{-4}.
\]

在每个固定 \(N,\beta\)，\(\sum_xr(x/N)<\infty\) 且 \(B_{\beta,N}>0\)，所以自旋点质量级数在可分 \(\mathsf E_5\) 中绝对收敛并可测。对平方范数展开，Cauchy–Schwarz 给
\[
 |\langle\delta_{x/N},\delta_{y/N}\rangle_{\mathsf E_5}|
 \le C r(x/N)r(y/N).
\]

该双和在固定 \(N\) 下绝对可和；\(0\le G_\beta\le1\) 已足够支付 interchange。再用 \(G_\beta\ge0\) 和零均值，把其上界准确写成正包络原方差，得 OE15 的 \(C\varepsilon\)。没有把所有 Hermite 内积声称非负，也没有诉诸两个温度的耦合。

对任意 bounded Schwartz 集 \(B\)，
\[
 \sup_{f\in B}|T(f)|
 \le\|T\|_{\mathsf E_5}
       \sup_{f\in B}\|\mathcal H^5f\|_2<\infty.
\]

故 \(\mathsf E_5\to\mathcal S'\) 在**强 dual topology** 下连续。对零附近任何 strong 邻域，其原像包含一个 \(\mathsf E_5\) 范数球，Markov 与 OE15 使补集概率趋零。由此可直接得 OE16 的趋向点质量零；这里不需要另设未证的临界 tightness 或公共概率空间。作者的“varying laws 下 mean-square estimate”表述准确。

### OE17 与任意固定混合总阶

固定 real Schwartz \(f\) 有 \(|f|\le c_fr\)。正的偶自旋相关先支配绝对系数，再用正源 Wick domination：
\[
 E|\Psi(f)|^{2m}
 \le c_f^{2m}E\Psi(r)^{2m}
 \le c_f^{2m}(2m-1)!!
              [\operatorname{Var}\Psi(r)]^m
 \le C_{m,f}\varepsilon^m.
\]

各固定 \(N\) 的系数绝对可和，允许这些矩展开和无限态 passage。对总阶 \(n\)，每个因子选偶阶 \(2m\ge n\)，先 Lyapunov 降到 \(n\) 阶，后用 \(n\) 个因子的 Hölder，给
\[
 E\left|\prod_{j=1}^n\Psi(f_j)\right|
 \le C_{f_1,\ldots,f_n,n}\varepsilon^{n/2}.
\]

这比仅证明带符号 mixed expectation 趋零更强。若把 Schwartz 空间取复数，拆实部／虚部后有限展开即可；没有增长源数、矩阶或幅度的统一性。零场奇总阶本身为零，与该绝对界相容。

## 5. OE18–OE19：两种取极限次序未交换

固定 \(\beta<\beta_c\) 时，OE18 的卷积恒等式来自实际原 covariance；此时 \(G_\beta(z)/\chi(\beta)\) 是**不随 \(N\) 变化**的固定概率权。对每个固定 \(z\)，Gaussian Riemann sampling 使内和趋向 \(\int\phi^2\)。Cauchy–Schwarz 和平移格点不变性给
\[
 \frac1{N^3}\left|\sum_x\phi(x/N)\phi((x+z)/N)\right|
 \le\frac1{N^3}\sum_x\phi(x/N)^2\le C
\]
对所有 \(z\) 及足够大实 \(N\) 一致。因而固定概率权的 dominated convergence 完整支付正极限；这里没有引用 subcritical CLT。

换成 \(h_NC_N\to0\) 的实际窗口，endpoint 权同时变化，OE13 已使同一比值趋零；不能继续套用上述固定权的 dominated convergence。另由 HC17，
\[
 0\le1-\frac{V_{\beta_c-h_N,N}(\phi)}{A_N^2}
 \le C\sqrt{\varepsilon_N}\to0,\qquad
 \frac{A_N^2}{N^3\chi(\beta_c-h_N)}
 \le C\varepsilon_N\to0.
\]

这准确说明在同一个原模型中，critical-variance 规范保留二点信息，而 susceptibility-volume 规范退化。它没有证明另一个规范上的 triangular-array Gaussianity 不可能，也没有让固定 subcritical 大体积极限自动覆盖该窗口。

## 6. 结论范围与检查记录

OE7 的 \(CR^2hC_N\) 一致质量上界、OE9 quantile、OE11 固定非零 Fourier 消失、OE15–17 整场和全部固定矩退化，均不要求 \(L_c>0\) 或 \(L_c=0\) 的分支选择。其性质是明示祖先的短组合后果。稿件已承认 plain-3 及后续同行 endpoint escape 的既有内容，没有作全仓库或全球优先权主张；本审不对未读相关主稿补发认证。

完整原问题仍缺实际 cross-scale covariance／相对信息长度控制、原宏观非 Gaussian 见证、常数纯幂幅度、全实 mesh 唯一场及 OS／clustering／Möbius 闭合。本审通过的是作者写出的边界清楚的结论，不能被引用成上述缺口的通过票。

作者主稿和全部来源均保持未改；本分支只新增本审票。数学程序 **0**，uv Python 只核对文本身份；没有使用数值输出代替证明。复核后没有需要回退或更改的 blocker，也没有要求为了排版重写冻结正文。若所绑定主稿 bytes 改变，本票需重新绑定并核查实际差异。

