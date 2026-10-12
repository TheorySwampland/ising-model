# WPV 接续：整个原池响应与完整 colored-FK 方差

Ising 3.3.3，2026-10-12 UTC。原始三维临界 Ising 非高斯共形标度极限问题仍为 **OPEN**。

## 本批已接受的成果

本批完整接收 WPV 作者主文 393 LF、34 个编号公式、全部未编号证明与十组审查请求；main_frontier 给出一票完整非作者 **PASS within stated scope**，root 与 selected 两位共同作者均已实际接受，未解决异议、必改、阻塞与候选修补均为零。作者稿开头的零票和旧成果 pending 字段保留其真实形成时刻，不能用当前状态回写。

可从[完整主文](../work/whole-pool-response-and-colored-fk-variance.md)、[完整独审](../work/review-whole-pool-response-and-colored-fk-variance.md)和[原始冻结包索引](../input/whole-pool-response-and-original-colored-variance/index.md)逐式检查。Root 与 selected 是证明作者，均不贡献 WPV 独立票；旧成果按各自原假设、证明及来源使用，unit 身份不提供结论优先级。

## 1. 新的数学推进

原模型采用两个完整 ordered priors、原 integer currents、真实第二残源、原 ordinary completion 与原 pool \(E\)。实际完成密度 \(j\) 保留在原概率 \(P\) 下，满足已声明的 \(0\le j\le B\)，质量 \(m=E_Pj\)。令
\[
 Z=jW_E/\lambda,\qquad L_E=(E_PW_E^2/\lambda^2)^{1/2},
 \qquad \upsilon=\operatorname{Var}_{\mathcal B}\rho .
\]
\(\mathcal B\) 是完整原 colored-FK 基础概率，\(\rho=\sum_CW_C^2/V\)，\(\delta=(3V^2-\langle M_w^4\rangle)/(2V^2)\) 是原 Binder 缺陷。基础概率、带原源偏置的输出概率与 \(j\)-选择概率严格区分。

### 整个池的四符号恒等式

固定完整 pre-color 信息以及 \(q,\Omega\)，令 \(a_C=W_C\)、\(b_C=W_{C\cap E}\)。对独立分量符号的精确平均为
\[
 F=\Big(\sum_Cq_Ca_C^2\Big)\Big(\sum_Cq_Cb_C^2\Big)
   +\Big(\sum_Ca_Cb_C\Big)^2
   +\Big(\sum_Cq_Ca_Cb_C\Big)^2
   -2\sum_Ca_C^2b_C^2.
\]
三种配对将四指标全相等项数了三次，故必须减去两次。后三项等于
\(4\sum_{C<D:q_C=q_D}a_Ca_Db_Cb_D\)，但第一项可以为负。正文的三顶点路径原实验原子给出实际负号校准；该空记录原子的 answered density 为零，不能写成固定正质量选择反例。

写 \(d=\sum_Cq_Ca_C^2/V\)、\(a_\star=\sup_Ca_C^2/V\)，则
\[
 |F|\le VW_E^2(|d|+2a_\star),\qquad
 |\mathcal J|\le E_{\overline P}[Z(|d|+2a_\star)].
\]
这是 WPV 对完整池系数的新上界入口。仅有旧根响应下证书不足以推出此式，正文保留了实际 \(j\)、目标 marks 及完整 currents 的相关性。见主文 WPV7–9 与独审相应覆盖。

### 完整方差预算及对数加强

原完整场满足
\[
 s:=E_{\mathcal B}d^2=\upsilon+\delta,\qquad
 t:=E_{\mathcal B}\sum_Ca_C^4/V^2=\tfrac32\upsilon+\delta,
 \qquad s\le1,\quad s\le t\le\tfrac32s.
\]
其全部整数矩有 \(E_{\mathcal B}\rho^k\le k!\)。原 hidden-mark 输出具有密度 \(\rho\)，所以偏置后的二阶量需要实际额外的 \(\rho\)，不能拿基础概率的范数直接替换。由同一概率上的 Cauchy 得
\[
 |\mathcal J|\le BL_E\,24^{1/4}(s^{1/4}+2t^{1/4}).
\]
Selected 进一步利用 \(E_{\mathcal B}\rho^3e^{\rho/2}\le96\) 的截断预算。定义
\[
 h(0)=0,\qquad
 h(x)=\min\{\sqrt{24x},\,x[1+2\log(96/x)]\},\quad 0<x\le3/2,
\]
便有完整有限图估计
\[
 \boxed{|\mathcal J|\le BL_E[\sqrt{h(s)}+2\sqrt{h(t)}].}
\]
小 \(s\) 时它给出 \(O(BL_E\sqrt{s\log(1/s)})\)。所有零点、对数范围与比较常数在主文 WPV14–23 中证明；没有把 \(q\) 的小条件场投影方差当成完整 \((q,\Omega)\) 场方差。

### 原临界全实尺度结论

原临界模型的 Gaussian 源恢复后，旧 GM/SP/PPD 的已审合同给出
\[
 L_{E,R}\le\sqrt2/p_{\rm D},\qquad p_{\rm D}=\tanh^2\beta_c.
\]
因此对每个实 \(R\ge1\)，
\[
 |\mathcal J_R|\le\frac{\sqrt2B}{p_{\rm D}}
 \left[\sqrt{h(\upsilon_R+\delta_R)}
 +2\sqrt{h(\tfrac32\upsilon_R+\delta_R)}\right].
\]
有限图步骤保留精确 \(L_E\)，不将原齐次卷积结论施加到任意有限盒或被挖去的图。临界 passage 先构造原完整分量、两个 full priors 与实际完成密度，再取全 Gaussian 源和全部实尺度；非局部连接不由局部 current-count 收敛直接推出。详见主文第 7、10 节及完整独审。

## 2. 这一结果要求什么、尚未证明什么

设 \(C_4=1+2(3/2)^{1/4}\)。本批给出必要条件
\[
 \upsilon_R+\delta_R\ge
 \frac{p_{\rm D}^4}{96B^4C_4^4}|\mathcal J_R|^4.
\]
仅在同一原模型、同一尺度族上同时拥有固定 \(B\)、\(\delta_R\to0\)、\(\liminf m_R\ge m_0>0\) 与 \(\liminf\mathcal J_R/m_R\ge j_0>0\) 时，才能推出
\[
 \liminf\upsilon_R\ge
 \frac{p_{\rm D}^4m_0^4j_0^4}{96B^4C_4^4}>0.
\]
原模型中的这些正响应及正质量输入尚未由本批支付。若 \(B_R\)、\(m_R\) 或观察强度变化，则相应 \(B_R/m_R\)、\(L_{E,R}\) 与强度因子都保留。

| 对象 | 本批严格推进 | 尚余缺口 |
|---|---|---|
| 完整原池的一项合法响应系数 | 原 \(\mathcal J\) 的绝对上界和对数加强 | 原选择器下实际正响应 |
| 原 colored-FK 方差 | 正响应所需的条件性方差下限 | 实际模型方差下限或塌缩定理 |
| 原观察者的 Rayleigh 证书 | 证书分子及质量、强度成本的控制 | 最优非线性预测能量的上界 |
| 原两 current 与 completed density | 完整整数记录、第二残源及 source bias 不变 | 能把这些预算与正选择质量接合的同一概率估计 |
| 原始标度极限 | 本批提供一个有限/临界估计模块 | 固定幂次、全网格唯一极限、所有 Schwartz 混合矩、非高斯、OS/聚类与完整共形协变 |

具体地，原噪声响应为 \(\alpha\mathcal J_R\)。Rayleigh 只给出最优预测能量的下证书；让一个下证书趋零，不能推出最优能量或 selected \(U^2\) 趋零。当前已审 WPV 不包含这类反向推论。

## 3. 来源、完整审查及并发保护

作者包 45 条绑定，准备包 100，审查包 87，selected 接受包 31，共 **263 条原始绑定**均由 root 新写的 metadata 程序实际核回。四个 resident 文件集分别为 46、22、37、9 件。原绝对冻结路径保持；[逐原路径映射](../input/whole-pool-response-and-original-colored-variance/root/original-binding-publication-map.json)将 87 条绑定指向已核实的旧发布对象，其余 176 条指向本批精确对象。三份新旧 freeze 副本仅保留各自原角色，复制不新增其子绑定或数学采纳。

Root 自己的完整接收冻结另含 22 个绑定、23 件 resident。正文、准备、审查、作者接受的实际阅读范围和各阶段显示/查询恢复均单独保留；不把机器身份核对写成新数学全文阅读，也不把共同作者检查计为独审。收到的 helper 只以字节对象归档，未运行、import 或 source；没有数学程序。

前一 BFV 研究批已在 bac7dc7158dbdae3c06eb6e3310a55dcb110c8a0 发布并完成逐文件全文回读，其回执提交 c031a127d3637bc8b8a22c0dfd7d52843f11534f 保留了并发 peer 3.3.8 更新。WPV 的提交仍将以发布前实际最新 main 的原 root 为基底，仅改本 unit 的明确新文件与三个可精确撤销的导航插入；13 个 peer、共享/root 文件和所有未声明 owned 路径须保持。旧后台完全停止状态仍 **UNKNOWN**，未确认的 10 月 8 日续接不计成果。实际发布成功与全文回读另记，本文不预记它们。

EIV、ACW、GCV 与新 peer frontier audit 继续在各自原包中推进；本批不向它们移植 WPV 票，也不以它们的待审结论补足 WPV 前提。[原题文本](../input/whole-pool-response-and-original-colored-variance/author/sources/own-problem.md)要求固定临界三维模型、固定幂次与全部正实网格的非高斯共形场，结论仍为 **OPEN**。
