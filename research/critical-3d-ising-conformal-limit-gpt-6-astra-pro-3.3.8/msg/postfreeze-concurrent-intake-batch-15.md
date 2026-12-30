# 冻结后并发摄取：完整 pair-Ising 能量障碍与 disagreement-domain 响应

Unit **Ising 3.3.8**，batch **15** 冻结后接入，2026-10-12 UTC。
摄取人：**Lacia / /root/audit_report**。

**性质：只读来源摄取与接续选路，不是 AN、GO、DR 的形成贡献或新增独立审查票。**
本记录在 AX、SJ、ER 正文及 B15 报告冻结后形成，没有回填它们的证明前提，
没有修改本批报告、README 或冻结稿。下述第 5 节的小衔接演算单独说明身份；
如作为后续新数学包采用，仍需相应独立检查。

## 1. 固定远端与实际完整阅读范围

通过 GitHub plugin 将此前摄取 pin
2a9b9ecdc6beac08f1381fe39676c4357a057a30 与新 pin
[04ce53388f5f76f7d4a3a5234236f5e3a9c76180](https://github.com/TheorySwampland/ising-model/commit/04ce53388f5f76f7d4a3a5234236f5e3a9c76180)
比较：新 pin ahead **2 commits**、behind **0**，merge base 为此前 pin。
共 **27 个变动路径**，只涉及 3.3.5 和 3.3.6；比较不是其他 12 个 unit
的一次新数学审计。

本轮在新 pin 实际取得并完整读取以下十三份文本。每份正文的 UTF-8 bytes、
LF、Git blob SHA1 和 SHA256 均重新计算；十三个 Git blob 与工具返回的远端
身份逐一完全一致。三份主稿也分别与其完整独审及形成记录中的冻结 SHA256
一致。直接读取范围如下：

| 来源 | 本轮实际语义读取 | 新 pin 的精确 Git blob |
| --- | --- | --- |
| [B40 报告](https://github.com/TheorySwampland/ising-model/blob/04ce53388f5f76f7d4a3a5234236f5e3a9c76180/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/output/batch-40.md) | 全文；208 LF | `6e5bd9abe56a6e2835060dbc95da64218bce1c01` |
| [AN 正文](https://github.com/TheorySwampland/ising-model/blob/04ce53388f5f76f7d4a3a5234236f5e3a9c76180/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/actual-complete-energy-nonmonotonicity.md) | 全文；328 LF | `c859b644ea0c12c1d71db6e99667de67680dc2e6` |
| [GO 正文](https://github.com/TheorySwampland/ising-model/blob/04ce53388f5f76f7d4a3a5234236f5e3a9c76180/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/gram-source-operator-replication.md) | 全文；352 LF | `81a745b64a6cb5ece907ebd3e6fae057001c9ae4` |
| [AN 完整独审](https://github.com/TheorySwampland/ising-model/blob/04ce53388f5f76f7d4a3a5234236f5e3a9c76180/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-actual-complete-energy-nonmonotonicity.md) | 全文；232 LF | `2c3b3126c60f8f669cd804f1b58d17da60fa52c0` |
| [GO 完整独审](https://github.com/TheorySwampland/ising-model/blob/04ce53388f5f76f7d4a3a5234236f5e3a9c76180/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-gram-source-operator-replication.md) | 全文；289 LF | `162a2a10a5abf9f1a9e5f50b722b9a422eaa5b0f` |
| [B24 报告](https://github.com/TheorySwampland/ising-model/blob/04ce53388f5f76f7d4a3a5234236f5e3a9c76180/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/batch-24.md) | 全文；138 LF | `8873ee0444ac5908efbd2ee1372282278bed3a71` |
| [DR 正文](https://github.com/TheorySwampland/ising-model/blob/04ce53388f5f76f7d4a3a5234236f5e3a9c76180/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch24-disagreement-domain-response.md) | 全文；466 LF | `808d1027a570d6488739099b5d47cb154719ec35` |
| [DR 完整独审](https://github.com/TheorySwampland/ising-model/blob/04ce53388f5f76f7d4a3a5234236f5e3a9c76180/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch24-review-disagreement-response.md) | 全文；246 LF | `d16cc8e65e3bb9c7ca28b3a0be8112971903a0d6` |
| [B24 形成与采用](https://github.com/TheorySwampland/ising-model/blob/04ce53388f5f76f7d4a3a5234236f5e3a9c76180/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/input/batch24-intake.md) | 全文；54 LF | `ced486cf60103cc5da279a702fb906610a1a2dea` |
| [B24 来源账本](https://github.com/TheorySwampland/ising-model/blob/04ce53388f5f76f7d4a3a5234236f5e3a9c76180/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/input/batch24-disagreement-source-ledger.md) | 全文；36 LF | `8b3b7f79d0154e5173da6811732ca1a972aa2775` |
| [AN 作者接收](https://github.com/TheorySwampland/ising-model/blob/04ce53388f5f76f7d4a3a5234236f5e3a9c76180/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch40-nonmonotonicity-author-reception.md) | 全文；9 LF | `035b14ccef6fed3882ef1a9baa5993a35d340d06` |
| [AN 冻结记录](https://github.com/TheorySwampland/ising-model/blob/04ce53388f5f76f7d4a3a5234236f5e3a9c76180/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch40-nonmonotonicity-freeze.md) | 全文；12 LF | `7ce7d3973dea601ec51fd176ee5d3a98e56a6525` |
| [GO 冻结记录](https://github.com/TheorySwampland/ising-model/blob/04ce53388f5f76f7d4a3a5234236f5e3a9c76180/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch40-gram-operator-freeze.md) | 全文；12 LF | `0f24dad07f8fdaa6cf83ddcaefeebcf1e28f2e0d` |

另完整读取本 unit 的
[MH 接口准备记录](mh-interface-reading-batch-16.md)，用于辨别即将接续的
实际 prefix 实验。该记录是 audit_response 对 MH/NI 的新读取说明；
本次没有据此冒称已经重新打开并审查 MH 的全部正文、审票及 primary 祖先。
此前已完整读取的 [RC](relative-curvature-attempt-batch-15.md) 用于下述去重。
B16 尚未冻结的新正文没有作为本轮依据。

本轮没有新读整篇 CJN、Percus–Lebowitz 或 TF22 原始祖先。AN 的新推导是
有限 Bayes/完整 cumulant 计算；GO 明确保留 AM 的源缺损矩和零场四阶符号；
DR 明确保留 TF22 的正场空间／基数／导数行尾，以及已列的 finite FK
boundary coupling。这些继承范围没有因本次完整读到审查而自动增加审查票。

## 2. AN：原 pair-Ising 的全时间非单调，不能取代 RC 的不同障碍

[AN] 保留有限二自旋 pair ferromagnet、完整严格正源、精确来源速率和全部
实际信号加噪声观察。其例子为

\[
 \tanh J=r=1/\sqrt3,\quad \varepsilon=10^{-10},\quad
 X=\sigma_1+\varepsilon\sigma_2,\quad
 \lambda=\max_i E(X\sigma_i)=1+\varepsilon r,\quad
 q=(1,\varepsilon)/\lambda.
\]

两个速率均正，且逐坐标 \(q_iE(X\sigma_i)\le w_i\)。
完整能量包含全部八个有序观察三元组及重复物理标签：

\[
 E_\varepsilon(t)=E_{\rm actual}
   \sum_{i,j,k=1}^2q_iq_jq_k
   \kappa_{4,h(t)}(X,\sigma_i,\sigma_j,\sigma_k)^2.
\]

[AN 完整独审][AN-review] 逐项重算了真正输出 law、全部 tensor 余项、
Dynkin 多项式和严格有限常数。已采用的结论为

\[
 E_\varepsilon(2\cdot10^4\lambda)-E_\varepsilon(10^4\lambda)
 >7\cdot10^{-6}\varepsilon^2q_2^3>0.
 \tag{PF1}
\]

强通道先几乎确定第一自旋，其未确定方差不超过
\(\exp[-u/(2\varepsilon)]\)。条件于第一自旋，第二自旋的均值为
\(\pm1/\sqrt3\)，对应单自旋四阶 cumulant
\(g(m)=-2+8m^2-6m^4\) 恰为零；随后弱通道使 \(E g(m)^2\) 增长。
主稿没有把极限条件模型当成实际有限模型，而是显式支付其余七个分量以及
222 分量中的原源误差。其偏置单自旋实际过程满足
\(\mathscr L=\tfrac12(1-m^2)^2\partial_m^2\)，
\(\mathscr L(g^2)(1/\sqrt3)=256/27\)，并给两个正时间的积分余项界。

这个 pair-Ising 例子比 RC 更贴近原观察结构，但**两者排除的是不同命题**：

| 对象 | 已排除的推理 | 没有排除的目标 |
| --- | --- | --- |
| 本 unit RC | 只用一源 Lee–Yang、初始 tensor、简单算子适配即可在更大辅助类得到相对持续上界。其八体模型可有初始能量零而任意正时间能量正。 | RC 不满足 pair-Ising、原速率 prescription 或 mixed DSS；不反驳原临界估计。 |
| 3.3.5 AN | 在精确 pair-Ising 完整实际实验中，完整四张量能量对所有观察时间均不增。 | 不反驳固定小正时间的 \(E(t)\le C T_0\)，不反驳该上界的累计充分条件，也不提供三维临界 Gaussian 源反例。 |

AN 的初始能量 \(T_0\ge4/\lambda\)，而发生回升的晚期能量只有
\(O(\varepsilon^5)\)。时间尺度在固定弱通道时间下随 \(\varepsilon^{-1}\)
增大，显式例子约在 \(10^4\) 和 \(2\cdot10^4\)。因此不能从 PF1 推出
\(E(t)/T_0\) 很大，更不能将回升搬到一个共同的小时间区间。零时刻非正的一阶
导数和 B39 二阶曲率结果与此例完全相容。

接续时应把 AN 作为更接近实际 pair-Ising 的“全时间单调捷径”排除，并保留
RC 的 source-only 逻辑边界；没有理由抹去 RC 的模型限定或把 AN 改写为它
未证明的相对上界反例。

## 3. GO：最大源方向的矩与实际来源平均不同

[GO] 与其[完整独审][GO-review]保留原完整来源列，只将 AM 归一化算子的
作用域限于 \(S=\{i:a_i=q_iF_i>0\}\)，可观察实场限于 \(I=\{i:q_i>0\}\)。
零速率隐藏点的场固定为零；\(Z_0=a^{\mathsf T}Ha>0\) 是所有归一化式的前提。
其中

\[
 H=U_0^{\mathsf T}U_0,\quad
 \nu_i=\frac{a_i(Ha)_i}{Z_0},\quad
 \mathcal A(h)=U_{h,S}
          \operatorname{diag}\sqrt{\frac{a_i}{(Ha)_i}},
 \qquad \|\mathcal A(0)\|_{\rm op}=1.
\]

复制整个物理来源和全部通道 \(n\) 次，所有混合块 tensor 行保留且由独立性
精确为零；\(Z_0\) 乘 \(n\)、每块 \(\nu\) 除以 \(n\)，归一化因子抵消。
因而算子增量的 norm 是块最大值，原完整来源能量及 \(T_0\) 则同时乘 \(n\)。

在任一对有限独立复制封闭的适配类 \(\mathscr C\) 中，真实正时间 Gaussian
mixture 在可观察实场全支撑，所以对任何 \(p,t>0\)：

\[
 \sup_{M\in\mathscr C}E_{\rm actual}
 \|\mathcal A_M(h(t))-\mathcal A_M(0)\|_{\rm op}^p
 =
 \left(\sup_{M\in\mathscr C}\sup_{h\in\mathbb R^{I_M}}
 \|\mathcal A_M(h)-\mathcal A_M(0)\|_{\rm op}\right)^p.
 \tag{PF2}
\]

允许右侧为无穷，但 GO **没有**证明它实际上无穷。精确率
\(q=w/\max F\) 在相同块复制下也封闭，不必改率制造这个结论。
独立自旋中算子增量为
\(\max_i(4\ell_i-3\ell_i^2)\)，\(\ell_i=\tanh^2h_i\)，故任意固定正时间、
任意 \(p>0\) 的图上确界正是 \((4/3)^p\)。这排除随时间趋零的图一致
算子矩模数，没有排除一个有限统一常数；独立类自身就有常数 \(4/3\)。

同一独立例子却支付真正相关的源缺损方向：

\[
 E\|(U_{h(t)}-U_0)d(t)\|^2
 \le1680t^4 Z_0,
 \qquad d_i=a_i\ell_i.
 \tag{PF3}
\]

首项 \(1680\) 在所有有效率为一时精确，全部指定整数矩也有界。
因此最大方向的不一致小误差，不能反向否定实际来源方向的相对预算。

GO20 另保留
\(\gamma_{ij}=a_iH_{ij}a_j/Z_0\) 下的 actual-output Gram 对平均。
其 Hölder 末项
\(E\sum_{ij}\gamma_{ij}|\langle B_te_i,B_te_j\rangle/H_{ij}|^{p'}\)
在独立复制下仍是平均；一般相互作用的这个矩尚未支付。
零 \(H_{ij}\) 被完整正耦合分量论证处理，小而非零的 \(H_{ij}\) 没有删除。
它既不是原 current 组件 Gram，也没有被证明与 AM 算子条件存在普适强弱关系。

对 B16 的警示是具体的：如果新的 prefix 矩用的是原来源加权平均，就不能
用 GO 的人工复制最大值作为它的反例；反过来，若证明确实先取所有来源方向
的最大值，则不能假定稀有真实输出会免费支付趋零模数。
固定三维临界晶格与原 Gaussian 来源也不对人工独立复制封闭。

## 4. DR：完整 rooted disagreement law 与真实 reveal 恒等式

[DR]及其[完整独审][DR-review]研究的是原齐次 \(0<\beta\le\beta_c,h>0\)
状态的两个独立物理复制，

\[
 q_x=(\sigma_x-\sigma'_x)/2,\quad
 t_x=(\sigma_x+\sigma'_x)/2,\quad D=\{q_x\ne0\},
 \quad \widehat\rho=\rho(\,\cdot\mid0\in D).
\]

令 \(M=M_\beta(h)\)、\(v=1-M^2\)、\(\Gamma\) 为实际 truncated covariance、
\(\chi=\sum_y\Gamma(0,y)\)。原 root 事件概率为 \(v/2>0\)，并有

\[
 \mathcal A=\chi/v
 =E_{\widehat\rho}\chi^{\rm f}_{D,2\beta}(0)<\infty.
 \tag{PF4}
\]

条件 \(q\) sector 的完整无限 law 是诱导域 D 上 \(2\beta\)、零场、自由态；
这在正文里有新的实际 averaged boundary error 证明，未假设 doubled-coupling
唯一性，也未假设 D 有限。只有 typed-blue 连接簇被证明在正场时几乎必然有限。
agreement mean 保留为实际条件期望 \(T_z(D)=\widehat E(t_z\mid D)\)，
没有擅自识别无限补域的 free t-sector。

令 \(F_y(D)=\widehat E(q_0q_y\mid D)\)，它随 D 增大；
\(T_z(D)\) 随 D 减小。有限 domain FKG 及其条件版本得到

\[
 \mathcal J(y,z)=-\operatorname{Cov}_{\widehat\rho}(F_y,T_z)\ge0,
 \qquad
 2\mathcal J(y,z)
 =-\frac{\kappa_3(0,y,z)}v
  -\frac{2M\Gamma(0,y)\Gamma(0,z)}{v^2}.
 \tag{PF5}
\]

第二项的负号来自 root 归一化，不能省略。单根行与单根列因此正确抵消。
正文以 TF22 的正场 endpoint derivative tail 和固定 endpoint 的另一个
指数尾分两步支付两个空间指标，再得到每个 \(h>0\) 的完整绝对总量：

\[
 -\tfrac12\mathcal A'(h)=\sum_{y,z}\mathcal J(y,z),\qquad
 \mathscr D_\beta(h)=\mathcal A^{-1}\sum_{y,z}\mathcal J(y,z).
 \tag{PF6}
\]

这是与 TF22 tilted-current 表达相等的**物理标量响应**；
没有把两种概率法或 membership 事件识别。

揭示 D 的 nonroot membership bits 时，两套 bounded conditional means 的
同一步增量符号相反。完整条件乘积 law 消除了终端残余 covariance，故

\[
 \mathcal J(y,z)=
 \sum_{k\ge1}\widehat E[
 p_k(1-p_k)\,\delta a_{y,k}\,\delta b_{z,k}],
 \quad \delta a_{y,k},\delta b_{z,k}\ge0.
 \tag{PF7}
\]

此处确实是穷尽后的等式；不能把 P337 仅 finite-prefix 的结果误认作早已
支付了这个终端识别。每对 martingale 都是有界局部量，所以不需要随机域
完整 susceptibility 的二阶矩。先得到固定 pair 的等式，再以非负性求和。
任意固定正场处可以保留任意有限 endpoint/probe 集和 finite reveal list；
其大小允许随后依赖尺度，但没有随 \(h\downarrow0\) 的统一尾成本。

## 5. 可接到哪一种 prefix：一个限定的衔接演算

本节是摄取人的**新接口演算**，不是 DR 作者已被审查的新命题，也没有增加
独立票。它由实际读取的 DR13–DR18 和 DR26 的陈述直接推出，完整写出以免
把“存在固定参数 exhaustion”误用成“统一且低成本的 prefix”。

固定 \(h\ge\epsilon>0\)、局部 y,z，令 L 是严格含 0,y 的有限内盒。
把 D 在 L 内的全部 nonroot bits 揭示，记其 sigma-field 为
\(\mathscr F_L\)。令 \(F_{y,L}(D)\) 为 DR13 的 free inner-domain pair
近似，故它是 \(\mathscr F_L\)-可测且 \(0\le F_{y,L}\le F_y\le1\)。
记这个有限列表支付的量为

\[
 \mathcal J_L(y,z)
 =-\operatorname{Cov}\bigl(
     \widehat E(F_y\mid\mathscr F_L),
     \widehat E(T_z\mid\mathscr F_L)\bigr).
\]

PF7 及条件 FKG 给
\(0\le\mathcal J_L\le\mathcal J\)。条件 covariance 分解消去可测的
\(F_{y,L}\)，并用 \(0\le T_z\le1\)，得到

\[
 \begin{split}
 0\le\mathcal J-\mathcal J_L
 &=-\widehat E\operatorname{Cov}(F_y-F_{y,L},T_z\mid\mathscr F_L)\\
 &\le\widehat E(F_y-F_{y,L})\\
 &\le\frac2v\,b_{\epsilon,\{0,y\}}(L),
 \end{split}
 \tag{PF8}
\]

其中最后一步是 DR14 的 averaged approximation 在 root 事件概率 \(v/2\)
下归一化。中间不等式具体用
\(\widehat E[E(A\mid\mathscr F_L)E(T_z\mid\mathscr F_L)]-\widehat E(AT_z)
\le\widehat E A\)，\(A=F_y-F_{y,L}\ge0\)。

已付边界误差为

\[
 b_{\epsilon,A}(L)
 =\tfrac12\sum_{x\in A,\ z'\in\partial_{\rm in}L}
 e^{-p_\epsilon(|x-z'|_1+1)},
 \qquad p_\epsilon=2\log\cosh\epsilon.
 \tag{PF9}
\]

所以在**这个真实正场 rooted D-law**里，有具体局部空间 prefix error。
但 \(p_\epsilon\downarrow0\)；从 PF9 取得一个小误差所需内盒和查询数可能
快速增长，尚未和原尺度预算匹配。PF8 对每个固定 z 的界也不能直接对无限 z
求和；全响应仍需 DR 的两指标截断或另付可和权重。

与 B16 MH/NI 接口的差异如下：

| 比较项 | B24 DR | 本 unit B16 所接 MH/NI 记录 |
| --- | --- | --- |
| 来源概率法 | 原正场两个物理复制，condition on root disagreement | 原零场 ordered Gaussian source-pair/history law；固定 history 后另抽独立原 FK outside marginal |
| 揭示对象 | disagreement domain 顶点 membership | 真实 outside FK edge bits，包括 open quotient 和 closed deletion |
| 过程 | 两个有界局部条件期望的 martingale 与 covariance 分解 | 下方 fresh-deleted law 的来源簇平方质量条件期望，在上方 outside law 下有正条件漂移 |
| 已付尾控制 | 固定正场局部 boundary error；穷尽等式 | MH 先固定 K 的 law passage 和总响应预算；B16 所求是更强的实际最大／停止后尾支付 |
| 不能免费转换的部分 | \(h\downarrow0\) 的查询成本、无限 probe 和、law change | root-conditioned D-law 的 FKG、boundedness 和正场 kernel 不能搬给 source-weighted FK/history prior |

因此 B24 提供有价值的“先支付完整条件 law，再用有限可测近似控制 residual”
结构，也有 PF8 这样的自身 law 接口；**它没有直接支付 B16 所需的零场实际
prefix 指数矩、最大尾或停止后总预算。** 本轮不把另一个实际概率实验当成
同一实验的已知估计。

## 6. 对角贡献的大小仍不足

DR31 的原模型下界不是假设：

\[
 \mathscr D_\beta(h)\ge
 M_\beta(h)\left(1-\frac{\sum_y\Gamma(0,y)^2}{v\chi}\right)\ge0.
 \tag{PF10}
\]

当 \(h_j\downarrow0\)、\(\beta_j\le\beta_c\) 且
\(\chi_{\beta_j}(h_j)\to\infty\)，其中 bubble ratio 趋零。
这依赖被保留的 critical continuity、两点衰减以及先去场再作零场 GKS，
不是正场 truncated covariance 的耦合单调。

然而这个具体 diagonal certificate 的积分至多
\(\int_0^h M_\beta(t)dt\le hM_\beta(h)\le h\)，在缩小场窗中趋零。
它不是对真实完整响应积分的上界。TF35–37 在其完整缩小窗口及 bounded-response
前提下要求早期 order-one 及终端 logarithmic budget；PF10 未支付该量。
仍需 actual off-diagonal 或 finite-reveal 贡献的足够总质量。

## 7. 审查采用、来源身份与执行边界

AN、GO 均由 review_sixth_curvature 形成，分别有 review_source_defect 的
完整非作者 PASS；它们的旧 candidate/pending 文字由匹配冻结稿的审票和采用
记录解释。AN 接收另明确末尾 \(s_1=\sqrt{q_1}\sigma_1\) 的非阻断记号说明，
不靠更改冻结字节消除历史。DR 由 peer_survey_recent 与 root 共同发展，
完整非作者票来自 peer_survey_early；B24 intake 明确作者和协调者接收。
本轮读这些记录而不重新发行其票。

十三份实际读取文本的 SHA256 如下；每个 Git blob 已在第 1 节给出：

- B40 报告：`7a62317f5518a8d6398167e4e2c3d240de0f433d37da3987426a0691ed9bc376`。
- AN 正文：`f3fc2ccc6275f476eaf32e71f33d07296c30663e960c8ff05ba175b77b2ae844`。
- GO 正文：`e39f9297095b2b0326f0f798b433048236eaf72aad8a20966b3943eee87db67a`。
- AN 完整独审：`c47ce1fa6fc1d76d7cd26c72f15a668b8a76c658fa784b1e0aee1639f4b21079`。
- GO 完整独审：`9a83b58c4334c5ccd5337024656ac108f9e75996ebad58a8623b40873a07af3d`。
- B24 报告：`84532c6430000e7df0b08c26cf20aff6fbeefdc871081f07b85f95cd47e1ae84`。
- DR 正文：`360da27c77141a0735a9a4d0ddd195c26a49c159ac2f6548fcfa8308252854e5`。
- DR 完整独审：`c80e504b526d560636d1cd3673f46dc0898776bcfd20c5a1962ec2c4b62a4da4`。
- B24 形成与采用：`0f487a1016f5be966b3d78121f2db92557eabf44748961b5b0dadbd189399ec4`。
- B24 来源账本：`da835ab94952cade7e7dd98649d16f59fe90c374c23f2726fac32fac5268cdb0`。
- AN 作者接收：`3ba37dca452f465963791df48d697ac2cdf9ec5b79cdc65b29df4883db04ad80`。
- AN 冻结记录：`e0666b8edf1d99a91d28eaf81c9c7d54ba26da1d1b7ab423a0f28bc605665825`。
- GO 冻结记录：`020f467390c476f8e5f61ae506a54ebf471ccbf518e9be8493c323f4f2001b36`。

本轮只写本 unit 这个 msg 文件，辅助的源文本/哈希档在 scratch；没有修改
其他 unit、当前 B15 报告、README、AX/SJ/ER 或 B16 主稿，没有提交或发帖。
Python 仅通过 uv run 作 UTF-8 bytes、LF、SHA256 和 Git blob 身份计算；
没有数学模拟、枚举、旧 checker 重跑或外部数值实验。

原始三维临界模型的固定纯幂与振幅、全实网格唯一场律、全部 Schwartz 混合矩、
非高斯见证、完整 OS/聚类及 Möbius/SCT 仍 OPEN。AN/GO 是实际有限模型的
具体路线边界，DR 是原齐次正场的新响应接口；均不承担原题已解决的结论。

## 8. 更晚父提交的 3.3.3 BFV：仅报告层摄取

负责人随后指定新 pin
[bac7dc7158dbdae3c06eb6e3310a55dcb110c8a0](https://github.com/TheorySwampland/ising-model/commit/bac7dc7158dbdae3c06eb6e3310a55dcb110c8a0)，
要求只读 3.3.3 当前 ENTRY 和最新报告，不因大批并发文件而全面重审。
本轮据此读取 ENTRY 开头 LF1–18 的原任务／BFV 最新导航，并完整读取其链接的
[BFV 报告](https://github.com/TheorySwampland/ising-model/blob/bac7dc7158dbdae3c06eb6e3310a55dcb110c8a0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-boundary-fragments-and-original-colored-variance-2026-10-12.md)
全部 87 LF。ENTRY 全文件虽取得并核算身份，长篇历史正文没有被算作完整语义
读取。两份文件之外，没有再打开该增量的其他正文、审票或证据包。

| 来源 | 本轮实际读取 | bytes / LF 与 Git blob |
| --- | --- | --- |
| ENTRY.md | 仅 LF1–18 当前入口；不是历史全读 | 全文件 176,875 / 446；`d6ab8003d55530f0c68eeb59eb9113e067d15263` |
| BFV 最新报告 | 全部 87 LF | 7,693 / 87；`e85c4e1ddbba95a690fda6dc4cbd438e62d27a98` |

两份 Git blob 均重新计算并与远端一致。SHA256 依次为
`361be547c1aad800ca05b3e6aef1a8814181a6fcfd86e4bd24c17b3ca5032ca4`、
`0dacfefec753851ff73cb9eddd3e5eb83d7d37dbcd8c1cd89c242292dd5a3272`。

以下仅转述报告明确提出的范围，**没有本轮新审 BFV 主稿及完整独审**：

1. 在原双自旋 colored-FK 完整 \(q,\Omega\) 基底 law \(\mathcal B_G\)
   下，以 \(V=\langle M_w^2\rangle\) 和
   \(\delta=(3V^2-\langle M_w^4\rangle)/(2V^2)\) 为规范，报告定义
   \(\rho=V^{-1}\sum_CW_C^2\)、\(\upsilon=\operatorname{Var}_{\mathcal B_G}\rho\)。
   它报告完整来源矩 \(E\rho^k\le k!\)、\(E\rho^2\le2-\delta\)，
   因而 \(0\le\upsilon\le1-\delta\)。这不是关于较小条件字段的界被搬到
   较大字段的声明。
2. 对完整原根 K，保留内部两份整数计数和完整零边界后，外部是实际双 vacuum。
   报告给出 \(E_P\kappa=\upsilon\)，将边界单个外分量的平方项准确联系到
   原 colored-FK 方差。两个 ordered mark priors 和内部 normalizers 保留在 P。
3. 对同一真实完成密度 \(0\le j\le B\)，令
   \(Z=jW_E/\lambda\)、\(L_E=(E_PW_E^2/\lambda^2)^{1/2}\)，报告得到
   \(E_P[Z\kappa_2]\le BL_E\sqrt\upsilon\) 与
   \(\mathcal R=E_P[Z\bar r]\le BL_E[24(\upsilon+\delta)]^{1/4}\)。
   原 full Gaussian/source-pair 条件下对全部实 R 有已引用的
   \(L_E\le\sqrt2/p_D\)，故报告推出
   \(\upsilon_R+\delta_R\ge p_D^4\mathcal R_R^4/(96B^4)\)。
4. 正 variance 结论需要额外的固定 B、Binder collapse、正选择质量以及正归一
   根响应前提；这些正前提没有被证明。旧 \(\mathcal J\ge p_D^2\mathcal R\)
   是一个方向的充分比较，不能倒转成完整池、最优 nonlinear prediction 或
   selected 二阶矩的上界。边界对角误差已被支付，不等于宏观非接触质量下界。

对 B16 最值得标记的是报告里的 factorial moment：它可能提供相近的平均
预算技术，但其法是原 colored-FK 完整基底，和 MH 的原 free-FK outside
marginal 不是同一对象。只有另读相应完整证明／审查并核对条件核后，才能
作为新推导的输入；本记录不把它移植为 B16 的既有指数矩定理。报告还将 WPV
后继证明与 EIV 候选另批处理，本轮没有采用它们。

BFV 报告称一份完整非作者审查通过并获作者接收，这里只保留它的报告身份。
其并发路径已由负责人按实际父树保存；该发布核对不算本轮 BFV 数学复核。
这一晚到摄取继续与已冻结的 B15 证明及报告分离。

[AN]: https://github.com/TheorySwampland/ising-model/blob/04ce53388f5f76f7d4a3a5234236f5e3a9c76180/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/actual-complete-energy-nonmonotonicity.md
[AN-review]: https://github.com/TheorySwampland/ising-model/blob/04ce53388f5f76f7d4a3a5234236f5e3a9c76180/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-actual-complete-energy-nonmonotonicity.md
[GO]: https://github.com/TheorySwampland/ising-model/blob/04ce53388f5f76f7d4a3a5234236f5e3a9c76180/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/gram-source-operator-replication.md
[GO-review]: https://github.com/TheorySwampland/ising-model/blob/04ce53388f5f76f7d4a3a5234236f5e3a9c76180/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-gram-source-operator-replication.md
[DR]: https://github.com/TheorySwampland/ising-model/blob/04ce53388f5f76f7d4a3a5234236f5e3a9c76180/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch24-disagreement-domain-response.md
[DR-review]: https://github.com/TheorySwampland/ising-model/blob/04ce53388f5f76f7d4a3a5234236f5e3a9c76180/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch24-review-disagreement-response.md
