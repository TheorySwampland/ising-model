# 原似然端点与必经颜色几何预算

**Unit：Ising 3.3.4。原始三维临界 Ising 非高斯共形标度极限问题：OPEN。** 本批从远端本 unit 的 c7becf63 状态接续，完成两个保留原模型法则的解析推导。独立检查与作者接收的实际状态在第5节后置登记。

## 1. 本批推进的具体问题

旧 CMU/OFT 在同一固定 corridor 内有原似然的每个严格 \(q<2\) 阶矩，因而可用任意严格 \(\kappa<1/2\) 的幂支付真实色场费用。本批直接重算四标记似然，把该严格指数损失收束为平方根端点处的明确对数费用。

旧 DE 用原商图的路径/三端点树和控制增广根超额。路径重复计数可能使这个上预算远大于实际条件超额。本批保留原颜色和补边 coins，在增广前的原商图上加入必经顶点与互不相交割集的颜色必要条件，得到更小的确定上预算；一个支持于真实有限 current 核的菱形链例证明改进可以达到无界因子。

完整 [远端接续审计](../input/remote-main-audit-2026-10-13.md) 另列原目标、十四个平等 unit 的成果范围、晚到更新和实际阅读边界。它没有把其他 unit 的报告标签当作本批证明。仅本 unit 的入口及本批新文件发生写入。

## 2. EL：原似然的平方根端点

完整证明：[Original likelihood endpoint and true colored-field transfer](../work/endpoint-likelihood-2026-10-13/endpoint-likelihood-and-field-transfer.md)，EL1–EL33；[来源与形成](../work/endpoint-likelihood-2026-10-13/source-and-formation.md)。

保持原完整 Gaussian 权重 \(w_R\)、原方差 \(V_R\)、全部有序物理标记及碰撞。标记边缘为
\[
\mu_R(a,b,x,y)=\pi_R(a,b)\pi_R(x,y),\qquad
\pi_R(u,v)=\frac{w_R(u)w_R(v)G(u-v)}{V_R},
\]
原 source-plus-vacuum currents 和已完成的 pre-color record 仍按原条件核抽取。原似然为
\[
\xi_R=\frac{\langle\sigma_a\sigma_b\sigma_x\sigma_y\rangle}
{G(a-b)G(x-y)}\ge1,\qquad E_{P_R}\xi_R\le3.
\]
对一个先固定、随后始终不变的 CMU/IRM corridor \(\mathcal U_D\)，本批证明常数可对 \(3/2\le q<2\) 一致选择：
\[
E\xi_R^q\le C_D\min\{(2-q)^{-2},\log^2(eR)\},\qquad
E\xi_R^2\le C_D\log^2(eR).
\tag{1}
\]
这包括该 corridor 内每个实半径 \(R\ge1\)，有限半径余项单独支付；它没有给出随 \(R\) 一致的 \(L^2\) 界。

更强的尾界不只来自对 (1) 优化 Markov。令
\[
U_1=\frac{G(a-x)G(b-y)}{G(a-b)G(x-y)},\qquad
d\nu_R=\pi_R(a,x)\pi_R(b,y)=U_1\,d\mu_R.
\tag{2}
\]
这是精确的**标记边缘**恒等式。原 homogeneous 上下包络与全部 Gaussian 端点环带给每个交叉标记对的辅助因子 \(H\) 以 \(P(H>s)\le C_D/s\)。在 (2) 的两对乘积法则下，它们独立，乘积尾只多一个对数；再通过 \(U_1^{-1}\) 回到原标记律，得到
\[
\boxed{\ P_R(\xi_R>L)\le C_D\frac{\log(eL)}{L^2},\qquad L\ge1.\ }
\tag{3}
\]
原 currents、completed selector 或物理场事件没有被直接换到 \(\nu_R\) 下。(2) 完成的只是原 \(\xi\) 边缘尾证明，后续全部事件费用都回到原联合实验。

由 (3)，任意原扩张事件 \(A\) 的概率若为 \(p\)，则
\[
E_{\overline P_R}[\xi_R1_A]\le C_D\sqrt{p\log(e/p)}.
\tag{4}
\]
真实未选输出律仍为 \(\rho_R\mathcal B_R\)。先保留这个额外源偏置，OFT/WPV 的原阶乘矩给
\[
E_{\overline P_R}e^{\rho_R/4}\le8/e,\qquad E_{\overline P_R}\rho_R\le2.
\]
在同一个联合法则中对 (4) 作 layer cake，而非假设独立，得任意原 pre-color 密度 \(0\le j_R\le\xi_R\) 的两项新费用：
\[
\boxed{\ E_{\overline P_R}[j_R\rho_R1_A]
\le C_D\sqrt p\,[\log(e/p)]^{3/2}.\ }
\tag{5}
\]
对任意 \(0\le Y_R\le\rho_R\)、\(\eta_R=E_{\overline P_R}Y_R\in[0,2]\)，还有
\[
\boxed{\ E_{\overline P_R}[j_RY_R]
\le C_D\sqrt{\eta_R}\log(64/\eta_R).\ }
\tag{6}
\]
所有零参数右端按连续极限取零。两式都是原选中**有限测度**的未归一化界；要归一化，必须除以实际 \(m_R=E_{P_R}j_R\)，并在需要一致结论时另有同族 \(m_R\ge m_0>0\)。本批没有把这个下界当作任意选择器自带的性质。

## 3. MC：精确条件核中的必经颜色预算

完整证明：[Mandatory color budget and path overcount](../work/colored-geometry-2026-10-13/mandatory-color-budget-and-path-overcount.md)，MC1–MC17；[形成、来源与边界](../work/colored-geometry-2026-10-13/formation-source-and-failure.md)。

给定完整 pre-color 数据 \(\mathscr D\)，令 \(K_0,K_1,\ldots\) 为原两 current 的完整 raw components，\(x_i=W_{K_i}\)、\(\sum_i x_i=W<\infty\)。商图界面 \(ij\) 有 \(m_{ij}\) 条原边，记
\[
s_{ij}=1-e^{-2Jm_{ij}},\qquad r_{ij}=s_{ij}/2.
\]
固定根颜色后，其余 raw component 是否同根色是独立 Bernoulli \(1/2\)；各界面是否至少有一枚原 coin 打开是独立 Bernoulli \(s_{ij}\)。增广根恰好是这个 site-and-bond 实验的根簇。这个表示没有声称所有增广商图边指标相互独立。

对每个可达的非根顶点 \(i\)，令 \(M_i\) 包含所有每条有限简单 \(0\to i\) 路径必经的非根顶点，包括 \(i\) 本身。它是增广前可测的有限集合。根连到 \(i\) 必须使 \(M_i\) 全为根色；联合连到 \(i,j\) 必须使并集全为根色。因此
\[
E[I_i\mid\mathscr D]\le2^{-|M_i|},\qquad
E[I_iI_j\mid\mathscr D]\le2^{-|M_i\cup M_j|}.
\tag{7}
\]
保留 DE 的简单路径和 \(S_{0i}\)、最小三端点树和 \(L_{0ij}\)，令
\[
\widehat u_i=\min\{S_{0i},2^{-|M_i|}\},\qquad
\widehat v_{ij}=\min\{\widehat u_i,\widehat u_j,L_{0ij},2^{-|M_i\cup M_j|}\},
\]
\[
\widehat B_R=\sum_{i\ne0}(2x_0x_i+x_i^2)\widehat u_i
+2\sum_{0<i<j}x_ix_j\widehat v_{ij}.
\]
同一原法则上，平方展开和非负极限给
\[
\boxed{\ B_-\le E_{\overline P_R}[A_\Omega^2-x_0^2\mid\mathscr D]
\le\widehat B_R\le B_0\le W_R^2-x_0^2.\ }
\tag{8}
\]
此处上界本身不需要 corridor 或新的积分假设，适用于原应用每个实 \(R\)。未选的 RS 局部重采样比较仍只能按其原范围使用；(8) 的条件上界则可以乘同一个非负 pre-color \(j\) 后积分。

若在增广前选定两两不交、避开根和目标的有限商图割集 \(C_1,\ldots,C_m\)，每个都阻断根至目标，则其必要颜色事件给更一般的
\[
E[I_i\mid\mathscr D]\le\frac12\prod_k(1-2^{-|C_k|}).
\tag{9}
\]
联合两目标的对应式有端点因子 \(1/4\)，并须让每个割集至少隔开一个目标。共用顶点不可重复计费，割集也不可看见已实现的颜色后再挑选。

### 旧预算过大的精确有限例

固定 \(J>0\)，取由 \(n\) 个菱形块串联的图，每块有 \(b>4/(1-e^{-2J})^2\) 条长度2的支路。在支持于真实有限源 law 的对角生成标记与两条零 current 条件原子上，每个 raw component 都是单点。旧路径和沿 articulation spine 按 \((b(1-e^{-2J})^2/4)^k\) 增长，DE 的系数全部被截到1。

实际跨越每块的概率却为
\[
c=\tfrac12\left[1-\left(1-\tfrac12(1-e^{-2J})^2\right)^b\right]<\tfrac12.
\]
由此得到，在固定 \(0<c_0\le w_z\le1\) 的权重范围内，保留所有中间顶点质量和原有限 Ising 方差 \(V_n\asymp n\) 时，
\[
\frac{E[A_\Omega^2-x_0^2\mid\mathscr D]}{V_n}=O(n^{-1}),\qquad
\frac{\widehat B_n}{V_n}=O(n^{-1}),\qquad
\frac{B_{0,n}}{V_n}\ge c_1n.
\tag{10}
\]
这证明一般有限条件核中，从“实际超额小”反推“旧 \(B_0\) 预算小”是错误的。该图未识别为临界三维最近邻模型，这个条件原子在增长图族下的原概率也未支付；(10) 不是原临界模型的反例或平均估计。

## 4. 两项结果怎样接回同一原几何缺口

现在取真正的增广超额
\[
Y_R=\frac{A_\Omega^2-x_0^2}{V_R},\qquad0\le Y_R\le\rho_R.
\]
如果能在同一固定 corridor 的一个给定原尺度族内，构造 pre-color 门 \(G_R\) 满足
\[
P_R(G_R^c)=p_R\longrightarrow0,\qquad
1_{G_R}\frac{\widehat B_R}{V_R}\le\varepsilon_R1_{G_R},\quad
\varepsilon_R\longrightarrow0,
\tag{11}
\]
则 (8) 支付门内，(5) 支付门外，给
\[
E_{\overline P_R}[j_RY_R]
\le3\varepsilon_R+C_D\sqrt{p_R}[\log(e/p_R)]^{3/2}
\longrightarrow0.
\tag{12}
\]
这是 MC6 与 EL29 的直接合用，未添加另一条独立数学审票。相较旧 sufficient gate，(11) 使用更小的 \(\widehat B\)，并有平方根端点费用；没有偷偷假设 (11) 已经成立。

同样，若直接证明 \(E_P\widehat B_R/V_R\to0\)，则 (8) 和 (6) 给原未选与全部 \(j\le\xi\) 的相应上界。对于 \(j=\xi\)，\(\xi\ge1\) 保证未选均值与该完整似然加权均值的零极限等价。对任意较小选择器只保留上方向。

当前原模型未付的是必经/割集轮廓与 Gaussian 质量的**联合分布估计**，即实际的 (11) 或 \(E_P\widehat B_R/V_R\) 控制。raw component 全部有限并不保证根外存在许多小割集；大的双连通商图区域可能只有 \(M_i=\{i\}\)，只剩 \(1/2,1/4\) 颜色帽。有限图 (10) 只说明应避免要求过强的路径证书，不能填入这个概率缺口。

即使获得某种增广 gap 信息，也仍须区分 Binder deficit 与色场方差，证明同一候选场的非 Gaussian 性。固定纯幂、全正实 mesh 唯一同场、全部 Schwartz 矩、完整 OS/clustering、光滑非对角 kernel 与全 Möbius/SCT 的原始合取要求继续保留。

## 5. 检查、接收与发布

EL 的形成作者为 /root/audit_current_unit_group_b，root 提出端点问题并接收形成侧推导；完整独立审者为 /root/audit_current_unit_group_a。MC 的形成作者为 /root/audit_root_star，root 参与路线讨论并提出有限割集/实际费用方面的建议；完整独立审者为 /root/audit_current_unit_group_b。root 的整合阅读不计作这两项新证明的独立审票。

EL 的 [完整独立检查](../input/endpoint-likelihood-2026-10-13/complete-independent-review.md) 已完成，结论为在明示 CMU/OFT 合同内 PASS，必须修订0；作者已 [实际全文接收并接受](../work/endpoint-likelihood-2026-10-13/author-reception.md)。MC 的 [完整初稿检查](../input/colored-geometry-2026-10-13/complete-review-v1.md) 与 [同一审者的完整 v2 接收](../input/colored-geometry-2026-10-13/reviewer-reception-v2.md) 已完成，数学必改0，文本遗留0；作者也已 [实际全文接收并接受](../work/colored-geometry-2026-10-13/author-reception.md)。两项各有一份新完整独立审查，祖先新审票0。

MC 的 v2 仅修正审者发现的对角标记控制字符及形成贡献措辞，数学未变；[精确可逆修正](../work/colored-geometry-2026-10-13/proof-v1-to-v2.json) 保存前后身份。报告另经过 [限定整合检查](../input/endpoint-likelihood-2026-10-13/integration-review.md)：3.3.2 的量名已改为真实逆损失，EL 半径范围明确为 \(R\ge1\)，并采纳有限森林、-2 端点排除和有限例权重域三项精确化建议。这是整合检查，未新增数学票。

本批不运行数学程序；没有以模拟、数值拟合或有限枚举代替证明。原始来源与新稿的角色、实际全文范围、固定身份、非数学文本修正及未重新认证的祖先链分别记录。发表将先刷新远端 main，以其最新 tree 为基底，仅带入本 unit 的明确路径，采用非 force 且校验预期父提交的更新，之后逐件固定版本读回。
