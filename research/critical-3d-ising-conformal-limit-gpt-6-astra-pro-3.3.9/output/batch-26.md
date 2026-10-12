# 第二十六批：原电流四矩、native 小质量尾与完整两端消元

Ising 3.3.9；2026-10-12 UTC。本报告承接已发表第二十五批 c3c95387fe095e459b7f7c7ce5f7ee42219c769b。完整题面、单位身份、原态、源的归一化和极限量词均保持不变。四件数学对象已经各自完成指定完整审查与实际数学作者全文接收；它们共享部分来源，不能记成四条互不相关的原问题证明。

## 1. 当前结论与原始目标

**三维临界 Ising 模型的完整非高斯共形标度极限仍未证明，也未被否定。** 本批得到四个范围清楚的推进：

| 对象 | 本次证明的增量 | 仍保留的缺口 |
|---|---|---|
| QFM | 任意合约内有限铁磁图的原根电流分量质量四矩及删除平方共同预算；常数224、124/3。 | 四阶自身UI、五阶及全阶、一般图小正参数指数矩和原Gram转移。 |
| C4D v2 | 上述预算传到原三维临界全Gaussian、全部实尺度；原pair观察坐标尾与三阶分量测度矩过限。 | 原Pi0下相对T0费用、正时间完整输出、原spin场及唯一极限。 |
| NMT | 原native奇边分量的线性小质量尾、低于一阶逆矩，以及保留尺度费用的局域分数能量。 | 原NE7的一阶统一费用、K_R的统一支付、固定正第四振幅。 |
| TCP | 两端隐藏结构中整个原raw current法、Gram概率、同一实际输出和完整moving tensor的精确推前。 | 一般循环有效图、原全正观察率的三维格点、双源槽与Binder推前。 |

[完整题面](../input/problem.md)要求同一个固定 c>0 和 Delta_sigma∈(1/2,1)，对
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}
          \sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
证明沿全部正实 a↓0、无须抽子列的S′极限，并具有全部实Schwartz混合矩、同一个实非Gaussian场、完整标量OS与聚类、分离点光滑相关核、规范化纯幂二点函数以及全部有限像Möbius/SCT协变。单个Gaussian探针、正电流分量测度或一个有限图类均不取代这一合取目标。

本批完整证明、审票与来源索引见 [source-26](../input/source-26.json)。以下说明每个结论的实际对象、为什么成立，以及不能推得什么。

## 2. QFM：原有限根分量的第四质量矩与删除平方

[完整主稿](../work/weighted-current-fourth-moment.md)、[指定完整审票](../work/weighted-current-fourth-moment-review.md)、[实际作者接收](../work/weighted-current-fourth-moment-acceptance.md)、[作者freeze](../input/weighted-current-fourth-moment-author-freeze.json)。

固定有限、自由、零场铁磁Ising图，保留完整非负源w、原率q>=0、F=Gw。采用明确的适配及谱条件
\[
 q_iF_i\le w_i,\qquad
 A=\sqrt Q\,G\sqrt Q,\qquad \|A\|_{\mathrm{op}}\le1.
\]
这些条件不可只剩适配一个条件：一般source-free观察块的谱约束不能由qF<=w自动推出。对每个F_k>0，包括q_k=0的物理根，Q_k是以w_xG_kx/F_k取端点、再抽一份sourced current和一份全域vacuum的原完整正分量法。正偶数电流、重复根与marked singleton保留。

记
\[
 M(C)=\sum_{i\in C}q_i,\quad
 B_C=A-\sqrt Q\,\widetilde G_{V\setminus C}\sqrt Q,\quad
 \tau_C=\operatorname{Tr}B_C^2=\|B_C\|_{\mathrm{HS}}^2,
\]
\[
 f_i=\sqrt{q_i}F_i,\quad v_{k,i}=\sqrt{q_i}G_{ki},\quad
 \theta_{r,k}=\frac{v_k^{\mathsf T}A^rf}{F_k}\le1.
\]
B_C条目非负，但不是声明为PSD。QFM保留更强的原同法预算：
\[
 \begin{aligned}
 E_{Q_k}[M^4+6\tau^2]&\le200\theta_{3,k}+24E_{Q_k}\tau,\\
 E_{Q_k}[M^4+6(\tau-2)^2]&\le200\theta_{3,k}+24\le224,\\
 E_{Q_k}[M^4+6\tau^2+24M^2]
      &\le200\theta_{3,k}+48\theta_{1,k}\le248.
 \end{aligned}
\]
最后一式合用了已有的一次迹恒等式E(M²+tau)=2theta_1。于是
\[
 \boxed{E_{Q_k}M^4\le224,\qquad
        E_{Q_k}\tau^2\le124/3.}
\]

证明直接展开同一个有限外域分区比的三次Laplacian，保留四阶内部图收缩和有符号项；重复钉点恒等式使所需固定阶费用可以被控制。它不假设一般高阶Ursell删域单调性，也没有用形式上的所有阶正性补掉无法证明的项。原RP根响应、QTM三矩及既有有限微分框架保留先行归属。

新四矩真正支持每个0<=p<4的质量尾
\[
 E[M^p1_{\{M>K\}}]\le224K^{p-4},
\]
特别三阶尾为224/K。对3<=p<=4，已有三矩14和本次四矩给14^(4−p)224^(p−3)的插值上界。四矩有界本身没有给四矩UI；也没有由这一有限阶图收缩证明五阶、n!全阶或小正参数指数矩。旧固定耦合路径的指数阈值与必要下界继续有效。

## 3. C4D v2：原临界无限法、观察尾与三阶矩过限

[完整v2主稿](../work/critical-current-fourth-moment-and-deletion-square-v2.md)、[完整审票](../work/critical-current-fourth-moment-and-deletion-square-v2-review.md)、[实际作者接收](../work/critical-current-fourth-moment-and-deletion-square-v2-acceptance.md)、[v2 freeze](../input/critical-current-fourth-moment-and-deletion-square-v2-author-freeze.json)。

始终取原三维临界自由态的二点函数G_c，以及未整体再缩放的完整模板
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 \lambda_R=(G_c*w_R)(0),\quad q_R=w_R/\lambda_R,\quad
 V_R=w_R^{\mathsf T}G_cw_R .
\]
全部实R>=1都用这一套参数。有限外盒只限制w_R和q_R，率中的lambda_R仍为原无限量；有限概率则用各自真实有限F_(R,H)、V_(R,H)，二者不能混淆。Gaussian势最大值、GKS和正权Schur支付有限QFM的条件。

新的过限核查同时处理了原完整记录法和随盒变化的删域核。对固定R及每个有限C，真实自由补域耗尽给B_(H,C)逐项收敛，固定可和主控sum_(i,j)q_iq_j<∞给HS收敛。原记录TV与这一逐记录核极限通过
\[
 \left|\int g_H\,dQ_H-\int g\,dQ\right|
 \le2\|g_H\|_\infty d_{\mathrm{TV}}(Q_H,Q)
       +\int|g_H-g|\,dQ
\]
分开处理。共同有界只要求固定R，不能暗中写成对R、C或远根一致的耗尽速度。FE/ID的完整记录、有限洞与可和源构造及ID9的一般TV原则是已有输入；本次证明了具体HS核满足其条件。

由此224和124/3传到每个原临界根律Q_(R,k)。再按原有序pair权
\[
 \rho_R(k)=\frac{w_R(k)F_R(k)}{V_R}
\]
正混合到实际两端点法mathcalQ_R。更强三行预算中的theta_r相应变成
\[
 \psi_{r,R}=\frac{f_R^{\mathsf T}A_R^rf_R}{V_R}\le1.
\]
这个pair混合不是Pi0，不带Gram权。

### 3.1 观察坐标的Gaussian尾

旧NW18/GE2的原pair均值身份在本模型中准确实现为
\[
 E_{\mathcal Q_R}B_{R,C}(i,j)
 =-\frac{\kappa_{4,c}(X_{w_R},X_{w_R},s_i,s_j)}{2V_R}
 \le\frac{f_R(i)f_R(j)}{V_R}.
\]
这里s_i=sqrt(q_R(i)) sigma_i，X_(w_R)=sum_x w_R(x) sigma_x。它的先行归属不改。令P_(MR)为观察坐标在Q_(MR)内的投影，并记
\[
 \tau^{\rm out}_{R,M}
   =\|B_{R,C}-P_{MR}B_{R,C}P_{MR}\|_{\mathrm{HS}}^2.
\]
逐项B²<=AB、Af<=f和上述均值给
\[
 E_{\mathcal Q_R}\tau^{\rm out}_{R,M}
 \le\frac{2\lambda_R}{V_R}
       \sum_{|i|_\infty>MR}w_R(i)
 \le C e^{-M^2/4}.
\]
最后一步使用原Gaussian的cosh比较F_R(x)>=lambda_R w_R(x)，从而V_R>=lambda_R sum w_R²。无需selected SQ或临界幂律。

对1<=p<2，再得
\[
 E(\tau^{\rm out}_{R,M})^p
 \le(Ce^{-M^2/4})^{2-p}(124/3)^{p-1}.
\]
该量和“C本身逃出大盒”不同：局域洞仍可改变远处二点函数。p=2没有空间趋零结论，也不由此得到tau²本身UI或连续坐标核的强紧性。GE在自己的Gaussian/SQ、有限外盒及观察窗口合同下已有更强静态高矩和指数尾；本稿不重报它们为未付，也不删除其条件。

### 3.2 原分量测度的真正三阶UI

同一完整两色记录中，native奇边分量S、第一色正分量T、并集正分量C满足S⊂T⊂C。对E∈{S,T,C}均用原q_R计质量。新四矩加旧CT原pair逃逸，给每个0<p<4
\[
 E_{\mathcal Q_R}
 [M_R(E)^p1_{\{C\not\subset Q_{MR}\}}]
 \le224^{p/4}(C_{\rm CT}/M)^{1-p/4}.
\]
平方空间截断改善为O(M^(−1/2))，三阶为O(M^(−1/4))。原有限逃逸先有V_(R,H)/V_R因子，固定尺度过限后才成为所用无限概率；没有任意远根的同常数空间尾。

若三个原正分量测度已有joint narrow分布极限，则总次数m<=3的有界连续测试积具有统一L^(4/m)控制，指数严格大于一，故其混合期望可过限。vague版本结合连续紧支撑cutoff和原质量/空间tightness，不能用不连续盒indicator直接冒充连续映射。

极限总质量四矩至多224只由Fatou得到；第四矩期望收敛和全实R唯一极限未付。这些正电流测度也不等于原有符号spin分布场。另有同一样本的混合费用
\[
 E[M^2\tau]\le124/\sqrt6,\qquad
 E[M^a\tau^b]\le224^{a/4}(124/3)^{b/2}
 \quad(a+2b\le4),
\]
这里a,b>=0；严格内部有UI，边界只给期望上界。

## 4. NMT：原native小质量尾与保留随机分母的能量

[完整主稿](../work/native-mass-lower-tail-and-short-range-energy.md)、[完整审票](../work/native-mass-lower-tail-and-short-range-energy-review.md)、[实际作者接收](../work/native-mass-lower-tail-and-short-range-energy-acceptance.md)、[作者freeze](../input/native-mass-lower-tail-and-short-range-energy-author-freeze.json)。

NMT仍取同一原临界自由态和完整未缩放Gaussian；Q_R在这份稿中是原有序marks、第一色完整marked odd-edge记录的native法，不能与C4D的augmented完整分量直接认成同一个随机集合。令
\[
 N_R=|S|,\qquad
 \mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G_c(z)^2,\qquad
 \ell_R=\frac{\lambda_R}{\mathcal B_R},\qquad
 K_R=\frac{R^3\mathcal B_R^3}{\lambda_R^2}.
\]
存在固定模型常数C_*>=1、R_*，使所有实R>=R_*、a>0满足
\[
 \boxed{Q_R(N_R\le a\ell_R)\le\min\{1,C_*a\}.}
\]
由此对每个固定0<alpha<1，
\[
 \boxed{E_{Q_R}(\ell_R/N_R)^\alpha
             \le\frac{C_*^\alpha}{1-\alpha}.}
\]
原marked singleton和重复marks全程保留；阈值小于一时事件为空。并且ell_R沿全部实R趋无穷。

### 4.1 新的同尺度响应，旧的原法Laplace比较

固定R，设h_R=lambda_R/R²。新bubble估计在每个辅助亚临界beta<beta_c下给
\[
 B_\beta=\sum_zG_\beta(z)^2
 \le C\left(\mathcal B_R+h_R^{3/2}\sqrt{\chi_\beta}\right).
\]
内域用原Gaussian bubble；外域结合CT滑动红外界与实际可和的G_beta。chi_beta<lambda_R时中间环带为空，不留下虚构的h_R²R费用。Gaussian Cauchy–Schwarz给lambda_R²<=CR³mathcalB_R及h_R³<=CmathcalB_R，使响应阈值可独立于R选择。

结合NO已有的同温度微分不等式
\[
 \beta B_\beta\chi_\beta'
       \ge\chi_\beta(\chi_\beta-B_\beta)
\]
积分到临界自由态易感率发散，得到
\[
 \chi_\beta\le C\left[
 \frac{\mathcal B_R}{\beta_c-\beta}
 +\frac{\lambda_R^3}{R^6(\beta_c-\beta)^2}\right].
\]
积分期间R、mathcalB_R、h_R固定。临界自由态发散通过DCT有限phi判据与不交立方壳确认，不把plus/free临界相等当输入。NO完整主稿、旧代数审查及审者额外直接读取的有限response scope均有精确来源和角色记录。

NL已有的详细奇图分解保留同一w_aw_b、两个物理marks、完整奇边记录以及无源外域even-partition因子。令beta(u)=atanh(e^(−u)tanh beta_c)，固定R,u先过完整记录TV和同源方差极限，得到原临界native法
\[
 E e^{-u|\xi|}
 \le\frac{V_{\beta(u)}(w_R)}{V_R}
 \le\min\left\{1,C\left[
 \frac{\mathcal B_R}{\lambda_Ru}
 +\frac{\lambda_R^2}{R^6u^2}\right]\right\}.
\]
这里只对右侧辅助spin方差降温，原采样current始终在beta_c。利用真实度数界|xi|<=3N_R，选择u与质量阈值倒数同阶，Gaussian Cauchy–Schwarz再把二次项吸入线性区，给出新下尾。不需临界纯幂或SQ序列。

### 4.2 容量置信度与NE7之间仍有两层差额

对每个预定epsilon∈(0,1)，可先固定M_epsilon和c_epsilon>0，使
\[
 Q_R\left(S\subset Q_{M_\epsilon R},\
          c_R(S)\ge c_\epsilon/K_R\right)\ge1-\epsilon.
\]
三件原同法事件分别控制空间逃逸、过小质量和旧NSR试探能量，使用union bound，不要求独立。置信度可预定，容量水平仍为NSR的1/K_R；c_epsilon可随epsilon↓0很快衰减，不能说同一固定容量水平的概率趋一。

旧NE1的实际短程量是
\[
 D_R(S)=\frac{R^3}{\lambda_R N_R^2}
       \sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y).
\]
有序点对、随机N_R^(−2)和onsite项R³/(lambda_R N_R)都保留。对每个固定M>=4、0<theta<1/3，NMT证明
\[
 E_{Q_R}\left[
 1_{\{S\subset Q_{MR}\}}(D_R/K_R)^\theta\right]
 \le C_{\theta,M}.
\]
样本内先由NSR试探能量I_R给D_R/K_R<=C_M(I_R/b_R)(ell_R/N_R)²，然后Hölder消耗2theta/(1−theta)<1阶逆矩。I_R与N_R无需独立。

它仍是分数矩，且K_R仍在分母；旧NE7要求其原事件上的一阶统一费用，尚未得到。一阶逆质量目前只从此尾推出O(1+log_+ell_R)，这不证明实际原逆矩发散。theta=1/3也不是模型最优性断言。

由容量只恢复同旧尺度的第四deficit下界
\[
 3-E(X_R/\sqrt{V_R})^4
   \ge(1-\epsilon)c_\epsilon/K_R.
\]
若另加G_c(z)asymp(1+|z|)^(−p)，则1<p<3/2时K_RasympR^(6−4p)，p=3/2时为log(2+R)³；这些仅是已有条件校准，不作本批新定理的前提，亦不产生固定正振幅。

## 5. TCP：原完整电流法、Gram权与实际moving tensor的两端消元

[完整主稿](../work/two-terminal-current-pushforward.md)、[完整审票](../work/two-terminal-current-pushforward-review.md)、[实际作者接收](../work/two-terminal-current-pushforward-acceptance.md)、[作者freeze](../input/two-terminal-current-pushforward-author-freeze.json)。

在任意有限自由零场铁磁图中，保留H⊃I={q>0}。每个隐藏连通分量至多接触两个保留端点，内部可有任意有限环。隐藏率原来就为零，没有关闭一个原正率坐标。旧TS给有效Ising图widehatLambda和正线性源投影W=Pw；旧CA已组织相同观察、原率与原方差的传递。这些不是本批新发现。

新步骤是**连通删域与消元交换**。原完整根分量C连通且含保留根；若它进入一个隐藏内部，必须先删掉至少一个保留端点。两个端点都活着的隐藏块因此原样保留；否则每个剩余隐藏碎片至多接一个活端点，其零场分区只是常数。于是
\[
 \zeta_{\Lambda\setminus C}(h)
       =\zeta_{\widehat\Lambda\setminus(C\cap H)}(h)
 \qquad(h\text{ supported in }H).
\]
再用有限函数族zeta_D(h_D)²的线性独立性：每个D的全正极端指数项具有正系数，取包含关系下最大的非零D即可逐项识别。因此原raw signed measure对每个实源a均有
\[
 \pi_*\eta^\Lambda_{k,a}
       =\eta^{\widehat\Lambda}_{k,Pa},\qquad
 \pi(C)=C\cap H.
\]
正源、F_k>0时得到整个原Q_k的推前；F_k=0保持raw零测度，不除零。该恒等式是保留顶点集的整个分布，不是只比较一两点占据，也不是恢复隐藏整数边流。

### 5.1 原Gram及同一输出全部保留

逐C的R、均值差d、协方差差Delta、B、moving矩阵Delta−2dd^T、质量M_C都只依赖trace。原量
\[
 a_{kij}=2f_kE_{Q_k}(B_C)_{ij},\quad
 T_0=\sum_{k,i,j}a_{kij}^2,\quad
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},
\]
\[
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}
           Q_k(C)Q_k(D)g_k(C,D)
\]
完全推前；没有把mean移出square，也没有把g误用成g²。活跃根的重复标签a_kkk=2f_kq_k>0支付T0正性；无活跃根时只保留raw零tensor。

原Brownian输出与两份删域密度相同，保留原坐标上的全部噪声，故
\[
 p_tR_C^2R_D^2
 =e^{-t(M_C+M_D)}
       \frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}
\]
精确交换。两个外域密度看到一个输出，相交质量计两次，P^(−3)不改。于是原initial-Gram平均mathcalL(t)和实际完整moving tensor分别相等地传到有效图；这两个量不能互代。

对确定性0<=a<=w，隐藏依赖的eta_a/eta_w标记只以trace条件均值推前，不能主张逐样本相同。它们仍在原w的Pi0、f和T0下计算。数据依赖源与两个X源槽不在此结论中。

### 5.2 森林应用与一个循环物理图类

若有效图是森林，旧GL increasing-mark domination和旧TP完整实际tensor预算可直接使用，给
\[
 \mathcal L^\Lambda(t)\le1,\qquad
 E_{P_t^\Lambda}\mathcal T_q^\Lambda(h;a)
       \le(1+6\sqrt t)^2T_0
 \quad(t\ge0,\ 0\le a\le w).
\]
全部有限t、原ordered triples、重复标签和原6V_w分母保留。积分系数为1+(72/7)sqrt(T)+27T。常数和森林机制明确归GL/TP；本批增量是原law的精确传递。

原来只有一或两个实际观察坐标时，任意有限隐藏图都满足假设。另一个真正循环的例子是固定有限J>0的K4块链，w=1在所有物理顶点；只在原articulation观察点取q=1/lambda_m，隐藏q原本为零。有效图为链，原lambda_m在m上统一有界，但
\[
 \mathcal S_{\rm off}\ge 2mg^2/\lambda_m^2\longrightarrow\infty.
\]
完整mathcalL与moving常数仍一致。旧OGM在物理森林上已有非必要性例子，本批只把它扩到这一非cactus循环物理类。

原全正q迫使H=V，故三维完整Gaussian通道不能靠这一步消元。不同根的分量可只在隐藏点相交而trace不交；同根Pi0两分量已经自动共享根。hidden overlap、双源槽、原Binder和无限过限均没有被这个finite trace theorem解决。

## 6. 实际完整审查、接收与版本记录

| 本批对象 | 新数学作者 | 指定完整审者 | 主稿 / freeze / 审票 / 接收 LF |
|---|---|---|---:|
| QFM | /root/source_split_review | /root，非作者非盲 | 412 / 201 / 205 / 81 |
| C4D v2 | /root | /root/repeated_sector_bounds，非作者非盲 | 373 / 250 / 380 / 86 |
| NMT | /root/overlap_subdivision_review | /root/source_split_review，非作者非盲 | 596 / 624 / 489 / 101 |
| TCP | /root/repeated_sector_bounds | /root，非作者非盲 | 492 / 307 / 193 / 132 |

四件最终稿各有一张完整票并有实际数学作者本人全文接收，当前均零未解决必改项。NMT审者是旧QTM/QFM作者，但NMT未采用QTM/QFM；C4D审者是旧OGM及新TCP作者，root则是C4D作者与TCP审者。这些团队内既往关系和交叉角色完整披露，不能描述成互不相关的四条全链复证。来源票、作者自读、root综合阅读、哈希核验和本次发表都不给任何对象增加票。

**C4D有一次保留的版本自纠。** v1冻结后，root自行发现未付范围段写成g²/T0，和原OGM3记号不符；在最终审票前主动改为4f_k²g/T0并另存v2。C4D1–26及31个display数学块未改，审者对完整v2重新读审。v1两件保留在[input原稿](../input/critical-current-fourth-moment-and-deletion-square.md)和[input freeze](../input/critical-current-fourth-moment-and-deletion-square-author-freeze.json)，v1零完整PASS；不能写成“v1原样无修补通过”。

Root已实际全文读完本批四件主稿、四件freeze、四张最终审票及四份真实作者接收。NMT属于root采用阅读，零额外票；QFM/TCP属于root指定审查；C4D属于root形成与接收。输出截断均补到实际完整内容，详细读段及精确bytes/SHA256/Git blob在source-26及各冻结记录，不把命令成功当全文阅读。

## 7. 同行只读接续、先行信用与发布边界

本批的[限定同行intake](../input/peer-batch26-tcp-gram-intake.md)及[完整freeze](../input/peer-batch26-tcp-gram-intake-freeze.json)固定在daffe5c864d86f952614a616d006c610fd778533。reader实际读取14个unit的直接树，并全文读取3.3.6 CM与3.3.3 PGR两份主稿、两张既有完整审票和两份实际作者接收；CM接收从原archive指定content字段完整取出，不宣称全读整个archive。

Root全文读取该199-LF intake与654-LF freeze；没有由此把CM/PGR六原件算成root已全文阅读，也不新增同行审票。CM的完整有限simple-cycle原双副本系数符号已付，不再保留旧角点未付的历史状态；PGR保留真实current-dependent j的Bayes后验和原池Gaussian观察，所得显式证书仍衰减。两者不被偷换成原Q_k/Pi0或固定正原第四振幅。B29/B30其余BG/PN/CB/SR只按报告和forum读深导航，不作为本批新证明前提。

TCP的直接前提更细：作者与root都全文读取TS、RP、GL、TP、CA五组主稿和完整审票；原TS两端spin/source投影、CA观察/原方差传递、RP当前法、GL/TP森林预算均保留原信用。三个comparison-only主稿只由TCP作者全文读，root核身份和范围，未全文读；更深NW/NL/TM/PM/UR/AP/GA祖先不补记成新全文审查。NMT的NO/NL/NSR/CT与DCT原文范围、C4D的FE/ID/CT/GE范围也各自逐人记账。

root在更晚的准备cut **d7b3d603acfa1a0afe953de783a9897f02f95e9f**（14:20:26Z）重新读取root/research树及全部14个直接unit身份；own仍为batch25树5f01fa4d15aa7bc7e712ec00a7ba5214258065a2，共享项与AGENTS旧blob不变。它是结构检查，不是全文审查所有并发新稿。实际发表父提交、non-force expected-head更新及最终ref回读另以真实publication receipt记录，不在本预制报告中虚写成功。

只写本unit路径research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9。保存新四链、v1历史、限定intake、本报告和source；归档[batch25真实发表收据](../input/batch25-publication-receipt.json)以及[已发24–25论坛正文](../input/forum-batches24-25.md)和[其精确回读收据](../input/forum-batches24-25-receipt.json)。旧论坛中QFM“候选”的状态保留其13:31:48Z当时历史，本批闭合由当前四链记录承接。其他unit和共享文件保持发布时实际父提交原样。

## 8. 原剩余问题与下一步

原固定正第四振幅尚未得到，因而整个非Gaussian共形极限不能宣称完成。当前更窄的可检验缺口是：

- 原native能量中小质量、近距点对和原随机逆平方的联合控制；NMT的线性尾与低阶逆矩是否能结合真实空间几何进一步减少明确费用。
- 原Pi0加权下相对T0的尾与完整实际moving tensor；原raw-law四矩不能直接跨过这一步。既有Pi0已付阶数须按原来源复核，不能再重复提出为新结果。
- 原全正观察率下循环或重叠环结构的真实joint-Gram费用；优先查明旧cycle/FC47/FCM已覆盖的有限类，再研究剩余项，不能把一个pair的坏行为升格为原summed量的反例。
- 即使正振幅路线推进，固定纯幂、唯一全实mesh极限、所有Schwartz矩和同一场共形/OS合取仍须逐项证明。

后继探索不进入本批证明前提，也不因尚未闭合而拖延已经完成的自然批次。所有新数学检查均为解析推导；Python只经uv run --no-project python处理文字、身份和打包，未把程序结果或来源标签用作数学证明。原目标保持OPEN，工作继续在同一个Ising 3.3.9内推进。
