# 原立方壳条件校准与指数代价

**Unit：Ising 3.3.4。原始三维临界 Ising 非高斯共形标度极限仍为 OPEN。** 这是接在 [fec6f30b](https://github.com/TheorySwampland/ising-model/commit/fec6f30b6fd9df8f0b655f3e94bc79afa04fce28) 后的第二自然研究批次。第一批的19件固定提交全文读回及路径保护已完成，见 [实际发布回执](publication-endpoint-likelihood-and-colored-geometry-2026-10-13.json)。

本批把上一批有限图的“路径预算过大”问题放回完整三维格点。新结果同时支付原模型支持、外部路径、全部 Gaussian 权重、真实方差、全部实半径和所构造事件的实际概率。其结论是一个严格的条件校准：旧预算不能逐配置反向刻画真实超额；这里构造的坏配置又极其稀有，其原平均贡献消失。原典型几何及宏观非 Gaussian 输入没有因此得到。

## 1. 新稿及其对象

完整新稿：[Cubic shell separation and its annealed cost](../work/cubic-shell-2026-10-13/cubic-shell-separation-and-its-annealed-cost.md)，CS1–CS24。作者侧为 /root/audit_root_star 与 root，完整证明成文者为 /root/audit_root_star。独立检查与实际接收的最终状态在第5节后置记录。

始终使用原三维最近邻、零场、free 临界 Ising 模型，\(J=\beta_c>0\)，并保留
\[
w_R(z)=e^{-|z|^2/(2R^2)},\qquad
V_R=\sum_{z,t}w_R(z)w_R(t)G(z-t),\qquad
W_R=\sum_z w_R(z).
\]
只用
\[
cR^3\le\sum_z w_R(z)^2\le V_R\le W_R^2\le CR^6.
\tag{1}
\]
没有采用未知临界指数、纯幂假设或新的红外估计。

\(B_0\) 是 DE 的原路径/三端点树预算，\(\widehat B\) 是已发表 MC 的必经颜色改进预算。二者控制的仍是同一物理扩张中、给定完整 pre-color 数据后的实际根超额：
\[
E_{\overline P_R}[A_\Omega^2-x_0^2\mid\mathscr D]\le\widehat B\le B_0.
\tag{2}
\]
它们未被换成独立 FK、外生 iid 余图或其他源 law。

## 2. 用完整壳层支付原格点上的外部绕行

有限连通 raw component 的三维格点商图有一个无限端：删除有限多个商图顶点，相当于从原格点删除它们的有限并集，外部仍只有一个无限连通分量。因此一个不同于两个端点的真正必经 raw component 必须把至少一个端点隔在其有限空腔里。仅把有限菱形路径放进格点而忽略剩余边，会遗漏外部绕行。

新稿使用实际完整立方壳来解决这个问题。先选一个只依赖 \(J\) 的固定大整数 \(L\)。对每个实 \(R\ge L+2\)，取
\[
n=\left\lfloor\frac{R-L}{2}\right\rfloor,\qquad N=L+2n\le R<N+2.
\tag{3}
\]
根分量为固定立方体 \(\Lambda_L\)。半径 \(L+2k\) 的每一整壳各为一个 raw component；两个整壳之间的奇数壳按坐标优先次序分成六个互不相交、连通的矩形面区。每区与两侧整壳都有至少 \((2L+1)^2\) 条原始边。

每个界面使用全部原始边的聚合补边概率。因此固定 \(L\) 可以使
\[
\underline r=\tfrac12(1-e^{-2J(2L+1)^2}),\qquad
6\underline r^{\,2}>1.
\tag{4}
\]
这给旧路径和每层至少六条可选的两步路径。额外的面区邻接保留，不会损害路径和下界。

对两个整数 current，分别把同一分区成员内部的边计数指定为2，其余所有至少有一端落在 \(\Lambda_N\) 的边计数指定为0，包括通向外部的全部边。每个计数都为偶数，故满足 vacuum 源奇偶；指定正边恰连接每个分区成员，零 cut 保证它们是**完整** raw components。未规定外部 current、原 target marks 或 ordinary completion。

这只定义有限 cylinder 事件，不截断 \(w_R\)。所有外部 Gaussian 质量随后仍进入预算。

## 3. 三项同时成立的原模型结论

令 \(E_R\) 为上述两 current 的有限指定事件，再加上原物理生成标记 \(a=b=0\)。这个对角标记的真实 prior 概率是 \(1/V_R\)，不能删除或替换。

### 正支持与明确稀有程度

设 \(m_n\) 为至少一端落在 \(\Lambda_N\) 的原边数，则
\[
m_n=6(N+1)(2N+1)^2\asymp R^3.
\]
对固定 \(J>0\) 令
\[
a_J=e^{-J}\min(1,J^2/2)>0,\qquad
h_J=\frac{\max(1,J^2/2)}{\cosh J}<1.
\]
新稿直接比较有限 vacuum-current 配分函数：任意 incident interaction 的 spin 因子至多 \(e^J\)；另一方面，独立求和每条 incident 边的全部偶计数给 \(\cosh J\)。固定 \(R\) 后先作原 free-current 无限体积极限，再恢复原标记 prior，得
\[
\boxed{\quad
\frac{a_J^{2m_n}}{V_R}\le P_R(E_R)\le\frac{h_J^{2m_n}}{V_R}.
\quad}
\tag{5}
\]
这说明每个所述实尺度都有正支持，且该精确的广泛0/2配置按体积指数稀有。它不表示所有壳层或割集事件都同样稀有，也没有声称各尺度同时发生具有正概率。

### 条件预算的严格分离

整壳是所有原外部路径都无法绕开的分量。旧路径和沿整壳链按至少 \((6\underline r^2)^k\) 增长，单点及双点旧系数都饱和为1。整壳 Gaussian 质量之和至少为 \(c_JR^3\)，所以 \(B_0\ge c_JR^6\)。

必经颜色预算则保留每个先前整壳的 \(1/2\) 因子。第 \(k\) 层全部质量至多 \(C_J(k+1)^2\)，两层的联合颜色费用至多 \(2^{-\max(k,\ell)}\)。所有外部分量至少要穿过 \(n\) 个整壳，其总余项至多 \(2^{-n}W_R^2\)。完整非负求和得到 \(\widehat B\le B_{\rm mand}\le C_J\)，包括面区与全部外部质量。

由 (1)，在整个 \(E_R\) 上有
\[
\boxed{\quad
\frac{B_0}{V_R}\ge c_J'>0,\qquad
\frac{E_{\overline P_R}[A_\Omega^2-x_0^2\mid\mathscr D]}{V_R}
\le\frac{\widehat B}{V_R}\le C_JR^{-3}.
\quad}
\tag{6}
\]
这是原三维临界 law 的支持上、全部充分大实半径的条件分离。它补上上一有限图例中未支付的 cubic embedding、外部路径及原 Gaussian 规范问题。

### 该精确事件的平均贡献仍消失

(5) 又给
\[
E_{P_R}\left[\frac{B_0}{V_R}1_{E_R}\right]
\le\frac{W_R^2}{V_R^2}h_J^{2m_n}
\le C_Je^{-c_JR^3}.
\tag{7}
\]
所以此构造不能反驳旧预算在概率意义上的趋零，或某个原高概率门；其补集尚未估计。

在 \(E_R\) 上，原四物理标记似然恰为
\[
\xi_R=\frac{\langle\sigma_0^2\sigma_x\sigma_y\rangle}
{G(0)G(x-y)}=1.
\]
因此任意原 pre-color 可测密度 \(0\le j\le\xi_R\) 都不能放大这些事件，且
\[
E_{\overline P_R}\left[\frac{j(A_\Omega^2-x_0^2)}{V_R}1_{E_R}\right]
\le E_{P_R}\left[\frac{j\widehat B}{V_R}1_{E_R}\right]
\le E_{P_R}\left[\frac{jB_0}{V_R}1_{E_R}\right]
\le C_Je^{-c_JR^3}.
\tag{8}
\]
这是未归一化选中费用，未允许除去任意趋零的选择质量。

## 4. 保留的研究方向与已排除的捷径

(6) 表明原条件上界之间不能随意倒置；(7) 表明这个特定反向失败不构成平均层面的障碍。下一实际输入仍是在给定原尺度族、特别是在要使用的 deficit-collapse 假设下，证明真实割集/根外质量的联合概率估计，或取得原选中响应的宏观正量。新稿没有把 raw component 有限性升级为这些估计。

本批并行排查了一个端点似然捷径。令原三个 Wick 配对比之和为
\[
W=1+U_1+U_2.
\]
对每个配对分别用 GKS，再用四点配对上界，可得包含所有物理碰撞的
\[
\max(1,U_1,U_2)\le\xi\le W\le3\xi,\qquad E_P(W-\xi)=2\delta.
\tag{9}
\]
这里 \(EU_1=EU_2=1\) 来自原精确换配对恒等式。因而 \(\xi\) 与 \(W\) 的一致 \(L^2\) 类别、无对数 weak-\(L^2\) 类别相同。四阶截断项的代数相消不能单独改变这个类别；(9) 不证明实际尾的对数必需，也不排除额外的 \(\delta\) 相关两点信息同时改善二者。该方向校准由 B 提出，A 依据已完整读取的 CMU/OFT 定义作独立消息核对；不是新增的完整祖先审查或非 Gaussian 定理。

对原目标的另一项兼容性检查也保留：若所求异常指数场存在，则经典 \(a^{5/2}\) 规范的场等于 \(a^{\Delta_\sigma-1/2}/c\) 倍它，必归零。这与 -3 的 Gaussian-or-zero 报告中零分支相容，未构成原问题反证。微观 RS 地板即使在另加纯幂条件后也随尺度衰减；整体场能量的正性不能代替根超额、池响应或同一场 Binder deficit 的正性。

所有这些校准都保留原终点：固定异常纯幂与全实 mesh 的同一极限、全部 Schwartz 混合矩、同场非 Gaussian、完整 OS/clustering、非对角光滑 kernel 与完整 Möbius/SCT。当前尚无已证的兼容输入链将这些义务一起闭合。

## 5. 审查与发表状态

CS 冻结主稿及 [形成、来源与失败边界](../work/cubic-shell-2026-10-13/formation-source-and-failure.md) 均已由非形成参与者 B 全文独立检查。[完整独立审查](../input/cubic-shell-2026-10-13/complete-independent-review.md) 对 CS1–24 及全部中间论证给出 **PASS，必改项0，阻塞0**。成文作者已全文阅读实际审查并写下 [作者接收](../work/cubic-shell-2026-10-13/author-reception.md)；主稿及形成记录字节不变。Root 全文阅读了这四件实际材料，接收其结论与限制，但属于形成方，不新增独立票。

报告级整合检查指出的两处精度问题已修正：空腔判断的必经分量须不同于两个端点，(8) 的原密度须对 pre-color 数据可测。该整合阅读不是第二份完整 CS 证明审查，见 [限定整合记录](../input/cubic-shell-2026-10-13/integration-review.md)。CS 主稿没有这两项遗漏。审者新增 WPV 阅读明确限定于固定版本的第1–70及362–394行，既往完整 MC/DE 阅读不伪记为新祖先审查。

本批继续仅写既有 Ising 3.3.4 路径。CS 使用已发表 MC/DE 的准确条件核，并完整证明新增格点结构、有限配分函数、全部实半径和 Gaussian 质量计算。未进行数学程序、模拟、枚举或收到的 helper 执行。第一批19件对象和其他 unit 的新并行提交按各自 Git 身份保护；第二批的真实提交与回读只在实际完成后记录。
