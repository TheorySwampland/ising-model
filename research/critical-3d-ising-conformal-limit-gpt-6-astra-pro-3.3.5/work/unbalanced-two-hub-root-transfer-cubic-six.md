# UTH71：不平衡两枢纽图的根转移与完整三槽六界

Unit **Ising 3.3.5**。日期：2026-10-13 UTC。
数学共同作者：**/root/resume_cdf_reception 与 /root**，均0独立票。
本文是新的有限图作者候选，等待完整非作者独审；原三维问题仍 **OPEN**。

## 1. 原模型、结论与来源

先在任意有限无自环铁磁图上使用零外场、自由边界、有限非负耦合。
记原相关为G，原完整整数source-plus-vacuum双current组件律为Q_ab。
两物理端点始终作为标记保留，a=b时只抵消奇偶源，不删除根标记；
所有正偶数current计数也属于正支持。记

\[
 T^D=\widetilde G^{V\setminus D},\qquad \beta^D=G-T^D,
 \qquad \chi_v=\mathbf1_{\{v\in D\}}.
 \tag{UT1}
\]

G_ab=0时所有乘G_ab的原表达按raw零测度解释，不形成Q_ab。
对任意原有限观察率q≥0，定义CDF的完整有序三槽矩阵

\[
 K_{kx}(q)=\sum_{a,b,c}q_aq_bq_cG_{ab}^2
   \operatorname{Cov}_{Q_{ab}}(T^D_{kc},T^D_{xc}).
 \tag{UT2}
\]

每槽的协方差矩阵是PSD；该事实本身不说明K的逐项正号。
重复源槽的逐项非负已由RSC2的原raw平方补偿证明。

本文先证明一个允许任意其余core的局部根转移身份。其后取图严格为K₂,ₙ，
两个枢纽h₁,h₂，叶1,…,n，n≥2，无额外边。每叶i的两条边允许不同：

\[
 J_{h_1i}=A_i>0,\qquad J_{h_2i}=B_i>0,
 \qquad A_i,B_i<\infty.
 \tag{UT3}
\]

不同叶也不要求相等。本文的完整图族结论是

\[
 \boxed{K_{kx}(q)\ge0\quad\text{对所有物理根 }k,x
       \text{ 及全部原 }q\ge0.}
 \tag{UT4}
\]

根、source和column均不被复制成独立物理点，枢纽率未被置零。
令完整原源w≥0，F=Gw，qF≤w，并沿用原完整混合组件律Q_k。
记A=√D_q G√D_q、B_D=√D_q β^D√D_q、M_D=tr B_D、
τ_D=tr B_D²、J_D=tr(AB_D²)。则对每个F_k>0，

\[
 \boxed{E_{Q_k}[M_D^3+3M_D\tau_D+2J_D]
       \le \frac{6[(GD_q)^3F]_k}{F_k}\le6.}
 \tag{UT5}
\]

特别允许q_k=0，并得到裸三阶上界E M_D³≤6，未声称此图族的裸常数最优。
CDF原current身份及完整根等式、RSC2重复槽平方补偿、
THC均匀两枢纽和BTH每叶平衡但叶间不均匀结果保留原优先权。
本稿新增局部根转移、任意两边耦合的有向重复槽公式及循环比值六项补偿。
旧数学票不转移为本稿的新票。

## 2. 任意core上的局部根转移

本节不要求其余图为两枢纽星状图。只要求一个或两个待转移的不同物理顶点
r,s，各自的全部邻点恰为同一对不同顶点h₁,h₂，边耦合分别为A_v,B_v>0。
两根之间没有边，也没有其他邻边。其他core可为任意有限铁磁图。
定义只依该根两条边的非负系数

\[
 s_v=\tanh(A_v+B_v),\quad d_v=\tanh(A_v-B_v),\qquad
 a_v=\frac{s_v+d_v}{2},\quad b_v=\frac{s_v-d_v}{2}.
 \tag{UT6}
\]

因为A_v,B_v>0，有s_v>|d_v|，故a_v,b_v>0。固定两个枢纽自旋后，
该根自旋的条件均值恰为a_v σ_h₁+b_v σ_h₂。若两个枢纽都保留，
对不等于该根的列c，在同一诱导图上因此有

\[
 T_{vc}=a_vT_{h_1c}+b_vT_{h_2c}.
 \tag{UT7}
\]

这是物理条件期望恒等式，不是假设任何删除差矩阵为PSD。

### 2.1 单枢纽删除时的原current积分

固定原source/column a,b,c，均不同于待转移的根叶。
考虑h₂属于source组件D而h₁不属于D的事件。给定其余core的组件及current，
根v若被保留，它在互补图中是只接h₁的pendant；它的两vacuum current
权和为cosh²A_v。若v在D中，其连向被删除h₂的两current计数均为偶数，
且至少一个正，权和为cosh²B_v−1=sinh²B_v；到h₁的跨组件边计数全为零。
删除或加入这个pendant不改变其余core的连通条件。

所以在这一分支，非源根叶的条件保留率为

\[
 \eta_v^{(1)}=
 \frac{\cosh^2 A_v}{\cosh^2 A_v+\sinh^2B_v},\qquad
 \eta_v^{(1)}\tanh A_v
 =\frac{\sinh A_v\cosh A_v}{\cosh(A_v+B_v)\cosh(A_v-B_v)}
 =a_v.
 \tag{UT8}
\]

两根r,s的这两个状态按原局部权条件独立，因为各自是不同pendant，
权乘积没有额外连接约束。互补图中，积分无外场pendant只乘常数cosh A_v，
故其余T_h₁c不依根叶是否保留；这里c≠r,s不可省略。
由T_vc=1_{v保留} tanh A_v T_h₁c，条件积分给UT7右侧的a_v项。
另一分支交换枢纽，保留率乘tanh B_v恰为b_v。

若两个枢纽都不在D中，根叶不能连接到D，故必保留，UT7逐D成立。
若两个枢纽都在D中，保留的根叶是孤立自旋，列又不是该根，故T_vc=0；
两个枢纽对应的零延拓列也为零。这两种情形无需任何条件独立。
这些论证同样包括a=b的原带标记vacuum组件、hub source及所有允许的c。

### 2.2 不同根的精确协方差转移

写U_c=(T_h₁c,T_h₂c)ᵀ，v_r=(a_r,b_r)ᵀ。
按上述三种枢纽状态分别积分，在原同一个Q_ab下得到

\[
 E T_{rc}=v_r^T E U_c,\qquad
 E[T_{rc}T_{sc}]=v_r^TE[U_cU_c^T]v_s\quad(r\ne s).
 \tag{UT9}
\]

单枢纽分支的第二式使用两个不同根的独立保留；双枢纽保留用逐D的UT7，
双枢纽删除两边均零。因此

\[
 \boxed{\operatorname{Cov}_{Q_{ab}}(T_{rc},T_{sc})
 =v_r^T\operatorname{Cov}_{Q_{ab}}(U_c)v_s.}
 \tag{UT10}
\]

一个根已经是h_j时，以e_j替代其系数向量，同样成立。
等根不声称UT10；条件保留会额外产生方差，而原方差本就非负。
本节只转移同列成对协方差，不断言整个组件律对所有单调函数正关联。
原raw零通道按零解释；不引入新的条件Ising先验或新current律。

### 2.3 从全部原率到不观察待转移根

对任意不同根k,x，把待转移的叶根率置零，所得记为q′。
在UT2中，被删去的每一项都非负：如果该根在source a或b中，对应随机变量
恒零；如果它仅为column c=k，则

\[
 \operatorname{Cov}(T_{kk},T_{xk})
 =\Pr(k\in D)\,E T_{xk}\ge0,
 \tag{UT11}
\]

因为T_kk是保留指标且T_xk在k删除时为零。另一根同理。
故K_kx(q)≥K_kx(q′)。在剩下的每槽使用UT10并求和，得到

\[
 K_{rs}(q')=a_ra_sK_{h_1h_1}(q')
 +(a_rb_s+b_ra_s)K_{h_1h_2}(q')+b_rb_sK_{h_2h_2}(q').
 \tag{UT12}
\]

一个枢纽根的式子只留相应一行。q′只用于证明中的非负删项比较，
最终结论UT4和UT5仍针对全部原q；未改变原w或组件实验。
因此若同一原图的两枢纽条目对所有q≥0非负，则所有此类叶根条目非负。
这没有将潜叶积分成另一张图，也没有一般core的K_h₁h₂符号结论。

## 3. 不平衡K₂,ₙ的精确配分和单枢纽分支

以下严格回到UT3，不添加hub边或任何其他边。对每叶沿用UT6，并设

\[
 z_i^+=\cosh(A_i+B_i),\quad z_i^-=\cosh(A_i-B_i),\quad
 x_i=s_i^2-d_i^2>0,\quad\theta_i=1-d_i^2>0,
\]
\[
 P_+=\prod_i z_i^+,\quad P_-=\prod_i z_i^-,\quad
 \pi=\frac{P_+}{P_++P_-},\quad b=\frac{P_-}{P_++P_-},
 \quad\mathfrak c=\frac{\pi^2b^2}{4}.
 \tag{UT13}
\]

这里标量b不是根系数b_i，也不是source端点标签。0<b<π<1，
0<x_i<θ_i。将自旋配分除2^{|V|}，有

\[
 Z=\frac{P_++P_-}{2},\quad
 G_{h_1i}=\pi s_i+b d_i,\quad
 G_{h_2i}=\pi s_i-b d_i,\quad
 g_{ij}:=G_{ij}=\pi s_is_j+b d_id_j\quad(i\ne j).
 \tag{UT14}
\]

证明是在四个固定hub自旋指派下逐叶求和：相同hub符号时叶均值为共同符号乘s_i，
相反hub符号时为h₁符号乘d_i。叶的独立性只在固定两个hub自旋后使用。

固定两个不同叶source i,j。若D恰含h₁而不含h₂，则两个源叶的源边
各贡献sinh A_i cosh A_i；每个非源叶l加入D的权为sinh²A_l，
保留在互补h₂星图的权为cosh²B_l。两种权之和为

\[
 S_l=\sinh^2 A_l+\cosh^2B_l
 =z_l^+z_l^-=\sinh^2B_l+\cosh^2A_l.
 \tag{UT15}
\]

因此两个single-hub分支的原raw质量分别为

\[
 \widehat p_{ij}^{(1)}
 =\frac{\prod_lS_l}{Z^2}
   \frac{\sinh A_i\cosh A_i}{S_i}
   \frac{\sinh A_j\cosh A_j}{S_j}
 =\pi b(s_i+d_i)(s_j+d_j),
\]
\[
 \widehat p_{ij}^{(2)}=\pi b(s_i-d_i)(s_j-d_j).
 \tag{UT16}
\]

它们是G_ij Q_ij分支质量，须除g_ij才是Q_ij分支概率。
正偶数边全部包含在sinh²权中，没有改为奇支持。非源叶条件保留独立。
当h₁保留时，其与叶l的删除相关条件平均为a_l=(s_l+d_l)/2；
当h₂保留时则为b_l=(s_l−d_l)/2。

两个不同source叶不可能在不含任何hub的连通组件内。
故对第三个不同叶l，两个hub列变量分别只在互斥分支中非零，联合矩为零。
利用UT16及a_lb_l=x_l/4，得到精确负项

\[
 g_{ij}^2\operatorname{Cov}_{Q_{ij}}
      (T_{h_1l},T_{h_2l})
 =-\widehat p_{ij}^{(1)}\widehat p_{ij}^{(2)}a_lb_l
 =-\mathfrak c\,x_ix_jx_l.
 \tag{UT17}
\]

其系数在三叶槽中完全对称，虽然图或耦合无需在叶置换下不变。
本文不预设不平衡图上其他不同根单槽协方差的符号，也不援用BTH七行逐项正号，
而使用UT10–12在完整求和后处理它们。

## 4. 重复叶源的精确有向系数

对i≠j定义R_ij=Cov_Qii(T_h₁j,T_h₂j)。在Q_ii下，两个hub都保留
当且仅当原带标记根组件D={i}，其质量是Z_{V\{i}}²/Z²。
其余分支至少删除一个hub，使两个hub列变量的乘积为零。
在D={i}分支应用UT14的删叶配分，精确联合矩为

\[
 E_{Q_{ii}}[T_{h_1j}T_{h_2j}]
 =\pi^2(1-s_i^2)s_j^2-b^2(1-d_i^2)d_j^2.
 \tag{UT18}
\]

没有除以任何可能为零的诱导图hub相关。原RSC2命中身份给两个均值

\[
 E_{Q_{ii}}T_{h_1j}
 =\pi(s_j-g_{ij}s_i)+b(d_j-g_{ij}d_i),
\]
\[
 E_{Q_{ii}}T_{h_2j}
 =\pi(s_j-g_{ij}s_i)-b(d_j-g_{ij}d_i).
 \tag{UT19}
\]

从UT18减去这两个均值的乘积，得

\[
 \boxed{R_{ij}=g_{ij}^2
    [\pi^2(1-s_i^2)-b^2(1-d_i^2)].}
 \tag{UT20}
\]

完整代数如下：置u=s_i s_j、v=d_i d_j、g=πu+bv。
展开的非g²项为
−π²u²+b²v²+2g(π²u−b²v)=(π−b)g²，
剩余为−g²(π²s_i²−b²d_i²)。由π²−b²=π−b，恰得UT20。
排除的是source i，一般不能把R_ij换成R_ji。

又因

\[
 \left(\frac{z_l^+}{z_l^-}\right)^2
 =\frac{1-d_l^2}{1-s_l^2}
 =\left(1-\frac{x_l}{\theta_l}\right)^{-1},
\]

UT20等价于精确乘积式

\[
 R_{ij}=b^2\theta_i g_{ij}^2
   \left[\prod_{l\ne i}\left(1-\frac{x_l}{\theta_l}\right)^{-1}-1\right].
 \tag{UT21}
\]

该式的非负性也与一般图RSC2吻合。若A_i=B_i，则d_i=0、θ_i=1，
UT21精确退化为BTH的有向公式；不需要取极限。

## 5. 循环比值六项补偿

首先有一个不要求d_i同号的下界：

\[
 g_{ij}\ge\pi(s_is_j-|d_id_j|)\ge\pi\sqrt{x_ix_j}.
 \tag{UT22}
\]

第一步使用0<b≤π；第二步由正数s_i>|d_i|及恒等式
(s_is_j−|d_id_j|)²−x_ix_j=(s_i|d_j|−s_j|d_i|)²≥0。
将UT21中非负乘积展开仅保留一次项，得到

\[
 R_{ij}\ge4\mathfrak c\,x_ix_j
       \sum_{l\ne i,j}x_l\frac{\theta_i}{\theta_l}.
 \tag{UT23}
\]

这里不能逐项丢掉θ_i/θ_l。它在完整六项中才消去。
固定无序三叶集合{i,j,l}，六个有序项对应
q_i²q_j θ_i/θ_l、q_i²q_l θ_i/θ_j，以及对j、l的其余四项。
每个θ在分子和分母都出现两次，因此六项的乘积恰为(q_iq_jq_l)^6。
AM–GM给六项和≥6q_iq_jq_l，零率同样成立。
置

\[
 S(q)=\sum_{i,j,l\ \mathrm{all\ distinct\ leaves}}
       x_ix_jx_lq_iq_jq_l.
\]

逐无序集合求和，UT23遂给

\[
 \sum_{i\ne j}q_i^2q_jR_{ij}\ge4\mathfrak c S(q).
 \tag{UT24}
\]

对于K_h₁h₂，三槽全互异且含hub的项为零：若hub在source则删除相应根；
若hub在column而source是两个叶，则每个D必删至少一个hub，另一hub到该列
的相关也为零。全互异三叶的总和由UT17恰为−𝔠S。
重复叶槽只有(a,b,c)=(i,i,j)贡献R_ij；另两种重复摆位把列作为源删除。
其余重复槽由RSC2非负，记其完整总和为E_hub(q)≥0。
于是完整有序和具有精确分解及下界

\[
 \boxed{K_{h_1h_2}(q)=
 \sum_{i\ne j}q_i^2q_jR_{ij}-\mathfrak c S(q)+E_{\rm hub}(q)
 \ge3\mathfrak c S(q)+E_{\rm hub}(q)\ge0.}
 \tag{UT25}
\]

这覆盖全部枢纽率，n=2时S为空和。对角条目本就是方差和，非负。
用UT11–12将任意其他不同根转至hub二乘二矩阵，证明UT4。
没有将单槽的负号、全互异扇区的负号或PSD与逐项正号混淆。
至少三个叶率正时，完整全互异扇区的hub非对角条目严格负−𝔠S，
但重复槽支付后UT25成立。

## 6. 原完整源适配、退化和最终边界

CDF原CF21按完整w收缩，恰为

\[
 F_kE_{Q_k}[M_D^3+3M_D\tau_D+2J_D]
 =6[(GD_q)^3F]_k-4(K(q)w)_k.
 \tag{UT26}
\]

由UT4和w≥0，最后项非正。再由qF≤w及G逐项非负，
GD_qF=G(qF)≤Gw=F，三次迭代给(GD_q)³F≤F。
只除F_k>0即得UT5；不用q_k>0。M_D、τ_D≥0，且
tr(AB_D²)=Σ_{u,v,z}A_uv(B_D)_vz(B_D)_zu≥0，因为这些条目非负。
故裸上界随之成立；B_D为PSD未被使用。

全零q时所有费用为零。没有F_k>0的根不形成Q_k；连通正耦合图上非零w
保证所有F_k>0。有限耦合确保全自旋支持及所有显示的正分母，但不要求图族
统一分母下界。本文图族定理取A_i,B_i>0，不新增零边极限定理；n≤1可由
已接受的森林范围处理，未作为新的循环图结论。

局部根转移允许任意core，但它只把同列协方差和完整K条目转到该同一原图的
hub条目，未证明任意core的hub符号。图族UT4仅为严格K₂,ₙ；额外hub边、
叶间边或其他新增边均未纳入本稿图族定理。一般有限图完整K或Kw符号、
原裸六界的一般性与最优性仍OPEN。

本稿没有支付原共同输出正时间加权退出、moving Hessian或非线性余项。
原三维临界Ising全实网格、固定纯幂规范、全部实Schwartz测试、
唯一非高斯极限、Schwinger/OS/clustering和完整共形结论仍 **OPEN**。
全部数学为手推；无数学程序、枚举、模拟、CAS或旧checker，未读AGENTS2。
精确直接来源、实际作者阅读及冻结状态见相邻source与freeze；发表尚未发生。
