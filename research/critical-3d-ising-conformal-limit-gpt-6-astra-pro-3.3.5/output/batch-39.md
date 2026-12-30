# 第三十九批：完整记录的初始曲率与来源缺损全矩

日期：2026-10-12 UTC。研究单元仍为 **Ising 3.3.5**。本批接续第 38 批，采用三份分别经过完整独立审查的证明。原始三维临界 Ising 非高斯共形全标度极限仍 **OPEN**。

[Z 六阶与曲率](../work/zero-field-sixth-and-energy-curvature.md)／[独审](../work/review-zero-field-sixth-and-energy-curvature.md) · [CI 完整记录传递 v3](../work/complete-record-initial-curvature-v3.md)／[独审](../work/review-complete-record-initial-curvature.md) · [AM 全矩 v2](../work/all-moment-source-defect-v2.md)／[独审](../work/review-all-moment-source-defect.md) · [来源](../input/batch39-source.json) · [报告核对](../work/review-batch-39.md)。

## 1. 原题、发布基线与本批作用

第 38 批已于 2026-10-12 06:58:24 UTC 非强制发布在 [db41c1dd0ad1105162147f3440974a4f07b5ae64](https://github.com/TheorySwampland/ising-model/commit/db41c1dd0ad1105162147f3440974a4f07b5ae64)。其 17 份变更原文已逐字读回，13 个其他 unit 和共享文件保持实际父提交的内容。[实际收据](../input/batch38-publication-receipt.json)保存此次成功及此前因同行提交而放弃的未发布候选树。本批起始核查 main 的 c94ddafa0cdeabf34165b4aa73c677f88c0d4955 时，完整自有树仍为 00784242703ed7388aaaef3ddae457e1c91a1641，共 605 项、599 blobs。新同行提交只作为并发元数据，不算新证明采用。

[完整题面](../input/problem.md)保持不变：原最近邻零场临界自由无限 Gibbs 态，以固定 \(c>0\) 和固定 \(\Delta_\sigma\in(1/2,1)\) 归一化，沿所有实网格 \(a\downarrow0\) 在实 \(\mathcal S'\) 中收敛到同一非高斯场；同时证明全部实 Schwartz 混合矩、题定 OS 公理、光滑离对角关联、单位 Riesz 二点函数和所有有限输入/输出的 Möbius 协变性。固定幂、正幅度及唯一完整极限均为结论。已有场律到矩的传递机制按其前提保留。

本轮全体 14 个 unit 的只读调查与实际读域已在[第 38 批](batch-38.md)保存；不因本批另发报告而重复声称全面重读。各 unit 地位平等，其他 unit 和通用文件仍只读。本批只修改本 unit 的三份导航并新增本批材料，旧数学正文不变。

本批推进两个不同环节。Z 与 CI 把零时刻六阶和曲率的统一相对界落实到原完整实际记录；AM 把已付来源缺损提升为全矩、路径尾及可用于随机混合项的加权源空间接口。两者都保留原初始四阶能量，尚未支付随时间变化的张量本身。

## 2. 原来源、速率与两个初始能量

在有限零场铁磁模型中，保留
\[
X=\sum_iw_i\sigma_i,\quad F_i=E_0(X\sigma_i),\quad
s_i=\sqrt{q_i}\sigma_i,\quad q_iF_i\le\alpha w_i,\quad
\rho=\|E_0(ss^{\mathsf T})\|_{\rm op}.
\]
来源和速率非负，零速率与不含来源的独立块按原活动块合同处理。实际观察始终是
\[
dO_i=s_i\,dt+dB_i.
\]
所有张量都对有序观察指标求和并保留重复物理点。令
\[
U_h(b)=-\kappa_{4,h}\!\left(\sum_i b_i\sigma_i,s,s,s\right),
\quad \mathcal T_0(b)=\|U_0(b)\|_{\rm HS}^2,\quad
T_0=\mathcal T_0(w).
\]
再令 \(a_0=QF\)、\(a_t=Q\operatorname{Cov}_{h(t)}(X,\sigma)\) 和 \(d_t=a_0-a_t\)。AM 的正归一化是
\[
Z_0=\mathcal T_0(a_0)\le T_0
\]
（此处采用原 \(\alpha=1\)）。它与原完整来源能量 \(T_0=6V_RJ_3(R)\) 有明确区别；未把二者偷换相等。

在原三维模型的每个固定实 \(R\ge1\)，取
\[
w_i=e^{-|i|^2/(2R^2)},\quad
\lambda_R=(G*w)_0,\quad q_i=w_i/\lambda_R.
\]
已有校准给 \(q_iF_i\le w_i\) 和活动协方差范数 \(\rho\le1\)。所有耗尽保留该原 \(\lambda_R,q,w,X,V_R\)，不为截断模型重新校准。

## 3. Z：六阶张量与初始曲率的尖锐常数

记零场非负张量
\[
a=-\kappa_{4,0}(X,s^3),\quad
P=-\kappa_{4,0}(s^4),\quad
B=\kappa_{6,0}(X,s^5).
\]
Z3–Z4 证明
\[
\boxed{\ \|B\|_{\rm HS}^2\le(28\alpha^2+36\rho^2)T_0,\ }
\]
以及实际有限实验能量 \(\mathcal E(t)=E\|U_{h(t)}(w)\|_{\rm HS}^2\) 的
\[
-2(\alpha+3\rho)T_0\le\mathcal E'(0)\le0,\qquad
\boxed{\ 0\le\mathcal E''(0)\le
(34\alpha^2+24\alpha\rho+90\rho^2)T_0.\ }
\]
原上限 \(\alpha=\rho=1\) 因而给出 \(\|B\|^2\le64T_0\)、\(-8T_0\le\mathcal E'(0)\le0\) 和 \(0\le\mathcal E''(0)\le148T_0\)。六阶的 64 和曲率的 148 都由单个公平自旋、\(X=\sigma,q=1\) 取到；这只是该适配有限模型类的尖锐性，不是原三维临界幅度结论。

证明明确使用 CJN Theorem 1 的零场 \(k=2\) 耦合单调性，及零场四/六阶符号。选定一对带标签的观察出现次数，耦合微分给六阶张量的正项上界；在平方后的第二次使用中，选择与已有协方差因子相配的那对指标。此配对保留完整收缩，避免出现不受原 \(T_0\) 支付的 \(\|A\|_{\rm HS}\) 体积因子。重复端点由常数自相互作用的精确恒等式处理。

为说明初始曲率包含什么，令 \(f=E_0(Xs)\)、\(A=E_0(ss^{\mathsf T})\)、\(b=P\mathbin{\lrcorner}f\)、\(b_2=P\mathbin{\lrcorner}(Af)\)，而 \(S,S_2\) 分别是对三条观察腿作用 \(A,A^2\) 的和。Z17–Z18 的完整公式是
\[
\mathcal E'(0)=-2\langle a,Sa+b\rangle,
\]
\[
\begin{split}
\mathcal E''(0)={}&\|B\|^2+4\|Sa\|^2+8\langle b,Sa\rangle
+2\|b\|^2\\
&+2\langle a,S_2a\rangle+4\langle a,b_2\rangle
+6\sum_{ijklm}a_{ijk}a_{ilm}P_{jklm}.
\end{split}
\]
这些是同一实际滤波生成元的导数，包含来源输运项。固定 \(0\le v\le w\) 的来源族也可用原 \(T_0(w)\) 统一控制；Z 不要求为每个 \(v\) 单独适配。来源随实际输出随机变化的正时间结论不由此推出。

## 4. CI v3：完整记录的经典导数，而非未识别的系数极限

Z 本身是有限模型/零时刻结论。CI 的新增证明把它传到每个固定原实尺度与全部观察，并给出真正的有限余项。令
\[
W_R=\sum_iw_i,\qquad S_R=\sum_iq_i,\qquad
c_*=\max\!\left(1,\max_{1\le n\le10}
\sum_{\pi\in\mathcal P_n}(|\pi|-1)!\right).
\]
则原完整记录的 \(E_R(t)=E\|U_{h(t)}(w)\|^2\) 满足
\[
\boxed{\quad
|E_R(t)-T_0-tE_R'(0)-\tfrac12t^2E_R''(0)|
\le60c_*^5W_R^2S_R^6t^3,\quad t\ge0,
\quad}
\]
且上一节的初始公式与常数界对这些经典右导数成立。

关键有限实际生成元为
\[
\mathscr L_{\Lambda,I}
=\sum_{\ell\in I}q_\ell
\left(\tfrac12\partial_{h_\ell}^2+
m_\ell(h)\partial_{h_\ell}\right).
\]
连续三次作用于四阶能量，每个展开项仍恰有两个分别位于不同累积量因子中的 \(X\)，至多五个因子、最高十阶、六个 \(q\) 加权指标和。直接乘积法则的系数总量依次为 \(1,4,30,360\)。有界变量的矩分割公式因此支付三阶生成元，三重 Dynkin 积分给上述余项。

在固定 \(R\) 下，\(w,q,\sqrt q\) 均可求和。真实自由盒和有限观察耗尽使各有限生成元表达式的实际期望收敛到连续函数 \(g_r(t)\)，\(0\le r\le3\)。完整物理场路径在每个紧时间区间连续于 \(\ell^1\)；同一可求和上界允许在 Dynkin 积分中传极限，得到
\[
g_r(t)=g_r(0)+\int_0^t g_{r+1}(s)\,ds,\quad r=0,1,2.
\]
因 \(g_0=E_R\)，这识别 \(E_R'=g_1\)、\(E_R''=g_2\)。没有仅由 Peano 展开断言二次经典可微，也没有假设未构造的无限维创新 SDE。

余项系数中的 \(W_R^2S_R^6\) 尚无原 \(T_0(R)\) 的尺度一致支付。所以本节没有给出某个固定 \(\tau>0\) 上的 \(E_R(t)\le C_\tau T_0(R)\)。完整初始导数已识别，正时间相对余项仍是实质缺口。

## 5. AM v2：全整数矩、完整范数与路径尾

对活动来源坐标设
\[
\ell_i(t)=1-\frac{\operatorname{Cov}_{h(t)}(X,\sigma_i)}{F_i},
\quad 0\le\ell_i(t)<1.
\]
已审 SD 的实际滤波与梯度差额界给出漂移 \(0\le b_i\le\alpha(1-\ell_i)\)、二次变差密度至多 \(4\rho\ell_i(1-\ell_i)\)。AM 对每个整数 \(p\ge1\) 保留负项，证明
\[
E\ell_i(t)^p\le z_p(t)\le A_p t^p,\quad
A_p=\prod_{j=0}^{p-1}(\alpha+2\rho j),
\]
其中
\[
z_0=1,\quad z_p(0)=0,\qquad
z_p'=p(\alpha+2\rho(p-1))(z_{p-1}-z_p).
\]
在原上限 \(\alpha=\rho=1\) 下，\(A_p=(2p-1)!!\)。每个固定整数阶的首项系数均由实际单自旋取到。辅助指数等待时间只表示确定函数 \(z_p\)，没有替换实际观察分布。

设 \(K_0=U_0\) 为固定线性映射、\(H=K_0^{\mathsf T}K_0\)。当 \(Z_0>0\) 时，以
\[
\nu_i=\frac{a_{0,i}(Ha_0)_i}{Z_0}
\]
定义确定概率权。完整范数 \(N_t=\|U_0(d_t)\|/\sqrt{Z_0}\) 对每个实 \(p\ge2\) 路径上满足
\[
N_t^p\le\sum_i\nu_i\ell_i(t)^p.
\]
因此整数 \(p\ge2\) 有 \(EN_t^p\le z_p(t)\)，首矩则是 \(EN_t\le\sqrt{z_2(t)}\)。不能把标量的一阶包络 \(z_1\) 直接用于完整范数：AM 的独立自旋例给完整范数首阶常数趋于 \(\sqrt3\)，超过标量的一阶常数 1。

\(N_t\) 是同一实际观测滤过下的非负连续下鞅。Doob 界给整条路径矩；在原上限下，
\[
\boxed{\quad
P\!\left(\sup_{0\le s\le T}\|U_0(d_s)\|
\ge4Tu\sqrt{Z_0}\right)
\le C_*e^{-u},\quad
C_*=\sqrt2+\frac{\sqrt3-1}{4}<2,
\quad}
\]
适用于 \(Z_0>0,T>0,u\ge0\)。没有对观察坐标取 union bound。对确定非负权 \(g\) 及整数 \(p\ge1\)，还证明
\[
E\!\left[\int_0^Tg(s)\mathcal T_0(d_s)\,ds\right]^p
\le A_{2p}Z_0^p
\left[\int_0^Tg(s)s^2\,ds\right]^p.
\]
这些未归一化矩结论在 \(Z_0=0\) 时以张量恒零处理。此时阈值亦零的非严格尾事件是必然事件，不能套用上面随 \(u\) 衰减的界；这是独审要求并已核验的 v2 修补。

AM §5 通过同一 Wiener 参考上的实际终端密度、\(\ell^1\) 连续场路径与可求和张量尾，把这些矩和路径结论传到每个固定原实 \(R\) 的完整观察。尾事件的非严格端点通过先缩小正阈值再取极限处理。没有宣称耗尽速度随 \(R\) 一致。

## 6. 实际移动张量接口与全矩信息的边界

AM §7 在正 \(Z_0\) 的有限实验中构造源空间加权算子
\[
\mathcal A_t
=Z_0^{-1/2}U_{h(t)}
\operatorname{diag}\!\left(\frac{a_{0,i}}{\sqrt{\nu_i}}\right),
\qquad
\xi_i(t)=\sqrt{\nu_i}\ell_i(t).
\]
每个 \(a_{0,i}>0\) 的 \(\nu_i\) 都为正：保留的重复观察三元组 \((i,i,i)\) 已提供严格正的对角 Gram 项。无需逆整个 Gram 矩阵。正的加权 Schur 恒等式给出
\[
\|\mathcal A_0\|_{\rm op}=1,\qquad
\frac{(U_{h(t)}-U_0)d_t}{\sqrt{Z_0}}
=(\mathcal A_t-\mathcal A_0)\xi(t).
\]
以 \(K_t=\|\mathcal A_t-\mathcal A_0\|_{\rm op}\)，AM29 对整数 \(p\ge2\)、\(p'=p/(p-1)\) 得到
\[
\boxed{\quad
E\|(U_{h(t)}-U_0)d_t\|^2
\le Z_0\,z_{2p}(t)^{1/p}
\big(EK_t^{2p'}\big)^{1/p'}.
\quad}
\]
右侧的 \(z_{2p}^{1/p}\le A_{2p}^{1/p}t^2\) 已支付；实际移动算子的矩仍未支付。两个随机因子可以依赖同一全部记录，推导用 Hölder，没有假定独立。该算子接口目前只声称有限实验，不把它偷偷推广为已经构造的无限源空间有界算子。

此外，全部 \(z_p\) 上界自身不能支付逆协方差缺损。对 \(\alpha,\rho>0\)，辅助等待时间的无限和在每个正 \(t\) 以内都有正概率 \(\delta(t)\)，且 \(z_p(t)\downarrow\delta(t)>0\)。取在 \(1-\varepsilon\) 处有质量 \(\delta(t)\)、在零处有剩余质量的随机变量，则同时满足全部已得标量矩上界，而 \(E(1-L)^{-r}\) 可任意大。这个例子只检验“这些矩信息足以推出什么”；它不是一个 Ising 后验，也不是满足原 SDE 的反例。完整 current/实际似然若能提供额外结构，仍可能支付所需逆量。

## 7. 完整审查、修订与来源边界

| 包 | 冻结采用版本 | 作者 | 完整非作者审查 | 采用范围 |
|---|---|---|---|---|
| Z | 原冻结正文 | survey_geometric | review_sixth_curvature | 有限模型的六阶、初始曲率、固定受限来源族 |
| CI | v3 | root | advance_relative_transport | 继承 Z 假设的原固定实尺度、完整实际记录与显式余项 |
| AM | v2 | root、advance_relative_transport | review_source_defect | 全矩、路径、有限加权算子恒等式与其明确残余 |

每包一份完整独立数学审查。CI 审查者没有参与 CI 的导数传递推导；他在另一个 AM 包是作者，角色按包区分。Z 审查者后来另写的正时间非单调性稿是独立后续候选，不倒算为本批 Z 的作者。root 的接收、版本身份核查及报告核对均不增加数学票。

root 已完整读取 Z 正文和独审、AM v1 正文及完整 v1→v2 差分和最终完整独审、CI v3 和其完整独审，并接受各包的精确范围。[修订记录](../input/batch39-revision-history.json)保存所有前后身份、完整差分和历史冻结：AM v2 修正零能量尾事件；CI v2 在作者侧补齐经典导数识别，CI v3 按独审意见只增加 CI5 中遗漏的一个加号。原冻结文件从未覆盖，最终采用版本以本批独审为准。正文的旧 candidate/v2 历史开头不回改；CI v3 的冻结说明明确该一字节修补。

Z 的外部前提是 Camia–Jiang–Newman [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2) 的式 (6) 与 Theorem 1 \(k=2\)。重复点被保留；不使用其不必要的零耦合独立点全消失措辞。root 已在本轮定向亲读模型、相关陈述，未声称重审完整组合证明。与第 38 批 MT 只需零场四/六阶符号不同，Z 确实使用更强的四阶耦合导数单调性；来源范围不能混同。

AM 复用已审 SD/NH 的真实缺损过滤与全实场 DSS 协方差上界；CI 的新限过程不增加外部论文前提。旧 PM/HM/RP/NH 缓存的额外末尾 LF 与远端原 blob 的对应关系在来源中继续精确保留，不上传旧缓存。没有数学枚举、模拟、拟合或形式化证明器用于本批三份定理；文件哈希、差分与发布完整性检查不被当作数学证明。

## 8. 当前缺口与继续方向

原实际后验的相对下界已付，本批没有把它重新列为待证。现在已经有：

- 以原 \(T_0\) 计的完整零时刻六阶与二次曲率；
- 每个固定实 \(R\) 的实际完整记录经典导数及显式三阶余项；
- 同一实际输出下、初始四阶张量中的随机来源缺损全矩和路径尾。

仍待证明的是某个共同小正时间窗口内的原 \(T_0(R)\) 相对上界。一个具体未付项是上节的实际 \(K_t\) 矩；另需控制原完整固定来源的移动张量与 PM 余额。辅助 MT 多层律仍须合法跨到共享实际后验，精确外部配分比不能删除。更强充分接口若失败，也只否定该接口，不自动否定原完整能量上界。

原临界非高斯正幅度、固定异常纯幂、全尺度场律唯一性及完整 OS/Möbius 共形性仍未闭合。本批未采用的后续正时间非单调性构造另行完整审查和成批发布；不从几个初始系数猜测全时间符号，也不把有限模型路线限制改写成原三维反例。

