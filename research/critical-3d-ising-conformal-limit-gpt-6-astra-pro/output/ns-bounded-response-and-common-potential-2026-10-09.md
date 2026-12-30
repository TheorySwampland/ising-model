# P44：原保留质量到有界响应的比较与共同权重势预算

Ising 3.3.1，2026-10-09 UTC。本批继续原 NS 实际停止过程的源响应费用路线。原始“三维临界 Ising 模型的非高斯共形标度极限”仍未解决，O1–O5 全部开放。

本批补上了此前缺少的一项具体比较：**在原有保留事件质量 \(n_A\) 有正下界的同一塌缩检验族中，实际回答损失加权的有界响应 \(Q/(1+Q)\) 也有正下界。** 证明使用原共同保留权重的一个固定凸势，原停止、原四个 Gaussian 标记及原参数均保留。它把下一步需要支付的对象明确为一个有限、非负、没有额外源平方的实际均值。该均值的消失上界仍未证明。

另一项结果给出了同一共同权重下的精确分数次耗散账户。其终端通过原正确停止时间上的条件期望得到一致可积性，既不要求二阶初始矩，也不要求平均查询次数。它提供有限预算和共同保留的越界质量界；这些界还不足以支付上述非零响应。

## 1. 原始目标与远端接续

最终要求的场仍是
\[
\Phi_a(f)=c_{\rm norm}a^{3-\Delta_\sigma}
\sum_{x\in\mathbb Z^3}\sigma_x f(ax),
\qquad c_{\rm norm}>0,\quad \tfrac12<\Delta_\sigma<1.
\]
需要固定纯幂归一化、全部实网格 \(a\downarrow0\) 上同一非零随机温和分布和全部实 Schwartz 混合矩，以及这个同一最终场的非高斯性、完整 OS／欧氏／聚类性质、分离点光滑核、归一化二点函数和全部允许 Möbius／SCT 协变性。当前局部费用结果没有替代这些联合量词。

| 原义务 | 本批后的状态 |
|---|---|
| O1：固定常数和纯幂指数 | 开放；未建立所需固定归一化与指数。 |
| O2：全部实网格唯一场及混合矩 | 开放；未证明所需无子列极限。 |
| O3：规定最终场的非高斯性 | 开放；本批得到原保留质量到一个实际有界响应的下界，所需消失上界、正捕获与最终场传递仍缺。 |
| O4：同一最终场的完整公理 | 开放；未补齐全部 OS／欧氏／聚类要求。 |
| O5：光滑核与完整共形协变 | 开放；未证明 SCT 或完整有限 Möbius 协变性。 |

[P43 报告](ns-original-source-square-and-future-edges-2026-10-09.md)已经支付带原前缀源平方的实际完成响应及完整未来绝对变差，并给出终端源乘积命中预算。P44 保留这些结果的原范围，增加原 \(n_A\) 与新有界响应的比较；旧稿中当时尚无该比较的历史陈述保持原字节。

只读起点为 main [61c10777043318c513f1150604241be226ca2a9b](https://github.com/TheorySwampland/ising-model/commit/61c10777043318c513f1150604241be226ca2a9b)，本 unit 的1,367个 canonical文件与P43回执 [901017ecf3ff383c3b1ec64b723177fc9f7e2cb9](https://github.com/TheorySwampland/ising-model/commit/901017ecf3ff383c3b1ec64b723177fc9f7e2cb9) 完全一致。入库前再次核对实际 main [ef5a180ba073b5acfea3b8acfe3cb65e88d3256d](https://github.com/TheorySwampland/ising-model/commit/ef5a180ba073b5acfea3b8acfe3cb65e88d3256d)，本 unit仍无变化；其他unit相对P43回执已有131项叶变化。完整目录树采用小型不可变子树读取和同SHA子树的已读内容地址复用，共核对12243个条目的SHA／type／mode。复用与后到文件的元数据核对都不算新的证明正文阅读。出版时另取当时最新实际parent并使用非强制expected-head更新。

## 2. 新审阅与采用范围

完整的新独立非作者审阅已通过明确范围：[新审稿](../work/review-p44-bounded-response-and-common-potential.md)和[完整台账](../input/peer-audits/p44-proof-review.json)覆盖 PQ344／作者台账560 LF、FP246／作者台账359 LF，四件全部新鲜全读。冻结新审稿329 LF（canonical导航版仅调整链接并完整存档原文）、台账1815 LF，含30组解析检查，无必需数学修订。另20项来源／绑定身份核对不计数学检查。Root也完整读取四件及整个新审阅，属于作者侧，不计独立票。

| 冻结作者稿 | 本批采用的明确内容 |
|---|---|
| [PQ：原实际前缀有界响应比较](../work/ns-bounded-prefix-response-comparison.md) | 固定凸势的实际损失望远镜；正确终端分类；原参数下保留区域的有界响应下界；精确保留分母的实际均值。 |
| [FP：原共同权重势预算](../work/ns-common-mask-potential-budget.md) | 线性响应的配对势／向下跳平方账户；原 \(T\) 终端支配的一致可积性；精确分数次耗散与共同保留越界质量界。 |

PQ 与 FP 各自证明，不互相充当数学前提。Root 参与了有界变换、共同权重势及其范围检查，另一位作者的代数核算也属于作者侧。冻结作者稿和原台账中的 pending 阶段文字按原字节保留；当前采用来自另附的新完整非作者审阅。没有将旧审阅、作者核算或哈希核对计算为独立票。

本批直接数学接口来自已有 FD、CR、OC、IH、SD 及其固定源临界构造。P43 ON／FE 是接续背景，不是 PQ 势下界或 FP 分数次耗散的新假设。FP 对旧 SD／HG 的选段阅读只用于核对旧势的适用范围；没有据此声明新的整篇证明认证。没有新采用其他 unit 的证明或外部论文。

## 3. 同一个实际均值

保持原完整 Gaussian 权重 \(w_R\)、\(V=V_G(w_R)\)、原生成记录法则 \(\mu\) 与原独立目标先验
\[
\pi(x,y)=\frac{w_xw_yG_0(x,y)}V,\qquad P=\mu\otimes\pi.
\]
四个初始标记使用原 \(\pi\otimes\pi\)。在第 \(k\) 次查询前，原删边图为 \(H_k\)，原第一源为 \(S_k\)，且
\[
s_k=g_{H_k}(S_k)>0,\quad
R_k=\frac{g_{H_k}(S_k\triangle X)}{G_0(x,y)s_k},
\quad
\kappa_k=\frac{G_{H_k}(x,y)}{G_0(x,y)},\quad
Q_k=R_k-\kappa_k\ge0,
\qquad X=\{x\}\triangle\{y\}.
\]
这里 \(R_0=\xi\)、\(\kappa_0=1\)，故 GKS 给 \(\xi\ge1\)。原 \(T\) 在将要分离目标的查询之前停止，或在正常完成时停止；原 CR 观察满足 \(\nu\le T\)。越界回答保留，未被提问的分离目标查询不延伸为一次回答。

原共同权重满足
\[
L_0=1_A\xi,\qquad
L_{k+1}=L_k\min\{1,q_k(J_k)/p_k(J_k)\},\qquad
0\le L_k\le1_A\min(\xi,R_k).
\]
以下 \(E_k\) 是原允许的可预测保留掩码。定义真实回答损失
\[
h_k=1_{\{k<\nu\}}1_{E_k}(L_k-L_{k+1}),\qquad
\mathcal H_E(Y)=E_P\sum_k h_kY_k,\qquad
\mathcal H_E(1)=\mathfrak D_A(E)\le3.
\]
所有函数均留在同一实际 \(P\) 和实际回答之后。补偿公式只对可预测分数使用，不作用于任意未来完成函数。

本批选定的有界响应为
\[
f_k=\frac{Q_k}{1+Q_k},\qquad
0\le f_k\le1,\quad
\mathcal H_E(f)\le\mathfrak D_A(E)\le3.
\]
它满足 \(\mathcal H_E(Q)\ge\mathcal H_E(f)\)，但它本身不等于原 KL、SG 信息费用或保留质量。

## 4. 固定凸势给出下界

取一个不随尺度变化的凸函数
\[
\Phi(z)=
\begin{cases}
0,&0\le z\le1,\\
z-1-\log z,&z>1,
\end{cases}
\qquad
\psi(u)=u-\log(1+u)\quad(u\ge0).
\]
\(\Phi\) 增加、凸且为 \(1\)-Lipschitz。由于 \(L_k\le R_k\le1+Q_k\)，有
\[
\Phi'(L_k)\le\frac{Q_k}{1+Q_k}=f_k.
\]
真实回答使 \(L_{k+1}\le L_k\)，所以
\[
0\le\Phi(L_k)-\Phi(L_{k+1})
\le(L_k-L_{k+1})f_k
\le L_k-L_{k+1}.
\]
对全部实际查询求和，再只扣除原掩码之外的实际损失，得到
\[
\mathcal H_E(f)\ge
E\Phi(1_A\xi)-E\Phi(L_\nu)-\mathfrak D_A(E^c).
\]
丢弃区域的误差系数是 \(1\)，没有乘上越界门槛 \(\Lambda\)。

令
\[
e_A=E_{P_U}[1_A(\xi-1)]=\Gamma(A)-P_U(A),\qquad
n_A=E_P[1_{A\cap C}R_\nu],\qquad
\ell_R=E_P(1-\kappa_\tau)\le\delta_R.
\]
初始凸性给 \(E\Phi(1_A\xi)\ge\psi(e_A)\)。原正确停止的密度恒等式和越界标志给
\[
e_A\ge[(1-\Lambda^{-1})n_A-\ell_R]_+.
\]
终端势必须保留分离目标的 \(F\cap E_{\rm sep}\) 部分；只有 \(F\setminus E_{\rm sep}\) 才是第一源清空的正常完成，并在这里满足 \(R_\nu=\kappa_\nu\le1\)。

使用原初始 IP-H 的同一个 \(1<p<2\)、\(r=1-1/p\)、\(\|\xi\|_p\le B_p\)，原护栏参数 \(\rho\) 和原分离概率 \(d_A\le\ell_R\)，得到固定尺度界
\[
\boxed{\begin{aligned}
\mathcal H_E(f)\ge{}&
\psi\!\left([(1-\Lambda^{-1})n_A-\ell_R]_+\right)
-\mathfrak D_A(E^c)\\
&-B_p\!\left[
\frac{n_A}{\Lambda}+\frac{\ell_R}{1-\rho}+d_A
\right]^r.
\end{aligned}}
\]
这条式子在右边为正时才给正下界，没有隐藏地断言每个初始事件都有正保留质量。

## 5. 原残余区域上的非零有界响应

取原 FD 的远标记且弱后源区域 \(E_R\)，保留原
\(\Lambda_R=\delta_R^{-\theta}\)、\(0<\theta<1\)、\(0\le\alpha<1-\theta/2\)，以及同一初始 IP-H 族。令该原区域的弱源门槛为 \(\varepsilon_R=\delta_R^s\)，\(0<s<1/2\)。已有 FD 的误差预算给
\[
\mathfrak D_A(E_R^c)
\le C_t\delta_R^{1-2s}
+C_H\delta_R^{1-\alpha-\theta/2},
\qquad C_t=\frac{(1+t)^2}{t^2}.
\]
代入上节并用 \(n_A\le3\)，有
\[
\begin{aligned}
\mathcal H_{E_R}(f)\ge{}&
\psi\!\left([(1-\delta_R^\theta)n_A-\delta_R]_+\right)\\
&-C_t\delta_R^{1-2s}
-C_H\delta_R^{1-\alpha-\theta/2}\\
&-B_p\left[
3\delta_R^\theta+
\left(1+\frac1{1-\rho}\right)\delta_R
\right]^r.
\end{aligned}
\]
若原 CR 保留事件前提在同一族中已给出最终 \(n_A\ge n_0>0\)，而该塌缩检验族满足 \(\delta_R\to0\)，则
\[
\boxed{\liminf_R\mathcal H_{E_R}(f)\ge
\psi(n_0)=n_0-\log(1+n_0)>0.}
\]
所有误差在原范围内消失。这里不需要另外要求 \(\theta<1-1/p\)，不重新选择原 \(\theta,\alpha,p\)，也没有使用统一二阶矩。因为 \(f\le1\)，这个正质量不能由越来越大的响应值单独承载。

这是原 NS 反证接口内的具体必要响应下界。它没有宣称本身等价于原 O3，也没有构造塌缩检验族或证明其存在。

## 6. 共同权重的精确分数次预算

FP 保留同一原联合回答核。在支持内令
\[
u_k=\frac{q_k(J_k)}{p_k(J_k)}
=\frac{R_{k+1}}{R_k},\qquad \mathbb E_k u_k=1,\qquad
v_k=\mathbb E_k(1-u_k)_+=\mathbb E_k(u_k-1)_+.
\]
这里 \(J_k\) 是实际联合回答，\(\mathbb E_k\) 表示原前缀条件期望。原 \(T\) 之前，切换同一剩余分量内的目标不改变可行源分量偶性；因此完整联合回答的支持相符。条件于奇偶性的整数辅助计数也保留原共同核。

对固定 \(0<a<1\) 且 \(E_{P_U}[1_A\xi^{1+a}]<\infty\)，设 \(\Psi_k=L_kR_k^a\)。逐答案分解给
\[
D_{a,k}=\mathbb E_k[u_k-\min(1,u_k)u_k^a]
=(1-a)v_k+A_{a,k},
\qquad A_{a,k}\ge0,
\]
从而
\[
\Psi_k-\mathbb E_k\Psi_{k+1}
=L_kR_k^a[(1-a)v_k+A_{a,k}].
\]
非负余量的证明使用向上、向下均值相等和凹性，没有给每个向下答案虚构逐点下界。

精确终端不是通过无界越界值的额外矩得到。原 \(T\) 的 UI 密度满足
\[
\Psi_{n\wedge\nu}\le
1_A\xi^aR_{n\wedge\nu}
=E_P[1_A\xi^aR_T\mid\mathcal F_{n\wedge\nu}],
\qquad
E_P[1_A\xi^aR_T]=E_{P_U}[1_A\xi^{1+a}].
\]
右边是同一个可积变量的条件期望族，故一致可积；支配给左边的一致可积性。结合有限记录的几乎处处稳定和非负耗散的单调收敛，得到精确账户
\[
\boxed{\begin{aligned}
E_{P_U}[1_A\xi^{1+a}]={}&
E_P[L_\nu R_\nu^a]+(1-a)\mathcal H_{\rm all}(R^a)\\
&+E_P\sum_{k<\nu}L_kR_k^a A_{a,k}.
\end{aligned}}
\]
取原 \(a=p-1\)，得到
\[
\mathcal H_E(Q^{p-1})
\le\frac{E_{P_U}[1_A\xi^p]}{2-p}
\le\frac{B_p^p}{2-p},
\qquad
E_P[L_\nu1_C]\le
\Lambda^{-(p-1)}E_{P_U}[1_A\xi^p].
\]
后一个界控制共同保留的越界权重，不能替换原
\(n_A=E[1_{A\cap C}R_\nu]\)。分数次界是统一有限预算；直接乘上原前缀上界只给
\(\mathcal H_E(Q)\le\Lambda^{2-p}B_p^p/(2-p)\)，未给消失上界。

## 7. 线性势揭示尚未支付的项

令 \(\lambda_k=L_k-L_{k+1}\)、\(\Delta\kappa_k=\kappa_k-\kappa_{k+1}\ge0\)。在原回答核中，FP 还得到精确的有限期望账户
\[
\mathcal H_E(Q)=\mathcal P_E+\mathcal E_E^\downarrow+\mathcal K_E,
\]
其中
\[
\begin{aligned}
\mathcal P_E&=E\sum_{k<\nu}1_{E_k}
(L_kQ_k-L_{k+1}Q_{k+1}),\\
\mathcal E_E^\downarrow&=E\sum_k h_k(R_k-R_{k+1})\ge0,\\
\mathcal K_E&=E\sum_{k<\nu}1_{E_k}L_{k+1}\Delta\kappa_k
\le B_p\ell_R^r.
\end{aligned}
\]
实际损失非零时 \(R_{k+1}<R_k\)，所以第二项非负；其条件均值为
\(1_{\{k<\nu\}}1_{E_k}L_kR_k\mathbb E_k(1-u_k)_+^2\)。

有符号交换之前，已先证明整个配对势增量的**期望**绝对变差有限：
\[
E\sum_{k<\nu}|\Delta(L_kQ_k)|
\le3\Lambda\mathfrak D_A({\rm all})
+E[1_A\xi(1-\kappa_\tau)].
\]
这不是逐路径的上界。无掩码时只有配对差望远镜；有掩码时保留选定增量。没有分别减去两个可能缺乏统一二阶控制的端点均值。向下跳平方和选定有符号势仍未支付为小量。

## 8. 下一步的原均值与当前缺口

上述有界响应的精确原形式为
\[
\boxed{
E_\mu\sum_{x,y}\frac{w_xw_yG_0(x,y)}V
\sum_{k<\nu}1_{E_{R,k}}(L_k-L_{k+1})
\frac{C_{H_k}(S_k;X)}
{G_0(x,y)s_k+C_{H_k}(S_k;X)}
},
\]
其中 \(C_H(S;X)=g_H(S\triangle X)-g_H(S)g_H(X)\ge0\)。分母为正，保留全部原源因子、四个原标记、实际回答损失、停止标志和目标相关选择。

现在原保留质量已能给这个均值正下界；**缺少的是在同一原族中使这个确切均值趋于零的上界。** P43 的 \(s_k^2\) 矩界不能直接除去 \(s_k^2\)。本批的分数次有限预算以及线性势账户也尚未完成支付。若以后建立同一族中的消失上界，便会与本批正下界矛盾；本批不把这句条件推论升级为全局 O3 等价约化。

继续从这个实际均值的原电流事件表达与费用比较推进，并保留已有的实际正捕获接口。没有新增条件前缀菜单或第三条路线。唯一挑战路线仍是固定 \(L\)、不改变参考法则的原平面 fine-count KL，含实际 overflow 和原极限顺序；本批没有新挑战路线结果。

其他 unit 的地位平等。本批额外完整读取 peer 3.3.3 的 B118 接续报告 81 LF，范围是只读导航；报告中的双目标源链、固定目标 IIC、局部观察核及原始来源边界并未凭报告被采用为新证明。后续远端树比较只核对内容保留，不扩大任何证明阅读范围。

## 9. 验证与出版

结构检查已通过：1,376个canonical文件、134条当前记录、277个claims、66个sources；910个当前依赖路径、905个blob pins、3,287个Markdown本地链接、13个负控制，以及10组／46个恢复成员通过。它核对声明结构、链接、pins与恢复字节，不认证解析证明或依赖声明完整性。

首次检查发现审稿沿用了18个临时绝对路径链接。已保留全部冻结审稿原文及身份，在canonical导航版中逐项映射到现有文件，并公开完整映射与说明；没有放宽检查器或更改数学内容。随后完整结构检查通过。

### 已发生的内容提交与完整回读

内容提交 [87b9f2b4d2462835f063ddc82849601c3d734563](https://github.com/TheorySwampland/ising-model/commit/87b9f2b4d2462835f063ddc82849601c3d734563) 已于 2026-10-09T10:14:57Z 使用最新实际parent 727932be17a4a5d79c430e9069c78126ead91eb1、expected-head及force:false成功更新远端main；tree为 6ccb7c791532c3e219f8fb18735797917958950b。随后于 2026-10-09 10:16:18 UTC 完成不可变回读。

14个变更文件的全部正文与blob均精确匹配；新增9个，零删除、零范围外变化。完整父子tree的SHA／type／mode逐项核对，差异精确限于本unit及必要祖先tree。内容parent保留P43回执之后其他unit的242项叶变化。新own subtree为 cbfa6e3d50d3b827521f197e2710902d6ca63e5f，1,376个canonical文件相对该提交重打包差异为零。

冻结独立原审稿和四件作者稿仍按原字节保存；canonical审稿导航版仅作已明示的18个链接目的地映射，并完整存档原审稿。完整审阅采用的是本批明确范围，不等于原始问题闭合。

当前回执只记录已经发生的内容发布和核验，自身承载提交与后续回读在实际发生后另记，不预填未来hash。见[机器回执](ns-bounded-response-and-common-potential-2026-10-09.json)。原始O1–O5全部开放。

