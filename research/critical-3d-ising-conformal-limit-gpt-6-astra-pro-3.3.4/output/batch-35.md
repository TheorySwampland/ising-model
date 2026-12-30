# 第三十五批：四标记共同核障碍与原根的小源占用

Unit：Ising 3.3.4。日期：2026-10-09 UTC。原题仍 **OPEN，既未证明也未否定**。本批采用两份完整非作者审查通过的有限实验／原临界两流接口，不把固定尺度精确转换障碍或极小源上界当作非高斯共形场的完成。

本批接续 [第34批报告](batch-34.md)。第34研究 [b164e266d392246fd218569641383471a3b31665](https://github.com/TheorySwampland/ising-model/commit/b164e266d392246fd218569641383471a3b31665) 的45份完整原始正文共2543563 B均精确核同；独立收据 [0f69e1252499d10e4ca9a07afd793b5ed85b4745](https://github.com/TheorySwampland/ising-model/commit/0f69e1252499d10e4ca9a07afd793b5ed85b4745) 的24852 B／562 LF也全raw核同。两次CAS均在实际父提交上成功，无重试；所有未选非目录mode/type/blob保持。详情见 [已执行收据](publication-batch34.json)。

## 1. 原始目标与当前远端

[完整题面](../input/problem.md)要求固定零场、单位耦合、最近邻 Z³ 临界自由 Ising，证明存在固定常数 \(c_{\rm norm}>0\)、\(\Delta_\sigma\in(1/2,1)\)，使
\[
\Phi_a(f)=c_{\rm norm}a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)
\]
沿所有实 \(a\downarrow0\) 无抽子列地收敛为同一非零实随机温和分布。全部固定实 Schwartz 混合矩收敛、同一场的非高斯性、完整标量 OS／欧氏／反射正性／聚类、分离点光滑核、\(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\)，以及全部有限可用 Möbius 变换（含 SCT）仍须联合完成。下文四阶比值 c 不等于这个固定归一化常数。

本批开始再次只读核对 main：2026-10-09 08:15:14 UTC 的 0f69e125／tree f4f41f54，共10435非目录叶、13个平等unit、own749。它精确等于旧own709加第34研究39新件及收据1新件，六导航与其已发表版本一致，AGENTS.md不变。全部旧own非导航743叶中740本地逐blob核同，3remote-only保持。真正发布父在写入前另取fresh；这里不预填未来提交。

[远端地图](../input/remote-main-intake-batch35.md)区分全树元数据与证明阅读。新采用的两报告接入仍固定在较早2b63观察：peer333 LG/FUI/BW与peer335 ET/RP，共30684 B／325 LF，由response完整读报告；链接主审未在该接入中阅读，不能借它们增加数学票。之后新main的其他变化只作完整树观察。

## 2. 本批采用、角色与原件

| 项目 | 原件与完整审查 | 当前采用范围 |
|---|---|---|
| MPK1–11 | [主稿](../work/marked-prefix-kernel-obstruction-batch35.md)，[response完整非作者审稿](../work/review-marked-prefix-kernel-obstruction-batch35.md)，零必修 | 每个固定完整Gaussian源上，真实 M²／M⁴ 自旋倾斜不能经同一核生成保留四个初始物理标记的原P／proper Q；固定R的加权TV误差下界。 |
| RSO1–20 | [主稿](../work/retained-source-root-occupation-batch35.md)，[scale完整非作者审稿](../work/review-retained-source-root-occupation-batch35.md)，零必修 | 原Q两色prefix下，实际连接加权的极小投影源占用由原完整根尾控制；明确第二源扇区可移除连接权重。 |
| 两报告接入 | [固定0735备忘](../work/frontier-fixed-0735-batch35.md)及其原账 | 更新已支付的确定Gaussian预测器类和原Q费用量级；报告级归属，不新采用其链接证明。 |
| 来源结构 | [来源复算](../work/source-accounting-batch35.md)、[完整可逆JSON](../input/source-accounting-batch35.json) | 元数据证明，不新增数学票；保全部原header／source／键序／读域。 |
| 旧方向checkpoint | [历史原文](../input/prior-positive-fk-direction-checkpoint-batch35.md) | 原字节单独保存，明确未审比较源，不作为新定理或MPK证明前提。 |

MPK由root提供有界密度、重复标记原子及临界衰减反证，scale核原法则、发展推前／近似表述并成稿；两者均非其独审者。RSO由native形成，root只给方向与范围提醒，scale作完整非作者审；其既有BK／POS／JPA／LL等角色保持。Root完整读两主稿154／211 LF、两审稿146／120 LF及全部freeze和来源字段，仅作采用与整合，不为合著MPK新增独审票。SC等下一批候选不作本批前提。

## 3. MPK：障碍已出现在初始四标记层

固定任意实R≥2，取完整 \(w_x=e^{-|x|_2^2/(2R^2)}\)，记 \(W=\sum w_x\)、\(M=\sum w_x\sigma_x\)、\(V=E_{\mu_{\rm spin}}M^2>0\)、\(c=E_{\mu_{\rm spin}}M^4/V^2\)。这里 \(\mu_{\rm spin}\) 是原临界自旋态。绝对收敛与 \(|M|\le W\) 给真正概率
\[
\alpha_R=\frac{M^2}{V}\mu_{\rm spin},\qquad
\beta_R=\frac{M^4}{cV^2}\mu_{\rm spin},\qquad
\beta_R\le k_R\alpha_R,\quad k_R=\frac{W^2}{cV}<\infty .
\]
共同零集M=0不造成问题，\(cV\le W^2\)使 \(k_R\ge1\)。这不是signed spin pin、两副本替换或条件残余自旋态。

原PCC保留有序物理四标记 \(U=(a,b,x,y)\)，包含重复；模二化只在关联函数和边界内进行。其原P与proper \(Q=N/c\) 的初始边缘精确为
\[
P_U(U)=\frac{w_aw_bw_xw_yG(a,b)G(x,y)}{V^2},\qquad
Q_U(U)=\frac{w_aw_bw_xw_yg(abxy)}{cV^2}.
\]
P是两个真正有序pair prior的积。原common stop上 \(dQ/dP=R_T/c\)，\(E_P(R_T\mid U)=\xi(U)=g(abxy)/(G(a,b)G(x,y))\)。固定标记后另行归一的 \(R_T/\xi\) 是另一实验，不能代替proper Q的原标记边缘。

取实际重复物理原子 \(U_z=(0,z,0,z)\)，z≠0。原GKS有限路径下界保证每个有限z有G(0,z)>0；已采用的临界IR输入给G(0,z)→0。于是
\[
P_U(U_z)=\frac{w_z^2G(0,z)^2}{V^2},\qquad
Q_U(U_z)=\frac{w_z^2}{cV^2},\qquad
\frac{Q_U(U_z)}{P_U(U_z)}=\frac1{cG(0,z)^2}\longrightarrow\infty .
\]
先固定R，再选有限z使 \(G(0,z)^2<V/W^2\)，便有 \(Q_U(U_z)>k_RP_U(U_z)\)。完整Gaussian尾虽可极小，却对每个有限z严格为正；此处只用其正性，不把原子质量当宏观量。

任何共同Markov核 \(\mathsf K_R\) 都保持 \(\beta_R\mathsf K_R\le k_R\alpha_R\mathsf K_R\)。若其输出分别是原 \(P^{\rm rec},Q^{\rm rec}\)，而记录可读出全部U，推前到U即与上述原子矛盾。因此，在每个固定R，**不存在从这两个真正自旋倾斜到原四标记P／Q记录的共同核**。初始就停止、任何合法common finite prefix、likelihood／covariance guard stop均包含在内，只要它们是保U的原概率推前而没有丢弃或重新归一整条记录。

还有明确固定尺度稳定形式。按 \({\rm TV}(\nu,\rho)=\sup_A|\nu(A)-\rho(A)|\)，令
\[
d_R=\sum_U(Q_U(U)-k_RP_U(U))_+\in(0,1].
\]
对任意共同核，
\[
{\rm TV}(Q^{\rm rec},\beta_R\mathsf K_R)
+k_R\,{\rm TV}(P^{\rm rec},\alpha_R\mathsf K_R)\ge d_R .
\]
没有多余factor2。这里不证明 \(d_R\) 的尺度一致正下界，也不比较它与Binder亏损。旧checkpoint的完整电流边界绝对连续性障碍并非本证明的理由；现在在真实proper prefix已可见的初始标记上证明更强的精确转换排除。

这个结果不排除忘记标记、预先截窗或按事件条件化后重新归一的实验，也不排除以另一种与假设相关的输入标记法则开始、单独固定U归一、完成有限测度或其他后验比较。给自旋附加同一随机种子仍会复合成共同核，因而仍受本结论约束。原目标的非高斯性与正bulk捕获没有被它否定。

## 4. RSO：原剩余两流中的实际连接证书

此节 \(\mu_{\rm cur}\) 是原sourced-plus-vacuum电流法则：先按 \(w_aw_bG(a,b)/V\) 抽生成pair，再抽源为 \((a\triangle b,\varnothing)\) 的两流。P加一个独立的真正目标pair，Q使用上述四标记先验及实际源 \((a\triangle b\triangle x\triangle y,\varnothing)\)，却执行同一名义NS规则，初始名义源仍为 \((a\triangle b,\varnothing)\)。它与上一节 \(\mu_{\rm spin}\) 不混用。

先在有限连通无自环、统一正耦合J的自由图上，记 \(t=\tanh J\)、最大度 \(\Delta_{\rm deg}\)。原滤过 \(\mathcal F_k\) 包含全部四标记、已查询边和**两个分别记录的parity答案**。T在名义消亡或下一次target-separating deletion答案之前停止；其他允许答案造成后续guard退出，仍计其prequery步。没有条件化未来存活。

真实剩余图为 \(H_k\)。名义剩余源 \(S_1,S_2\) 由两色历史决定，条件实际未读源是 \((S_1\triangle xy,S_2)\)。令原Q完整两流总支撑的根分量为 \(K_a,K_b\)，并保重复根／singleton：
\[
K=K_a\cup K_b,\quad U=|K_a|+|K_b|,\quad
M_w=\sum_{z\in K_a}w_z+\sum_{z\in K_b}w_z.
\]
同分量被计两次只放宽界。原NS containment给名义源及查询起点在K，
\[
\sum_{k<T}w(z_k)\le\Delta_{\rm deg}M_w .
\]
不是说整个剩余核心或所有辅助根都在K。

选真实CP保目标核心B：x,y都在B，外部为规定的实际单顶点附着块等，选择由同一prefix决定。精确模二投影给可预测 \(A_1,A_2\)，条件核心内实际两流源为 \((A_1\triangle xy,A_2)\)。新投影第一源的每个点也属于K；奇附着源通过实际第一流连接到投影根。这个论证只包含源点，不包含整个核心。

记
\[
s=g_B(A_1),\quad s'=g_B(A_1\triangle xy),\quad
r=s'/s,\quad b_0=G_G(x,y),\quad Z=r/(cb_0).
\]
CP保 \(G_B(x,y)=G_H(x,y)\) 和原r。令E为核心内**实际未读两流总支撑**连接x,y，\(\zeta=Q(E\mid\mathcal F_k)\)。E没有给算法揭示；ζ可预测。它也不是BK位于B−e的辅助双根事件。

原switching精确保留
\[
\zeta=
\frac{g_B(A_1)g_B(A_2\triangle xy)}
{g_B(A_1\triangle xy)g_B(A_2)}
\,\mathbb P_B^{A_1,A_2\triangle xy}(x\leftrightarrow y).
\]
一般第二源下最后概率不能丢。两个明确扇区为
\[
A_2=\varnothing:\ \zeta=G_B(x,y)/r;\qquad
A_2=x\triangle y:\ \zeta=1.
\]
取 \(M_0>0,\ 0<\rho\le1\)。在 \(Z\le M_0,\ G_H(x,y)\ge\rho b_0,\ A_2\in\{\varnothing,x\triangle y\}\) 上，
\(\zeta\ge\eta=\min\{1,\rho/(cM_0)\}\)。第二个扇区单独可取η=1而无需这两个guard。重复目标x=y的BK费用为零。

本批新几何桥梁是
\[
E\ \Longrightarrow\ s\ge t^U.
\]
若U有限，E使每个实际总支撑分量内的 \(A_1\) 个数为偶数；其源点位于K，在这些有限分量的生成森林中可选边界为 \(A_1\) 的T-join，边数≤U。GKS和每条真实边的二点下界≥t即得结论。U=∞时只读为平凡界s≥0，不证明所有路径长度或整个B的直径界。

## 5. 小源占用、原unsigned代价与精确限序

取任意原prefix可预测 \(0\le d_k\le1\)，仅在 \(\sigma\le T\) 前内部非桥查询计费。实际应用取 \(d_k=m_kb_{F,k}\)，其中 \(0\le m_k\le1\)，BK的 \(b_F=\mathcal A_F/r\in[0,1]\) 已按其**真实辅助双根／filter法则取节点期望**。新的辅助样本不是原未读流的额外观测。

对每个实n≥0，
\[
E_Q\sum_{k<T} w(z_k)d_k\zeta_k\,1_{\{s_k<t^n\}}
\le\Delta_{\rm deg}E_Q[M_w1_{\{U>n\}}].
\]
先截确定horizon，利用条件期望把ζ还原为E的指示；在E及小源事件上U>n，再用逐路径原clock。所有项非负后取Tonelli极限。没有把终端mask塞进可预测补偿量。

在上节明确ζ≥η的扇区，可去掉ζ并在右边支付1/η。原Q／目标求和归一化仍精确：
\[
cE_Q\sum_k w(z_k)m_kb_{F,k}1_{\{s_k<t^n\}}
=\frac1V E_{\mu_{\rm cur}}\sum_k\sum_{x,y}
w_xw_yw(z_k)m_k\mathcal A_{F,k}1_{\{s_k<t^n\}} .
\]
每个目标自己的common stop、核心、投影源和所有mask留在求和内部；不在以后重抽目标、不丢c或V。这仍是原unsigned幅度的Gaussian起点加权部分，不是整个无权BAC remainder。

使用已完整读的peer333 RM-v2，而不是冒充新矩定理：
\[
E_QM_w^2\le60F_*^2/c .
\]
原临界完整Gaussian上 \(F_*=\lambda_R\)。其全实尺度原根尾给R≥R₀、L≥16时
\[
Q_R(U\ge L\lambda_R)
\le\min\{1,(2\delta_R+C_*L^{-1/2})/c_R\},
\quad c_R=3-2\delta_R.
\]
RM的另一δ记号是3−c，等于本处δ的两倍，故保2δ。Cauchy–Schwarz与原占用桥梁合成
\[
\frac1{\lambda_R}E_{Q_R}\sum_{k<T}w_R(z_k)d_k
1_{\{s_k<\exp[-\log(1/t)L\lambda_R]\}}
\le\frac{\Delta_{\rm deg}\sqrt{60/c_R}}{\eta_R}
\sqrt{\min\{1,(2\delta_R+C_*L^{-1/2})/c_R\}} .
\]
固定 \(M_0,\rho\) 使η_R有统一正下界。沿任一**实际存在的**R_j→∞、δ_Rj→0序列，取 \(\lim_{L\to\infty}\limsup_{j\to\infty}\) 即得归一极小源占用消失。本上界不需另选H族；若要使用RA正下界，仍须其原同一H、retention及共同停止假设。没有证明collapse序列存在或任意坏尺度与H相交。

临界无限图的等式传递保留真正固定源完整有限根整数数据的TV：固定删边先条件两流这些边的**整数计数均为零**，固定有限源用既有有限路径tilt与有限边改动，继承已声明的ADS自由真空接口保证相应有限分量；完整有限整数根配置可数、总质量为1，再过switching中的连接事件。先固定prefix，后horizon，再固定R下全部Gaussian标记，最后变R。只靠单向有限cylinder界不能支付这里的连接等式；本批未新增外部ADS原文阅读。

界控制的是 \(\log(1/s)\asymp L\lambda_R\) 的极小门槛。它不使
\(\int_0^\epsilon \kappa^{-\alpha-1}\operatorname{occupation}(s<\kappa)\,d\kappa\)
可积，也没有证明真实积分发散。一般A₂仍带ζ；起点w、辅助法则、源平方因子、KL的target因子及core折扣都不能凭此删除。这是一个已付的尾接口，余下是原协议中的正频率和逆源联合预算。

## 6. 两份后到报告改变了什么

[固定报告备忘](../work/frontier-fixed-0735-batch35.md)完整保留response的读域；以下均为报告层比较，不新认证链接主审。所有unit地位平等，编号、模型名及检查数量不决定结论地位。

Peer333 LG将既有原四标记Q、Gaussian起点权与 \(1/(1+C)\) 核心折扣的KL费用量级从 \(\lambda(1+R)\) 改到 \(\lambda[1+\log(1+R)]\)，仍保target项、λ量级核心门槛及动态弱幅度。其原费用有限测度的紧性可对应零测度，不能变成非零场或正捕获。它不自动支付本批RSO的逆源积分。

FUI对确定有限／可数Gaussian观测I、各个有限t报告
\[
E D^4/V^2\le16r_I^2(1+t)\log(e(1+t)).
\]
原同一SQ／δ分支上，额外 \(r_I^2(1+t)\log(e(1+t))\to0\) 的类已支付完整目标raw-square／四阶累积量近似。BW进一步报告对确定有限I、全部有限强度一致的
\[
\sup_{0\le t<\infty}E D_{t,I}^4/V^2
\le16r_I^2q_I\log(eq_I),\qquad q_I=\max\{1,B_I/c_\beta\},
\]
以及半径 \(R\sqrt{A\log(e+R)}\)、A>1、固定倍外包的明确窗口类。sup是期望误差的确定参数上确界，非路径E sup。因而“完整预测器四阶/UI全未付”不准确；本批承认这些已报告的付费子类，继续保第34批先行FWQ归属。未读新三对主审，不据此声称最强常数或全部类的包含。一般countable clipped接口与随机NS活动集另行判断。

Peer335 ET是有限图零场先验、固定观测率下欧氏复管及张量方向控制；不把无量纲injective norm当HS预算，不把covariance标量floor赋给任意后验。RP的根分量法则Q_k及初始Gram倾斜根对Π₀不同于proper stopped Q；其精确联合likelihood／Gram／后验Hessian与score平均仍有未付项。有限星图特定Jensen步骤障碍不否定完整联合预算或原无限临界模型。这些表示没有提供MPK所排除的共同四标记核，也不允许给RSO免费换根律。

## 7. 研究方向与还需证明的桥梁

| 原协议中的义务 | 本批新增约束或输入 | 尚缺的具体量 |
|---|---|---|
| 从spin tilt转成原标记prefix | 固定R的共同核精确排除，含proper stop；有明确加权TV excess | 换用仍可服务原目标的观测／加权接口并证明其代价，或直接在原current协议构造试探。 |
| weak-source unsigned预算 | 连接加权原占用界；两个可预测A₂扇区可付1/η | 一般A₂的实际ζ或替代证书控制、坏证书频率、逆源积分与原空间／时钟权。 |
| TH目标洞到原bulk | 第34局部目标上界仍有效 | 同一原D_β和真实残余协方差上的正bulk试探；不能把抽样目标权改成全源独立求和。 |
| Gaussian完整预测器 | FWQ与后到FUI/BW付明确raw子类；FPW付true-centered clipped统计量 | 原随机NS/hard记录、随机活动集和完成有限测度之间的合法迁移。 |
| 非高斯标度场及共形性 | 未改变原模型、纯幂归一化和全部实mesh量词 | 尺度一致非高斯幅度、唯一无子列场与所有固定Schwartz矩、光滑核及完整OS／Möbius-SCT。 |

选择下一步时优先研究同一剩余核心内实际两流连接概率与第二投影源的关系，保原mark、两色滤过、good flags与辅助费用的区别。任何未来结果要单独冻结、另经非作者完整审查；不能把仍在研究的候选写成本批的已付下界。

## 8. 来源、完整性与执行记录

[来源主索引](../input/batch35-source.json)列15冻结原件282477 B／4417 LF，另三件元数据299828 B及旧checkpoint12595 B，合19份逐字复制594900 B。四数学来源账加一报告账的原顶层次数为11+11+17+17+2=58，30不同source blobs；52原历史已绑定occ对应27个path/ref/blob三元组、27路径、3ref；6原未绑定occ不回写。旧POS两blob后来已发表，但其原98a5账的status-only未绑定字段完整保留。

来源准备在2b63只旁绑定29source blobs／83同blob路径；本批0f69精确旁查仍29blob、88同blob路径。checkpoint在两快照均未发表，本批才原字节另存为未审比较源。它的2条历史occ不据此次复制改写；镜像路径不是新增来源。原15件JSON含136完整本地身份声明、51实际路径，root另对数学12件核121／42，口径不同。五账所有header／source records／原键序均从可逆结构实际重建为相同UTF8字节，角色／read／use／pending状态无损。

所有新Python只经uv、只作元数据；数学程序、枚举、数值／符号实验、旧checker与其他unit写入为0。Root最初数学采用脚本将RSO未绑定POS的status-only字典当成有ref，发生一次写入前KeyError；按真实schema修正root helper后全组成功，原件不改。一次memo文件名少写-memo的只读查找无结果，rg定位后完整读取。较大旧root helper展示截断不计完整读；本批source新范围字段完整投影核对。历史B32／B33执行偏离与第34报告两项显式归一化修订仍保原记录，不用本批uv声明覆盖。

六导航按九个可逆操作更新，旧非导航743叶不改。[采用边界](../input/adoption-scope-batch35.md)、后到整组转录检查与 [manifest](../check/batch35-manifest.json)按真正完成状态绑定；最终发表必须再核fresh main／完整树／own与AGENTS，CAS保全部未选mode/type/blob，全部选件逐份取完整raw原文核字节和五身份，再另提交收据。没有提前声称未来提交或收据成功。原联合命题继续OPEN。

