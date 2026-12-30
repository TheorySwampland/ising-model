# B16 独立审查准备：MH 的实际概率法与前缀接口

Unit **Ising 3.3.8**，batch **16**，2026-10-12 UTC。
阅读者：**/root/audit_response**。这是新稿冻结前的来源阅读记录，不是新稿形成贡献或预先审查票。未把 B16 预告中的结果当成证明，也未向作者提供新稿推导。

## 1. 固定来源与完整阅读范围

本轮使用 GitHub plugin，在固定远端
`2a9b9ecdc6beac08f1381fe39676c4357a057a30` 取得下述 MH 正文和审查。先前已核实从初始 `e2b23524` 到该 pin 的变动没有涉及 3.3.10；这里仍明确绑定本轮实际取得的版本。

| 来源 | 实际阅读范围 | 本轮正文身份 |
| --- | --- | --- |
| [MH 当前正文](https://github.com/TheorySwampland/ising-model/blob/2a9b9ecdc6beac08f1381fe39676c4357a057a30/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/macroscopic-history-loss.md) | **全部 914 LF**，连续读取 1–200、201–460、461–710、711–914；包含全部 MH1–MH34、两例、来源与后续审查记录 | 39,049 UTF-8 bytes；Git blob `b6c3f672efa74661a22e5d0118b1b03fe135aea2`；SHA256 `9cfd7015ea8631f0ff6c7232e0bfb1664b5821ce2f7641fd27d6bc7f39a94df7` |
| [MH 完整非作者审查](https://github.com/TheorySwampland/ising-model/blob/2a9b9ecdc6beac08f1381fe39676c4357a057a30/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/macroscopic-history-loss-review.md) | **全部 709 LF**，连续读取 1–210、211–450、451–709；包括其独立身份和所有来源边界 | 29,918 UTF-8 bytes；Git blob `50d392284cd4d9df9b257c3a17f9844662a659a0`；SHA256 `84365f582abea49537cf8af343f127c3e135272075bc95da6f322a6e8e8def4d` |
| [本 unit NI 正文](../work/information-response-batch-14.md) | 本轮新读完整 §8，LF767–871，涵盖 NI55–NI61；不称为本轮新读全篇 | Git blob `69b5a5f906a88ad84532d915b7d74522332c8b13`；SHA256 `1e3bc655c785cf8dce80cbfa59a1766107e28afd77699c08e61441f1a22b1d72` |
| [NI 审查](review-information-response-batch-14.md) | 本轮新读完整 §8，LF276–324；不称为本轮新读全票 | Git blob `08648b8614d852aa41298976f3635555f2f670f4`；SHA256 `892a17a09c98f463cbfd4f9d721a3444d02683de2e7d077452262a78fc32abf8` |

MH 两份取得正文的 Git blob 均经内存重算与远端值逐一一致。NI 两份也在相同 pin 取得，且本地已读文本的 Git blob 与远端一致。哈希、LF 和 bytes 用 `uv run --no-project python` 或 git/sha256 文档身份命令核对，不是数学数值试验。

MH 现正文 §11 指明，原作者数学冻结为 876 LF、Git blob `1a9826ab4e4e3b6176db88bfb4d6853696000e15`、SHA256 `1d7991b20cb543b5c60fc9b87f65d490e873ef8d22e06cb7efa646f60fda1294`；当前增加了 status/provenance。该旧 blob 的一次直接读取返回 404，故本轮**没有**声称取得旧冻结字节或重做两版逐字节比较。实际读完的是上表可取得的当前 MH 正文和完整已有审查；当前数学论证本身没有用旧 blob 的可取得性作前提。

MH 审查的 PASS 有其明确边界：它检验 MH 推导，采用自身 HV/SP/HC 等祖先的指定输入。本轮未重新读完那些祖先或外部临界磁化论文，不将这份完整审查的来源表冒充自己的全部 primary 阅读。

## 2. 必须区分的四个概率实验

固定有限 K，F=E\K。以下符号沿用 MH；S_out 指由 F 上实际簇计算的质量平方和，S_full 指原图全 FK 簇的质量平方和。MH 按所作用的图通常将二者都写作 S，此处仅为阅读时防止混淆而加下标。

| 概率法 | 实际抽样 | 不能替换成 |
| --- | --- | --- |
| 原 free FK 法 phi | 全原图、cluster weight 2；phi S_full=V_X | source-biased completion 的上方法 |
| 上方 outside marginal psi | 先从 phi 抽样，再只保留 F 的 bits | fresh deleted law phi^K |
| 下方 fresh deleted law phi^-=phi^K | 删去 K 的真实自由 FK 图，保留所有顶点与原 source weights | clipped 原样本的 outside law |
| SP/HV source-conditioned completion | 其上方边缘法为 (S_full/V_X) phi | 产生 MH outside prefix 的独立原 FK 法 |

最后一种实验的精确 correction 仍为

\[
\Lambda=E_{\rm comp}[S(\omega^+)-S(\omega^-)]
 -\operatorname{Var}_{\varphi}(S_{\rm full})/V_X.
\]

因此不能去掉其 variance correction，也不能先换到 completion 上方法再声称保留了 MH 的原 prior。

MH2 的原 ordered-pair/history 概率是

\[
\nu(x,y,h)=\frac{w_xw_yG(x,y)}{V_X}\pi_{x\to y}(h).
\]

它已归一；对角 pair 使用空 history。K_h 包含所有 zero queries，不能缩减为 odd trail。生成 outside prefix 的新鲜原 FK 样本与 H **独立**；只在固定 H 后，其 outside 集合与允许的边枚举依赖该 history。枚举不能依赖尚未观察的 FK bits。

## 3. MH9–MH16：同一前缀下的上下条件法

在同一个已实现 outside prefix xi 上，上方法是原 FK 法条件于 xi，下方法是 K-deleted 法条件于同一个 xi。它们通过同一物理规则构成：已观察 closed edges 删除；已观察 open edges 的端点识别；其他未观察 edge copies 保留原耦合；只有下图再删除 K；识别顶点的 source weights 相加。

这是零场 FK/Ising quotient，而不是原自旋在 parity history 下的 posterior。Closed FK bit 不强制两端自旋相反。平行边保留不同 edge copies；loop 的 FK bit 仍有参数 p，但其自旋能量为常数且不改变簇质量。

对当前边仍在场的两个 quotient，MH9–MH11 定义

\[
r_j=P_-(\omega_{e_j}=1\mid\xi)=\frac p2(1+G_j^-),
\qquad s_j=P_+(\omega_{e_j}=1\mid\xi)=\frac p2(1+G_j^+),
\]

\[
t\le r_j\le s_j\le p<1,\qquad
t\le G_j^-\le G_j^+\le1,
\qquad
d_j=r_j(U_{j,1}-U_{j,0})\ge0.
\]

U_(j,b) 是下方法再条件于当前 bit=b 后的 S_out 均值。尤其 U_(j,0) 是下方 quotient 再删除当前边后的实际方差。端点已被识别为同一顶点时 d_j=0 且 G_j^+-G_j^-=0。

MH 的

\[
M_j=E_{\varphi^-}[S_{\rm out}\mid\mathscr F_j]
\]

是在**下方法**下的 martingale。它在上方 psi 下的条件漂移是

\[
E_\psi[M_j-M_{j-1}\mid\xi]
=\frac{G_j^+-G_j^-}{1+G_j^-}d_j\ge0.
\tag{READ-MH12}
\]

实际增量 M_j-M_(j-1) 并不逐样本非负，也不能声称它在 psi 下是 martingale。精确 response 和 budget 为

\[
R_K=\psi S_{\rm out}-\varphi^-S_{\rm out}
=\sum_jE_\psi\left[\frac{G_j^+-G_j^-}{1+G_j^-}d_j\right],
\qquad
(1+t)R_K\le Q_K^{\rm out}\le2R_K\le2V_X.
\tag{READ-MH13-15}
\]

这里 Q 的每项是 E_psi[(G_j^+-G_j^-)d_j]。每个 prefix 的实际上方概率都保留；没有 uniform prefix-probability floor。这个与 |K| 无关的总预算，不是对每个条件方差、每个 d_j 或 observation 次数的确定性上界。换不同边作 first observation 的 MH16 不能直接相加。

## 4. MH18–MH21：两种新鲜条件样本也不能合并

alpha_j 的两个 source-cluster masses 来自**下方 quotient 再删当前边**的 FK 样本；b_j 的 connecting-but-disconnected-after-clipping-K 事件来自**上方当前边仍在场**的 FK 样本。给定同一 prefix，这两个样本独立。其乘积不是 source-conditioned completion 的联合抽样。

短路径事件 chi_(j,L) 仍在完整 outside marginal psi 下求条件概率，包含当前 edge bit 所需的概率。只对被选的至多 L 个不同 K-edge copies 支付 t^L；未要求规定整个 K。MH18 的 alpha_j 下界与 MH20–MH21 的正预算均保留这两个条件法。

## 5. 无限图、源与 history 的合法顺序

MH22–MH23 先固定实际 mesh、有限 K、有限 prefix 和有限 source truncation。采用的临界有限簇结果用于非局部 cluster observables 的自由体积极限；对固定 prefix 可以除以其固定正概率。移除 source truncation 用 2W W_tail 的确定性误差，其中 W=sum_x w_x 仅在固定 mesh 有限，不宣称它在尺度间一致有界。

在已构造的无限态内部，先用下方 bounded martingale convergence，再用固定 K 的有界 Radon–Nikodym density 把 L1 收敛转到 psi。然后 telescope 得到 countable 非负响应级数。密度 (1+t)^|K| 只用于这个固定 K 的法识别，不对 history 平均当作尺度一致估计。

最后对 proper countable history 法逐个有限 K_h 使用恒等式并以 Tonelli 求和。无需 E_nu|K_H| 有限。MH 没有将固定源的 completion tail 自动升级为随 mesh 变化的 uniform tail。

MH30–MH33 的 NN cycle 校准说明为什么保留概率必要：原方差一致有界，下方 unconditioned 当前边损失为 O(1/N)，但一个 all-open prefix 后条件损失为 2tN。该 prefix 的实际上方概率是 t^(2N-2)(1+t^2)/(1+t^(2N))，其加权贡献仍趋零。此例只反驳无代价的逐条件态转移，不是原三维临界 Gaussian-source 的反例。

## 6. 本 unit 的原 Gaussian prior 接口

NI55–NI61 在所有实 N>=4 固定

\[
w_N(x)=A_N^{-1}e^{-|x|^2/N^2},\quad
X_N=\sum_xw_N(x)\sigma_x,\quad EX_N^2=1,
\quad \nu_N(x,y,h)=w_N(x)w_N(y)G_c(x-y)\pi_{x\to y}(h).
\]

其 L_N=E_(nu_N)[1-E_(mu_c^(K_h))X_N^2] 用实际删去所有 queried bonds 的自由态；不是原自旋 posterior。固定 Gaussian variance normalizer 下，NI 明确支付 M0，并有

\[
3-EX_N^4=3L_N+\epsilon_N,\qquad
0\le\epsilon_N\le C(q_a^2+a^3),\quad q_a^2\le C/N.
\]

这些范围仍不证明 L_N 有正 liminf 或极限，不选择原题所需的固定异常幂与常数。MH 的正总预算也没有给出 macroscopic lower mass。

## 7. 独立性与待审查状态

本记录只准备上述已发表接口及其实际读取范围。B16 预告中的指数矩、上方 martingale 最大尾、停止后尾预算均没有在这里被当作已得定理；应在新作者冻结后完整检查其正文、量词及所有极限。未打开未冻结新稿，未修改任何 peer 文件或新稿，未提交或发帖。
