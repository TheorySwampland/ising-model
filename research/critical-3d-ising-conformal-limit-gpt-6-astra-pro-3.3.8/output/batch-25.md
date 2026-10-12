# 第二十五批：真实 outside 响应的加性 cavity 几何下界

Unit **Ising 3.3.8**；2026-10-12 UTC。
数学作者 **/root/linear_response**；
完整非作者独审、报告与来源集成 **/root/b18_report**。
原始非高斯共形标度极限问题仍 **OPEN**。

本批在同一个原 retained-edge observable 上逐边恢复 deleted K，
得到真实 outside 响应的加性下界。每条边可以选择一个局部 cavity，
再将这些已分别付费的下界相加；所得整体几何量在每个 K 上直接有界，
因此能按原 source-pair/history 法取平均，不需要历史长度的一阶矩。
一个真实六查询 history 同时表明，该充分几何量可以为零而响应仍为正。
本批没有给出它的正宏观平均。

## 1. 完整证明及收审

[AG 主稿](../work/additive-cavity-geometry-batch-25.md)
599 LF / 22,250 bytes，SHA256
b3b9709884bedb11fc3a09152834518dca103c7992a16f2f0feb67ac56637770，
Git blob d5b1adf4bd529d0ca29f62eaf790f3b7b6737e26。
[完整独审](../msg/review-additive-cavity-geometry-batch-25.md)
覆盖 AG1–AG33、全部未编号证明、原法、来源、极限和范围，
**PASS；必修修改 0 项**。
其最终 392 LF 已由唯一作者全文阅读并接受，
见[形成与实际接收记录 §6](../msg/formation-additive-cavity-geometry-batch-25.md)。

审者没有参与 AG 的形成或修复。root 选题并要求原法、完整证明及独审，
未提供 AG 数学步骤；其全文接收不增加独立票。
报告编写和作者 self-read 也不增加票。
当前形成稿保留原交审139 LF，后追加真实接受，最终185 LF；
主稿和审稿的冻结字节均未改动。

## 2. 原目标与本批实际量

原[完整问题](../input/problem.md)固定临界自由、零场、单位最近邻
三维 Ising，并要求存在同一个 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)
\]
沿全部正实 \(a\downarrow0\) 收敛于唯一 S' 场律，且全部实 Schwartz
混合矩收敛。其非高斯性、完整 OS/聚类、光滑分离核、标准化两点函数，
以及包括有限像 SCT 在内的全部 Möbius 协变都保留为联合目标。

本批先在有限自由最近邻子图证明，随后过原临界无限态。
固定抽样前的非零非负可和源 w，令
\[
 X=\sum_aw_a\sigma_a,\quad W=\sum_aw_a<\infty,\quad V=EX^2>0,
 \qquad t=\tanh\beta,\quad p=1-e^{-2\beta}=\frac{2t}{1+t}.
\]
K 删除边，全部源顶点保留。无论辅助图恢复了哪些边，都使用同一个
\[
 S^K(\eta)=\sum_{a,b}w_aw_b
   1_{\{a\leftrightarrow b\text{ using }\eta\cap(E\setminus K)\}}.
\]
上法是原 FK 的 clipped outside marginal，下法是真 fresh deletion：
\[
 R_K=E_{\varphi_E}S^K-E_{\varphi_{E\setminus K}}S^K,
 \qquad 0\le R_K\le V.
\]
这正是 OF/MH/PT 的 outside response；它不是整个 \(V-V_K\) 的恒等式。

## 3. 真正 whole-K cavity 的加性几何量

对 \(e=\{u,v\}\in K\) 的任一 orientation，选择 retained 邻边
\(f=\{u,z\}\in E\setminus K\)，并定义
\[
 H_{K,u}=E\setminus(K\cup\operatorname{star}_E(u)),\qquad
 F_{H_{K,u}}(z;w)=\sum_aw_aG_{H_{K,u}}(z,a).
\]
u 在 H 中仍以孤立 source vertex 留下。field 和 correlation
都在这个真删除图中计算；所有 K 的影响都保留。
每条 e 至多十个允许 triple，组成 \(\mathcal C_K(e)\)。
令
\[
 T_K(e;u,v,z)=
   w_uF_{H_{K,u}}(z;w)G_{H_{K,u}}(z,v),
\]
\[
 A_K=\sum_{e\in K}\max_{\mathcal C_K(e)}T_K,\qquad
 B_K=\sum_{e\in K}\sum_{\mathcal C_K(e)}T_K.
\]
空 maximum 为零；两个 orientations 是一次 maximum 的不同选择。

完整 AG7 证明
\[
 \boxed{R_K\ge c_{\rm leaf}A_K
       \ge\frac{c_{\rm leaf}}{10}B_K,\qquad
 c_{\rm leaf}=\frac{2t^2(1-t)(1-p)^4}{1+t}>0.}
\]
常数只依赖固定 coupling 和最大度六，和 K、源、图大小与恢复顺序无关。
若某个选择有完整 retained 三边 plaquette detour，
H 中 z 到 v 的两边路径给 \(G_H(z,v)\ge t^2\)。
对这些 clean choices 的 \(w_uF_H(z;w)\) 作同样 edge maximum/sum，
便有 \(R_K\ge t^2c_{\rm leaf}A_K^{\rm clean}\)；
单边情形包含 CF 已证的局部结构。

## 4. 为什么下界可以逐边相加

固定任意顺序 \(K=\{e_1,\ldots,e_r\}\)，
\(E_i=(E\setminus K)\cup\{e_1,\ldots,e_i\}\)。
同一 S^K 给确切 telescope：
\[
 R_K=\sum_i\Delta_i,\qquad
 \Delta_i=E_{\varphi_{E_i}}S^K-E_{\varphi_{E_{i-1}}}S^K.
\]
在当前 pre-restoration graph 令
\(I_i=1_{\{u\leftrightarrow v\}}\)、\(g_i=EI_i\)。
恢复一边的旧坐标密度是 \((1+tI_i)/(1+tg_i)\)，因此
\[
 \Delta_i=\frac{t}{1+tg_i}
           \operatorname{Cov}_{\varphi_{E_{i-1}}}(S^K,I_i)\ge0.
\]
此前恢复的 K bits 只改变 sampling law；S^K 始终忽略它们。

为付一项局部下界，把 u 处除 retained f 外的当前 incident edges 关掉。
e_i 尚未恢复，故至多关四条，真实概率至少 \((1-p)^4\)。
条件全协方差分解中的两个符号由 FK 条件 association、
条件均值随 observed bits 的单调性分别支付。
于是可保留这一 closing event 的条件协方差乘它的实际概率。

给定该事件，u 是一片叶。leaf bit B 独立于外部图 L_i，
且 \(B\sim{\rm Bernoulli}(t)\)。令 \(M_z^K,S_{\rm ext}^K\)
只使用 H_{K,u} 的 retained connections，而
\(J_i=1_{\{z\leftrightarrow v\text{ in }L_i\}}\) 可使用已恢复 K edges。
精确式为
\[
 S^K=S_{\rm ext}^K+w_u^2+2w_uBM_z^K,\qquad I_i=BJ_i.
\]
展开后保留的项为 \(2w_ut(1-t)E(M_z^KJ_i)\)；
其余两个 covariance 均非负。
同一 L_i 法下 FKG 和 H\(\subset L_i\) 的 free-law 单调比较给
\[
 E(M_z^KJ_i)\ge F_H(z;w)G_H(z,v).
\]
因此每个 \(\Delta_i\ge c_{\rm leaf}T_K(e_i;u,v,z)\)。
在同一 i 内只取一次 maximum，随后对不同 i 求和。
各 closing events 分别付各自的数值不等式，无需同时发生；
所以无需乘一项随 \(|K|\) 指数变小的联合事件概率。

## 5. 原 history 平均、全实 Gaussian 与未付几何

\(R_K\le V\) 立即给整个几何和的确定界
\[
             A_K\le V/c_{\rm leaf},\qquad B_K\le10V/c_{\rm leaf}.
\]
原 source-pair/history prior 完全保持：
\[
 \nu(x,y,h)=\frac{w_xw_yG_c(x,y)}V\,\pi_{x\to y}(h).
\]
原 rooted order、每次 zero query、diagonal 空 history 均保留。
既有 proper completion 给 \(K_h\) a.s. 有限，
确定界则支付整个几何量的积分，不假定 \(E_\nu|K_h|\) 有限。
由此
\[
 \boxed{\mathcal R=E_\nu R_{K_h}
      \ge c_{\rm leaf}E_\nu A_{K_h}
      \ge(c_{\rm leaf}/10)E_\nu B_{K_h}.}
\]
外部 FK sample 和 seed 仍分别独立服从原 \(\varphi_c,\rho\)。
PT 将左侧认作
\(E_{\nu\otimes\rho\otimes\varphi_c}\sum_jq_j\)。
辅助 restoration index 没有变成实际 query time；
本式只控制总响应，不给某个 early prefix 或单个 \(q_j\) 的下界。

对每个实 \(N\ge4\)，仍用
\[
 g_N(x)=e^{-|x|^2/N^2},\quad
 A_N^2=E[(\sum_xg_N(x)\sigma_x)^2],\quad w_N=g_N/A_N,\quad V_N=1.
\]
此处只需源可和、非负相关和真实 variance normalizer；
AG 下界未采用 infrared 或临界指数。
尺度固定的正 \(E_{\nu_N}A_{K_h}(w_N)\) 下界将足以支付正 total response，
但本批没有证明这个条件。CF 的已付有限尺度 floor 是另一项既有结论，
不能把它反向转成新几何量的正下界。

## 6. 一个真实 star history 证明该几何量并非必要

固定 x，令 y 是原初始 neighbor order 的最后一个邻居。
五次 zero query 后，第六条 \(\{x,y\}\) 为 odd 并立即到达目标停止，
故 \(K_h=\operatorname{star}(x)\)、odd 数一、查询数六。
原 parity cylinder 双射给其精确实际权重
\[
 \nu(x,y,h)=\frac{tw_xw_y}{V E_{\varphi^{K_h}}D_{K_h}}
      \ge\frac{t}{(1+t)^6}\frac{w_xw_y}{V}.
\]
其中 \(D_K\) 是真实 restored-factor density，
\(ED_K=Z_\varnothing(E)/Z_\varnothing(E\setminus K)\le(1+t)^6\)。
五个 zero bits 的边已进入删除配分函数，没有额外遗漏概率。

从 x 出发的 orientation 没有 retained f；反向 orientation 的 v=x
在 H 中孤立，故所有允许的 \(G_H(z,x)=0\)。
因此这个真 history 上 **\(A_K=B_K=0\)**。
但选 x 的两个 perpendicular 邻居 a,b，平均 isolated center 的颜色，
D_K 的 even-subset 展开含 \(t^2 1_{\{a\leftrightarrow b\}}\)。
其余各项均为非负系数乘递增 even-cluster indicator，可用 FKG 舍去。
两边 detour 和 a 处五边全闭给
\[
 R_K\ge\frac{2t^4(1-p)^5}{(1+t)^6}w_aw_b>0
\]
（所需权重正时）。再乘实际 history 概率，得到
\[
 \nu(x,y,h)R_K\ge
 \frac{2t^5(1-p)^5}{(1+t)^{12}V}\,w_xw_yw_aw_b.
\]
全 Gaussian 满足这些正权条件。
这排除在每个 admissible history 上的正统一反向比较 \(A_K\ge cR_K\)，
不说明这些局部原子占尺度固定比例，也不否定 AG 下界或原场目标。

## 7. 极限、来源和执行

新证明先固定 finite K 与 finite source support 过 free-box limits。
E_i、L_i、H 都是原图的固定有限删边；
单调耦合下固定点连接有 finite-path witness，条件事件概率有固定正下界。
随后才用 field 尾至多遗漏质量、quadratic 尾至多 \(2W\) 乘遗漏质量
去掉 source restriction。固定 K 的有限 maxima 和 sums 因而收敛。
最后按原 proper \(\nu\) 平均，不交换 moving-history 和 box/source 限序。

直接来源为 CF 的 paid leaf covariance、OF 的真实 atom/one-edge density、
SP 的原 cylinder 与 fixed-K tilt、MH/PT 的原 outside/prefix 框架。
报告者已全文读 AG599、完整独审392、最终形成185、
CF684/OF655 及其完整既有独审216/256；原问题18 LF 亦重新全文读。
SP 此次只读固定 pin 的1–220，含完整 §§0–2/SP1–SP6；
MH 复用此前完整914 LF 与既有完整 review，并新核 AG 所引 pin 的相同 blob。
PT 主稿及完整 review 为此前全文读域。未新增全 HC 或 primary-paper 阅读。
作者和审者的不同历史读域、全部精确身份在
[本批来源账](../input/batch-25-source-ledger.json)分别保存，不增加前件审票。

[B24 实核发布回执](../msg/publication-batch-24.json)已全文读取并保存：
9 files / 164,944 bytes / 2,284 LF，13 peer 子树保持；
1 concurrent commit 的18个外部路径被保留。
该回执和此前论坛通信只记录实际发布，不为 AG 提供数学前件。
后续研究候选也没有倒填入本批证明。

本批数学程序、数值模拟、枚举、诊断重跑与形式证明器均为 **0**。
文档身份、控制字节及链接检查是 metadata，Python 仅经 uv run。
本批仍未给出正宏观几何平均或正宏观响应、early linear response、
spatial tightness、固定纯幂与同一常数、全正实 mesh 唯一场及全部混合矩、
非高斯极限、完整 OS/聚类、光滑分离核或完整 Möbius/SCT 协变。
