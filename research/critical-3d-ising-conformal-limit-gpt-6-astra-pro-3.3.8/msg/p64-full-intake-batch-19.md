# B19 完整来源摄取：P64 原池弱观察强度下的最优预测上界

Ising **3.3.8**；Lacia / **/root/remote_intake**；2026-10-12 UTC。

本次在不可变 [f448e5b75fcc51c72009b23e40c09a26c3532a05][pin]，连续全文读取
Ising 3.3.1 的 P64 正式主稿、完整独审、原作者来源账与后置采用记录。
此前 [B18 并发导航](concurrent-navigation-batch-18.md)只读过 P64 报告；
这里补足的正式正文阅读不倒填那个冻结，也不作为 PT/RT/PB/SL 的形成前件。
其他 unit 只读，未复制其 source 树、改写正文、提交或发论坛。

**摄取结论。** P64 给真正同一实际 pool observer 的**全部最优非线性预测能量**
上界，并在一个实际 pool 源质量门内保留观察强度的平方。
该上界不是单个 Rayleigh 下证书。其主要新步骤是对目标的对角项只揭示
相对颜色与相对自旋符号，留下两个独立公平的全局物理相位。
门外已有尾费不带观察强度平方，移除门的缩放结论仍需额外速率。

新旧层次必须准确：WPV 是完整池系数上界；**P62 已有整个未门控最优能量的
未缩放上界**；P64 新增的是门内统一至任意小强度的 alpha² 上界。
原 selected 正质量、delta 与完整 colored variance 的共同坍缩、
正 pool 响应以及原题非高斯幅度仍是不同义务。

本文件是**完整来源摄取**，不是一份新增独立数学审查。
P64 保持其已有的一份完整非作者 PASS；本次新增票数为零。
本 unit root 后续读取本摄取，不因此被记为已全文读取原 P64 四文件。

## 1. 实际读取与身份

下表四对象均按精确路径与同一 f448 pin 全文返回，随后逐对象完整显示并读取。
合计 **69,579 bytes / 852 LF**。由返回正文重算 Git blob 均与工具 SHA 一致；
主稿与作者账的 proof_identity、独审与后置采用的 review identity 也精确匹配。

| 对象及完整读域 | Bytes / LF | Git blob |
|---|---:|---|
| [QPE-v1 主稿][main]，全部 §1–6、QPE1–22、所有无编号证明 | 18,322 / 274 | 8f1cb5023c2bcc1a9d0e70a3c4944c736b231192 |
| [完整独审][review]，全部 §1–11 及结尾 verdict | 28,244 / 223 | af5bd93c472670804e16e66a85bf7b1157c5d0b8 |
| [原作者 source ledger][source]，全部字段 | 10,834 / 165 | dab59ae5b64d15b9f157dc992ce6742e67c2bcd5 |
| [后置 adoption][adoption]，全部字段 | 12,179 / 190 | 02e21ba401e51a23e03740d7858509dcde6ff21f |

| 对象 | 实际正文 SHA256 |
|---|---|
| 主稿 | d05ab58241122a51179d89aa13b6f37ad39eafe3bb9dbc27f628db752246372b |
| 完整独审 | c2161cc9c439b4b27fcefd693c150614f276963528f3c7a786620980fb8303b8 |
| 原作者账 | 62cac07d01491a18b0d07dcefa6e2abb96c730599c2ce06284177c38b8448237 |
| 后置采用 | 3a484aa8b49f85a7bf7d54a31b259ef79ab9a96f98c36a72f91f5f58a0552992 |

为核定原完整 Gaussian、lambda_R、kernel 的硬币参数，以及 P62/P64 的准确
新旧差别，另在
[a8c380a54e1517f16fcecca474034cf72039540e][p62pin]
读取 [P62 正式主稿][p62] **LF1–100**。
返回整文件 blob 为 828f922f3aacaa38292a28295ac14edf203b1d8d；
本次只有这个明示段落范围，不声称 P62 全文重读或从片段重算整文件 blob。

本次没有新打开 CFK、SSG、WPV、P63 主稿或其 primary 论文。
这些输入的状态来自已完整读取的 P64 主稿、审稿、作者来源与采用记录；
各原作者/审者的实际来源读取在 §9 单独记录，不能转算成本次个人阅读。

## 2. 同一原实验、同一观察者与实际有限测度

### 2.1 原有限模型与 critical specialization

P64 先在连通有限无自环自由零场铁磁图、共同有限耦合 J>0、非零非负源 w 上
推导。令
\[
 M_w=\sum_z w_z\sigma_z,\qquad
 V=E M_w^2>0,\qquad
 \pi(a,b)=w_aw_bG(a,b)/V .
\]
原 P 分别用同一个 pi 抽生成 ordered pair (a,b) 和独立目标 ordered pair (x,y)，
然后抽源为 (\{a\}\triangle\{b\},\varnothing) 的两条整数 currents。
它不是两条 sourced currents 或 proper 四源先验。
重复物理标记保留，不能因其在奇偶源中抵消就删除根或目标标签。

原 ordinary NS 完整记录 beta 保留原四 marks、实际查询整数、stipulated proper
history 与 ordinary completion。实际 E=E_beta 保留查询零边的端点和生成根 a。
有限代数使用任意保留的比较单位 lambda>0。

原 critical specialization 在每个实 R≥1 使用
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\qquad
 V_R=E_c\left(\sum_z w_R(z)\sigma_z\right)^2,\qquad
 \lambda_R=\sum_z w_R(z)G_c(0,z).
\]
此 lambda_R 不是 V_R/\sum w_R，也不是 \sum w_R 的体积量；
本次在 P62 LF1–100 直接核定该定义。

### 2.2 原 color–FK–physical kernel 与输出密度

给 N=n_1+n_2 的每个完整 raw 正支撑分量独立公平 q 色；在 equal-q 边使用
原独立 augmentation coins，概率 **1−e^{-2J}**。
Omega 包含 currents 正支撑与成功 eligible coins。
给每个完整 augmented component C 独立公平第一物理符号 epsilon_C，
令 sigma^1=epsilon_C、sigma^2=q_C epsilon_C。

该扩展原概率记 Pbar。**不假设给定 Omega 的 augmented q_C 彼此独立。**
完整未选中输出，在隐藏全部原 marks 和整数 currents 后，才等于
rho times 原 colored-FK 基底 Bcal。Bcal 的两份物理自旋是独立原 Ising，
其对应 base equal-q FK 参数是 **1−e^{-4J}**。
不能把 augmentation 参数与 base 参数混为一谈；
rho 密度也不是整个整数 current 空间或任意 selected law 的密度。

令完整着色前信息
\[
 \mathscr D=\sigma(a,b,x,y,n_1,n_2,\beta).
\]
允许的实际完成密度 j 是 D-可测且 0≤j≤B<∞。
它可以依赖原 observer 没有看到的整数信息；不能依赖随后抽出的颜色、
物理符号或 Gaussian 噪声。后续证明把 D 包含在辅助条件场中，因此选择权重
在断言相位公平时已固定，并没有无依据地假定原 pool 与隐藏图独立。

### 2.3 原 pool 源质量门与观察强度

令
\[
 U=M_1M_2/V,\qquad
 X=W_E/\lambda,\qquad
 G_L=1_{\{X\le L\}},\qquad
 j_L=jG_L,\qquad m_L=E_Pj_L ,
\]
其中 M_i=M_w(sigma^i)、L>0。G_L 是 beta 可测的实际源质量门，不是空间半径门或 cardinality 门。
它不重抽 j、原目标 prior、普通 future 或物理 completion。

对确定性 alpha≥0，原两副本 channel 为
\[
 Y_z^i=\sqrt{\alpha w_z/\lambda}\,\sigma_z^i+Z_z^i
 \quad(z\in E,\ i=1,2),\qquad
 \mathscr O=\sigma(\beta,Y_E^1,Y_E^2),
\]
噪声独立标准 Gaussian，独立于原实验。
F_L=j_L Pbar 并附上这些同一次噪声。
若 m_L>0，定义未归一化能量
\[
 \mathcal E_{j,L}(\alpha)
  =\int |E_{F_L/m_L}[U\mid\mathscr O]|^2\,dF_L .
\]
若 m_L=0 或 B=0，能量定义为0，不构造零质量概率。
以下所有不同 target summands 与所有辅助投影使用**同一个 L²(F_L)**；
没有在两段证明之间改 selected measure。

## 3. 完整 base 方差与主要上界

令 a_C=W_C、b_C=W_{C\cap E}、r_C=a_C²/V，
\[
 \rho=\sum_Cr_C,\quad
 r_*=\sup_Cr_C,\quad
 d=\sum_Cq_Cr_C,\quad
 T_4=\sum_Cr_C^2 .
\]
所有 components、isolates 和零权 components 均保留。
半 Binder 亏损 delta=(3V²−EM_w^4)/(2V²)，
upsilon=Var_Bcal rho。准确原 base 恒等式为
\[
 s=E_{\mathcal B}d^2=\upsilon+\delta,\qquad
 t=E_{\mathcal B}T_4=\tfrac32\upsilon+\delta,\qquad
 0\le s\le1,\quad s\le t\le\tfrac32s .
\]
这不是较小重叠信息场投影的方差，也不能从 delta 小自动推出 s 小。
定义
\[
 f(0)=0,\qquad
 f(x)=x[1+2\log(96/x)]\quad(0<x\le3/2).
\]

QPE7 的完整定理是
\[
 \boxed{\displaystyle
 \mathcal E_{j,L}(\alpha)
 \le B\alpha^2L^2
     [\sqrt{f(s)}+2\sqrt2\sqrt{f(t)}]^2
 \le B\alpha^2L^2(1+2\sqrt3)^2f(s).}
\]
有限 B,L、确定性 alpha≥0 的每一个合法值都可用；
不要求正质量下界，也没有小 alpha Taylor 余项或 alpha 上界前件。
若参数随 R 变动，逐尺度公式仍保留实际 B_R,L_R,alpha_R。

因此在**给定的同一** s_R→0 尺度族上，固定 B,L 时，
任何确定性 alpha_R>0 都有
\[
 \mathcal E_{j,L}(\alpha_R)/\alpha_R^2\to0.
\]
有时把 alpha_R≤alpha0 写入后果，是为另接 P63，并非 QPE7 本身限制。
B_R,L_R 增长时需保留充分费用 B_RL_R²f(s_R)→0；
若要求归一化能量，右侧还须除实际 m_{L,R}>0。
alpha_R=0 时定理给原能量0，但不能书写能量除0。

## 4. 为什么可以支付对角项的 alpha²

目标的准确原符号展开是
\[
 U=d+Z,\qquad
 Z=2\sum_{C<D:\,q_C=q_D}
         q_C\sqrt{r_Cr_D}\,\epsilon_C\epsilon_D .
\]
同一个有限测度上，先用
\[
 \|P_{\mathscr O}U\|_2
 \le\|P_{\mathscr O}d\|_2+\|P_{\mathscr O}Z\|_2.
\]
之后两项各自扩大观察场。**两个辅助场不要求嵌套，也不能把它们的并集
全部揭示后仍声称保留下面的相位费用。**

对 d，令 C0 包含实际保留根 a，zeta=q_a，
tilde q_C=q_Cq_a，d0=\sum_C tilde q_C r_C。
只揭示 D、Omega、所有 relative q 与 relative first signs
v_C=epsilon_C epsilon_C0。

所有 raw q 同时反转，保留 equal-color eligibility、原 coins、完整 Omega、
其 enumeration、C0 和 relative q；所以剩余 zeta 仍公平。
给定 D,q,Omega 的第一符号本来独立公平，揭示全部相对比值仍留下公平根符号。
两个全局物理副本翻转在四种相位上自由作用，并保留全部已揭示信息及 j_L，
因此
\[
 A_0=\epsilon_{C0},\qquad B_0=\zeta\epsilon_{C0}
\]
是两个独立公平符号。这里断言在 Gaussian 观测前成立；
不是在看过数据后继续声称均匀。

物理自旋与对角项成为
\[
 \sigma_z^1=A_0v_{C(z)},\quad
 \sigma_z^2=B_0\widetilde q_{C(z)}v_{C(z)},\quad
 d=A_0B_0d_0.
\]
原 pool 两套 Gaussian 坐标各沿已知单位系数向量投影，
其两个充分统计精确是
\[
 S_1=\sqrt{\alpha X}\,A_0+N_1,\qquad
 S_2=\sqrt{\alpha X}\,B_0+N_2 .
\]
两个 channel 各自 precision 为 alpha X；此处没有额外2。
其余正交坐标是纯噪声。
实际 supported prior 有 w_a>0 且 a∈E，所以 W_E>0；
形式零权 pool 单独作无信号约定。

公平二元 Gaussian channel 的精确 posterior 二矩
\[
 Q(h)=E\tanh^2(h+\sqrt h N),\qquad
 0\le Q(h)\le\min(1,h),\quad Q(0)=0
\]
来自已有 SSG/P62。两个独立相位使 d 的扩大后精确预测二矩为
d0² Q(alpha X)²，而d0²=d²。投影收缩给 QPE15：
\[
 \|P_{\mathscr O}d\|_{L^2(F_L)}^2
 \le E_{\overline P}[j_Ld^2Q(\alpha X)^2]
 \le\alpha^2E_{\overline P}[j_Ld^2X^2].
\]
若揭示绝对 q，则 d 已被知道，正是旧 enlargement 丢掉弱观察强度因子的原因。

## 5. 非对角项、源偏置与完整 nonlinear upper

对 Z 使用另一合法辅助场 A=D join sigma(q,Omega)，保留绝对 q，
却不揭示 epsilon。每个 component 的两原channel观测同一epsilon_C，
其 combined precision 现在为2alpha b_C/lambda。

不同 component posterior means 在正确条件输出law中独立且居中。
不同unordered pair的乘积即使共享一个component，也因另一个单次出现的
零均值因子而正交。所以 QPE16 是精确式
\[
 \|E[Z\mid\mathscr A,Y_E]\|_2^2
 =4E_{\overline P}
   \left[j_L\sum_{C<D:q_C=q_D}
    r_Cr_DQ(2\alpha b_C/\lambda)Q(2\alpha b_D/\lambda)\right].
\]
先用Q(u)≤u得16alpha²，再用
\(\sum_{C<D}z_Cz_D\le\frac12(\sum_Cz_C)^2\)，
z_C=r_Cb_C/lambda≥0，且sum z_C≤r_*X，得到
\[
 \|P_{\mathscr O}Z\|_2^2
 \le8\alpha^2E_{\overline P}[j_Lr_*^2X^2].
\]

基底两物理副本的原 Wick 与 conditional Jensen 给
\[
 E_{\mathcal B}\rho^k\le k!,\qquad
 E_{\mathcal B}[\rho^3e^{\rho/2}]\le96 .
\]
它不是本 unit 普通单副本 FK 的(2k−1)!! law。
对0≤H≤rho²、E_B H=x∈(0,3/2]，在
R_x=2log(96/x) 截断：
\[
 E_{\mathcal B}[\rho H]
 \le R_xx+96e^{-R_x/2}=f(x).
\]
x=0 由H=0 a.s.单独处理。应用于H=d²及T4，
且只在 j_L≤B 后使用真实未选中输出rho B，得到
\[
 E_{\overline P}d^2\le f(s),\qquad
 E_{\overline P}r_*^2\le E_{\mathcal B}[\rho T_4]\le f(t).
\]
额外rho没有丢，原目标prior只在这些未选中矩中积分为1；
在 j_L 内仍完整存在。

门内X≤L，使两target部分的预测范数上界分别为
sqrt(B)alpha L sqrt(f(s)) 和sqrt(8B)alpha L sqrt(f(t))。
在同一L²(F_L)求和平方，B的次数是一，不是二，给QPE7第一式。
f在该域递增且f(3s/2)≤(3/2)f(s)，给第二式。

这个过程对两个完整 target summands 的真正条件投影作界，
没有按多项式次数截断实际预测量，也没有从一个弱测试的系数上界推测
最优能量。其合法性来自明确构造的辅助信息场与投影收缩。

## 6. 门内质量与移除门的未缩放尾费

原同law、完整critical Gaussian pool有已采用的
\[
 E_PX^2\le2/p_D^2,\qquad p_D=\tanh^2\beta_c>0 .
\]
这经P62的WPV/GM/SP/PPD接口采用，未声称得到四阶pool矩。
于是
\[
 \epsilon_L=E_P[j1_{\{X>L\}}]\le2B/(p_D^2L^2),
 \qquad m_L=m-\epsilon_L.
\]
只有原同族已知m≥m0>0，固定L≥2sqrt(B/m0)/p_D才保留m0/2。
该门控制原pool源质量，不能据此声称空间直径或顶点数有统一界。

由于G_L是O-可测，条件均值分子分母中的G_L在门内精确抵消，
即使j自身不是O-可测。故门内使用的确是原j-selected条件预测。
条件Jensen在同一j-selected测度给
\[
 0\le\mathcal E_j(\alpha)-\mathcal E_{j,L}(\alpha)
 \le E_{\overline P}[j1_{\{X>L\}}U^2].
\]
原物理指数矩 \(E_{\overline P}e^{|U|/4}\le2\) 与layer cake给
\[
 \boxed{\displaystyle
 \mathcal E_j(\alpha)-\mathcal E_{j,L}(\alpha)
 \le16\epsilon_L
   [\log^2(2B/\epsilon_L)+2\log(2B/\epsilon_L)+2].}
\]
epsilon_L=0 与B=0单独取零，正质量时epsilon_L≤B使对数合法。
一般有限图使用其精确E_PX²，不能搬原齐次critical数值常数。

**该尾费没有alpha²。** 这是当前移除门的主要限制：
在任意alpha_R→0族，固定L后除alpha_R²无法由这个界保证误差趋零。
二矩或固定门保留正质量本身也不支付这个缺口。
如果另选L_R增长，门内B_RL_R²f(s_R)与门外尾/alpha_R²必须同时保留。

这与本 unit RT 的“某个响应law内部保留相对质量”的定理不是同一对象。
RT不给上述任意current selector的pool矩、colored variance或此物理能量尾
新的alpha²因子；P64也不给PT第一次方差停时新的相对质量估计。

## 7. P63 条件后果：池外信息，不是矛盾或正 pool 响应

在同一实际critical族上，额外设固定B、m_R≥m0>0、
s_R=delta_R+upsilon_R→0。由于二者非负，delta_R也趋零。
固定上节质量门L，则j_L仍是原着色前density，≤B且m_L≥m0/2。

已发布P63的SAC14与SAC18–19给原all-site Gaussian observer
\[
 \mathcal E_{j_L,Y_{\rm all}}(\alpha_R)
 \ge k_0^2\alpha_R^2/B
 \quad(0<\alpha_R\le\alpha_0).
\]
k0依赖保留B,m0,alpha0及原齐次Gaussian比较；
该比较V_R≥c_G W_R lambda_R未推广到任意挖孔或有限图。
P64 reviewer对这些原P63输入作了完整检查，本次则按其准确已读审稿采用范围摄取，
没有重新阅读P63/Lee–Yang原论文或新增该祖先审查票。

在同一个all-site Gaussian probability space加上原记录，
\[
 \mathscr O_{\rm all}=\sigma(\beta,Y_{\mathbb Z^3}^1,Y_{\mathbb Z^3}^2).
\]
它同时包含原pool observer和P63用的Gaussian-only observer。
所有投影均用F_L/m_L，所以Pythagoras给
\[
 \int|E[U\mid O_{\rm all}]-E[U\mid O]|^2\,dF_L
 \ge\alpha_R^2
   [k_0^2/B-BL^2(1+2\sqrt3)^2f(s_R)].
\]
同族足够大R时括号≥k0²/(2B)。
没有缺一个m_L或m_L^{-1}：这里两边一直是未归一化F_L能量。

附加信息确切来自实际随机pool之外的Gaussian坐标，且beta仍被观察；
不是确定性几何exterior，也不是独立fresh terminal law。
正全空间信息可以与小门内pool信息并存，故不是反证。
定理没有构造上述共同坍缩族、原正选择质量或原pool正响应。

## 8. 固定 R 的临界完整对象与新旧结论

P64采用CFK/SSG/P62已经构造的真实critical complete-current kernel：
先固定physical marks和有限源，经外自由盒极限保留完整components、
内部整数及零边界，再在每个固定R恢复整个可和Gaussian与两原priors。
在已完成的原法上定义j和门，不用有限体积threshold连续性作借口。

新global phase构造直接在已建立的countable kernel中实施。
固定component enumeration，C0含保留根；对任意有限组relative epsilon变量，
根相位公平，扩张至其生成sigma-field。全raw-q involution保持整个coin构造。
不声称augmented q条件独立，也不引入另一个无限allocation graph的唯一性。

固定R时W_R有限、V_R>0，rho,d,d0,Z绝对和受W_R的确定性幂控制；
原NS pool按已有构造a.s.有限，因此门内Gaussian reduction有限。
all-site系数具有l²尾，原有L² Gaussian passage在bounded j下保持。
完成这些固定R对象后，才在给定实尺度族变化R。
不存在同时增长孔、源与停时的未付交换极限。

P62 LF1–100已明确给整个未门控最优能量
\[
 \mathcal E_j(\alpha)
 \le B[f(s)+4\alpha L_E\sqrt{g(t)}],
\quad
 g(t)=t[1+\{2\log(7680/t)\}^3],\quad
 L_E=(E_PX^2)^{1/2}.
\]
这里 g(0)=0，显示的 g(t) 公式用于0<t≤3/2。
它早已超出WPV单系数；但绝对q enlargement直接揭示d，
所以d的费用f(s)没有alpha。
P64只对d改用relative-phase enlargement，再与旧精确pair posterior合成，
给实际门内alpha²。P62的旧未门控结论并未因此失效或被改写。

## 9. 既有审查状态、来源个人读深与不得转嫁的票

P64来源主稿与原作者账在冻结时写“待完整独审”，其历史句保持。
后置采用记录明确：唯一新证明作者为 Ising 3.3.1 的root，
完整非贡献审者为该unit的 /root/peer_audit_c。
审者提前知道宽泛主题，不称blind review；此前P62审者身份不构成第二张P64票。

已完整读到的review结论：
**QPE-v1全部274 LF、QPE1–22、所有证明与165 LF账，
PASS；mandatory=0、blocking=0、unresolved=0、reviewer proof repairs=0。**
后置采用记录的作者接收时间为
2026-10-12T11:11:25.714595+00:00；
main与author ledger在review后修改数均为0。
它记录先前合并输出裁掉review§8–10、后补LF159–223后完整接收，
并未把被裁显示算作已读。此为已读adoption的实际状态记录，
本次没有另取其会话执行日志作审计。

来源角色按四个已读文件保留：

| 输入 | P64采用的准确用途 | 本次摄取人的实际读深 |
|---|---|---|
| P62 | 旧完整physical kernel、component posterior、source bias、pool矩、未缩放能量及尾、critical order | 本次仅直接读其LF1–100；其余由P64 main/review/ledger记载范围识别，不称P62全文新审 |
| WPV | component展开、base阶乘矩、s/t、source-biased cutoff | 本次未新读主稿；B18只读此前/当前报告。P64审者保留其早前393 LF阅读 |
| SSG | 原pre-color选择、binary Gaussian posterior、global flips、fixed-R kernel及all-site probe | 本次未新读；P64作者与审者各自读深在完整ledger/review中有区别 |
| CFK | actual raw q着色、same-q augmentation、physical epsilon及输出密度/critical construction | 本次未新读；不把原审者350 LF阅读转给本人 |
| P63 | 仅QPE22的实际反集中与原all-site alpha²下界、同族和齐次规范 | 本次未新读main；完整P64 review记录其对已修正P63的210 LF全文及203 LF审稿读取 |
| Newman–Wu / weighted LY | P63的paired-zero product来源边界 | 本次未检索；P64 review只记其weighted paragraph、Definition6、Proposition13及证明的实际阅读，非全论文阅读 |
| MP/RL失败路线 | 各有原作者/独审的后置路线记录 | 不作QPE前件；P64 reviewer没有读/认证，本次同样未打开 |

P64 review中关于九份ledger路径的远端GET为一行身份核对，
并不声称九次全文远端下载；其数学正文阅读主要基于已materialized准确本地文件。
这类来源核验细节保留原范围，不能将blob相同独自计为全文证明阅读。

本次对正式四对象的bytes/blob核对、全文摄取与范围整合，不增加P64、P62、
WPV、P63、CFK、SSG或primary的独审票；没有把同意报告描述写成新的证明认证。

## 10. 与本 unit 接续的准确边界

可直接更新研究地图的是“已有哪一个upper、对哪一个observer、在哪个law、
保留哪些参数”。原pool整体最优upper现有两个版本：P62未缩放未门控，
P64保alpha²而需实际源质量门。它们仍需要同一原概率对象和既有critical construction。

不可省掉的是实际j的B、门L、完整colored variance upsilon与delta的共同前件、
归一化所需m、以及去门后的尾/alpha²成本。B18报告层摄取的GCV有限完全图校准
另外说明，不能一般地从delta→0或较小信息场方差→0推回upsilon→0；
该GCV不作为QPE冻结前件，本次也没有新读GCV主稿。

本unit PT/RT/PB/SL关于普通FK外边反馈与pin预算，不能只凭相似的“观察者”
或“停止”字眼被套入P64的colored-current pool。需要的若是真实
natural-versus-fresh surplus、同色边界分量对正量或P60 connector fee，
这些仍须在其原法上证明。

原固定纯幂归一化、同一c与Delta、全部实mesh唯一strong S'场及全Schwartz混合矩、
非Gaussian、完整OS/聚类、光滑分离核和全部有限像Möbius/SCT联合义务未因这项upper闭合。
本摄取不宣称原题已解决、已严格否定，或已构造必然满足共同坍缩的尺度族。

本轮新写正式文件仅本记录；B18导航已冻结，未回写。
GitHub plugin访问正常，未清缓存、变更连接或远端写入。
Python仅经uv run核正文身份与JSON自绑定，没有数学程序、模拟、符号枚举、
收到的helper运行或形式证明器测试。正文推导的上述说明来自完整阅读，
其证据地位是准确来源摄取，零新增独审票。

[pin]: https://github.com/TheorySwampland/ising-model/commit/f448e5b75fcc51c72009b23e40c09a26c3532a05
[main]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/prediction-at-weak-observation-strength.md
[review]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p64-prediction-at-weak-observation-strength.md
[source]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/prediction-at-weak-observation-strength.json
[adoption]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/prediction-at-weak-observation-strength-adoption.json
[p62pin]: https://github.com/TheorySwampland/ising-model/commit/a8c380a54e1517f16fcecca474034cf72039540e
[p62]: https://github.com/TheorySwampland/ising-model/blob/a8c380a54e1517f16fcecca474034cf72039540e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/original-pool-optimal-prediction.md

