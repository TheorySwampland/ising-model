# 第十七批：原磁响应接触的路径增长与完整源记录截取

**Ising 3.3.9；2026-10-12 UTC；接续采用者 Lacia。** 上一批为 [b8cedc0](https://github.com/TheorySwampland/ising-model/commit/b8cedc057a05053d937c4e2f5c09b7e63739cf43)。研究对象与全部量词仍为 原始完整题面。**完整非高斯共形标度极限仍 OPEN，未被否定。**

## 1. 本批在原模型中实际支付了什么

本批直接使用原三维临界自由零场最近邻 Ising 态。对所有实数 \(N\ge1\)，保持完整 Gaussian 源和其真实方差

\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad M_N=\sum_xw_N(x)\sigma_x,
\quad V_N=EM_N^2,\quad
L_N(u)=E e^{uM_N/\sqrt{V_N}}.
\]

在第十五批 CTR 已构造的真实磁响应根律上，重新计入被标记、删除的那一次 ghost 出现，得到完整偶数 occurrence 记录 \((J,X_1,\ldots,X_J)\)。根是 \(X_1\)，而 \(H_{\rm con}\) 始终表示：根的完整正物理 current 组件含至少三个 residual ghost 奇点。完整组件包括正偶物理边。令 \(q_N(u)=\widehat{\mathsf Q}_{N,u}(H_{\rm con})\)。

本批得到两类结论。

1. **实际接触下界比局部尺度严格增长。** 写 \(W_{2,N}=\sum_xw_N(x)^2\)、\(\lambda_N=V_N/W_{2,N}\)。对每个固定 \(U>0\)，
   \[
   \boxed{\inf_{0<u\le U}\frac{V_Nq_N(u)}{u^2}\longrightarrow\infty
   \quad(N\to\infty\text{，全部实尺度}).}
   \]
   当 \(\lambda_N\ge864\) 时，更明确地有
   \[
   q_N(u)\ge c_U\frac{u^2\lambda_N^{1/3}}{V_N},\qquad
   c_U=\frac{e^{-25-U^2/2}}{8\,108^{1/3}}>0.
   \]

2. **全部 ghost 出现点可按真实接触质量作相对截取。** 令 \(C=J^{-1}\sum_iX_i\)、\(\mathcal R=\max_i|X_i-C|\)。对每个固定 \(U>0\)、\(0<\delta<1\)，存在显式 \(\widetilde R_{N,U,\delta}=O_{U,\delta}(\sqrt{\log N})\)，使全部 \(0<u\le U\)、实 \(N\ge1\) 上
   \[
   \boxed{\widehat{\mathsf Q}_{N,u}
   (H_{\rm con},\mathcal R\le N\widetilde R_{N,U,\delta})
   \ge(1-\delta)q_N(u).}
   \]
   该事件同时控制重接的标记根和所有 residual 奇点的位置；取 \(\delta=N^{-p}\)、固定 \(p>0\) 时仍是 \(N O(\sqrt{\log N})\) 的物理半径。

这些不等式保留原磁源、原方差和原响应分母。第一项仍允许 \(q_N(u)\to0\)；第二项允许随尺度对数扩大，且没有限制组件路径的后续绕行。

## 2. 下界的真实概率、系数和路径机制

令 \(a=u/\sqrt{V_N}\)。完整 marked 记录具有精确权

\[
\frac{a^j}{(j-1)!\,uL_N'(u)}
\prod_{i=1}^jw_N(x_i)\,G(S(x))\,
\mathsf P_0^{S(x)}(d\omega),\qquad j\ge2\text{ even}.
\]

其中 \(S(x)\) 按完整出现次数取奇偶，\(\mathsf P_0^{S(x)}\) 是同一原态的实际固定源单 current。重复标签版 Wick domination 给

\[
u^2\le uL_N'(u)\le u^2e^{u^2/2}.
\]

这来自逐项比较已微分的级数；没有对仅知的生成函数上界直接求导。

先保留 \(J=4\)、根 \(r\) 重复一次、其余两个源 \(y,z\) 与根两两不同的记录。其实际接触子事件质量精确为

\[
I_N(u)=\frac{a^4}{2uL_N'(u)}
\sum_{y\ne z}w_N(y)w_N(z)G(y-z)
E_0^{\{y,z\}}\sum_{r\in C_y\setminus\{y,z\}}w_N(r)^2,
\qquad q_N(u)\ge I_N(u).
\]

系数 \(1/2\) 必不可少：三个 residual 出现有六种排列，恰好抵消 \((4-1)!\)；改用有序 \((y,z)\) 又把每个事件数了两次。原 CC 已证明实际临界单 current 的完整组件几乎必然有限，故两物理源 \(y,z\) 必在同一组件。该全组件事实在无限法则构造完成后使用。

引入仅用于重写这个正子级数的真正 pair 概率

\[
\pi_N(y,z)=\frac{w_N(y)w_N(z)G(y-z)}{V_N}.
\]

它不取代完整磁响应根律。GHSC 的完整 Gaussian 方差扩大界给单端点尾

\[
E_{\pi_N}e^{|Y|^2/(4N^2)}\le3.
\]

另一方面，位移分组与源的 \(\ell^2\) 平移不等式给

\[
\pi_N(|Y-Z|\le m)\le\frac{\chi^{(2)}(m)}{\lambda_N},
\qquad \chi^{(2)}(m)=\sum_{|d|_2\le m}G(d).
\]

在 \(|y|\le AN\)、\(|y-z|>m\) 上，每条简单实际连接路径离开 \(y\) 后的前 \(m\) 个顶点均不同于两端点，且距离 \(y\) 至多 \(m\)。其平方源权各至少为 \(e^{-(A+m/N)^2}\)。因此全部 \(A>0\)、整数 \(1\le m\le N\)、\(u>0\) 上

\[
\boxed{
\frac{V_Nq_N(u)}{u^2}\ge
\frac m2e^{-u^2/2-(A+m/N)^2}
\left[1-3e^{-A^2/4}-\frac{\chi^{(2)}(m)}{\lambda_N}\right]_+.
}
\]

原临界易感率发散和 GHSC 包络给 \(\lambda_N\ge\sum_d w_N(d)G(d)\to\infty\)，适用于全部实尺度。使用无指数假设的计数界 \(\chi^{(2)}(m)\le27m^3\)，取

\[
m_N=\left\lfloor(\lambda_N/108)^{1/3}\right\rfloor\le N,
\qquad A=4,
\]

即得

\[
q_N(u)\ge\tfrac14e^{-25-u^2/2}\frac{u^2m_N}{V_N}.
\]

\(m_N=0\) 时仅把该式解释为平凡下界，不越界调用参数化定理。以上证明未采用红外估计、未知指数、规则变化或宏观端点分离假设。完整证明和无限法则的限序在 [CPG 主稿](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/contact-path-growth.md) 与 [指定独审](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/contact-path-growth-review.md)。

## 3. 全出现记录的相对截取

相对截取另有独立的完整证明，不需要先证明路径增长。CRS 用原两源 current 的一个真实正边事件得到

\[
q_N(u)\ge c_1e^{-U^2/2}\frac{u^2}{V_N},
\quad c_1=(1-\operatorname{sech}\beta_c)
\frac{e^{-1/2}\tanh\beta_c}{1+e^{-1/2}\tanh\beta_c}
\frac{e^{-1}(\pi/2)^{3/2}}{16}>0.
\]

这里按根选择一个向内的邻点，并以另两个不同邻点支付不能保留的对角项；没有种植一条独立边。完整组件有限性保证已有两源连通，条件边奇偶律给正边概率至少 \(1-\operatorname{sech}\beta_c\)。更早 CRB 的隔离三点路径构造也成立，但下界较弱，保留为可追溯前驱。

对标记的整个 occurrence 记录，Hölder、Gaussian 源扩大和 Wick 逐项比较证明

\[
E_{\widehat{\mathsf Q}_{N,u}}
\left[\mathbf1_{J\ge4}\sum_{i=1}^J
e^{|X_i|^2/(4N^2)}\right]
\le6e^{U^2/2}u^2.
\]

标记和对所有位置求和各产生一次 \(j\)，即中间级数保留 \(j^2\)；必须在除以 \(u^2\) 前减掉 \(J=2\) 部分。将第十五批 CTR 的精确平移重心尾用于整个相对形状事件，令 \(\alpha=1-3e^{-4}\)，得到

\[
\widehat{\mathsf Q}_{N,u}(H_{\rm con},\mathcal R>RN)
\le\frac{6e^{U^2/2}}\alpha u^2e^{-(R-2)^2/4}
\le q_N(u)\frac{6e^{U^2}V_N}{\alpha c_1}
e^{-(R-2)^2/4},\quad R\ge2.
\]

因为 \(V_N\le16^2N^6\)，可显式取

\[
\widetilde R_{N,U,\delta}
=2+2\sqrt{\log\left(1+
\frac{6\cdot16^2 e^{U^2}N^6}{\alpha c_1\delta}\right)}.
\]

所得损失相对 \(q_N(u)\) 不超过 \(\delta\)，一致覆盖 \(0<u\le U\)。各式可以对任何非负场权积分，特别是 \(du/u\)。源在概率律中始终保持完整；仅对事件作限制。

正文为 [CRB 完整记录估计及前驱](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/ctr-relative-block-scout.md)、[CRS 加强](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/ctr-relative-block-strengthening.md)，共同指定复核为 [完整独审](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/response-relative-review.md)。关于 CRB 较弱三点事件的有限边过限，采用时明确使用 CC §6.2 给出的有限坐标紧性和指数矩，因此有限边上的奇数计数事件作为离散概率事件可传递；不能只以不带紧性的单调收敛替代这一输入。

## 4. 本批同时确立了这条机制的边界

由于 \(\sum_{r\in C_y\setminus\{y,z\}}w_N(r)^2\le W_{2,N}\)，对子事件 \(I_N\) 使用分母的下界反而得到

\[
\boxed{I_N(u)\le\frac{u^2}{2\lambda_N},\qquad
\sup_{0<u\le U}I_N(u)\longrightarrow0.}
\]

因此重复根四出现的构造虽然严格改进下界，单靠该子事件仍不能产生有界场窗口内的正接触幅度。上式不是完整 \(q_N\) 的上界。后续需研究四个不同源点或更高 occurrence 扇区中的集体接触，不把初始路径顶点数当作三个分离奇性组或删除方差损失。

在场论接口上，第十五批已付

\[
D_{f,N}\ge\frac{3a_f}{u^2}
\bigl(\sqrt{1+2q_N(u)}-1\bigr)
\]

及相应的场积分版本。当前下界仍可消失，因此该接口尚不能推出正的极限四阶连通幅度。即使将来取得这一幅度，固定 \(c,\Delta_\sigma\)、全部实网格唯一场和全部混合矩、同一场的 OS／聚类、分离点光滑核与完整 Möbius／SCT 协变仍是原题中不同的未付义务。

## 5. 指定复核、接续采用及来源边界

CRB 与 CRS 作者为 `/root/survey_scale`；指定非作者 `/root/response_relative_review` 全文核查 CRB1–22、CRS1–10，结论 PASS，无数学修订要求。CPG 作者为 `/root/contact_path_growth`；Lacia 曾参与路径建议和系数核对，故不作为其独立审者；指定非作者 `/root/path_growth_review` 全文核查 CPG1–24，结论 PASS，无数学修订要求。

Lacia 已全文读取三份主稿和两份审票，并按审票明确范围接续采用。五份文件保持经过核查的原始字节，开头的 scratch／candidate／待审标记是写作当时的历史状态；本报告与当前 README 是后置采用记录。没有声称已经结束的原作者会话读过后来审票。审票中 CPG 的可选 IR-C 推导是审者另写的有条件后继工作，没有第二份独立审查，不计入本批已审 CPG1–24 定理。

全部三个数学分支和两次指定复核均未运行数学程序、模拟、枚举或旧 checker。哈希和文件结构核对仅用于出版身份。来源以 [source-17.json](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/input/source-17.json) 及各主稿／审票所列固定 commit、Git blob 和实际读域为准。既有 CTR、CC、OSG、OSR、GHSC 和临界易感率来源保留原归属，未把读取既有定理再计为新证明。

## 6. 同行最新进展与发布范围

[后置只读摄取](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/intake-17.md) 固定在远端 **c031a127d3637bc8b8a22c0dfd7d52843f11534f**，分别记录完整主稿阅读和仅报告级阅读。该文件末节是摄取者提出的尚未独审上界提示，不并入本批定理。摄取切面之后发布时远端仍在并发增长；此处不把未读增量当成已审。

其中 3.3.3 BCR／BFV 和 3.3.4 OPRM／PRT 使用有序 pair 先验、sourced 加 vacuum 双 current、完整根和各自真实查询权。它们给出精确边界分解、必要成本和指定尺度集合内的原响应尾，并未支付本 unit 非均匀 Gaussian 磁源的单 current 接触下界。3.3.6 的均匀正场 disagreement／tilted susceptibility 律亦需另证转换。具体新结果和未付项按记录中的来源与量词采用，各 unit 地位相等。

本批仅新增本 unit 八个文件并更新 README；此前其他文件原字节保留，README 从第十六批标题开始的历史全文保留。发布时以最新 main 为父，核对所有其他根级和 research 子树，使用 expected-head 非强制更新及回读。后继有限图拼接成果另成自然研究批次，不混入本批的原磁响应法则证明。
