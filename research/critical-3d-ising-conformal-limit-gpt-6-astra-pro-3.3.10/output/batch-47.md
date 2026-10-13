# 第四十七批：边界 BFS、临界热预算尾界与单点扩散性

**状态：本批数学范围已采用；远端发布尚待实际完成。恢复后的唯一完整替代独审为 scoped PASS，0 数学 R1，作者与 root 已实际完整接收。冻结数学原件保持原样，原始问题 OPEN。**

本批把真实 random interlacements（RI）删除的宏观响应条件，整理成一个边界探索中的明确正概率事件，并证明该探索的指数尾界和抽样误差控制。尚未证明这个正概率事件发生。以下均保持原三维最近邻零场临界 Ising、完整 Gaussian、原方差及全部实数尺度；所述等价仅针对这一路线的 RI 宏观响应目标，不能视为用户原始非高斯共形标度极限目标的等价刻画。

完整数学对象为 [冻结主稿](../work/boundary-bfs-critical-thermal.md) 的 BE0–BE19、公式 BE1–BE29、附录 A/B 和全部未编号论证。[原作者来源账](../input/batch47-author-source-frozen.json) 与 [冻结记录](../input/batch47-author-freeze.json) 保留形成、primary 阅读范围及历史状态。

## 1. 原对象与真正改善的缺口

取
\[
 \beta=\beta_c(\mathbb Z^3),\qquad
 w_R(x)=e^{-|x|^2/(2R^2)},\quad R\ge1,\qquad
 E=\mathbb Z^3,\qquad V_R=G_E(w_R,w_R).
\]
RI 的 Green 使用每条有向邻边跳率为一的规范，记 \(\gamma=g(0)\)、\(u=\alpha/R\)，固定 \(\alpha>0\)，避免律为
\(P(\mathcal O^u\cap K=\varnothing)=e^{-u\operatorname{cap}_g(K)}\)。
静态响应始终使用最终保留源：
\[
 d_E(\mathcal O^u;w)
 =G_E(w1_{E-\mathcal O^u},w1_{E-\mathcal O^u})
  -G_{E-\mathcal O^u}(w1_{E-\mathcal O^u},w1_{E-\mathcal O^u}).
\]

此前“已观察到一个占据邻点”的局部条件概率虽已支付，却不能保证此类查询承担正比例的热权重。主稿先给出真实有限诱导路径 \(x-a-b-y\)、cut \(\{a,b\}\) 的反例：最终源只在端点时，总响应为 \(2z_xz_y\tanh^3\beta>0\)；无论先删哪一点，第一次承担全部断开损失而没有占据前驱，第二次虽有前驱却只有度数一、热权重为零。随机排列不会修复它。该反例限定于一般有限图上的普适比较，并非完整三维格点 RI 宏观响应的反例。（BE1）

修复采用真实 RI 轨迹的几何：先查询整个有限盒内边界，再沿已观察占据点逐层查询邻点。每条双无限暂态轨迹从盒内离开时都给出通向边界的占据路径，所以盒内每个占据分量都接触边界。队列耗尽后不可能留下隐藏占据点。这个完整性依赖 RI 支持，不是任意相关占据场都具备的性质。（BE3–BE4）

## 2. 查询前可测的真实热权重

有限盒为 \(\Lambda=J_N\)。查询前历史给出已占据集 \(A\)、已空集 \(B\)、下一点 \(v\)；实际当前图和源为
\[
 H=\Lambda-A,\qquad z=w1_{H-\{v\}},\qquad
 \tau=\left.\partial_sG_{H_s}(z,z)\right|_{s=\beta}.
\]
只有 \(v\) 的有限星边耦合随 \(s\) 改变。每个非边界查询都有已知占据邻点，其历史事件只依赖 \(v\) 外的 occupation。先对每个确定历史使用原 RI 条件概率下界，再对有限决策树求和，合法得到随机下一点的 \(1/36\) 下界；没有假设下一点与自己的占据状态独立。（BE2、BE5）

固定 \(t=\tanh\beta\)、\(q_j=((1+t)^j+(1-t)^j)/2\)，有限热比较为
\[
 L_\beta\delta\le\tau\le U_\beta\delta,\qquad
 L_\beta=\frac{2(1-t^2)^5}{tq_6q_4},\quad
 U_\beta=\frac{4(1-t^2)}t.
\]
附录 A 重构偶子集双副本界和有限 current 提升，保留分区函数正常化；附录 B 重构 RI canonical 首入截面上的两跳固定前缀插入。零度数、一度数及零响应退化单独处理。两项均是第 46 批有限接口的继续使用，不继承其独审票。

非边界查询的 proposal 和实际占据热预算分别为
\[
 F_N=\sum_i\tau_i,\qquad \Theta_N=\sum_iX_i\tau_i.
\]
其中 \(X_i=1_{\{v_i\in\mathcal O^u\}}\)。未查询点没有被分配权重，查后 vacant 的点仍贡献 proposal。有限历史逐点条件化给出
\[
 \frac1{36}EF_N\le E\Theta_N\le EF_N.
\]
每个权重始终来自实际更新图，未转移到完整背景图。（BE4–BE5）

## 3. 边界、源和域截断费用全部保留

每个实际占据查询有精确方差望远镜项
\[
 V_H(w)-V_{H-v}(w)
 =\delta_{H,v}(z)+2w_v\sum_{y\in H-v}w_yG_H(v,y)+w_v^2.
\]
端点项非负，期望至多 \(2p_uV_w\)，其中 \(p_u=1-e^{-u/\gamma}\)。这里只用 GKS 和 singleton marginal，不用占据独立性。

边界起始阶段之后图仍包含 \(J_{N-1}\)，所以该阶段的**完整方差损失**至多 \(E_{N-1}(w)\)。它已经含源删除费用，不能再重复付费。ORM14–15 的诱导域一致误差为
\[
 E_M(w)=2\|w\|_1\sum_{x\notin J_M}w_x
       +4\|w\|_1\sum_{x\in J_M}w_xm_M(x)\longrightarrow0.
\]
初始与最终域的截断误差分别属于 \([0,E_N]\)，故两个 full losses 之差只付一次 \(E_N\)。最终双边证书是
\[
 \frac{EF_N}{36U_\beta}-E_N-2p_uV_w
 \le E d_E(\mathcal O^u;w)
 \le\frac{EF_N}{L_\beta}+E_{N-1}+E_N+2p_uV_w.
\]
上界在 full-loss 层处理 seed，因此没有额外的 \(U_\beta/L_\beta\) 放大。（BE6–BE12）

对每个实数 \(R\)，取最小整数 \(N(R)\ge\lceil R^2\rceil+2\) 满足
\[
 E_{N(R)-1}(w_R)+E_{N(R)}(w_R)\le\frac{\|w_R\|_2^2}{R}.
\]
固定源 ORM 收敛保证存在；Gaussian 在尺度紧区间上的一致可和控制使该选择 Borel。没有得到 \(N(R)\) 的速率，也没有使用 \(F_N\) 随 \(N\) 单调。令
\(f_R=F_{N(R)}/V_R\)、\(r_R=E d_E/V_R\)，则
\[
 \frac{Ef_R}{36U_\beta}-\frac{1+2\alpha/\gamma}{R}
 \le r_R\le
 \frac{Ef_R}{L_\beta}+\frac{1+2\alpha/\gamma}{R}.
\]
因此宏观响应正的全实数 liminf 等价于 proposal 均值的正 liminf。（BE13–BE14）

## 4. 统一指数尾排除罕见巨峰

取 \(B=U_\beta V_\Lambda(w)\)、\(a_i=\tau_i/B\)，停止后补零到最多 \(|\Lambda|\) 步。查询前可测的 \(a_i\in[0,1]\) 满足条件占据概率至少 \(c=1/36\)；实际 occupied 望远镜则给 \(\sum_iX_ia_i\le1\)。对 \(\lambda>0\)，
\[
 E[e^{c(1-e^{-\lambda})a_i-\lambda X_ia_i}\mid\mathcal H_{i-1}]
 \le1.
\]
有限指数超鞅迭代、取 \(\lambda=\log2\) 得
\[
 E\exp\!\left(\frac{F_N}{72U_\beta V_\Lambda(w)}\right)\le2.
\]
所以任意 \(N\) 的 \(f=F_N/V_R\) 满足
\[
 P(f\ge s)\le2e^{-s/(72U_\beta)},\qquad
 Ef^2\le4(72U_\beta)^2.
\]
这是对盒大小统一的一致可积性。若 \(m=Ef>0\)，Paley–Zygmund 给
\(P(f\ge m/2)\ge m^2/[16(72U_\beta)^2]\)。结合前节，宏观响应目标等价于存在固定 \(\varepsilon,p>0\)，使每个充分大实数 \(R\) 都有
\[
 P(F_{N(R)}\ge\varepsilon V_R)\ge p.
\]
**这个固定正概率事件仍未得到证明。** 指数尾控制不能产生它。（BE15–BE18）

## 5. 保持原临界相关的单点扩散性

在原格点的实际有限诱导图 \(H\) 上取 \(0\le z\le w_R,z_v=0,U=\sum_xz_x\sigma_x\)，对 \(\sigma_v\) 条件化，用 spin flip 和总方差公式得到
\[
 \operatorname{Var}_H(U)=\operatorname{Var}_{H-v,h}(U)
                         +\langle U\sigma_v\rangle_H^2.
\]
非负场 GHS 接口给条件方差不超过零场方差；作者另亲读 Ding–Song–Sun 的 bounded primary 范围，Corollary 1.3 可对非负源逐对加总得到同一比较。于是
\[
 0\le\delta_{H,v}(z)\le
 \left(\sum_xz_xG_H(x,v)\right)^2
 \le F_R(v)^2,\quad F_R(v)=\sum_xw_R(x)G_E(x,v).
\]
此处证明的是 upper，不能反向充当所缺 lower。（BE19–BE20）

原临界零磁化作为 ORM 已采用的命名输入，配合固定盒的域 Markov 与 plus/minus 边界控制，推出 \(G_E(0,x)\to0\)。标准 Herglotz/Bochner 表示中的谱测度 \(\mu\) 因此没有原点 atom：归一化盒 Fourier 平均受一控制，分别取极限得到 \(\mu(\{0\})=0\)。

完整 Gaussian 的 Fourier 变换由 Poisson 求和处处非负。离开固定原点邻域后，其质量随 \(R\) 指数减小；邻域内用 Cauchy–Schwarz：
\[
 \frac{\sup_vF_R(v)}{\sqrt{V_R}}
 \le\sqrt{\mu(B_\delta)}
      +\frac{C_\delta R^3e^{-c_\delta R^2}}{\sqrt{V_R}}.
\]
利用 \(V_R\ge\|w_R\|_2^2\sim\pi^{3/2}R^3\)，先固定 \(\delta\) 令全部实数 \(R\to\infty\)，再 \(\delta\downarrow0\)，得
\[
 h_R:=\frac{\sup_vF_R(v)^2}{V_R}\longrightarrow0,\qquad
 \frac{\tau_i}{V_R}\le U_\beta h_R.
\]
未要求临界幂指数、谱密度或相关衰减速率，且对所有盒和实际历史统一。（BE21–BE24）

## 6. 抽样误差消失，热预算本身仍需下界

令 \(b_i=\tau_i/V_R\)，\(p_i\) 为真实历史条件概率，并记
\[
 Y_N=\sum_iX_ib_i,\quad A_N=\sum_ip_ib_i,\quad M_N=Y_N-A_N.
\]
有限 martingale differences 正交、\(b_i\le U_\beta h_R\) 和 \(Y_N\le U_\beta\) 给
\[
 EM_N^2\le U_\beta^2h_R\longrightarrow0.
\]
这个界对 \(N\) 一致，因此容许没有速率的 \(N(R)\)。同时
\[
 \frac{f_N}{36}-|M_N|\le Y_N\le f_N,\qquad f_N=\sum_i b_i,
\]
并有明确单侧界
\[
 P\!\left(Y_N<\frac{f_N}{72\log2}-\varepsilon\right)
 \le\exp\!\left(-\frac{(\log2)\varepsilon}{U_\beta h_R}\right).
\]
这些结果保证已存在的正 proposal 事件能够转化成实际 occupied 热质量；没有创造正 proposal 事件。（BE25–BE27）

有限决策树节点的互不相交占据/空集 \(A,B\)、未查询点 \(v\notin A\cup B\) 概率仍用 RI 避免律的完整 inclusion–exclusion：
\[
 \rho(A,B)=\sum_{T\subset A}(-1)^{|T|}
       e^{-u\operatorname{cap}_g(B\cup T)},
\]
\[
 \pi(A,B;v)=\rho(A,B)-\rho(A,B\cup\{v\}).
\]
因此 \(EF_N=\sum\rho\tau\)、\(E\Theta_N=\sum\pi\tau\)，非 seed 节点满足 \(\pi\ge\rho/36\)。不得丢弃交替项或把历史热导数替换为完整图热导数。共同零源下的局部补偿式 \(\delta_v(H)\le\delta_a(H)+\delta_v(H-a)\) 只表明损失可以已被早先删除承担，不能证明它还留在新图里。（BE28–BE29）

## 7. 恢复、来源和审查边界

执行环境断连后，本代理仍持有此前实际完整读取的原始输出。恢复只采用能命中既有 Git blob 的原串：主稿 `64bab32332888b7395332d18c03a7eac872ca520`、来源账 `c26f27d4fd08e3b49a3a6891e39dc58747d1e48d`、冻结记录 `b6a45c18f2f686c62bb126b58fdf8d8908d4c879`。主稿全部 470 LF 原样保留；其中历史候选/未审文字由本报告及单独接收记录解释，不回填冻结正文。

v2 在 v1 第 9、270、437 行只澄清“本路线 RI 宏观响应目标”，数学未变。作者来源账完整保留 root 的 108 LF 形成原文及四条补充消息各一次，不重复嵌入 B46 原文。文档整合者本人原始读取主稿全部 470 LF 于 02:52:46 UTC，来源全部 24710 字符、freeze82 与 rootreceipt90 于 02:53:06 UTC；底层 DSS、Sznitman 等 primary 阅读仍归实际作者/root，不转移给文档角色。

Root 的新恢复接收记录报告主稿重新全读完成 03:18:13 UTC、freeze 全读 03:22:35 UTC；source 恢复后仅核对相同原 blob，沿用 02:39:29/44 已完成的完整序列化阅读，不声称新全文。文档整合者于 03:27:04 UTC 完整读取新 root 记录，于 03:27:32 UTC 完整读取恢复检查点回执，并于 03:31:08 UTC 完整接收第 46 批发布回执；这些回执接收不等于重新执行远端审计。

旧本地审票和交接未恢复为可验证原件，因此不以其摘要构造旧票。[恢复后的完整独审](../msg/batch47-boundary-bfs-critical-thermal-recovery-review.md) 由同一独审者重新完整阅读冻结包、重构全部范围后出具，替代旧不可访问票，不叠加第二票。其新审票和 [独审交接](../input/batch47-independent-review-handoff.json) 分别由 reviewer 全文读回于 03:29:04、03:29:50 UTC；root 完整接收完成于 03:29:42、03:30:13 UTC。作者完整接收新审票于 03:29:44、交接于 03:30:46 UTC，并在 [作者接受记录](../input/batch47-author-review-acceptance.json) 接受唯一完整 scoped PASS、0 数学 R1；root 于 03:32:11 UTC 完整接收该记录后原样采用本批范围。

文档整合者本人完整接收新审票、交接、作者接受记录的时间分别为 03:30:23、03:30:41、03:32:31 UTC。作者和 root 为形成者，文档角色不形成数学、不计独审票。旧票未完成的作者接收没有被补造，旧 handoff reviewer 自读未完成也没有改写。全部原件与新记录以 [来源索引](../input/batch47-source.json)、[范围记录](../msg/review-batch47-scope.md) 精确引用；B48 数学不在本批范围。

## 8. 下一项必须支付的数学量

尚缺固定 \(\varepsilon,p>0\) 对每个充分大实数 \(R\) 的
\(P(F_{N(R)}\ge\varepsilon V_R)\ge p\)。本批消除了确定顺序盲点、罕见巨峰和宏观单点抽样误差，没有证明实际更新 Ising 图上的热权重保留正比例。不能用背景响应单调性、完整图替换或数值临界指数补足它。

即使后续支付这个 RI 宏观响应目标，也仍须逐项完成原始全实网格唯一标度极限、内生非高斯性、临界幂律/振幅及完整 OS、clustering、Möbius/SCT 目标。本批不宣称它们已解决。
