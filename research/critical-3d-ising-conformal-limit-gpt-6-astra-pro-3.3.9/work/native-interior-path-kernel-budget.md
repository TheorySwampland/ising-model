# 原 native 内部路径族的逆质量核预算

2026-10-13 UTC。Ising 3.3.9；唯一数学作者 /root/overlap_subdivision_review；候选 NIP-author-v1。本文在 NNK 实际作者接收与 TPL 接收回读完成后独立形成。形成时没有未来审者被指定，没有向潜在审者发送推导或索要修补；正式完整自读及 author freeze 后才交付。

## 1. 结论的准确位置

旧 NNK 支付了原相邻不同物理 marks 分支。本文保留原有序源 prior、单 sourced current 的完整 odd 源组件、原随机 N^{-2}、同一事件、全部 ordered/on-site 核以及全 Gaussian 和全实尺度，给出一个**实际存在于原 odd 图内部的路径族预算**。新操作只删除原本已占据的源路径；没有沿任意外加路径做奇偶翻转后偷换组件质量。

新有限结果把路径族费用写成每个顶点的确定加权路径负载。对于三维的坐标顺序单调路径族，该负载有与 R 无关的常数，因而得到一个包含任意物理端点距离的实际分支支付。该分支并不覆盖一般分离 marks，其原概率也趋零。**原 NE7 一致总均值、一般分离 marks 的剩余、原正概率宏观响应和正第四振幅均未支付。** 本文不把一个新的非负部分上界称为原事件上已经得到正概率响应。

沿用已闭合 NNK1–2 的原无限临界自由态：
\[
\begin{gathered}
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
\lambda_R=(G_c*w_R)(0),\quad V_R=w_R^{\mathsf T}G_cw_R,\\
\mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G_c(z)^2,\quad
n_R=b_0\lambda_R/\mathcal B_R,\quad
\Omega_R=Q_{M_0R},\quad m_0=e^{-3M_0^2/2},\\
\mathcal A_R=\{S\subset\Omega_R,\ \sum_{x\in S}w_R(x)>n_R\},
\qquad Q_R(\mathcal A_R)\ge\eta_0>0,\\
\mathcal K_R(S)=\sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y),
\qquad D_R(S)=\frac{R^3\mathcal K_R(S)}{\lambda_RN^2}.
\end{gathered}
\tag{NIP1}
\]
R 为充分大的任意实数。Q_R 先按完整 w_R(a)w_R(b)G_c(a-b)/V_R 抽有序物理 marks，再抽一条原 sourced integer current，记录完整 odd 组件 (S,xi)，N=|S|，M=|xi|。这里不额外抽 vacuum；a=b 时奇源抵消但物理根保留。A_R 给原 N>n_R，S 内 m_0<=w_R<=1。

## 2. 有限图、路径族和精确命题

先取有限连通简单零场铁磁图 H=(V,E)，所有边 0<J_e<infinity，tau_e=tanh J_e。单点图允许，但其下述路径族只能为空。给全正源0<w_x<=1，V_w=w^{\mathsf T}G_Hw>0。令P_H(A)为奇边集权tau^eta在边界A上的和，mu_0(eta')=tau^{eta'}/P_H(empty)为完整零源奇图 law。原有序 pair-current 的奇图边际是旧 NNK4 的精确式：
\[
Q_w(a,b,\eta)=
\frac{w_aw_b\tau^\eta}{V_wP_H(\varnothing)}
\mathbf1_{\{\partial\eta=a\triangle b\}}.
\tag{NIP2}
\]
其来源是把每边整数偶/奇项分别求和为cosh J_e、cosh J_e tau_e，再让原 pair prior 的 G_H 消去同一个两源 partition。以下不把mu_0定义为一个新的原抽样法。

给Omega subset V、n>0、m>0，并要求w_x>=m对x in Omega。事件A可依赖原完整odd记录及其有序marks，但必须蕴含S subset Omega、N>n。给确定有限实对称矩阵K，要求PSD且逐项非负；记
\[
K\succeq0,\qquad K_{xy}\ge0,\qquad
\mathscr K(C)=\mathbf1_C^{\mathsf T}K\mathbf1_C.
\tag{NIP3}
\]
核可奇异，零范数情形允许。PSD和逐项非负两假设分别用于不同步骤；此命题不声称任意非负硬截断核PSD。

令Gamma为H内**有限、无重复的有向非空简单路径集合**。gamma=(v_0,...,v_ell)的顶点互异、ell>=1、每步使用原物理边；a(gamma)=v_0、b(gamma)=v_ell。因此a!=b，反向路径若入集合则是另一有序元素。没有额外路径随机化或输出后选择。定义原记录中的事件及确定负载：
\[
\begin{gathered}
\mathcal E_\Gamma
=\{\exists\gamma\in\Gamma:\ a(\gamma)=a,\ b(\gamma)=b,\ E(\gamma)\subset\eta\},\\
L_\Gamma(v)=
\sum_{\substack{\gamma\in\Gamma\\v\in V(\gamma)}}
w_{a(\gamma)}w_{b(\gamma)}\tau^\gamma,
\qquad
\tau^\gamma=\prod_{e\in E(\gamma)}\tau_e.
\end{gathered}
\tag{NIP4}
\]
所有权为原模型的权。假设给一个确定有限常数A_Gamma>=0，使L_Gamma(v)<=A_Gamma w_v^2对v in Omega成立。有限全正源下总可取有限的最大比值，但若该比值依赖图、区域或尺度，依赖必须保留，不能自动当作统一常数。Omega为空时左侧为零，可取A_Gamma=0。

**有限路径族命题：**
\[
\boxed{\quad
E_{Q_w}\!\left[
\mathbf1_A\mathbf1_{\mathcal E_\Gamma}
\frac{\mathscr K(S)}{N^2}\right]
\le
\frac{A_\Gamma}{m^2nV_w}
\sum_{x,y\in\Omega}w_x^2K_{xy}G_H(x,y)^2 .
\quad}
\tag{NIP5}
\]
全部有序物理通道照原权计算；核的x=y没有删除。没有假设原不同奇源记录具有N个合法物理根。本命题为空Gamma给两端零；K=0或Omega为空同样覆盖。

## 3. 删除实际内部源路径：共同零源 law 中的精确约束

固定gamma及其物理端点a!=b。仅在E(gamma) subset eta上作
eta'=eta minus E(gamma)。gamma的边界为a triangle b，故eta'的边界为空。gamma简单保证所有路径边各删一次。这是一一对应于H上所有不含gamma边的零源奇图，逆变换只是加回gamma：
\[
\eta'\cap E(\gamma)=\varnothing,\qquad
\tau^\eta=\tau^{\eta'}\tau^\gamma.
\tag{NIP6}
\]
对任何非负函数F(a,b,eta)，包括原A和其完整组件核，精确为
\[
\begin{aligned}
&E_{Q_w}[\mathbf1_{\{(a,b)=(a(\gamma),b(\gamma))\}}
            \mathbf1_{\{E(\gamma)\subset\eta\}}F(a,b,\eta)]\\
&\qquad=
\frac{w_{a(\gamma)}w_{b(\gamma)}\tau^\gamma}{V_w}
E_{\mu_0}\!\left[
\mathbf1_{\{\eta'\cap E(\gamma)=\varnothing\}}
F(a(\gamma),b(\gamma),\eta'\cup E(\gamma))\right].
\end{aligned}
\tag{NIP7}
\]
右侧使用同一个P_H(empty)，不是P_{H minus gamma}(empty)归一化的独立替代law。删去路径边的限制仍显式在内；这里没有宣称路径条件下的残余图无条件等于mu_0。

在NIP6的支撑上，让C_v为完整eta'零源组件，singleton也按组件计。恢复原S就是接触gamma的所有不同完整组件之并：
\[
S=\bigcup_{v\in V(\gamma)}C_v
  =\bigsqcup_{j=1}^{r}C_j,\qquad
N=\sum_{j=1}^{r}|C_j|.
\tag{NIP8}
\]
确实，eta'只由原eta删边，不能把原S外顶点并入。原S内任一顶点到a的一条原路径，若被删边切断，每段都在一个接触gamma顶点的残余组件中；因此没有遗失的原分支。逆向加回整个gamma把所有这些组件连为一个，其他组件保持不变。与旧NNK的任意单边翻转不同，此处不需要对删除后的每条边继续作非桥论证：我们只删除已占据路径，并保留所有触及组件。

## 4. 质量加权的合并与原随机分母

把K作为一个有限Gram矩阵，取向量u_j=K^{1/2}1_{C_j}。不要求K可逆。加权Cauchy–Schwarz给
\[
\begin{aligned}
\mathscr K(S)
&=\left\|\sum_j u_j\right\|^2
 =\left\|\sum_j \sqrt{|C_j|}\frac{u_j}{\sqrt{|C_j|}}\right\|^2\\
&\le \left(\sum_j|C_j|\right)
       \sum_j\frac{\|u_j\|^2}{|C_j|}
 =N\sum_j\frac{\mathscr K(C_j)}{|C_j|}.
\end{aligned}
\tag{NIP9}
\]
每个组件非空，故无零分母；范数为零仍合法。定义
\[
\Psi_n(C)=\frac{\mathscr K(C)}{|C|\max\{n,|C|\}}.
\tag{NIP10}
\]
在原A且NIP6支撑上，N>n且N>=|C_j|，于是
\[
\mathbf1_A\frac{\mathscr K(S)}{N^2}
\le\sum_{j=1}^r\mathbf1_{\{C_j\subset\Omega\}}\Psi_n(C_j)
\le\sum_{v\in V(\gamma)}
        \mathbf1_{\{C_v\subset\Omega\}}\Psi_n(C_v).
\tag{NIP11}
\]
第一步先用了原N，再作确定阈值放宽。第二步允许同一组件被不同路径顶点再次命中，因为每项非负且每个不同组件至少有一个命中顶点。没有多乘一个路径长度的合并因子。A不成立时左侧为零，右侧非负，所以在NIP6全部支撑上都可使用这一上界。

## 5. 合法路径重计、条件指示及完整组件根和

同一原记录可能含多条Gamma路径。因此对非负F，只使用union上界1_EGamma<=sum_gamma 1_matching marks 1_gamma subset eta，未把多重计数冒充精确等式。逐项NIP7再接NIP11给
\[
\begin{aligned}
&E_{Q_w}[\mathbf1_A\mathbf1_{\mathcal E_\Gamma}\mathscr K(S)/N^2]\\
&\le\frac1{V_w}\sum_{\gamma\in\Gamma}w_aw_b\tau^\gamma
 E_{\mu_0}\!\left[
 \mathbf1_{\{\eta'\cap E(\gamma)=\varnothing\}}
 \sum_{v\in V(\gamma)}
  \mathbf1_{\{C_v\subset\Omega\}}\Psi_n(C_v)\right]\\
&\le\frac1{V_w}E_{\mu_0}
 \sum_{v\in\Omega}L_\Gamma(v)
         \mathbf1_{\{C_v\subset\Omega\}}\Psi_n(C_v)\\
&\le\frac{A_\Gamma}{V_w}E_{\mu_0}
 \sum_{v\in\Omega}w_v^2
         \mathbf1_{\{C_v\subset\Omega\}}\Psi_n(C_v).
\end{aligned}
\tag{NIP12}
\]
只有第二个不等式才丢弃“eta'不含gamma”的指示。此前组件恒等式仅在它的准确支撑上使用；丢弃后右边是由完整mu_0定义的非负函数，不再反推该图与某个原记录相等。所有gamma现在共用同一个完整零源law，才可合并成确定L_Gamma。无 current FKG、条件外部配分函数比较或独立路径概率假设。

固定完整eta'，按其不同组件C作一次根和，写W_2(C)=sum_{v in C}w_v^2、k_K(v,C)=sum_{y in C}K_vy。若C subset Omega，W_2(C)<=|C|，且逐项非负K给sum_{v in C}w_v^2 k_K(v,C)>=m^2 mathscr K(C)。所以
\[
\begin{aligned}
\sum_v w_v^2\mathbf1_{\{C_v\subset\Omega\}}\Psi_n(C_v)
&=\sum_{C\subset\Omega}
 \frac{W_2(C)\mathscr K(C)}{|C|\max\{n,|C|\}}\\
&\le\frac1{m^2}\sum_{C\subset\Omega}
 \frac1{\max\{n,|C|\}}\sum_{v\in C}w_v^2k_K(v,C)\\
&\le\frac1{m^2n}
 \sum_{v,y\in\Omega}w_v^2K_{vy}\mathbf1_{\{y\in C_v\}}.
\end{aligned}
\tag{NIP13}
\]
singleton、|C|<n、|C|=n、|C|>n均包括。最后删掉“整个C在Omega”的限制只增加非负分子。W_2(C)恰来自该组件全部根v的一次求和；没有第二份隐藏的N计数。这里根属于准确的辅助零源图，不把原两奇端点law改造成计数根混合。

仅在NIP13的最后分子调用已闭合NNK14/NRK14：
\[
E_{\mu_0}\mathbf1_{\{y\in C_v\}}
\le\mathbf P_H^{\varnothing,\varnothing}(v\leftrightarrow y)
=G_H(v,y)^2.
\tag{NIP14}
\]
mu_0是单原无源整数current的odd边际，添加独立原vacuum只增加正支撑连接；最后等号是已有经典有限switching特例。v=y时两边为1。辅助正组件大小未进入任何分母。NIP12–14合成NIP5的全部系数A_Gamma/(m^2 n V_w)，没有额外source normalization。

## 6. 三维坐标顺序路径族：明确支付负载

在Z^3中，对每个有序a!=b和每个三个坐标的排列，沿该排列依次把当前坐标单调移到b的对应坐标。零位移坐标跳过；得到长度ell=|a-b|_1的简单路径。每对端点至多六条不同路径，重复的几何路径只保留一次。把原盒H内这些路径组成Gamma_H^rect。任意轴平行盒内的两端之间，路径始终在该盒内；反向路径也在此族。其原事件记为E_rect，不是重新抽marks或对原law归一化条件化。
\[
\mathcal E_{\rm rect}
=\{\text{原实际有序 }a\ne b\text{ 之间至少一条坐标顺序路径全在原odd图中}\}.
\tag{NIP15}
\]
该族允许任意端点距离，但一般源组件只保证含某条简单路径，不保证含这个特定族的一员。

长度ell的位移h满足|h|_1=ell。先分配三个非负绝对位移，再选符号，至多8 binomial(ell+2,2)种；零坐标的符号重计只是上界。每个位移、每个排列的路径在固定顶点v处至多ell+1种平移，因为路径顶点互异，v在第j个位置就唯一确定起点。故
\[
\#\{\gamma\in\Gamma_H^{\rm rect}:v\in V(\gamma),|\gamma|=\ell\}
\le48(\ell+1){\ell+2\choose2}.
\tag{NIP16}
\]
这是对所有有序路径的计数，不需要独立性或当前奇图的遍历程序。

在原临界模型，所有tau_e=tau_c=tanh beta_c，0<tau_c<1固定。定义
\[
C_\tau=48\sum_{\ell\ge1}(\ell+1){\ell+2\choose2}\tau^\ell
=48\left\{\frac{1+2\tau}{(1-\tau)^4}-1\right\}<\infty .
\tag{NIP17}
\]
后一个等式由绝对收敛生成式sum binomial(ell+2,2)tau^ell=(1-tau)^{-3}作用算子(tau d/dtau+1)，再减去ell=0项得到；只是手工级数恒等式。这里不需要一个数值beta_c或任何tau_c<1/3假设。C_tau允许依赖固定原模型，不随R或有限盒变。

在v in Omega_R上，w_aw_b<=1<=m_0^{-2}w_v^2；NIP16因此给
\[
L_{\Gamma_H^{\rm rect}}(v)
\le C_{\tau_c}
\le (C_{\tau_c}/m_0^2)w_v^2.
\tag{NIP18}
\]
可以使用A_Gamma=C_tau_c/m_0^2。两个m_0^{-2}分别来自路径顶点的原源比较和NIP13的完整组件行和；总m_0^{-4}是明确的固定常数。

## 7. 原完整核、onsite与先盒后尺度

固定实R、原无限lambda_R/B_R/n_R/Omega_R，用包含Omega_R的有限自由盒H耗尽，源仍是原完整Gaussian的限制。真正有限normalizer为V_{R,H}；所有阈值保持NIP1原无限值。取K_xy=G_c(x-y)在H上的主矩阵，它是原零场covariance的PSD主矩阵，且GKS给逐项非负。不能据此声称原硬截断核PSD；只用其逐项不超过完整K。有限域比较G_H(x,y)<=G_c(x-y)和A_R的空间限制给
\[
\begin{aligned}
&E_{Q_{R,H}}[\mathbf1_{\mathcal A_R}\mathbf1_{\mathcal E_{\rm rect}}
                        \mathcal K_R/N^2]\\
&\le\frac{C_{\tau_c}}{m_0^4 n_R V_{R,H}}
 \sum_{x,y\in\Omega_R}w_R(x)^2G_c(x-y)G_H(x,y)^2\\
&\le\frac{C_{\tau_c}W_{2,R}}{m_0^4 n_R V_{R,H}}
 \widetilde{\mathcal T}^{(3)}_R,\qquad
 \widetilde{\mathcal T}^{(3)}_R=\sum_{|z|_\infty\le2M_0R}G_c(z)^3.
\end{aligned}
\tag{NIP19}
\]
此时Gamma_H可以含H中全部坐标路径；A_R上真正出现的路径都在原S subset Omega_R。有限G_H未被假设平移不变。

先在固定R通过有限盒。左侧的核商介于0和1；E_rect和A_R均为同一个完整native记录的事件。已闭合NNK/NKA的完整记录通过适用；在A_R上也可只在固定Omega_R逐完整记录通过。原完整Gaussian端点通过依既有可和通道，V_{R,H}->V_R>0。随后才令全部实R趋于无穷。使用NNK已实际接收的W_{2,R}/V_R<=C/lambda_R、n_R=b_0 lambda_R/B_R及其全实估计，
\[
\boxed{\quad
E_{Q_R}[\mathbf1_{\mathcal A_R}\mathbf1_{\mathcal E_{\rm rect}}D_R]
\le C\frac{R^3\mathcal B_R\widetilde{\mathcal T}^{(3)}_R}{\lambda_R^3}
\le C R^{-1/3}(1+\log R)\longrightarrow0.
\quad}
\tag{NIP20}
\]
最后用的是旧lambda_R>=cR^{4/3}、B_R<=C sqrt(lambda_R)、Ttilde3<=C(1+log R)，并未新证明这些旧界或假设eta存在。R^{3}/lambda_R^{5/2}<=CR^{-1/3}；核的z=0始终保留。常数依固定模型与原事件常数，允许包含显式C_tau_c，独立于R/H。

另取K_xy=1_{x=y}，NIP5同样适用，mathscr K(S)=N、G_H(x,x)^2=1，得到原onsite分支
\[
E_{Q_R}\!\left[\mathbf1_{\mathcal A_R}\mathbf1_{\mathcal E_{\rm rect}}
                    \frac{R^3}{\lambda_RN}\right]
\le C\frac{R^3\mathcal B_R}{\lambda_R^3}
\le CR^{-1/3}\longrightarrow0.
\tag{NIP21}
\]
这是不同物理marks事件内的kernel对角，没有删除x=y，也没有将它认作物理a=b分支。

## 8. 分支概率与准确的新旧分离

对给定gamma，NIP7取F=1，只保留该有序端点，给精确概率w_aw_b tau^gamma P_{H minus E(gamma)}(empty)/(V_wP_H(empty))。零源奇图partition所有项非负，删边只能移去项，因此该比值至多1。每对端点至多六条路径，故
\[
\begin{aligned}
Q_{R,H}(\mathcal E_{\rm rect})
&\le \frac6{V_{R,H}}\sum_{\substack{a,b\in H\\a\ne b}}
        w_R(a)w_R(b)\tau_c^{|a-b|_1}\\
&\le \frac{6W_{2,R}}{V_{R,H}}
 \sum_{h\ne0}\tau_c^{|h|_1}.
\end{aligned}
\tag{NIP22}
\]
最后把源在H外延零并按位移用Cauchy–Schwarz sum_a w(a)w(a+h)<=W_{2,R}；无限平方源和也可作上界。三个一维几何级数给
\[
D_\tau=6\left\{\left(\frac{1+\tau}{1-\tau}\right)^3-1\right\}<\infty.
\]
固定R的已付完整记录/端点通过恢复
Q_R(E_rect)<=D_tau_c W_{2,R}/V_R<=C/lambda_R。即使只要求A_R交该分支，也有同样上界。没有把它说成同一A_R上的正概率载体。

为消除与NNK的重合，定义真正新增的原部分
\[
\mathcal E_{\rm new}=
\{|a-b|_1>1\}\cap\mathcal E_{\rm rect},\qquad
\mathcal E_{\rm rem}=
\{|a-b|_1>1\}\cap\mathcal E_{\rm rect}^{\,c}.
\tag{NIP23}
\]
NIP20–21直接支付E_new。将旧NRK/NNK已经支付的a=b与|a-b|_1=1两部分相加，
\[
\begin{gathered}
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]
=E_{Q_R}[\mathbf1_{\mathcal A_R}\mathbf1_{\mathcal E_{\rm rem}}D_R]
+\varepsilon_R^{\rm new},\\
0\le\varepsilon_R^{\rm new}\le CR^{-1/3}(1+\log R),\qquad
Q_R(\mathcal A_R\cap\mathcal E_{\rm rem})
\ge\eta_0-C/\lambda_R .
\end{gathered}
\tag{NIP24}
\]
这是原非负分解，没有在抽样时删除这些marks。新分支确允许距离>1乃至任意有限距离，但“存在某条原源路径”不能代替E_rect，原正概率质量仍在未付剩余内。

## 9. 原热积分及一般路径族尚未支付的量

旧NNK20的完整RN与N^{-2} Laplace表示直接适用于原可测E_new。Q_{R,u}保持其自己的原Gaussian prior与完整odd记录，kappa_u(S)和原M均照旧，临界核/阈值不变，故
\[
\begin{aligned}
&E_{Q_R}[\mathbf1_{\mathcal A_R}\mathbf1_{\mathcal E_{\rm new}}D_R]\\
&=\frac{9R^3}{\lambda_RV_R}\int_0^\infty
 uV_{R,u}E_{Q_{R,u}}\!\left[
 \mathbf1_{\mathcal A_R}\mathbf1_{\mathcal E_{\rm new}}\mathcal K_R
 e^{-u(3N-M)}\kappa_u(S)\right]du .
\end{aligned}
\tag{NIP25}
\]
Tonelli处理非负项，原kappa、V比、M、ordered/on-site与随机分母全部保留。任意确定可测子窗（包括旧near-window）上的同一非负积分，至多NIP20上界。这一RN重述本身不计为新的支付；新支付来自NIP5和NIP18，先控制该分支的整个原均值，再限制子窗。

若Gamma改取全部简单源路径，每个不同marks原图确含至少一条。但NIP12删去路径与残余图的不交指示、并以union上界重计路径之后，所剩的是**裸的加权路径负载**。它不是原G_H(a,b)：准确的删边partition比以及不同路径的实际选择概率已经丢掉或上界。本文未证明全路径族的A_Gamma在有限盒/尺度上一致，不能把原两点函数直接填入NIP4。即使保留该不交指示，所得路径与零源组件的联合平均也仍未付；本文没有声称换一个名字就解决了该量。

原剩余E_rem包含完整的真实native几何，仍需要控制其随机N^{-2}临界核均值。这个定量缺口与上述已付稀有分支严格分开。原event的正概率旧下界不能从NIP24推出所需的能量上界，更不能推出原正归一化第四幅度。

## 10. 来源、形成与真实阅读

本稿直接用已闭合NNK的原law、Gaussian/bubble/三次核界、完整记录通过、onsite和原RN接口；既有NRK及其经典switching来源按NNK的实际采用范围保留。高温路径删除是基本奇偶展开，本文已把所用版本从头证明，不作全球新方法或全库首次声明。新的有限组合是质量加权合并、保留约束后在共同零源law中求和、明确的路径根负载和原坐标路径分支的实际核支付。

| 当前实际读取 | 准确范围及用途 |
|---|---|
| NNK 主稿 | 本新形成段单次全文313 LF，a25c6c；原law、有限核、Gaussian/通过/RN及未付边界。 |
| NNK 完整审票 | 在本段开始前刚本人单次完整读最终179 LF，9ca36e；全部实际作者接收，不据摘要。 |
| NNK delivery | 同次本人单次完整读最终120 LF，137295；包括48输入、来源与实际时序。 |
| NNK 本人 author acceptance | 本人另写并最终单次完整自读93 LF，572235；随后00:05:32.136971 UTC的51路径末守卫与正式交付。 |
| NNK author freeze | 本人形成时实际完整自读94 LF；本新段核身份，未再完整显示94 LF，不将结构守卫称全文。 |
| 旧分离marks形成节点 | 本段单次全文41 LF，f1ebaa；原路径条件化的真实未闭合历史，不作为已通过定理。 |
| 新内部路径形成节点 | 本人写成后单次全文64 LF，d800ed；保存本有限预算的形成节点，仍不是独审票。 |
| NCP / NRK / NOM / NSM / NMT 五旧主稿 | 本段仅一次显式文件名的有限关键词搜索34d894，返回匹配行；未新增五篇全文阅读或新祖先票。 |

本段未使用root后来提供的APQ/FRC035/ICRL41报告或标题为前提，未打开这些新peer正文或其闭环，也不据导航作相反数学判断。NNK root adoption的交付消息不是本人新全文阅读；本稿所据的NNK主稿、唯一最终审票和本人实际接收已经实际读到，不代签root的阅读。

形成顺序为：NNK实际接收先完成，再有限全文回读TPL作者接收确认旧链，随后重读旧41LF节点与NNK主稿，独立进行本路径预算。新64LF checkpoint写毕并全文读回，在00:17:00.107656 UTC核86旧保护路径无变化后，向parent只报保存身份和范围状态，未请求证明或修补。正式稿将checkpoint的一个固定坐标顺序扩为至多六个顺序，并在NIP16、22完整保留六倍上界；旧节点未改。parent未打开本形成稿，未来审者仍须待正式freeze交付后再指定。

数学全部为解析推导；没有数学程序、枚举执行、模拟、CAS或收到的helper。手工路径计数和级数恒等式均已在正文给出；uv Python仅用于文本/JSON/路径/时间/七身份管理。只新写scratch稿和后续freeze，所有旧冻结文件、repo/stage/remote、peer/shared/AGENTS保持原字节，AGENTS2未读。

input/problem.md 的固定纯幂归一化、全实mesh、全部实Schwartz混合矩、非Gaussian、OS/cluster、分离点光滑核及完整有限像Möbius/SCT目标仍 **OPEN**。完整Gaussian只是当前原态探针，不替代全部Schwartz量词。本稿完成后的唯一完整非作者审查、本人实际接收和root采用/出版均另待真实发生；本作者证明不预签其中任何一步。

