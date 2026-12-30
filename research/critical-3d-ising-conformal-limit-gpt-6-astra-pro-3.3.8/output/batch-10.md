# Ising 3.3.8：第十批——多尺度幅度判据、根速度与实际查询中的强接触 score

日期：2026-10-09 UTC。综合：**root / Lacia**。
本批四条原创主稿均已通过完整非作者审查；本综合稿及下述两条组合推论
另交汇总审查。提交身份与远端读回放在独立发布回执，不改写冻结证明。

**完整原题仍未证明，也未被反驳。** 本批取得四组原模型估计：
同时辨识任意多个分离尺度并保留纯幂幅度的原充要判据；定量比较根方差
质量与正源新增方差的分配；把实际固定次数查询中的接触投影从弱条件
均值升级为强 L² score；以及计算真实磁倾斜下的局部耗散并控制多次
heat-bath 更新。仍缺少的是使有符号居中尺度积分 Cauchy、阻止根质量
全部退化、并选择全序列场律的原模型信息。

## 1. 题面、原状态与本批定位

原目标继续是

\[
 \Phi_a(f)=c_\sigma a^{3-\Delta_\sigma}
          \sum_{x\in\mathbb Z^3}\sigma_x f(ax),
 \qquad \Delta_\sigma\in(1/2,1),\quad c_\sigma>0,
\]

其中指数和常数一经选定便固定，允许的归一化不含额外缓慢变化因子。
原状态保持为三维最近邻、单位耦合、临界逆温度、零场的无限体积自由
Ising 状态。所有实网格 a→0、强 S′ 分布律、每个固定有限实 Schwartz
混合矩、非高斯见证、完整 scalar OS 条件及簇性质、分离点光滑核与
标准二点函数、所有有限像 Möbius 变换（含特殊共形变换）均未放宽。
完整输入见 [problem.md](../input/problem.md) 和
[ENTRY.md](../ENTRY.md)。

本批采用的 Γ_L 和 Gaussian 源自身标准差 A_c(L) 都是分析用量，
尚未被识别为题面所要求的固定纯幂。尤其，两个量虽然一致可比，
并不因此有收敛的比值。

| 分支 | 本批新结果 | 完整证明与非作者审查 |
| --- | --- | --- |
| AR：amplitude10 | 任意多个分离尺度的联合 Y/DY 响应；最大尺度阶的总查询；历史 nuisance 的可积损失与带端点幅度判据 | [AR1–AR43](../work/amplitude-response-batch-10.md)；[contact10 审查](../msg/review-amplitude-response-batch-10.md) |
| SV：velocity10 | 根指标质量与正源速度的双向定量估计；极限测度互相绝对连续；第一根对数代价与固定比例窗传播 | [SV1–SV40](../work/source-velocity-batch-10.md)；[root 审查](../msg/review-source-velocity-batch-10.md) |
| QS：root | 实际固定整数查询的强 L² 接触投影；相邻计数公式；精确 Fisher 极限及同尺度消失噪声窗口 | [QS1–QS47](../work/query-score-batch-10.md)；[velocity10 审查](../msg/review-query-score-batch-10.md) |
| CT：contact10 | 任意小真实源差的微观范数与局部接触系数；已知 anchor 的多步 heat-bath 保持；快接触谱层 | [CT1–CT40](../work/contact-response-batch-10.md)；[amplitude10 审查](../msg/review-contact-response-batch-10.md) |

四支都先冻结自己的原创证明，再开展交叉审查。root 对 AR、CT 的完整
主稿和全部正式审查作汇总读取；这不增加原定的独立审查票数。
新数学程序为零，旧 checker 重跑为零；证明依据是解析推导与明确范围
的来源核对，文件哈希检查仅负责对象身份。

## 2. 最接近初始优先项的进展：历史 nuisance 不再累积吞掉当前幅度响应

固定真实中心 c，令

\[
 g_{L,c}(x)=e^{-|x-c|^2/L^2},\quad
 A_c(L)^2=E_0S_{g_{L,c}}^2,\quad
 Y_{L,c}=S_{g_{L,c}}/A_c(L),\quad Z_{L,c}=D Y_{L,c},
 \qquad D=L\partial_L.
\]

上一批已证 EY²=1、EYZ=0 和
\(0<s_*\le s_c(\log L)=EZ^2\le s^*\)。
已有全比例 H 界和高斯加宽给出所有 Y/Z 混合系数的绝对协方差包络。
其中半次幂重叠衰减是 3.3.2 的 SG3 已有结论，本批明确归功；
新增量在于把严格正的当前伸缩方差与整个分离尺度族同时结合。

### 2.1 任意多个尺度的联合响应

若尺度带 \([R_j,bR_j]\) 足够几何分离，
\(L_j\in[R_j,bR_j]\)，则对任意有限指标集合 I，

\[
 c\sum_{j\in I}(u_j^2+v_j^2)
 \le E_0\!\left[\sum_{j\in I}(u_jY_{L_j}+v_jZ_{L_j})\right]^2
 \le C\sum_{j\in I}(u_j^2+v_j^2).
 \tag{B10.1}
\]

常数不随 |I| 增长。证明用每个对角块 diag(1,s_j) 的正下界，
并把非对角块的半次幂衰减按行求和；既没有独立尺度假设，也没有
对任意比例的晶格余项作未支付的微分。

在 \(\|\theta\|_{\ell^2}\le A_0\) 的真实磁族
\(d\mu_{\theta,t}\propto
\exp(\sum_j\theta_jY_{e^{t_j}})d\mu_0\) 上，DSS 的逐项相关上界
与自旋翻转的双副本下界给出

\[
 I_{\theta,t}^{\rm full}(\dot\theta,\dot t)
 \asymp_{A_0}
 \sum_j\bigl(\dot\theta_j^2+\theta_j^2\dot t_j^2\bigr).
 \tag{B10.2}
\]

把所有其他幅度及伸缩方向同时消去后，当前物理尺度信息仍与
\(\theta_j^2\) 同阶。当前幅度为零时，物理尺度信息也为零。
无限 ℓ² 系数的扩展通过原概率空间上的 L² 随机变量及 L¹ 密度极限
定义，没有把一个可能不属于晶格 ℓ¹ 的场直接塞入 DLR。

### 2.2 相对误差与整段历史的查询量

对同一组尺度带内两个端点，设

\[
 q_j=E_0(\theta_jY_{L_j}-\eta_jY_{M_j})^2.
\]

每个差先按自身 \(\sqrt{q_j}\) 归一化，得到共同高斯系数包络；
因此联合差的方差与 \(\sum q_j\) 同阶。两个实际磁律的双向 KL、
Hellinger 平方、TV 分别与 \(\sum q_j,\sum q_j,\sqrt{\sum q_j}\)
同阶，即使各个尺度差同时任意快趋零也成立。

每一带使用一组与未知参数无关的原位置查询。取
\(\nu(R)=R^3/H(R)\asymp n_*(R)=R^3/\chi_R\)，则实际记录的信息损失满足

\[
 0\le D(P_h\Vert P_k)-D(P_h^U\Vert P_k^U)
 \le C\sum_j\epsilon_jq_j,\qquad \epsilon_j=\nu(R_j)/N_j.
 \tag{B10.3}
\]

重复位置取同一个原自旋；独立的是给定整个自旋配置后的采样位置。
用一次端点比例界
\(\nu(L)/\nu(M)\le C L/M\)，几何求和给出

\[
 N_j=\lceil K\nu(R_j)\rceil
 \quad\Longrightarrow\quad
 \sum_jN_j\le C\,n_*(R_{\max})=O(R_{\max}^{5/3}).
 \tag{B10.4}
\]

这保留整段有限分离尺度磁实验的距离和 Fisher 阶。大固定倍数保留的是
度量；这里没有声称每个场分量在该固定倍数下都以趋零误差重构。

### 2.3 历史投影后的纯幂充要判据

设所有被剔除的旧尺度彼此足够分离，并位于当前尺度 Le^−g 以下。
同时剔除当前幅度与全部旧幅度、旧伸缩方向，记所得零强度物理
Fisher 密度为 \(j_{\mathcal P}^U(L)\)。新估计是

\[
 0\le s_c(\log L)-j_{\mathcal P}^U(L)
 \le C\bigl(e^{-g}+\epsilon_{\rm current}\bigr).
 \tag{B10.5}
\]

过去每一组记录只需统一小误差；右端没有把它们逐个相加。
关键是完整条件残差矩阵 E≥0 给出

\[
 \|E_{N0}\|^2\le E_{00}\|E_{NN}\|_{\rm op},
\]

随后在同一个 Schur 补中计算全部 nuisance 的损失。
对实际物理 Fisher 的零强度解释，先固定有限旧尺度集合并给旧模式
非零幅度，再让共同强度趋零；未交换这个极限与无限尺度积分。

在倍增带 R_j=2^jR_0 上，留出
\(g_j\asymp p\log(2+j)\)，取
\(N_j\asymp\nu(R_j)(1+j)^p\)，p>1。
原位置记录可嵌套，得到

\[
 0\le s_c(t)-j_{\rm hist}(t)\le C(1+j)^{-p}
 \quad(t\hbox{ 在第 }j\hbox{ 带}),\qquad
 \int^\infty(s_c-j_{\rm hist})\,dt<\infty,
 \tag{B10.6}
\]

总查询仍是 \(O(L^{5/3}(\log L)^p)=o(L^3)\)。
所投影的是带有增长间隔的几何分离过去集合；没有覆盖全部稠密过去尺度。

因此，对任意候选指数 \(\kappa_{\rm amp}\)，

\[
 \boxed{
 \frac{A_c(L)}{L^{\kappa_{\rm amp}}}\longrightarrow A_\infty\in(0,\infty)
 \ \Longleftrightarrow\
 \int_{t_0}^{T}[j_{\rm hist}(t)-(3-\kappa_{\rm amp})]dt
 \text{ 有有限极限}.}
 \tag{B10.7}
\]

其原始恒等式仍保留斜率端点：

\[
 \int_{t_0}^{T}[s_c(t)-(3-\kappa_{\rm amp})]dt
 =-[b(T)-b(t_0)]+\tfrac12[k_c(T)-k_c(t_0)]
   +\int_{t_0}^{T}e_c(t)dt,
\]
\[
 b(t)=\log A_c(e^t)-\kappa_{\rm amp}t,\quad
 k_c=\partial_t\log A_c(e^t),\quad e_c\in L^1(dt).
 \tag{B10.8}
\]

**本批支付的是历史投影和实际记录不破坏这个判据。右侧居中积分本身的
收敛仍未证明。** 两点假设允许的旧振荡幅度比较仍有效；正 Fisher 下界
不能提供这个有符号 Cauchy 估计。[证明 AR33–AR43](../work/amplitude-response-batch-10.md)

## 3. 根的方差质量与新增方差流向被定量联系起来

这里沿用 RD09 的固定参考 Γ_L，而非把每个 Gaussian 源重新置为方差一。
对 bare roots \(r_j(g_L)\)，定义

\[
 \lambda_j=r_j/\Gamma_L^2,\qquad
 b_j=\partial_{\log L}r_j/\Gamma_L^2\ge0,\qquad
 m_w=\sum_jw_j\lambda_j,\quad b_w=\sum_jw_jb_j.
\]

权重 \(0\le w_j\le1\) 可为任意固定根指标权重。正差商的逐坐标收敛和
完整总和收敛先给出 ℓ¹ 导数，才允许在同一个满测度时间集合中同时处理
所有权重；根重数与无穷尾均保留。

新估计为

\[
 \boxed{
 c(m_w-CL^{-3})_+^{5/3}
 \le b_w
 \le C m_w\log(M/m_w).}
 \tag{B10.9}
\]

上界把高斯物理导数 \(2|u|^2g\) 分成半径 R 内的 \(2R^2g\)
和指数小的原协方差尾；优化 R²≈log(1/m_w)。
下界把半径 ρ 小球中的源除去，以原平移一致卷积估计支付
\(C(\rho^3+L^{-3})\)，优化 ρ³≈m_w。
不能丢掉小于一个晶格间距时的 \(L^{-3}\) 修正。

取全体根，得到新增总方差速度 B 的统一正下界。归一化为
根方差概率 Π 和正源速度概率 Ω 后，对所有实 L、中心和 Borel
\(0\le f\le1\)，

\[
 c(\Pi_L(f)-CL^{-3})_+^{5/3}
 \le\Omega_L(f)
 \le C\Pi_L(f)\log\frac e{\Pi_L(f)}.
 \tag{B10.10}
\]

每个有限尺度有 Ω≪Π，且 \(d\Omega/d\Pi\) 在 Π 下有一致指数矩。
任何 L→∞ 的联合弱极限中，Π∞ 与 Ω∞ **互相绝对连续**；
逆密度属于 \(L^q(\Omega_\infty)\)，1≤q<5/2。
有限尺度的反向绝对连续没有从带修正的不等式中推出。

### 3.1 对实际跨尺度变化的改进

归一化根质量满足带有实际归一化斜率的 Osgood 型微分不等式。
结合已有有限尺度第一根下界，得到

\[
 \left|\log\frac{\lambda_1(M,c)}{\lambda_1(L,c)}\right|
 \le C(1+\log L)\log(M/L),\qquad L\le M\le2L .
 \tag{B10.11}
\]

上一批相应代价为 \(CL^{5/3}\log(M/L)\)。
新的代价仍增长，不能直接求和成全序列 Cauchy 估计。

更有判别力的是：对任意固定 b>1，

\[
 \delta(L_n,c_n)\to0
 \ \Longrightarrow\
 \sup_{L_n/b\le M\le bL_n}\delta(M,c_n)\to0,
 \qquad \delta=-\kappa_4(S_{g_{L,c}}/\Gamma_L).
 \tag{B10.12}
\]

中心在每个窗口内固定，窗口之间可变。
这是原 Gaussian 单边缘的退化传播，保留真实方差
\(E(S_g/\Gamma)^2\)；不是全部场联合高斯的结论。

### 3.2 原正源响应的缺口成为忠实判据

对 RD09 的真实源响应 resolvent
\(\mathcal R_L(u)=\int(1+u\lambda)^{-1}\Omega_L(d\lambda)\)，固定 u>0，

\[
 c_u(\delta-CL^{-3})_+^{5/3}
 \le1-\mathcal R_L(u)
 \le C_u\delta\log(C_u/\delta).
 \tag{B10.13}
\]

故缺口趋零与第四缺陷趋零等价；两种统一正下界也等价。
**目前两种正下界都未得到。** Π∞ 与 Ω∞ 可以一起集中到零点。
这一等价把候选响应证书与原非高斯缺陷连接起来，却没有支付证书本身。
[证明 SV11–SV40](../work/source-velocity-batch-10.md)

## 4. 实际固定次数查询已经给出强接触 score

本节采用固定非负参考 ψ 或固定 Gaussian \(e^{-|u|^2}\) 的自身
方差归一化。令

\[
 X=b\sum_xw_x\sigma_x,\quad EX^2=1,\quad
 B=b\sum_xw_x,\quad
 T=\frac{\sum_xw_xD_x}{\kappa_{\rm DLR}b\sum_xw_x^2},
\]
\[
 D_x=\sigma_x-\tanh(\beta_c\sum_{y\sim x}\sigma_y),\qquad
 \kappa_{\rm DLR}=E_0\operatorname{sech}^2
       (\beta_c\sum_{y\sim0}\sigma_y).
\]

独立抽 N 个位置，概率与 w_x 成比例，同一位置始终返回同一原自旋：

\[
 Z_N=\frac BN\sum_{i=1}^N\sigma_{J_i},\qquad
 Q_N=E[T\mid Z_N],\quad v_N=B^2/N.
\]

条件于 X=x，成功次数严格服从 Bin(N,(1+x/B)/2)。这个实际核满足

\[
 \sum_k\frac{K_{x+s}(k)K_{x+t}(k)}{K_x(k)}
       =\left(1+\frac{st}{B^2-x^2}\right)^N.
 \tag{B10.14}
\]

微分两次给出精确加权导数范数。结合局部条件方差自平均、原源的
亚高斯尾和光滑截断，支付 X=±B 的退化端点与完整二阶余项，得到

\[
 \left\|Q_N-\frac1{v_N}E[Z_N-X\mid Z_N]\right\|_2
 \le C\sqrt{\chi_L/L^3}
 \le CL^{-1/2}
 \tag{B10.15}
\]

只要 v_N 保持在一个固定正紧区间。
此处使用的自平均输入是上一批已经支付的较弱界，不导入 peer 更强的
even-local 衰减定理。

沿任意 \(X_{L_j}\Rightarrow X_\infty\)、\(v_{N_j}\to v_0>0\)，
原查询噪声极限为独立 Gaussian，\(Z_\infty=X_\infty+\sqrt{v_0}G\)。
若 p∞ 是其密度、s∞=−p∞′/p∞，则

\[
 \boxed{
 \|Q_{N_j}-s_\infty(Z_{N_j})\|_2\to0,\qquad
 E Q_{N_j}^2\to I(p_\infty),\quad
 \frac1{1+v_0}\le I(p_\infty)\le\frac1{v_0}.}
 \tag{B10.16}
\]

证明额外支付了原二项核的局部 Fourier 极限、后验分母、R_N 的统一
四阶矩和 s∞ 的线性增长，未从弱收敛直接推条件期望收敛。
上一批只识别 \(E[Q_\infty\mid Z_\infty]\)；现在每个联合极限中
\(Q_\infty=s_\infty(Z_\infty)\) 几乎处处成立，并有精确二阶矩极限。
没有从 L² 估计推 Q_N 的全部高阶矩。

### 4.1 两个可接续的有限尺度接口

首先，R_N 可直接由同一源在相邻整数 N、N+1 下的成功次数概率给出：

\[
 R_N(z_k)=\frac2B\left[
 k-\frac{N(k+1)}{N+1}\frac{p_{N+1,k+1}}{p_{N,k}}\right].
 \tag{B10.17}
\]

这里使用成功次数指标；两个物理 Z 网格不同。
这是律层面的恒等式，没有声称一个记录便可免费估计这些未知概率。

其次，QS10 的完整 v 依赖允许
\(v_N\le v_+\)、\(N=o(B^4)\) 时强同尺度误差仍趋零。
例如 \(N=\lceil B^2\log(2+L)\rceil=O(L^{5/3}\log L)\)
给出逐渐消失的实际采样噪声。这没有识别未平滑场的密度或 score，
B10.16 的密度极限仍要求 v_0>0。

QS43 还给出所有实尺度下对当前 Gaussian 比较 score 函数的强逼近；
该函数依赖 L，并未证明它收敛到唯一函数。
[证明 QS10–QS47](../work/query-score-batch-10.md)

## 5. 真实局部耗散的尺度被付清，同时排除一个错误闭合

对同一固定比例窗内真实磁源
\(h=\theta g_L/A(L)\)、\(k=\eta g_M/A(M)\)，设

\[
 Q=E_0S_{h-k}^2,\qquad d_2=\sum_x(h_x-k_x)^2 .
\]

对任意小的源差，包括远小于任意预定晶格误差的尺度差，证明了

\[
                         d_2\asymp Q/\chi_R.
 \tag{B10.18}
\]

证明在归一化的 Gaussian 差商族上作一致 Riemann 求和，不以固定
绝对误差相减。这给后续带有 \((h-k)^2\) 权的局部平均提供真实下界。

在每个端点自己的磁律下，
\(D_x^h=\sigma_x-\tanh(\ell_x+h_x)\) 是匹配的 DLR 残差。
局部 secant 的系数在 L² 中趋向 \(\kappa_{\rm DLR}\)，相对误差
\(O(R^{-1/2})\)，并随真实差的平方一起缩小。

### 5.1 精确系数与多次更新

把偶、奇两个单子格的 conditional KL 损失都在**同一个初始 μ_h**
下计算，其和为

\[
 \mathcal D_{\mathcal E}(h\Vert k)+\mathcal D_{\mathcal O}(h\Vert k)
 =\frac{\kappa_{\rm DLR}}2d_2
    +O((\epsilon_R+\rho_R)d_2).
 \tag{B10.19}
\]

这个和不是连续偶、奇两次更新后的总熵损失。正式审查专门要求并已落实
这一措辞修正，数学公式未变。

对以固定已知 k 为平衡律的随机子格 heat-bath 核
\(K_k=(P_{\mathcal E}^k+P_{\mathcal O}^k)/2\)，平方根似然能量为

\[
 \mathcal E_k\!\left(\sqrt{d\mu_h/d\mu_k}\right)
 =\frac{\kappa_{\rm DLR}}8d_2+O(R^{-1/2}d_2),
 \qquad \mathcal E_k\le d_2/8.
 \tag{B10.20}
\]

用平稳可逆路径和 \(1-s^n\le n(1-s)\)，得到全部整数 n≥0 的

\[
 \mathsf h(\mu_h,\mu_hK_k^n)^2
 \le n\mathcal E_k\le C(n/\chi_R)Q.
 \tag{B10.21}
\]

对 \(n\le c\chi_R\) 的小固定倍数，同一已知 anchor 的全部备选 h
经同一个核更新后，与 μ_k 的双向 KL、Hellinger 平方和 TV 仍保持
Q、Q、√Q 的阶。中间更新律不必继续属于磁倾斜族。
这里的时间计数是整子格更新，不能当作单自旋查询数或物理尺度时间。

### 5.2 快接触谱层不能充当 Lee–Yang 根缺口

零场核满足精确公式
\((I-K_0)S_a=\frac12\sum_xa_xD_x\)。
已有严格正接触系数 s_D 给出 Gaussian 块热浴谱的前两矩：

\[
 m_1\asymp\chi_L^{-1},\qquad
 \frac{m_2}{m_1}=\frac{s_D}{2\kappa_{\rm DLR}}+O(L^{-2})>c.
 \tag{B10.22}
\]

因此原概率谱 ν_L→δ_0，但某个固定正频带的质量恰为
Θ(χ_L^−1)，并承担一部分不消失比例的接触能量。
按频率加权后的概率谱有统一正 resolvent 缺口。

这个测度属于指定 heat-bath 算子，SV 的 Ω 属于磁源伸缩下的
Lee–Yang 根速度。两者没有已证的识别或支配关系。独立自旋比较中，
前者一直有正缺口，块律却趋 Gaussian，说明仅靠这种识别会失败；
比较明确位于另一个温度，不是原临界模型的反例。
[证明 CT9–CT40](../work/contact-response-batch-10.md)

## 6. 本批两条组合推论及完整短证明

### 6.1 正源响应缺口、原第四缺陷与实际记录的 Fisher 超额同步退化

固定中心 0 的 Gaussian 源，记

\[
 A(L)^2=E_0S_{g_L}^2,\quad
 v_L^{\rm src}=A(L)^2/\Gamma_L^2\asymp1,\quad
 Y_L=S_{g_L}/A(L).
\]

区分两种第四缺陷：

\[
 \delta_L=-\kappa_4(S_{g_L}/\Gamma_L),\qquad
 \Delta_4(L)=3-EY_L^4,\qquad
 \delta_L=(v_L^{\rm src})^2\Delta_4(L).
 \tag{B10.23}
\]

对 Y_L 使用 QS 的原优化采样，选择整数
\(N(L)=\lceil B_L^2/v_0\rceil\)，固定 \(v_0>0\)。
设 \(v_L^{\rm obs}=B_L^2/N(L)\to v_0\)，定义非负量

\[
 \mathcal F_L=E Q_{N(L)}^2-
            \frac1{1+v_L^{\rm obs}-N(L)^{-1}}.
 \tag{B10.24}
\]

**组合推论 B10-A。** 对固定 u>0 和任意实尺度序列 L_n→∞，

\[
 \boxed{
 1-\mathcal R_{L_n}(u)\to0
 \quad\Longleftrightarrow\quad
 \Delta_4(L_n)\to0
 \quad\Longleftrightarrow\quad
 \mathcal F_{L_n}\to0.}
 \tag{B10.25}
\]

若这些条件成立，则每个固定 b>1 都有

\[
 \sup_{L_n/b\le M\le bL_n}\mathcal F_M\to0.
 \tag{B10.26}
\]

**证明。** B10.23 和 v_src 的两端常数把 δ→0 与 Δ_4→0 等价。
SV39 给第一对等价，QS47 给第二对等价；两处的方差归一化没有混同。
对窗口，SV35 先给 δ_M 一致趋零，故 Δ_4(M) 也一致趋零。
若 B10.26 失败，选择坏点 M_n 在各窗口内；它仍趋无穷，观测噪声
仍趋 v_0，QS47 随即给 \(\mathcal F_{M_n}\to0\)，矛盾。证毕。

这个推论把两条原模型接口连接起来。它不是新的非高斯正下界，也不是
整个场的 Gaussian 传播；实际采用的是固定 Gaussian 单边缘及特定
标量查询统计量。噪声方差与源方差是两个不同的量。

### 6.2 同一历史记录在真实磁倾斜下仍看不见体积阶局部残差均值

使用 AR38 的同一有限嵌套记录 \(U_{\le j}\)，总查询数
\(N_{\rm tot}\le C L^{5/3}(\log L)^p\)，p>1。
取其当前尺度与 AR37 中分离过去组成的任一有限真实磁源 h；
这不是全部稠密过去的无限磁场。

对固定实 Schwartz f 定义
\[
 W_L^h(f)=L^{-3/2}\sum_xf(x/L)D_x^h.
\]

**组合推论 B10-B。**

\[
 \boxed{
 \left\|E_h[W_L^h(f)\mid U_{\le j}]\right\|_2^2
 \le C\|f\|_\infty^2L^{-4/3}(\log L)^p\longrightarrow0.}
 \tag{B10.27}
\]

**证明。** 在实际 μ_h 下应用 CT19，系数为
\(L^{-3/2}f(x/L)\)。条件方差 \(v_x^h\le1\)，不同查询的个数
不超过 N_tot，故左端至多
\(2L^{-3}\|f\|_\infty^2N_{\rm tot}\)。
代入 AR40 即得。无限系数的 ℓ² 和已有 parity 估计支付其 L²
定义；原查询政策和独立种子均未改变。证毕。

这个同一记录保留 AR 中分离尺度磁实验的响应，同时使上述局部残差的
条件均值消失。没有从小条件均值推出完整条件律独立，也没有宣称这里
新证了白噪声极限或所有原场混合矩。

## 7. 来源、去重与本批失败记录

四条主稿的直接来源、实际完整/部分阅读范围和失败均留在对应作者日志，
统一索引在 [来源账本](../input/batch-10-source-ledger.json)。

本批明确归功的内容包括：

- 3.3.2 的 [sequence-scale-germ.md](https://github.com/TheorySwampland/ising-model/blob/1b13e762a9e22e6ad3301324844fcd07a5fa73c1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/sequence-scale-germ.md)
  已有半次幂 Gaussian 尺度重叠，AR 没有重新标为新指数。
  作者及审查者读到了完整相关证明和对应 review 的实际片段；未声称
  新读了整个文件及其全部祖先。
- 3.3.2 的 [dlr-score-smoothed-projection.md](https://github.com/TheorySwampland/ising-model/blob/1b13e762a9e22e6ad3301324844fcd07a5fa73c1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/dlr-score-smoothed-projection.md)
  已有外加 Gaussian 的全局加权 score 方法。QS 的增量是原二项核、
  端点支付与固定次数实际记录，方法归属保留。
- 其 [gaussian-law-flow-entropy-and-score.md](https://github.com/TheorySwampland/ising-model/blob/1b13e762a9e22e6ad3301324844fcd07a5fa73c1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-law-flow-entropy-and-score.md)
  已指出条件 dilation covariance 的累计贡献。强 score 识别仍不能
  把这个有符号物理项删除。
- 原 DLR 残差的严格接触系数及白噪声结果沿 LE09 保留对 3.3.2 的归功。
  本批 CT 的新谱计算没有重报旧 coercivity/CLT。
- DSS 的 [原始论文](https://arxiv.org/html/2107.09243v3) 按其有限模型、
  任意实场的逐项上界使用；没有升级为 signed-source covariance
  上 Loewner 界，也没有把高温混合结论用于临界。
- QS 的普通二项参数 score/Fisher 公式另与
  [Geyer §7.5](https://www.stat.umn.edu/geyer/5421/notes/likelihood.html)
  核对；本批加权二阶导数和 Fourier 极限由完整正文自行证明。

保留的未成功路线有：以固定正 Fisher 密度代替居中 Cauchy 条件、
忽略固定 guard gap 的无穷时间累计、未经 cutoff 使用二项端点 score、
从弱收敛直接推条件期望强收敛、给分段常数 jitter 密度赋错误的经典
Fisher 信息、将热浴频率缺口认作 Lee–Yang 速度缺口，以及未取得适用
定理的正锥 first-zero 凸性搜索。每项都限定在实际被否决的推理范围；
没有以这些失败宣称原题不可能。

## 8. 下一批的集中目标

新证据把投入集中到两个实质未付项。

**有符号尺度选择。** AR 已证明 growing past 的投影和查询误差可积，
接下来需要在原模型中控制
\(j_{\rm hist}-(3-\kappa_{\rm amp})\) 的有符号增量，
或比较所有尺度同时平移后的实际联合生成函数。
单纯加强正 Gram 下界、局部自平均或度量可辨识性，不能给出该符号。

**非高斯与律选择。** SV 和 QS 已证明响应缺口、第四缺陷和原记录
Fisher 超额的退化等价，并在固定比例窗传播。下一估计需要建立其中
一个不退化机制，或支付根分配与归一化贡献之间的有符号差。
仅证明 Ω 与 Π 同属一个测度类，仍允许二者一起退化。

CT 的局部耗散说明，固定次数热浴更新只改变一个
χ_L^−1 阶的相对量；其正快谱层不能补上前述物理符号。
后续不会无新证据地重做已经完成的 Gaussian 加噪 score、同源 Gram
下界、旧零点下界或白噪声验证。

本批保留全部并发原稿、非作者审查、真实来源范围、失败和精确对象身份。
发布阶段仅追加本 unit 新文件，以完整当前远端树为基础提交并读回；
其他 unit 的同期成果与本地未提交内容继续保留。

