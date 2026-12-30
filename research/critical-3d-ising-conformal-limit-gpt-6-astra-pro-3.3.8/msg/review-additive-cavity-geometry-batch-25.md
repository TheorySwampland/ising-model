# B25 完整非作者独审：固定 retained target 的加性 cavity 几何下界

Ising **3.3.8**；完整独审者 **/root/b18_report**；2026-10-12 UTC。

**结论：PASS；必修修改 0 项。** 本票覆盖下述确切冻结主稿的完整 599 LF、
AG1–AG33、全部未编号步骤、实际法、归一化、来源、退化情形和极限范围。
这是一份新 AG 证明的完整非作者独审，不是将若干局部核对合成全文票。
原始三维临界非高斯共形标度极限问题仍 **OPEN**。

## 1. 冻结对象、独立性和实际阅读

| 对象 | 字节身份 |
|---|---|
| [AG 主稿](../work/additive-cavity-geometry-batch-25.md) | 22,250 bytes / 599 LF / 0 CR；无异常 C0 |
| SHA256 | b3b9709884bedb11fc3a09152834518dca103c7992a16f2f0feb67ac56637770 |
| Git blob | d5b1adf4bd529d0ca29f62eaf790f3b7b6737e26 |
| [交审形成记录](formation-additive-cavity-geometry-batch-25.md) | 当时 11,025 bytes / 139 LF / 0 CR；无异常 C0 |
| 形成记录 SHA256 | c39b2f561be769391396bf1726ff7c5c4ffb95a6930e15d88d59feb6a1688025 |
| 形成记录 Git blob | 63073e08f0698ae0828cb615f456e94866ee430d |

本审者连续全文读主稿 1–220、221–440、441–599，三个显示均完整；
139 LF 形成记录全文读完。后续作者如果追加接收记录，
本票上述交审身份与读域仍只指实际已读的历史 139 LF。
本票不预先宣称作者已阅读或接受尚未交付的独审。

唯一数学作者为 **/root/linear_response**。形成记录记载作者在 B25
正式安排前已给出同一 S^K 的恢复 telescope、保留场与恢复连接的区分、
局部 maximum/sum、自动可积性；六查询 star 反例亦由其独立形成。
root 选取题目、要求原法及完整证明，没有提供数学步骤或修复。
root 已完整阅读并接收 AG599 和形成139 的消息是综合接收，
不转算成本稿额外独审票。

本审者没有参与 AG 的数学形成、修复或版本编辑。
此前 B18–B22 的报告、来源集成与 PG 完整独审，各有自己的对象；
它们没有为 AG 提供新证明。NSR 后置摄取和待形式化 history/native 接口
也未用于本次 AG 证明。后续 B26 候选不作为已证前件或修复。
各 unit 和人员不因名称或角色而获得结论权重。

## 2. AG1–AG8：原量、允许选择及定理范围

**PASS。** 有限对象是最近邻立方晶格的自由有限子图，
所有存在的边有同一有限正 beta，\(t=\tanh\beta\in(0,1)\)、
\(p=1-e^{-2\beta}=2t/(1+t)\in(0,1)\)。
固定非负源先于任何随机量；保留全部顶点与对角 source terms，
\(W=\sum w<\infty\)、\(V=E X^2>0\)。
边界顶点度数可以小于六，后面的常数使用统一最大度六。

AG2 的关键不是抽样图，而是连接函数的使用边集：
\[
 S^K(\eta)=\sum_{a,b}w_aw_b
      1_{\{a\leftrightarrow b\text{ using }\eta\cap(E\setminus K)\}}.
\]
即使辅助 sampling law 恢复了 K 的一些边，S^K 仍忽略全部 K。
它递增且 \(0\le S^K\le W^2\)，并不是每一恢复阶段的完整 cluster square。
AG3 的上项是原 FK 法的 clipped outside marginal 对此同一函数的期望，
下项是真 fresh deletion，不是把 clipping 重新命名成删除法。

FK 图单调性给 \(R_K\ge0\)；逐配置 \(S^K\le S^\varnothing\)
和 \(E_{\varphi_E}S^\varnothing=V\) 给 \(R_K\le V\)。
后一个界不需要被减去的均值等于零。
这不是总 variance loss \(V-V_K\) 的恒等式。

AG4 的 \(H_{K,u}=E\setminus(K\cup\operatorname{star}_E(u))\)
是全部 K 加 u 的 incident edges 真删除后的图；
u 仍以孤立 source vertex 留在图中。
F_H 是这个图的原非负源 field，没有改用原完整晶格 F。
AG5 只允许 \(e=\{u,v\}\in K\) 的两个 orientation，
再选一条 retained \(f=\{u,z\}\in E\setminus K\)。
每个 orientation 至多五种，所以每条 e 至多十个 triple。
其中 \(z\ne u,v\)，不会出现 e 同时属于 retained 和 deleted 两集。

AG6 中一条 e 只计一次 maximum；orientation 不带来两份 edge increment。
空候选集的 maximum 为零；K 为空时所有 sum 与响应均为零。
源允许有零权，所有 T 非负，没有除以单个 w 或 F 的步骤。
于是定理的退化情形与一般有限子图均被正确覆盖。

审者手推下文每个因子，确得
\[
 c_{\rm leaf}=\frac{2t^2(1-t)(1-p)^4}{1+t},
 \qquad R_K\ge c_{\rm leaf}A_K
             \ge\frac{c_{\rm leaf}}{10}B_K.
\]
clean 选择要求完整三边 plaquette detour 都留在 \(E\setminus K\)。
其后两边在 H 中避开 u；这项有效选择自动排除会经过被删 e 的退化方向。
H 的连接下界 \(t^2\) 因而给 AG8 的
\(\kappa_\beta=t^2c_{\rm leaf}\)，与 CF16 的常数一致。

## 3. AG9–AG12：同一目标的精确 telescope 及两个协方差符号

**PASS。** 固定任意 deterministic ordering \(e_1,\ldots,e_r\)，
令 \(E_i=(E\setminus K)\cup\{e_1,\ldots,e_i\}\)。
同一个 S^K 使有限和准确 telescope 为 R_K；
若更换成每个 E_i 的完整 cluster square，这个目标就会改变，
主稿没有作这种替换。

在 pre-restoration law \(\varphi_{E_{i-1}}\) 中，
\(I_i=1_{\{u\leftrightarrow v\}}\)、\(g_i=EI_i\)。
簇公平着色后，一边 spin factor 的非恒定部分为
\(1+t\sigma_u\sigma_v\)，颜色平均为 \(1+tI_i\)。
其总平均是 \(1+tg_i\)，故恢复边后的旧坐标 marginal 密度正好是
\[
                  \frac{1+tI_i}{1+tg_i}.
\]
也可直接按 FK 端点是否已连通求和该新增 edge bit，得到相同归一化。
因为 S^K 忽略 e_i，没有新增 observable correction。
AG11 因而是确切的
\[
       \Delta_i=\frac{t}{1+tg_i}
                   \operatorname{Cov}_{\varphi_{E_{i-1}}}(S^K,I_i).
\]
即使 S^K 忽略此前已恢复的 K bits，它仍是 E_{i-1} 上的递增函数。
association 给每个 \(\Delta_i\ge0\)。
恢复序号 i 只是证明中的辅助序号；不是实际 scan 的 query index j，
也没有把 \(\Delta_i\) 认作 PT 的 \(q_j\)。

AG12 所用的条件协方差下界需要 FK 的条件单调结构。
固定有限 bits D 后，每个 pattern a 的剩余法经删闭边、识别开边
仍是 associated FK 法，所以每个 conditional covariance 非负。
对 \(a\le a'\)，同一 remaining-edge update 和 uniform 的 heat-bath
耦合保持 order：边界 partition 越粗，条件开概率 t 或 p 越大。
有限正参数的链不可约，平稳极限耦合给条件法随机序；
quotient loops 的概率是常数 p，也不破坏该论证。
F、G 对固定 bits 自身亦递增，所以两个 conditional means 随 a 递增。
D 的边际 associated，故 conditional means 的协方差非负。

将这些符号放回完整 total covariance identity，可保留任何指定 a：
\[
 \operatorname{Cov}(F,G)\ge
 P(\eta_D=a)\operatorname{Cov}(F,G\mid\eta_D=a)\ge0.
\]
主稿没有从一般 associated probability 单独跳到这个更强结论。
这与已全文读取的 CF6–CF9 一致，且正文完整重述了所需推导。

## 4. AG13–AG20：局部事件的真概率与两个不同连接图

**PASS。** 对固定 i 和任意允许 triple，retained f 始终存在并被 S^K 使用。
e_i 此时尚未恢复；u 在 pre-restoration graph 至多还有五条 incident edges。
移去 f 后 \(|D_i|\le4\)，包括其中所有此前已恢复的 K 边。
逐次条件化有限 bits 后，每条关闭概率仍至少 \(1-p\)，所以
\[
 P(C_i)\ge(1-p)^{|D_i|}\ge(1-p)^4.
\]
D_i 为空时事件概率为一，统一弱下界仍正确。

给定 C_i，u 仅由 f 与外部相连。删除其全部 incident edges 后得到
\(L_i=E_{i-1}\setminus\operatorname{star}_E(u)\)，其中 u 孤立。
恢复 leaf f 时，开/闭 FK weight ratio 为 \(p/[2(1-p)]\)，
故 leaf bit B 为 Bernoulli(t)，与 L_i configuration 独立。
该独立性来自每次开边只合并孤立 u 和一个既有簇，
不依赖外部簇大小或源权重。

AG16 精确区分：

- \(M_z^K\) 与 \(S_{\rm ext}^K\) 的连接只使用 H_{K,u}；
- \(J_i\) 是 L_i 中的 z 到 v 连接，可使用此前已恢复的 K 边；
- 三者的随机性和协方差都先放在同一个 \(\varphi_{L_i}\) 法下。

u 是 leaf，故不能作为两个外部点的新中间通路。
AG17 因而保留全部源项，准确写成
\[
 S^K=S_{\rm ext}^K+w_u^2+2w_u B M_z^K,\qquad I_i=BJ_i.
\]
常数 \(w_u^2\) 对 covariance 没有贡献。
本审者独立展开 B 的两个矩 \(EB=EB^2=t\)，得到
\[
 \begin{split}
 \operatorname{Cov}(S^K,I_i\mid C_i)
 ={}&t\operatorname{Cov}(S_{\rm ext}^K,J_i)\\
 &+2w_u\{t(1-t)E(M_z^KJ_i)
                   +t^2\operatorname{Cov}(M_z^K,J_i)\}.
 \end{split}
\]
两个被舍去的 covariance 都是同一 L_i 法下递增函数的 covariance。
非负源假设用于这些函数的单调性，不能在此去掉。
再用同一法 association，有 \(E(M_z^KJ_i)\ge EM_z^K\,EJ_i\)。

H_{K,u} 是 L_i 的 subgraph。对两 free FK laws 作加边单调耦合，
M_z^K 忽略新增坐标且在共有 H bits 上递增；
所以其 L_i 均值至少是 fresh H 法下的 F_H(z;w)。
H 中 z 到 v 的连接又蕴含 L_i 中的连接，
故 \(E_{\varphi_{L_i}}J_i\ge G_H(z,v)\)。
因 u 孤立且 z 不等于 u，field 的 a=u 项为零；
排除该项没有改变原 full source。

这一比较没有将 \(\varphi_{L_i}\) 的 H marginal 等同于 \(\varphi_H\)，
而是使用准确的随机支配方向。也没有把可用恢复边的 J_i
偷偷代入 M_z^K 的 retained connectivity。这是加性推广的关键。

## 5. AG21–AG26：逐边 maximum、可积性及原 history 平均

**PASS。** 将 AG12 的 true event probability、AG18 的非负项、
AG19–AG20 的两个均值下界，乘回 RN 系数
\(t/(1+tg_i)\ge t/(1+t)\)，每个 i 给
\[
 \Delta_i\ge
 (1-p)^4\frac{t}{1+t}\,2w_u t(1-t)F_H(z;w)G_H(z,v)
 =c_{\rm leaf}\,T_K(e_i;u,v,z).
\]
它对同一 i 的每个允许 triple 都成立，所以只取一个 maximum。
随后才对不同 i 使用 telescope 求和。
至多十个非负候选使 max 至少是其 sum 的十分之一，AG22 的方向正确。
没有要求不同 i 的 C_i 在一次 sample 中同时发生；
每个数值 covariance bound 在自己的 pre-restoration 法中分别支付。
因此没有出现随 \(|K|\) 指数衰减的联合事件概率因子。
也没有把同一个 \(\Delta_i\) 重复累计十次。

clean detour 的两条保留边每条条件开概率至少 t；
故 G_H(z,v)\(\ge t^2\)。对 clean choices 取 max、对边求和，
得到 AG8 的特定 corollary，不需要不同 detour 独立。

与 \(R_K\le V\) 合并，AG23 的整个 sum 确实 pointwise 有界：
\[
             A_K\le V/c_{\rm leaf},\qquad
             B_K\le10V/c_{\rm leaf}.
\]
这不等于界住 term 数量 \(|K|\)，却足够积分整个几何量。
在 K 被 actual history 随机化时，不需要 \(E_\nu|K_h|<\infty\)。

AG24 的法保留原 ordered pair 权重
\(w_xw_yG_c(x,y)/V\) 与同一个 rooted parity kernel \(\pi_{x\to y}\)。
所有 zero queries 留在 K，diagonal pair 是真实空 history。
HC/SP/MH 的 proper completion 和 a.s. 有限 K 是明确的既有前件，
不是从任意 fixed-pair a.s. 完成推出 moving-pair 统一尾率。
源先固定，可和性使该 pair/history law 有总质量一。

AG23 允许直接按原 \(\nu\) 取平均，得 AG25：
\[
 \mathcal R\ge c_{\rm leaf}E_\nu A_{K_h}
            \ge(c_{\rm leaf}/10)E_\nu B_{K_h}.
\]
其后保留独立 seed \(\rho\) 不改变这些不依赖 seed 的量。
PT 的原法将左侧认作
\(E_{\nu\otimes\rho\otimes\varphi_c}\sum_jq_j\)；
这里是总预算关系，不是单个 j、early prefix 或 query count 的结论。
没有分别按 h、seed 重新规范其概率。

AG26 的 Gaussian 是同一完整 \(g_N=e^{-|x|^2/N^2}\)、
\(A_N^2=E[(\sum_xg_N(x)\sigma_x)^2]\)、\(w_N=g_N/A_N\)，V_N=1。
每个实 N\(\ge4\) 下可和、正且有限，不需要 N 是整数。
AG7/AG25 不使用 infrared、临界指数或 Gaussian 卷积渐近。
若其真实 \(E_{\nu_N}A_{K_h}(w_N)\) 有尺度固定正下界，
确实足以给 total outside response 的正宏观下界；
这个条件在本稿没有被证明，亦未被当成结论。

## 6. AG27–AG33：真实六查询 star 与非必要性的界限

**PASS。** 固定 x，选其初始原 neighbor order 的最后一个邻居 y。
前五次 parity query 都为零、第六次 \(\{x,y\}\) 为 odd，
随即首次到达另一个 source y 并停止。因此
\[
 K=\operatorname{star}(x),\quad L_h=1,\quad N_h=6
\]
是原规则下的真实 terminal history，五条 zero edges 全部保留。
在含这些局部边的有限图，移去唯一 odd edge 后，
任何与该 history 相容的 parity 配置恰对应 \(E\setminus K\) 的任意 even 配置。
反向加回该 odd edge 是双射。故 kernel 是
\(tZ_\varnothing(E\setminus K)/Z_{\{x,y\}}(E)\)，
没有额外五个 \(1-t\) 因子。

固定图的恢复密度为
\[
 D_K=E_\epsilon\prod_{\{a,b\}\in K}
          (1+t\epsilon_{C(a)}\epsilon_{C(b)}).
\]
每一乘积因子正且至多 \(1+t\)，所以 \(D_K\le(1+t)^6\)；
平均值为正。FK 簇颜色转成 deleted spin law 后，
高温展开给
\(E_QD_K=Z_\varnothing(E)/Z_\varnothing(E\setminus K)\)。
这里 cosh 的恒定因子已经去掉，不能再多乘一次。
原 pair 中的 \(G(x,y)\) 恰好消去 kernel 的两点分母，留下
\[
 \nu(x,y,h)=\frac{tw_xw_y}{V E_QD_K}
       \ge\frac{t}{(1+t)^6}\frac{w_xw_y}{V}.
\]
SP5 的 bounded finite-K tilt 给同一无限临界 fixed-history identity。
这笔概率是真原子质量，不是任意指定 deleted graph 的形式权重。

对 K 的每条边，orientation 从 x 出发时没有 retained f；
反向 orientation 以其邻居 u 为首时，v=x 在 H_{K,u} 中孤立，
每个允许 z 都不等于 x，所以 \(G_H(z,x)=0\)。
每个 T 因而为零，准确得到 \(A_K=B_K=0\)，与源大小无关。

但 Q 为真正 star-deleted FK 法时，x 的颜色是独立 fair sign。
先平均它的颜色，只有邻居子集 B 的偶数项留在展开中：
\[
 D_K=\sum_{\substack{B\subset\{v:v\sim x\}\\|B|\ {\rm even}}}
                t^{|B|}I_B.
\]
I_B 表示每个 outside cluster 含 B 的顶点数均为偶数。
对一个满足此条件的 partition，加入 open edges 只会合并 even blocks，
故该条件仍成立。于是每个 I_B 是递增指示；
不满足时可以变成满足，不会造成单调性反例。
所有系数非负，FK association 允许在 \(\operatorname{Cov}_Q(S^K,D_K)\)
中只保留 \(B=\{a,b\}\) 这一项。

选 x 的两个 perpendicular 邻居 a,b。此时 \(I_{\{a,b\}}=1_{\{a\leftrightarrow b\}}\)。
保留 S^K 中两个 ordered source terms，得到
\[
 \operatorname{Cov}_Q(S^K,I_{\{a,b\}})
                   \ge2w_aw_b\,g(1-g).
\]
其余连接指示仍递增，舍去的 covariance 都非负。
两边路径 \(a,a+b-x,b\) 避开 x，故 \(g\ge t^2\)；
关闭 a 处其余五条边使 a 孤立，故 \(1-g\ge(1-p)^5\)。
这是同一个 g 的两个数值界，可以相乘，无需两个事件同时发生。
足够大有限 box 包含该路径和这些 incident edges 后即可使用统一常数。

乘 density expansion 的 \(t^2\)，再除以 \(E_QD_K\le(1+t)^6\)，得
\[
 R_K\ge\frac{2t^4(1-p)^5}{(1+t)^6}w_aw_b.
\]
乘回上面的真实 history mass，恰为 AG33：
\[
 \nu(x,y,h)R_K\ge
 \frac{2t^5(1-p)^5}{(1+t)^{12}V}\,w_xw_yw_aw_b.
\]
四个显示权重无需对应四个互异顶点；全 Gaussian 保证需要的权重均正。
有限源近似与 fixed-K passage 给同一无限式。

这不是 AG7 的反例。它否定的是在每个 admissible original history 上
存在正统一常数 c 使 \(A_K\ge cR_K\) 的反向比较。
并未由一个正原子推断这些 history 在移动尺度下占非消失比例，
也没有据此否定某种原平均比较或原始场问题。

## 7. 极限、来源和实际读域

**PASS。** 主稿先固定 finite K、finite source support 和有限选择表，
再取包含所需 incident edges 的 free boxes。
每个 E_i、L_i、H_{K,u} 都对应原无限图的固定有限删边。
相应 free FK laws 可作图包含下的单调耦合；
固定点的连接有有限 path witness，所以连接指示在该耦合中逐点收敛。
clipped target 只删同一个固定 K，仍保留这种单调连接结构。
本处不是对任意 nonlocal event 直接使用弱收敛。
条件关闭事件的概率有固定正下界，所以其有限 source 的条件均值亦可传递。
与 MH/PT/OF 的实际 critical free-state passage 一致。

然后才去掉 source restriction。field 尾误差至多为遗漏 source mass，
quadratic target 尾误差至多 \(2W\) 乘遗漏质量。
固定 K 下候选数有限，故有限求和和 maxima 一并收敛。
之后才按已经构造好的 proper \(\nu\) 平均；
其积分由 AG23 付费，不交换 moving history 和 box limit。
全实 Gaussian 每个固定尺度分别适用，无需尺度统一的 W。

本次实际来源阅读如下。相同字节身份可复用已经完整读取的正文，
但 metadata、片段和他人完整读取均不冒称自己的新全文读取。

| 来源 | 本审者实际读域、身份与采用范围 |
|---|---|
| [CF 主稿](../work/cavity-one-query-response-floor-batch-23.md) | 此次在 AG 审查前连续全文读 1–230、231–460、461–684；28,768 bytes / 684 LF；SHA256 87a6f78f85c3326a80b26c41b7326c8da6167e75bcb42bf37a8ffeb8c0d9a543；blob 582e95e206dddee9a0eaa91477d9241fdf9511f3。直接前件 CF6–CF16，保留两项 covariance 符号与真 leaf law。 |
| [CF 完整独审](review-cavity-one-query-response-floor-batch-23.md) | 此次全文 216 LF；12,220 bytes；SHA256 ff2709edadd1f6a1eddedab242c2e95aeb405e100f0b9f6aec4ff840b7017b4b；blob afb392caa8a05a8a341fc84d0be1fe9eef1c8797。完整 PASS 是 root 的既有票，不新增 CF 票。 |
| [OF 主稿](../work/one-edge-response-floor-batch-21.md) | 此次连续全文读 1–230、231–460、461–655；28,115 bytes / 655 LF；SHA256 ba138b4f7ca0ffa543b5cd10d4d264656eb657a4d2d84fa5795bc2e19e84c0c0；blob a211bf9dd3bc9fa177686c0e5469c1515aeb6ffa。原 law、one-edge density、source covariance 与 limits。 |
| [OF 完整独审](review-one-edge-response-floor-batch-21.md) | 此次全文 256 LF；14,475 bytes；SHA256 d0042a21fc864ad5375567acd82d895e668f9ec61fe0f6925bce9c17c852aafa；blob de74b8ae20faf2325da93c169d1273c4a839ea13。同为 root 的既有完整票。 |
| [SP][sp] | 此次 GitHub 在 pin 63a39a234d604e289221b6c7de66893e6e23f8b2 新取并完整读 LF1–220，返回 blob eb56daf5ed8006712e83bbf71421c4c724e27535；包含完整 §§0–2/SP1–SP6 和 §3 开头。直接核原 rooted order、zero bits、exact cylinder、finite-K tilt 和 completion 的采用边界。未新读全 SP 或其完整 review，后续 hit 段未作 AG 前件。 |
| [MH][mh] | 本审者在 B22 完整独审中已经全文读相同 914-LF 主稿及其完整既有 review，当时 pin f448e5b75fcc51c72009b23e40c09a26c3532a05。主稿 39,049 bytes，SHA256 9cfd7015ea8631f0ff6c7232e0bfb1664b5821ce2f7641fd27d6bc7f39a94df7，blob b6c3f672efa74661a22e5d0118b1b03fe135aea2；此次在 AG 所引 e2b23524f92a8807ac1993f75d6ca8f174e81fa8 只做 LF1–1 的 fresh 返回 blob 核对，相同。采用原 outside law 和 fixed-deletion/source passage，不冒称此次重新全文读取或新增 MH 票。 |
| [PT16](../work/prefix-variance-localization-batch-16.md) | 本审者此前全文读 main 512 LF 及 review 380 LF。主稿 SHA256 a54e7c34033bad2cbbf87592c8181e51eff45b2119477cfa78703b653c84d621，blob ebd2bd6e8fd74cff5d9c2991fd34e123d0f57072；采用原 actual-prefix total budget 与 fixed source/independent seed scope，不扩张 primary 祖先读域。 |
| ER / HC / primary inputs | 作者对 ER 的完整旧读和片段复读按已读形成记录归属；本审者没有此次新增全 ER 读取，ER 不是新下界前件。proper HC completion 经已读 SP/MH/PT 明确采用，未声称新读完整 HC、ADCS primary 或临界 magnetization rate。 |

CF/OF 作者在各自冻结前的完整 draft 加最终 precision patch 读域，
与本审者这次完整 final-main 读域不同。
形成记录已经分别如实记载，没有把我的后续全文读取赋给作者。
标准 FK association、finite energy、单边 density 和 backbone identities
是已声明前件；本票独立重建的是其在新 AG1–AG33 中的全部使用。
CF/PB 的谱密度或 Gaussian 卷积不是 AG7/AG25 的证明输入。
limited own-repository 去重搜索只按作者形成记录保存，
不作全部文献优先性或全仓穷尽性断言。

## 8. 执行及最终范围

全部新数学核验为手推，**数学程序 0、数值模拟 0、B20 诊断重跑 0、
符号计算程序 0、形式证明器 0**。
Python 仅经 uv run 作文档身份、控制字节与链接存在性检查，
这些 metadata 不提供数值数学证据。
GitHub plugin 只读 SP 片段及 MH blob 核对，返回正常；
没有声称清理缓存或使用浏览器替代。
本审者只新增此本 unit review，没有改冻结 AG、形成记录、
前件、其他 unit、README、远端 ref 或论坛。

PASS 的准确新内容是：固定 S^K 的非负恢复 telescope、
逐边保留全部 K-deleted cavity geometry 的加性下界、
由 \(R_K\le V\) 直接得到的原 history 可积性，
以及真正原六查询 history 上该充分几何量并非必要量的反例。
原法、field 和 source normalizer 始终没有替换。

未证明正宏观 \(E_{\nu_N}A_{K_h}\) 或正宏观 total response；
未证明 early linear response、spatial tightness、
固定纯幂和同一常数、全正实 mesh 唯一 S' 场律及全部 Schwartz 混合矩、
非高斯极限、完整 OS/聚类、光滑分离核及全部有限像 Möbius/SCT。
在上述完整且明确的范围内，冻结 AG 无必修修改，
可交唯一作者全文阅读本票并记录其真实接受结果后进入自然 B25 发布。

[sp]: https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response.md
[mh]: https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/macroscopic-history-loss.md
