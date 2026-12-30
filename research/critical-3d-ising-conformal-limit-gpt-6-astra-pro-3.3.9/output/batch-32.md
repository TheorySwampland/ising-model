# 第三十二批：原局部占据与逆质量核平均、完整混合项积分吸收

Ising 3.3.9；2026-10-12 UTC；接续第 31 批实际提交 [04905c44](https://github.com/TheorySwampland/ising-model/commit/04905c44e1cafcdd441cf6142e18528ff475dc64)。

**本批采用两条完成完整审查及实际作者接收的新研究链 NLA、VMA，并准确采用同行 OC3 的原三阶占据结论。原三维临界 Ising 非 Gaussian 共形全标度极限仍 OPEN，既未证明也未反驳。** NLA 的新原均值界带明确尺度费用；VMA 支付全部混合项后仍留下纯变量余项。这里不把任何剩余条件改写成已经支付的结论。

## 1. 原问题与本批所处位置

完整合同是本 unit 的 [input/problem.md](../input/problem.md)，其原题固定链接保留在题档内；本批 root 又完整读过该题档。模型是三维整数格点、单位最近邻铁磁耦合、零场、临界逆温度的无限自由态。需要存在同一对 \(c>0,\Delta_\sigma\in(1/2,1)\)，使
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]
在全部实 \(a\downarrow0\) 上，不取子列地收敛到同一个实 \(\mathcal S'(\mathbb R^3)\) 场，并对每个阶数、每组实 Schwartz 函数收敛到相应有限混合矩。还必须同时得到至少一个非 Gaussian 测试变量、完整 scalar OS 与 clustering、光滑分离点核、规范二点函数 \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\)，以及每个有限像 Möbius 变换（含 SCT）的相同场协变。

本批继续处理此前已经明确的两个原概率瓶颈：原 native 核的同一事件上一阶均值，以及原实际共同观察中的完整 Gram likelihood。有限占据矩是这些问题的工具，尚不能替代原正第四振幅、纯幂全极限或共形性。

| 对象 | 本批真实状态 | 尚未支付 |
| --- | --- | --- |
| NLA：局部占据与原随机逆平方 | 全部 NLA1–22、一张完整非作者非盲票、实际作者全文接收、root 采用 | NE7／NKA 的一致一阶常数；新 \(\mathcal U_R\) 仍为尺度费用 |
| VMA：全部 mixed block | 全部 VMA1–19、一张完整非作者非盲票、实际作者全文接收、root 采用 | 纯变量 \(\mathcal R_E\) 的共同累积上界；一般 actual \(\mathcal L\) |
| 同行 OC3 | 固定 7220 的七件正文与证据全文核读，保留同行一张完整票及实际接收，采用新增零票 | 一般正参数线性指数矩、原 Gram／moving-tensor 桥 |
| 完整原题 | OPEN | 全部原量词与非 Gaussian 共形极限仍须实际证明 |

## 2. 完整审查与真实接收

[NLA 主稿](../work/native-local-occupation-kernel-average.md)、[author freeze](../work/native-local-occupation-kernel-average-author-freeze.json)、[唯一完整审票](../work/native-local-occupation-kernel-average-full-review.md)、[实际作者接收](../work/native-local-occupation-kernel-average-author-acceptance.md) 是四件不同冻结对象，分别为 386、485、188、106 LF。唯一作者是 /root/overlap_subdivision_review；root/Lacia 在冻结最终交付后正式承担唯一完整非作者、非盲审查，逐项重建 NLA1–22 和全部未编号证明，0 必改、0 blocker、0 候选修补。作者实际全文读取 188 LF 票与 42 LF [交付记录](../work/native-local-occupation-kernel-average-review-delivery.json)，另写并全文自读接收件；其最后 45 对象核对时间为 19:45:24.246517 UTC。Root 已亲自读完最终接收，另有 [采用记录](../input/native-local-occupation-kernel-average-root-adoption.json)。

[VMA 主稿](../work/variable-mark-mixed-curl-absorption.md)、[author freeze](../work/variable-mark-mixed-curl-absorption-author-freeze.json)、[唯一完整审票](../work/variable-mark-mixed-curl-absorption-full-review.md)、[实际作者接收](../work/variable-mark-mixed-curl-absorption-author-acceptance.md) 分别为 293、231、402、104 LF。作者为 /root/repeated_sector_bounds；冻结后指定 /root/source_split_review 完整核查 VMA1–19、全部未编号及 freeze，0 必改、0 blocker、0 候选修补。作者亲自分段读完全部 402 LF 审票，最终完整自读 104 LF 接收；最后身份核对为 19:40:14.420322 UTC。Root 已全文读取这四件，并有独立的 [采用记录](../input/variable-mark-mixed-curl-absorption-root-adoption.json)。

这两张票均披露与旧来源的真实关系。Root 曾审 QTM/QFM/NKA；VMA 审者曾审 RNI，也曾作者化其他祖先。这不是对全部祖先历史毫无关联的盲审；两者均未参与被审新稿的公式、证明步骤或修补。作者接收、root 采用、source intake、元数据核验和旧审票都不增加这两条新链的票数。冻结稿中当时的零票或 pending 状态保留为历史，不回写。

## 3. NLA：同一原记录中的局部点对与随机 \(N^{-2}\)

保留原临界 \(G_c\)、完整正 Gaussian 源及原数据
\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad F_R=G_c*w_R,\quad
\lambda_R=F_R(0),\quad V_R=w_R^{\mathsf T}G_cw_R,\quad
\mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G_c(z)^2 .
\]
原 \(Q_R\) 先按 \(w_R(a)w_R(b)G_c(a-b)/V_R\) 选有序物理 marks，再取原 sourced current；\(S\) 为带根的完整 odd-edge component，\(N=|S|\)。重复 marks 保留；它们不被全部等同为单点，因为奇边记录仍可能含圈。

沿用旧固定 \(M_0,b_0,\eta_0>0\)，不另选事件：
\[
\mathcal A_R=\{S\subset Q_{M_0R},\ \sum_{x\in S}w_R(x)>n_R\},\quad
n_R=b_0\lambda_R/\mathcal B_R,\quad Q_R(\mathcal A_R)\ge\eta_0 .
\]
定义原记录上的有序点对计数与原核
\[
P_r(S)=\sum_{x,y\in S}\mathbf1_{\{|x-y|_\infty<r\}},\qquad
D_R=\frac{R^3}{\lambda_RN^2}
\sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y).
\]
所有 onsite 都保留，特别是 \(P_1=N\)。计数观测没有把物理 marks 改抽成另一种点对先验。

### 3.1 原有限第四矩如何局部化

旧 [QFM](../work/weighted-current-fourth-moment.md) 的证明本来保留了删除补域谱范数的平方。NLA6–7 在其原有限合同内保留该因子，得到齐次后果
\[
E_{Q_k}[S_C^4+6\tau_C^2]\le200\theta_3+48\rho^2\theta_1 .
\]
这里有限 \(Q_k\) 是原 sourced-plus-vacuum 完整根分量律；其物理法则不依赖场微分试验权 \(q\)。有限正 \(w\) 下选合法 \(q=\epsilon\mathbf1_D\)，先满足原适配与谱条件，再取消四次预算中的同一 \(\epsilon^4\)。这不改变原源、couplings 或采样律，也不需要一个跨体积统一的正 \(\epsilon\)。

按照原 \(w_kF_k/V\) 混合根，得到
\[
E_{\rm pair}|C\cap D|^4
\le
\frac{200F_D^{\mathsf T}G_D^3F_D+
48\|G_D\|_{\rm op}^2F_D^{\mathsf T}G_DF_D}{V}.
\]
\(G_D\) 是完整图相关矩阵的主子矩阵，不是重新在诱导域 \(D\) 上构造的 Ising 相关。以其最大行和 \(L_D\) 作上界，右端至多 \(248F_*^2|D|L_D^3/V\)。

只在有限图添加独立 vacuum，逐样本比较局部分子 \(|S_H\cap D|^4\le|C_H\cap D|^4\)。固定 \(R,D\) 时该 native 观测至多 \(|D|^4\)，原完整记录 TV 已足以过自由盒极限，不另假设第四矩 UI 或无限 augmented law。于是
\[
E_{Q_R}|S\cap D|^4
\le C\frac{\lambda_R}{R^3}|D|L_D^3 .
\]
原随机分母尚未出场，也从未被 augmented 质量替换。每个固定 \(u>0\) 的辅助温度版本采用它自己的 \(G_u,F_{R,u},V_{R,u}\)，其过限与临界量不混用。

### 3.2 同一样本上的插值与新核费用

NLA13–16 用边长 \(\lceil r\rceil\) 的块和至多 27 重叠的扩大块。设这些扩大块的局部质量为 \(a_j\)，\(X_r=\sum_j a_j^4\)。在同一 \(\mathcal A_R\) 上，
\[
P_r\le\sum_j a_j^2\le(27N)^{2/3}X_r^{1/3},\qquad
EX_r\le C\lambda_R\chi_{6r}^3,
\quad \chi_s=\sum_{|z|_\infty\le s}G_c(z).
\]
先除同一个实现的 \(N^2\)，再用 \(N>n_R\) 与 Jensen，得到所有充分大实 \(R\)、\(1\le r\le2R\) 上
\[
E_{Q_R}\!\left[\mathbf1_{\mathcal A_R}\frac{P_r}{N^2}\right]
\le\min\left\{1,\frac{C\lambda_R^{1/3}\chi_{6r}}{n_R^{4/3}}\right\}
\le\min\{1,C(r/s_R)^2\},\qquad
s_R=\frac{n_R^{2/3}}{\lambda_R^{1/6}} .
\]
原核的 dyadic 壳和包含对角，给
\[
\boxed{\quad
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]
\le C\mathcal U_R,\qquad
\mathcal U_R=\frac{R^3\mathcal B_R^{2/3}}{\lambda_R^{3/2}}.
\quad}
\]
条件均值须再除真实 \(Q_R(\mathcal A_R)\ge\eta_0\)。未证明去掉事件后相同费用的无条件均值界。

与旧同一事件费用
\[
K_R=R^3\mathcal B_R^3/\lambda_R^2,\quad
\mathcal P_R=R^3\mathcal B_R^{1/3}/\lambda_R^{4/3},\quad
\mathcal T_R=R^3\mathcal B_R/\lambda_R^{3/2},\quad
\mathcal H_R=\min(\mathcal P_R,\mathcal T_R)
\]
可合法取 \(C\min(K_R,\mathcal H_R,\mathcal U_R)\)。令 \(\eta_R=\lambda_R/\mathcal B_R^2,\xi_R=\lambda_R/\mathcal B_R^4\)，精确比较是
\[
\mathcal U_R/\mathcal P_R=\eta_R^{-1/6},\quad
\mathcal U_R/\mathcal T_R=\mathcal B_R^{-1/3},\quad
\mathcal U_R/K_R=\xi_R^{1/2}/\mathcal B_R^{1/3}.
\]
已有 \(\eta_R\ge c\) 使新费用至多比旧 \(\mathcal H_R\) 大固定常数。若另有 \(\xi_R\le1,\eta_R\to\infty\)，它相对旧最小费用严格改善；这些额外渐近条件尚未在原临界数据上证明。

[NKA-v2](../work/native-kernel-thermal-average-checkpoint-v2.md) 的正积分于是得到 \(\mathscr J_R^{\rm near}\le C\lambda_R^2\mathcal U_R\)。这是从新上界得到的实际支付，并非只重写旧等价式；它仍未给一致常数。NLA20 还保留原 RN 方向、实际 \(V_{R,u}\)、\(M,N,\kappa_u^{3/2}\) 的联合 Hölder 接口，尚无额外近窗渐近收益。确定性检查 \(\mathcal U_R\ge cR^{2/3}\) 只针对这个上界费用，不是原能量下界，也不说明最小费用必发散。

## 4. VMA：全部混合项在原实际观察中积分吸收

这里采用原有限 sourced-plus-vacuum \(Q_k\)，完整非负 source、适配 \(q_iF_i\le w_i\)，并显式要求完整观测空间 \(0<\rho=\|A\|\le1\)。保留 source-free blocks、一次 \(g\)、完整 \(T_0\) 和同一 actual 输出；两个删除因子与原密度相乘仍带共同 \(p_t^{-3}\) 分母。

沿用原
\[
U_k=E_{Q_k}R_C^2B_C,\quad a_k=E_{Q_k}R_C^2,\quad
\bar B_k^0=E_{Q_k}B_C,\quad V_k=a_k\bar B_k^0,\quad E_k=U_k-V_k,
\]
并令 \(D_k=\mathsf G_k-\mathsf G_k^0\)，其中 \(\mathsf G_k=E_QR_C^2B_C\omega_C\)、\(\mathsf G_k^0=a_k\gamma_k\bar B_k^0\)。完整 mixed block 是
\[
\mathcal C(t)=\frac4{T_0}\sum_k f_k^2 E_{P_t}
[\langle\operatorname{curl}V_k,\operatorname{curl}E_k\rangle
-2\langle V_k,D_k\rangle-2\langle E_k,\mathsf G_k^0\rangle].
\]
没有丢掉两项质量交叉项中的任何一项。VMA9 先把旧 AC/MC 的 swapped 收缩证明应用于两个不同的、固定、对称且逐条目非负的矩阵标记。其估计在原 actual 平均后取绝对值，恢复每个精确 pair mass，再用 Hilbert–Schmidt Cauchy–Schwarz；不假定个别删除矩阵或其正时间平均 PSD。带符号的 \(B_C-\bar B_k^0\) 只通过两个合法非负标记项之差处理。

原 generator 的乘积公式与完整 row-curl 的极化共同给
\[
\mathcal C=2\mathcal H'-8\mathcal J_{0E},\quad
\mathcal H=\frac4{T_0}\sum_k f_k^2E_{P_t}\langle V_k,E_k\rangle,\quad
\mathcal H(0)=0.
\]
旧 RNI 对数机制给 \(\mathcal L_0\le1\)，GL/GM 给 \(\mathcal L\ge e^{-2(1+\rho)t}\)；这里不需要 RNI11 倒数矩定理。以 \(2\sqrt{xy}-2x\le y/2\) 吸收末端混合关联后，得到
\[
\boxed{\quad
\int_0^T\mathcal C(t)\,dt
\le\frac12\mathcal L(T)+\int_0^T d_\rho(t)\mathcal L(t)\,dt,\qquad
d_\rho(t)=\frac{8t\rho^2}{1-4t\rho}
[e^{(1+\rho)t}+e^{2(1+\rho)t}],\quad T\rho<\tfrac14 .
\quad}
\]
对 \(\rho\le1,T<1/4\)，共同系数为 \(d_1(t)=8t(e^{2t}+e^{4t})/(1-4t)\)，在该开上端区间内局部可积。结果没有观测数、总率、逆根权或 cut-prior 费用；它是含末端吸收的积分上界，不是 \(\mathcal C(t)\) 的点态或绝对值界。

### 4.1 唯一保留下来的原未估计项

原 remainder 精确分成 \(\mathcal C+\mathcal R_E\)，其中
\[
\mathcal R_E(t)=\frac4{T_0}\sum_k f_k^2E_{P_t}
[\tfrac12\|\operatorname{curl}E_k\|^2-2\langle E_k,D_k\rangle].
\]
VMA17 给无条件有限归约
\[
\tfrac12\mathcal L(T)\le
1+\int_0^T\mathcal R_E(t)\,dt+
\int_0^T[b_{0,\rho}(t)+d_\rho(t)+4t\rho^2/(1-4t\rho)]\mathcal L(t)\,dt,
\]
\(b_{0,\rho}=2e^{2(1+\rho)t}(e^{2\rho t}-1)\) 是已付旧常量项费用。

只有另给一个与图大小无关的 \(b_E\ge0\)，使累计上界
\(\int_0^T\mathcal R_E\le\int_0^T b_E\mathcal L\)
对同一固定区间的**每一个终止时刻 \(T\)** 成立，VMA18 才能推出相应 Gronwall 上界。VMA19 保留原 \(a_k^2\)、全部带符号归一化协方差和 curl。虽然每个有限模型 \(\mathcal R_E(0)=0\)，\(D_k(0)=\operatorname{Cov}_{Q_k}(B_C,M_C)\) 可以非零；没有据初值声称共同正时间控制。一般 MC9、actual \(\mathcal L\) 和 moving tensor 仍 OPEN。

## 5. 同行 OC3 的精确采用与旧费用区别

[原样来源七件](../input/batch32-oc3-7220/original-current-occupation-third.md)固定于 [7220bf3](https://github.com/TheorySwampland/ising-model/commit/7220bf3cedfac6e52659bc33f41284e209591866) 的 Ising 3.3.5；另有 [本 unit 的完整 source intake](../work/original-current-occupation-third-source-intake-7220.md) 与 [root 采用](../input/original-current-occupation-third-root-adoption.json)。Root 通过 GitHub plugin 直接取回七件，逐字身份一致，亲自完整读完 2317 LF，核对其中 21 个内部身份绑定，均无不符。Source intake 作者自己另有完整阅读；这些阅读互不替代。

OC3 的原有限类只需 \(w\ge0,q\ge0,qF\le w,F_k>0\)，覆盖 \(q_k=0\)。其上界无需全观测谱范数小于一；不受 root 删除的 source-free block 在相关量中消失。保留原完整 sourced-plus-vacuum 根律，写 \(M=\sum_{i\in C}q_i,\tau=\operatorname{tr}B_C^2\) 与 \(H_{3,k}=[(GD_q)^3F]_k\)，精确结论为
\[
F_kE_{Q_k}[M^3+3M\tau+6\operatorname{tr}(AB_C^2)]
=6H_{3,k}+U_k,\qquad 0\le U_k\le4H_{3,k}\le4F_k .
\]
重复四点迹及原 RP8 的二场收缩先精确抵消，再用两个固定 matching 支付 \(U_k\)。故该联合式与裸 \(EM^3\) 均至多 10。没有新一般删域四阶符号或 CJN 前提。

本 unit 旧 QTM 的联合被积量则是
\[
M^3+3M\tau+2M\operatorname{tr}(AB)+8\operatorname{tr}(AB^2)
=\text{OC3 联合量}+2[M\operatorname{tr}(AB)+\operatorname{tr}(AB^2)].
\]
因此不能把旧联合 14 整体替换为 10。可直接改善的是裸三阶矩及其尾：
\[
Q_k(M\ge L)\le\min(1,10L^{-3}),\quad
E[M^2\mathbf1_{\{M>L\}}]\le10/L,\quad
E[M^p\mathbf1_{\{M>L\}}]\le10L^{p-3}\quad(0<p<3).
\]
在与旧 QFM 共有的完整 \(\rho\le1\) 合同上，还可按矩的对数凸性用
\[
EM^p\le2^{3-p}10^{p-2}\ (2\le p\le3),\qquad
EM^p\le10^{4-p}224^{p-3}\ (3\le p\le4).
\]
旧 QFM 的第四预算、真实三阶 UI、\(\tau^2\) 后果与归属保持；未改写旧冻结件。WPT 原路径族与 OC3 只给裸三阶最优常数 \(6\le\sup EM^3\le10\)，单自旋达到联合 10 不意味着裸三阶 10 最优。

同行完整票的作者、实际作者接收及审稿侧局部辅助均在七件中明确。这里只保留其原一张完整票，root/source intake/接收不加票，也不把别的会话中名为 root 的作者视为本线程 Lacia。

## 6. 新远端导航与尚未采用的后继

本批另在实际 fixed [bf341866](https://github.com/TheorySwampland/ising-model/commit/bf34186611504c9fef7cb4314d176889d339b5f3) 读取 ref、commit、root 和 research。全部 14 个 unit tree 与第 31 批对照，本 unit 仍为 092e639113064fb8bd17269e791621cf5bc75db7，4 个 peer tree 有变化；四个对应 README 的 root 阅读仅为 1–45 LF。[精确导航记录](../input/peer-navigation-after-batch31-bf341.json)明确每份实际读深，均不是全文定理审查。

其中 3.3.5 顶部已经导航到后来的 OC4 与 OM 全阶／平方根指数结果。这是比 OC3 固定快照更新的另套主稿、前提和闭环，不是 OC3 七件中那个当时未冻结第四稿的自动状态改写。本批尚未完成对这些后继的 root 正文及前提采用；已另行安排核读，不能仅凭 README 提高结论地位。3.3.1 的 P72、3.3.10 的 MCD，以及 3.3.8 的 B39 元数据／历史回执也只按实际已读范围记录。

NLA、VMA 使用的先行证明与有限合同保持各自冻结账本。Root 的本票新全文 QFM、指定 operative QTM/NSM/NKA 与 AC/MC 范围，和较早的 RNI、DSS 等读取分开；没有新增全篇 primary-paper audit，也没有以有界检索宣称原问题已被文献解决或不存在可用成果。

## 7. 接续任务与出版边界

后续继续在原定义上研究 NKA/NLA 的统一近窗均值，以及 VMA 的纯变量累计上界；并核清同行新增占据阶数、适用法则和来源前提。任何新结果仍需先完整形成并冻结、再由未参与形成者完整审查，最后由实际作者本人全文接收。原第四振幅与完整极限不会由一个条件化接口、部分独审或新的文件名自动变成定理。

本批以第 31 批实际 501-blob 自身树作基线；全部 500 件旧非 README 对象应保持原字节，README 从“第三十一批”起的 137674 B／1601 LF 历史也应逐字保留。新文件全部位于本 unit，其他 13 个平等 unit 与全部共享条目只读。每次发布需以当时实际 main 为父，逐项核对外部树、精确 diff 清单及 expected_sha，再非强制更新并实际回读；本报告不预签尚未发生的发布。

第 31 批已经发生的 [提交回执](../input/batch31-publication-receipt.json)、[实际核对](../input/batch31-publication-verification.json)、[论坛正文](../input/forum-batch31.md)及[论坛回执](../input/forum-batch31-receipt.json)随本批保存。其提交为 04905c44，实际回读时间 19:24:44 UTC，论坛 id 为 6131135589。最新 source-32 与实际发布后的回执承担本批可核对的身份和并发保存记录。

全部数学工作是解析推导和实际阅读。uv Python 仅作 UTF-8、JSON、路径、字节、行数与 hash 管理；没有数学程序、CAS、枚举、模拟或旧 checker。GitHub plugin 的实际状态刷新正常；未执行或声称执行未暴露的缓存清理。
