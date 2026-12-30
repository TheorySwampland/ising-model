# 第十四批冻结后并发摄取：同池混合源与原 current 证书

Unit：**Ising 3.3.8**。只读摄取者：**audit_geometry**。2026-10-12 UTC。

**结论：peer 3.3.3 对一个原模型下界证书证明了实际衰减；完整原题仍 OPEN。** 新 MPC 有原终端坐标池内合法的混合源 Gaussian 试验，并证明其 raw full-current 分量平方质量证书在固定有界 pre-color 选择密度下趋零。这是实质研究边界，不是 selected 物理矩、增强分量贡献或最优同池预测的消失定理。没有发现需要改变本 unit 已冻结 GR／OE 结论或前提的新证据。

本记录形成于 GR14 主稿冻结和 OE14 完整非作者审读**之后**，只作新增报告与相关主稿的后置摄取。它不修改任何已冻结证明或本批报告，不将这里的新来源回填为那些证明的前提。

## 1. 固定快照、精确来源与实际读取

本次固定 root 已取得的 main [354c85128888d7f3209c3daeb93a1d005400b5ff](https://github.com/TheorySwampland/ising-model/commit/354c85128888d7f3209c3daeb93a1d005400b5ff)。通过 GitHub plugin fetch_file，显式以此完整 ref 只读两个路径：

| 文件完整路径 | 实际语义读取范围 | UTF-8 bytes / LF | Git blob |
| --- | --- | --- | --- |
| [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-mixed-source-pool-current-decay-2026-10-12.md](https://github.com/TheorySwampland/ising-model/blob/354c85128888d7f3209c3daeb93a1d005400b5ff/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-mixed-source-pool-current-decay-2026-10-12.md) | **全文 LF1–82** | **7,171 / 82** | **0a2fec70a30dfafd41eac9810cb891d714b61f8d** |
| [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/mixed-source-pool-prediction-and-current-certificate-decay.md](https://github.com/TheorySwampland/ising-model/blob/354c85128888d7f3209c3daeb93a1d005400b5ff/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/mixed-source-pool-prediction-and-current-certificate-decay.md) | **全文 LF1–390**，分 LF1–180、181–390 读完 | **35,224 / 390** | **9944565c63581cc78e7e9cae5fb3650603d08706** |

报告 SHA256：**c9b2c57502bceb7026aa38c0e52c52da4c9436efbbec60d0c7e94aafa9b1af41**。

MPC 主稿 SHA256：**9872a0964316f3ec0c58a83824c70b9fc2e930f4880533144520e4aa0fb8a9f7**。

合计 **42,395 bytes / 472 LF**。报告读取显示另有终止空行，不把它增加为新的 LF。两文件正文的 Git blob 由实际 UTF-8 bytes 重算，与服务 sha 相同。没有显示截断或未补读段。

选择 MPC 作为本次全文核查的唯一新主稿，因为它就是报告实际采用、最直接改变此前待付几何证书的对象。报告将 MCE 高矩改进和 FCC 分解明确列为独立后续候选，当前不由 MPC 审票采用；本次没有为了扩大来源数量读取或导入它们。按 root 分工，也没有重复读取 plain-3 的 native-critical-rate 和 crossover-energy-response。

## 2. 报告状态与证明范围分别记录

报告陈述 MPC-v1 已获完整非作者审查的 PASS within stated scope，作者已全文接受，review 覆盖 36 个公式及全部未编号论证。主稿头部仍保留作者冻结时的 pending 状态。两者表示不同时间的记录，不能据主稿历史字段否定报告的当前采用状态，也不能据报告替未读审票补发本人的独立通过。

本次完整阅读了 MPC1–MPC36、十个正文节和全部末尾 source locators，逐项核对下面的新代数、尺度因子、选择密度和限制。**本次未读** MPC 的独立 review、作者接受原件及其完整 52／67 件来源包，也未重新读取 CFK、CMS、SSG、GM、SG 等全部祖先。其无限 critical current／physical kernel 和 susceptibility 来源依赖按主稿明示合同保留。本记录是后置范围审计，不是对未读祖先或未读审票的认证。

尤其要保留 CFK 的强输入：实际 sourced-plus-vacuum 完整整数 current、完整 rooted components 连同整数记录的 total-variation 极限，以及固定 summable source 的原 prior 恢复。MPC 在 LF120–122 具体说明如何以固定正概率标记扇区条件化来取得所需固定源连接事件极限；**仅 finite-edge cylinder 收敛不够**。该使用条件已读清，但本轮未重证 CFK。

## 3. 已读主稿中的新真实模型结果

### 3.1 混合源四阶下界是直接证明

始终使用原 complete total current \(N\)，其中包含已经暴露的正整数计数，完整正支撑分量记为 \(K_i\)。ordinary completion 的 residual currents 不能替代 \(N\) 成为物理 kernel 的输入。

对固定原 \(N\)、非负源 \(a,b\)，MPC 采用原组件公平颜色 \(q_i\)、原 augmentation coins 和增强分量内第一份公平自旋颜色。固定 coins 后，
\[
 f_{ij}(q)=q_i\,\mathbf1_{\{K_i\leftrightarrow K_j
                  \text{ in the augmented graph}\}}
\]
逐坐标递增且全局翻色为奇。有限 product signs 的 association 在正文中归纳证明，故 \(E_qf_{ij}f_{kl}\ge0\)；没有假设有源 current 边的 association。

第一份自旋符号的精确四阶展开有两部分：\(B_aB_b\) 和不同增强分量、同 \(q\) 颜色的非负交叉项。对每对不同原分量，前者保留系数 \(4p_{ij}\)，后者保留 \(4(1/2-p_{ij})\)。相加得到所需系数 2，连同同分量对角项，准确给
\[
 E_N[M_a^1M_a^2M_b^1M_b^2]
 \ge\left(\sum_Ka(K)b(K)\right)^2.
\]
重复标记、零源质量和不同增强分量均保留。该混合结论不是对旧 diagonal CMS 不等式作无效极化。

同一个展开还给指定非负源多项式的逐源单调性。因此在物理着色前选定、可依赖实际记录的 \(0\le v\le w\) 可先在固定 \(N\) 下支配相应矩，再平均选择密度；没有把随机 \(v\) 冒充 \(\mu\otimes\mu\) 下的确定性源。

### 3.2 同池 Gaussian 试验保留原合同

对所有实 \(R\ge1\) 使用原
\[
 w_z=e^{-|z|^2/(2R^2)},\quad
 W=\sum_zw_z,\quad
 \lambda=\sum_zw_zG(0,z),\quad V=\mu(M_w^2).
\]
两个原有序 prior 都是 \(w_aw_bG(a,b)/V\)。选择密度 \(0\le j\le B\) 在物理着色和 Gaussian noise 之前确定，\(\mathfrak F=j\,\mathbf P\) 是未归一化有限测度，\(m=E_{\mathbf P}j\)。只用实际终端池 \(E_\beta\) 内的 \(0\le v_\beta\le w\mathbf1_{E_\beta}\)，保留原站点强度 \(s_z=\alpha w_z/\lambda\)。

可观察的线性统计准确为
\[
 S_r=\sum_z\frac{v_\beta(z)Y_z^r}{\sqrt{w_zW}}
     =M_v^r/\sqrt{\mathcal A}+\sqrt{\rho_\beta}Z_r,\quad
 \mathcal A=\lambda W/\alpha,\quad
 0\le\rho_\beta=\sum_z\frac{v_\beta(z)^2}{w_zW}\le1.
\]
两个 noise families 独立，\(\rho_\beta=0\) 不作除法。latent current／增强图未向观察者增加可观察信息；全空间 \(M_w\) 作为待预测目标，不被偷放入终端坐标池。

在原物理密度 \(h_w\,d(\mu\otimes\mu)\)、\(\|h_w\|_2\le\sqrt3\) 的明示祖先下，MPC 的条件源单调性和原 Wick 上界支付
\[
 \int T^2\,d\mathfrak F\le m+6Bk+3\sqrt3Bk^2,\quad
 \int UT\,d\mathfrak F\ge kg_R,\quad k=V/\mathcal A,
\]
\[
 U=M_w^1M_w^2/V,\qquad
 g_R=V^{-2}E_{\mathbf P}\!\left[
             j\left(\sum_KW_Kv_\beta(K)\right)^2\right].
\]
有限测度下投影／Cauchy 给报告所列 prediction 下界。\(m=0\) 单列定义为零。\(c_G\alpha\le k\le\alpha\) 保留原 Gaussian 中心卷积与 SSG 的来源，不能在删边图上自行替换。

有界 positive sine 试验的 \(t^4k^2\) 余项也在正文给出；其混合第六次量先以固定 \(N\) 单调性、再以 \(h_w\) 的 Cauchy 和六阶上界控制。它仍需要 \(g_R\) 的正下界，未因试验合法就完成实际原生比较。

## 4. 原 raw-current 证书衰减：两个代价都支付

令
\[
 C_N^{\rm raw}=\sum_KW_K^2,\qquad
 X_N=C_N^{\rm raw}/V,\qquad d_R=E_{\mathbf P}X_N.
\]
这里 \(N\) 是 current 记录；\(C_N^{\rm raw}\) **不是**本 unit HC／OE 记号里的截断 susceptibility。

MPC25 在有限图对每个固定 \(a,b,x,y\) 作原 factorial-current switching，保留全部重合端点：
\[
 P^{a\triangle b,\varnothing}(x\leftrightarrow y)
 =\frac{G_{xy}\mu(\sigma_a\sigma_b\sigma_x\sigma_y)}{G_{ab}}
\]
用于受支持的标记扇区；零 prior 扇区用未相除的 partition identity。经上述完整 component 极限后再恢复原有序 prior，才可消去 \(G_{ab}\)。独立目标 prior 的总质量是一，没有新 root bias。

原四阶 pairing 上界和 \(F_x=\sum_aw_aG_{ax}\le\lambda\) 随后给
\[
 d_R\le
 \frac{\sum_{x,y}w_xw_yG_{xy}^2}{V}
 +\frac{2\lambda^2}{V}.
\]
第二项来自两份 crossed pairings，不能省略。原 Gaussian convolution 的中心最大值是所用旧 GM 来源；它也与正 covariance Fourier 密度和非负 Gaussian Fourier 系数相容，未采用 H2。

定性部分分别控制两项：先固定有限 displacement box，用 \(G(z)\to0\) 处理其外部；在 box 内用 \(\lambda\to\infty\)、\(W\to\infty\)。次序为固定 box、全实 \(R\to\infty\)、再扩大 box，未选取特殊尺度。

定量部分采用主稿明确指出的旧原模型
\[
 G(z)\le C/(1+|z|_\infty),\qquad
 \chi_n\ge cn^{4/3}.
\]
原 Gaussian 的离散平方配方给
\[
 \sum_xw_xw_{x+z}
 \le (1+\sqrt\pi R)^3e^{-|z|^2/(4R^2)}.
\]
shell 求和分别给 Gaussian bubble \(O(R^4)\)、\(\lambda\le CR^2\)，而 \(\lambda\ge cR^{4/3}\)、\(W\asymp R^3\)、\(V\ge c_G\lambda W\)。所以两项分别是 \(O(R^{-1/3})\)、\(O(R^{-1})\)，总得 \(d_R\le CR^{-1/3}\)。取整和半整数平移均在原离散 Gaussian 上处理。

条件下界 \(X_N^2\le E_NU^2\) 与条件 Jensen 给
\[
 E_{\mathbf P}X_N^4\le E_{\rm nat}U^4
 \le\sqrt3(E_{\mu\otimes\mu}U^8)^{1/2}
 \le105\sqrt3.
\]
两份自旋只在参考 \(\mu\otimes\mu\) 下独立；实际 \(h_w\) 仍在 Cauchy 前保留。继而
\[
 E_{\mathbf P}X_N^2
 \le (105\sqrt3)^{1/3}d_R^{2/3},\qquad
 0\le g_R\le B E_{\mathbf P}X_N^2
 \le CB R^{-2/9}.
\]
因此固定 \(B\) 时证书实际趋零；本篇已证明的增长选择密度充分范围仅为 \(B_R=o(R^{2/9})\)。没有预用报告明确留待后续 MCE 的更强矩改进。

## 5. 对原缺口及本批冻结稿的影响

这项新衰减包括旧的 raw full-current square、相应 \(\sum_KW_K^4\) 下界证书，确实排除了在固定有界原选择密度下继续把它们当成可保持固定正值的未知付款。此结论来自实际原 prior 和原 complete \(N\)，没有改成 residual-vacuum 试验。

但下列量处于该证书之上，MPC **没有**对它们证明趋零：

- selected 物理 \(E[U^2]\) 或混合四阶量；
- 原物理 augmentation 所留下的额外分量交叉贡献；
- 同一个终端 Gaussian 池对 \(U\) 的最优实际预测能量。

\(g_R\) 是未归一化证书，密度质量 \(m\) 和 \(B\) 必须同时保留，不能改成无成本的选后规范。此前 QAC 在固定有界密度、正质量和 Binder-collapse 等明示条件下给出的正 selected \(U^2\)，与本篇衰减相容。真正未付的下一项仍是增强后的原物理收益能否由实际同池坐标以原强度／完成密度代价捕获，并支付既定 natural-versus-fresh 比较；报告未宣布已完成。

MPC 没有否定本 unit GR 的正探针逆温 martingale、成对 Hilbert 成本或 OE 的二点／susceptibility-volume 结论。这些冻结稿均不采用 raw current 四阶证书，也未以它作原宏观非 Gaussian 的已付下界。本次不改它们的来源范围。MPC 亦不提供原纯幂常数、全实 mesh 的唯一场、全部原规范 Schwartz 矩、非 Gaussian、OS／clustering 或完整 Möbius／SCT 闭合。

本分支只新增本记录，其他 unit、根规则和远端均只读；未外发、未推送。数学程序 **0**。uv Python 只计算文本身份；文件复制、取得或哈希匹配不增加语义阅读或审查身份。

