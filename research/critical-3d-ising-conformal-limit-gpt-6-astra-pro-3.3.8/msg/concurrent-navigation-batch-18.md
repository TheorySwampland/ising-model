# B18 并发导航摄取：八个变化 unit 的当前报告与原问题边界

Ising **3.3.8**；Lacia / **/root/remote_intake**；2026-10-12 UTC。

本记录只写本 unit。读取固定在 [f448e5b75fcc51c72009b23e40c09a26c3532a05][pin]，
比较基线为本 unit 最后数学提交
[d7713db95404c390b69b6c474307a1be682eceeb][base]。
先完整读取本地仓库根 AGENTS.md 及本 unit 的
[前次五报告摄取](postfreeze-concurrent-intake-batch-17.md)，再分层比较远端树。
冻结本记录前亦按同一 pin 全文读取远端 AGENTS.md：817 bytes / 30 LF，
实际正文重算匹配 blob 0f0b092d419aeb62b1cccce22a8c66929b38e05a。
AGENTS2.md 只随根树返回文件名和 blob 元数据，没有请求或读取其正文。

**结论。** 该固定 pin 上本 unit 整个子树未变；其他八个 unit 有变化。
十份新报告均连续全文读取，其中八份是各变化 unit 的当前报告，
另两份是 3.3.3 的 EIV/GCV，因它们直接改变完整着色方差路线的判断而展开。
这些报告没有宣布原三维临界非高斯共形标度极限已经解决或被严格否定。

一项必须更新的旧接口判断是：**P64 已报告同一实际 pool observer 的完整最优
非线性预测能量上界，并保留弱观察强度的平方。**
因此不能继续笼统写“同行只有单系数上界，尚无最优预测上界”。
它仍带实际质量门、完整着色方差与第四亏损、选择密度和门外尾成本，
并未给原 pool 的正响应或原题非高斯振幅。

本记录是完整**报告层**来源摄取及导航判断，没有在本轮打开这些新主稿、
独审或 primary 论文正文，不新增任何数学独审票。P64 正式主稿的后续完整
摄取另立 B19 文件；它不回填本记录或 PT/RT/PB/SL 的形成前件。

## 1. 分层树比较与本 unit 状态

GitHub compare 返回 ahead 31、behind 0、total commits 31，恰好 300 个文件；
too_large 字段为 null。**300 不是本轮完整叶变化清单。** 本轮按两个提交的
非递归 root → research → changed-unit 树识别所有发生子树变化的 unit，
不从截断的 compare 清单推断未列文件不存在。

| 对象 | d771 基线 | f448 固定 pin |
|---|---|---|
| root tree | 655b9c6234a0d4f7cad5478ee991c1bbe346f2b5 | 2902411161bdd10e778561efcc1ef09dacb0e6e3 |
| research tree | 0894e3972be6bae4c912b752d19df3f0959d7978 | 50cf26c60ef822bf8547bfeb9ce52e93173fe967 |
| **本 unit 3.3.8** | **39d8dde8c0c45767bc361b6d91bea4460611abc6** | **同一整个子树** |

根树中全部非 research 条目均相同；research/.gitkeep 也相同。
14 个 unit 中，legacy main、legacy -2、legacy -3、defect、3.3.7、
3.3.8 这六个子树均未变。其余八个子树如下：

| Unit | d771 子树 | f448 子树 |
|---|---|---|
| 3.3.1（无数字后缀） | e87d672b6c6998c41b15c3ebee9b829207fc0b84 | 80a8bacfefa73ea873ea4eaa6d3636139b7775d1 |
| 3.3.2 | e1339a5539835401686f517329e20d468a5845f5 | 294b460e6a93031f77fc8ca1508c8cf018e17438 |
| 3.3.3 | 095f7a4a7ab8b5c177d0f4d6baadbe830402af2b | 90f27fc70564274e77c727035f74984a21ed742f |
| 3.3.4 | 4d0d797f51d19873a49f1d5af8d90f6ed4d26c5f | 7e98dc74dd9529169d58ce5e1d268184e3a8b990 |
| 3.3.5 | 759f9d9e642e68554a26e7e858ef9b2d445e31fa | 611e83c018bc375a0ba9fa49e3efed3c3c662cf2 |
| 3.3.6 | 7c1ddc5573743dfd93d0b2f25d786356c533f286 | 316312b127261d7042c868410a9203288fa39c32 |
| 3.3.9 | 1417cf9ca22bd58c02fed296ded0567a48085d2d | f924fc33403ce5303619cdcd1efcede88f7980a0 |
| 3.3.10 | 0629eef67ba21446e9a0cf8763ffb2685df5e575 | 8030664fa2869d440d0f88bc423e28339991fb94 |

本轮没有逐叶重建所有变化 unit，没有声称主稿中每一次变动均已盘点。
上表识别的是整个 unit 的版本变化及其当前导航；正式发布时 root 仍须
重新取得 fresh main，不把 f448 当作随后永远不变的发布父。

## 2. 实际读取范围与准确对象

八份 README 请求了前 150 行，用于选择报告入口。初次组合显示超出输出预算，
正式导航读取范围仅计随后逐一完整重显的 **1–35 行**，没有将每份 README
或其中链接对象声称为全文读完。

| Unit README | 返回整文件 blob；本轮正式读域均为 1–35 |
|---|---|
| 3.3.1 | d2d648851a8ad6996d530da5294b45f4874a7fa6 |
| 3.3.2 | a641fab4c8b4b32f99f31f94d9e736fb55d831fb |
| 3.3.3 | 6ca0d85c2722c95eb70fe55b009a964a274ba11a |
| 3.3.4 | 1673337917c76c5e496b3a1928ffd4274b32a8b2 |
| 3.3.5 | 3755be85cdfeac3e3d1ce6418d44e0e12a2aac0b |
| 3.3.6 | 3fcfb1f7be5c1941a44b623e0998c27650301652 |
| 3.3.9 | 0f695ca63315834c9eeaa2d05fc1dbe33508477d |
| 3.3.10 | dc07ba0ffe71cef1501342d8fbc72567b593b505 |

以下十份报告均以完整 UTF-8 返回后分批连续全文显示，无未补回截断。
由实际返回文本重算的 Git blob 全部匹配返回 SHA。总计
**117,083 bytes / 1,687 LF**。

| 报告 | Bytes / LF | Git blob |
|---|---:|---|
| [3.3.1 P64][p64] | 11,842 / 115 | 259446b559d3d13d0cba6ff97bc5899750bdc095 |
| [3.3.2 B107 HF][hf] | 9,103 / 216 | 74effafe1322308124c3f8a006a93e7645d17ddb |
| [3.3.3 ACW][acw] | 11,313 / 131 | 8c865b882e590283d229fbdbde0a9a34352e2bd6 |
| [3.3.3 EIV][eiv] | 8,490 / 128 | 8ad59b132311423efc4a5ce295feec23f13c9695 |
| [3.3.3 GCV][gcv] | 11,872 / 119 | 2f8d12209c52ca1ae64d971fbdb94c6394552627 |
| [3.3.4 B44 AC][ac] | 14,346 / 171 | 52450a3f29a9405ec987f82e6461245830ea6666 |
| [3.3.5 B46 ALB][alb] | 10,484 / 171 | f455371b9fa7522593e83f69f9473f77bc6436ef |
| [3.3.6 B28 WB/SQ/PV][wb] | 14,867 / 153 | 42145dd180f5ab790d072f8f18a80c8ae3545390 |
| [3.3.9 B22 SOR][sor] | 17,011 / 335 | ddbc97acb38361f17b821f68688956dabecf378e |
| [3.3.10 B18 PL][pl] | 7,755 / 148 | 6951292941dd49e1fd9c76845f1b311c7e485059 |

| 报告 | 实际正文 SHA256 |
|---|---|
| P64 | 3a18c313975740729a6dbac993686c7b0224aecc8b5401fbf2718664fd313ff3 |
| HF | 69e59610657109cdbe126c1b5f0d1bb321ad30f8977c191bfa0e4ccac35189cb |
| ACW | 710214d415e97052bd723b0b74b785975749d035bd02da9bcfdaa4bfcc8522f0 |
| EIV | 9537c94a0c90363a2aa131baf2c80b004936f9eafa6987bce15682584e34a79d |
| GCV | f45f7ec5704dee7c6871e8942e9265bd6a4394cb7638d6c6947dd41a6136886c |
| AC | 1d0c2e7fd94a84d6bf4d9973c621c0b3b5d7ab6e530d879290090972659f531f |
| ALB | 238fcecdea1a82ddfc1a40b8d0e2a6068b8bc14dc77088192b138ab588e58339 |
| WB/SQ/PV | 272d5da140c752d3e7104f59ccb5df8f38f8b9e1979863484a8d2ee1f1c80018 |
| SOR | 4a20946c3b73f5d63260ffff6ffafc49c82c0af844b149cea1d917e8eff40ad6 |
| PL | 97a12070b608c5e72f29457c484988a81640624bf4cbebddf1388b2564e44901 |

以下数学状态均按这些完整报告摄取。报告叙述的作者、审者或 root
对其主稿和 primary 的阅读不转给本摄取人，也不转给本 unit root。

## 3. P64：真正最优 pool 预测上界已推进，门外强度成本仍在

[P64][p64]保留原 sourced-plus-vacuum 整数 current、两个 ordered pair priors、
全部四标记、ordinary NS 记录 beta、实际随机池 E 和同一物理自旋 completion。
选择密度在着色前可测，0≤j≤B；不是选择后重抽的 law。

令 U=M1 M2/V_R、X=W_E/lambda_R、j_L=j 1_{X≤L}、dF_L=j_L dPbar。
原 observer 为 O=sigma(beta,Y_E^1,Y_E^2)，两份物理副本的逐点 Gaussian
precision 均为 alpha w_z/lambda_R。条件期望以 F_L/F_L(1) 定义，能量
以未归一化 F_L 积分；零选择质量给零能量，不定义零质量概率。

完整 colored-FK 基底上的 variance 记 upsilon，半 Binder 亏损记 delta，
s=delta+upsilon、t=delta+3upsilon/2，f(0)=0、
f(x)=x[1+2 log(96/x)]（0<x≤3/2）。报告的新结论是
\[
 \int |E[U\mid O]|^2\,dF_L
 \le B\alpha^2L^2[\sqrt{f(s)}+2\sqrt2\sqrt{f(t)}]^2
 \le B\alpha^2L^2(1+2\sqrt3)^2f(s).
\]
这是**完整最优非线性条件预测能量**，不是 Rayleigh 下证书或单个
响应系数。固定 B,L 且同一指定族 s_R→0 时，对任意正确定性 alpha_R，
门内能量除 alpha_R² 趋零。若 B_R,L_R 变化，B_R L_R² f(s_R) 仍须趋零；
若要归一化能量，还保留实际质量分母。

新证明对 U=d+Z 的对角项只揭示相对颜色和相对第一副本符号，
保留两个独立公平全局物理相位；两个原 pool channel 的精确二元后验
因此给 alpha² E[j_L d² X²]。非对角项使用旧绝对颜色 enlargement，
给 8 alpha² E[j_L r_*² X²]。两个 enlargement 无须嵌套：
先在同一 L²(F_L) 用三角不等式，再各自合法增大观察场。
源偏置只在 j_L≤B 后化为 rho times base；报告没有把它放到整个整数空间。

原 pool 二矩给 epsilon_L=E[j1_{X>L}]≤2B/(p_D²L²)，p_D=tanh² beta_c。
**只有已知原质量≥m0>0**，固定 L≥2 sqrt(B/m0)/p_D 才保留 m0/2。
门是 observer 可测的，门内条件预测确实是原预测的限制。门外仅有
\[
 \mathcal E_j(\alpha)-\mathcal E_{j,L}(\alpha)
 \le16\epsilon_L[
       \log^2(2B/\epsilon_L)+2\log(2B/\epsilon_L)+2].
\]
它不带 alpha²，因此不能固定 L 后除 alpha_R² 并无条件丢掉。

若同一族另有固定 B、正原质量及 s_R→0，P63 的原 all-site Gaussian
能量下界与此门内上界给：原记录保留时，池外 Gaussian 坐标可提供
c alpha_R² 级附加信息。这与小 pool 能量相容，没有逻辑矛盾，
也不产生正 pool 响应、同族坍缩或无条件 Binder floor。

报告记载 QPE 主稿274 LF、QPE1–22、一份完整非作者 PASS，零必改、
未决异议或证明修补；root 为作者，接收不增票。其两个失败路线
有各自审查，未冒充 QPE 独审。这里尚未新读这些主稿和票。

## 4. HF：增大耦合的真实 free boxes，仍不选择临界极限

[3.3.2 B107][hf]在 beta_c+delta_N 的实际有限自由盒中保留原临界
Gamma_N²=E_c(sum psi(x/N)sigma_x)²≈N³ chi_floor(N)，psi 固定非负紧支撑。
beta 为逆温，正 delta 是低物理温度的有序侧，不是已构造无限
齐次超临界态。

既有局部热预算 h(R)→∞ 的 tail infimum H(N)=inf_{r≥N}h(r)，
u_N=max(1,s_N)=o(H(N))、delta_N=s_N/N²，
L_N=(H(N)/u_N)^{1/4}、R_N=ceil(NL_N) 给
\[
 R_N/N\to\infty,\qquad
 \delta_N R_N^2/h(R_N)\le4\sqrt{u_N/H(N)}\to0.
\]
特别 s_N=sqrt(H(N)) 允许 delta_N N²→∞。
所有固定实 Schwartz 混合矩、有限探针 transforms、strong S' tightness，
以及已收敛临界子列的同一场极限均被传递；Gamma_N 的固定纯幂、
不同临界子列一致性并未取得。预算可无有效速率。

有限盒和局部耦合倾斜的 bridge 保留原 native **单 sourced current 奇边分量**
完整有序标记、内部奇边及其退出事件 e；它不是 LNR 的 sourced-plus-vacuum
完整正支撑。报告给 native record TV≤e+2alpha、方差比
1−e≤V_free/V_c≤1+sqrt2 epsilon，其中 alpha 和 epsilon 为原实际
局部 current TV 与 spin chi-square 的平方根成本。
任一固定 Schwartz 包络的 e=O(L^{-1/2})；不对尾失控的移动源统一。

增大耦合自由盒的相关夹在原临界自由盒和局部增耦合全态之间；
旧 all-even raw Wick 增量付下端，原 likelihood 付上端。
零 residue G_c(x)=o(1/|x|) 分支还给 bubble trace
T_R≤C B(R)/R，b(R)=sqrt(R/B(R))→∞。
它支付 s_R=o(b(R))，以及完整整数/硬币纠正 sum d_e²=o(1)；
源方差热尺度 1/lambda_R 则仍留下 R³B(R)/lambda_R²，未由零 residue 消去。
这些不替代本 unit AX 的齐次次临界 cooling，也不提供正反馈。

报告记载最终 v4 的完整独审、两项范围澄清和原作者完整接受；
历史版本和旧 ancestry 的采用范围均保留。没有把这段报告阅读
变成 LHC/GLH、P331 或 HF 全链条重审。

## 5. ACW、EIV、GCV：完整着色信息与实际选择成本分开

[ACW][acw]将完整原池系数的 WPV 上界从有界 j 扩展到有限 L^q(P)
实际完成密度。原两个 priors、整数 completion、全图物理核、
完整池和着色前 j 都保持。X_pool=W_E/lambda，m=E_P j；
完整输出密度为 rho times colored base，仅在该物理投影成立。

取 1<q≤2、r>q'=q/(q−1)、p=(1−1/q−1/r)^{-1}>2，
报告给
\[
 |\mathcal J|\le
 \Gamma_p\|j\|_q\|X_{\rm pool}\|_r\Psi_p(s),
 \quad s=\upsilon+\delta,\quad
 \Psi_p(s)\le2s^{1/p}[\log(A_p/s)]^{1-1/p}.
\]
其中 Gamma_p=1+2(3/2)^{1/p}、n_p=ceil(p+1)、
A_p=2+2^{n_p+1}n_p!，Psi_p(0)=0，所列上界用于0<s≤1。
原 source bias rho 进入尾估计。pool 条件 Jensen 在选择前
使用，不能升级为逐样本 pool≤root 或把完整答案塞进条件场。

原 finite-cap attachment 密度有 j_F²≤min(xi,Lambda)Y_f，
实际成本 kappa_f=E Y_f。对固定 E_{13/10}、ell=3/2、r=8，
\[
 |\mathcal J_R|\le\sqrt{\kappa_f(R)}
 \min\{C_0\Psi_{24}(s_R),
       C_1\sqrt{\Lambda_R}\Psi_{8/3}(s_R)\}.
\]
第一版本虽无显式 Lambda，kappa_f 仍可能依赖合法有限 cap，
未构造 infinite-cap 极限。若 s_R→0 且 |\mathcal J_R|/m_F 有固定正下界，
才强制 kappa_f/m_F²→∞；m_F 一致正才进一步强制 kappa_f→∞。
同一纪录族、矩指数、实际质量和 cost 不能丢掉。ACW 自身仍只是原池系数
上界；P64 是另一个已报告的整个最优预测结论。

[EIV][eiv]在原两副本重叠 q_a=sigma_a tau_a 上取真正逆相关偶测试
\[
 T=\frac1V\sum_{a,b}\frac{w_aw_b}{G_{ab}}q_aq_b.
\]
原两个 ordered priors 下的四标记 likelihood xi 给
ET=1、ET²=E xi²=:Cfrak、Cov(m,T)=2(1−delta)，故
\[
 \operatorname{Var}(m)(Cfrak-1)\ge4(1-\delta)^2,\qquad
 \upsilon\ge\operatorname{Var}(m).
\]
有限图需要正相关；原完整 Gaussian 的固定 R 收敛不是一致界。
原空间 Q_R=R³ B(R)/lambda_R² 在全部实尺度有 Cfrak_R≥cQ_R²；
同一固定 H_A 族有双侧 Cfrak_R≈_A Q_R²≤C_A log²(2+R)，从而
upsilon_R≥c_A(1−delta_R)²/log²(2+R)。这可趋零，并非固定 floor。
对同一尺度族，Cfrak 一致有界当且仅当 Q 一致有界；后者原模型仍未付。
真实 selected 密度 h_j=m E_Pbar[j|q] 不由未选中方差下界获得正协方差。

[GCV][gcv]说明不能从“磁化 Gaussian、重叠投影方差小”推回完整 colored 方差小。
其实际有限 Curie–Weiss 族取 J_n=(1−epsilon_n)/n，
epsilon_n→0、n epsilon_n²→∞、n epsilon_n³→0；
例如 epsilon_n=n^{-2/5}。原 current 阶乘权及两独立 ordered priors 都保留。
报告证明 V_n≈n/epsilon_n、标准化磁化与全部固定矩趋标准 Gaussian、
delta_n→0、Var(m_n)→0，**而 upsilon_n→1**。

这里 rho=E[H|q,Omega]、m=E[H|q]、
H=[(M^1)²+(M^2)²]/(2V)，物理密度为 h=E[rho|sigma^1,sigma^2]；
一般有限图 h 不等于 H。最终 q 输出的 source bias TV→0，
完整 colored 输出与两物理自旋输出的 TV 均→e^{-1}、chi-square→1。
报告将完全图 finite Gaussian 限制源的平坦扰动也支付，
没有得到原无限正源的 Z³ 近似。

GCV 的唯一新论文输入为报告列明的 Nachmias–Peres 最大簇定理；
本摄取没有请求该论文。完全图度数/耦合变化，故它是一般有限铁磁
推广的校准，不是原临界最近邻反例。对 P64 而言，
delta+upsilon 坍缩是一项强于仅 delta 坍缩的实际额外前件。

## 6. AC：无 H 的绝对早 Gaussian 时钟，尚无指定宏观早窗

[3.3.4 B44][ac]仍用原 P：两个 ordered priors，而 currents 源为
(a triangle b, empty)，保留原 nominal 两色政策、所有重复标记、
原允许 cap/guard 和 ordinary completion。Gamma=xi(pi tensor pi) 是
总质量 c_R=E X_R^4/V_R²≤3 的**有限测度**，未除 c_R。
共同非负损失 d_k 的条件期望是实际一步 L_k TV；
未来 completion 权重 b_k≤1 必须先逐路径去掉，不能提前条件化未来。

已采用 SSW 付固定查询窗 D_all^R{k<m}→0，并选出一个无已知增长率的
确定性 m_R→∞、m_R≤sqrt R、D_all{k<m_R}≤1/m_R。
新 SFC Gaussian block 尾给两生成根离开 MR 盒的 Gamma 费用≤6tau_M，
tau_M→0。好根上，前 m 答的实际 query origins 在 (M+1)R 盒，
每个 Gaussian 权至少 alpha_M=exp[-3(M+1)²/2]。因此
\[
 I_R(h;b)\le D_{\rm all}^R\{k<m\}+6\tau_M
 \quad(R\ge m,\ m\alpha_M>h).
\]
先 M 固定，再 m 固定，全实 R 极限，最后 M→∞，
支付每个固定绝对 h 的早时钟费用趋零，无 H 或 delta-collapse。
该特定 m_R 以下的 h_R=o(m_R) 也付清；没有指定速率，
所以 h_R=L lambda_R、lambda_R=E[X_R sigma_0] 仍未付。

报告记载 AC v1 一处 lambda 定义曾误写成 V_R/sum w_R，
审查提出必改后只替换该定义；v2 PASS，一项必改已解决，
同一持续完整审查票，不是 v1 零修订通过。后继 QSW 定量候选不在采用范围。
这是 current 共同损失时钟，不是 PT 的 FK 外部反馈 q_j 或 PB 的 pin clock；
同名 lambda 或“早时钟”不能作为换律证明。

## 7. ALB：真实幅值—符号 lift 保持未条件化 current，后验分母仍在

[3.3.5 B46][alb]在有限原零场铁磁图、原适配 q_i F_i≤w_i 下，
实际观测 h_i=v_i sigma_i+sqrt(v_i)Z_i、v_i=tq_i。
a_i=|h_i| 的 product law gamma_t 独立于**整个**原物理样本。
给定 a 与 sigma，符号 epsilon_i 是耦合 a_i 的添叶自旋。
求和叶保持原物理先验；实际符号边际却为 2^{-|I|}P(epsilon;theta)，
theta_i=tanh a_i，不是独立公平符号。

原 pair 删除 likelihood 精确为
\[
 R_C^2=b_C P_C^2/P^2,\qquad
 E_{\rm actual}[R_C^2R_D^2H\mid a]
 =\frac{b_Cb_D}{2^{|I|}}
   \sum_\epsilon \frac{P_C^2P_D^2}{P^3}H(a\epsilon).
\]
外域分子、三次逆分母及同一个实际输出全保留。
归一化 pair law 的幅值边际为 N_CD(a) gamma_t/ Zfrak_CD；
不能将 gamma_t 下的标量估计直接放到这个 tilted law。

**未条件化零场**添叶 current 的每条叶边只能为偶整数，
两 current union 占据概率 theta_i²，独立于物理 current。
移除叶及对剩余叶求和后，原物理分量、删除、B_C、Gram 标记和 Pi0 投影均保持。
条件化观测叶符号以后原 likelihood 重新出现，不消去 P^{-3}。

全有限 v≥0 的解析比较为
\[
 p(v)=E\tanh^2H_v\le1-e^{-v}\le\tanh v\le v,\qquad
 \operatorname{atanh}p(v)\le v,
\]
\[
 p(v)^2\le p_2(v)=E\tanh^4H_v\le\min\{p(v),3v^2\}.
\]
两个 lift 共用幅值，同位置双占据为 p2>p²（v>0），不可独立化。
辅助双层未归一化分子确实给 j_i=atanh p_i≤tq_i 及算子预算，
自身 partition mass 可以随独立块重复数指数增长。真实 r 副本仍保留
P^{1-r}；四副本局部四体项为 p2，不是 p²。

B45 的边/三角块图原平均 L(t)≤1 在报告中明确继续有效；
B46 并未用其作为 ALB 前件，也未把它扩展到三维一般多连通块。
原实际加权 pair 费用、moving H_C 和完整四阶相对上界仍未付。

## 8. WB/SQ/PV：同法 open-pin association、固定 square 基线与局域投影

[3.3.6 B28][wb]有三份不同结论，报告均记载一份完整非作者 PASS 和作者接受。

**WB。** 两份独立零场物理自旋 q=(sigma−sigma')/2、
t=(sigma+sigma')/2、D={q≠0}，两色 eligible blue coins 为1−e^{-4J}。
mixed order 增加 D 与 q-blue，减少 t-blue。
兼容有限 membership 与正参数 open-edge pins 下有 association；
q-increasing 与 t-increasing observable 反相关。
报告完整保留 pinned domain posterior 的两个约束 partition functions、
domain log-supermodularity、条件 FK kernels 及真实有限 normalizers。
临界无限 free-state 用正 pin 概率和 bounded-cylinder passage 延伸。

这是同一物理 law 的条件事件比较，不是任意改变原 exterior coupling 的单调性。
closed-edge pins 不在范围内；既有 finite closed-middle-edge 负条件 covariance
仍保留，单一有限反例也不独自决定无限临界 strong FKG。

**SQ。** uniform four-cycle S 的四个顶点可同时连接任意有限零场铁磁 exterior。
非负源支撑在 S，actual native free graph D∩S 使用2J，则
\[
 E_{\rho_H}F_S\ge \tfrac12 C^{\mathrm f}_{S,J}.
\]
报告保留实际 exterior multiplier 的平方 psi(sigma)psi(sigma')，
完整64个 ordered even-even coefficient tests，以及 opposite-pair kernel
的负 all-four correction。它是与 free-square 固定基线比较，
不是两个非平凡 exteriors 之间单调，也不是 arbitrary growing core 定理。
固定临界 plaquette passage 和另依 GS 的 full-domain loss corollary 已分开。

**PV。** 在同网格一正源 M0 前件及原归一化下，fixed physical plane patch
的 mixed-degree squarefree polynomials（diameter≤r）满足
\[
 |\operatorname{Cov}(B_a,W)|/\sqrt{\operatorname{Var}W}
 \le C\mathfrak M^2(q_a^2/a)\Gamma_{\beta_c}(r),
\]
\[
 \Gamma_\beta(r)=(3r+2)n_r(n_r-1)e^{6\beta n_r}2^{(n_r-1)/2},
 \quad n_r=(2r+1)^2.
\]
隐藏常数和小 mesh 阈值独立于有限 r，故 log Gamma=
(24beta+2log2)r²+O_beta(r+log(r+1))。
**另假设题定纯幂与 Delta>1/2** 时，r_a=o(sqrt(log(1/a))) 允许整类衰减；
指数和 M0 本身未被证明。

这控制 actual ordinary-L2 空间的投影 Pi v，其中
v=E[B_a−EB_a|all plane spins]；若 d=dist(v,local polynomial space)，
0≤||v||²−d²=||Pi v||²≤epsilon²。
逐 mesh 有限维 density 不给 d_a→0，也不控制完整 plane predictor。
ordinary L2 与 OS norm 的方向不能反转；同 OS 范数 Ward/virial 逼近 OS40
仍未付。报告中 SQ 两处展示字符异常没有改变本轮读取对象；
本轮未通过重写远端或猜一个新版本“修复”它。

## 9. SOR：同源网络替换成本，没有找到反向比较反例

[3.3.9 B22][sor]固定同一个非负源 w、原 ordered pair prior，
每份样本一条 sourced current 加一条独立 vacuum，完整正支撑根分量K；
第二份独立样本用同一源律。I=P(K intersects K')、
delta=−kappa4(M)/(2V²)，已有 delta≤I，反向 I≤Cdelta 尚非任意图定理。

二端口网络替换要求不同内部不交且**内部源严格为零**，
q_e=G_network(u,v)=tanh J_e 匹配粗边。
报告保留粗顶点完整自旋律、全部源矩、ordered prior 和完整分量粗投影律。
网络内两个独立双真空根，在各自不连另一端口的条件下交叠概率alpha_e，
支付精确增量
\[
 I_{\widetilde H}=I_H+
 \sum_{A\cap B=\varnothing}Q_H(A)Q_H(B)
 [1-\prod_{e\in E(A,B)}(1-\alpha_e)].
\]
全部跨边及原分量权都保留。若所有正传输q_e≥q0>0，则
\[
 I_{\widetilde H}\le\delta+q_0^{-2}(I_H-\delta).
\]
它传递一个已另证的粗图反向常数，不产生任意粗图常数。

路径网络有显式 alpha_path=P[s−(1−P)]/(1−P)²、
P=q²、s=sum(1−t_j²)，并有alpha_path/q≤1。
单端口无源装饰也不能构造 alpha/q 发散。若未来找到真正网络族
alpha_B/q_B→∞，报告的弱耦合增长完全图能把它转成同源 I/delta→∞；
**实际网络族尚未找到，此为条件机制，不是已有反例。**

割点拼接 raw R=V²(I−delta) 可精确相加，
但有源分支比较仍付(C−1)(m−1)F⁴/V²。
想用D−F_v⁴无代价支付raw余项的强化，已在固定传输单边、不平衡源下失败。
该失败不否定森林旧界或原CO1。
原完整Gaussian每个格点正源、固定beta_c最近邻图不能直接应用无源内部替换，
也无已付源删除/恢复估计将此转成原模型。

## 10. PL：全部固定局域平面函数仍不能支付宏观正响应

[3.3.10 B18][pl]先对同一有限耦合三维 NN 规格的任意 Gibbs 态，
用锚点分色、有限块条件独立和真实 conditional finite energy，证明
整个 signed mixed polynomial
W=alpha_empty+sum_A alpha_A sigma_A（diam_infty A≤r固定）的方差下界
\[
 \operatorname{Var}W\ge
 (3r+2)^{-2}e^{-12\beta(2r+1)^2}\sum_A\alpha_A^2.
\]
不先删反项、不把各次数方差相加；约简重复标签后合并相同集合。
临界偶自旋响应用两次准确 M12 递推，保留应减的配对项，
而非从一个最终 Wick 上界任意减项。
同网格原 M0 下两个分离体源的普通方差标准化响应
≤C_r Mfrak² q_a²/a；题定幂和Delta>1/2时趋零。
fixed r 的局域函数有有限Walsh展开，因此全类覆盖。
它不控制非局域稠密探针、完整plane predictor或原三维OS/stress范数。

报告还记录原 native-capacity 的未成功能量尝试：
augmented 二访可给 native **未归一化**energy 上界，
但除随机native源质量平方还缺质量下界。
已付 augmented 一访质量不能换成native分母。
普通穿越路径在额外G≈|x|^{-p}、p>1时只有N^{-1} energy，
不达所需N^{-p}。目标仍是
E_native Cap_G(F;S)≥cV，未被本报告支付。

其关于ordinary-blue显式半径和primary临界/维数范围的定点接收
属于报告作者的实际阅读；本轮只读报告，不计新primary查读或穷尽文献排除。

## 11. 对本 unit 的后置路线判断、原题与执行边界

上述前进改变了若干局部接口：P64现有真正原observer最优能量upper；
HF现有较宽真实free-box增耦合窗口；WB现有合适mixed-order的open-pin关联；
SQ现有任意四端exterior的fixed-square基线。应保留这些已报告的改进。
EIV/GCV同时说明“未选中偶方差”“完整colored方差”“实际selected正响应”
之间仍要有准确的law与成本桥，不能用一个量的极限替代另一个。

本 unit PT/RT/PB/SL 的对象则是原history与新鲜普通FK前缀，
其条件未来、方差停时、响应Palm和pin预算保持各自范围。
colored law、实际current共同损失、磁输出、未条件化添叶lift、
native奇边几何均不因它们来自Ising就自动相同。
本记录没有建立这些新换律或组合定理，没有倒填新结果为已有冻结前件。

截至固定f448，**本unit完整远端子树与d771完全相同**。
这说明此范围内没有别人写入本unit，不说明任何旧后台已停止，也不决定随后main。
root的后续发布父与完整回读另核；本摄取不作提交成功声明。

原题仍要求同一固定c>0、Delta∈(1/2,1)、全部正实mesh无子列的
strong S'唯一非零场、全部实Schwartz混合矩、非Gaussian、完整scalar OS/聚类、
离对角光滑核、单位二点幅度与全部有限像Möbius/SCT协变。
十报告没有闭合这些联合要求或给规定模型的精确否定。
报告里各种同族假设、可能消失幅度、有限图或辅助网络结论均不能代替它。

本轮GitHub plugin只读访问正常，没有访问/写入错误、缓存清理或连接修改。
未发论坛、未提交、未修改其他unit、共享文件或冻结数学正文。
Python仅经uv run核实际返回文本的bytes/LF/SHA256/Git blob；没有数学程序、
模拟、符号枚举、旧checker或形式证明器运行。新写的正式文件仅为本记录。

[pin]: https://github.com/TheorySwampland/ising-model/commit/f448e5b75fcc51c72009b23e40c09a26c3532a05
[base]: https://github.com/TheorySwampland/ising-model/commit/d7713db95404c390b69b6c474307a1be682eceeb
[p64]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/continuation-p64-prediction-at-weak-observation-strength-2026-10-12.md
[hf]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/output/batch107-report.md
[acw]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-actual-attachment-cost-and-whole-pool-variance-2026-10-12.md
[eiv]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-even-overlap-variance-and-original-four-mark-cost-2026-10-12.md
[gcv]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-curie-weiss-gaussian-and-colored-fk-variance-gap-2026-10-12.md
[ac]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/output/batch-44.md
[alb]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/output/batch-46.md
[wb]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/batch-28.md
[sor]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/output/batch-22.md
[pl]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-18.md

