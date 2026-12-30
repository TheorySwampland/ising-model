# Ising 3.3.1 — P47：原流程的有界邻域误差与源命中高斯求和

日期：2026-10-09。接续现有 unit **Ising 3.3.1**；本批只修改本 unit 的现有目录。

本批完成两项限定范围的推进：把既有逐路径似然上限用于原始完整电流样本，支付目标靠近已查询簇的误差；把原流程中的一项源命中上余项按完整高斯标记精确重组。第一项误差上界不再需要初始 \(L^p\) 假设。第二项保留了全部源相关分母及两个有序权重，也明确了正项总和仍可能为无穷。**完整长程响应的趋零上界、正的原始奇自旋捕获，以及原题 O1–O5 仍未证明。**

[新的完整非作者审稿](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p47-capped-localization-and-source-hit.md)及[完整审稿台账](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/peer-audits/p47-proof-review.json)已通过本批明确范围：QP 正文301／作者账436 LF，CGN 正文193／作者账419 LF，四件全部由同一非作者新鲜完整读取；共29组解析审查，零项必需数学修订。Root已完整读回四件目标、新审稿391 LF、台账1992 LF及最终冻结回执322 LF。Root和两位数学贡献者均属作者侧，不增加独审票。四件作者原有pending及旧来源状态保留，由本采用层说明实际后到结论。

## 1. 原始问题与本批实际边界

仍取三维最近邻、零场、精确临界温度的自由边界 Ising 状态。原题要求存在固定常数 \(c_{\rm norm}>0\) 和 \(\Delta_\sigma\in(1/2,1)\)，使

\[
 \Phi_a(f)=c_{\rm norm}a^{3-\Delta_\sigma}
       \sum_{z\in\mathbb Z^3}\sigma_z f(az)
\]

在全部实网格 \(a\downarrow0\) 时收敛于同一个实随机温和分布 \(\Phi\)，并同时满足以下义务。以下“开放”均指未在现有证据中闭合，既不是否定原题，也不是删除要求。

| 义务 | 原题要求 | 本批后的状态 |
|---|---|---|
| O1 | 固定振幅及纯幂归一化；\(\Delta_\sigma\in(1/2,1)\) | 开放；窗口方差归一化不能替代固定纯幂 |
| O2 | 无需子列的全部实网格 \(\mathcal S'\) 场律极限，及任意有限组实 Schwartz 测试函数的全部混合矩 | 开放；本批不构造该极限 |
| O3 | 同一个最终场至少一个实 Schwartz 投影非高斯 | 开放；本批只支付一部分原电流响应费用 |
| O4 | 同一场的标量 OS 公理、Euclidean 不变性、反射正性与 clustering | 开放；离散性质及条件转移接口未闭合全部要求 |
| O5 | 异点全阶函数光滑、\(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\)，并对全部 Möbius／特殊共形变换满足指定标度协变 | 开放；不能由局部电流几何或某个四阶缺陷单独推出 |

当前主线保持为原 NS 停止流程中的真实源响应／奇自旋捕获。唯一挑战路线仍为固定 \(L\)、不改参考测度的原平面精细计数 KL；本批没有增加挑战路线或新的条件前提清单。

## 2. 远端接续与来源判断

本批只读起点为 main [bc175f5bff3d515466877fba44e8a886c1953bf3](https://github.com/TheorySwampland/ising-model/commit/bc175f5bff3d515466877fba44e8a886c1953bf3)。本 unit 的1,390个 canonical 文件逐个与上一回执 [91eacf29f11b91d8c1ec9e4f9755552800e7e44b](https://github.com/TheorySwampland/ising-model/commit/91eacf29f11b91d8c1ec9e4f9755552800e7e44b)匹配；未假定旧会话另有未发表成果。入库前再次只读核对实际 main [adb560e9319e3dd451c24187cd8e14757efb0d3d](https://github.com/TheorySwampland/ising-model/commit/adb560e9319e3dd451c24187cd8e14757efb0d3d)：本 unit 子树仍为 f72fbd969ea8d3a678d464248b96ad45049ba888，1,390个本地文件的实际 blob 均相同。完整树包含13,763个 SHA／type／mode 条目；相对上一回执的192项同行叶变化均保留。十三个 unit 的目录树按不可变子树读取或相同 SHA 复用逐项核准，不等于重读所有证明正文。提交时另取最新实际 parent，用非强制 expected-head 更新，逐文件完整回读后登记独立回执。

所有 unit 按证明、假设和来源判断。新的只读核对中，以下成果影响本批判断：

| 来源 | 此次实际阅读及所据内容 | 对本批的作用 |
|---|---|---|
| 本 unit 的 CE、GN、SG、OC、CR 等既有接口 | 以前完整读史与本批重新打开的范围分别保留；本批四件作者目标均完整读回 | 维持原始生成律、真实回答后的继续律、源分母及固定源临界过限合同 |
| 3.3.3 的 CD 正文 209 LF 与审稿 87 LF | 在不可变提交上完整读取；本批重新推导所用的路径上限 | 既有 cap 的归属在 CD；新增的是它对原完整电流邻域误差的应用 |
| 3.3.3 的 IT 正文 160 LF 与审稿 104 LF | 完整读取；原始全树核对证明它在 P46 回执时已经存在 | 四电流 IIC 的几乎必然无限交叠已有证明，不重复登记为本 unit 新定理 |
| 3.3.3 的 SSW 正文 293 LF 与审稿 119 LF | 后到完整读取；不把其审阅者的 LOC 等祖先读史算成本次 root 的重新审阅 | 它已去除原有限前缀损失的 H／IP-H／缺陷坍缩假设，仍留下同一响应的晚期部分；不是本批四件目标的前提 |
| 3.3.2 的 BFA 正文 474 LF 与审稿 281 LF | 完整读取，截断显示的尾段已分段补读 | 源敏感的未来响应费用仍未支付 |
| 3.3.4 的第 41 批报告 174 LF | 此次完整读的是报告；未据此冒称全文重审 HM／TCM／DCI 及其审稿 | 将其高矩、真实删域与容量增量余项记为有明确范围的同行成果；未作为本批新证明前提 |

正文、作者账、旧审稿、来源准备、目录树身份和新的完整独审不是同一种证据。只读来源副本及真实阅读范围保存在[本批来源记录](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/p47-capped-localization-and-source-hit.json)。对部分本地来源副本，写入环节多出的一个末尾换行已删除，随后逐个核准与远端 Git blob 完全一致；这只修正临时副本，不改任何同行文件或其数学内容。

## 3. 新增一：真实完成费用的路径上限可支付未来邻域事件

完整推导见 [CGN](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-capped-target-neighbourhood-error.md)。

保留原有四个物理标记、全高斯权重、生成电流对、原前缀停止 \(\nu\le T\)，以及共同存活量 \(L_k\)。把未加保留测试的实际回答损失写为

\[
 \bar h_k=1_{\{k<\nu\}}(L_k-L_{k+1}),\qquad
 h_k=1_{\mathcal E_k}\bar h_k .
\]

原流程先处理似然越过 \(\Lambda\) 的停止，再处理 \(T\) 与后续 guard。被实际回答的越界答案保留。CD 的既有机制在这同一规则下给出：对任意 \(0\le g_k\le1\)，

\[
 J_g=\sum_k g_k\bar h_k
 \le 1_A\min(\xi,\Lambda)\le\Lambda
 \quad\text{逐路径成立。}
 \tag{P47.1}
\]

这没有声称最终似然不能越界。第一次被选损失出现之前的 \(L_k\) 已受 \(\Lambda\) 控制，之后的非负损失由 \(L\) 的递减求和支付。若初始 \(\xi>\Lambda\)，原规则在零步停止，没有可计的回答损失。

使用这个上限时，先将它拉回原始完整电流样本。于是对可能依赖未来完整簇的非负 \(F\)，

\[
 E[J_gF]\le \Lambda E[F].
 \tag{P47.2}
\]

这里没有将未来事件穿过一步条件期望。只有真正可预测的得分才使用 \(E[\bar h_k\mid\mathcal F_k]=L_k v_k\)。

令 \(K\) 为原始完整电流中的已指定根簇，\(C_k\subseteq K\) 为实际已查询奇谱系。对任意确定整数半径 \(L\ge0\)，设

\[
 {\rm Bad}_L=\{\operatorname{dist}(\{x,y\},K)\le L+1\},\qquad
 {\rm Far}_{k,L}=\{\operatorname{dist}(\{x,y\},C_k)>L+1\}.
\]

GN 已证明的原全高斯目标估计给出

\[
 P({\rm Bad}_L)\le
 b_R(L):=\min\{1,\,2(2L+3)^3q_*(R)\}
 \le\min\{1,\,16(2L+3)^3\delta_R\}.
\]

因此对同一个有界归一化辅助事件 \(\chi_k\in[0,1]\)，

\[
 \boxed{
 0\le I_R-I_R^{\rm Far}(L)
 \le\min\{M_R,\ \Lambda b_R(L)\}.
 }
 \tag{P47.3}
\]

若原先的 IP-H \(p\) 矩假设可用，还可以保留旧的第三个上界 \(B_pb_R(L)^{1-1/p}\)，取三者最小值。新的 \(\Lambda b_R(L)\) 一项本身不需要该矩假设。

对既定 \(0<\theta<1\)、\(\Lambda=\delta_R^{-\theta}\) 与既定对数半径

\[
 L_\delta=\left\lfloor
 \frac{\gamma\log(1/\delta_R)}{12|\log t|}
 \right\rfloor,\qquad \gamma=\alpha+\theta/2>0,
\]

在实际 \(\delta_R\downarrow0\) 的尺度族上，

\[
 I_R-I_R^{\rm Far}(L_\delta)
 \le16(2L_\delta+3)^3\delta_R^{\,1-\theta}
 =O\!\left(\delta_R^{\,1-\theta}
             \log^3(1/\delta_R)\right)=o(1).
 \tag{P47.4}
\]

这是这一项误差的改进。原有 PQ／GN 正下界仍只在其原先的 H／IP-H、\(n_A\)、停止和保留区域假设下使用；本批没有证明这些假设，也没有得到一个无条件的完整正下界。

## 4. 新增二：把带源命中上余项完整求回原高斯标记

完整推导见 [QP](../../../minimum-lift-source-budget/review/preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-gaussian-query-root-source-hit-resummation.md)。

在一个真正被计入的非桥查询前缀上，原查询边为 \(e=\{u,v\}\)，两查询根物理相邻。记

\[
 D=H_k\setminus e,\quad S=S_{1,k},\quad S_2=S_{2,k},\quad
 s'=g_{H_k}(S\triangle\{x,y\}),\quad s_2=g_{H_k}(S_2).
\]

两个目标球的实际辅助外部电流分布保持 GN 所给的分布。令 \(r_0\) 为该外部没有正支撑分量同时触及两球的概率。它是在固定前缀上已经取完辅助期望的可预测数，满足 \(0\le r_0\le\chi_k\)。

因此原回答费用

\[
 J_0=E_P\sum_k h_k\,1_{{\rm Far}_{k,L_\delta}}r_0
\]

满足 \(0\le J_0\le I_R^{\rm ball}\le3\)。**没有由此得到 \(J_0\) 的正下界。** \(r_0\) 的测试律也不等于原始剩余两色电流律。

QP 沿用 SG 的精确查询行列式，在完整原标记和原前缀权重下得到

\[
 \boxed{J_0\le \ell_R+\mathcal X_{\rm hit}},
 \qquad 0\le\ell_R\le\delta_R.
 \tag{P47.5}
\]

无源命中部分由原始两点损失 \(\ell_R\) 支付。余项 \(\mathcal X_{\rm hit}\) 非负；不能从 \(J_0\le3\) 反推它有限。

现在定义实际删边图上的势与归一化单电流混合：

\[
 F_{D,w}(q)=\sum_z w_R(z)G_D(q,z),\qquad
 Q_{D,q}^{w}:
 \quad z\sim\frac{w_R(z)G_D(q,z)}{F_{D,w}(q)},
 \quad n\mid z\sim\mu_D^{q\triangle z}.
\]

保留 \(q=z\) 的物理标签和真空源边界；零相关项不定义虚假的条件概率。实际 Far 系数使相应退化标记不被计入。

在 \(Q_{D,u}^{w}\otimes Q_{D,v}^{w}\) 下，\(K_u,K_v\) 是两电流总支撑的完整物理根分量，\(U=K_u\cup K_v\)。设置

\[
 {\cal H}_{D,S}
 =1_{\{u\nleftrightarrow v\}}\,
  1_{\{|S\cap U|\ge2\}}\,
  g_{D\setminus U}(S\setminus U)^2 ,
\]

并把本来就依赖有序目标的实际系数保留为

\[
 c_k(x,y)=1_{\{k<\nu,\mathcal E_k,{\rm Far}_{k,L_\delta}\}}
          \frac{G_0(x,y)L_k r_0(x,y)}{s'(x,y)} .
\]

精确源分配、原始前缀密度和完整高斯求和给出

\[
 \boxed{
 \begin{aligned}
 \mathcal X_{\rm hit}
 &=\frac1{V_R^2}
   \sum_{k,\beta_k}
    w_aw_b\,t^{\,n_k+1}\zeta_{F_k+e_k}^{\,2}s_2\,
       F_{D,w}(u)F_{D,w}(v)\\
 &\quad\times
 E_{Q_{D,u}^{w}\otimes Q_{D,v}^{w}}
 \!\left[
 {\cal H}_{D,S}
 \{c_k(X_1,X_2)+c_k(X_2,X_1)\}
 \right].
 \end{aligned}}
 \tag{P47.6}
\]

这里 \(\beta_k\) 保留原生成标记 \(a,b\) 及其合法前缀。两个有序 \(c_k\) 不能合成未经证明的因子 2，因为停止、测试和 \(L_k\) 可能不对称。源分配在总整数电流上进行；路径可以交替使用两色。这里是两条独立单源对电流的辅助混合，没有为它们添加两条独立真空电流。

每个固定前缀的目标和由 \(c_k\le1/g_{H_k}(S)\) 及完整高斯的可和性控制。外层所有前缀的非负和用 Tonelli 定义，**即使固定 \(R\)，仍允许 \(\mathcal X_{\rm hit}=+\infty\)**。固定源、固定有限删除的临界过限通过可数完整有限根资料的总变差合同完成；没有把全局外部事件直接穿过弱收敛，也没有使用预期查询寿命。

## 5. 为什么这还没有支付长程响应

QP 保留了真正需要控制的三个部分：

1. 原始历史系数中的 \(L_k\)、\(s_2/s'\) 与全部物理标记；
2. 删边图 \(D\) 的实际两个相邻查询根，而非两个自由选取的独立 IIC 根；
3. 源命中奇偶与 \(g_{D\setminus U}(S\setminus U)^2\)。

粗略删除这些结构会回到

\[
 \mathcal X_{\rm hit}
 \le\int_{\rm nonbridge}\frac{1}{d_k s_k^2}\,d\mathscr L_R ,
 \qquad \mathscr L_R(1)=\ell_R\le\delta_R .
 \tag{P47.7}
\]

普通损失总质量很小，不控制含逆源因子的积分。这里 \(d_k=1+tG_D(u,v)\)、\(s_k=g_{H_k}(S)\)。原来的小源相关测试是上界，不能倒用为 \(s_k\) 的正下界。查询根 \(u\) 本来就在当前第一源中时，可贡献的源命中事件常已被外部源奇偶强迫；它不是一个额外的稀有远距离事件。

已知的四电流 IIC 几乎必然无限交叠也不填补此处：实际源响应是删边图上的两条单电流及其带权历史。IIC 定理附加真空电流，固定根之后再放大窗口；它既不去除这些真空，也不统一控制原高斯尺度、随机删除历史和逆源因子。IT 已将有限窗口、有限源转移和去除真空的费用分别保留。

Root 本次写出的 IIC 局部替代证明在去重后仅作为未审作者探索保存；没有另立新定理。局部目标球的全局源混合探索同样只存原稿，其中的兼容性指标、多出口项和剩余源核均未支付，不计入本批采用范围。

## 6. 下一步与实际核验

下一步仍针对同一个原始响应：利用新的 cap 扩大可支付的解析邻域，并在源重组中保留真实回答与源奇偶产生的抵消，避免不必要地把有限原费用扩大成可能无穷的正项和。后续作者稿需要自己的冻结对象及新的完整非作者审阅，不能继承本批审票。

后到 SSW 的无条件前缀结果可用于判断已有的早期费用。它没有给出可以任意指定的增长速率，也没有支付同一 \(\chi\) 费用的晚期部分。任何将它接入新证明的具体应用须另行记录所用来源和完整权重。

结构检查已通过：1,399个canonical文件、138条当前记录、283个claims、66个sources；942个当前依赖路径、937个blob pins、3,350个Markdown本地链接、13个负控制，以及10组／46个恢复成员通过。首次检查发现两个新记录的状态前缀大小写不合既有格式；只修正首字母后通过，未改变证明、审稿或检查器。此项核验不认证数学证明或依赖声明完整性。

当前状态：新的完整独立非作者审阅与结构检查均已通过，内容尚待提交；实际内容提交、完整回读及回执只在发生后登记。原始O1–O5全部开放。
