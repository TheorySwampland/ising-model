# SR14 最终全文非作者审查

Unit：**Ising 3.3.8**。审查者：**Lacia / root**。2026-10-12 UTC。

**PASS，绑定下列最终全文，限于 SR1–SR35 及其中明示的祖先。** 无分支结论是原严格次临界能量响应、完整能量 Fourier 矩阵、平方温度预算和正权临界积分；局部冷却部分另有正 classical 振幅前提。完整原题仍 **OPEN**。

## 1. 对象、形成分工与实际阅读

作者为 audit_base。root 未参与 summable marked-edge 权重、近远场证明或 SR18a–SR18c 的形成。作者先报告了可选临界对数预算；root 完整初审后要求把作者已形成的这一部分写全，并指定必须保留有限响应来源和积分端点。这是内容完整性审查请求，不是 root 形成或代写证明。不得把初稿通过意见当作修订稿的最终票。

最终对象：[spectral-response-batch-14.md](../work/spectral-response-batch-14.md)。

| 项目 | 最终值 |
| --- | --- |
| UTF-8 bytes / LF | **29,815 / 794** |
| SHA256 | **8340e57cc6974816b80c019f1321c4cd0b0d92a4efc10bdbbfb38b63bbc0895c** |
| Git blob | **fd01985a27519c316b13a74247adcda4ba8fd0cc** |
| 最终实际阅读 | **LF1–280、281–570、571–794，覆盖全文** |

初稿 24,856 bytes / 681 LF、SHA256 `885b67835bcc14ba8b6302330daa204d20790f01cd3967a59a5b89c708ad0b14` 曾完整读过；最终票重新读全部修订正文，没有只凭 diff 或旧身份放行。

直接祖先均固定于 `63a39a234d604e289221b6c7de66893e6e23f8b2`。root 本批完整读 plain-3 native-scale-comparison（353 LF，blob `7db1748327847662e001bc7c4babf0a05b32af74`）、native-energy-curvature（536 LF，`aaba91fafbab81553cf285d028b683d4db32dd2c`）、native-spectral-rate（416 LF，`28aec37a8ab95ec2fe72e1d2cb3aee3a7d879e6f`）、unit 3.3.1 native-mean-bubble-bridge（307 LF，`f0797b11651fb04ea370486565a62f087bd3ea19`）、plain-2 native-thermal-stability（291 LF，`061dd86b6e29d1aa0fbcb857847657b730da735a`）、native-offcritical-mass（267 LF，`d8858772a223bf7af54f63be08e167327b2c9697`）及 native-response-scope-review（124 LF，`10cb494297a353f959492e22c11b132fc10c4330`）。collective-composite-response（551 LF，`cc8fd89a2bd5e86630cd745e551df76ad4d42341`）只读 LF1–180，覆盖所采用的无分支 susceptibility 上界；后文未计完整认证。

这里重算短的有限源收缩和次临界 passage，未本轮重开 DSS、正源 Lee–Yang、classical 场定理或 finite-response 的全部 primary 论文。相应输入继续保持仓库已明示的来源范围；本票不产生一张追溯整个祖先链的新票。作者 source 表没有把局部阅读误记成全文。

## 2. SR1–SR10：实际导数、计数与 summable 权重

每条无向键只出现为 `(x,i)` 一次，`i=1,2,3`。pressure 是每点 log partition，不除以 beta；能量变量不含 beta。由 GKS 与 Lebowitz，固定 marked edge 的 spin-pair row 总和至多 `2 chi^2`，energy row 由有限个平移 bubble 支配。取更大的仍严格次临界参数得到同一个可和包络，足够通过有限 free volume、局部微分及所有空间和。不存在临界可微性偷渡。

在 susceptibility 导数中，把 `(x,i),y` 变为 `u=-x,v=y-x` 是全部有序二点指标的双射。因此 `chi'=sum_i A_i`，没有额外二。每点能量恰是三个正向键，故 `p'=sum_i G(e_i)`、`p''=sum_i B_i`。pressure 取极限通过局部 bulk convergence 和边界／体积消失，再积分重获导数，足以避免在热力学极限直接交换二阶导数。

对固定 marked edge，GKS 给邻点比值落在 beta-star 决定的紧正区间，`H_u=sqrt(G(u-a)G(u-b))` 与同温度 `G(u-a)` 双边可比，故 **W=sum H 与完整 chi 可比且有限**。DSS kernel 对角是 `2H_u^2`；countable Gram 构造合法。Wick 两个交叉项为 `H_u H_v(r_u/r_v+r_v/r_u)`，减去 Gram 项，准确得到 SR8 的 Hilbert 距离平方及 scalar ratio 距离平方。后者不能删除，正文保留正确。

`z_u=(v_u,r_u)` 一致有界，Bochner barycenter 对可和 H 存在。展开加权方差恒等式产生 `W` 分母，SR10 的 `A_e/chi` 因此准确。整个步骤使用确定性的可和 covariance 权重，没有给全空间常数自旋和赋予一个未定义随机变量。

## 3. SR11–SR19：能量谱与临界预算

近场每个球壳的项数为 `O(r^2)`，两点乘积为 `O((1+r)^-2)`，含重合键在内总和 `O(R)`。远场的每条边两端都离 marked edge 大于 R，故 `H_u,H_v<=C/R`；围绕同一个 barycenter 的平方三角不等式与 degree-six 计数给 `C A_e/(R chi)`。先对三个方向求和，再取 `R=sqrt(1+chi'/chi)>=1`，得到

\[
 [p''(\beta)]^2\le C[1+\chi_\beta'/\chi_\beta].
\]

这不需要 `A_i` 逐方向相等。SR14 的 profile 版本对有限单位平移使用同一邻点比值常数，近场为实际 bubble，远场为实际 tail supremum，合法；没有任何猜测的相关指数。

非负 energy covariance 和 `2|b_e b_f|<=b_e^2+b_f^2` 给全部 signed bond probes 的 Schur row 界。中心化 map 可从有限支撑源延拓到 `ell^2`。绝对可和 kernel 的 Fourier 矩阵连续，实际 covariance 正定给其半正定性；`ell^2` 上界先给几乎处处，再由连续性得到每个 momentum 的 SR17。未使用能量谱的温度序。

SR18 是非负局部可积响应的直接积分。SR18a 所用对称 endpoint 有限响应收缩得到

\[
 \beta\mathcal B_\beta\chi_\beta'
 \ge\chi_\beta(\chi_\beta-\mathcal B_\beta).
\]

两个 endpoint 贡献取消左侧相应二，不出现单端点版本的系数错误。`mathcal B<=C(R+chi/R)`，取 `R=sqrt(chi)` 得 `mathcal B<=C sqrt(chi)`。临界 free susceptibility 发散，加上有限盒的 GKS 与 beta 连续性，令有限体积与温度的 supremum 交换，从而 `chi_beta` 发散。近临界即有 `chi'>=c chi^(3/2)`；向临界零极限积分 `chi^-1/2` 的导数，方向是 **chi<=C epsilon^-2**。该上界作为同行既有输入归位正确。

把它代入 SR18 后，截断平方预算为 `O(1+log(epsilon_0/epsilon))`。SR18c 的分部积分边界是 `+epsilon^alpha F(beta_c-epsilon)`，另一项也是正号；边界趋零，剩余 `s^(alpha-1)(1+log(epsilon_0/s))` 对每个固定 alpha>0 可积。正文对左侧使用非负单调极限，未假定临界 `p''` 存在。**无权平方积分不由这一论证得到。**

两项 pressure Bregman 差之和正好是 `h[p'(beta_2)-p'(beta_1)]`，再用 Cauchy–Schwarz 给 `h^(3/2)` 因子。它是 pressure density，不是两个 homogeneous infinite-volume spin laws 之间凭空存在的 likelihood。SR1–SR19 全程没有正 classical amplitude 前提。

## 4. SR20–SR35：另有正振幅前提的完整局部自旋路径

本节额外采用 `A_c>0` 分支及其已支付的场／矩结论。`E_N` 保留全部穿过边界的键，在每个固定 N 是有界局部量。因此整个 infinite spin law 的 exponential tilt 确实存在；不是无穷齐次 likelihood。

正 smooth compact envelope 在所有 energy endpoints 的一个固定邻域下界正。SR22 使用的是 native-spectral-rate 的**同一正源方差**窗口，不需要该文对任意多源的额外整场耦合表述。以有限个小方块覆盖支撑、平移不变性和 covariance Cauchy–Schwarz 把原齐次 `N^5` 方差下界转成任意固定小比例盒的 `chi>=cN^2`。计数常数只依赖固定几何。因此在实际 local cooling law 中，邻点比值和 GKS 给 SR25 的 **W>=c N^-1/2**，不假定 energy covariance 随冷却单调。

有限 NB2 的 observer 是全部 energy endpoints。exact finite attenuation 在追加小冷却时的对数 tanh 导数由固定正下界控制，occupied edge 数由 degree bound 支付。SR27 的 normalized deficit 为 `D_s/(2 b_s^2)`；源方差导数前的 `b_s` 和它的平方根分母准确取消，得到 `A_s<=C sqrt(D_s sum_D G_s^2)`。只用 **raw** deficit coupling order `D_s<=mathfrak D_N`，未用 normalized deficit 的错误单调性。IR 加上 endpoint region 大小给双重 bubble `O(N^4)`，于是 SR29 成立。

固定 N,s 的源和能量都是有界局部多项式，free volume passage 不需要取原 native record 的尺度极限。有限 raw deficit 先由有限 critical law 支配，再由加边与加体积顺序支配为原 critical deficit，常数保持一致。

far energy sum 的 `c_u^-1` 成本是 `N^(5/2)`，乘 `W^-1<=CN^(1/2)`，恰给 `N^3 A_{s,e}/R`。对 marked edges 求和时 `beta_c sum_e A_{s,e}=A_s`，计入能量的两个 beta-c 后只是固定常数。最终 `Var E_N<=CN^3[R+N^2 sqrt(D)/R]`，优化给 `N^3+N^4 D^(1/4)`，包括 R 大于能量区域直径的情况。

中心化 log normalizer 满足 `L(0)=L'(0)=0`、`L''=Var_{Q_s}E_N`。两向 KL 分别为 `L(theta)` 和 `theta L'(theta)-L(theta)`，总和 `theta L'(theta)`；SR34 的方向与常数尺度正确。SR35 因 onsite `a_N>=N^-1` 自动令 theta 最终小于 1/2，并以 `sqrt(D)<=C sqrt(a_N)` 支付捕获窗口。没有省略 `N^-1` 项，也没有推至真实 variance crossover。

## 5. 并发成果与通过范围

最终审查前 root 另外完整读取了并发 `354c85128888d7f3209c3daeb93a1d005400b5ff` 的 plain-3 `crossover-energy-response.md`（26,053 bytes / 618 LF，blob `16ef69e3d779e588b859cd5f9ff33559b5eea25d`）。其 (17)–(21) 与 SR22–SR35 的局部捕获窗口重叠，并另给更广路径及零振幅分支的结果。该事实已通知作者并进入 audit / attempt；不能把 SR 的独立形成叙述升级为相对当前 main 的独有新进展。详见 [postfreeze-native-intake-batch-14.md](postfreeze-native-intake-batch-14.md)。

本审票认可冻结稿在其明确的**初始固定快照**上的数学推导，不回填并发新前提。无分支 summable-weight pressure 和平方响应预算仍是本批独立推进部分。冷却窗口即使覆盖更大的参数范围，仍不选择真实空间 dilations 上的 covariance；SR18 的热积分也不等于 RL 的相对尺度信息长度。宏观非 Gaussian 见证、固定纯幂规范、全实 mesh 唯一极限、OS 和完整 Möbius 等原目标均未因本票关闭。

本批数学程序 **0**。文本 metadata 仅用于精确身份绑定，不计证明或数值检验。未修改作者正文；若最终 hash 改变，本票不能自动沿用。
