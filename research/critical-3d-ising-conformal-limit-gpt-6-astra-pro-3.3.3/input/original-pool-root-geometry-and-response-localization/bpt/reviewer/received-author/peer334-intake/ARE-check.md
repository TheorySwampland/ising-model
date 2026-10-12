# 原补边与 raw 三臂预算的后置探索检查

Unit：Ising 3.3.4。检查者：`/root/explore_occupation`。定位：对 activation 已冻结 ER/TR/GS 探索的独立只读检查；不是正式候选独审，不新增数学票或祖先票。原始问题仍 OPEN。

## 1. 对象、范围与实际结论

本次完整读取 activation 的三篇推导 ER（47 LF）、TR（70 LF）、GS（50 LF），以及其 freeze、完整来源形成账、作者自读记录、opening、失败历史和状态；这九件共 872 LF。直接来源 WPV 主文及完整匹配审稿共 536 LF、GM 主文及完整匹配审稿共 315 LF 均在本次亲自全文读取并与固定远端正文逐字核同。完整时钟、身份和读域见同目录 `source-ledger.json`；不把别人的阅读转记给本检查者。

在明示的原概率、完整 pre-color 记录和非负求和范围内，ER1–3、TR1–7、GS1–3 未发现使其无效的条件化或符号错误。它们没有证明实际临界门概率、有限三臂预算或任何新趋零结论。本检查的实质补充是：TR 的放大有一个原无限临界格上的固定下限，因此 GS2 最后一行粗预算与 GS3 粗预算的趋零条件并不严格不同。该观察和下文有限校准属于本次后置检查，不回填原作者形成，也未构成一个新正式候选。

## 2. ER：补边增量保持同一个原法

采用 [WPV] 的原完整法
\[
 P=\pi(a,b)\pi(x,y)P^{a\triangle b,\varnothing},\qquad
 \mathscr D=(a,b,x,y,n_1,n_2,\beta).
\]
原 raw 根组件为 generating 点 a 所在的完整 positive-union 组件 K。原核先给每个完整 raw 组件独立公平颜色，再在同色原边上以 \(p=1-e^{-2J}\) 加入独立补边，最后对增广组件给公平最终符号。这个 p 不等于 base colored-FK 条件参数 \(1-e^{-4J}\)。这里的颜色独立性只在完整 pre-color 记录下使用，不在最终增广图条件下使用。[WPV；ER]

ER 的固定原边枚举仅服务于证明。令 \(C_{i-1}\) 是之前补边形成的实际根组件，\(A_{i-1}=W_{C_{i-1}}\)。当前边恰有一端在根内时，\(D_i\) 是另一端所在的整个当前部分增广组件。全部 raw 颜色和之前补边硬币均已知，当前独立硬币尚未读。于是
\[
 Q_i=1_{\{\text{同色且恰一端在根内}\}}
       (2A_{i-1}W_{D_i}+W_{D_i}^{2}),\qquad
 A_i^2-A_{i-1}^2=1_{\{U_{e_i}\le p\}}Q_i.
\]
这也处理原先两个根外组件已合并、后来才接入根的情况：后续的 \(D_i\) 包含整个已合并组件。两端都在根内或根外时，当前根质量增量为零。故条件期望确为 \(pQ_i\)。在可数原图上，每条实际连接路径有限，且 \(A_i\le W<\infty\)；非负求和和有界质量极限给出
\[
 A_{\rm gap}=V^{-1}E_{\bar P}(A_\Omega^2-W_K^2)
 =\frac pV\sum_i E_{\bar P}Q_i.
\]
非负 pre-color 密度 j 可保留在每个积分内，无界 j 先单调截断。该等式并未支付右端；它准确表达了原未付补边成本。[ER1–3]

## 3. TR：树颜色费用正确，三臂放大必须保留

给定完整 \(\mathscr D\)，枚举 raw 组件 \(K_0,K_1,\ldots\)，质量 \(x_i=W_{K_i}\)，\(\sum_i x_i=W\)。以 \(m_{ij}\) 表示原边接口数，定义
\[
 b_{ij}=1-(1-p)^{m_{ij}},\qquad r_{ij}=b_{ij}/2,\qquad r_{ii}=0.
\]
有限树 T 上的颜色相同概率是 \(2^{1-|V(T)|}\)，不同接口的补边硬币群互不相交。因此所有树边接口开放的条件概率为 \(\prod_{e\in T}r_e\)。这不把带环商图改成独立 Bernoulli(r) 图。[TR1–3]

若 0、i、j 在最终图中相连，则某个有限连通子图包含它们，修剪树后有一个中点 v 与三条仅在 v 相交的简单臂；重复标记由空臂处理。对这些合法树取并集上界后，可再加入所有臂三元组的非负形式权重。新增的重叠臂权重无需、也不能解释为相应事件概率。以同点仅取空路的简单路和 \(S_{ij}\) 记
\[
 H_i=\sum_j S_{ij}x_j,\qquad
 \mathcal T_0=\sum_v S_{0v}H_v^2.
\]
非负求和给出
\[
 E[A_\Omega^2\mid\mathscr D]\le\mathcal T_0,\qquad
 0\le E[A_\Omega^2-W_K^2\mid\mathscr D]
 \le\min\{\mathcal T_0-x_0^2,W^2-x_0^2\}.
\]
允许 \(\mathcal T_0=\infty\)。空路项保证 \(\mathcal T_0\ge x_0^2\)；没有证明路径级数收敛，也没有使用未经证明的谱半径界。[TR4–7]

## 4. 后置观察：粗 GS2 与粗 GS3 有相同的趋零门槛

本节严格针对 [WPV] 已构造的原无限临界格完整法：J 固定为正，原 raw 根 \(K_0\) 非空且有限几乎处处，Gaussian 质量 \(x_0>0\)。不把本段推广到 raw 根可能占满全图的任意有限图。

无限连通格上有限 \(K_0\) 必有一条到另一 raw 组件 v 的原边。因此 \(r_{0v}=r_{v0}\ge p/2\)。在 \(\mathcal T_0\) 中，v=0 的项至少为 \(x_0^2\)；该相邻 v 的项至少为
\[
 S_{0v}H_v^2\ge r_{0v}(r_{v0}x_0)^2
 \ge (p/2)^3x_0^2.
\]
故令 \(c_p=(p/2)^3>0\)，有逐样本的
\[
 \mathcal T_0\ge(1+c_p)W_K^2.
\]
这个固定放大来自 TR 允许的额外重叠臂，未被原实际增量强制产生。

现在采用 GS 的确定有限 \(\Gamma_R\ge1\) 和实际 pre-color 门 \(G_R\)，其门内条件是 \(\mathcal T_{0,R}\le\Gamma_R W_K^2\)。写
\[
 a_R=\lambda_{B,R}^2/V_R,\qquad
 d_R=(W_R^2/V_R)P(G_R^c),\qquad
 L_R=2(\Gamma_R-1)a_R+d_R.
\]
若 GS2 **最后一行的粗数值费用** \(L_R\to0\)，由 \(V_R\le W_R^2\) 得 \(P(G_R^c)\le d_R\to0\)，故最终 \(P(G_R)>0\)。上面的逐样本下限与确定性 \(\Gamma_R\) 迫使最终 \(\Gamma_R-1\ge c_p\)。于是 \(a_R\to0\)，而 GS3 的粗费用满足最终
\[
 2\Gamma_R a_R+d_R=L_R+2a_R
 \le (1+c_p^{-1})L_R\longrightarrow0.
\]
反向蕴含由非负性直接成立。因此，如果 GS 原文中“GS2 较弱费用只给 gap、还需原 raw 项”专指最后一行粗费用，它在这一无限临界适用域内没有提供严格更弱的趋零判据。原不等式仍正确；需保留这项解释上的收紧。**本段没有证明 GS2 的粗费用趋零，也不把同一推论施加给 GS2 第一行的精细实际期望预算。** 后者保留门内 \(W_K^2\) 与门事件的联合性，并非 L_R。[GS2–3；本次后置推导]

## 5. 支持内的有限校准：三臂上界不是实际 gap 的等价重命名

取正 J 的两点自由图，非负源权 \(w_0=x_0>0,w_1=0\)。原双先验支持 \(a=b=x=y=0\)，并且 \(n_1=n_2=0\) 是原流法下的正概率完整 pre-color 原子。该原子有两个 raw 组件，\(r=p/2\)，并有 \(S_{00}=S_{11}=1\)、\(S_{01}=S_{10}=r\)。于是 \(H_0=x_0,H_1=rx_0\)，从而
\[
 \mathcal T_0=x_0^2(1+r^3)>x_0^2.
\]
无论补边是否成功，外点质量为零，所以实际 \(A_\Omega=x_0\)，条件实际 gap 恒为零。这是原支持内的有限非负权校准，指出形式预算可能严格过大；它不是临界 Gaussian 反例，不使用数值枚举或程序。

## 6. 真正未付项与来源边界

GS 正确保留原法的门外费用 \((W_R^2/V_R)P(G_R^c)\)。[WPV25] 结合原有限源 [GM5–6] 给出的 \(E_P W_K^2\le2\lambda_{B,R}^2\) 并不支付 raw 路径和或门概率；这里用的是 original finite-source 合同，不是 GM 的 IIC 根矩。对实际非负 pre-color j，ER/TR 可带 j 积分，但 GS 中必须保留 \(E[jW_K^2]\)、\(E[j1_{G_R^c}]\) 等真实联合成本，不能换成未选中均值或把均值相乘。[WPV25；GM5–6；GS]

未选中的 \(t_R=E_{\bar P}A_\Omega^2/V_R=\delta_R+3\upsilon_R/2\) 使用 [WPV] 已有 marked-output 身份；不因此得到 full-record 密度替换或所选 j 的同一费用。原停止、source schedule、尺度族以及其他 selected 响应/κ 接口均未由本检查闭合。新门条件仍是充分但可能很强的真实 raw 几何输入；没有把它描述为原始问题已经解决。

ER/TR/GS 新探索的唯一作者为 activation；root 的本轮角色是问题与导航。第 4–5 节由本检查者在原探索冻结后手工形成，尚无正式独审，不追记给原作者、WPV/GM、PRA/FCL 或先前文案核对。WPV/GM 的作者归属属于各自 peer 来源，不因同名 `/root` 记为当前 parent 作者。EIV 与旧 VAR 对象本轮仅核字节；不继承其作者账中的语义读域。数学程序、收到 helper 正文阅读/执行/import、Git CLI、远端写入、旧件及其他 unit 修改均为 0。

### 直接对象索引

- [ER]、[TR]、[GS]：activation/augmented-root-excess-exploration 的 01、02、03 冻结主文，精确本地路径和五身份在本账。
- [WPV]：peer 3.3.3 `work/whole-pool-response-and-colored-fk-variance.md` 与完整匹配 review；固定 ref `69c71f2f5087ef28f44d57ad1076c1857f3cda98`。
- [GM]：peer 3.3.3 `work/gaussian-root-mass-in-the-original-current-iic.md` 与完整匹配 review；固定 ref `76ceb465a295f60f4cd03e9441ae3df6f8499cb2`。
- 四件规范来源均已通过 GitHub connector 的完整 base64 正文回取，与本次亲读副本逐字比较。完整结构化回执保存在 `connector-receipts/`；传输空白去除仅用于严格 base64 解码，不改变来源字节。
