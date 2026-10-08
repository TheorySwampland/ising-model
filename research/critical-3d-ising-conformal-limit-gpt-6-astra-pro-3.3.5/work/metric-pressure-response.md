# 原应力实倾斜下的条件 Gaussian 压强与局部 Gibbs 稳定性

2026-10-08，第十五批。作者：spectral_coercivity。重要结论待非作者独审。

本稿沿 [RR](residual-recovery-response.md) 的真实奇偶消去继续。
新结果是：无需原应力源或剩余预测源的统一指数矩，
仍能在任意固定实倾斜背景下，把被消去的条件创新压强精确识别为一个严格正的 Gaussian 二次项。
支付未知实权的方法是原临界 Gibbs 唯一性和一个逐盒、逐边界的弱局部扰动估计。
它还给出真实应力倾斜与真实预测倾斜之间的奇子格边缘 TV 收敛、完整配置 KL/TV 极限。

这些都是原临界无限自由态上的结果，不是把 RR 的辅助 Gaussian 行列式移植到 Ising。
剩余二次/四次预测源的压强仍未有界；原 Gram residual 指数尾、热浴涨落谱零原子消失、
非高斯正见证、完整 Ward 恒等式与原题共形全标度极限均未完成。
为免与同行 matched-pressure 的 MP 编号混淆，本文编号使用 MT。
来源、实际读幅、固定 ref/blob 和有限校准见 [来源记录](../input/metric-pressure-source.json)。

## 1. 原对象及继承的有限格点接口

始终令 \(\mu=\mu_{\beta_c}^{\mathrm f}\) 为题面的三维、单位最近邻、零场临界态。
固定非零 \(u\in\mathbb R^3\)、\(\sum_i u_i=0\)，固定非零实 Schwartz 函数 \(h\)。
\(N\ge1\) 为实数。无向边 \(e=\{x,x+e_i\}\) 的系数及源为
\[
 b_{N,e}=\tfrac12N^{-3/2}u_i[h(x/N)+h((x+e_i)/N)],
 \qquad F_N=\sum_e b_{N,e}\sigma_{e_-}\sigma_{e_+}.
 \tag{MT1}
\]
每个固定 N 的和在一致范数绝对收敛；移位求和给 \(\sum_e b_{N,e}=0\)，
故立方对称性给 \(\mu F_N=0\)。这就是既有原无迹键源，而非另选模型。

令 \(\mathcal E=\{x:\sum_i x_i\text{ 为偶数}\}\)，\(\mathcal O\) 为全体奇自旋生成的 sigma 代数。
对偶点 x 定义
\[
 H_x=\sum_{y\sim x}\sigma_y,\quad m_x=\tanh(\beta_cH_x),\quad
 B_{N,x}=\sum_{y\sim x}b_{N,\{x,y\}}\sigma_y,
\]
\[
 M_N=\mu(F_N\mid\mathcal O)=\sum_{x\in\mathcal E}m_xB_{N,x},
 \quad I_N=F_N-M_N,\quad
 V_N=\sum_{x\in\mathcal E}(1-m_x^2)B_{N,x}^2 .
 \tag{MT2}
\]
M、I 均在原态中心化；M 是原奇子格边缘上的真实预测。
给定 \(\mathcal O\)，偶自旋独立，原单点场为 \(\beta_cH_x\)。

RR42–47 的精确条件公式写为
\[
 K_N(\lambda)=\log\mu(e^{\lambda I_N}\mid\mathcal O)
 =\sum_{x\in\mathcal E}
 [\log\cosh(\beta_cH_x+\lambda B_{N,x})
  -\log\cosh(\beta_cH_x)-\lambda m_xB_{N,x}].
 \tag{MT3}
\]
对全部实 \(\lambda,N\)，有
\[
 0\le K_N(\lambda)\le\tfrac12\lambda^2\sum_xB_{N,x}^2\le C_h\lambda^2,
 \quad
 \left|K_N(\lambda)-\tfrac12\lambda^2V_N\right|
 \le C_h|\lambda|^3N^{-3/2}.
 \tag{MT4}
\]
这里及下文常数可以依赖固定 \(\beta_c,u,h\)，但不依赖 N 或参数紧集中的具体参数。
直接由 Schwartz 估计，
\[
 \max_x|B_{N,x}|\le C_hN^{-3/2},\quad
 \sum_xB_{N,x}^2\le C_h,\quad
 \sum_x|B_{N,x}|^3\le C_hN^{-3/2}.
 \tag{MT5}
\]
这些是逐配置确定界，不需要任何倾斜矩。

RR 已证明原 F 与 M 的正负 Laplace 在同一参数处的统一有界性等价。
RR47 留下的准确问题是：能否在未知权 \(e^{tM_N}\) 下用固定常数替换随机 \(V_N\)？
本稿回答这一局部接触问题；不会从替换成功推断 \(M_N\) 的 Laplace 有界。

## 2. 弱非平移多体扰动的统一 DLR 引理

### 2.1 外部输入与有限盒磁化

采用已发表的临界连续性定理：
三维最近邻铁磁零场 Ising 在 \(\beta_c\) 的 plus 磁化为零，Gibbs 态唯一。
所用原始来源为 Aizenman–Duminil-Copin–Sidoravicius，
[arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937v3)，
Corollaries 1.4–1.5、完整 §3.3，以及 Appendix B Proposition B.1。
本批重新读取上述陈述和后两处证明；随机流核心 Theorem 1.2 作为已发表输入，
不声称重证其完整来源链。

置 \(\Lambda_R=[-R,R]^3\cap\mathbb Z^3\)，R 为非负整数，并令
\[
 m_c(R)=\mu_{\Lambda_R,\beta_c}^{+}(\sigma_0).
 \qquad m_c(R)\downarrow0.
 \tag{MT6}
\]
这里只采用趋零，不采用任何临界磁化幂次或速率。

### 2.2 任意 boundary 的核估计

允许给原有限范围相互作用加入实、多体、非平移不变势 \(\Psi=(\Psi_A)\)，
约定 Gibbs 权额外乘 \(\exp(\sum_A\Psi_A)\)。
假定 A 的直径一致有限，并且
\[
 \delta=\sup_z\sum_{A\ni z}\|\Psi_A\|_\infty<\infty .
 \tag{MT7}
\]
令 \(\nu\) 为这套扰动规格的任意无限体积 Gibbs 态；不要求其唯一、铁磁或翻号对称。
对支撑 \(S\subset\Lambda_a\)、\(\|f\|_\infty\le B\) 的局部 f，
所有 \(R>a\)、移位 x 和外部自旋 \(\tau\)，有
\[
 \left|\gamma_{\Lambda_R+x}^{\Psi,\tau}(f\circ\tau_x)-\mu f\right|
 \le 2B\,[\,|S|m_c(R-a)+|\Lambda_R|\delta\,].
 \tag{MT8}
\]
平移记号只表示把同一局部函数放到 x；扰动本身并不平移。
若右边大于 \(2B\)，当然可截断为 \(2B\)。

**证明。** 先取 \(\Psi=0\)。有限盒中原铁磁规格的任意两种边界，
以及原态局部 law 的边界混合，可用同一组单调热浴随机数耦合在 plus/minus 极端配置之间。
有限体积链不可约，取平稳耦合即可；不使用扰动规格的单调性。
在 \(z\in S+x\) 处极端自旋不同的概率等于
\((\mu^+\sigma_z-\mu^-\sigma_z)/2=\mu^+\sigma_z\)，
由 plus 域单调性至多 \(m_c(R-a)\)。
任一中间配置若在 S 上不一致，极端配置也必有不一致，故 union bound 给
原边界核与 \(\mu\) 的 S 边缘 TV 至多 \(|S|m_c(R-a)\)。
对有界 f 的期望差至多该 TV 的 \(2B\) 倍。

现在固定同一边界 \(\tau\)。扰动中与盒相交的势之和 \(U_\Lambda^\tau\) 满足
\[
 \|U_\Lambda^\tau\|_\infty
 \le\sum_{A:A\cap\Lambda\ne\varnothing}\|\Psi_A\|_\infty
 \le|\Lambda|\delta.
 \tag{MT9}
\]
即使势跨越盒边界也已计入；最后一步按盒内至少一个顶点计数。
沿 \(sU_\Lambda^\tau\)、\(s\in[0,1]\) 插值，
\(\partial_s\gamma_s f=\operatorname{Cov}_{\gamma_s}(f,U_\Lambda^\tau)\)，
绝对值至多 \(2B|\Lambda|\delta\)。积分后与原核估计相加，得到 MT8。
该步骤允许任意 signed 多体势，未要求增强耦合受 \(\beta_c\) 支配。证毕。

对扰动态本身积分 MT8，并使用 DLR，给
\[
 \sup_x|\nu(f\circ\tau_x)-\mu f|
 \le 2B[|S|m_c(R-a)+|\Lambda_R|\delta].
 \tag{MT10}
\]
若 \(\|g\|_\infty\le B'\) 且 g 对 \(\Lambda_R+x\) 外部可测，则
\[
 |\operatorname{Cov}_\nu(f\circ\tau_x,g)|
 \le4BB'[|S|m_c(R-a)+|\Lambda_R|\delta].
 \tag{MT11}
\]
证明是在 \(\nu[(f\circ\tau_x-\mu f)g]\) 中先条件到盒外，
再减 \((\nu(f\circ\tau_x)-\mu f)\nu g\)，两项分别由 MT8、10 控制。
g 可以依赖整个外部；无需其支撑大小有界。

因而若 \(\delta_n\to0\)，无论 \(\nu_n\) 选取哪个扰动 Gibbs 态，
任意移位的固定局部均值均趋于 \(\mu f\)；
两固定局部函数在任意距离趋于无穷的移位序列处，其协方差趋零。
量词为：先固定 R，取 \(n\to\infty\) 且两支撑最终分离，再令 \(R\to\infty\)。
若使用增长 R，必须额外检查 \(R^3\delta_n\to0\)。
这不是任意增长块的统一混合率，也不是临界 Poincare 常数。

### 2.3 加权接触量的实际自平均

设固定局部 v 支撑在 \(\Lambda_a\)，确定实权 \(w_{N,x}\) 满足
\(\sum_x|w_{N,x}|\le C\)、\(\sup_x|w_{N,x}|\le CN^{-3}\)；
可以只在偶子格取和。对上述任意扰动态，
\[
 \operatorname{Var}_\nu\!\left(\sum_xw_{N,x}v\circ\tau_x\right)
 \le C_v\left[(R/N)^3+m_c(R-a)+R^3\delta\right].
 \tag{MT12}
\]
证明：距离至多 \(R+a\) 的 pair 以局部有界性控制，其绝对加权和至多
\(C(R+a)^3\|w_N\|_\infty\|w_N\|_1\)；
其余 pair 用 MT11，再用 \(\|w_N\|_1^2\)。
均值与 \(\mu v\sum_xw_{N,x}\) 的差由 MT10 控制为
\(C_v[m_c(R-a)+R^3\delta]\)。
这证明了自平均是在真实扰动态下重新获得的，未搬用原态的方差界。

## 3. 未知实压强背景下的接触方差

固定 \(T<\infty\)，对 \(|t|,|\lambda|\le T\) 定义真正归一化的完整配置 law
\[
 \nu_N^{t,\lambda}(d\sigma)
 =\frac{e^{tM_N+\lambda I_N}}{\mu e^{tM_N+\lambda I_N}}\,\mu(d\sigma).
 \tag{MT13}
\]
每个 N 的源一致有界，因此分母有限正，定义不需要任何 N 一致矩。
\(\nu_N^{t,0}\) 是预测源倾斜，\(\nu_N^{t,t}\) 是原应力 pair 倾斜。

指数中 \(tM_N+\lambda I_N=\lambda F_N+(t-\lambda)M_N\)。
F 是小边势之和，M 是支撑在六个奇邻居上的 star 势之和。
一个顶点至多属于固定个 star，每个 star 势范数至多 \(\sum_{e\ni x}|b_{N,e}|\)。
故它给原规格的一个实际扰动，满足
\[
 \delta_N^{t,\lambda}\le C_h(|\lambda|+|t-\lambda|)N^{-3/2}
 \le C_{h,T}N^{-3/2}.
 \tag{MT14}
\]
这些势全局绝对可和；把密度在有限盒内条件化，直接得到对应 DLR 规格。
未知总压强只出现在归一化常数，不进入局部核差。
不把奇边缘当作原 pair 模型，而是在完整原配置上使用 MT8。

定义固定局部函数
\[
 U_x=\sum_{i=1}^3u_i(\sigma_{x+e_i}+\sigma_{x-e_i}),\qquad
 v_x=(1-m_x^2)U_x^2,
\]
\[
 \chi=\tfrac12\,\mu v_0\,\|h\|_2^2 .
 \tag{MT15}
\]
Schwartz 的带权 Taylor 估计给逐配置
\[
 B_{N,x}=N^{-3/2}h(x/N)U_x+
 O_h\!\left(N^{-5/2}(1+|x|/N)^{-8}\right),
\]
\[
 \left\|V_N-N^{-3}\sum_{x\in\mathcal E}h(x/N)^2v_x\right\|_\infty
 \le C_hN^{-1}.
 \tag{MT16}
\]
偶子格密度为 \(1/2\)，其 Schwartz Riemann 和误差为 \(O_h(N^{-1})\)，
故 MT15 的二分之一不能省略。

对整数 \(2\le R\le N\)，置
\[
 \epsilon_N(R)=N^{-1}+
 \left[m_c(R-1)+R^3N^{-3/2}+(R/N)^3\right]^{1/2}.
 \tag{MT17}
\]
MT10–12、14–16 给
\[
 \sup_{|t|,|\lambda|\le T}
 \nu_N^{t,\lambda}|V_N-\chi|
 \le C_{h,T}\epsilon_N(R),\qquad
 \sup_{|t|,|\lambda|\le T}
 \nu_N^{t,\lambda}(V_N-\chi)^2\longrightarrow0.
 \tag{MT18}
\]
第二项也由相同方差和均值估计直接得出；V 有确定一致上界。
若括号中的粗误差大于一，用该上界截断即可，因此无需另设小参数条件。
例如 \(R=\lfloor N^{1/4}\rfloor\)（充分大 N）使所有右项趋零。
更一般可取 \(R_N\to\infty\)、\(R_N=o(N^{1/2})\)。
这里给出有限尺度误差表达式，未给 \(m_c\) 未知的幂次速率。

\(\chi\) 严格正，并有一个只用有限能量的下界。令
\(s_*=\operatorname{sech}^2(6\beta_c)>0\)。
逐配置 \(1-m_0^2\ge s_*\)。
再对全部偶自旋条件化，六个奇邻居自旋独立且方差至少 \(s_*\)，故
\[
 \mu U_0^2\ge2s_*\sum_i u_i^2,\qquad
 \boxed{\ \chi\ge s_*^2|u|^2\|h\|_2^2>0.\ }
 \tag{MT19}
\]
这只是条件创新的白噪声接触幅度，不是非零连续应力张量幅度。

## 4. 同实参数的精确 Gaussian 压强增量

定义
\[
 \Delta_N(t,\lambda)
 =\log\mu e^{tM_N+\lambda I_N}-\log\mu e^{tM_N}.
 \tag{MT20}
\]
对任意固定 T，在 \(|t|,|\lambda|\le T\) 内一致地，
\[
 \boxed{\ 
 \left|\Delta_N(t,\lambda)-\tfrac12\lambda^2\chi\right|
 \le C_{h,T}\,[\,\epsilon_N(R)+N^{-3/2}\,]\longrightarrow0 .
 \ }
 \tag{MT21}
\]
**证明。** 对真实奇边缘条件化，
\(\Delta_N(t,\lambda)=\log\nu_N^{t,0}e^{K_N(\lambda)}\)。
MT4 给 K 与 \(\lambda^2V/2\) 的一致误差；V、K 均一致有界，
指数在此有界区间 Lipschitz。MT18 给
\(\nu_N^{t,0}e^{K_N(\lambda)}=e^{\lambda^2\chi/2}+O_T(\epsilon_N+N^{-3/2})\)。
两边均有正的一致下界，取 log 即得。证毕。

因此原 stress 压强满足
\[
 \boxed{\ \log\mu e^{tF_N}
 =\log\mu e^{tM_N}+\tfrac12t^2\chi+o_T(1).\ }
 \tag{MT22}
\]
这里两个 log 可以同时趋于正无穷，式子只识别其有限差。
结果对任意固定正负实参数成立，没有把“小 t 的近似”宣称为原压强全局有界。

RR48–50 的修正预测 \(M_N^0\) 在原奇边缘上是显式二次加四次多项式，
且 \(\|M_N-M_N^0\|_\infty\le C_hN^{-1/2}\)。
故相同结论进一步写为
\[
 \log\mu e^{tF_N}
 =\log\mu e^{tM_N^0}+\tfrac12t^2\chi+o_T(1).
 \tag{MT23}
\]
无需重新证明 RR 的 Walsh 展开，也不能删去其中带负系数的四次项。
本式精确锁定了剩余实际多体压强，仍没有估计其大小。

## 5. 真实倾斜中的创新 law 与条件方差

在 \(\nu_N^{t,\lambda}\) 下，给定 \(\mathcal O\) 后偶自旋仍独立，
但单点场精确变为 \(\beta_cH_x+\lambda B_{N,x}\)。
令
\[
 J_N(\lambda)=\sum_xB_{N,x}
 [\tanh(\beta_cH_x+\lambda B_{N,x})-m_x],
 \qquad
 W_N(\lambda)=\sum_xB_{N,x}^2
 \operatorname{sech}^2(\beta_cH_x+\lambda B_{N,x}).
 \tag{MT24}
\]
J、W 分别为 I 的实际条件均值与条件方差。
Taylor 和 MT5 逐配置给
\[
 \|J_N(\lambda)-\lambda V_N\|_\infty\le C_h\lambda^2N^{-3/2},
 \quad
 \|W_N(\lambda)-V_N\|_\infty\le C_h|\lambda|N^{-3/2}.
 \tag{MT25}
\]
于是全部固定参数紧集内一致，
\[
 \nu_N^{t,\lambda} I_N\to\lambda\chi,\qquad
 \operatorname{Var}_{\nu_N^{t,\lambda}}I_N
 =\nu_N^{t,\lambda}W_N(\lambda)
   +\operatorname{Var}_{\nu_N^{t,\lambda}}J_N(\lambda)
 \longrightarrow\chi .
 \tag{MT26}
\]
这是真实应力倾斜（取 \(\lambda=t\)）中的一个实际方差结论；
被控制的变量是 I，而非整个 F。

更强地，对 \(|s|\) 也在固定紧集、任意 \(\mathcal O\)-可测 \(|A_N|\le1\)，
\[
 \nu_N^{t,\lambda}[A_Ne^{sI_N}]
 -e^{\chi(\lambda s+s^2/2)}\nu_N^{t,\lambda}A_N\longrightarrow0
 \quad\text{一致于 }A_N .
 \tag{MT27}
\]
证明：真实条件矩母函数精确为
\(\exp[K_N(\lambda+s)-K_N(\lambda)]\)；
由 MT4、18 在该真实倾斜下 L1 趋于式中常数，且有确定一致上界。
条件化后乘 A 即得。特别地
\[
 I_N\ \text{在 }\nu_N^{t,\lambda}\text{ 下}\quad
 \Longrightarrow\mathcal N(\lambda\chi,\chi),
 \tag{MT28}
\]
并有全部固定阶矩收敛。
由 MT4，所有固定绝对实指数矩在这些倾斜下统一有界；
实矩母函数的收敛可通过紧性、稍大实参数的 UI 和 Gaussian 矩唯一性传为 MT28。
这不要求 M 的 law 有任何极限，也不对完整奇配置赋予一个未经定义的连续 Gaussian 独立性。

## 6. 奇边缘 TV 消失，而完整配置仍有可测差异

简记 \(P_N^t=\nu_N^{t,t}\)、\(Q_N^t=\nu_N^{t,0}\)。
二者都是同一原 \(\mu\) 上归一化的 law；\(P_N^t\) 为物理 pair 源，
\(Q_N^t\) 为其真实预测多体源。其奇边缘的密度精确为
\[
 \frac{d(P_N^t|_{\mathcal O})}{d(Q_N^t|_{\mathcal O})}
 =\exp[K_N(t)-\Delta_N(t,t)].
 \tag{MT29}
\]
由 MT4、18、21，
\[
 \|P_N^t|_{\mathcal O}-Q_N^t|_{\mathcal O}\|_{\rm TV}\longrightarrow0
 \tag{MT30}
\]
在固定 t 紧集内一致。TV 约定为 \(\sup_A|P(A)-Q(A)|=\frac12\int|dP-dQ|\)。
这是完整奇子格边缘的 TV 陈述；没有声称它们都接近原奇边缘。

完整配置 likelihood 则为
\[
 L_N^t=\frac{dP_N^t}{dQ_N^t}
 =\exp[tI_N-\Delta_N(t,t)].
 \tag{MT31}
\]
对每个固定实 p，
\[
 Q_N^t(L_N^t)^p
 =\exp[\Delta_N(t,pt)-p\Delta_N(t,t)]
 \longrightarrow e^{(p^2-p)t^2\chi/2}.
 \tag{MT32}
\]
双向相对熵和 Hellinger affinity 满足
\[
 D(Q_N^t\|P_N^t)=\Delta_N(t,t)\to\tfrac12t^2\chi,
 \quad
 D(P_N^t\|Q_N^t)=tP_N^t I_N-\Delta_N(t,t)\to\tfrac12t^2\chi,
\]
\[
 \int\sqrt{dP_N^t\,dQ_N^t}\longrightarrow e^{-t^2\chi/8}.
 \tag{MT33}
\]
第一式使用 \(Q_N^t I_N=0\) 的精确条件消去，
第二式使用 MT26；未对未知的原压强求导。

MT28 在 \(Q_N^t\) 下给 \(I_N\Rightarrow\mathcal N(0,\chi)\)，
MT32 的 p=2 给 likelihood 的 UI，故
\[
 \boxed{\ 
 \|P_N^t-Q_N^t\|_{\rm TV}
 \longrightarrow 2\Phi_{\rm std}(|t|\sqrt\chi/2)-1 .
 \ }
 \tag{MT34}
\]
这里 \(\Phi_{\rm std}\) 是标准一维 Gaussian 分布函数。
最后的积分是两个等方差 Gaussian 平移的 TV：likelihood 超过一当
\(tZ>t^2\chi/2\)，在此半线上直接积分即得。
非零 t 时此极限严格正，差异来自被条件化的偶点创新。
MT30 与 MT34 的观测范围不同；都没有推断 \(P_N^t\) 与原 \(\mu\) 的完整 TV 极限。

## 7. 剩余真实倾斜方差的精确位置

原态中 I 与任何平方可积奇边缘量正交，故
\[
 \operatorname{Var}_\mu F_N=\mu V_N+\operatorname{Var}_\mu M_N .
 \tag{MT35}
\]
若采用已审核 SS2 的实际静态输入
\(\operatorname{Var}_\mu F_N\to\kappa|u|^2\|h\|_2^2\)，则
\[
 \operatorname{Var}_\mu M_N\to
 \kappa|u|^2\|h\|_2^2-\chi\ge0.
 \tag{MT36}
\]
SS2 是本单元继承输入；其 HQ/DR/EL 来源链未在本批重新全审。
MT8–34 及新的压强差定理均不依赖该静态输入。

在真实 \(P_N^t\) 下仍有精确全方差式
\[
 \operatorname{Var}_{P_N^t}F_N
 =P_N^tW_N(t)+
   \operatorname{Var}_{P_N^t}\!\bigl(M_N+J_N(t)\bigr).
 \tag{MT37}
\]
第一项已趋于 \(\chi\)，第二项是真实倾斜下的剩余预测方差。
尽管 \(J_N(t)\to t\chi\) 于 L2，
在没有 \(M_N\) 的倾斜 L2 预算时，不能把第二项换成
\(\operatorname{Var}_{P_N^t}M_N+o(1)\)：
\(\operatorname{Cov}_{P_N^t}(M_N,J_N(t))\) 仍可能支付未知的大尺度代价。
也不能对 MT22 的一致实参数极限擅自求两次导数。
这正是当前结果没有闭合 RR38 的全应力 tilted-variance 积分的地方。

## 8. 局部稳定性为何不能控制全部压强：原模型内的反例

本节改变测试源类型而保持原三维临界 law 不变，专门检验推理边界。
取非负 \(f\in C_c^\infty(\mathbb R^3)\)，在原点某邻域严格正，定义线性磁化源
\[
 X_N=N^{-3/2}\sum_xf(x/N)\sigma_x .
 \tag{MT38}
\]
它是逐点强度 \(O(N^{-3/2})\) 的单点势。
因此 \(e^{tX_N}\mu/\mu e^{tX_N}\) 对所有固定实 t 同样满足 MT8–12，
全部固定局部均值和接触加权平均都有上述稳定性。

原临界磁化 susceptibility 无穷：
\(\sum_z\mu(\sigma_0\sigma_z)=\infty\)。
这是已发表的临界性质；本批读取 ADCS v3 Theorem 1.2 后 Remark ii
关于亚临界 susceptibility 在 \(\beta\uparrow\beta_c\) 时发散的陈述，
再以铁磁单调性传至 \(\beta_c\)。不把该已知结果当作本批新证明。
非负两点相关给
\[
 \operatorname{Var}_\mu X_N
 \ge c\sum_{|z|_\infty\le c'N}\mu(\sigma_0\sigma_z)
 \longrightarrow\infty.
 \tag{MT39}
\]
为核对系数：在 f 有正下界的内立方选 \(cN^3\) 个 x，
再取 \(|z|_\infty\le c'N\) 使 x、x+z 都留在该邻域，
每项权至少 \(cN^{-3}\)，故没有遗漏体积因子。
翻号对称性与 \(\cosh y\ge1+y^2/2\) 给每个固定 \(t\ne0\)
\[
 \mu e^{tX_N}=\mu\cosh(tX_N)
 \ge1+\tfrac12t^2\operatorname{Var}_\mu X_N\longrightarrow\infty .
 \tag{MT40}
\]
所以“所有固定局部量在弱扰动下稳定”确实不足以推出相同体积平方根尺度源的压强有界，
即使 law 就是原临界 Ising。
这里的源是线性磁化，不是无迹应力；MT40 不否定应力指数尾目标。

## 9. 方法筛查、有限系数预算及失败记录

完整方法筛查了固定 ref 下 defect 单元的 canonical
junction-ward-response 与 slab-boundary-score-entropy。
前者给真实 twist junction 的 Ward/能量列响应，其状态和源均不同于本文；
后者给 \(|\kappa_e|\le\beta_c\) 的 signed 耦合剖面下，完整 slab law 的局部 score/熵预算。
二者没有作为本文新的数学前提，未声称本批重新审查其全部依赖或对应 review。
本稿的 MT8 另行给出任意小多体扰动的有限盒核比较，
允许实际无迹倾斜的一部分 pair 耦合高于 \(\beta_c\)。
其代价是显式 \(R^3\delta\)，没有偷用 slab 文中的临界支配锥。

另探索了直接以 Walsh 势范数迭代消去。
对 \(\beta\ge0\)，RR50 对六元实系数 \(\sum_jc_j=0\) 的二次/四次系数绝对和精确为
\[
 \mathcal W_\beta(c)=
 \tfrac12\tanh(2\beta)\sum_{i<j}|c_i+c_j|
 \le2\tanh(2\beta)\sum_j|c_j|.
 \tag{MT41}
\]
这里四元子集与其二元补集对应的线性和 \(|\sum_{j\in J}c_j|\) 相同，
两种公共系数的绝对值之和为 \(\tanh(2\beta)/2\)。
证明最后的六维不等式：零和 \(\ell^1\) 单位球的极点为
\(\pm(e_i-e_j)/2\)；凸函数 \(\sum_{i<j}|c_i+c_j|\) 在这些极点的值为 4。
一般向量也可直接由正负质量配对分解为这些极点的凸组合。
故常数 4 是锐的。
若 \(c=(u_1,u_1,u_2,u_2,u_3,u_3)\)、\(\sum_i u_i=0\)，则
\[
 \sum_{i<j}|c_i+c_j|=6\sum_i|u_i|,\qquad
 \mathcal W_\beta(c)=\tfrac32\tanh(2\beta)\sum_j|c_j|.
 \tag{MT42}
\]
这是实际单 star 的有限代数改进；未使用数值 \(\beta_c\) 断言收缩。
即使某参数下系数因子小于一，也不能照同一六邻居公式反复迭代：
真正奇边缘含 \(\cosh(\beta_cH_x)\) 多体相互作用，其下一层条件结构已经改变。
没有付出该结构的代价，Walsh 范数下降不是全压强证明。

保留的其他失败机制：

- 以原态 \(V_N\) 的 L2 收敛直接删除 \(e^{tM_N}\) 权仍不成立；新证明使用 MT8–18 支付了该权。
- MT18 的局部均值控制不能乘以整个源的 \(\ell^1\) 大小 \(O(N^{3/2})\) 后仍宣称误差趋零。
- 原态唯一性、固定 R 极限或 MT30 的奇边缘 TV，都没有给 BR 非可和相对恢复或 \(q_\infty=0\)。
- 原应力的 Gaussian 参考核小，并不蕴含原有符号压力比较；RR 的自由四环反例仍适用。
- 本批没有采用 Dobrushin 收缩型二次型浓缩；检索所见该类结果的收缩前提未在原临界模型核实。
- 新定理剥离的是一层条件 Gaussian 接触；尚不能把它称为全部应力的 Gaussian law，更不能当作磁化非高斯正见证。

## 10. 有限校准与接续接口

作者有限校准在自由 \(2\times2\times2\) 立方图、\(\beta=\log2/2\) 进行：
全部 256 自旋态和全部 16 奇记录使用真实 Gibbs 权，
有理重算 F、M、I、V、条件均值/方差和方差塔；
随后在多个 signed 参数处检查 MT3、24、29、31 的完整条件/混合恒等式，
并检查二阶条件 Taylor 余项。
另枚举六点 Walsh 系数，核对 MT41–42 的绝对系数和与锐常数校准。
指数、对数及双曲函数的数值阶段为浮点代数校准，非认证区间证明。
这些计算不使用未知 \(\beta_c\)，不估计临界 \(\chi,\kappa,q_\infty\)，不替代无限体积 DLR 证明。
执行脚本、结果与精确范围在来源记录中绑定。

可直接接续的下一目标是 MT23 的真实二次/四次剩余源：
证明两个符号端点的 \(\sup_N\log\mu e^{tM_N^0}<\infty\)，
或证明 MT37 第二项在 RR38 所需参数路径上的累计预算。
本稿已明确该目标不能靠局部弱扰动稳定性单独解决；
需要额外的大尺度 signed 抵消、可组合的恢复机制或原剩余尾部信息。

独审宜优先核对：MT8 跨盒势计数与任意 boundary；
MT11 外部可测 g 的量词；MT18 是否在真实混合倾斜下成立；
MT15 偶子格 \(1/2\) 与 MT19 有限能量常数；
MT21 只控制压强差；MT29 与 MT31 的边缘/完整 law 区别；
MT37 未受控的全局交叉项；以及 MT40 的磁化源与应力源范围。
