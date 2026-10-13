# HET73：带铁磁枢纽边的两枢纽图与三槽补偿余量

Unit **Ising 3.3.5**。数学共同作者：**/root/resume_cdf_reception 与 /root**。
两位作者均 **0 独立票**。日期：2026-10-13 UTC。
这是自然批次73的作者稿；完整非作者独审与实际作者接收尚待进行。
直接前提UTH71已完成真实新独审及实际作者接收，其精确七件与最终门将绑定于来源。
原三维临界非高斯共形标度极限问题仍 **OPEN**。

## 1. 原图族、完整三槽矩阵与结论

取两个不同枢纽h₁,h₂和n≥2片叶，严格只有边h₁i、h₂i及h₁h₂。
零外场、自由边界，全部耦合有限，并设

\[
 J_{h_1i}=A_i>0,\qquad J_{h_2i}=B_i>0,\qquad
 J_{h_1h_2}=J_0\ge0.
 \tag{HE1}
\]

每片叶的两边可以不平衡，各叶也无需相同。J₀=0表示该边无作用。
不允许额外叶间边、额外顶点或其他边。以下q≥0是全部原有限观察率，
包括两个枢纽率；w≥0是完整原源，不删掉原有观察点。

沿用CDF完整原整数source-plus-vacuum双current律Q_ab、原相关G，
以及删除组件D后的零延拓相关Tᴰ。两个物理source标记始终保留，
a=b只抵消奇偶源而不删除带标记组件，正偶数current计数也全部保留。
记βᴰ=G−Tᴰ，定义原完整有序三槽矩阵

\[
 K_{kx}(q)=\sum_{a,b,c}q_aq_bq_cG_{ab}^2
    \operatorname{Cov}_{Q_{ab}}(T^D_{kc},T^D_{xc}).
 \tag{HE2}
\]

一般raw零通道按零质量解释，不对它除G_ab或形成新概率。
本稿图族连通且叶耦合正，相关分母均正。主要结论为

\[
 \boxed{K_{kx}(q)\ge0\quad\text{对全部原率q及所有物理根k,x}.}
 \tag{HE3}
\]

设F=Gw、qF≤w，使用CDF原完整混合组件律Q_k，并记
A=√D_q G√D_q、B_D=√D_q βᴰ√D_q、M_D=tr B_D、
τ_D=tr B_D²、J_D=tr(AB_D²)。则每个F_k>0均有

\[
 \boxed{E_{Q_k}[M_D^3+3M_D\tau_D+2J_D]
 \le \frac{6[(GD_q)^3F]_k}{F_k}\le6.}
 \tag{HE4}
\]

这包括q_k=0，并蕴含裸上界E M_D³≤6；不声称裸常数最优。
下文保留E−1产生的显式非负余量；不声称不同J₀模型间K的单调性。
CDF原身份、RSC2一般图重复槽及UTH局部根转移与循环比值补偿保留原优先权。
新增的是J₀≥0的完整图族扩展、精确枢纽边因子及其额外正余量。

## 2. 精确配分与跨枢纽分支

定义各叶局部量

\[
 s_i=\tanh(A_i+B_i),\quad d_i=\tanh(A_i-B_i),\quad
 x_i=s_i^2-d_i^2>0,\quad\theta_i=1-d_i^2>x_i,
\]
\[
 z_i^+=\cosh(A_i+B_i),\quad z_i^-=\cosh(A_i-B_i),\quad
 P_\pm=\prod_i z_i^\pm,
\]
\[
 \pi=\frac{e^{J_0}P_+}{e^{J_0}P_++e^{-J_0}P_-},\quad
 b=\frac{e^{-J_0}P_-}{e^{J_0}P_++e^{-J_0}P_-},\quad
 \mathfrak c=\frac{\pi^2b^2}{4},\quad E=e^{4J_0}\ge1.
 \tag{HE5}
\]

标量b与叶根转移系数b_i不同。叶耦合严格正且J₀≥0，所以0<b<π<1。
按四个固定hub自旋逐叶求和，除去2^{|V|}后的配分与相关恰为

\[
 Z=\frac{e^{J_0}P_++e^{-J_0}P_-}{2},\qquad
 G_{h_1i}=\pi s_i+b d_i,\quad G_{h_2i}=\pi s_i-b d_i,
\]
\[
 g_{ij}:=G_{ij}=\pi s_is_j+b d_id_j\quad(i\ne j).
 \tag{HE6}
\]

新增的hub边只改变相同、相反hub自旋两种权的比值；固定hub后各叶仍独立。
局部根系数沿用

\[
 a_i=(s_i+d_i)/2>0,\qquad b_i=(s_i-d_i)/2>0,
 \qquad a_i b_i=x_i/4.
 \tag{HE7}
\]

固定两个不同叶source i,j。若其组件D只含h₁而不含h₂，则新增hub边
跨过组件边界，两份current的该边计数必须全为零，贡献恰为1。
源叶各贡献sinh A_i cosh A_i；非源叶加入D的权为sinh²A_l，
保留在互补h₂星图的权为cosh²B_l。两种权之和仍为

\[
 S_l=\sinh^2A_l+\cosh^2B_l
 =\cosh(A_l+B_l)\cosh(A_l-B_l)=z_l^+z_l^-.
 \tag{HE8}
\]

原raw分支质量除以Z²。由于
P₊P₋/Z²=4πb，新增的e^{J₀}与e^{-J₀}在πb中恰好相消，故

\[
 \widehat p_{ij}^{(1)}=\pi b(s_i+d_i)(s_j+d_j),\qquad
 \widehat p_{ij}^{(2)}=\pi b(s_i-d_i)(s_j-d_j).
 \tag{HE9}
\]

它们为G_ij Q_ij的质量，不是未除g_ij的分支概率。
正偶数current由sinh²权完整计入。非源叶保留状态仍按这些局部权条件独立。
在仅h₁保留的分支，T_h₁l的条件均值为a_l；仅h₂保留则为b_l。

两个不同source叶的组件不可能不含任何hub。因而对第三片不同叶l，
两个hub列变量分别只可能在互斥single-hub分支非零，联合矩为零。
从HE9得到精确完整source加权协方差

\[
 g_{ij}^2\operatorname{Cov}_{Q_{ij}}(T_{h_1l},T_{h_2l})
 =-\widehat p_{ij}^{(1)}\widehat p_{ij}^{(2)}a_lb_l
 =-\mathfrak c x_ix_jx_l.
 \tag{HE10}
\]

此负项的三叶系数完全对称。它只是全互异扇区，尚未作完整三槽求和。

## 3. 重复叶源与新增的铁磁边因子

对不同叶i,j，令R_ij=Cov_Qii(T_h₁j,T_h₂j)。Q_ii保留原物理根i。
两个hub都保留当且仅当D={i}；其概率为Z_{V\{i}}²/Z²。
此时互补图保留原J₀，删除的是整片叶i及其两条边。
用HE6在删叶互补图计算联合矩，得到

\[
 E_{Q_{ii}}[T_{h_1j}T_{h_2j}]
 =\pi^2(1-s_i^2)s_j^2-b^2(1-d_i^2)d_j^2.
 \tag{HE11}
\]

其余分支至少删除一个hub，使联合乘积为零。没有除以诱导图的hub相关。
RSC2一般图原命中均值身份给

\[
 E T_{h_1j}=\pi(s_j-g_{ij}s_i)+b(d_j-g_{ij}d_i),\qquad
 E T_{h_2j}=\pi(s_j-g_{ij}s_i)-b(d_j-g_{ij}d_i).
 \tag{HE12}
\]

从HE11减去HE12的乘积。置u=s_i s_j、v=d_i d_j、g=πu+bv；
利用−π²u²+b²v²+2g(π²u−b²v)=(π−b)g²及π−b=π²−b²，得

\[
 R_{ij}=g_{ij}^2[\pi^2(1-s_i^2)-b^2(1-d_i^2)]
 =b^2\theta_i g_{ij}^2
 \left[E\prod_{l\ne i}\left(1-\frac{x_l}{\theta_l}\right)^{-1}-1\right].
 \tag{HE13}
\]

第二等号用(π/b)²=E(P₊/P₋)²及
(z_l⁺/z_l⁻)²=(1−x_l/θ_l)^{-1}。源i的因子被恰好消去。
有向量R_ij一般不等于R_ji，不能交换其源索引。
J₀=0时HE13精确还原UTH，非零J₀并未修改其旧冻结陈述。

不要求d_i同号。因为π≥b且s_i>|d_i|，

\[
 g_{ij}\ge\pi(s_is_j-|d_id_j|)\ge\pi\sqrt{x_ix_j},
 \tag{HE14}
\]

最后一步平方差为(s_i|d_j|−s_j|d_i|)²≥0。
E≥1以及各x_l/θ_l∈(0,1)给

\[
 E\prod_{l\ne i}(1-x_l/\theta_l)^{-1}-1
 \ge (E-1)+E\sum_{l\ne i,j}x_l/\theta_l.
\]

所以有新的重复槽下界

\[
 \boxed{R_{ij}\ge4\mathfrak c x_ix_j
 \left[(E-1)\theta_i+E\sum_{l\ne i,j}x_l\frac{\theta_i}{\theta_l}\right].}
 \tag{HE15}
\]

未保留的j一次项及全部高次项均非负；不需要声称该下界最优。

## 4. 完整有序计数、所有枢纽率与显式余量

定义两个非负多项式，只在原叶索引上求和：

\[
 \mathcal S(q)=\sum_{i,j,l\ \mathrm{all\ distinct}}x_ix_jx_lq_iq_jq_l,
 \qquad
 \mathcal P(q)=\sum_{i\ne j}\theta_i x_ix_jq_i^2q_j.
 \tag{HE16}
\]

每个无序三叶集合的六项q_i²q_j θ_i/θ_l，其乘积为(q_iq_jq_l)^6，
因为每个θ在分子分母各出现两次。六项AM–GM给和≥6q_iq_jq_l；
零率直接成立。将HE15完整求和即得

\[
 \sum_{i\ne j}q_i^2q_jR_{ij}
 \ge4\mathfrak c(E-1)\mathcal P(q)+4\mathfrak c E\mathcal S(q).
 \tag{HE17}
\]

在K_h₁h₂中，三槽全互异而含hub的项均为零：hub在source则相应根
被删除；hub仅在column且source为两个叶，则每个D必删至少一个hub，
两个列变量至少一个为零。新增hub边不改变这个组件事实。
全互异三叶项恰由HE10给出−𝔠𝒮。
重复叶槽只有(a,b,c)=(i,i,j)贡献R_ij，另两种摆位将column作为source删除。
其余完整重复槽之和记为𝓔_hub(q)，由一般图RSC2逐项非负。
因此原全部有序槽精确分解为

\[
 K_{h_1h_2}(q)=\sum_{i\ne j}q_i^2q_jR_{ij}
              -\mathfrak c\mathcal S(q)+\mathcal E_{\rm hub}(q),
 \qquad \mathcal E_{\rm hub}(q)\ge0,
\]
\[
 \boxed{K_{h_1h_2}(q)\ge
 \mathfrak c(4E-1)\mathcal S(q)
 +4\mathfrak c(E-1)\mathcal P(q)+\mathcal E_{\rm hub}(q)\ge0.}
 \tag{HE18}
\]

这覆盖全部原枢纽观察率。n=2时𝒮为空和；若J₀>0且两片叶率均正，
𝒫>0，从而HE18仍给出严格正的枢纽非对角下界。
一般n≥2时，J₀>0和至少两片正率叶同样足够。这里严格的是该下界，
不宣称这是K>0的必要条件或完整零点分类。

## 5. 转移任意物理根及支付原完整源

UTH任意core局部根转移直接允许core内含h₁h₂边。
为明确其适用条件，转移不同叶根r,s时先把这两个根的观察率置零，记q′。
删去的原槽均非负：根在source时该随机变量恒零；根仅为column时
Cov(T_kk,T_xk)=Pr(k∈D)E T_xk≥0。故K_kx(q)≥K_kx(q′)。

在余下每槽，source和column均避开待转移根。两个hub保留时根必保留，
固定hub自旋给T_rc=a_r T_h₁c+b_r T_h₂c。
恰留h₁时，原current根保留率为cosh²A_r/(cosh²A_r+sinh²B_r)，
乘tanh A_r恰为a_r；留下的根只是无外场pendant，不改变其余core相关。
不同待转移根的局部保留按原权条件独立。恰留h₂同理给b_r。
两个hub均删时两边都零。新增hub边位于core，以上局部证明无一处改变。

所以对不同叶根，完整原同图矩阵有

\[
 K_{rs}(q')=a_ra_sK_{h_1h_1}(q')
 +(a_rb_s+b_ra_s)K_{h_1h_2}(q')+b_rb_sK_{h_2h_2}(q').
 \tag{HE19}
\]

一个根为hub时以对应单位向量替换；等根条目本就是方差和，非负。
HE18加两个对角方差条目非负，证明所有物理根的HE3。
q′仅用于此证明的删项比较，最终原率、原源和原组件实验未被替换。

CDF原完整源身份为

\[
 F_k E_{Q_k}[M_D^3+3M_D\tau_D+2J_D]
 =6[(GD_q)^3F]_k-4(K(q)w)_k.
 \tag{HE20}
\]

HE3与w≥0使末项非正。由qF≤w和G逐项非负，
GD_qF=G(qF)≤Gw=F，三次迭代给(GD_q)³F≤F；仅除F_k>0便得HE4。
M_D、τ_D≥0，且tr(AB_D²)=ΣA_uv(B_D)_vz(B_D)_zu≥0，故裸上界成立。
这里用逐项非负，未假定删除矩阵B_D为PSD。
全零q时全部费用为零；无F_k>0的通道不形成归一化Q_k。
有限耦合保证全部自旋支持及显示的正分母，未要求统一分母下界。

## 6. 度三根为何需要新的论证

这是一项局部代数边界，不是一般图完整K的反例。
若某根以相同J>0连向三个不同邻点，令u=tanh J，则其固定邻点条件均值为

\[
 \tanh[J(\sigma_1+\sigma_2+\sigma_3)]
 =\frac{u(1+u^2)}{1+3u^2}(\sigma_1+\sigma_2+\sigma_3)
  -\frac{2u^3}{1+3u^2}\sigma_1\sigma_2\sigma_3.
 \tag{HE21}
\]

代入+++与++−即解出两系数，其余指派由置换和自旋翻转得到。
三自旋单项式系数严格负，因而UTH固定非负线性两端口公式不能原样扩大为
只含这三个单自旋的线性公式。此事实不判定完整协方差求和的符号。

还有一个独立的互补图结构区别：度三根的一个邻点删除、另两个保留时，
记两条保留邻边耦合为A,B>0。如果该根保留，积分该根在其余两个邻点间生成有效边

\[
 J_{\rm eff}=\tfrac12\log\frac{\cosh(A+B)}{\cosh(A-B)}>0,
 \qquad \tanh J_{\rm eff}=\tanh A\tanh B.
 \tag{HE22}
\]

这是对2cosh(Aσ₁+Bσ₂)按σ₁σ₂=±1直接分解所得；若该根删除则没有
这项附加边。于是其余core相关一般会依赖根是否保留，度二根的
“无外场pendant仅乘常数”步骤不再直接适用。
HE22不声称两个current保留分支的概率或完整K发生负号；
其尚需支付的是相应core相关的改变及三端口协方差，RSC2并未自动给出该支付。

## 7. 最终边界与形成状态

HE3–4仅对HE1的完整有限图族。HE18保留所有重复槽与全部枢纽率；
单个负槽或完整全互异负扇区均没有被误写成总K反例。
新边必须铁磁J₀≥0；未声称负J₀、叶间边、一般series-parallel图或一般core闭合。
图族取n≥2、A_i,B_i>0；不额外声明零叶边极限或其他小图分类。

一般有限图完整K或Kw符号、裸六界的一般性与最优性、原共同输出正时间
加权退出、moving Hessian与非线性余项仍未支付。原三维临界全实网格、
固定纯幂规范、全部实Schwartz测试、唯一非高斯极限、Schwinger/OS/clustering
和完整共形结论仍 **OPEN**。

Root提出新增铁磁hub边的精确乘积因子以及𝒫正余量；写作者重新手核
完整current边界分支、所有重复/不同槽计数、任意根转移与原完整源链，
并补出度三条件均值和互补有效边这两项精确范围边界。
两人均为本稿数学作者，0独立票；全部前稿票不转为本稿新票。
所有数学为手推，不用数学程序、模拟、枚举、CAS或旧checker；未读AGENTS2。
本稿依赖的UTH71实际接收已完成；来源/冻结将绑定真实前提与本稿实际作者阅读；
没有预记任何未来独审、接收或发表。
