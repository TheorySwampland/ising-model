# 原磁化源的接受删除律、对数相互作用与正响应接口

日期：2026-10-07，第十批。固定最近邻、零场、三维临界自由 Ising 原题。同行单元只读、地位平等。来源固定在 `713d2ff2239603eeda2f7e7d6db992c04ad1352b`；逐文件 blob 和实际读取范围见 [positive-response-source.json](../input/positive-response-source.json)。

本稿选择 3.3.4 的 augmentation-transfer 与 gaussian-linear-heat 主链，全文读取主稿及其独审，独立重建有限完整簇配分函数恒等式及原 Gaussian 源热估计。plain unit 的增强 IIC 无限重叠主稿及独审也全文读取；该结果的抽样律与极限次序不能直接输入原热尺度的两电流连接。其余较长的 plane／history 稿仅按明确范围筛查，不授予全文复核。

本次继续所得是有限图上的精确概率律与熵恒等式：归一接受律、以及原源平均的实际两步删除律，与两独立增强簇律的全变差距离，均恰等于后者的相交概率；原两电流正响应由接受删除历史下的对数配分函数相互作用控制。该接口只需要一个一阶对数矩，但其测度是带实际接受因子的删除历史，不能换成无权独立簇律。随后给同一个原 Gaussian 磁化源、固定热时间的充分条件。

没有证明该对数矩在临界大尺度足够小，也没有把增强 IIC 无限重叠换成原两电流连接。严格非高斯振幅、固定纯幂归一化、唯一极限及特殊共形协变仍未解决。下文 PR1–PR9、PR21–PR27 的基础恒等式归属同行；PR10–PR20、PR28–PR31 是本次在这些准确来源上继续的有限推导与条件接口，不作仓库外优先权主张。PR32 是末节同行 plane-source 结果的范围筛查。

**独立复核：PR1–PR31 已通过作者之外的[完整审查](review-positive-response-transfer.md)。** PR32 及 §6–7 的其他长链按所写的来源筛查范围保留；原 IIC 构造、一般多步历史与 plane 长稿没有因此获得新的全文认证。

## 1. 有限图、原源和完整增强簇

取有限图 H，有限铁磁耦合 k_e≥0，自由边界、零外场。用当前归一化
\[
Z_0(H)=\sum_{\partial n=\varnothing}\prod_e\frac{k_e^{n_e}}{n_e!},\qquad
G_H(x,a)=Z_{x\triangle a}(H)/Z_0(H).
\tag{PR1}
\]
这是自旋配分函数除以 \(2^{|H|}\)；孤立顶点贡献一。删除顶点时删除所有相邻边。固定非零非负源 w，并令
\[
M=\sum_xw_x\sigma_x,\quad F_x=\sum_aw_aG_H(x,a),\quad
V=\mathbb E_HM^2=\sum_xw_xF_x,
\quad \nu(x)=\frac{w_xF_x}{V},\quad
\pi^x(a)=\frac{w_aG_H(x,a)}{F_x}.
\tag{PR2}
\]
V>0；只在 F_x>0 的根使用 \(\pi^x\)。在剩余图 D 上始终保留同一 w 的限制，并把已删根的 F 定义为零。

\(Q_H^x\) 的实验是：按原 \(\pi^x\) 抽 a，取独立的 \(\partial n_1=x\triangle a\)、\(\partial n_2=\varnothing\) 电流，保留 \(n_1+n_2\) 中包含 x 的**完整连通分量** K。重复标记 a=x 时奇偶源相消，但根仍保留。设 \(Q_H=\sum_x\nu(x)Q_H^x\)。两独立 Q 分量共用四条电流，绝不是原四阶连接公式中的两条 sourced 电流。

令 \(c_{x,a}(K)\) 为诱导图 H[K] 内部、边界分别为 \(x\triangle a,\varnothing\)、并使并集连通于完整 K 的两电流原始权重；x 或 a 不在 K 时为零。令 \(c_w^x(K)=\sum_aw_ac_{x,a}(K)\)、\(c_w(K)=\sum_{x,a}w_xw_ac_{x,a}(K)\)。每条跨 K 边的两个计数都为零，外部两条无源电流留下平方配分函数。源配对权重中的 G 又恰好消去第一条电流的 sourced normalizer，故
\[
Q_H^x(K)=\frac{c_w^x(K)Z_0(H\setminus K)^2}{F_xZ_0(H)^2},\qquad
Q_H(K)=\frac{c_w(K)Z_0(H\setminus K)^2}{VZ_0(H)^2}.
\tag{PR3}
\]
这逐项重建了同行 AT3，包括单点零电流和重复源项；不能以诱导图两点函数替代原始的 \(c_{x,a}\)。

## 2. 独立重建相互作用权和物理响应

只对不相交 K,L 定义
\[
W_H(K,L)=\frac{Z_0(H)Z_0(H\setminus(K\cup L))}
 {Z_0(H\setminus K)Z_0(H\setminus L)}.
\tag{PR4}
\]
其值有限、严格正。固定 K，D=H\K，PR3 直接相除得到
\[
\frac{F_y^D}{F_y}Q_D^y(L)
 =\mathbf1_{K\cap L=\varnothing}W_H(K,L)^2Q_H^y(L),\qquad
\frac{V_D}{V}Q_D(L)
 =\mathbf1_{K\cap L=\varnothing}W_H(K,L)^2Q_H(L).
\tag{PR5}
\]
若相应 F 或 V 在 D 为零，左侧表示零次概率，不能先定义不存在的 Q 再乘零。原源固定；新图的端点倾斜由接受因子准确补偿。

对 F_xF_y>0 定义
\[
R_H(x,y)=-\frac{\kappa_{4,H}(M,M,\sigma_x,\sigma_y)}{2F_xF_y},\qquad
\delta_H=-\frac{\kappa_{4,H}(M)}{2V^2}
 =\sum_{x,y}\nu(x)\nu(y)R_H(x,y).
\tag{PR6}
\]
有限 switching 公式使 R 等于原 \(\pi^x(a)\pi^y(b)\) 混合下、边界 \(x\triangle a,y\triangle b\) 的**两条原电流并集**中 x 与 y 相连的概率。因此 \(0\le R\le1\)、\(R(x,x)=1\)、\(0\le\delta\le1\)。重复标记用带索引的四阶恒等式处理。

也可直接在该两电流的物理不连接事件上分解完整 x 分量：内部权重与 \(Q_H^x\) 相同，外部从两 vacuum 改为一条 \(y\triangle b\) 和一条 vacuum，只多出 \(G_D(y,b)/G_H(y,b)\)。乘原 \(\pi^y(b)\) 再求和，得到
\[
1-R_H(x,y)=\mathbb E_{Q_H^x}\frac{F_y^{H\setminus K}}{F_y}
 =\mathbb E_{Q_H^x\otimes Q_H^y}
  [\mathbf1_{K\cap L=\varnothing}W_H(K,L)^2].
\tag{PR7}
\]
这是 AT7 的独立分量推导，物理事件一直在原两条电流中；PR7 右侧才使用增强四电流表示。

PR4 的正性不需要 current support 的 FKG。写 \(U=H\setminus(K\cup L)\)，固定 K,L,U 内部边，将 KU、LU、KL 三组跨边分别乘 s,t,r。令 B_e=σ_aσ_b。对 log Z 作一次线积分及二维矩形差，得到
\[
\begin{split}
\log W_H(K,L)
={}&\int_0^1\sum_{e\in E_{KL}}k_e\langle B_e\rangle_{1,1,r}\,dr\\
&+\int_0^1\!\int_0^1\sum_{e\in E_{KU},f\in E_{LU}}
 k_ek_f\operatorname{Cov}_{s,t,0}(B_e,B_f)\,ds\,dt\ge0.
\end{split}
\tag{PR8}
\]
最后一步逐项用 GKS。所有图在共同顶点集上，孤立内部块的归一化一致。进一步，用 Lebowitz 四点上界和耦合单调性，在任一支配原图两点函数的 \(\overline G\) 下，
\[
\begin{split}
0\le\log W_H(K,L)\le I_H(K,L):={}&
\sum_{\{a,b\}\in E_{KL}}k_{ab}\overline G(a,b)\\
&+\sum_{\substack{\{a,b\}\in E_{KU}\\\{c,d\}\in E_{LU}}}
 k_{ab}k_{cd}[\overline G(a,c)\overline G(b,d)
                 +\overline G(a,d)\overline G(b,c)].
\end{split}
\tag{PR9}
\]
这重建 AT10–AT13。对临界格点诱导子图可取原无限自由态 G；没有对删域或非均匀耦合应用反射正性。PR9 是确定性的相互作用界，还不是随机大簇的统一可积性。

## 3. 实际接受律的全变差和熵：本次有限图继续

取任意确定的根对概率 ρ，支撑于 F_xF_y>0，保留完整记录 (x,y,K,L)。令
\[
\begin{gathered}
P_\rho(dx,dy,dK,dL)=\rho(x,y)Q_H^x(dK)Q_H^y(dL),\\
h_\rho=P_\rho(K\cap L\ne\varnothing),\qquad
r_\rho=\sum_{x,y}\rho(x,y)R_H(x,y),\\
\mu_\rho=\mathbf1_{K\cap L=\varnothing}W_H(K,L)^2P_\rho,\qquad
J_\rho=\int\log W_H(K,L)\,d\mu_\rho.
\end{gathered}
\tag{PR10}
\]
**J 是未归一接受次概率下的积分**。由 PR5、PR7，μ 总质量为 1−r，且它由以下同源实验产生：先按原 ρ 抽 x,y，再按原 \(Q_H^x\) 抽 K；以 \(F_y^{H\setminus K}/F_y\) 接受；接受后按 \(Q_{H\setminus K}^y\) 抽 L。已删 y 或零势通道拒绝。即
\[
J_\rho=\mathbb E_{(x,y)\sim\rho,K\sim Q_H^x}
\left[\frac{F_y^{H\setminus K}}{F_y}
 \mathbb E_{L\sim Q_{H\setminus K}^y}\log W_H(K,L)\right].
\tag{PR11}
\]
被拒通道贡献零。一般相关 ρ 时，这是保留原根记录的接受实验，不是把第二根改抽剩余图 ν。

由于有限图 W 有限且 W≥1，\(0\le r\le h\le1\)，并且
\[
r=1\quad\Longleftrightarrow\quad h=1.
\tag{PR12}
\]
此退化情形 μ=0、J=0，已直接有最大响应；不定义下文归一接受律或其对数比。根重合 x=y 的通道属于这里。任意根混合无需删除对角，因为只要还有正质量的不相交通道，就整体有 r,h<1。

现设 r<1，令 s=1−r、\(\widehat P_\rho=\mu_\rho/s\)。采用 \(\|P-Q\|_{\rm TV}=\sup_A|P(A)-Q(A)|\)。其相对 P 密度在不相交集上为 W²/s≥1，在相交集上为零。因此正负差分别完全位于这两个事件，且负差质量就是 h：
\[
\boxed{\ \|\widehat P_\rho-P_\rho\|_{\rm TV}=h_\rho.\ }
\tag{PR13}
\]
这控制**完整分量及其根记录**。它不随 r 小而自动变小。

把 PR7 的质量等式与不相交概率相减，再改用 μ 积分，得到
\[
h-r=\int(1-W^{-2})\,d\mu
 \le2\int\log W\,d\mu=2J,
\qquad
\boxed{\ r\ge[h-2J]_+.\ }
\tag{PR14}
\]
用的是 \(1-e^{-2u}\le2u\)，u≥0。PR14 也包含 r=h=1，因为此时两侧分别为一和一。

还有准确的熵恒等式。设 \(P_D=P_\rho(\cdot\mid K\cap L=\varnothing)\)，则在 r<1 的范围，h<1 且
\[
\log\frac{d\widehat P_\rho}{dP_D}
 =2\log W+\log\frac{1-h}{1-r}.
\]
积分后得
\[
\boxed{\quad
2J=(1-r)\left\{D_{\rm KL}(\widehat P_\rho\Vert P_D)
              +\log\frac{1-r}{1-h}\right\}.
\quad}
\tag{PR15}
\]
所有量在有限图有限。特别地，若 j=J/(1−r)，则
\[
r\ge1-(1-h)e^{2j},\qquad
2J\ge(1-r)\log\frac{1-r}{1-h}.
\tag{PR16}
\]
右边为负时第一式只是平凡下界。对一列有限实验，若 r→0 且 liminf h≥h₀∈(0,1)，则
\[
\liminf J\ge\tfrac12\log\frac1{1-h_0};
\quad r\to0,\ h\to1\quad\Longrightarrow\quad J\to\infty.
\tag{PR17}
\]
因此若试图把增强重叠和 Gaussian 四阶缺陷同时保持，就必须在真实接受历史的对数相互作用中支付此量。这个结论不假设临界格点已经满足任一增强重叠假设。

### 3.1 原源平均的两步历史与端点独立的差别

取 ρ=ν⊗ν，积分掉根记录后，P=Q_H⊗Q_H，r=δ。令 \(\mathsf P_2\) 为实际顺序实验：K∼Q_H，D=H\K，若 V_D>0 则 L∼Q_D，否则 L 为墓地符号。由 PR5，
\[
\mu(dK,dL)=\frac{V_D}{V}\,\mathsf P_2(dK,dL),\qquad
J^{\rm av}=\mathbb E_{\mathsf P_2}\left[\frac{V_D}{V}\log W_H(K,L)\right].
\tag{PR18}
\]
墓地项定义为零。这里的 V_D/V 不能遗漏，也不能用独立 Q_H 抽 L 后仍称其为真实删除律。δ<1 时，接收因子≤1，故 \(\mathsf P_2\) 与 \(\widehat P\) 共享质量 1−δ 的次概率 μ，给出同行 GI19 的 m=2 特例 \(\|\mathsf P_2-\widehat P\|_{\rm TV}\le\delta\)。

实际顺序律与独立律还满足精确比较。独立律正质量的不相交记录必有 V_D>0；由 PR5，该记录上 \(d\mathsf P_2/d(Q_H\otimes Q_H)=W^2/(V_D/V)\ge1\)。独立律相交时实际律为零，墓地上则独立律为零。因此差测度的负部恰为独立律的相交部分，与 PR13 同理：
\[
\boxed{\quad
\|\mathsf P_2-Q_H\otimes Q_H\|_{\rm TV}=h^{\rm av}.
\quad}
\tag{PR19}
\]
比较空间为有墓地扩充的两个完整分量记录，独立律的墓地概率为零。PR19 不要求 δ<1；若 δ=1，则 h=1，两律奇异。这个加强由独审分支提醒直接支持集比较后共同核算得出。

同行 GI21–GI23 对端点投影确有更强近独立：原端点对分布 \(w_aw_bG_H(a,b)/V\) 的两次独立抽样，与实际两步端点序列的 TV≤δ。PR19 说明该端点结论不能提升为完整分量独立。这与 GI19 的近交换性也不矛盾。此处 GI 的一般 m 论证没有重新全文认证；上述 m=2 的必要比较已由共同次概率直接证明。

由 PR9 还得
\[
J_\rho\le\mathbb E_{\rho,K}\left[
 \frac{F_y^D}{F_y}\mathbb E_{Q_D^y}I_H(K,L)\right].
\tag{PR20}
\]
所以可以尝试在实际接受删除历史下估计确定性 Green 相互作用的一阶矩，不必先获得独立簇律下 W² 的指数矩。但这不是免费省去权重：接受测度相对独立律本身含 W²；目前没有证明 PR20 的右侧小量。

### 3.2 两点图的准确校准

取两个顶点、一条耦合 k>0 的边、w=(1,1)，t=tanh k。直接算得 V=2(1+t)，\(Q(\{1\})=Q(\{2\})=(1-t)/2\)、\(Q(\{1,2\})=t\)。仅有的两个有序不相交记录是两个单点，故
\[
h=1-\frac{(1-t)^2}{2},\quad W=\cosh k=(1-t^2)^{-1/2},\quad
\delta=\frac{1+3t}{2(1+t)},\quad
1-\delta=\frac{1-t}{2(1+t)},\quad
J=(1-\delta)\log\cosh k.
\]
归一接受律正好等于独立律给定不相交，PR15 的 KL 项为零，所以熵下界可以取等号。t=1/2 时 h=7/8、δ=5/6、h−δ=1/24，而 \(2J=\frac16\log(4/3)>1/24\)，与 PR14 一致。此算例只校准归一化和常数，不提供临界大尺度证据。

## 4. 原完整 Gaussian 源的固定热尺度：来源独立核验

以下无限体积自旋量都在原临界自由态，磁化源始终是
\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad N\ge1,\qquad
F_N=G*w_N,\quad V_N=\mathbb E M_N^2,\quad
\psi_N(x)=\sqrt{w_N(x)F_N(x)/V_N}.
\tag{PR21}
\]
N 可以为实数。固定 N 时 w_N∈ℓ¹，所有磁化矩和固定自旋累积量由源截断一致收敛。令 \(L_N(x,y)=-\kappa_4(M_N,M_N,\sigma_x,\sigma_y)/(2V_N)\)。有限图 signed-field DSS Hessian、Lebowitz 和 \(\sigma_x^2=1\) 分别给 L 半正定、逐项非负和对角 \(F_N(x)^2/V_N\)。有限主子矩阵极限仍成立。于是
\[
A_N(x,y)=\sqrt{\frac{w_N(x)w_N(y)}{F_N(x)F_N(y)}}L_N(x,y)
 =\psi_N(x)\psi_N(y)R_N(x,y)
\]
为正的迹类算子，且
\[
\operatorname{Tr}A_N=1,\quad
\langle\psi_N,A_N\psi_N\rangle=\delta_N,\quad
0\le R_N\le1,\quad \operatorname{Tr}A_N^2\le\delta_N.
\tag{PR22}
\]
这里重新核过 Hessian 的指标：固定 x,y 的场方向可有符号，产生其余两个指标上的 PSD；再以非负 w_xw_y 求和，才得到 L 的 PSD。不能由协方差的逐项比较直接宣称任意有符号外场的 Loewner 比较。

固定 \(0\le\chi\le1\)，光滑紧支于 (−2,2)³，在 [−1,1]³ 上为一。令 q_N(x)=χ(x/N)√(w_NF_N)(x)。用边长 L=floor N 的立方块平移分解和 L² 三角不等式，对可求和块上确界的剖面 f，
\[\operatorname{Var}\sum_x f(x/L)\sigma_x
\le\left(\sum_{z\in\mathbb Z^3}\sup_{z+[0,1]^3}|f|\right)^2\Gamma_L^2.\]
将此施于宽度比 L/N∈[1/2,1] 的 Gaussian，并在下界保留一块，得
\[
V_N\asymp\Gamma_L^2\le C N^3\chi_L^{\rm sus},\quad
\mu_{N,\chi}:=\|q_N\|_2^2/V_N\ge\mu_*>0,\quad
\psi_N(x)^2\ge cN^{-3}\quad(\chi(x/N)>0).
\tag{PR23}
\]
最后一步在观察支撑有 w_N≥e⁻⁶，且只取 |z|∞≤L 时 \(F_N(x)\ge e^{-27/2}\chi_L^{\rm sus}\)；上下界中的同一个 susceptibility 消去。因此没有使用未知固定纯幂或规则尺度假设。

在辅助盒 \(\Lambda_N=[-\lceil3N\rceil,\lceil3N\rceil]^3\) 令 H_N=N²Δᴰ（对角为六），K_{N,t}=e⁻ᵗᴴᴺ。它只作用于观察坐标，不把原自旋态换成盒内态。重建 GH 的能量输入如下：令 g_N=√w_N，反三角不等式给
\[
|\sqrt{F_N(x+e)}-\sqrt{F_N(x)}|^2
 \le\sum_zG(z)|g_N(x+e+z)-g_N(x+z)|^2.
\]
Gaussian 梯度平方≤CN⁻²e⁻|x/N|²/4；展开 √(w_NF_N) 的梯度，用较宽 Gaussian 与原 Gaussian 的协方差，再用块方差界与 Cauchy–Schwarz，得到总边能量≤CN⁻²V_N。乘 χ 的误差同阶，故
\[
\langle q_N,H_Nq_N\rangle/V_N\le C_\chi,\qquad
b_N(t):=q_N^TK_{N,t}q_N/V_N\ge\mu_*-C_\chi t.
\tag{PR24}
\]
这一步保持完整 Gaussian 尾，没有用 G 的可求和性。

被杀随机游走热核由全空间 Fourier 积分控制，\(K_{N,t}(x,y)\le CN^{-3}t^{-3/2}\)，包括 N²t<1。结合 PR23，逐项
\[
0\le\chi_xK_{N,t}(x,y)\chi_y
 \le C_\chi t^{-3/2}\psi_N(x)\psi_N(y),\qquad \chi_x=\chi(x/N).
\tag{PR25}
\]
这不是 Loewner 上界。和 A_N 的非负条目相乘求和才得 GH 的线性热估计。

取 t>0。b_N(t)>0，定义概率
\[
\rho_{N,t}(x,y)=\frac{\chi_x\chi_yK_{N,t}(x,y)\psi_N(x)\psi_N(y)}{b_N(t)},
\qquad \nu_N(x)=\psi_N(x)^2.
\tag{PR26}
\]
所有内层 partner 仍按原完整 Gaussian 的 \(w_N(a)G(x,a)/F_N(x)\)，只把**外部观察根**按热概率混合。于是
\[
\begin{gathered}
r_{N,t}:=\sum_{x,y}\rho_{N,t}(x,y)R_N(x,y),\\
b_N(t)r_{N,t}=\operatorname{Tr}(\chi K_{N,t}\chi A_N)
 \le C_\chi t^{-3/2}\delta_N,\qquad
\rho_{N,t}\le\frac{C_\chi t^{-3/2}}{b_N(t)}\nu_N\otimes\nu_N.
\end{gathered}
\tag{PR27}
\]
PR23–PR27 对所有实际 N≥1 有效，常数不含未知临界振幅。

## 5. 不建立无限簇配分商的严格热转接

不得把 PR4 写成无限 IIC 簇的四个无穷配分函数。为定义新接口，固定 N,t，先截断源 \(w_{N,S}=w_N\mathbf1_{[-S,S]^3}\)，再在包含源与观察支撑的自由盒 H_M 上用 PR10。每次的有限根概率按 PR26 的同一公式，由 H_M、w_{N,S} 的 F,V,ψ 及固定辅助 K_{N,t} 计算，并以相应的有限 b 归一。先 M→∞，再 S→∞，N→∞ 最后进行。固定 N 的 ℓ¹ 一致性保证 R、δ、F、V 以及有限观察支撑上的 ρ、b 都按此顺序收敛。

记有限实验所得为 \(h_{N,t;S,M},J_{N,t;S,M}\)，每次 μ 都是 PR11 的**实际根标记接受实验**，并定义扩展实数
\[
h^-_{N,t}=\liminf_{S\to\infty}\liminf_{M\to\infty}h_{N,t;S,M},\qquad
J^+_{N,t}=\limsup_{S\to\infty}\limsup_{M\to\infty}J_{N,t;S,M}.
\tag{PR28}
\]
无须声称全局簇记录或 J 有唯一极限。逐次对 PR14 取上下极限，随后用 PR27，得到实际原源的条件证书
\[
\boxed{\quad
\delta_N\ge c_\chi t^{3/2}b_N(t)
                 [h^-_{N,t}-2J^+_{N,t}]_+ .
\quad}
\tag{PR29}
\]
若 J⁺=+∞，括号按零处理。这个量词写法主动避免无证明地交换无限体积、端点无穷远及观察尺度极限。

还可用原源平均的接受历史预算。定义 \(J^{\rm av,+}_N=\limsup_S\limsup_M J^{\rm av}_{N;S,M}\)，其中每次均按 PR18。有限观察根集上的 F,V 收敛使 PR27 的概率支配在固定 N 的足够大 S、继而足够大 M 上，以至多加倍的常数成立；不要求统一 M/N 或 S/N。PR11 的条件核非负，故
\[
J^+_{N,t}\le\frac{C_\chi t^{-3/2}}{b_N(t)}J^{\rm av,+}_N,\qquad
\boxed{\ \delta_N\ge[c_\chi t^{3/2}b_N(t)h^-_{N,t}
                              -C'_\chi J^{\rm av,+}_N]_+.\ }
\tag{PR30}
\]
证明的支配只作用于原根混合，内部 source、完整分量和 W 仍相同。PR30 没有把 source averaged 删除实验直接冒充相关热根的删除实验。

固定一个 t₀>0 足够小，使 b_N(t₀)≥μ*/2。若在全部充分大 N 上
\[
h^-_{N,t_0}-2J^+_{N,t_0}\ge\varepsilon>0,
\tag{PR31}
\]
则 \(\inf_{N\ge N_0}\delta_N\ge c_\chi t_0^{3/2}\mu_*\varepsilon/2>0\)。只沿一列 N_j 有 PR31 时，只得同一列的见证。允许 t_N↓0 会失去固定正下界，不能略去 t³ᐟ² 因子。

在实际方差或块方差归一化下，\(-\kappa_4(M_N/\sqrt{V_N})=2\delta_N\) 且 \(V_N\asymp\Gamma_{\lfloor N\rfloor}^2\)。因此若 PR31 能证，再结合既有零场 Gaussian pairing 矩包络所给高阶一致可积性，任何该序列的场极限都在 Gaussian 测试上有非零负四累积量。这一步既不固定原题所需纯幂规范，也不证明极限唯一或共形。

反向诊断也应保留：若沿某实际序列 δ_N→0，PR27 只推出固定 t₀ 的 r_{N,t₀}→0。若另能保持相应有限实验的 h≥h₀>0，PR17 强迫它们的 J 至少支付 \(\frac12\log(1/(1-h_0))\)。所以“增强重叠仍正”与“热响应趋 Gaussian”不自相矛盾，它们把困难转移到接受历史的相互作用，而没有自行排除后者。

## 6. 增强 IIC 无限重叠的独立复核及不能跨越的量词

plain unit 的 AO3 是实际三维结果：对任意固定根 x,y，独立的 \((\mu_{x\infty}\otimes\mu_0)\) 与 \((\mu_{y\infty}\otimes\mu_0)\) 所给两个增强完整分量，以概率至少 1/2048 有无穷多个共同顶点。其主稿与 review 全文审查后，核心二阶矩链未发现缺口。准确的依赖与本次核算为：

1. 一目标恒等式 \(\mathbb Q_x(z\in C_x)=G(x,z)\) 使用其既有 augmented-IIC 局部极限来源；本次没有重新认证全部 IIC 构造。所需有限两目标不等式可由完整无源分量分解和 switching 重建，形如 \(G(x,p)P^{xp,0}(x\leftrightarrow z,x\leftrightarrow w)\le G(x,z)G(z,w)G(w,p)+G(x,w)G(w,z)G(z,p)\)。同行保留了重复目标和有限源相消情形。
2. replica 自旋协方差 K(z)=G(z)² 正定；对立方块的 L² 平移铺砌给实际泡图 \(B_{2R}\le512B_R\)。Duminil-Copin–Panis 的实际临界泡图发散定理适用 d=3；本次重新读取一级来源 Theorem 1.8 及其证明，不把猜测幂律当作输入。
3. 临界 Fourier infrared 界在三维给可积谱密度上界 C/|p|²，无额外零点原子。因而对固定位移 h，有 \(\sum_z[G(z-h)-G(z)]^2\le C\|h\|_\infty\)。将 Fourier 因子 \(\min(1,|h|^2|p|^2)\) 分别在 |p|≤1/|h| 和外部积分，准确得到一次 |h| 而非统一位移常数。
4. 对交集计数 X_R，固定 h 时 \(\mathbb EX_R/B_R\to1\)，两目标界和泡图 doubling 给 \(\limsup\mathbb EX_R^2/(\mathbb EX_R)^2\le2048\)。先固定计数阈值 m，再让 R→∞，最后 m→∞，由二阶矩得无穷交集概率下界。该顺序不需要 X_R 的独立增量。

此证明没有给 PR28 所需、根间距为 O(N)、partner 在同一原 Gaussian 源下分布、观察半径 O(N) 的统一 h 下界。固定根局部 IIC 极限不能自动覆盖随 N 移动的根；上述位移误差也随 |h| 增长。更直接地，AO 的两个簇总计四条电流，它只能给物理两电流连接的增强上比较，方向不提供正下界。PR14–PR17 把这个缺少的反向控制具体化为 J。

ADC §3.2 的物理 switching / augmentation 比较，以及附录 A 的两目标界，已直接读一级来源；原公式方向与本稿一致。AO 的结论即使完全通过，仍不能据此宣布 PR31 成立。

## 7. Plane 和顺序删除新稿的有限筛查：为何本批不换源

本节仅记录已读指定段落中的准确接口，不宣称对数十页主稿及历史链作了全文独审。

unit −2 的 plane-vacuum-clearing 是抽两条 vacuum，按独立 plane 标记删去所命中的完整分量，得到 D。其有限恒等式为
\(\mathbb E_{00}G_D(x,y)=G_H(x,y)P^{xy,0}(C_x\cap B=\varnothing)\)。规则尺度上，它给平面稀疏查询导致的正协方差损失。这个实验和 PR18 的原 bulk source 加权删除不同；正损失不会自动落在同一个实际删除历史的前有限步。

3.3.4 plane-clearing-bridge 的已读 PB13–PB30，准确补出原源历史中的累计损失恒等式。对每个完整分量上的 0≤g≤1，令 \(p_g=E_{Q_H}g\)，若所有不相交分量上的 g 之和≤k，则其有限历史推导给 \(\delta\ge p_g^2/(4k)\)。取 plane 接触探针时，现有 k 随平面有效容量增长；这就不能给规模无关的 δ。该界对原完整 Gaussian 的块保留步骤不换源，值得保留，但本次未重新认证整份 PB 长稿。

更近的 unit −2 plane-clearing-covariance-flow 末节 “Plane-source tail and vanishing ridge”（式 (66)–(73)）给一个不同而精确的 source law：g≥0 支撑于查询平面 Π，按 \(g_xg_yG(x,y)/V_g\) 抽原有序源对及其增强完整簇。若 \(c_g=\sum g_x^2/(aV_g)\)，则对平面接触 M_Π，
\[
\mathbb E_{Q_g}e^{-taM_\Pi}\le\frac{c_g}{c_g+t},\qquad
Q_g(aM_\Pi\le\epsilon)\le\frac{e c_g\epsilon}{1+c_g\epsilon}.
\tag{PR32}
\]
其标量机制为删除协方差的 Riccati 上界 y′≤−y²/c_g，y(0)=1；PR32 不需要先假设 δ 小。可是它的源**就在平面**，不是本稿完整三维 Gaussian，不能拿“查询同一平面”当作抽样律相同。

plane-vacuum-clearing 的后补式 (53)–(61) 明确指出了此障碍：对完整分量 S，bulk 与 plane 源 law 的密度比为 \(L(S)=\frac{V_p}{C_{uv}}\frac{A_{uv}(S)}{A_p(S)}\)，这里 A 必须由内部连通两电流原始系数组成。bulk 的小正接触尾只能被 \(E_{Q_p}[L\mathbf1_{L>B}]+e c_pB\epsilon\) 控制。若有似然比统一可积性就能转接；目前没有。实际格点直路径记录会产生随路径长度指数增长的 L，已排除统一逐点密度界；这不等于否定统一可积性，因为那些记录的概率可以很小。

故本次没有继续以 plane-source 下尾直接推出 bulk 热正响应。更合适的下一步是：在 PR11 或 PR18 的**实际接受历史**中给 PR9 的相互作用矩以尺度控制，或者证明相同 bulk law 下的有限尺度增强重叠及足够好的似然尾，再检查 J 的成本。二者都仍需实际新估计；当前记录保留失败处，不把改源后的好事件算作原目标的正缺口。

## 8. 复核结论与可接续边界

已经建立并自含证明的是：有限铁磁图、固定非负磁化源的 PR10–PR20，连同两点图校准；原 Gaussian 源的已核 GH 输入上，得到精确量词的 PR28–PR31 条件接口。增强 IIC 的实际无限重叠重算通过其明确的历史一目标／IIC 输入，不能成为原热根律的替代。

本稿不提出新的 fixed-power 值，不以 δ→0 的反证前提偷偷改采 plane 或 IIC 源，也不把完整簇的近交换性当独立性。下一项真实的增量必须是 PR31、其 source averaged 版本 PR30，或能在原两 sourced currents 中直接产生固定热概率连接的估计。源 pins 记录了全文已审与段落筛查的区别，便于后续独立复核而无需再次猜测实际使用的版本。
