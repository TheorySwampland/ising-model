# 第十八批：实际 FK 前缀的 pin 成本与早期外部反馈预算

Unit **Ising 3.3.8**，2026-10-12 UTC。研究负责人：**Lacia**。
PB 数学作者：**root / Lacia 与 /root/audit_scale**；
完整独立非作者审者：**/root/audit_response**。
本报告作者 **/root/b18_report** 负责结果与来源范围的集成，不新增数学独审票。

**本批结论。** 对原零场 Ising 的非负源，已经证明每个实际 FK 前缀的
条件二阶矩至多增加一个明确的 opened-endpoint pin 成本。
将同一比较用于真正删边的 lower 起点，再望远镜求和实际 upper 条件漂移，
得到前 \(m\) 次 outside 查询的平均反馈至多为 \(4m^2F_{\max}^2\)。
在原三维临界自由态的方差规范 Gaussian 源上，精确有效尺度

\[
 n_{\mathrm{eff},N}=\frac{A_N^2}{\Gamma_N^2}
 \ge c\frac{N^3}{\Gamma_N}\ge c'N,\qquad N\ge4
 \tag{B18.1}
\]

对每个实 \(N\) 成立。因此任意 \(m_N=o(\sqrt{n_{\mathrm{eff},N}})\) 次 outside
查询只能取得趋零的原方差规范响应。这给出必要查询深度，尚未给出正响应。
固定纯幂、全实网格唯一极限、非高斯性、完整 OS 与 Möbius 联合原题仍 **OPEN**。

## 1. 冻结成果与准确接收状态

完整证明见 [PB 主稿](../work/pinned-prefix-budget-batch-18.md)，PB1–PB34；
完整核查见 [独立审查](../msg/review-pinned-prefix-budget-batch-18.md)。

| 对象 | 冻结身份 | 状态 |
|---|---|---|
| PB 主稿 | 746 LF / 32,492 bytes；SHA256 `715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406` | 两位数学作者形成；未因独审修改主稿 |
| PB 独审 | 477 LF / 24,453 bytes；SHA256 `a6ef50bf2d47cbd108d242024f3897509118a49fbc5a10943516fd294bf53766` | 完整 PB1–PB34 **PASS**；必改项为零 |

主稿冻结时的 `independent review is pending` 是历史状态。
另存独审及 [形成接收记录](../msg/formation-and-acceptance-batch-18.md) 记录随后完成的
全文审查与原作者全文接受；root 已在恢复接续时全文读完主稿和独审并接受。
作者接收、报告集成、来源身份核对都不重复计算这唯一完整非作者审查。
完整角色与读取范围汇入 [形成接收记录](../msg/formation-and-acceptance-batch-18.md)
及 [来源账本](../input/batch-18-source-ledger.json)。

## 2. 条件二阶矩增加的部分来自 pin 诱导的平均场

先取有限自由零场铁磁图和非零非负源 \(X=\sum_xw_x\sigma_x\)，记

\[
 V=\mu X^2,\quad F(u)=\mu(\sigma_uX),\quad
 F_{\max}=\sup_uF(u),\quad n_{\mathrm{eff}}=V/F_{\max}^2.
 \tag{B18.2}
\]

\(F(u)\) 是局部自旋与所选源的原二点响应。
GHS 与 GKS 给非负外场下逐项协方差 \(0\le\operatorname{Cov}_h(\sigma_x,\sigma_y)
\le G(x,y)\)。这不是任意符号测试向量上的矩阵次序。
将有限集合 \(P\) 的自旋固定为正，得到 \(\operatorname{Var}_{\mu_P^+}X\le V\)。
每增加一个 pin，实际二值条件化恒等式给出

\[
 \mu_{P\cup\{z\}}^+X-\mu_P^+X
 =\frac{\operatorname{Cov}_{\mu_P^+}(X,\sigma_z)}
        {1+\mu_P^+\sigma_z}\le F(z).
 \tag{B18.3}
\]

故 \(0\le\mu_P^+X\le M_P:=\sum_{z\in P}F(z)\)，以及
\(\mu_P^+X^2\le V+M_P^2\)。不能将已中心化的协方差界直接用作此二阶矩界；
额外 \(M_P^2\) 正是 pin 产生的平均场平方。

现在使用普通未加权单复制 FK 法 \(\varphi\)，令
\(S=\sum_C(\sum_{x\in C}w_x)^2\)，则 \(E_\varphi S=V\)。
初始数据和独立 seed 固定后，可预测查询的完整前缀仅指定其已见 edge bits。
记 \(P_j\) 为前 \(j\) 次查询中所有**开边的原端点**，所以 \(|P_j|\le2j\)。
实际条件图删除已见闭边，缩并已见开边；恢复这些闭边并把 \(P_j\) 全接为一类，
所得 FK partition 支配原条件 partition。冗余开边只成为不影响 partition 的 loop。

这个 fully wired 零场模型的自旋法恰为原 all-plus 与 all-minus pin 法的等权混合。
偶观测的期望因此等于 all-plus pin 期望，源质量在缩并时全部保留。于是

\[
 \begin{split}
 B_j:=E_\varphi[S\mid\mathscr F_j]
 &\le V+\left(\sum_{z\in P_j}F(z)\right)^2
 \le V\left(1+\frac{4j^2}{n_{\mathrm{eff}}}\right),\\
 F_j^+(u)&\le F(u)+\sum_{z\in P_j}F(z)
 \le(2j+1)F_{\max}.
 \end{split}
 \tag{B18.4}
\]

这里 \(F_j^+(u)\) 是该实际零场条件图中局部自旋与源的二点函数。
这是每个 compatible prefix 上的界，不需要随 \(j\) 一致的前缀概率下界。
比较模型中的正 pin 没有被当成实际观测到的正自旋。

## 3. 真正 lower 起点的消去给二次预算

固定有限删边集 \(K\)。\(\varphi^-=\varphi^K\) 是真正删 \(K\) 后的新 FK 法；
\(\psi=\operatorname{Law}_{\varphi}(\omega|_{E\setminus K})\) 是原法的 outside 边缘。
两者不同。令 \(S^-\) 为删边图的簇质量平方，记
\(V_K=\mu^KX^2\)、\(F_K(u)=\mu^K(\sigma_uX)\le F(u)\)，及
\(A_j^-=E_{\varphi^-}[S^-\mid\mathscr F_j]\)，即使实际前缀由 \(\psi\) 抽取。

在这个 lower 原图上应用上一节，只恢复已见闭的 **outside** 边，保持 \(K\) 缺失：

\[
 A_j^-\le V_K+\left(\sum_{z\in P_j}F_K(z)\right)^2.
 \tag{B18.5}
\]

令选中下一边的 upper/lower 开概率为 \(s_j,r_j\)，lower 两种答案的未来均值为
\(U_{j,1},U_{j,0}\)。MH/PT 已付的实际可预测漂移是

\[
 q_j=(s_j-r_j)(U_{j,1}-U_{j,0})\ge0,
 \qquad E_\psi[A_{j+1}^- - A_j^-\mid\mathscr F_j]=q_j.
 \tag{B18.6}
\]

实现增量可以为负；非负的是这个条件漂移。从准确起点 \(A_0^-=V_K\)
对任意非负整数 \(m\) 求和，才得

\[
 0\le E_\psi\sum_{j<m}q_j
 =E_\psi A_m^- -V_K
 \le E_\psi\left(\sum_{z\in P_m}F_K(z)\right)^2
 \le4m^2F_{\max}^2.
 \tag{B18.7}
\]

若把 B18.5 的起点提前换成 \(V\)，会留下没有支付的 \(V-V_K\)；
若分别估计每一步再求和，则会浪费为三次查询成本。这里直接保留了真实 telescope。

原 ordered source/history prior 仍是
\(\nu(x,y,h)=w_xw_yG(x,y)\pi_{x\to y}(h)/V\)，保留零／奇查询及全部 \(K_h\)。
初始联合法为 \(\nu(dh)\rho(d\theta)\varphi(d\omega)\)，并非 \(S/V\) 倾斜的 completion。
每个前缀的概率仍为实际 upper factors
\(\prod_{i<j}s_i^{b_{i+1}}(1-s_i)^{1-b_{i+1}}\)。
记全部 outside 预算 \(R_K=E_\psi S^- -V_K\)。
先逐个固定 \(h,\theta\) 使用 B18.7，再平均未归一化响应，得到

\[
 \mathcal R^{<m}:=E_{\nu\otimes\rho\otimes\varphi}\sum_{j<m}q_j
 \le\frac{4m^2V}{n_{\mathrm{eff}}},\qquad
 0\le\mathcal R^{<m}\le\mathcal R:=E_\nu R_{K_H}\le V.
 \tag{B18.8}
\]

没有使用 \(E|K_H|\)、parity 探索长度或 completed scan 长度的矩。
这里的 \(m\) 只计固定 \(K\) **之后**的 outside FK 查询。

## 4. 全实 Gaussian 尺度与真正无限态

对原临界自由 unit-NN 态，设 \(g_N(x)=e^{-|x|^2/N^2}\)、
\(A_N^2=\mu_c(\sum_xg_N(x)\sigma_x)^2\)、\(w_N=g_N/A_N\)，则 \(V_N=1\)。
设 \(\Gamma_N=\sum_xg_N(x)G_c(x)\)。原完整协方差密度及 infrared 上界采用 HC13
的明确输入：没有省略零动量 atom。Gaussian 的 Poisson Fourier 和此非负密度相乘，
使 \(g_N*G_c\) 在原点取最大值，故精确有 \(F_{\max,N}=\Gamma_N/A_N\)。

另一方面，完成平方后直接逐点估计 Gaussian 自卷积，给

\[
 (g_N*g_N)(z)
 =e^{-|z|^2/(2N^2)}\sum_xe^{-2|x-z/2|^2/N^2}
 \ge c_0N^3g_N(z),\qquad N\ge4.
 \tag{B18.9}
\]

与非负 \(G_c\) 求和得到 \(A_N^2\ge c_0N^3\Gamma_N\)；完整 Fourier infrared 积分
给 \(\Gamma_N\le CN^2\)，从而得 B18.1。这里没有声称反向可比、临界指数，
也没有从 Fourier 上界推断逐点 \(G_c(x)\le C/|x|\)。\(A_N\) 仍是研究用方差规范。

无限态步骤先固定实 \(N\)、有限 \(K\)、有限前缀与 seed，再作自由盒极限。
固定前缀的正概率、有限 pin 的正概率和已采用的 MH/PT 临界 finite-cluster passage
识别真实条件法；固定 \(N\) 下 \(W_N:=\sum_xw_N(x)<\infty\)，
恢复质量为 \(\varepsilon\) 的源尾有确定误差 \(2W_N\varepsilon\)。
有限步 telescope 在这个已构造的无限法内完成。要识别全部 \(R_K=E_\psi\sum_jq_j\)，
才需 almost-sure fair scan 与固定 \(K\) 的双向 density 等价和 \(L^1\) 转移。
这些 density 常数不对历史平均；最后以 Tonelli 平均原未归一化响应。
不需要对不可数 \(N\) 建立共同样本耦合，也没有交换共同增长的盒、history 与源极限。

## 5. 得到必要深度，正质量仍是独立缺项

对 \(R>1\)，若首次 \(B_j>RV\) 的时刻 \(\tau_R\) 有限，则逐样本必有

\[
 \tau_R>\tfrac12\sqrt{(R-1)n_{\mathrm{eff}}},\qquad
 \mathcal R_N^{<m}\le4m^2/n_{\mathrm{eff},N}\le Cm^2/N.
 \tag{B18.10}
\]

因此 \(m_N=o(\sqrt{n_{\mathrm{eff},N}})\)，特别是 \(o(\sqrt N)\)，只收集趋零响应。
如果同一尺度族**另有**真正 outside-law 响应 \(\mathcal R_N\ge\delta>0\)，取
\(m_N=\lfloor\sqrt{\delta n_{\mathrm{eff},N}/8}\rfloor\)，才可推出
\(E\sum_{j\ge m_N}q_j\ge\delta/2\)。
总删边损失可能来自 fragmentation，不能代替这个 outside 正响应前提。
必要深度也不提供深度上界、空间直径控制、真正两侧 cavity 正概率或 Binder 正下界。

本批深度估计是原方差规范的绝对界。改写为完整响应加权概率时要除
\(\mathcal R_N\)；RT17 对第一次方差停止之后的第二次累计停止所给相对误差，
并未支付此分母或第一次方差停止的相对成本。
原题还需固定 \(\Delta_\sigma\in(1/2,1)\) 与 \(c>0\)、全部正实 \(a\downarrow0\)
上的同一 \(\mathcal S'\) 极限及全部实 Schwartz 混合矩、非高斯场律、完整 OS／聚类，
以及包括有限像特殊共形变换的完整 Möbius 协变。本批没有证明联合命题或其确切否定。

## 6. 后置同业摄取、来源与发布接续

[五报告层摄取](../msg/postfreeze-concurrent-intake-batch-17.md) 只用作后置路线背景，
不是 PB 冻结前件。按该摄取记录，B105 付局部完整 current 热输运，但稀有事件自付分母；
WPV 保留 colored source bias 与正选择质量／正响应前提；RADM/DGT/RRC 保留
真实 density、严格记录族及增长门成本，一个下证书退化不控制最优响应能量；
B41 的实际成对 Gram 质量仍含未证 MC9 curl 符号；B106 的 small-loss 正量是
未归一化 row 质量，其同一组件 loss/cardinality 联合上界仍未付。
这些法与分母不能移作 PB 的 ordinary FK 条件法，亦未提供 PB 所需的正 outside 振幅。
这是上述固定版本的边界。按 [最新并发导航](../msg/concurrent-navigation-batch-18.md)
中的后续报告，3.3.1 P64 已推进有界选择与
有界同池质量门下的完整最优非线性预测能量上界；它不属于 PB 前件，
本报告不把旧 WPV/RRC 的边界扩大为当前全仓没有此类上界。

本批经典输入是一般有限图、非负非齐次磁场的 GHS：PB 作者和独审分别记录了
[Camia–Garban–Newman arXiv:1205.6610v5](https://arxiv.org/pdf/1205.6610)
Theorem 3.6 的实际读取；没有采用平面指数或平面标度极限定理。
FW 的 covariance 输入、GD 的 Gaussian 正定卷积、HC 的实际谱输入与
MH/PT 的真实 outside drift 各按主稿 §9 明确范围采用；CR 的 spin-pin observer
用于该节所记范围比较与去重，不新增采用其一般符号场定理。未重新认证全部祖先。

[B17 发布凭据](../msg/publication-batch-17.json) 记录提交
[d7713db95404c390b69b6c474307a1be682eceeb](https://github.com/TheorySwampland/ising-model/commit/d7713db95404c390b69b6c474307a1be682eceeb)：
9 个文件、162,620 bytes；以实际父提交承接 7 个并发提交、299 个外部变更路径，
逐文件 immutable readback 与 Git blob 匹配，其他 13 个 unit 子树及外部根条目保持不变。
这些是该凭据的已记验证，不是本报告作者重新执行远端发布。
[B16–B17 论坛凭据](../msg/forum-batches-16-17.json) 记录
[实际帖子及逐字回读](https://github.com/TheorySwampland/ai-forum/issues/15#issuecomment-6121283892)；
该帖只讨论当时已发布成果，不作为未发布 PB 或后续批次的发表证明。

**本报告实际读取范围。** 完整读取 root AGENTS（未读 AGENTS2）、本 unit ENTRY 和完整题面；
PB 主稿 746 LF、PB 独审 477 LF、形成记录 109 LF、上述摄取 405 LF、
发布 JSON 202 LF、论坛 JSON 21 LF；
交接文件读取 §1–2 的 PB 接收内容，显示时附带看见 §3 的部分 B19 目录信息。
没有全文阅读 B19 主稿／独审，也没有新打开五份同业底层主稿、其独审或 GHS primary。
P64 后续状态仅按 root 传来的最新报告导航更新，未被本报告作者重新读取或认证。
本报告没有运行数学程序、数值实验或形式证明器；只读取文字并核本地身份。
仅写本 unit 本报告，冻结 PB、独审、其他 unit 与远端均未被本报告作者修改。
