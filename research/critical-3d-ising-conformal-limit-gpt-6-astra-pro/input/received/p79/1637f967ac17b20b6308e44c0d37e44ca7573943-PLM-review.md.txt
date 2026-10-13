# PLM-author-v1：完整非作者、非盲数学审查

Ising **3.3.9**；2026-10-12 UTC。新数学作者：**/root/repeated_sector_bounds**。最终作者冻结后由本 unit root 指定的唯一完整审者：**/root/source_split_review**。

本票审查完整 PLM1–27、所有未编号证明、有限原法则与边界、来源和形成说明、完整 author-freeze。新结果的实际范围是：一个已付 core 加任意有限多个单顶点附着 general pieces，原共同输出 Gram 质量及质量标记的费用只依赖被标记的 pieces；当单块费用统一时，常数不随附着块数增长。它没有提供一般三维 cubic boxes 的这种分解或一般 signed moving tensor 的支付。

## 1. 精确对象、真实指定及完整读取

下列两件均在 /workspace/scratch/8adc72944d9b/，0CR、0NUL、有finalLF：

| 对象 | B / LF | SHA256 | Git blob |
|---|---:|---|---|
| pendant-block-localization-original-gram-mass.md | 23405 / 312 | 82fb978a497e46d7f3b0ced0d0135c7f0e457d01985e19d0e0a50f7d52c35f60 | cdb45568a6c5dd68422686d28fac4b62ace1d351 |
| pendant-block-localization-original-gram-mass-author-freeze.json | 24730 / 435 | 3bff77b1c76af9b10e602ce0dc34a67118795e7ae8650cc21bd320b8e6310fa2 | 6baf43c2d50d344e6a4a76796db90a92cd1d83a3 |

作者最终312/435LF自读及22:49:12.414100 UTC末守卫/正式交付之后，root才作本次指定。本人先完成另一 JVO 的既定整体审票交付，随后于22:54:14.502890 UTC亲核本表全部七项身份，才首次分别单次完整读取PLM main312LF与freeze435LF；两次均无截断。未用进度摘要替代全文。

本人没有参与PLM形成，没有收到或提供其新公式、证明步骤、修补，也未打开其形成稿。本人是旧QTM/QFM/GMR/CGE/DHT/FLE/BCX等作者，并曾完整审查本作者的若干另件稿；PLM作者是旧CGE审者，两者均有其他已记录的旧协作。因此这是**新PLM的非作者、非盲审查**，不声称与所有旧来源或作者完全无关。TG、BGL的peer-unit root/作者别名不等于本unit root或本审者。

JVO审查和BCX实际作者接收均在其各自冻结范围内完成，未为PLM提供新数学；各自新增票数和接收事实不转记到PLM。形成期间未预选本审者；本次只计一张整体PLM票，零新增祖先票。作者freeze中的“尚未指定/尚未审查”保留其真实历史字节。

## 2. 原有限模型、全部源及实际共同输出：PLM1–4

PLM1的正耦合支撑连通，core非空、连通；每个piece的内部与其他内部不交，只经一个core顶点接触外界。该条件保证所有边恰属于core或某一piece，无隐含跨piece边。删零耦合边只删掉恒为零的current边，不删物理顶点；单点图包含在定义中。零场finite coupling使所有partition严格正。

非零非负完整source与正耦合连通性给每个F_k>0。每个原端点相关G_xk>0：沿有限正路径的current权即可见正性。PLM2用完整第一source-current和第二vacuum-current，因根分量跨边current为零，外域确有两个真空partition平方；归一化Z的2^{-|A|}不产生额外体积常数。x=k抵消的只是奇偶源，物理根及其singleton权仍在。

原mixture a_kx=w_xG_xk/F_k非负且总和一。source坐标可以q_x=0，仍保留其a_kx和physical endpoint。观察率给定不改；q_i=0的tensor行列为零，但对应source/physical vertex没有删掉。若全部q为零，raw tensor为零，PLM不形成T0倒数或Pi0。

对每个活跃根q_k>0，原C、D都含k，因此B_C(k,k)=B_D(k,k)=q_k。零场domain comparison给B_C逐项非负及对称，从而g(C,D)≥q_k²>0。完整原响应P_kij=2f_k E_QB_C(i,j)与RP/TG/BGL相符，故T0>0且Pi0归一化。所有i,j,k有序，包括全部正对角和重复标签；不假定B_C为PSD，也不把一次g换为g²。

直接重算原观察密度：条件于原spin，Gaussian平移给exp(z·s-t||s||²/2)，且||s||²=q_Sigma确定。删除信号仍在原输出空间保留纯噪声，只把该条件范数平方改为q_Sigma-M_C。因此
\[
 \frac{p^0_{C,t}}{p_t}=e^{tM_C/2}R_C,\qquad
 E_{P_t}R_C^2R_D^2
 =e^{-t(M_C+M_D)}\int(p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}.
\]
重叠坐标在两个M中各计一次，正确被计两次。两分量共享同一个实际输出，未拆成独立输出、参考Gaussian或重调率的实验。可在I={q>0}写密度；原q=0的纯噪声坐标只作平凡边际化，source与current不随之删去。t=0明确回到R_C=1及原初始Pi0矩，未对退化Gaussian密度作除法。PLM1–4通过。

## 3. 不含标签piece的精确消去：PLM5–8

本次直接全文读了TG main528LF及其完整review369LF、actual author acceptance56LF，并全文读BGL main307LF和canonical complete review101LF。这里使用TG19–27本来就适用于任意局部finite graph的恒等式，而不是把其triangle domination免费扩大到general H。

同侧端点x,k均在G_1时，第一current在H的内部各顶点偶，奇点总数为偶又迫使其局部v偶。因此它在H是真空、在G_1保留原source；第二current两侧都真空。边weight乘积和正确零场partition给独立的**current restrictions**。其标记component C_1、C_H分别服从Q^1_xk、Q^H_vv；这些是component law，不是把current本身称作Q随机变量。

为独立核场因子，设
\[
 \alpha_H(u)=\sqrt{Z_W(u+b)Z_W(u-b)},\qquad
 \alpha_H^0=Z_W(b)=Z_H(0).
\]
精确只求一次共享root spin：
\[
 Z_H(u,\eta)=\alpha_H(u)\cosh(\eta+\lambda_H(u)),\qquad
 Z_{\mathcal G}(h)=\alpha_H(u)Z_1(h_1').
\]
因此h_H^*(v)=-lambda_H恰使H根的均值为零；normalized shared spin没有额外因子二。

若v不在C_1，H在全域和删除外域中都完整存在，同一个alpha_H/alpha_H^0因子与同一个诱导h_1'在分子分母消去，给PLM6第一式。若v在C_1，两个删除外域不交，H外域无root field，故留下的因子准确为R^H_{C_H}(h_H^*)²，给第二式。没有把它换成原H-local field或漏掉外域平方。

第三式仅需旧polarized covariance恒等式：
\[
 E_{Q^H_{vv}}R_{C_H}^H(h_H^*)^2
 =\operatorname{Var}_{h_H^*}(\sigma_v)=1.
\]
此处H可以有任意多环，**不需要H满足D_1或任何increasing-mark domination**。居中方差一只属于这个重复根vacuum通道；不同端点或原global channel没有被归一化为一。

在no-hit支上R不依赖C_H，其原Q^H_vv总和为一；在hit支上任何psi(C∩V_1)=psi(C_1)也不依赖C_H，用刚才的倾斜质量一。于是PLM7对每个实值psi精确成立。有限support使有符号psi也无积分问题。取原零场时lambda_H(0)=0，又得原未倾斜component投影Q^1_xk；没有宣称两个实际输出law互为Gaussian pushforward。

PLM8另有独立零场理由，不能由PLM7的current支持情况直接替代。对任意C，若i或j被删除，两边都零延拓。否则若v存活，给定sigma_v=+1或-1时，把所有存活W-spins整体翻转即可保持每条内部边与边界耦合权，因此其条件spin和与sigma_v无关。该常数从retained correlations的归一化消去。W\C即使不连通也不影响这个flip。若v已被删除，剩余W与retained graph断开，partition直接消去。

因此完整零场G_ij与删除后G_ij都只看保留的V_1和C∩V_1，固定差b_ij也如此。这对所有subset C成立，包含i=j，不只对有正current权的C成立。无多重附着推广，也无非零场moving covariance的局部性。PLM5–8全部通过。

## 4. 只给真实标签所在pieces计费：PLM9–14

旧BGL3由原polarized covariance和DSS Corollary1.3给原未标记倾斜总质量≤1。BGL finite atom proof可直接重建：在正spanning tree的x–k路径放第一current1，其余tree edges放2，第二current为0，得到有正weight的full component；重复端点用空路径。若phi非负递增，其最大值phi(H)使
\[
 E_QR_C^2\phi(C)\le\phi(H)E_QR_C^2
 \le\phi(H)\le Q(H)^{-1}E_Q\phi(C).
\]
所以有限d_b=c(H_b)确可用；这不是general D_1。BGL7的每条tree edge至少b_H、完整denominator至多exp(2 sum J)给其明确上界。单点、边和已付triangle assemblies的cost one及BGL8的乘法gluing保留旧信用。

对S先保留整个core和包含至少一个S标签的内部piece。其余pieces逐个满足PLM7；如果若干piece共用一个attachment，每个lambda_H仅看自己的内部场，因此诱导root fields相加，顺序无关。精确得到PLM11。S中的attachment vertices本来属于core，不应额外收费；不同W_b不交使被选piece数≤|S|。

保留图U(S)可从core按原单顶点拼接逐个添加选中的H_b，故其D-cost≤c_core omega(S)。旧BGL8已经涵盖端点在同侧、跨侧、恰为attachment和重复的全部配置，这一引用无遗漏。诱导field可在原q=0坐标非零，但D-property本身对任意确定有限实场成立；这个代数装置不是额外物理观察。

PLM12的mark为固定非负b_ij(C)乘所有pin indicators。零场ferromagnetic domain comparison使b_ij在C增大时递增，删除指标的零延拓也符合这一方向；indicator非负递增，故整个mark非负递增。每个pin保留自己的occurrence，重复时不删除其原幂展开身份。

将PLM7反复用于未选pieces、用PLM8把kernel换成保留图的固定kernel，再在**这个保留图**对该mark用D_{c_core omega(S)}。其未倾斜右边由原零场component projection准确等于global Q_xk的同一零场mark。这正是PLM13；若右边为零，非负性已给左边为零，不需除mark expectation。

S必须含source endpoint x、physical root k、matrix labels i,j和全部pins；稿中全部包含，包括q_x=0、x=k、i=j和重复pins。最后按**原**a_kx=w_xG_xk/F_k求和得PLM14。保留图随x变而原权不变，未将F_k换为局部F或重新投影source。PLM9–14通过。

## 5. 一次Gram、全有序展开和r+8：PLM15–19

先固定同一个global h。将g=Σ_ij q_iq_j b_ij(C)b_ij(D)展开一次，再将(M_C+M_D)^r按binomial展开。每个M_C^m和M_D^{r-m}分别用有序物理标签展开，连接成r长列表ell。于是每个固定k,i,j,m,ell的C和D平均准确给两个u_k^ij，系数为4f_k²/T0、q_iq_j、binom(r,m)和Π_a q_ell_a。

这独立重建PLM15的全部系数。两个sqrt(q_iq_j)正好给q_iq_j；source-root因子已经包含在f_k²内，未少一个q_k或多加一个source率。每个固定h处Q_k⊗Q_k独立，仅指原初始component平均；外层实际输出没有因而独立。r=0有唯一空列表、空product1、split m=0；所有diagonal/repeated slots及零率零项原样保留。

两边分别代PLM14并展开原x、y源和，得到完整PLM16及17。每项非负，所以逐项上界可相乘；T0从未替换。把两个omega设一，反向完整展开恰回E_Pi0(M_C+M_D)^r。d_b≥1给K_r下界，两个omega各不超过全部pieces的product给PLM18上界。

对每个split m，左边S至多m+4个位置，右边至多r-m+4个位置，因此
\[
 \omega(S_{xk}^{ij}(\ell^-))\,
 \omega(S_{yk}^{ij}(\ell^+))
 \le d_*^{(m+4)+(r-m+4)}=d_*^{r+8}.
\]
同一piece两边都出现时确可能付两次；两个source endpoints分别计，shared root和两matrix labels也在两边各计一次。重复标签或core标签只降低实际费用。没有把r+8称作最优常数，也没有从“标签少”误推每个component只能进入少量pieces。

故PLM19对全部整数r≥0成立。更细的K_r仍保持每个实际标签的不同块费；无需强迫d_b相等。没有piece时d_*=1、omega=1，精确回已付core比较。PLM17的pointwise h界可在原P_t直接积分，右边确定且有限；因此所有有限t成立，不需要小时间、formal series、q_Sigma一致界或另付induced-field输出law。PLM15–19通过。

## 6. 原适配和已付初始常数：PLM20

原图连通且w非零非负，所以F_i>0于每个物理顶点；在原观察集I={q_i>0}上f_i=√q_i F_i严格正。直接计算
\[
 (Af)_i=\sqrt{q_i}\sum_jG_{ij}q_jF_j
 \le\sqrt{q_i}\sum_jG_{ij}w_j=f_i.
\]
对称非负A的加权Schur界因此给rho≤1；例如先对任意向量取绝对值，再用2ab≤a²+b²及f权即可得其二次型≤欧氏范数平方。A本身是原完整spin covariance的加权主子矩阵，故算子范数也受此界控制。这里I上没有遗漏一个source-free但被观察的独立连通块：正连通性和F>0已明确排除了该问题。未假定Σq_i≤1，也未把这个适配转到各个U(S)的另一个source或观察实验。

本人本次全文读DC153LF，并直接读GL235–330LF，核对PLM明确进口的初始矩。GL22保留原初始Gram的E(M_C+M_D)≤2(rho+1)。DC7先给
\[
 E_{\Pi_0}[(M_C+M_D)^2+\tau_C+\tau_D]
 \le6+12\rho+18\rho^2,\qquad \tau_C=\|B_C\|_{\rm HS}^2,
\]
所以去掉非负的两个norm squares才得到主稿所用二阶界。这个步骤不需B_C为PSD。DC/HM所用CJN四阶即k=2的既有符号/场域条件保留原采用范围；本票没有调用未付的全阶CJN符号，也没有为该祖先另投新票。

在PLM19依次代r=0,1,2，E_Pi0 1=1，独立得到c_core²d_*^8、2(rho+1)c_core²d_*^9及(6+12rho+18rho²)c_core²d_*^10。rho≤1给4和36；因d_*≥1，将零阶项也放到d_*^10即可得37。每个系数和幂次与PLM20一致。

这些是原共同输出下的全时有限矩费用，由已证明的pointwise比较支付；不是从几个初始矩直接推出正时间控制。所谓数值常数不意味着执行过数值程序。二阶有界没有被称为二阶本身的端点UI，更高初始矩在PLM19仍是显式输入，未新增线性质量指数结论。PLM20通过。

## 7. 原格点耦合、全正Gaussian率及全实尺度：PLM21–26

### 7.1 实际诱导图和单块成本

spine有5n+1个顶点、5n条边；每个b另加一个中间顶点和六点ladder，共七个新顶点。ladder是P_3×P_2，有七条边；其到spine的两边桥另外贡献二条。因而总数精确为12n+1个顶点、14n条边，连通图cycle rank为14n−(12n+1)+1=2n。

几何检查不只是抽象block图：ladder的最低高度y=2，没有到y=0的额外近邻边；唯一y=1点只连接v_b及其对应ladder角。相邻ladder最靠近的横坐标相差三，故没有额外跨piece边；spine上普通内点度二、附着点至多三；ladder被附着角和中间列点的度也至多三。最后一个ladder超出spine末端两个横坐标不造成额外连接。按题中全部诱导最近邻边取图，分解条件确实成立。

spine由旧TG cost-one边拼接，给c_core=1。每个H_b是六点L和两个cost-one边经单点拼接，旧BGL8因此允许选择d_b=c(L)，不用付整个八点H_b的更粗full-atom成本。两个方格共用一条边，L中没有将它们分开的articulation，故这里没有把它冒充为两块已付square的单点拼接。

对L，|V|=6、ΣJ=7beta_c。BGL7的五条spanning-tree边每条权至少b_beta=min(1,beta_c,beta_c²/2)，denominator最多e^{14beta_c}，正好得PLM23。原beta_c为有限正耦合，故d有限。重复根两vacuum currents的全零配置给正singleton事件，L又非单点，所以Q_vv(L)<1，从而c(L)>1。这个严格性只是旧指定成本的性质；证明并未给任何最优domination常数的下界。PLM21–23通过。

### 7.2 原无限lambda_R的有限图适配

PLM24始终使用原无限齐次临界G_crit和原lambda_R。G_crit(0,0)=1、0≤G_crit≤1及Gaussian可和性给1≤lambda_R<∞，于所有实R>0成立。在Γ_n的每个原顶点，w_R、q_R均严格正，未因远离原点而删观察坐标。

本人额外直接取到并全文读Ising3.3.3的Gaussian-root GM main201LF和完整review114LF，亲核这里实际只用的GM5。它与上一节GL所回引的“initial Gram GM”是两个不同文件，不混淆法则或归属。其确定性卷积结论可以独立重建：齐次zero-field G_crit是正定函数，具有正谱测度；格点Gaussian的Fourier变换为
\[
 \widehat w_R(p)=(\sqrt{2\pi}R)^3
 \sum_{m\in\mathbb Z^3}e^{-R^2|p+2\pi m|^2/2}\ge0 .
\]
因此(G_crit*w_R)(i)是一个正测度的Fourier系数，其绝对值至多零频系数(G_crit*w_R)(0)=lambda_R；又每项非负，故所需上界直接成立。Gaussian的绝对可和性保证相应交换合法。此处没有对有限Γ_n写平移不变或Fourier等式，也不需要临界指数或正幅度。

对任意n和每个i∈Γ_n，有限free-domain comparison逐项给G^{Γ_n}_{ix}≤G_crit(i,x)；先扩大Gaussian加权和到全Z³，再用刚才的上界，得到F^{Γ_n}_{R,i}≤lambda_R。原q_R(i)乘这个式子恰给q_RF≤w_R。所有实R≥1同时满足，而不是仅整数、序列或逐n重选归一化。PLM24–25通过。

这里只采用GM5的确定性齐次卷积 ceiling，没有把同篇的IIC law、Gaussian-root mass、conditioning或无限current passage移植成原Pi0结论。本人没有在本轮重新打开该GM全部上游CT/GW审查链或实际作者接收；已读的旧BGL本来明确进口GM5，本票还给出上述独立确定性重建。这个有限输入不构成新无限volume定理。

### 7.3 三个suprema和界的用途

PLM20对这个家族给d^8、4d^9、36d^10及37d^10。d只依赖固定六点L与原beta_c，故可同时取n≥1、实R≥1、所有有限t≥0的supremum；每项仍用自己原完整Q_k、source mixture、一次g、T0、Pi0与P_t。t=0用原端点约定，t趋无穷只表示每个有限t的同一上界，并未构造无限时间实验。

旧逐块指定成本为d^n，其平方进入粗Gram比较；PLM给不随n增长的指定上界。这个对比没有证明旧费用是必需费用或实际L曾经发散。家族的cycle rank确实无界、每个观察率确实正，但它仍是平面薄spine加单顶点附着blocks，并不exhaust Z³。原cubic boxes没有得到该结构。PLM26通过，原格点参数的含义严格限于这族有限诱导子图。

## 8. 未付的signed moving接口与有限先行比较：PLM27

PLM27准确保留原Pi0中的一次g与核中1/g、同一实际输出的R_C²R_D²、两个完整Delta−2dd^T因子。其展开为Delta_C:Delta_D、两个系数为−2的cross项和系数为+4的pure dd项；这些项没有在末段被删掉，cross项也未被假定非负。初始B的逐项正性没有被错误扩大到moving Delta、H或矩阵PSD。

PLM8只用零场删除核。非零场下，删除某个未选piece的一部分一般改变该piece对attachment的诱导field；moving covariance和mean在retained graph上会随此改变。因此它们不只是retained C的函数，PLM13的固定核证明不能直接作用于PLM27。主稿明确留下 prescribed-time moving-Hessian、一般MC9/signed累计、likelihood monotonicity和原三维幅度等门槛。这是正确的适用边界，不是一个需填入才能使PLM20成立的隐藏假设。PLM27通过。

为审查§6的有限来源对照，本人另全文读CHU156LF；读LSN1–88/232–264，CHD1–75/466–556，TCP1–82/440–492。TCP第一次聚合返回有裁切，已将这两个范围整段再次读取，最终无缺口。CHD/LSN中间证明及这些文件的review/acceptance未在本轮全文读，均不作为PLM证明前提。

这些实际范围支持主稿所作的限定比较：CHU是旧CA定理在一个triangle带多叶子家族的full tensor应用，并明确展示latent树表示不保存原删除；LSN只付某个deleted leaf的actual matrix norm；CHD是原fixed-pair障碍和其原稀有权边界。它们不是这里对任意多general pendant pieces的finite-label Gram展开。TCP的消元假设原被消元点q=0；PLM对每个global确定h作current平均而保持全部原观察，既未采用TCP的物理pushforward，也未免费延长其全正率适用域。

这是对已读有限来源的合同比较，不是全库或全球首创判断。CHU/LSN/CHD的其余证明和祖先不在本次新票内；读取它们的statement不增新票，也不把作者的全文阅读账转成本审者的。

## 9. 逐项真实来源阅读、闭环身份和归属

下表路径均以/workspace/scratch/8adc72944d9b/为根。完整字节/双hash在delivery的input_objects中逐件列明；“本轮”仅指本人实际新增语义读取，metadata guard不等于正文读深。

| 直接来源 | 本轮本人实际语义读取 | 精确使用、闭环与边界 |
|---|---|---|
| postrsm-peer-reference-869846/peerbase-bgl-main.md | 完整307LF | BGL原endpoint current、D_c、full-component atom、quantitative gluing及PLM所引旧moment/convolution scope。 |
| 同目录peerbase-bgl-review.md | 完整101LF，22913B主稿对应的20620B canonical票 | 原完整BGL数学票；不把其中作者/审者的上游读账算给本人。 |
| postccs-bgl-reference-ff3f2b2/peerbase-bgl-actual-author-acceptance.json | 完整186LF | 实际作者接收原101LF票，不是仅root adoption。 |
| 同目录peerbase-bgl-original-review.md / peerbase-bgl-adoption-carrier.json | 前者文字身份比较；后者仅解析实际acceptance指针，非两件新全文语义阅读 | 原票19619B与已全读canonical票只在Markdown link targets不同；去掉目标后的全部文字相同。carrier.actual_author_acceptance与已全读186LF对象逐值相同。 |
| 同目录peerbase-bgl-source-ledger.json | rg定位及499–548/797LF元数据段 | 只定位Gaussian GM原blob，不称全ledger或其ancestor proof已读。 |
| peer_fc47_reference/triangle-block-current-domination.md | 完整528LF：1–180、181–360、361–528 | TG current/field factorization、centered repeated-root identity与cost-one边/triangle基础；不把general identity扩为general D_1。 |
| 同目录review-triangle-block-current-domination.md | 完整369LF | 原指定完整非作者票；其中旧诊断程序仅见历史文字，本人没有打开或运行该程序。 |
| 同目录triangle-block-current-domination-author-acceptance.md | 完整56LF | 原实际作者接收；不增祖先票。 |
| peer_joint_upstream/gram-deletion-covariance-fee.md | 完整153LF | DC7的原初始二阶费用；CJN/HM的旧k=2范围保留，无全阶迁移。 |
| peer_alb_upstream/gram-likelihood-forest-payment.md | 235–330/330LF | 核GL22原初始一阶常数和明确剩余门槛；本人旧完整330LF及其完整review阅读保留历史，不写成本轮全文。 |
| peer_alb_upstream/root-pair-posterior-budget.md | 本轮未再读；本人刚结束JVO阶段完整266LF阅读复用 | 原Q/source/一次Gram/actual输出及moving表示的既有接口；没有第二次计票。 |
| pendant-block-review-source/gaussian-root-mass-in-the-original-current-iic.md | 新直接GitHub取blob并完整201LF | 只采用齐次GM5卷积 ceiling，未采用本篇IIC mass law。 |
| 同目录review-gaussian-root-mass-in-the-original-current-iic.md | 新直接取blob并完整114LF | 直接核GM5的旧票边界；没有声称本轮补读其全部祖先或实际作者接收。 |
| pendant-locality-reference-ff3f2b2/cyclic-hub-original-energy-compatibility.md | 完整156LF | CHU有限范围对照；无新完整非作者票或祖先采用。 |
| 同目录leaf-star-actual-norm-payment.md | 1–88、232–264/264LF | LSN statement与limitation；不采用其未读中间证明。 |
| 同目录cyclic-hub-deletion-obstruction.md | 1–75、466–556/556LF | CHD开头有限原law及末段原Gram稀有权/边界；不称已全文读其theorem或proof。 |
| two-terminal-current-pushforward.md | 1–82、440–492/492LF，裁切范围已全补读 | TCP零原率消元、source投影信用及边界；不是PLM前提。 |

旧BGL主稿为Ising3.3.1的peer_audit_b形成，指定审者是该peer unit的root；当前原canonical票和actual acceptance以固定公开ff3f2b2d59344d9cc18027323e35af73d6f611d8定位。TG是Ising3.3.5的review_sixth_curvature作者及其原author-side guidance，旧指定审者review_source_defect；所用公开定位为2b41e03e68e59ff8cfcd3abe461045b5f7b04ddc。本人全读这两条直接闭环，但不把自己变成其新作者或第二审者。

BGL主稿SHA256为ea5c633ec0df7a03d10d1a2bddff76c182542aa49c7727650ba63447a97d87a5，canonical票为c3267c52ae993329b21d9805bc458283835f72d7538d0f1ec416069c689408f6，actual acceptance为e72c21bda964f6f974552e536a363e8fc2b5487b8c4dcaf47d65f1da0f66a528。原票Git2988e56261d9842e10a9587e3feca802dc429f87，canonical票Gitcc62f51418989ef9d03606a8a8bbfae7fd684719，actual acceptance Git56b6538b34e83aedb082cef674f9922055866003；路径改变不增加数学票数。

TG主稿Git c78de06b3c39c4261075b62ac9912fb92f8b5626、review a70062c8a71ffdd5423cc40f41e757cea98fe0d1、actual acceptance d524dab52a41c6dd1f224439e7ca64d0388da799。它们的完整直接阅读不等于TG所引RP/DC/AC及更早paper全部被本次重审；其中与PLM无关的AC高阶范围未作新采用。

Gaussian-root GM两个直接blob是6f15078051f2ec33aea6da8f1c5ada7d7790233f与ceb78ce7dd4c5d6444e8fcf3f187f56ae5095edb，固定源定位76ceb465a295f60f4cd03e9441ae3df6f8499cb2、Ising3.3.3 work。原作者transport_review、原审者new_unit_intake。其与原initial-Gram GM的名称相似不构成两个law之间的转移。

唯一新直接primary-paper读取是[Ding–Song–Sun, A new correlation inequality for Ising models with external fields, official arXiv v3](https://arxiv.org/html/2107.09243v3)：实际返回并读L0–161/369，工作范围为finite setup L48–52、Theorem1.1 L61–66、Corollary1.3 L72–78及L69–81的限制。它给本票所用的有限任意实场pair covariance上界；Theorem1.1完整证明没有在本轮重读或重证。没有将低阶pair结论提升为current-support FKG、higher-cumulant符号或matrix PSD。该primary定位与已有TG/BGL引用相符。

ALB等更早完整原law链沿本人已完成的历史读取使用；本轮未重复全读或扩张其界限。FC/FCM只保留已存在的导航或历史关系；它们的forming稿、scripts、未交付票均未打开。本次没有全库扫描，也没有把他人read ledger或source-adoption签名复制成本人阅读事实。

## 10. 完整覆盖、结论和冻结交付约定

| 原编号 | 独立审查的关键内容 | 结论 |
|---|---|---|
| PLM1 | 原连通正支撑、core/piece边界及全部顶点 | PASS |
| PLM2 | 完整source-plus-vacuum endpoint component及外域平方 | PASS |
| PLM3 | 原source mixture、固定矩阵、一次g及full T0/Pi0 | PASS |
| PLM4 | 原共同actual输出、M^r与density power -3 | PASS |
| PLM5 | 单点拆分的完整parity/current law | PASS |
| PLM6 | 两个hit支的精确R²、居中repeated-root总质量一 | PASS |
| PLM7 | 不含labels的任意piece精确标记平均消去 | PASS |
| PLM8 | 任意删除集合的固定零场kernel局部性 | PASS |
| PLM9 | 旧D_c及general finite atom成本 | PASS |
| PLM10 | 真实labels选piece和omega定义 | PASS |
| PLM11 | 多piece消去、诱导fields和原component投影 | PASS |
| PLM12 | b_ij乘全部pin indicators的原marked mean | PASS |
| PLM13 | 源端点逐项finite-label比较 | PASS |
| PLM14 | 原a_kx混合，未换source或F_k | PASS |
| PLM15 | 一次Gram和全有序r-pin精确展开 | PASS |
| PLM16 | 原T0下带两源权的显式K_r | PASS |
| PLM17 | pointwise与同一actual输出两级比较 | PASS |
| PLM18 | K_r和原初始矩的准确夹界 | PASS |
| PLM19 | 两边labels的r+8成本计数，所有r≥0 | PASS |
| PLM20 | 原适配full rho及旧一二矩常数4、36、37 | PASS |
| PLM21 | 实际spine顶点及连接 | PASS |
| PLM22 | 诱导ladder pieces、无额外边、度与cycle数 | PASS |
| PLM23 | fixed finite ladder成本、严格大于一和明确上界 | PASS |
| PLM24 | 原全正Gaussian source/rate和原无限lambda_R | PASS |
| PLM25 | finite-domain加齐次GM5，所有实R适配 | PASS |
| PLM26 | 原actual budget的uniform n,R,finite-time结论 | PASS |
| PLM27 | 原signed moving核准确保留及未付边界 | PASS |

**最终数学判定：PASS。** 全部PLM1–27、所有未编号证明、有限端点、真实原law、源归属和完整freeze均在这一张整体票内。**0必改、0blocker、0候选patch。** 本票没有通过补写候选缺失的假设或偷偷修改原文来取得结论；上述推演是独立重建已经冻结的论证。没有发现要求作者形成新版本的实质漏洞，也没有拆票、祖先增票或给本票之外未冻成果签票。

作者freeze的17件直接input及其两条既有preservation baselines已行政展开核查；含main/free共51个作者绑定唯一路径。将本人已直接读取的GM两件和DC/GL/RP路径纳入本票保护后，2026-10-12T23:02:43.457025 UTC的当前审查baseline共56路径、66描述符、0mismatch；其中RP为本人刚结束的JVO阶段阅读复用，并非本轮重读。guard只是保护，不把56件全算为新正文读取。最终review/delivery完成后还须逐件与该baseline核对；末守卫的准确时间、数量及两件最终身份以正式handoff报告为准。

本票最后定稿须由本人全文自读；delivery须绑定其精确SHA256/Git blob并由本人全文自读，然后才进行末守卫和正式交付。在该交付以前不以中间文件作最终票。实际数学作者的后继完整阅读和单独接收仍须由其本人发生；本票不写其未来acceptance，也不预签root采用。

全过程只做解析数学、所述只读文本/primary retrieval、新scratch审票与行政身份操作；Python仅uv run --no-project python用于文字/JSON/hash。没有数学程序、CAS、enumeration、simulation或旧checker执行；没有读AGENTS2正文，未写旧冻结件、canonical/staging、peer/shared或remote。PLM只关闭它所明列的finite pendant-class质量费用，原完整三维critical non-Gaussian conformal scaling-limit目标仍**OPEN**。
