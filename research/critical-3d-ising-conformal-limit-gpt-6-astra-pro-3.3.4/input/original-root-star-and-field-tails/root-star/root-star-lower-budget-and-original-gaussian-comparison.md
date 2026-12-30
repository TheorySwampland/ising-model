# 原 root-star 下预算与 Gaussian 原平均的局部比较

Unit：Ising 3.3.4。新证明作者：/root/root_star_author。日期：2026-10-12 UTC。纸笔探索稿，尚未经后置独立检查；新增正式候选票、祖先票均为 0。原始三维临界非高斯共形标度极限 **OPEN**。

Root 提出研究问题，并提供尚未证明的 root-star 候选表达式；本文不把该式的最初建议归为本人独立发明。本文作者独立核证其分布，形成以下局部重取样证明及原 Gaussian 平均比较。冻结前没有读取其他 actor 本轮新数学形成或邀请审稿。来源与实际读域见同包 source-and-formation-ledger.json。

## 1. 结果及同一原空间

保留 [WPV] 的原 generating／target 两份 ordered priors、完整整数双 current、实际普通记录及物理核。\(P_R\) 是原 pre-color law，\(\overline P_R\) 是其完整物理核延拓。完整 raw 分量为 \(K_0,K_1,\ldots\)，\(K_0=K\) 含 generating 物理标记 \(a\)，质量 \(x_i=W_{K_i}\)，\(\sum_i x_i=W<\infty\)。原增广根质量为 \(A_\Omega\)。不改变真实查询、停时、selector 或观察者。

给定完整 pre-color 字段 \(\mathscr D\)，不同 raw 分量的界面边数为 \(m_{ij}\)，共同有限耦合 \(J>0\)，
\[
 p=1-e^{-2J},\qquad
 r_{ij}=\tfrac12[1-(1-p)^{m_{ij}}],\qquad r_{ii}=0.
 \tag{RS1}
\]
这些正是 [ARE-TR] 的原参数；有限图或其已构造的 critical countable law 都在此合同内。一般可数无限界面按方括号为一解释。实际 critical 应用始终 \(J=\beta_c\)。

本文证明一个纯 raw 下预算 \(B_-\)，使
\[
 B_-\le E_{\overline P}[A_\Omega^2-x_0^2\mid\mathscr D]\le B_0,
 \tag{RS2}
\]
其中右端是 [DE]、连同其作者测度澄清已经给出的不同端点上预算。进一步，在原 \(\mathbb Z^3\) Gaussian 法、每个实 \(R\ge1\)，本文给出一个只依赖固定 \(J\) 的明确常数 \(c_J>0\)，满足
\[
 \boxed{\quad
 c_J E_{P_R}x_0^2\le E_{P_R}B_-
 \le E_{\overline P_R}(A_\Omega^2-x_0^2).
 \quad}
 \tag{RS3}
\]
RS3 是原未选平均中的已证明比较，无需另设 raw 几何门、正概率事件族或尺度衰减假设。它没有证明任一归一化量有正的宏观下界，也不提供完整增广 gap 的上界。

## 2. 星形接口的真实联合分布

令 \(\eta_i\) 指示 \(K_0\) 与 \(K_i\) 之间至少有一条直接原增广边，\(i\ne0\)。其发生恰需 \(q_i=q_0\)，并且该界面至少一枚原 \(p\)-coin 开放。给定 \(\mathscr D,q_0\)，不同 \(i\) 使用相互独立的 \(q_i\) 和互不相交的界面 coin 组。因此每一有限组 \(\eta_i\) 独立，且
\[
 \overline P(\eta_i=1\mid\mathscr D,q_0)=r_{0i}.
\]
右侧不依赖 \(q_0\)，再次积分 \(q_0\) 仍给同一乘积 law。故 **给定 \(\mathscr D\)，整组 root-star 指标确为独立 Bernoulli\((r_{0i})\)**。可数情形指每一有限维分布具有该性质；这并不把含圈的整张 quotient 图变成独立边模型。

记
\[
 S=\sum_{i\ne0}r_{0i}x_i,\qquad
 Y=x_0+\sum_{i\ne0}x_i\eta_i.
 \tag{RS4}
\]
每个直接接入的完整 raw 分量都包含在实际增广根中，故 \(x_0\le Y\le A_\Omega\le W\)。有限部分和展开后，用上述真实星形独立性，并通过非负有界质量极限，
\[
 \begin{split}
 B_-&:=E[Y^2-x_0^2\mid\mathscr D]\\
 &=2x_0S+S^2+\sum_{i\ne0}x_i^2r_{0i}(1-r_{0i})\\
 &=\sum_{i\ne0}(2x_0x_i+x_i^2)r_{0i}
     +2\sum_{0<i<j}x_ix_jr_{0i}r_{0j}.
 \end{split}
 \tag{RS5}
\]
所有系数在 \([0,1]\)，所有质量可和，故 \(0\le B_-\le W^2-x_0^2<\infty\)。这证明 RS2 的左端；右端采用 DE 的已经明确区分 \(P,\overline P\) 的条件上界。无需对独立性以外的路径或树级数作可积性假设。

令 \(\mathcal N_0=\{i\ne0:m_{0i}>0\}\)，\(H=\sum_{i\in\mathcal N_0}x_i\)，\(D_H=\sum_{i\in\mathcal N_0}x_i^2\)，以及 \(q=p/2\)。因为 \(q\le r_{0i}\le1/2\) 在 \(\mathcal N_0\) 上成立，RS5 的非负多项式逐坐标递增，给
\[
 2qx_0H+q^2H^2+q(1-q)D_H
 \le B_-
 \le x_0H+\tfrac14H^2+\tfrac14D_H.
 \tag{RS6}
\]
特别地，
\[
 q^2[(x_0+H)^2-x_0^2]
 \le B_-\le\tfrac12[(x_0+H)^2-x_0^2].
 \tag{RS7}
\]
这是原 raw 根与全部直接相邻 raw 分量的质量比较，不把 \(H\) 当成最近邻顶点数。实际 finite critical 根时其界面邻居有限；RS4–7 的可数质量证明并不依赖此有限性。

## 3. 一个支付原平均的局部整数重取样

以下是在原双 current 法中比较事件的证明装置，不是实际查询的新步骤。令 \(u\sim v\) 为任意格边，取
\[
 Q_u=u+[-2,2]^3\cap\mathbb Z^3.
\]
其诱导图有 \(3\cdot4\cdot5^2=300\) 条边。\(v\) 是其内点；删去 \(v\) 后图仍连通。可将任何途经 \(v\) 的路径在邻近坐标小方形中绕开，故此连通性不需概率输入。

先在包含 \(Q_u\) 的有限 free 外盒中固定物理 generating pair \(a,b\)，且假设 \(v\notin\{a,b\}\)。给定两份 currents 在 \(Q_u\) 内部边以外的全部整数，每份内部 current 的所需边界是一个偶集。因为 \(v\) 的六条 incident 边都在 \(Q_u\) 中、且 \(v\) 不是奇源，该偶集不含 \(v\)。在连通图 \(Q_u\setminus\{v\}\) 上，任一偶集都是一份 \(0/1\) 边阵列的边界，例如可在固定 spanning tree 上逐叶构造。

在该 \(0/1\) 阵列上给 \(Q_u\setminus\{v\}\) 的每条边加二，令 \(v\) 的六条边全取零。所得内部 current 满足真实残源，每条非 \(v\) 内边的整数为二或三。对两份 currents 分别作此指定，得到事件 \(\mathcal G_{u,v}\)：\(v\) 在整个 raw 图中孤立，且 \(Q_u\setminus\{v\}\) 的每条内边都为正。

定义明确常数
\[
 b_J=\min\{1,J^2/2,J^3/6\},\qquad
 \epsilon_J=(e^{-J}b_J)^{600}>0.
 \tag{RS8}
\]
每份指定阵列的未归一化内部权重至少 \(b_J^{300}\)；其真实残源 partition 不超过忽略边界限制的 \(e^{300J}\)。两份原 currents 条件独立，因此
\[
 P^{a\triangle b,\varnothing}
   (\mathcal G_{u,v}\mid\text{全部内部边外的两份整数})
 \ge\epsilon_J .
 \tag{RS9}
\]
计数二／三的有限 pattern 只是存在性证明，未枚举或运行任何数学程序。常数不依赖外部整数有多大、残源形状、外盒、物理标记距离或 \(R\)。

现在固定另一个 observer \(z\ne v\)，并取包含 \(Q_u,a,b,z\) 的有限边窗口 \(C\)。设 \(E_C\) 为 \(u,z\) 都通过 \(C\) 内 raw 路径连到 \(a\) 的事件。若某份内部阵列使 \(E_C\) 成立，换为上述指定阵列后 \(E_C\) 仍成立：窗口外部和 \(C\setminus Q_u\) 的边不动，\(Q_u\setminus\{v\}\) 被完全接通，所有原路径穿过 \(v\) 的部分均可在此绕开，三个路径端点均不是 \(v\)。因此，对于给定外部整数，有任意 \(E_C\) 可行就有 \(\mathcal G_{u,v}\subset E_C\)；RS9 给
\[
 P^{a\triangle b,\varnothing}(E_C,\ v\text{ 孤立})
 \ge\epsilon_J P^{a\triangle b,\varnothing}(E_C).
\]
先在固定 \(C\) 取原 free 外盒极限，两端都是有限边事件，采用 WPV／GM 已构造的固定源局部整数法；再增大 \(C\)，两个连接都有有限见证路径，故非负单调极限给
\[
 \boxed{\quad
 P^{a\triangle b,\varnothing}(u,z\in K,\ v\text{ 孤立})
 \ge\epsilon_J
 P^{a\triangle b,\varnothing}(u,z\in K),
 \quad v\notin\{a,b,z\}.
 \quad}
 \tag{RS10}
\]
此处没有从局部收敛直接传递完整非连接事件，也未假定 infinite current 的未证外部条件核。孤立是六条边的局部零事件；完整连接是固定窗口后再增大窗口。源重合 \(a=b\ne v\)、observer 与源重合及 \(z=u\) 都被允许。

## 4. 原 Gaussian 二阶质量的加权外边界比较

现在使用原 Gaussian \(w_R(t)=e^{-|t|^2/(2R^2)}\)，\(R\ge1\)，并写
\[
 h(K)=\sum_{\substack{v\notin K\\v\sim u\text{ for some }u\in K}}w_R(v).
\]
这是最近邻外顶点的 Gaussian 质量，故 \(h(K)\le H\)。一个外顶点最多有六个根内邻居；由非负求和，
\[
 x_0h(K)\ge
 \frac16\sum_{u\sim v}\sum_z
 w_R(z)w_R(v)\,
 1_{\{u,z\in K,\ v\notin K\}}.
\]
按固定 generating pair 先用 RS10 的孤立子事件，然后恢复全部原 ordered generating prior；独立 target prior 对本 observable 积成一。给出
\[
 E_P[x_0h(K)]\ge\frac{\epsilon_J}{6}
 E_P\!\left[
  \sum_{u,z\in K}\sum_{\substack{v\sim u\\v\notin\{a,b,z\}}}
       w_R(z)w_R(v)\right].
 \tag{RS11}
\]
没有更换源先验，也没有忽略依赖目标的实际密度；此处尚未插入任何 selector 密度。

对每个 \(u\)，Gaussian 的正反最近邻配对精确给
\[
 \sum_{v\sim u}w_R(v)
 =2e^{-1/(2R^2)}w_R(u)
    \sum_{j=1}^3\cosh(u_j/R^2)
 \ge6e^{-1/(2R^2)}w_R(u).
\]
RS11 中被排除的 \(v=a\)、\(v=b\)、\(v=z\) 三类，每类总质量均不超过 \(6x_0\)：前两类用至多六个邻居和 \(w_R(a),w_R(b)\le1\)，第三类用 \(\sum_{z\in K}w_R(z)^2\le x_0\)。重合时这样重复扣除只使下界更弱。因此
\[
 E_P[x_0h(K)]
 \ge\epsilon_J\{e^{-1/(2R^2)}E_Px_0^2-3E_Px_0\}.
 \tag{RS12}
\]
RS5 的根交叉项给 \(B_-\ge2x_0S\ge p x_0H\ge p x_0h(K)\)。记 \(a_*=e^{-1/2}\)、\(m_R=E_Px_0\)、\(M_{2,R}=E_Px_0^2\)，则所有实 \(R\ge1\) 都有
\[
 E_PB_-\ge p\epsilon_J(a_*M_{2,R}-3m_R).
 \tag{RS13}
\]
这是已经支付的原平均下界；括号可能为负，下一节用原源矩及正的对角源事件补足小质量区间。

## 5. 原源矩、对角源事件和明确统一常数

这里使用 [GM] 的固定源 GM6，而不用它后续的 IIC 法。取 GM6 的两个 observers 都为同一 \(t\)。由于 \(B_K(t,t)=1_{\{t\in K\}}\)，其两左项相等，得到
\[
 P^{a\triangle b,\varnothing}(t\in K)=G(a,t)G(b,t)/G(a,b).
\]
乘原 \(\pi_R(a,b)=w_R(a)w_R(b)G(a,b)/V_R\) 并求和，令 \(F_R(t)=\sum_s w_R(s)G(t,s)\)、\(\lambda_R=F_R(0)\)，则
\[
 m_R=\frac{\sum_t w_R(t)F_R(t)^2}{V_R},
 \qquad
 \frac{V_R}{W_R}\le m_R\le\lambda_R,\qquad
 m_R^2\le M_{2,R}\le2\lambda_R^2.
 \tag{RS14}
\]
第一个下界是权重 \(w_R/W_R\) 下的 Cauchy，使用 \(\sum w_RF_R=V_R\)；上界采用 GM5 的原齐次 Gaussian 行界。第二阶上界是 WPV25 的原 prior 结论；下界为 Jensen。所有物理源／observer 重合保留，未平移 observer 或根。

为使常数不依赖未读的增长定理，直接给所需 Gaussian 比较。定义
\[
 C_W=(1+\sqrt{2\pi})^3,\qquad
 c_V=e^{-3/4}/8,\qquad \theta=c_V/C_W>0.
\]
一维正递减积分比较给 \(W_R\le C_WR^3\)。平方配方给
\[
 \sum_u w_R(u)w_R(u+d)
 =e^{-|d|^2/(4R^2)}
   \sum_u e^{-|u+d/2|^2/R^2}
 \ge c_VR^3e^{-|d|^2/(4R^2)}.
\]
最后一步在每个坐标取 \(|u_j+d_j/2|\le R/2\)：该长为 \(R\) 的闭区间至少含 \(\lfloor R\rfloor\ge R/2\) 个整数，每项至少 \(e^{-3/4}\)。因 \(G(d)\ge0\)，
\[
 c_VR^3\lambda_R\le V_R\le W_R\lambda_R,
 \qquad m_R\ge\theta\lambda_R,\qquad\lambda_R\ge1.
 \tag{RS15}
\]
没有在有限构造盒或删图上使用齐次 Fourier 界。

另有一个不能由 RS13 的负括号删除的正贡献。取真实 diagonal generating pair \(a=b=u\)，其原概率为 \(w_R(u)^2/V_R\)，两份 currents 都为空源。在 \(u+[-2,2]^3\) 中令 \(u\) 为上述局部 pattern 的孤立点。删去中心仍连通，残源在中心为空，RS8–9 的同一个常数给
\[
 P^{\varnothing,\varnothing}(K_u=\{u\})\ge\epsilon_J.
\]
这个局部六零事件直接通过固定源外盒极限；物理 diagonal 标记仍保留。固定邻居 \(v=u+e_1\)，在 \(K_u=\{u\}\) 上其 raw 分量为根外分量，质量至少 \(w_R(v)\)，且 \(r_{0i}\ge p/2\)。所以 RS5 给 \(B_-\ge p\,w_R(u)w_R(v)\)。求和得到
\[
 E_PB_-\ge\frac{p\epsilon_J}{V_R}
             \sum_u w_R(u)^3w_R(u+e_1).
\]
平方配方为
\[
 w_R(u)^3w_R(u+e_1)
 =e^{-3/(8R^2)}e^{-2|u+e_1/4|^2/R^2}.
\]
与 RS15 同样的长 \(R\) 区间计数，每项指数总损失至多 \(3/8+3/2=15/8\)，故该和至少 \(\kappa R^3\)，其中 \(\kappa=e^{-15/8}/8\)。因此
\[
 \boxed{\quad E_PB_-\ge k_J/\lambda_R,\qquad
 k_J=p\epsilon_J\kappa/C_W>0.\quad}
 \tag{RS16}
\]
这是原 infinite critical Gaussian 法的实际正期望估计，非一般零权有限例，也不是新条件输入。

现在固定
\[
 L=\frac6{a_*\theta},\qquad
 c_J=\min\left\{\frac{p\epsilon_Ja_*}{2},
                  \frac{k_J}{2L^3}\right\}>0.
 \tag{RS17}
\]
若 \(\lambda_R\ge L\)，RS15 给 \(m_R\ge6/a_*\)，故 \(3m_R\le(a_*/2)m_R^2\le(a_*/2)M_{2,R}\)；RS13 给 \(E_PB_-\ge(p\epsilon_Ja_*/2)M_{2,R}\)。
若 \(\lambda_R<L\)，RS16 与 \(M_{2,R}\le2\lambda_R^2\le2L^2\) 给 \(E_PB_-\ge k_J/L\ge k_JM_{2,R}/(2L^3)\)。两类覆盖所有实 \(R\ge1\)，证明 RS3。没有使用 susceptibility 发散、已知幂指数、Binder 假设或几何门。

## 6. 对 gap 的后果和 selected 边界

按 WPV 的原输出身份令
\[
 g_R=\frac{E_Px_0^2}{V_R},\qquad
 A_{{\rm gap},R}=\frac{E_{\overline P}(A_\Omega^2-x_0^2)}{V_R},
 \qquad t_R=g_R+A_{{\rm gap},R}
          =\delta_R+\tfrac32\upsilon_R.
\]
RS3 立即给每个实尺度的比较
\[
 \boxed{\quad
 A_{{\rm gap},R}\le t_R
 \le(1+c_J^{-1})A_{{\rm gap},R}.
 \quad}
 \tag{RS18}
\]
所以在任意指定的无界实尺度族上，实际 gap 与完整 \(t_R\) 的趋零条件相同。这是对真实原平均的比较，不只对某个放大的粗费用作比较；它没有证明任何趋零事件，也没有证明原模型满足其中一端。若已有其他来源使原 raw 项消失，那些来源与其原范围仍保持独立信用，本文不作全库新颖性认证。

对原 nonnegative pre-color 密度 \(j\)，RS2 可以逐样本乘同一个 \(j\)：
\[
 E_P[jB_-]\le
 E_{\overline P}[j(A_\Omega^2-x_0^2)]
 \le E_P[jB_0].
 \tag{RS19}
\]
左端／右端在 \(P\)，中间在核延拓 \(\overline P\)；无界 \(j\) 先截断后用非负单调收敛，允许扩展期望。**RS3、RS12–18 的未选下界不能自动加上 \(j\)**：局部整数重取样可能改变实际记录、pool、mask 和 \(j\)，没有证明其密度在这种比较下保持下界。原 target prior 也不能在这个 selected 联合积分中删去。

## 7. 正外权的范围校准与剩余缺口

当 quotient 本身只有 root-star 边时，实际 root connectivity 就由这些独立 \(\eta_i\) 决定，所以 \(B_-=E[A_\Omega^2-x_0^2\mid\mathscr D]=B_0\)。一般多层 quotient 中只取第一层可能严格偏小。例如有限三顶点 path 的原零双 current 原子，生成 \(a=b=0\)，三个 raw masses \(x_0,x_1,x_2>0\)，两界面参数均 \(r=p/2\)，便有
\[
 E[A_\Omega^2-x_0^2\mid\mathscr D]-B_-
 =r^2[2(x_0+x_1)x_2+x_2^2]>0.
\]
两条边同开只在这棵树上给概率 \(r^2\)。原 Gaussian 限制权重严格正，零 currents 和 diagonal prior 都有正支持；但这只是一般有限原 kernel 的校准，不是实际 critical 模型上的反例或尺度族。

本文实际支付的是原星形条件分布、下预算及原 Gaussian 未选平均对 raw 二阶质量的统一正比较。还未得到 \(E_PB_-/V_R\)、\(A_{{\rm gap},R}\)、\(\delta_R\) 或 \(\upsilon_R\) 的正宏观下界；RS16 自身只给一个可随尺度消失的接触贡献。RS3 亦没有上界控制完整 gap、旧 \(B_0\) 或多层增广质量。它不支付 selected 正质量、正响应、native prediction、PRA 门外费用、FCL 大原边界贡献或原假设族的共同尺度。固定纯幂、全实 mesh 唯一同场非高斯极限、全部 Schwartz 混合矩、OS／聚类与 Möbius／SCT 仍未证明。

本文所有数学均手工。经典公平颜色、独立 coins、局部有限能量、Gaussian 平方配方、Cauchy 与非负极限方法不声称新发明。当前只是自检后的待检查探索；独立接收、后置检查和实际发布另据发生事实记录，冻结原稿不因后续意见暗改。

[WPV]: https://github.com/TheorySwampland/ising-model/blob/69c71f2f5087ef28f44d57ad1076c1857f3cda98/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/whole-pool-response-and-colored-fk-variance.md
[GM]: https://github.com/TheorySwampland/ising-model/blob/76ceb465a295f60f4cd03e9441ae3df6f8499cb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-root-mass-in-the-original-current-iic.md
[ARE-TR]: https://github.com/TheorySwampland/ising-model/blob/956884fe917e476356b72a8c4ead293b2b6c3928/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/augmented-root-direct-excess/are/02-raw-component-tripod-upper-budget.md
[DE]: https://github.com/TheorySwampland/ising-model/blob/956884fe917e476356b72a8c4ead293b2b6c3928/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/augmented-root-direct-excess/direct-excess-author-reception/author-acceptance-and-measure-clarification.md
