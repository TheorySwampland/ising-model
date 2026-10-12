# 第三十六批：普通障碍的自适应选窗局部组成与统一计数比较

日期：2026-10-12 UTC。Unit：**Ising 3.3.10**。**唯一完整独审已采用；双方完整接收审票，最终三文档及交接记录已由 root 全文接收；B36 发布待实际执行。** 完整原始问题：**OPEN**。

本批完成的 [APW 主稿](../work/adaptive-protected-windows.md) 将 POP35 的确定窗口概率结论推进为同一样本上同时控制整个几何窗口族的事件。轴平行矩形允许在观察障碍后选择，只要它包含指定的确定内立方窗，并对该内窗已被命中进行条件化。固定中心的立方窗／欧氏球窗有相应的共同事件。另一个不需内窗命中条件的结论是：在全部外窗内矩形上，保护锚点数与固定容量系数乘占据点数的差，除以 \(R^2\) 后在 \(L^2\) 中一致趋零。

这些结论已经唯一非贡献者 reviewer **/root/native_response_continuation** 的完整独审确认为 **scoped PASS，零数学 R1**。Root 与本作者分别在 **21:35:55 UTC** 和 **21:36:00 UTC** 前实际全文接收201-LF 审票及251-LF handoff，均接受全部范围，接收增加零独审票。Root 已完成主稿两段状态采用及导航整合，并在 **21:52:47 UTC** 前实际全文接收报告149 LF、scope79 LF、source1881 LF及文档 handoff171 LF；这是文档采用，不是另一份独审。

## 1. 实际普通障碍与固定保护图样

普通 walk 每条有向最近邻边的跳率为一，\(g=(-\Delta)^{-1}\)、\(\gamma=g(0)\)。在每个固定 \(u\) 使用真实普通障碍边际
\[
 P(\mathcal O^u\cap F=\varnothing)
 =e^{-u\operatorname{cap}_g(F)},\qquad F\subset\mathbb Z^3\text{ finite}.
\]
容量为非负概率 charge 的最小 \(g\)-能量的倒数。这里没有改变 out-flux 定标，也没有把相关轨迹的并集替换为独立点删除；见 APW1 和 [POP35](../work/protected-obstacle-patterns.md)。

固定非空有限图样 \(B\subset\mathbb Z^3\setminus\{0\}\)，要求
\[
 \kappa_B=\operatorname{cap}_g(B\cup\{0\})-\operatorname{cap}_g(B)>0,
 \qquad d_B=\gamma\kappa_B\in(0,1].
\]
严格增量是实质前提；含零点全部六个最近邻的图样不满足它。固定 \(\alpha>0\)、\(0<\delta<T<\infty\)，取全部实数尺度 \(R\to\infty\) 和 \(u=\alpha/R\)。令
\[
 Y_x=\mathbf1_{\{x\in\mathcal O^u\}},\qquad
 X_x^B=\mathbf1_{\{x\in\mathcal O^u,\ (x+B)\cap\mathcal O^u=\varnothing\}},
 \quad Y_J=\sum_{x\in J}Y_x,\quad X_J^B=\sum_{x\in J}X_x^B.
\]
图样顶点的空缺始终相对于整个 \(\mathcal O^u\)，包括落在窗口 \(J\) 外面的顶点。每个固定尺度的全部窗口使用同一个实际障碍；不要求不同尺度之间的共同耦合。APW2–4 固定这些对象。

## 2. 同一样本上的自适应窗口比例

记 \(Q_t=\{x:|x|_\infty\le t\}\)、\(B_t=\{x:|x|_2\le t\}\)。所有轴平行格点矩形
\[
 \mathcal J_R=\{J:Q_{\delta R}\subseteq J\subseteq Q_{TR},\quad
 J\text{ is an axis-aligned lattice rectangle}\}
\]
组成确定有限族。APW5 给出，对每个 \(h>0\)，
\[
 \boxed{\quad
 P\left(\max_{J\in\mathcal J_R}
 \left|X_J^B/Y_J-d_B\right|>h
 \ \middle|\ Y_{Q_{\delta R}}>0\right)\longrightarrow0.
 \quad}
\]
最大值位于概率内部；被条件化的确定内窗给每个分母同时提供正下界。APW6 和 Section 5 明确区分以下四种允许族：

| 被同时控制的窗口 | 预先固定且要求已命中的内窗 | 最大二阶矩的对数幂 |
|---|---|---|
| 全部 \(J\in\mathcal J_R\) | \(Q_{\delta R}\) | 6 |
| 全部 \(Q_t\)，\(\delta R\le t\le TR\) | \(Q_{\delta R}\) | 2 |
| 全部 \(B_t\)，\(\delta R\le t\le TR\) | \(B_{\delta R}\) | 2 |
| 两族 \(Q_t,B_t\) 同时，\(\delta R\le t\le TR\) | \(B_{\delta R}\) | 2 |

共同球内窗包含于两族的每个外窗。立方内窗可能只在球外的角落被命中，因此不能将最后一行的条件换成内立方窗命中。所有实数半径只产生有限多个不同格点集合，样本最大值可测。

任一依赖整个障碍、在相应条件事件上取值于允许族的可测规则，都由同一最大值事件控制；APW19 的错误概率对这些规则的上确界也趋零。可以同时处理一个固定非空有限图样族，并从障碍中联合选择图样和窗口，但图样族不能随 \(R\) 增长。APW20–21 还给出：对任意 \(0<r<2\) 和 \(c_0>0\)，在相同条件下，以趋于一的概率同时有所有允许窗口的 \(X_J^B\ge c_0R^r\)。

## 3. 最大值的实际费用与随机分母

置 \(a=\gamma^{-1}\)、\(b=\operatorname{cap}_g(B)\)、\(f=\operatorname{cap}_g(B\cup\{0\})\)，以及
\[
 d(u)=\frac{f e^{-uf}-b e^{-ub}}{a e^{-ua}},\qquad
 D_x=X_x^B-d(u)Y_x,\qquad Z_x=D_x-ED_x.
\]
POP16–19 已在实际相关障碍边际下证明 \(d(u)=d_B+O(u)\)、\(|ED_x|\le Cu^2\) 和
\[
 |\operatorname{Cov}(D_x,D_y)|\le\frac{Cu}{(1+|x-y|)^2}.
\]
APW9–11 对外立方窗 \(I_R=Q_{TR}\) 求绝对协方差行和，得到常数 \(K_{\alpha,T,B}\) 和任意确定实系数的估计
\[
 E\left|\sum_{x\in I_R}c_xZ_x\right|^2
 \le K_{\alpha,T,B}\sum_{x\in I_R}c_x^2.
\]
这一步不要求独立性或协方差非负，也不把从同一障碍选择的随机系数代入这个确定系数界。

APW12–17 完整证明了二进前缀分解和三个坐标的矩形分解。在每一个 dyadic 层，块分割整个补零数组，块和的二阶矩之和至多 \(K|I_R|\)。前缀最多使用每层一个块；一般一维区间每个长度最多两个最大包含块。三个坐标取积和逐层计数分别支付 \(\log^2(2+R)\) 与 \(\log^6(2+R)\)。补零只用于中心化变量；原均值统一以 \(Cu^2|I_R|\le CR\) 另计。因此
\[
 E\left[\left(\max_{J\in\mathcal W_R}|D_J|\right)^2\right]
 \le C\left[R^3\log^\lambda(2+R)+R^2\right],
 \qquad \lambda=2\text{ or }6.
\]

取 \(3/2<s<2\)。对相应确定内窗 \(K_R\)，POP20 的实际 walk-range／Poisson-thinning 证明给
\[
 \beta_R(K,s)=P\bigl(0<Y_{K_R}<(\delta R)^s\bigr)\longrightarrow0.
\]
该结果不需要 RWM32 匹配应用的额外 Ising 方差幅度前提。内窗已命中且不在这个坏事件时，所有允许窗都满足 \(Y_J\ge(\delta R)^s\)。APW18 的统一比例错误费用是
\[
 \beta_R(K,s)+C\left[R^{3-2s}\log^\lambda(2+R)+R^{2-2s}\right]\longrightarrow0.
\]
再用容量下界给出的 \(P(Y_{K_R}>0)\ge1-e^{-c\alpha\delta}>0\) 支付条件化。没有把分母替换为其均值，也没有给 \(\beta_R\) 虚构多项式衰减速率。

## 4. 不条件化的 \(R^2\) 计数比较

APW25–28 去掉共同内窗要求，直接比较计数而不作除法。实际 Green 平衡式给 \(z\ne0\) 的双点容量 \(2/(\gamma+g(z))\)，从而
\[
 \operatorname{Cov}(Y_0,Y_z)
 =e^{-2u/\gamma}\left[
 \exp\!\left(\frac{2u g(z)}{\gamma(\gamma+g(z))}\right)-1\right]
 \le\frac{Cu}{1+|z|}.
\]
对角由 \(\operatorname{Var}(Y_0)\le u/\gamma\) 控制。对外立方窗求和得到
\[
 E Y_{I_R}^2\le C\bigl[u^2|I_R|^2+u|I_R|R^2\bigr]\le CR^4.
\]
因此 \(|d(u)-d_B|Y_{I_R}\) 的二阶矩至多 \(Cu^2 E Y_{I_R}^2\le CR^2\)。令 \(\mathcal V_R^\square\) 是 \(Q_{TR}\) 内的全部矩形，\(\mathcal V_R^\circ=\{Q_t,B_t:0\le t\le TR\}\)，则
\[
 \boxed{\quad
 R^{-2}\max_{J\in\mathcal V_R^\star}|X_J^B-d_BY_J|
 \longrightarrow0\quad\text{in }L^2,
 \qquad\star\in\{\square,\circ\}.
 \quad}
\]
平方 \(L^2\) 误差至多 \(C[R^{-1}\log^{\lambda_\star}(2+R)+R^{-2}]\)。这些完整几何族中的任意可测选窗都继承此结论，即使它不包含确定内窗。这里没有推出两个计数测度各自的极限律，也没有推出任意子集上的 total-variation 比较。

## 5. 自适应删除集合的混合 plaquette 下界

对 \(B_{\rm mix}=\{e_1,e_1+e_2\}\)，POP 的实际 Schur 式证明 \(d_{\rm mix}>0\)。若 \(x\in J\) 是该图样的保护锚点，plaquette

\(\{x,x+e_1,x+e_1+e_2,x+e_2\}\)

含有 incident 于 \(\mathcal O^u\cap J\) 的删除边 \(\{x,x+e_1\}\) 和两端全局空缺的保留边 \(\{x+e_1,x+e_1+e_2\}\)。不同锚点给不同 plaquette。按原 MCD 定义，\(M(\mathcal O^u\cap J)\) 计数整个格点中的全部方向混合 plaquette，不要求它完全位于窗口中。APW23 因而逐样本、对每个有限 \(J\) 给出
\[
 X_J^{B_{\rm mix}}\le M(\mathcal O^u\cap J).
\]
同一比较适用于从该障碍选出的 \(J\)。在 Section 2 的正确内窗条件下，APW24 给所有允许窗口的 \(M/Y\) 同时至少为 \(d_{\rm mix}-h\)，以及 \(M\ge c_0R^r\)，失败概率趋零。这里只是下界；没有宣称 \(M/Y\to d_{\rm mix}\) 或 \(M\) 对删除集合单调。

## 6. 精确初冻、来源与审后采用

APW 初冻主稿及其原始镜像为 **33,120 B / 403 LF**，blob **1c8c0aeb5ef1b1e398323bd6194bcc664cd2b1bc**，SHA256 **a292f476422f6109cd1c87628db082f2180bce8961b4d7376eb646bac54842ff**。写作者 /root/protected_patterns_continuation 实际一次完整读回全部 403 LF、Sections 1–10、APW1–28 及未编号论证，完成钟为 **21:19:02 UTC**；193-LF 初始来源记录及108-LF 冻结记录亦已全文读回。

两位作者完整接收独审后，root 只改 canonical APW 的 LF3、403 状态段；现为 **33,764 B / 403 LF**，blob **2e5274385581813f9e18c10f268e58405f786ab3**，SHA256 **e276a0a005034a77150f30b92e8f1009c15cbb285f21088a897f4b4c80cf6025**。本作者实际完整读取44-LF 状态映射及 canonical 两个新段，并验证逆替逐字节恢复初冻；受审数学零改动，镜像与审票保持原字节。本作者在 **21:47:29 UTC** 前亦完整接收 root 的73-LF 审后 receipt 和89-LF NAV 映射。三个当前导航文件的身份与映射一致，逆替各自恢复记录的已发布 B35 身份；这里登记完整变化文本和身份核对，不冒称重新读过三个巨大导航文件全文。

两位形成贡献者是 **/root** 与 **/root/protected_patterns_continuation**。Root 提供 covariance-row-sum／dyadic 最大值路线、共同内窗条件核对及不条件化计数比较路线；续写作者完成覆盖、补零、层分割、分母与选择规则、混合几何和实际双点二阶矩的完整推导。Root 的完整作者侧接收记录确认其实际读了主稿 LF1–205、206–403 和完整193-LF／108-LF 记录，完成钟为 **21:24:11 UTC**。这是形成作者接收，增加零独审票；没有数学修补。

直接数学来源是完整读过的 POP35 受审初冻 **32,480 B / 417 LF**，blob **5d15c7e849f7b81e7a7d6b2fb128aeb8924d2205**。其唯一独审已 scoped PASS，零数学 R1；续写作者实际完整接收180-LF 审票及293-LF handoff 的完成钟为 **21:13:49 UTC**。此后 canonical POP 为 **33,141 B / 417 LF**，blob **1749623bf86b0bf5f66ba081333f0117eec577f5**；本作者已完整读过44-LF exact-status record 及两个新状态段，验证只有 LF3、417 改变，逆替逐字节恢复受审初冻。数学不变。这是“完整旧稿＋全部状态差”的覆盖，不伪称一次新读最终 POP 全文。

本稿初冻的 pending-source-publication 标签保留其历史时点含义。B35 已按 [实际发布回执](publication-batch-35.json) 发布在 **9ddfb129d5ff93f3c217e2757c9c1e8d7ab7ea83**：提交时间21:34:11 UTC，root 精确 main 回读21:34:24 UTC。本作者实际完整读过18-LF 回执，并于21:36:00 UTC完成来源注册；这不是本作者独立做过远端回读的声明。来源、完整必要的形成／冻结／接收记录及剩余状态见 [batch36-source](../input/batch36-source.json)。

B36 唯一 [完整独审](../msg/batch36-adaptive-protected-windows-review.md) 为 **29,910 B / 201 LF**，blob **f75c5e71644ad5f35a9b4e5337aad61db974ada4**，SHA256 **85e6e7447d3a65d5aacfbeab0f1043e16ac4c8e63234d438b61e8c29a821b5b3**。完整 handoff 为 **12,003 B / 251 LF**，blob **c744fda416dcd25dc0e5e26eee70562c20eb5763**。审者实际全文读过 APW403、直接 POP417、早前 POP 审票180、形成 checkpoint59 和来源／冻结记录193／108 LF；没有将单独 B35 handoff、RWM／NCO／MCD 或外部 primary 论文改称本次新全文阅读。审票覆盖全部 APW1–28 及未编号论证，未请求数学修补。唯一新增 B36 数学票为 **1**；来源审票、作者接收及 root 的形成核对均增加零票。

## 7. 保留的接口与发布边界

比例与增长结论要求在相应已命中的确定内窗上条件化，不能换成所选窗口只是非空，也不包含内窗未命中时的 first-hit 选择。矩形有明确几何限制；固定有限图样族不能增长。不同尺度无共同概率一事件；没有任选时刻定理或额外独立性。非条件化计数比较移除了内窗条件，但没有将比例结论扩展到全部子集。

全部新结果属于实际普通障碍的局部几何和计数。它们没有改变 Ising 源、原 vacuum、标记 current、fresh FK 或删图法，没有建立 retained covariance-loss 上界、Gaussian-normalized response floor、native capacity 幅度或宏观 Ising 正响应。固定纯幂、全部实网格非子序列场与 Schwartz 混合矩极限、非高斯性、完整 scalar OS／聚类、平滑分离 correlators 和完整有限像 Möbius／SCT 协变仍 **OPEN**。

当前完整主稿、唯一 scoped PASS、双方完整审后接收、B35 来源发布注册及 root 的主稿状态／导航整合均已发生。文档作者已实际全文读回并冻结本报告149 LF、采用范围79 LF与来源账1881 LF，完成钟 **21:50:57 UTC**，并全文读回171-LF handoff。Root 随后实际全文读取三件精确最终文档及该交接记录，完成钟 **21:52:47 UTC**，接受完整范围；当前仅同步状态说明与来源账的真实接收记录，数学零改动、零新独审票。B36 不可变 commit、远端回读及发布回执仍待实际执行，不预填成功。本作者没有执行 NAV、其他 unit 或远端写入。
