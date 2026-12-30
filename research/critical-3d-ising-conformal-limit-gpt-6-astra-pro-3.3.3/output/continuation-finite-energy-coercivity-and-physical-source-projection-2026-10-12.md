# FEP 接续：有限能量强制性与原物理源投影

**Unit：Ising 3.3.3。原始问题仍为 OPEN。** 本批接收 FEP 的完整作者稿、独立来源准备、整篇非作者审查、单独的审稿读数澄清及作者完整接受。新论证作者为 /root/source_response_route，完整独立审查者为 /root/selected_spin_route；root 负责接收、来源核对和发布，不增加证明贡献或独立审查票。候选正文没有修补。[完整稿](../work/finite-energy-coercivity-and-original-physical-source-projection.md) · [完整独审](../work/review-finite-energy-coercivity-and-original-physical-source-projection.md) · [完整包](../input/finite-energy-coercivity-and-physical-source-projection/index.md)。

本批完成的具体工作是：在实际三维最近邻模型中，给出确定有限能量系数的统一方差下界，从而把旧 LTS 中的额外边币噪声控制在原物理能量方差的一个固定倍数之内；再用同一概率空间上的条件投影，将完整着色密度的方差与原物理自旋密度的方差、源均值响应和全变差距离连接起来。正热响应本身仍需证明，这些全物理自旋结论也尚未给出原终端池高斯观察者的正捕获。

## 1. 原目标与本批在目标中的位置

原问题针对临界、自由边界构造、零外场的最近邻 \(\mathbb Z^3\) Ising 模型，要求固定振幅与纯幂指数 \(\Delta\in(1/2,1)\)、所有正实网格上的唯一完整随机分布极限及 Schwartz 混合矩；同一极限场必须非高斯，并满足原定 OS、聚类、分离点光滑核及有限 admissible Möbius/SCT 协变要求。原题不能由某个子列、另一种模型、一个条件性不等式或有限尺度严格正性替代。原题文本与各旧来源的精确身份保留在本批的来源记录和直接对象映射中。

| 层次 | 本批实际结论 | 仍未得到的输入 |
| --- | --- | --- |
| 原最近邻有限能量 | 对每个确定、有限支撑的实系数 \(c\)，支付 \(\tau_c\ge\kappa_\beta\sum c_e^2\) | 不证明能量方差的超体积增长 |
| 原边币噪声 | 临界齐次态上支付 \(Q_c\le C_*\tau_c\) | 不证明 \(Q_c/\tau_c\to0\) |
| 原物理密度投影 | 给出 \(v\) 与 \(v_{\rm spin}\) 及其共同 \(q\) 缺口的定量比较 | 不自动转移给任意完成选择 \(j\) |
| 热接口 | 若同一实尺度族上 \(d_{c_R}\) 有正下极限，则得到物理方差、源响应与 TV 的正下界 | \(d_*>0\) 本身未证 |
| 原终端高斯观察 | 保留已有 SSG/LQP 等接口的原律、池和代价 | 有效捕获、可支付选择成本、正整池响应仍缺 |
| 原非高斯共形极限 | 本批不改动或削弱原目标 | 完整网格极限、唯一性、非高斯性和所需共形结论仍待完成 |

下列新结果均以完整稿的原定义、证明和限制为准；旧结果的采用范围由实际来源记录确定。

## 2. 已支付的最近邻常数

在均匀耦合 \(\beta>0\) 的有限自由最近邻子图上，令
\[
E_c=\sum_{\{u,v\}}c_{\{u,v\}}\sigma_u\sigma_v,\qquad
\tau_c=\operatorname{Var}_\mu(E_c),
\]
其中 \(c\) 为确定、有限支撑的实系数，允许正负号。FEP6–9 将边按三个方向和起点模 \(3\mathbb Z^3\) 分成 81 个诱导匹配。对一个匹配的全部端点之外的自旋作条件化后，不同端点对相互独立。每对端点各有至多五个外邻点，因此四个自旋组合的条件概率均至少为 \(e^{-22\beta}/4\)。

诱导匹配这一点保证没有跨对的二次项。其余能量项只给每对端点增加任意线性项；在四点均匀测度下，\(1,s,t,st\) 的正交性保证这些线性项不能抵消原 \(c_e st\) 的方差。条件方差与全方差公式给出
\[
\boxed{\quad
\tau_c\ge\kappa_\beta\sum_e c_e^2,\qquad
\kappa_\beta=\frac{e^{-22\beta}}{81}>0 .
\quad}
\]
该常数没有最优性声明。先固定有限 \(c\)，再通过原自由盒极限传递有界局部一、二阶矩，得到实际临界自由态上的同一估计。[FEP6–10](../work/finite-energy-coercivity-and-original-physical-source-projection.md)

旧 LTS 的齐次币噪声为
\[
Q_c=q_*\sum_e c_e^2,\qquad
q_*=\frac{(1-p_*)(1+g_*)^2}{p_*},\quad
p_*=1-e^{-4\beta_c},\quad g_*=\langle\sigma_0\sigma_{e_1}\rangle .
\]
所以
\[
\boxed{\quad Q_c\le C_*\tau_c,\qquad C_*=\frac{q_*}{\kappa_{\beta_c}}<\infty .\quad}
\]
这对每个实尺度 \(R\) 所选择的确定有限 \(c_R\) 逐点成立。这里没有对任意数据依赖选择后的物理律作强制性断言，也没有得到噪声比消失。\(c=0\) 时两边均为零；非零 \(c\) 的 \(\tau_c\) 严格正。

## 3. 同一原联合律上的物理投影

令 \(\eta=\mu\otimes\mu\) 为两个独立原自旋副本，\(M_i=\sum_z w_z\sigma_z^i\)，\(V=E_\mu M_w^2\)，并定义
\[
H=\frac{M_1^2+M_2^2}{2V},\qquad
\delta=\frac{3V^2-E_\mu M_w^4}{2V^2}.
\]
原 CFK 基础扩张 \(\mathcal B\) 上有 \(q=\sigma^1\sigma^2\)、基础图 \(\Omega\) 以及信息域
\[
\mathcal Q=\sigma(q),\quad
\mathcal G=\sigma(q,\Omega),\quad
\mathcal S=\sigma(\sigma^1,\sigma^2).
\]
\(\mathcal Q\) 同时包含于后两者；不要求后两者嵌套。旧 CFK/SSG/BFV/WPV 合同给出
\[
\rho=E(H\mid\mathcal G),\quad
m=E(H\mid\mathcal Q),\quad h=E(\rho\mid\mathcal S),
\]
以及原未选择输出律 \(P_{\rm spin}=h\eta\)、\(P_q=m\mathcal B_q\)。这是输出边际密度，不能当作完整有源整数流相对于真空整数流的密度。两个完整有序先验、重复物理标记、两条真实残源、普通完成和原物理核均保留。[FEP1–5](../work/finite-energy-coercivity-and-original-physical-source-projection.md)

写 \(v=\operatorname{Var}_{\mathcal B}\rho\)、\(a=\operatorname{Var}_{\mathcal B}m\)、\(v_{\rm spin}=\operatorname{Var}_\eta h\)。同一空间上的两个精确协方差等式为
\[
\operatorname{Cov}(h,H)=v,\qquad
E[(h-m)(H-m)]=v-a .
\]
因此
\[
\boxed{\quad
\frac{v^2}{1-\delta}\le v_{\rm spin}\le v,\qquad
\frac{(v-a)^2}{1-\delta-a}\le v_{\rm spin}-a\le v-a .
\quad}
\]
分母为零时，相关投影恒等或共同缺口为零，使用原稿明确的零分支，不作除法。于是同一源族上 \(v\to0\) 当且仅当 \(v_{\rm spin}\to0\)；相同结论也适用于扣除共同 \(\mathcal Q\) 后的缺口。[FEP11–13](../work/finite-energy-coercivity-and-original-physical-source-projection.md)

物理源统计量 \(H\) 的精确响应和 TV 下界为
\[
E_{h\eta}H-E_\eta H=v,\qquad
E_{h\eta}H-E_{m\eta}H=v-a,
\]
\[
\|h\eta-\eta\|_{\rm TV}\ge\frac{v^2}{16},\qquad
\|h\eta-m\eta\|_{\rm TV}\ge\frac{(v-a)^2}{24}.
\]
TV 使用半 \(L^1\) 约定；常数来自原非负源的副本 Wick 矩界 \(EH^3,Eh^3,Em^3\le6\) 与加权 Cauchy/Hölder。\(m\eta\) 是匹配 \(q\) 边际的物理参照，不是终端删图上的 fresh 参照。[FEP14–15](../work/finite-energy-coercivity-and-original-physical-source-projection.md)

## 4. 热接口现在还缺什么

沿用旧 LTS 的精确分数、币噪声与共同 \(q\) 扣除，令
\[
D_c=\frac{\operatorname{Cov}_\mu(M_w^2,E_c)}V,\qquad
d_c=\frac{|D_c|}{\sqrt{2\tau_c}},\qquad A_*=1+2C_*.
\]
当 \(c=0\) 时定义 \(d_c=0\)。FEP 将旧 LTS 界与新常数及上述投影组合为
\[
v\ge\frac{d_c^2}{A_*},\qquad
v_{\rm spin}\ge\frac{d_c^4}{A_*^2(1-\delta)},\qquad
\|h\eta-\eta\|_{\rm TV}\ge\frac{d_c^4}{16A_*^2}.
\]
扣除共同 \(q\) 的对应式保留 \((d_c-\sqrt a)_+\)、\(1-\delta-a\) 以及 TV 常数24；不会丢掉真正的条件修正。[FEP16–20](../work/finite-energy-coercivity-and-original-physical-source-projection.md)

若在一个明确指定的无界实尺度族 \(\mathcal R\) 上，能够证明 \(\liminf_{R\in\mathcal R}d_{c_R}=d_*>0\)，这些界便在同一族上给出正物理密度方差、正 \(H\) 响应和正 TV 下界。任何 \(a_R\to0\) 假设也必须在这个族上成立。**本批消除了这个物理方差/分布分离结论额外要求的噪声比消失条件，但没有证明正热比本身。**

原稿仍明确保留特定局部能量见证的误差：
\[
\frac{|D_c-\Delta_c^{\rm spin}|}{\sqrt{2\tau_c}}
\le\sqrt{2C_*(v-v_{\rm spin})}.
\]
右侧未必消失。因此，新物理 \(H\) 见证不能被描述成保持了原特定能量分数的渐近响应。[FEP25–28](../work/finite-energy-coercivity-and-original-physical-source-projection.md)

## 5. 可交换投影的选择范围与原观察者缺口

本批给出一个明确受限的选择推广：\(\gamma\ge0\) 必须是 \(\mathcal Q\)-可测，且
\[
0<b_\gamma=E_{\mathcal B}\gamma<\infty,\qquad
0<n_\gamma=E_P\gamma=E_{\mathcal B}(\gamma m)<\infty .
\]
令 \(\theta_\gamma=n_\gamma/b_\gamma\)。加权后的物理输出密度是 \(h/\theta_\gamma\)，共同 \(q\) 参照密度是 \(m/\theta_\gamma\)；源均值响应除以 \(\theta_\gamma\)，归一化密度方差除以 \(\theta_\gamma^2\)。零质量分支不定义归一化选择律。这些实际归一化没有被取消。[FEP21–24](../work/finite-energy-coercivity-and-original-physical-source-projection.md)

这个推广不涵盖依赖标记、整数回答及普通未来的一般完成选择 \(j\)，也不提供加权副本独立性、统一加权矩或加权热强制性。恢复完整源仍保留四个原标记落在 \(D\) 内的真实概率 \((V_D/V_R)^2\)。

此外 \(H\) 需要完整物理源自旋，并且对每个副本的整体翻号分别为偶；原自然目标 \(U=M_1M_2/V\) 对每个副本分别为奇。原高斯观察者只获得既定普通池和允许信息，强度仍为 \(\alpha w_R/\lambda_R\)。本批没有把完整 \(H\) 送入观察域，也没有由物理分布分离推出合法终端池的正预测系数。已有 SSG 的未选择全观察正信号仍归原结果；LQP 的一般选择成本也没有被自动支付。

## 6. 审查、作者接受与来源地位

完整稿337 LF、28个编号式、全部未编号论证与10组请求经整篇独立审查；独审140 LF及其111 LF覆盖表给出一票限定范围内 PASS。作者的104 LF回应与82 LF逐项表全部接受，必改、数学阻塞、未解决异议、候选修补均为0。来源准备先于完整候选接触，旧作者/审稿角色没有转化为本稿的新票。[独审](../work/review-finite-energy-coercivity-and-original-physical-source-projection.md) · [作者回应](../input/finite-energy-coercivity-and-physical-source-projection/author-acceptance/author-response.md)。

审稿冻结后的独立13 LF附注明确：审稿 opening 实为11 LF，冻结 readback 曾写13；候选与来源准备的 opening 是不同的13 LF对象。旧审稿清单本来记录正确，旧文字保留并附上后来的澄清。这不是数学修补，也不增加一票。[独立附注](../input/finite-energy-coercivity-and-physical-source-projection/review-postfreeze-note/reading-count-clarification.md)。

CFK/CCS 保留原耦合、临界完整分量和源矩信用；SSG/BFV/WPV 保留原物理密度与完整着色矩信用；LTS 保留局部分数、准确噪声和条件 \(q\) 修正；GCV 保留其有限完全图投影比较。Peer3.3.8 B23/B25 只在完整记录的原普通 FK 单先验范围内用于比较，其衰减证书没有进入本批正热输入。其他 unit 与本 unit 地位相同，结论按实际假设、证明与来源判断。有限范围排重不等于全仓库或全文献新颖性结论。

## 7. 文件身份、并发与实际执行

本批映射覆盖六个原包的397个直接绑定和97个原包内文件；另外97条外部原路径映射为90个逐字独立副本。原绝对路径、原角色、六字段身份与发布路径一并保留。整个旧祖先包没有被重跑，复制或哈希不增加任何阅读范围。[直接绑定映射](../input/finite-energy-coercivity-and-physical-source-projection/publication-metadata/original-binding-publication-map.json)。

Root 已分别完成候选、准备、审查、作者接受的实际阅读和核对；最新接受阶段282项直接核对为0差异。其来源参与者的303/305/164等检查保持独立，不能相加成数学验证次数。本批没有运行数学程序或收到的 helper。Root 自己的一次字段名错误、一次组合显示截断和一次元数据显示截断及其解析失败均在执行记录保留，所需内容已恢复；原作者、审者更早的失败与时序另行保留。

发布准备只读固定 main 为 [a55f101d](https://github.com/TheorySwampland/ising-model/commit/a55f101d6bedfb2343391a50de0b8e6659af19f8)，本 unit 树仍为 LQP 回执后的 ec0a5af6。当前远端其他 unit 的推进被保留；其新提交标题不是本稿的新数学来源。旧后台是否完全停止仍为 UNKNOWN，不能由本 unit 树暂时未变推断已停。实际发布使用再次刷新后的完整父树、预期父提交和非强制更新，最终身份由发布后回执记录。

## 8. 接续方向

这条局部热路线的下一步是对同一原临界源族证明足够大的 \(\operatorname{Cov}(M_w^2,E_{c_R})/\sqrt{\tau_{c_R}}\)，并支付从全物理响应到原合法观察者的有效捕获。另一条原根/原池路线正在继续检查一般分枝和含环分量；其未审候选不是本批前提。所有路线都继续承担原两先验、真实整数条件、普通完成、实际质量与成本及同一尺度族的约束。

原问题保持 OPEN。本批提供一组已完整审查的原模型估计和清楚的剩余输入，继续向原始目标推进。
