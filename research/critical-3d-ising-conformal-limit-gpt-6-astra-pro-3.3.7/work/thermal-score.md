# TSc：正边界复合评分、Riccati 控制与真实无限态的温度窗口

Unit Ising 3.3.7；batch012；作者 thermal_score012；2026-10-12 UTC。

**状态：作者冻结 v2，待非贡献者独审。完整非 Gaussian 共形全实网格目标仍 OPEN。** 输入固定于 f6a7a55ef8675b83486f9123b1b1ed530279616f。本稿不修改原题的临界自由态、固定纯幂、全部 Schwartz 混合矩、非 Gaussian、OS/聚类或完整 Möbius 量词。

## 1. 新结果及其场论含义

温度的共轭算符是原最近邻能量。正边界破坏自旋翻转对称性后，能量的中心化涨落含有一个由磁化背景产生的线性部分。下面把 Fisher 信息分为真正的二次涨落和该线性部分，并通过双副本的负相关消去 ghost Gaussian 代理额外产生的整体均值平方。**线性相干项仍被保留。**

记
\[
 \Lambda_R=[-R,R]^3\cap\mathbb Z^3,\quad A_R=\text{内部最近邻邻接矩阵},
 \quad k_x=6-\deg_{\Lambda_R}(x),
\]
\[
 G_R(x,y)=\mu^f_{\Lambda_R,c}(\sigma_x\sigma_y),\qquad
 m_R(x)=\gamma^+_{R,c}(\sigma_x),\qquad
 a_r=\gamma^+_{r,c}(\sigma_0).
 \tag{TSc1}
\]
正边界固定的是外侧邻居，盒内最外层仍是活动自旋。每条内部无向边与跨界边均只计一次。设
\[
 B_R=G_R^{1/2}A_RG_R^{1/2},\quad b_R=\|B_R\|_{\rm op},\quad
 T_R=\operatorname{Tr}B_R^2,\quad v_R=A_Rm_R+k,
\]
\[
 W_R=v_R^{\mathsf T}G_Rv_R,\qquad
 \boxed{\ \Xi_R=T_R/2+W_R.\ }
 \tag{TSc2}
\]
所有这些量均来自**原临界有限盒**，没有上侧无限态输入，也没有未知指数归一化。

对 \(0\le2\delta b_R<1\)，第 3–4 节证明
\[
 \chi^2(\gamma^\pm_{R,c+\delta}\Vert\gamma^\pm_{R,c})
 \le e^{q_{R,\delta}}-1=:\varepsilon_{R,\delta}^2,\qquad
 q_{R,\delta}=
 \frac{\delta^2\Xi_R}{(1-\delta b_R)(1-2\delta b_R)}.
 \tag{TSc3}
\]
本式适用于全正与全负边界，**不声称**对任意混合正负边界也成立。第 5 节通过同温度的单调耦合及正边界的中心化似然比较，将它转成任意已经形成的无限 Gibbs 态的场窗口。

保持 TG/TW/TL 的临界参考方差
\[
 \Gamma_N^2=\mu_c\left(\sum_x\psi(x/N)\sigma_x\right)^2,\quad
 \psi\in C_c^\infty,\ \psi\ge0,\ \psi\ne0,
\]
\[
 X_N=\Gamma_N^{-1}\sum_x\sigma_x\delta_{x/N}\quad(\mu_c),\qquad
 Z_N=\Gamma_N^{-1}\sum_x\sigma_x\delta_{x/N}\quad(\nu_N),
 \tag{TSc4}
\]
其中 \(\nu_N\in\mathcal G(\beta_c+\delta_N,0)\) 任意，不要求平移不变或翻转对称。对所有充分大**实数** \(N\)，新窗口是
\[
 \boxed{\quad R_N/N\to\infty,\qquad
 \delta_N\sqrt{\Xi_{R_N}}\to0,\qquad
 \kappa_N:=\frac{N^3}{\Gamma_N}a_{\lfloor R_N/2\rfloor}\to0.\quad}
 \tag{TSc5}
\]
该窗口给整个场律、所有固定阶全部实 Schwartz 混合矩、固定有限源的整个变换及同一固定纯幂规范的双向转移。

与旧稿的准确关系如下。

| 范围 | 本稿的输入或新增内容 |
| --- | --- |
| 有限零场 | TG 的配对界已知；新增的是有独立证明的整个温度路径 Riccati/Fisher 上界，不能由 TG 的函数上界任意微分得到 |
| 正或负固定边界 | 新增 \(T_R/2+W_R\) 评分预算；\(W_R\) 保留临界磁化剖面 |
| 任意 signed 条件核 | 旧 TL 的任意场半振幅与 DSS 界仍适用；不把本稿 TSc3 冒充这一范围的统一似然 |
| 任意真实无限 Gibbs 态 | 通过同温度的序夹逼和正边界似然，证明 TSc5；没有交换未受控的热力学极限 |

若 \(S_R=\mathbf1^{\mathsf T}G_R\mathbf1\)，则
\[
 \Xi_R\le54S_R.
 \tag{TSc6}
\]
因此旧 TL 的完整窗口仍是本稿的充分窗口。进一步，原临界红外点态界与 \(a_r\downarrow0\) 给
\[
 \Xi_R\le C\left[R^4+R^3H_R^2\right]=o(R^5),
 \qquad H_R=1+\sum_{j=0}^{R-1}a_j=o(R).
 \tag{TSc7}
\]
这是对旧红外充分预算 \(R^{5/2}\) 的真实改进；没有声称已证明 \(\Xi_R/S_R\to0\)。若另外证明 \(a_r\le C(1+r)^{-1/2}\)，才可由本式得到 \(\Xi_R=O(R^4)\)。本稿没有这个新磁化幂律，故没有无条件宣称 \(\delta R^2\) 的无限态窗口。

## 2. 有限正场：双副本给中心化复合评分

### 2.1 设定与 Percus 分歧集合

有限顶点集上取
\[
 \mu_h(\sigma)\propto
 \exp\{\tfrac12\sigma^{\mathsf T}J\sigma+h\cdot\sigma\},\qquad
 J_{ij}\ge0\ (i\ne j),\quad h_i\ge0,
 \tag{TSc8}
\]
所有参数有限。对角耦合为常数，可置零。记均值 \(m\)、截断协方差 \(C\)。取独立同分布副本 \(\sigma,\tau\)，定义
\[
 q_i=(\sigma_i-\tau_i)/2,\qquad t_i=(\sigma_i+\tau_i)/2,\qquad
 D=\{i:q_i\ne0\}.
\]
在 \(D\) 上 \(q_i=\pm1,t_i=0\)，在 \(D^c\) 上相反。给定 \(D\)，两组非零自旋独立，分别是
\[
 q_D:\ (2J)|_D,\ h=0;\qquad
 t_{D^c}:\ (2J)|_{D^c},\ h=2h|_{D^c}.
\]
精确的集合概率为
\[
 P(D)=
 \frac{Z_D(2J,0)\,Z_{D^c}(2J,2h)}
      {Z_V(J,h)^2}.
 \tag{TSc9}
\]
这里各 \(Z\) 用未归一化自旋求和；变换是逐配置双射，无遗漏的 \(2^{|V|}\)。

所用结构是经典 Percus–Lebowitz 双副本法。为覆盖本稿真正需要的平方和重复指标，以下重证所用有限论证。

**域配分函数引理。** 非负两体耦合与非负外场下，
\[
 Z_{U\cup W}Z_{U\cap W}\ge Z_UZ_W.
 \tag{TSc10}
\]
证明：写交集为 \(K\)，两侧差集为 \(L,M\)。先关闭一切从 \(M\) 到 \(K\cup L\) 的边，四个配分函数因子化，等式成立。逐步开启 \(M\) 到 \(K\) 的边时，对对数比的导数是大域和 \(K\cup M\) 域对应二点函数之差，由 GKS 域单调性非负；开启 \(M\) 到 \(L\) 的边时只有大域项变化，其导数由 GKS 第一不等式非负。所有场一直非负，故得到 TSc10。

TSc10 对零场因子和非负场因子分别成立，取补集只交换并交，因此 \(P(D)\) 满足 FKG 格条件。条件期望
\[
 f_{ij}(D)=E(q_iq_j\mid D)
\]
在集合包含序下递增且非负；若指标不在 \(D\)，其值为零。对 \(i=j\)，它就是 \(\mathbf1_{\{i\in D\}}\)，仍递增。类似地
\[
 E(t_k\mid D),\qquad E(t_kt_l\mid D)
\]
递减且非负，含 \(k=l\) 的情形。这里分别使用给定集合内的零场或非负场 GKS 域单调性。于是 FKG 的递增–递减形式给
\[
 E(q_iq_jt_k)\le E(q_iq_j)E(t_k),\qquad
 E(q_iq_jt_kt_l)\le E(q_iq_j)E(t_kt_l).
 \tag{TSc11}
\]
允许所有指标重合；若某个 \(q\) 与 \(t\) 指标冲突，左边相应逐配置为零，以上论证仍成立。

独立副本的精确二阶身份为
\[
 E(q_iq_j)=C_{ij}/2,\qquad E(t_i)=m_i,\qquad
 E(t_it_j)=C_{ij}/2+m_im_j.
 \tag{TSc12}
\]
同一 TSc11 还给
\[
 \kappa_3(i,j,k)=4\{E(q_iq_jt_k)-E(q_iq_j)m_k\}\le0.
 \tag{TSc13}
\]
这重证了此处需要的 GHS 三累积量符号。沿非负场射线积分
\(\partial_{h_k}C_{ij}=\kappa_3(i,j,k)\)，得到
\(0\le C_h(i,j)\le G_0(i,j)\)，其中 \(G_0\) 是同内部耦合的零场二点矩阵。未对 signed 场使用这一步。

### 2.2 新评分界

令 \(A\) 对称、对角为零、非对角逐项非负，且 \(u_i\ge0\)。设
\[
 F(\sigma)=\tfrac12\sigma^{\mathsf T}A\sigma+u\cdot\sigma.
\]
则
\[
 \boxed{\quad
 \operatorname{Var}_hF
 \le\tfrac12\operatorname{Tr}(ACAC)
       +(Am+u)^{\mathsf T}C(Am+u).\quad}
 \tag{TSc14}
\]

**证明。** 精确相减得到
\[
 F(\sigma)-F(\tau)=2q^{\mathsf T}(At+u),\qquad
 \operatorname{Var}_hF=2E\big[(q^{\mathsf T}(At+u))^2\big].
\]
展开为 \(AA,Au,uu\) 三组。所有系数非负，逐项用 TSc11–12。第一组成为
\[
 \frac12\sum_{j,l,i,k}A_{ji}A_{lk}C_{jl}C_{ik}
 +\sum_{j,l,i,k}A_{ji}A_{lk}C_{jl}m_im_k
 =\tfrac12\operatorname{Tr}(ACAC)+(Am)^{\mathsf T}C(Am).
\]
交叉项至多 \(2(Am)^{\mathsf T}Cu\)，最后一项恰为 \(u^{\mathsf T}Cu\)。三组相加即证。这个界直接针对真实中心化评分，并非从未中心化 Gaussian 配对扣除一个未经支付的量。 \(\square\)

\(A\) 无须半正定。它的系数正性用于展开，\(C\) 的半正定性只在明确的二次型估计中使用。本式与 TL42 的 ghost 迹不同：后者的额外
\((m^{\mathsf T}Am+2u^{\mathsf T}m)^2/2\)
在本证明中从未出现；TSc14 中的线性相干项却不可删除。

## 3. 临界矩阵控制整个温度路径

取
\[
 \mu_s(\sigma)\propto
 \exp\{\tfrac12\sigma^{\mathsf T}(J+sA)\sigma+(h+su)\cdot\sigma\},
 \quad s\ge0,\quad h,u\ge0.
 \tag{TSc15}
\]
记其 \(m_s,C_s\)，同内部耦合零场律的二点矩阵为 \(G_s\)，并设
\[
 G=G_0,\quad B=G^{1/2}AG^{1/2},\quad b=\|B\|_{\rm op},\quad
 T=\operatorname{Tr}B^2,\quad v=Am_0+u,\quad w=G^{1/2}v,\quad W=w^{\mathsf T}w.
\]
有限正支持使 \(G\) 正定。\(A,B\) 可以不定。对 \(0\le sb<1\)，定义
\[
 X_s=(I-sGA)^{-1}G
     =G^{1/2}(I-sB)^{-1}G^{1/2}.
 \tag{TSc16}
\]
\(GA\) 与 \(B\) 相似，且 \(GA\) 逐项非负，因此该逆矩阵有逐项非负的 Neumann 展开。\(b=0\) 的情形按常值公式解释。

### 3.1 Riccati 与均值比较均有独立微分证明

零场四点配对界在**每一个**有限温度 \(s\) 成立。直接微分二点函数给
\[
 0\le (G_s)'_{xy}
 =\sum_{\{i,j\}}A_{ij}\operatorname{Cov}_s(\sigma_x\sigma_y,\sigma_i\sigma_j)
 \le(G_sAG_s)_{xy}.
 \tag{TSc17}
\]
配对界包括重合标签，所以 \(x=y\) 或共享端点也覆盖。另一方面 \(X'_s=X_sAX_s\)，两者初值相同。映射 \(M\mapsto MAM\) 在非负矩阵锥内逐项递增。有限维比较定理遂给
\[
 G_s\le X_s\quad\hbox{逐项}.
 \tag{TSc18}
\]
具体地，在任一 \(sb<1\) 的紧子区间中，该多项式映射有有限 Lipschitz 常数；两矩阵差的最大正部满足积分 Gronwall 不等式且初值为零，因此始终为零。这不是 Loewner 序断言。

正场路径上，GKS 与 TSc13 给
\[
 0\le m'_s\le C_s(Am_s+u)\le G_s(Am_s+u)\le X_s(Am_s+u).
\]
线性正锥比较及直接代入的等式解给
\[
 m_s\le m_0+sX_sv,\qquad
 Am_s+u\le(I-sAG)^{-1}v.
 \tag{TSc19}
\]
证明中 \(h+su\ge0\) 始终成立；没有把这条 GHS 路径写到混合符号外场。

把 TSc14 用于每个 \(s\)，再用 TSc18–19 的逐项正性，获得真正路径 Fisher 上界
\[
 \boxed{\quad
 I_s:=\operatorname{Var}_{\mu_s}F
 \le\frac12\operatorname{Tr}[B^2(I-sB)^{-2}]
       +w^{\mathsf T}(I-sB)^{-3}w.\quad}
 \tag{TSc20}
\]
例如第二项来自
\[
 [(I-sAG)^{-1}v]^{\mathsf T}X_s[(I-sAG)^{-1}v]
 =w^{\mathsf T}(I-sB)^{-3}w.
\]
其逆矩阵三次幂有明确来源，不是一次协方差控制就可省略的路径反馈。

零场 \(h=u=0\) 时 \(m_0=w=0\)，TSc20 给只有第一项的路径控制。TG 已证明对应的中心化指数函数上界，但它明确未从函数序推出正参数的二阶导数序；此处 TSc17–20 提供了缺少的独立理由。

### 3.2 两倍似然与精确谱积分

令 \(g(s)=\log\mu_0e^{s(F-\mu_0F)}\)，则 \(g''(s)=I_s\)。对 \(2\delta b<1\)，
\[
 \log(1+\chi^2(\mu_\delta\Vert\mu_0))
 =g(2\delta)-2g(\delta)
 =\int_0^\delta\int_0^\delta I_{s+t}\,ds\,dt.
 \tag{TSc21}
\]
设 \(\lambda_i\) 为 \(B\) 的全部特征值、\(w_i\) 是 \(w\) 在同一正交特征基中的坐标。TSc20 的积分精确为
\[
 \log(1+\chi^2)
 \le\frac12\sum_i\log\frac{(1-\delta\lambda_i)^2}{1-2\delta\lambda_i}
 +\delta^2\sum_i\frac{w_i^2}{(1-\delta\lambda_i)(1-2\delta\lambda_i)}.
 \tag{TSc22}
\]
\(\lambda_i=0\) 取连续延拓；其第二项为 \(\delta^2w_i^2\)。例如
\[
 \int_0^\delta\!\!\int_0^\delta
 (1-\lambda(s+t))^{-3}dsdt
 =\frac{\delta^2}{(1-\delta\lambda)(1-2\delta\lambda)}.
\]
全部负特征值保留，所有实际分母在所述区间为正。

由于
\[
 \frac{(1-\delta\lambda)^2}{1-2\delta\lambda}
 =1+\frac{\delta^2\lambda^2}{1-2\delta\lambda},
 \qquad \log(1+x)\le x\quad(x\ge0),
\]
得到
\[
 \log(1+\chi^2)
 \le\frac{\delta^2(T/2+W)}
 {(1-\delta b)(1-2\delta b)}.
 \tag{TSc23}
\]
这证明一般形式的 TSc3。若只需 Fisher 的粗界，也可由 TSc20 读出
\(I_s\le T/[2(1-sb)^2]+W/(1-sb)^3\)。
TSc22–23 使用真实三角积分，因此不需要把基准信息凭空延续到上侧。

## 4. 原最近邻正边界及相干项的空间局部化

TSc15 取
\[
 J=\beta_cA_R,\quad h=\beta_ck,\quad A=A_R,\quad u=k.
\]
其 \(\mu_s\) 恰是 \(\gamma^+_{R,c+s}\)，评分为
\[
 F_R^+(\sigma)=
 \sum_{\{x,y\}\subset\Lambda_R,\ x\sim y}\sigma_x\sigma_y
 +\sum_xk_x\sigma_x.
\]
全负边界由全体自旋翻转得到同一个似然预算。对混合边界不作这个推断。

已有 TG 的原临界 IR 和壳层计数给
\[
 b_R\le474C_{\rm IR}R^2,\qquad
 T_R\le51516C_{\rm IR}^2R^4,\qquad S_R\le2133C_{\rm IR}R^5.
 \tag{TSc24}
\]
此外 \(0\le v_R\le6\mathbf1\)、\(T_R\le36\operatorname{Tr}G_R^2\le36S_R\)，故
\[
 \Xi_R\le18S_R+36S_R=54S_R.
\]
这只证明新窗口含旧 TL 的充分条件，不把两个有限量的比值趋零当作已证事实。

### 4.1 整个深度剖面的求和

令
\[
 d_R(x)=R-|x|_\infty,\qquad \Sigma_j=\{x:d_R(x)=j\},\quad 0\le j\le R.
\]
当 \(d_R(x)\ge1\)，其每个内部邻居离边界至少 \(d_R(x)-1\)，正边界域单调性给
\[
 (v_R)_x\le6a_{d_R(x)-1}.
\]
当 \(d_R(x)=0\)，直接使用 \((v_R)_x\le6\)。记 \(c_0=1,c_j=a_{j-1}\) (\(j\ge1\))，于是
\[
 v_R(x)\le6c_j\quad(x\in\Sigma_j),\qquad
 \sum_{j=0}^Rc_j=H_R.
 \tag{TSc25}
\]

对任意两层 \(\Sigma_j,\Sigma_l\)，原点态 IR 给
\[
 \sum_{x\in\Sigma_j,\ y\in\Sigma_l}G_R(x,y)
 \le5508C_{\rm IR}R^3\quad(R\ge1).
 \tag{TSc26}
\]
为核对几何，\(\Sigma_l\) 包含于六张边长至多 \(2R+1\) 的格平面。固定 \(x\)，对每张平面的切向位移求和有
\[
 \sum_{u,v=-2R}^{2R}\frac1{1+\max(|u|,|v|)}
 =1+\sum_{r=1}^{2R}\frac{8r}{1+r}\le17R.
\]
六面至多 \(102R\)，而 \(|\Sigma_j|\le6(2R+1)^2\le54R^2\)，即得 TSc26；中心单点层也包含在这个上界中。重叠面只会使所用上界更大。

代入 TSc25，
\[
 W_R\le198288C_{\rm IR}R^3H_R^2,\qquad
 \Xi_R\le25758C_{\rm IR}^2R^4+
          198288C_{\rm IR}R^3H_R^2.
 \tag{TSc27}
\]
临界磁化连续性给 \(a_r\downarrow0\)，Cesàro 平均遂给 \(H_R/R\to0\)，证明 TSc7。空间求和没有把相干项估成所有自旋的常数上界，也未假设一个未知表面指数。

便于使用的充分热条件因此是
\[
 \delta_N\{R_N^2+R_N^{3/2}H_{R_N}\}\longrightarrow0.
 \tag{TSc28}
\]
如果另有 \(a_r\le C(1+r)^{-1/2}\)，则 \(H_R=O(R^{1/2})\)，TSc28 才退化为 \(\delta_NR_N^2\to0\)。这个额外输入当前未证；H2 本身不被认作它的证明。

## 5. 正边界似然怎样比较任意真实无限态

这一节是新窗口与旧条件似然窗口的不同之处。全部随机序比较在**同一逆温**进行；跨逆温的比较只用似然与中心化 Cauchy–Schwarz。

设 \(\nu\in\mathcal G(\beta_c+\delta,0)\)，\(\mu=\mu_c|_{\Lambda_R}\)。记
\(P_\delta^\pm=\gamma^\pm_{R,c+\delta}\)、\(P_0^\pm=\gamma^\pm_{R,c}\)。
DLR 及共同单调热浴给
\[
 P_\delta^-\preceq\nu|_{\Lambda_R}\preceq P_\delta^+,\qquad
 P_0^-\preceq\mu\preceq P_0^+.
 \tag{TSc29}
\]
这些关系允许 \(\nu\) 的实际外界任意混合正负且依赖温度。

**半振幅输运引理。** 对实函数 \(F\)，若单坐标翻转的全振幅至多 \(2\ell_x\)，\(\ell_x\ge0\)，则
\[
 \boxed{\quad
 |\nu F-\mu F|
 \le3\varepsilon\sqrt{\ell^{\mathsf T}G_R\ell}
       +3m_R\cdot\ell,\qquad
 \varepsilon=\varepsilon_{R,\delta}.\quad}
 \tag{TSc30}
\]

**证明。** 令 \(L=\sum_x\ell_x\sigma_x\)。同温度的有序耦合给
\[
 |\nu F-P_\delta^+F|
 \le P_\delta^+L-\nu L\le2P_\delta^+L,
 \qquad |P_0^+F-\mu F|\le P_0^+L.
\]
第一步的最后一式用了 \(P_\delta^-L=-P_\delta^+L\)，第二式用了临界自由态的零均值。这里不要求两个不同温度的极端态有序。

在 \(P_0^+\) 下 \(L+F,L-F\) 均递增，FKG 因而给
\[
 \operatorname{Var}_{P_0^+}F\le\operatorname{Var}_{P_0^+}L
 \le\ell^{\mathsf T}G_R\ell.
\]
后一步也由第 2 节的正场截断比较直接成立。TSc3 的中心化似然比较于是给
\[
 |P_\delta^+F-P_0^+F|\le\varepsilon
       \sqrt{\ell^{\mathsf T}G_R\ell},\qquad
 P_\delta^+L\le P_0^+L+\varepsilon
       \sqrt{\ell^{\mathsf T}G_R\ell}.
\]
三项相加且 \(P_0^+L=m_R\cdot\ell\)，即证 TSc30。 \(\square\)

虽然有序耦合的上侧边界差含 \(m_{R,c+\delta}^+\)，本证明把其**源加权均值**用临界正边界的中心化 \(L^2\) 比较控制。若改成逐点粗界再乘活动体积，会丢失这个机制。TSc30 不给任意 signed 核的新 \(\chi^2\) 界，也不宣称整个无限配置空间的 TV 距离小。

## 6. 全部源的一致高矩与真实无限尾

以下 \(N\) 为充分大实数，\(R\ge8N\)，\(r=\lfloor R/2\rfloor\)，且
\(2\delta b_R<1,\ \varepsilon,\kappa\le1\)，其中
\(\kappa=N^3a_r/\Gamma_N\)。常数可依赖 \(\psi\) 和固定 Schwartz 半范数。

### 6.1 基准块方差

取 \(\psi\) 的一个正 plateau。GKS 非负二点给该 \(O(N)\) 小盒的磁化方差至多 \(C_\psi\Gamma_N^2\)。任一固定倍数 \(O(N)\) 盒可用固定有限数目的整数平移小盒覆盖；临界平移不变性与 \(L^2\) 三角不等式给同阶上界。故对物理单位块
\[
 Q_{j,N}=\{x:x/N\in j+[0,1)^3\}
\]
上 \(|b_x|\le w\)，有
\[
 |b|^{\mathsf T}G_c|b|\le C_\psi w^2\Gamma_N^2.
\]
有限自由域比较允许以 \(G_R\) 替换 \(G_c\)。对
\(p_m(f)=\sup_u(1+|u|_\infty)^m|f(u)|,\ m>3\)，再对所有块作 \(L^2\) 三角求和，得到
\[
 V_b:=|b|^{\mathsf T}G_R|b|
 \le C_mp_m(f)^2\Gamma_N^2
 \quad\hbox{若 }|b_x|\le|f(x/N)|.
 \tag{TSc31}
\]
任意截断的格点源同样适用，\(|f|\) 不需光滑。这一固定正源用途与已审 TL24–26 一致，未导入新的临界纯幂。

### 6.2 只有线性源的 signed 场比较需要 DSS

TSc23 的零场特例给同盒自由温度似然，其 \(\chi^2\) 不超过 \(e^{q_{R,\delta}}-1=\varepsilon^2\)。基准零场四阶配对于是给
\[
 |b|^{\mathsf T}G_{R,c+\delta}^f|b|
 \le(1+\sqrt2\,\varepsilon)V_b.
 \tag{TSc32}
\]
具体地，对 \(M_{|b|}\) 的二阶矩用中心化似然，
\(\operatorname{Var}_c(M_{|b|}^2)\le2V_b^2\)。这一控制不用上侧无限二点函数。

正边界似然与正场截断比较给
\[
 P_\delta^+M_{|b|}
 \le m_R\cdot|b|+\varepsilon\sqrt{V_b}.
\]
对于同温度的任意外界 \(\eta\)，磁化逐点夹在正负边界之间，因此
\[
 |\gamma^\eta_{R,c+\delta}M_b|
 \le m_R\cdot|b|+\varepsilon\sqrt{V_b}.
 \tag{TSc33}
\]

另采用 Ding–Song–Sun 的任意实外场二点截断比较，亦即已审 TL5–7 的输入。在同一个内部耦合的有限图，任意 signed \(h,b,t\) 满足
\[
 \mu_h e^{t(M_b-\mu_hM_b)}
 \le \exp\{t^2|b|^{\mathsf T}G_{\rm free}|b|/2\}.
 \tag{TSc34}
\]
证明沿实际外场 \(h+tb\) 对 \(\log Z\) 两次积分；所有 signed 场由 DSS 覆盖。此处仅使用线性源的二阶截断比较，**没有**将零场四点或第 2 节双副本负相关推广到 signed 场。

当源支撑在 \(\Lambda_r\)，正边界域单调性给 \(m_R(x)\le a_r\)。TSc31–34、格点绝对求和及 Gaussian 尾积分共同给
\[
 \|M_b/\Gamma_N\|_{L^p(\gamma^\eta_{R,c+\delta})}
 \le C_m\sqrt p\,p_m(f),\qquad p\ge2,\quad
 |b_x|\le|f(x/N)|,\quad\operatorname{supp}b\subset\Lambda_r.
 \tag{TSc35}
\]
均值项已支付为 \(C(\kappa+\varepsilon)p_m(f)\)，并未设为零。临界正边界与自由边缘同样成立。对 \(\nu\) 的真实外界作 DLR 混合，统一界保持。

### 6.3 平移块与尾部

每个 \(Q_{j,N}\) 附近可取半径 \(R\) 的整数平移盒，使其处于内半盒。同一临界 \(G_R,m_R,\Xi_R,a_r,\Gamma_N\) 适用；\(\nu\) 的各块外界分布可以完全不同。因而
\[
 \left\|\Gamma_N^{-1}\sum_{x\in Q_{j,N}}b_x\sigma_x\right\|_{p,\nu}
 \le C\sqrt p\,\sup_{Q_{j,N}}|b_x|.
 \tag{TSc36}
\]
Minkowski 给所有实 Schwartz \(f\) 的
\[
 \|Z_N(f)\|_{p,\nu},\ \|X_N(f)\|_{p,\mu_c}
 \le C_m\sqrt p\,p_m(f),
\]
\[
 \left\|\Gamma_N^{-1}\sum_{x\notin\Lambda_r}
 f(x/N)\sigma_x\right\|_{p,\nu}
 \le C_m\sqrt p\,p_m(f)(N/R)^{m-3}.
 \tag{TSc37}
\]
临界边缘也满足相同尾界。固定 \(N\) 下源绝对可和，因此这些 \(L^p\) 极限就是实际无限格点场；没有留下发散的确定性 \(N^3/\Gamma_N\) 尾系数。

## 7. 整个场、混合矩和固定纯幂

令
\[
 \rho(u)=(1+|u|_2^2)^{-2},\qquad
 \mathcal H_s=\{T:\rho T\in H^{-s}(\mathbb R^3)\},\qquad s>3/2.
\]
在第 6 节条件下，对每个有界 Lipschitz \(F\)，
\[
 |\nu F(Z_N)-\mu_cF(X_N)|
 \le C_s(\varepsilon+\kappa+N/R)\operatorname{Lip}(F).
 \tag{TSc38}
\]
对所有固定 \(k\ge1\) 及全部实 Schwartz \(f_1,\ldots,f_k\)，
\[
 \left|\nu\prod_iZ_N(f_i)-\mu_c\prod_iX_N(f_i)\right|
 \le C_{k,m}\left[
 \varepsilon+(\varepsilon+\kappa)^{1/3}+(N/R)^{m-3}\right]
 \prod_ip_m(f_i).
 \tag{TSc39}
\]

**场律证明。** 先截到 \(\Lambda_r\)。有限配置函数
\(F(\Gamma_N^{-1}\sum_{x\in\Lambda_r}\sigma_x\delta_{x/N})\)
的半振幅至多
\[
 \ell_x=C_s\operatorname{Lip}(F)\,\rho(x/N)/\Gamma_N.
\]
TSc31 给 \(\ell^{\mathsf T}G_R\ell\le C_s\operatorname{Lip}(F)^2\)，临界磁化给
\(m_R\cdot\ell\le C_s\kappa\operatorname{Lip}(F)\)。TSc30 支付内源。

对尾部，在每个物理块上把
\(\rho(x/N)e^{-i\xi\cdot x/N}\)
的实、虚部分开使用 TSc36，再积分
\((1+|\xi|^2)^{-s}d\xi\)。单块的 \(L^2(\nu;\mathcal H_s)\) 范数至多
\(C_s(1+|j|)^{-4}\)。Hilbert 空间 Minkowski 给两边尾范数至多 \(C_sN/R\)。相加即证 TSc38。所有频率使用同一配置函数；未由逐项 covariance 比较推断 Loewner 序。

**矩证明。** 内源先按
\(\nu\to P_\delta^+\to P_0^+\to\mu_c\)
分成三项。第一步用同温度有序耦合和 TSc33，源差 \(D_i\) 的 \(L^1\) 范数至多
\(C(\kappa+\varepsilon)p_m(f_i)\)；两边 TSc35 给 \(L^4\) 范数至多 \(Cp_m(f_i)\)。因此
\[
 \|D_i\|_2\le\|D_i\|_1^{1/3}\|D_i\|_4^{2/3}
 \le C(\kappa+\varepsilon)^{1/3}p_m(f_i).
\]
对乘积望远镜分解，Cauchy–Schwarz 支付这个源差，其他因子用固定高矩和 Hölder。第三步同理，误差为 \(C\kappa^{1/3}\)。中间温度步用 TSc3 的 \(L^2(P_0^+)\) 密度与临界正边界固定高矩，误差为 \(C\varepsilon\)。最后 TSc37 处理两边真实尾，合并得 TSc39。这个矩误差的温度小参数允许以 \(1/3\) 次方出现；没有把旧 TL 的线性温度矩速率不经证明照搬。

全块和同时给 \(X_N,Z_N\) 在 \(\mathcal H_s\) 中的一致二阶界。令
\[
 \mathcal K_s=\{T:(1+|u|^2)^{-3}T\in H^{-s-1}\}.
\]
\(\mathcal H_s\to\mathcal K_s\) 的嵌入在非加权坐标中是乘以
\((1+|u|^2)^{-1}\)，然后降低一个 Sobolev 阶。紧支撑截断由局部 Rellich 的对偶给紧性，尾乘子及所需有限阶导数的范数趋零，因此该嵌入紧。对 Schwartz 有界集 \(\mathcal B\)，
\[
 \sup_{f\in\mathcal B}|T(f)|
 \le\|T\|_{\mathcal K_s}
 \sup_{f\in\mathcal B}\|(1+|u|^2)^3f\|_{H^{s+1}},
\]
后一个因子有限，故 \(\mathcal K_s\to\mathcal S'_\beta\) 强对偶连续。于是两族在较弱 Hilbert 空间紧；TSc38 在该空间仍使 BL 距离趋零，从而有同一组子序列极限。可数 Schwartz 坐标分离分布，故若一族存在强 \(\mathcal S'\) 场极限，另一族有相同极限。这里没有将同一 Hilbert 大球误当成自身范数紧集。

固定有限源和复紧集，TSc37 的 \(C\sqrt p\) 增长使指数 Taylor 级数尾一致可控；TSc39 逐阶比较系数，得到整个变换在复紧集上一致接近，Cauchy 公式给固定阶导数比较。固定 \(N\) 的绝对可和格点源保证其本身 entire。

TSc5 自动给 \(\delta_Nb_{R_N}\to0\)，因为
\(b_R^2\le T_R\le2\Xi_R\)；同时 \(\varepsilon_{R_N,\delta_N}\to0\)。因此全部上述小性条件最终成立，没有实尺度子序列。

为恢复题面的同一固定 \(c>0,\Delta\in(1/2,1)\)，令
\[
 d_N=cN^{\Delta-3}\Gamma_N,\qquad
 \Phi_{1/N}=d_NX_N,\quad \widehat\Phi_N=d_NZ_N.
\]
若任一侧在此固定规范下已有全部混合矩收敛及非零有限参考方差，则 TSc39 的一、二阶比较及
\(E X_N(\psi)^2=1\)
迫使 \(d_N^2\) 趋于同一个正有限值；上侧可能非零的均值也趋零。乘上有界的 \(d_N\) 后，场律、混合矩及整个变换双向转移。非 Gaussian、OS/聚类、分离点光滑性与有限像 Möbius 协变若某侧已证，属于同一个极限而继承；本稿自身不产生这些性质。

## 8. 非空窗口、有限校准和禁止推断

### 8.1 原临界数据定义的确定窗口

GKS 给 \(\Gamma_N^2\ge c_\psi N^3\)。沿用旧 TL 的确定半径选择
\[
 R_N=\min\{R\in\mathbb N:R\ge\lceil N^2+8N\rceil,\
 a_{\lfloor R/2\rfloor}\le N^{-2}\}.
\]
临界磁化连续性保证非空。任取
\[
 0\le\delta_N\le\frac1{N\sqrt{\Xi_{R_N}}},
 \tag{TSc40}
\]
就满足 TSc5。原 NN 非平凡盒有 \(T_R>0\)，所以分母非零。TSc7 说明这个显式允许上界相较于旧 IR 选择 \(N^{-1}R_N^{-5/2}\) 有趋于无穷的倍率，但并未给 \(R_N\) 的多项式上界。因此仍没有无条件的 \(N^{-q}\) 温度宽度，更未证明全体 \(\delta_NN^2\to0\) 都覆盖真实无限态。

### 8.2 原 NN signed 场校准

取 \(\mathbb Z^3\) 中相邻的两个活动点 \(0,e_1\)，逆温
\(\tanh\beta=1/8\)。每点有五个外邻，固定图样使外邻自旋和为 \((3,-3)\)，可由第一点四正一负、第二点一正四负实现。各外邻集合不重合。这是原最近邻 DLR 核；此校准温度不被冒充 \(\beta_c\)。

令 \(m=E\sigma_0=-E\sigma_{e_1}\)，\(c_*=E\sigma_0\sigma_{e_1}\)。精确枚举或直接双曲正切公式给
\[
 m=\frac{103448}{323017},\qquad c_*=-\frac{1528}{323017}.
\]
只改变内部这一条 NN 边、外场保持固定，其 bond 评分是
\(Q=\sigma_0\sigma_{e_1}\)。若将 TSc14 错用于 signed 场并取 \(u=0\)，错误代理为
\[
 \tfrac12\operatorname{Tr}(ACAC)+(Am)^{\mathsf T}C(Am)
 =1+c_*^2-2m^4.
\]
真实方差为 \(1-c_*^2\)，超出代理的严格差为
\[
 2(m^4-c_*^2)
 =\frac{228556498321261918080}{10886831904068833679521}>0.
 \tag{TSc41}
\]
所以正场双副本不等式的 signed 扩展确实失败。这不是对 TL 或原临界模型连续性的反例，也不声称否定某个尚未提出的新 signed 评分界。

同一两活动点、全正外界计数 \((5,5)\) 的原温度评分，实际 Fisher 信息严格大于仅保留
\(\operatorname{Tr}(ACAC)/2\)
的值，新 checker 精确核对这一点。因此即使正边界成立，也不能把 TSc14 的线性相干成本全部删掉。

### 8.3 三个未采用的捷径

1. 零场 \(R^4\) 能量成本已在 TG；只换成 Riccati 语言而不给新正边界评分或无限态机制，不算本稿推进。
2. 跨 \(\beta\) 的 GKS 关联函数单调性不等于完整自旋测度的随机序。TSc29 仅同温度，TSc30 的跨温度步骤明确使用似然。
3. 对任意 signed 场没有本稿的分歧集合 FKG 证明。TSc34 只使用已发表 DSS 的二点截断比较；TSc41 阻止静默移植四点分解。有限支持热倾斜也不被当作均匀上侧无限 Gibbs 态。

## 9. 来源、实际读取、执行与独审边界

本批先全文读当前 AGENTS 临时副本、ENTRY、input/problem.md、input/README.md，再独立形成复合评分/Riccati 候选。随后全文读本 unit 的 thermal-geometry、thermal-window、thermal-localization 三主稿及对应三个 work/review；完整数学采用范围已在前文说明。初次合并输出截断，随后分段补齐。没有以 PASS 标签替代证明，也没有读取其他 unit 或 AGENTS2。

主要原始来源与此次实际范围：

- Joel L. Lebowitz，GHS and other Inequalities，Commun. Math. Phys. 35 (1974), 87–92，DOI 10.1007/BF01646608，[作者 PDF](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf)。全文六页提取文本已读，重点是 §2 的 Percus 变量、分歧集合因子化、域配分函数引理与 FKG。OCR 存在公式缺失；三页截图及一次重取只返回占位文本，**没有视觉核对成功**。本稿 TSc9–14 的所需公式与重复指标均自行完整推导，不以损坏 OCR 公式为唯一依据。不主张双副本负相关本身为新定理。
- Ding–Song–Sun，[arXiv:2107.09243v3 PDF](https://arxiv.org/pdf/2107.09243)，13 页，页首 2022-03-28；本次直接读模型、Theorem 1.1、Corollary 1.3 (1.4) 与 Remark 1.4，renderer LF0–157。采用任意 signed 有限场的二点截断比较；没有在本次重读其完整 §2–3 证明。其完整既有采用证明范围在已全文读取的 TL 及 TL-review 中核对，不冒称本次又读完该原始证明。
- Duminil-Copin–Panis，[arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)，2025-01-10；本次实际读模型、原无限自由态、引言及 (1.6) 的语境，renderer LF33–79；只采用经典三维原 NN 临界 IR 点态上界。返回的后续下界/尖锐长度文本未作为新前提。
- Aizenman–Duminil-Copin–Sidoravicius，[arXiv:1311.1937v3 PDF](https://arxiv.org/pdf/1311.1937)，33 页；本次核对模型/free/plus 约定、C1–C4、主定理语境、§1.4 的 Corollaries 1.4–1.5 及原 NN 三维应用。采用 \(m^+(\beta_c)=0\)，没有重审其整个无限随机流证明。

原始获取回执、精确文件身份保存在交接。没有历史首创声明，也不把标准相关不等式或高斯积分当成本批发明。主张的是此处明确原模型范围的评分、路径、边界剖面和无限态应用。

唯一新程序为 check/thermal_score.py，保存回执为 check/thermal_score.json。一次执行，Python 3.12.14，2026-10-12T00:36:13.136549+00:00 至 00:36:14.096261+00:00，**3845 exact assertions，PASS，execution_index=1**。前三个正场原 NN 图样（相邻两点、两个方形外界计数）检查全部重复指标双副本因子；连同立方单元的四个图样均检查正场 Fisher、GHS、Riccati/均值端点和两倍似然的有理放宽。立方单元的 replica_checks=false，未进行全部副本四指标检查。另一个相邻两点 signed 图样给 TSc41。没有估计 \(\beta_c\)，没有临界模拟。程序用 \(\tanh\delta=1/1009\)，以 \(\delta\le t/(1-t^2)\) 及 \(e^q-1\le q/(1-q)\) 支付有理放宽。它不替代一般解析证明。

**新 checker 执行 1；旧 checker 重跑 0；模拟 0。** 旧 pyc 保留。仅写授权的本主稿、交接和新 py/json，未作 Git/Forum 或共享文件写入。

形成期间 root 提供了同一深度剖面 IR 求和的六面版本，并提示将同温度随机序与跨温度似然明确分开；本稿已经自行形成相应壳层推导，但为避免独立性争议，将 root 记为提供形成性意见者。独审应由未参与此稿形成的非贡献者承担，不能由本作者或 root 自签独立 PASS。其他本批分支在其冻结前未由本作者参与形成或互审。

## 10. 结论边界

本稿用正边界的真实复合评分替代单纯振幅包络，并用同温度夹逼把正边界似然转成任意无限态的增长场比较。热预算保留可测的临界量 \(\Xi_R\)，边界预算仍是 \(N^3a_{R/2}/\Gamma_N\)。空间剖面证明 \(\Xi_R=o(R^5)\)，但没有支付使它达到 \(O(R^4)\) 的未知临界正边界幂律。

完整原题的纯幂存在性、唯一全实网格标度极限、严格非 Gaussian 幅度、OS/聚类及完整 Möbius 协变继续 OPEN。本稿提供一个更细的原模型返回接口，不将窗口本身认作非 Gaussian 共形场的构造。
