# 真实多体预测：增长实倾斜、吸引性与第二层严格正接触

2026-10-08，第十六批。作者：metric_predictor。状态：可审稿，尚待非作者独立审查。
本稿使用 MX 编号。来源身份、实际读取范围与一次作者校准见
[来源记录](../input/metric-predictor-source.json)。

对象始终是题面的原三维最近邻临界无限自由 Ising 态。
本稿没有证明剩余预测源的正负实压强上界，没有得到磁化的非高斯正幅度，
也没有完成重整化应力、Ward 恒等式或原题的共形全标度极限。

本批推进三个接口。第一，从有限 N 的真实压强导数出发，把 MT 的条件接触压强
扩展到任意增长窗口 T_N=o(N^{3/2})，得到二次项的相对一致误差，且固定参数误差不再需要开方。
第二，证明真实奇边缘预测倾斜在这些窗口中仍满足局部吸引条件，
并写出它的真实多体条件场；负的四次 Walsh 公共系数不破坏这个小扰动结论。
第三，在该真实边缘再消去一个独立颜色，识别严格正的第二层接触，
从而证明第一层 MT 接触没有穷尽原预测方差。
另给出未知预测方差可以发散时仍成立的相对 Fisher 二次型分离。

## 1. 原对象与采用范围

写 \(\mu=\mu_{\beta_c}^{\mathrm f}\)，\(\beta=\beta_c\)，
固定非零 \(u\in\mathbb R^3\)、\(\sum_i u_i=0\)，非零实 Schwartz 函数 h，
以及全部实尺度 \(N\ge1\)。沿用 MT1–MT5：
\[
 b_{N,\{x,x+e_i\}}=\tfrac12N^{-3/2}u_i[h(x/N)+h((x+e_i)/N)],
 \qquad F_N=\sum_e b_{N,e}\sigma_{e_-}\sigma_{e_+}.
 \tag{MX1}
\]
令 \(\mathcal O\) 为全部奇子格记录，\(\mathcal E\) 为偶点集，并置
\[
 H_x=\sum_{y\sim x}\sigma_y,\quad m_x=\tanh(\beta H_x),\quad
 B_{N,x}=\sum_{y\sim x}b_{N,\{x,y\}}\sigma_y,
\]
\[
 M_N=\mu(F_N\mid\mathcal O)=\sum_{x\in\mathcal E}m_xB_{N,x},\quad
 I_{1,N}=F_N-M_N,\quad
 V_{1,N}=\sum_{x\in\mathcal E}(1-m_x^2)B_{N,x}^2.
 \tag{MX2}
\]
所有固定 N 的源均在一致范数中绝对可和。
采用 RR48–RR50 的逐 star 零和修正
\[
 c_{N,x,y}=b_{N,\{x,y\}}-\tfrac16\sum_{z\sim x}b_{N,\{x,z\}},\quad
 C_{N,x}=\sum_{y\sim x}c_{N,x,y}\sigma_y,\quad
 M_N^0=\sum_{x\in\mathcal E}m_xC_{N,x}.
 \tag{MX3}
\]
这里 \(\sum_{y\sim x}c_{N,x,y}=0\)，
\[
 \mu F_N=\mu M_N=\mu M_N^0=0,\qquad
 \|M_N-M_N^0\|_\infty\le C_hN^{-1/2}.
 \tag{MX4}
\]
全文重读 MT 主稿和完整独审，并重新核对 RR 的上述消去与 Walsh 接口。
本稿采用 MT8–MT12 的原临界弱局部扰动引理：
若额外有限范围实势满足
\[
 \delta_{\rm loc}=\sup_z\sum_{A\ni z}\|\Psi_A\|_\infty,
\]
则任何对应 Gibbs 态 \(\nu\)、固定局部 \(v\)（支撑半径 a）及 \(R>a\) 都满足
\[
 |\nu(\tau_xv)-\mu v|
 \le C_v[m_c(R-a)+R^3\delta_{\rm loc}],
 \qquad m_c(R)=\mu_{\Lambda_R,\beta}^{+}\sigma_0\downarrow0.
 \tag{MX5}
\]
常数不随扰动的全局配分函数增长。其证明是原铁磁 plus/minus 边界耦合，
加上对所有跨盒势的有限盒插值；不要求扰动模型铁磁。
其加权方差版本另含近对成本 \((R/N)^3\)。
临界零磁化采用 MT 已说明的 ADCS 原始定理；本分支没有重审那篇论文的完整随机流证明。
SS2 的二阶极限仅在 §5 的一个明确条件推论中采用，其他新结论不依赖该输入。

## 2. 直接实微分改进接触压强，并容许增长参数

考虑原 MT 的真实完整倾斜
\[
 \nu_N^{t,\lambda}
 =\frac{e^{tM_N+\lambda I_{1,N}}}{\mu e^{tM_N+\lambda I_{1,N}}}\mu,\qquad
 \Delta_{1,N}(t,\lambda)
 =\log\mu e^{tM_N+\lambda I_{1,N}}-\log\mu e^{tM_N}.
 \tag{MX6}
\]
参数 t、\(\lambda\) 可以依赖 N。源的局部势满足
\(\delta_{\rm loc}\le C_h(|t|+|\lambda|)N^{-3/2}\)。
MT16 的确定 Taylor 估计和 MX5 直接给
\[
 |\nu_N^{t,\lambda}V_{1,N}-\chi_1|
 \le C_h\{N^{-1}+m_c(R-1)+R^3(|t|+|\lambda|)N^{-3/2}\},
 \tag{MX7}
\]
其中
\[
 \chi_1=\tfrac12\mu\!\left[(1-m_0^2)
       \{\sum_i u_i(\sigma_{e_i}+\sigma_{-e_i})\}^2\right]\|h\|_2^2>0
 \tag{MX8}
\]
是 MT 的同一个接触幅度。MX7 只控制真实均值，故无需 V 的方差误差或指数误差放大。

对每个有限 N，绝对可和的有界源允许实际微分。在该倾斜下，给定 O 后
偶点场为 \(\beta H_x+\lambda B_{N,x}\)，所以精确地
\[
 \partial_\lambda\Delta_{1,N}(t,\lambda)
 =\nu_N^{t,\lambda}I_{1,N}
 =\nu_N^{t,\lambda}J_{1,N}(\lambda),
\]
\[
 J_{1,N}(\lambda)=\sum_{x\in\mathcal E}B_{N,x}
       [\tanh(\beta H_x+\lambda B_{N,x})-\tanh(\beta H_x)],
\quad
 \|J_{1,N}(\lambda)-\lambda V_{1,N}\|_\infty
       \le C_h\lambda^2N^{-3/2}.
 \tag{MX9}
\]
最后的 Taylor 界对全部实 \(\lambda\) 成立，因为 \(\tanh''\) 在实轴有界。
这是先对有限 N 真实 law 微分，没有对一个已取极限的压强作形式求导。
固定 t，从 0 到 \(\lambda\) 积分 MX9，并在积分路径用 MX7，得到
\[
 \boxed{
 |\Delta_{1,N}(t,\lambda)-\tfrac12\lambda^2\chi_1|
 \le C_h\lambda^2\{N^{-1}+m_c(R-1)+R^3(|t|+|\lambda|)N^{-3/2}\}
      +C_h|\lambda|^3N^{-3/2}.}
 \tag{MX10}
\]
负 \(\lambda\) 用有向积分，绝对余项分别由
\(\int_0^{|\lambda|}s\,ds\) 和 \(\int_0^{|\lambda|}s^2\,ds\) 控制。
常数可以统一取为与实参数无关；R 为 \(2\le R\le N\) 的整数。

**增长窗口结论。** 对任意确定 \(T_N\ge1\)，若
\[
 T_NN^{-3/2}\longrightarrow0,
 \tag{MX11}
\]
可选整数 \(R_N\to\infty\)、\(R_N\le N\)，使
\(R_N^3T_NN^{-3/2}\to0\)。
例如以 \(\rho_N=T_NN^{-3/2}\)，取充分大 N 时
\(R_N=\lfloor\min(N^{1/4},\rho_N^{-1/6})\rfloor\)。
于是
\[
 \sup_{|t|,|\lambda|\le T_N,\ \lambda\ne0}
 \left|\frac{\Delta_{1,N}(t,\lambda)}{\lambda^2}-\frac{\chi_1}{2}\right|
 \longrightarrow0,
\quad
 \sup_{|t|,|\lambda|\le T_N,\ \lambda\ne0}
 \left|\frac{\nu_N^{t,\lambda}I_{1,N}}{\lambda}-\chi_1\right|
 \longrightarrow0.
 \tag{MX12}
\]
在 \(\lambda=0\) 以相应连续导数延拓。固定 N 时
\(J_{1,N}(0)=0\)，其一阶系数为 V，故延拓确实存在。
T 固定时，MX10 也改进 MT21 的误差：不再出现局部混合误差的平方根。

MX12 是接触增量的**相对二次渐近式**。它不声称增长窗口上的绝对误差趋零，
不控制 \(\log\mu e^{tM_N}\)，也不声称增长 \(\lambda_N\) 下 I 的完整方差仍趋 \(\chi_1\)。
后一个量含 \(\operatorname{Var}_\nu J_{1,N}\)；
固定参数的 V 自平均不能免费支付一个增长的 \(\lambda_N^2\)。

## 3. 真实奇边缘的吸引性与正确的单点场

### 3.1 一个星势的离散曲率

在原奇边缘 \(\mu_{\mathcal O}\) 上，基础局部势为
\(\ell(\beta H_x)\)，其中 \(\ell(z)=\log\cosh z\)。
真实预测倾斜 \(e^{tM_N^0}\mu_{\mathcal O}\) 的星势正是
\[
 \Phi_{N,x}^{t}(\sigma)=\ell(\beta H_x)+t\,m_xC_{N,x}.
 \tag{MX13}
\]
忽略的 \(\log2\) 常数不影响规格。
给定星中其余四个自旋，对不同邻居 i、j 的 elementary square 定义
\(\mathfrak d_{ij}f=f(++ )+f(--)-f(+-)-f(-+)\)。
写其余总自旋为 S，则
\[
 \mathfrak d_{ij}\ell(\beta H)
 =\int_{-\beta}^{\beta}\int_{-\beta}^{\beta}
       \operatorname{sech}^2(\beta S+r+s)\,dr\,ds
 \ge4\beta^2\operatorname{sech}^2(6\beta).
\]
而
\[
 |\mathfrak d_{ij}(t\,mC)|\le4|t|\sum_{y\sim x}|c_{N,x,y}|.
 \tag{MX14}
\]
因此，只要
\[
 |t|\sup_x\sum_{y\sim x}|c_{N,x,y}|
 <\beta^2\operatorname{sech}^2(6\beta),
 \tag{MX15}
\]
每个完整星势都严格超模。由于该系数和为 \(O_h(N^{-3/2})\)，
MX15 在 MX11 的所有 \(|t|\le T_N\) 上最终一致成立。

有限 Boolean 格上，所有 elementary squares 非负等价于 log-supermodularity；
其正关联结论采用 Fortuin–Kasteleyn–Ginibre 原文的 Proposition 1 和 (3.9)。
本分支读取了该命题的陈述、证明及离散二阶差判据
（Commun. Math. Phys. 22 (1971), 89–103，
[原文 PDF](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf)，
doi:10.1007/BF01651330）。
相互作用总和保持超模；不共享星的两点二阶差为零。
先截断为有限个完整内星，再取足够大自由原 Ising 盒：
盒边界不完整星没有源，基础势仍凸；所有受扰星均有上面的六邻居界。
取自由体积极限，再利用固定 N 的一致范数源尾收敛，
便得到真实无限奇边缘倾斜的 FKG 正关联。
这一限序避免把任意 Gibbs 态的边界混合自动称作 FKG。

同一论证也覆盖 MT 混合倾斜的奇边缘。其实际星势为
\[
 \ell(\beta H_x+\lambda B_{N,x})+(t-\lambda)m_xB_{N,x}.
 \tag{MX16}
\]
若 \(\rho_N=\sup_{x,y}|b_{N,\{x,y\}}|\)、\(T_N\rho_N<\beta\)，且 \(|t|,|\lambda|\le T_N\)，
第一项的二阶差至少
\(4(\beta-T_N\rho_N)^2\operatorname{sech}^2(6\beta+6T_N\rho_N)\)，
第二项绝对二阶差至多 \(48T_N\rho_N\)。
当 \(T_N\rho_N\to0\)，这些局部 squares 最终为正。
这仍只是奇边缘的结论；完整配置密度中加入的 signed 奇多体势没有被说成铁磁 pair Hamiltonian。

### 3.2 负四次项、单点条件场及非单调源

记
\[
 \alpha_\beta=\frac{2\tanh(2\beta)+\tanh(4\beta)}8,\qquad
 \gamma_\beta=\frac{\tanh(4\beta)-2\tanh(2\beta)}8<0.
\]
RR50 在 \(\sum_jc_j=0\) 下另可写为
\[
 \tanh(\beta H)\sum_jc_js_j
 =\{\alpha_\beta-\gamma_\beta\prod_{j=1}^6s_j\}
      \sum_{i<j}(c_i+c_j)s_is_j.
 \tag{MX17}
\]
证明是把四元集与二元补集配对；其系数和变号，
其自旋乘积差一个完整六点乘积。
括号的两种值分别为 \(\tanh(2\beta)/2\) 和 \(\tanh(4\beta)/4\)，都严格正。
这解释其有限符号结构，但没有把整个源改成非负相互作用：
\((c_i+c_j)\) 仍有正负号。

现在固定奇点 y，对每个 \(x\sim y\) 写
\[
 S_{x,y}=\sum_{\substack{z\sim x\\z\ne y}}\sigma_z,\qquad
 D_{N,x,y}=\sum_{\substack{z\sim x\\z\ne y}}c_{N,x,z}\sigma_z,
\]
\[
 a_\beta(S)=\tfrac12\log\frac{\cosh(\beta(S+1))}{\cosh(\beta(S-1))},\quad
 A_\beta(S)=\tfrac12[\tanh(\beta(S+1))+\tanh(\beta(S-1))],
\]
\[
 B_\beta(S)=\tfrac12[\tanh(\beta(S+1))-\tanh(\beta(S-1))].
 \tag{MX18}
\]
在真实原奇边缘，y 的条件场以及源的 half-difference 分别是
\[
 L_y=\sum_{x\sim y}a_\beta(S_{x,y}),\qquad
 A_{N,y}=\sum_{x\sim y}
       [c_{N,x,y}A_\beta(S_{x,y})+D_{N,x,y}B_\beta(S_{x,y})].
 \tag{MX19}
\]
因此在 \(e^{tM_N^0}\mu_{\mathcal O}\) 下，
\[
 \mathbb P_t(\sigma_y=s\mid\mathcal O\setminus\{y\})
 =\frac{e^{s(L_y+tA_{N,y})}}{2\cosh(L_y+tA_{N,y})}.
 \tag{MX20}
\]
这是对六个实际 log-cosh 星因子作 half-difference，
并非再次使用原最近邻场 \(\beta\sum_{z\sim y}\sigma_z\)。
\(|L_y|\le6\beta\)，因为 \(\ell\) 为 1-Lipschitz；
A 的支撑在 y 的 18 个距离二奇邻居上。

FKG 仅用于 increasing 函数。M 的各层预测都为全局翻号下的偶函数；
任何同时为 increasing 的偶函数在 Boolean 格上必为常数，
因为其值被全 minus 与全 plus 的同一个值夹住。
所以 MX15 不能直接给这个非平凡无迹源的正负 Laplace 上界，
也不自动提供 GHS、Lebowitz 或当前模型的 DSS 条件估计。

## 4. 在真实奇边缘消去一个颜色

固定 \(r\in\{0,\ldots,6\}\)，令
\[
 \mathcal C_r=\{y\in\mathbb Z^3:\ y_1+y_2+y_3\ {\rm odd},\
                  y_1+2y_2+3y_3\equiv r\pmod7\},
 \qquad \mathcal R_r=\sigma(\sigma_y:y\in\mathcal O\setminus\mathcal C_r).
 \tag{MX21}
\]
一个偶星的六个邻居具有六个不同模七值，增量为
\(\pm1,\pm2,\pm3\)。故任一星最多包含一个颜色 r 的点。
给定 \(\mathcal R_r\)，原奇边缘中的所有 \(\mathcal C_r\) 自旋因此独立，
条件场正是 MX19 的 \(L_y\)。
无限条件 law 可由每个有限颜色点集的原 DLR 核确定：
这些核只依赖 \(\mathcal R_r\)，所有有限维分布都是同一积 law。

源 \(M_N^0\) 对同色自旋逐个线性，并且没有含两个同色自旋的单项式。因此定义
\[
 M_{1,N}^{(r)}=\mu(M_N^0\mid\mathcal R_r),\qquad
 I_{2,N}^{(r)}=M_N^0-M_{1,N}^{(r)}
   =\sum_{y\in\mathcal C_r}A_{N,y}(\sigma_y-\tanh L_y),
\]
\[
 V_{2,N}^{(r)}
 =\sum_{y\in\mathcal C_r}A_{N,y}^2\operatorname{sech}^2L_y.
 \tag{MX22}
\]
系数 \(A_{N,y}\)、场 \(L_y\) 均对 \(\mathcal R_r\) 可测。
源 \(M_{1,N}^{(r)}\) 仍是有界、固定有限范围局部势的可和和；
可把每个含颜色点的原星先分成该点的常数项与线性项，
再把线性项的 \(\sigma_y\) 换成 \(\tanh L_y\)。
此表达只需距 y 不超过二的奇自旋。每个点参与的势数有固定上界，
而每个势的范数为 \(O_h(N^{-3/2}(1+|y|/N)^{-8})\)。
这一步保留真实诱导边缘产生的多体项，没有重复假定最近邻结构。

### 4.1 新幅度及严格正下界

把 MX19 中 \(c_{N,x,z}\) 换为
\(u_{\operatorname{axis}(z-x)}\)，得到固定的局部奇函数
\[
 a_u(y)=\sum_{x\sim y}\left[
 u_{\operatorname{axis}(y-x)}A_\beta(S_{x,y})
 +\left\{\sum_{\substack{z\sim x\\z\ne y}}
 u_{\operatorname{axis}(z-x)}\sigma_z\right\}B_\beta(S_{x,y})\right].
 \tag{MX23}
\]
带权 Taylor 估计（包括 RR 的零和修正）给
\[
 A_{N,y}=N^{-3/2}h(y/N)a_u(y)
       +O_h(N^{-5/2}(1+|y|/N)^{-8}),
\quad
 \sum_y|A_{N,y}|^3\le C_hN^{-3/2},\quad
 \sum_yA_{N,y}^2\le C_h.
 \tag{MX24}
\]
\(\mathcal C_r\) 是指数十四子格的余类：沿 e1 平移同时产生模二与模七的全部组合。
故其 Schwartz Riemann 和密度为 \(1/14\)，在全部实 N 上误差为 \(O_h(N^{-1})\)。
定义
\[
 \chi_2=\frac1{14}\,
       \mu[a_u(y)^2\operatorname{sech}^2 L_y]\,\|h\|_2^2.
 \tag{MX25}
\]
取任一固定奇 y 即可。由原平移对称，该值不依赖 y，也不依赖颜色 r。

为证明非零而不假定任何大尺度幅度，检查 a 的普通 Walsh 系数。
对每个 \(i\) 及符号 \(\varepsilon=\pm1\)，
点 y 与 \(y+2\varepsilon e_i\) 恰有一个公共偶中心。
RR50 的该二次系数是 \(2\alpha_\beta u_i\)。
对 \(\sigma_y\) 作 half-difference 后，它就是 a 中
\(\sigma_{y+2\varepsilon e_i}\) 的线性 Walsh 系数；
四次项只生成三次项，不能取消这个系数。
在 18 个外自旋的均匀积 law 下，Walsh 正交性给
\[
 \mathbb E_{\rm unif}a_u(y)^2
 \ge\sum_{i,\varepsilon}(2\alpha_\beta u_i)^2
 =8\alpha_\beta^2|u|^2.
 \tag{MX26}
\]
原 Ising 单点有限能量给每种符号、在任意其余记录下的条件概率至少
\(p_*=(1+e^{12\beta})^{-1}>0\)。
逐点条件化的塔性质给这 18 点每个模式的概率至少 \(p_*^{18}\)，
因此其密度相对均匀积 law 至少 \((2p_*)^{18}\)。
再用 \(\operatorname{sech}^2L_y\ge s_*=\operatorname{sech}^2(6\beta)\)，得到
\[
 \boxed{\chi_2\ge
 \frac47\,\alpha_\beta^2s_*(2p_*)^{18}|u|^2\|h\|_2^2>0.}
 \tag{MX27}
\]
此常数不追求锐性；不代入数值 \(\beta_c\)。
它是新的实际条件接触幅度，不是连续应力的 Ward 归一化或磁化的非高斯见证。

### 4.2 真实第二层倾斜与增长压强

简写 \(M_1,I_2,V_2\)，保留同一个固定 r。
对完整原配置定义真正归一化的
\[
 \widetilde\nu_N^{t,\lambda}
 =\frac{e^{tM_1+\lambda I_2}}{\mu e^{tM_1+\lambda I_2}}\mu,\qquad
 \Delta_{2,N}(t,\lambda)
 =\log\mu e^{tM_1+\lambda I_2}-\log\mu e^{tM_1}.
 \tag{MX28}
\]
其局部势范数为 \(O_h((|t|+|\lambda|)N^{-3/2})\)；
原 MT 的 signed 多体 DLR 比较仍然适用。
不需要先知道 \(M_1\) 压强有界，也不以此一般混合倾斜的 FKG 为前提。
给定 \(\mathcal R_r\)，颜色点精确独立，场为 \(L_y+\lambda A_{N,y}\)。
因而
\[
 J_{2,N}(\lambda)=\widetilde\nu(I_2\mid\mathcal R_r)
 =\sum_{y\in\mathcal C_r}A_{N,y}
       [\tanh(L_y+\lambda A_{N,y})-\tanh L_y],
\quad
 \|J_{2,N}(\lambda)-\lambda V_2\|_\infty\le C_h\lambda^2N^{-3/2}.
 \tag{MX29}
\]
MX5、24 和密度 \(1/14\) 给
\[
 |\widetilde\nu_N^{t,\lambda}V_2-\chi_2|
 \le C_h[N^{-1}+m_c(R-2)+R^3(|t|+|\lambda|)N^{-3/2}].
 \tag{MX30}
\]
这里 R 为 \(3\le R\le N\) 的整数；支撑半径为二，故磁化项是 \(m_c(R-2)\)。
直接沿有限 N 的真实 \(\partial_\lambda\Delta_2=\widetilde\nu J_2\) 积分，得到
\[
 \boxed{
 |\Delta_{2,N}(t,\lambda)-\tfrac12\lambda^2\chi_2|
 \le C_h\lambda^2[N^{-1}+m_c(R-2)+R^3(|t|+|\lambda|)N^{-3/2}]
      +C_h|\lambda|^3N^{-3/2}.}
 \tag{MX31}
\]
MX11 的任意增长窗口内，\(\Delta_2/\lambda^2\to\chi_2/2\) 一致成立。
同参数的全部实有限 N 条件预算还给
\[
 0\le\log\mu e^{sM_N^0}-\log\mu e^{sM_{1,N}^{(r)}}
 \le\tfrac12s^2\sum_{y\in\mathcal C_r}A_{N,y}^2
 \le C_hs^2.
 \tag{MX32}
\]
所以原 F、\(M^0\) 和新的真实 \(M_1\) 在每一个相同实参数处，
其统一 Laplace 有界性仍等价；这个等价也没有给任一方的上界。

## 5. 两层相加：联合压强与严格剩余方差

在第一层的积分证明中，可以把 \(tM_N\) 换成任意 O 可测、局部强度
\(O_h(T_NN^{-3/2})\) 的背景势；它不改变偶点条件场。
特别取背景 \(tM_1+\lambda_2I_2\)，再用 MX31，得到
\[
 \begin{split}
 &\log\mu e^{tM_1+\lambda_2 I_2+\lambda_1 I_1}
       -\log\mu e^{tM_1}\\
 &\qquad=\tfrac12\lambda_1^2\chi_1+\tfrac12\lambda_2^2\chi_2
       +o(\lambda_1^2+\lambda_2^2)
 \end{split}
 \tag{MX33}
\]
在 \(|t|,|\lambda_1|,|\lambda_2|\le T_N=o(N^{3/2})\)、\(T_N\ge1\) 上一致。
两 \(\lambda\) 同时为零时差严格为零。
更明确地，余项除以 \(\lambda_1^2+\lambda_2^2\) 的绝对值至多
\[
 C_h[N^{-1}+m_c(R-2)+R^3T_NN^{-3/2}+T_NN^{-3/2}].
 \tag{MX34}
\]
按顺序消去真实偶点、再消去真实奇颜色，便是此式的证明；
没有把第一层条件核和第二层条件核同时当作原独立核。

由 MX4，全部固定实参数紧集内
\[
 \boxed{
 \log\mu e^{sF_N}
 =\log\mu e^{sM_{1,N}^{(r)}}+\tfrac12s^2(\chi_1+\chi_2)+o(1).}
 \tag{MX35}
\]
当 \(1\le|s_N|\le T_N=o(N^{3/2})\) 时，同式以 \(o(s_N^2)\) 成立；
转移修正额外至多 \(C_h|s_N|N^{-1/2}\)。
中心化和 Jensen 还给固定 s 的
\(\liminf_N\log\mu e^{sF_N}\ge s^2(\chi_1+\chi_2)/2\)，仍是下界。

原态中第二层正交分解精确为
\[
 \operatorname{Var}_\mu M_N^0=\mu V_{2,N}^{(r)}
                         +\operatorname{Var}_\mu M_{1,N}^{(r)}.
 \tag{MX36}
\]
由原态均值收敛 \(\mu V_2\to\chi_2\)，得
\(\liminf_N\operatorname{Var}_\mu M_N^0\ge\chi_2\)。
即使不采用 SS2 的方差上界，MX4 与 L2 三角不等式也给
\[
 \liminf_N\operatorname{Var}_\mu M_N\ge\chi_2,\qquad
 \boxed{\liminf_N\operatorname{Var}_\mu F_N\ge\chi_1+\chi_2.}
 \tag{MX37}
\]
具体地，\(\sqrt{\operatorname{Var}M_N}\ge
\sqrt{\operatorname{Var}M_N^0}-\|M_N-M_N^0\|_2\)；
随后使用原第一层精确方差塔。这里没有用可能无界方差与小误差的乘积作绝对替换。

**仅在采用 SS2 时**，原方差有界且
\(\operatorname{Var}F_N\to\kappa|u|^2\|h\|_2^2\)，于是进一步有
\[
 \operatorname{Var}_\mu M_{1,N}^{(r)}
 \longrightarrow\kappa|u|^2\|h\|_2^2-\chi_1-\chi_2\ge0,
\quad
 \kappa|u|^2\|h\|_2^2>\chi_1.
 \tag{MX38}
\]
因此“第一层接触已经穷尽总普通方差”在这些原输入下被严格排除。
这不证明最后的差为零，也不证明热浴涨落谱 \(q_\infty\) 消失。

固定实参数时，MX33 的矩母函数比值还确定
\((I_1,I_2)\) 在相应真实倾斜下趋于独立 Gaussian 坐标，
均值为 \((\lambda_1\chi_1,\lambda_2\chi_2)\)，协方差为
\(\operatorname{diag}(\chi_1,\chi_2)\)。
稍大固定实参数的同一比值给指数 UI，继而给全部固定阶混合矩。
这一固定窗口推论没有被扩展为增长窗口 CLT。

## 6. 未知预测方差下仍成立的相对 Fisher 分离

本节先给有限 N 的一般条件恒等式。令 \(\nu\) 为任一上述真实混合倾斜，
\(\mathcal R\) 为该层保留记录，I 为相应创新，
\[
 J=\nu(I\mid\mathcal R),\quad
 W=\operatorname{Var}_\nu(I\mid\mathcal R),\quad
 \sigma_I^2=\operatorname{Var}_\nu I=\nu W+\operatorname{Var}_\nu J.
 \tag{MX39}
\]
对于任意 \(\mathcal R\)-可测 \(A\in L^2(\nu)\)，没有一致 L2 上界要求，
\[
 \operatorname{Cov}_\nu(A,I)=\operatorname{Cov}_\nu(A,J),\qquad
 |\operatorname{Cov}_\nu(A,I)|^2
 \le\operatorname{Var}_\nu A\operatorname{Var}_\nu J.
 \tag{MX40}
\]
若 \(\sigma_I^2>0\)，置 \(\eta_\nu=\sqrt{\operatorname{Var}J/\sigma_I^2}\)。
对任意实 a、b，有精确双边二次型预算
\[
 \boxed{
 (1-\eta_\nu)(a^2\operatorname{Var}A+b^2\sigma_I^2)
 \le\operatorname{Var}(aA+bI)
 \le(1+\eta_\nu)(a^2\operatorname{Var}A+b^2\sigma_I^2).}
 \tag{MX41}
\]
证明是 MX40 与 \(2|ab|\sqrt{\operatorname{Var}A\,\sigma_I^2}
\le a^2\operatorname{Var}A+b^2\sigma_I^2\)。
保留记录的 \(\lambda\)-score 精确为 \(J-\nu J\)，
故其 Fisher information 为 \(\operatorname{Var}J\)；
完整 \(\lambda\)-score 为 \(I-\nu I\)，其信息为 \(\sigma_I^2\)。
supremum 只对 A 优化时的平方相关系数是 \(\eta_\nu^2\)
（J 非常数时由 A=J 取到）。
这不是同时对任意函数 \(g(I)\) 优化的 Rényi maximal correlation。

第一层采用 MT 的真实 L2 自平均；
第二层把 MX5 的加权方差版本应用于
\(A_{N,y}^2\operatorname{sech}^2L_y\)，再用 MX24。
对任意固定参数紧集，二者分别满足
\[
 \operatorname{Var}_\nu J_{j,N}\to0,\qquad
 \operatorname{Var}_\nu I_{j,N}\to\chi_j>0,\qquad \eta_{\nu,N}\to0.
 \tag{MX42}
\]
第二层这里的 \(\nu\) 是 MX28 的真实 law；
没有把先加入第一层非零参数后的整个奇边缘仍称作精确颜色积核。
因此 MX41 对可能随 N 变化且方差无界的记录量 A，仍给一致的**相对**正交预算。
特别取第一层的 \(A=M_N\)、物理 \(t=\lambda\)，
\[
 \operatorname{Var}_{\nu_N^{t,t}}F_N
 =(1+o(1))\{\operatorname{Var}_{\nu_N^{t,t}}M_N+\chi_1\}
 \tag{MX43}
\]
以相对比值的意义在固定 t 紧集内成立。
同样的相对式适用于第二层的 \(M_N^0=M_1+I_2\)。
这允许转移“有界还是发散”的方差判断；
当预测方差未知时，不能把 MX43 改写为绝对 \(o(1)\) 的方差差。
也不能由奇边缘 TV 收敛，替换无统一可积性的平方预测源。

## 7. 失败边界及下一项真正需要的预算

1. 原预测源的小局部强度，连同现在证明的 FKG，仍未给其 signed 正负压强上界。
   非平凡偶源不 increasing；不能直接用 FKG，也未证明此多体 family 的 GHS 或 DSS。
2. 原六邻居 Walsh 系数的单步 \(\ell^1\) 缩小不能照原公式无限迭代。
   MX19–MX22 展示了下一步真实条件场；再消去后必须重新处理 fill-in 多体相互作用。
3. 两个严格正接触并不迫使剩余 \(M_1\) 为零，也不改变原指数尾问题的同参数有界性。
   任意后续固定次数的消去都需要真实条件核，增长深度则还需常数与总成本控制。
4. MX12、31、33 的增长窗口结论为相对压强估计。
   固定参数得到的创新 law、绝对矩和 Fisher 极限没有被带到全部增长参数。
5. MX43 是对整个未知方差规模的小相对误差；MT37 中的绝对交叉项仍可能很大。
   本稿没有从固定实压强极限直接微分两次，也没有排除趋零参数上的狭窄大方差峰。

接下来最具体的剩余对象是原 \(\mathcal R_r\) 边缘上的
\(\log\mu e^{sM_{1,N}^{(r)}}\) 两个符号上界，
或其原物理倾斜方差沿指定参数路径的累计预算。
MX19 的局部场与 MX21 的颜色图允许在实际多体模型中继续消去，
MX41 则允许在未知方差规模上作相对比较；
是否存在可组合且总成本可控的深层抵消，仍未解决。

## 8. 有限原模型校准与审查建议

作者新写一个程序，并实际执行一次：
[batch16_metric_predictor_check.py](../check/batch16_metric_predictor_check.py)，
结果 [batch16_metric_predictor_check.json](../check/batch16_metric_predictor_check.json)，PASS。
未导入、重跑或复用先前作者/审查者 checker。

第一部分从自由 \(4\times2\times2\) 最近邻图的全部 65536 个原自旋配置直接计算权
\(2^{\text{相同端点边数}}\)，对应 \(\beta=\log2/2\)，不是 \(\beta_c\)。
图有 16 点、28 边、256 奇记录。
有限边界处按实际 star 度数作零和系数修正，并按有限图实际均值中心化；
未把这个非立方图冒称具有无限立方态的逐 star 中心化。
校准其真实奇边缘、颜色条件核和源 half-difference。
第二部分独立枚举一个 retained 点周围六个完整星的全部 \(2^{18}\) 个外记录，
在两个无迹 u 基方向上，对比直接条件 half-difference 与 RR50 导出的线性/三次多项式。
均匀 Walsh 权只用于有限多项式身份，不用作 Ising law。

| 范围 | 实际计数及性质 |
| --- | --- |
| 原有限图边缘 | 256 个整数全配置求和与星因子乘积相等 |
| 真实颜色条件化 | 128 个非平凡双点条件独立式；768 个有理源 half-difference；640 个有理条件方差；1536 个创新重构；6 个方差塔 |
| 完整局部多项式 | 两个基方向各 262144 个精确 Walsh 系数；12 个轴向线性系数；2 个严格正均匀 L2 下界 |
| 吸引性 | 5 个正负小实参数共 8960 个 elementary squares，逐一检查解析下界 |
| 真实混合倾斜 | 6 个有符号参数/颜色组合；384 个条件均值、384 个条件方差、768 个条件 mgf 与 384 个导数 Taylor 余项 |
| Fisher 分离 | 18 个交叉条件恒等式与 Cauchy 界，54 个相对二次型界 |

整数和 Fraction 部分为精确有限恒等式；指数、对数、双曲函数部分为浮点校准，
最大绝对误差 \(5.684341886080802\times10^{-14}\)，容差 \(5\times10^{-11}\)。
没有区间认证，没有估计临界 \(\chi_1,\chi_2,\kappa,q_\infty\)，
没有把有限枚举当作无限 Gibbs、Riemann 极限或增长窗口定理的证明。

独审宜重点核对：MX10 是否从有限 N 真实导数得出；
增长窗口的量词和绝对/相对误差；MX13 的真正边缘与完整 law 的区别；
FKG 的有限盒截断限序；MX19 多体场；模七独立性与 \(1/14\) 密度；
MX26 的唯一公共中心、8 的因子及 18 点有限能量；
MX28 的真实局部势强度；两层压强的先后消去；
MX37 在没有原方差上界时的 L2 三角处理；
MX38 的 SS2 条件性，以及 MX41–MX43 仅相对方差分离的使用边界。
