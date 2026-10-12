# TSc：正边界评分、路径预算与真实无限态的完整独立审查

Unit Ising 3.3.7；batch012。审查者：**aperture012**。日期：**2026-10-12 UTC**。

**裁定：PASS，限于作者冻结 v2 的完整条件与量词。** 已全文读取 [thermal-score.md](thermal-score.md) 十节、TSc1–TSc41、[作者完整交接](../msg/thermal-score.md)、[新 checker 源码](../check/thermal_score.py) 和[完整回执](../check/thermal_score.json)，并独立重建下列证明。唯一作者修订是执行范围措辞：立方例未做副本四指标检查，v2 已准确区分。没有发现数学必修项。完整原题仍 **OPEN**。

审查者在 TS v1 冻结并获指派后才读取本稿，没有参与其形成，也没有向作者提供证明公式。root 已披露对本稿六面剖面计数和同温度/跨温度区分的形成性意见，因此本票由未贡献形成的审查者签署。此前形成的 aperture 不作为 TS 输入，本票不与 TG/TW/TL 的祖先审查重复计数。

## 1. 最终被审身份与模型

全部四件 CR=0；普通 Git blob 由标准对象头和原字节计算，没有执行 Git。

| 文件 | bytes / LF | SHA-256 | Git blob SHA-1 |
|---|---:|---|---|
| work/thermal-score.md，v2 | 31050 / 648 | 0757dd6c1704fac761b6f461a020e47afaab6e886868b1e195da6bde8177edce | 996583be3ed60e859e04ef3fff855c8f1757d750 |
| msg/thermal-score.md，v2 | 14599 / 181 | ea43ba1e419f13430b8b57be1dddb7454e2efa89db0349229265b81c9807dc52 | 255ab2e0e37620e08c58901ddab0c7717bc79d24 |
| check/thermal_score.py | 11654 / 279 | 48bca9aeb392181278dfdfec86e2182786b07a179663c38fb880b9e51e83b244 | c1616c3c4aab2f22d5c13215466da6a88b115847 |
| check/thermal_score.json | 5141 / 109 | d020d2fb5513152ed2e941e8c8e18897a07e5e33e099177e67408b766530cfc8 | 8d045ab73f07dc7b5c88056b26e16ffeb16834df |

输入 head 为 root 固定的 f6a7a55ef8675b83486f9123b1b1ed530279616f。本票没有重复宣称独立完成 273 个旧叶的远端快照核对。

原模型使用三维单位 NN 相互作用，临界无限自由态为 \(\mu_c\)。\(\Lambda_R=[-R,R]^3\cap\mathbb Z^3\) 的外邻固定，盒内边界层仍是活动自旋。内部无向边和跨界边均只记一次：

\[
 F_R^+=\tfrac12\sigma^{\mathsf T}A_R\sigma+k\cdot\sigma,
 \qquad k_x=6-\deg_{\Lambda_R}x.
 \tag{RTSc1}
\]

一般有限正场引理允许任意有限铁磁耦合；回到原温度路径时确切取 \(J=\beta_cA_R,h=\beta_ck,A=A_R,u=k\)。路径同时改变内部边和外邻产生的场，没有遗漏跨界能量。

## 2. Percus 分歧集合、FKG 及全部重复指标

写 \(\sigma=t+q,\tau=t-q\)，两副本 Boltzmann 指数的和精确为

\[
 t^{\mathsf T}Jt+q^{\mathsf T}Jq+2h\cdot t.
 \tag{RTSc2}
\]

每点恰有一个非零变量，取值 \(\pm1\)。因此给定 \(D=\{q\ne0\}\)，两组非零变量独立，分别具有 \(2J\) 的内部耦合与场 \(0,2h\)。逐配置变换为双射，得到 TSc9 的

\[
 P(D)=Z_D(2J,0)Z_{D^c}(2J,2h)/Z_V(J,h)^2.
\]

没有额外的 \(2^{|V|}\)；空图配分函数按空乘积为一。

域格条件可以在有限原公式内核清。令 \(K=U\cap W,L=U\setminus W,M=W\setminus U\)，考察

\[
 \log\frac{Z_{K\cup L\cup M}Z_K}{Z_{K\cup L}Z_{K\cup M}}.
\]

关闭 \(M\) 至 \(K\cup L\) 的边时它为零。开启 \(M\) 至 \(K\) 的边，导数为大域与 \(K\cup M\) 的对应相关之差，由非负场 GKS 域单调性非负；开启 \(M\) 至 \(L\) 的边，只有大域项改变，导数是非负两点函数。因此 TSc10 成立。它分别用于两个配分函数因子，补集交换并交，遂使 \(P(D)\) 满足 FKG 格条件。

给定集合的 \(E(q_iq_j\mid D)\) 非负且随 \(D\) 递增：已有点间相关由零场 GKS 域单调性控制，新加入指标此前的值为零。\(E(t_k\mid D)\) 与 \(E(t_kt_l\mid D)\) 非负且递减，因为其活动域是补集，场非负。

重复指标没有遗漏：

- \(i=j\) 时 \(q_i^2=\mathbf1_{\{i\in D\}}\)，仍递增。
- \(k=l\) 时 \(t_k^2=\mathbf1_{\{k\notin D\}}\)，仍递减。
- 同一个点若同时出现在 \(q\) 与 \(t\) 因子中，乘积逐配置为零。给定 \(D\) 的因子化仍成立，不能因此产生漏计的非零项。

对递增–递减函数使用 FKG，正是 TSc11。独立副本的二阶展开又给

\[
 E(q_iq_j)=C_{ij}/2,\qquad E(t_i)=m_i,\qquad
 E(t_it_j)=C_{ij}/2+m_im_j.
 \tag{RTSc3}
\]

直接展开三阶身份得到

\[
 4\{E(q_iq_jt_k)-E(q_iq_j)m_k\}
 =E(\sigma_i\sigma_j\sigma_k)
  -E(\sigma_i\sigma_j)m_k-E(\sigma_i\sigma_k)m_j
  -E(\sigma_j\sigma_k)m_i+2m_im_jm_k.
 \tag{RTSc4}
\]

所以 TSc13 的 GHS 符号包括重复指标；例如 \(i=j\) 时右侧是 \(-2m_iC_{ik}\)。沿非负场射线积分给 \(0\le C_h\le G_0\) 的逐项界。这里的非负场条件实际用于域 GKS 和 \(t\) 条件均值正性，未被推广到 signed 场。

## 3. 非零均值下真正中心化的复合评分

对 \(F=\sigma^{\mathsf T}A\sigma/2+u\cdot\sigma\)，\(A\) 对称、零对角且逐项非负，\(u\ge0\)，精确身份为

\[
 F(\sigma)-F(\tau)=2q^{\mathsf T}(At+u),\qquad
 \operatorname{Var}F=2E\big[(q^{\mathsf T}(At+u))^2\big].
 \tag{RTSc5}
\]

对 \(AA,Au,uu\) 三组依次用 RTSc3 与 TSc11，得到

\[
 \begin{array}{c|c}
 AA & \operatorname{Tr}(ACAC)/2+(Am)^{\mathsf T}C(Am)\\
 Au & 2(Am)^{\mathsf T}Cu\\
 uu & u^{\mathsf T}Cu
 \end{array}
\]

所有展开系数非负，故逐项不等式可相加；最终恰为 TSc14。迹的 \(1/2\) 来自副本方差因子二与两个 covariance 因子各自的 \(1/2\)，而线性相干项系数为一。

这不是对 ghost 代理事后减去整体均值平方。TL42 的 ghost 迹在本次完整读取的旧主稿和正式审查中确实含该额外秩一项；本稿从真实副本差直接展开，故没有引入它。相干成本 \((Am+u)^{\mathsf T}C(Am+u)\) 则实际保留。\(A\) 的矩阵半正定性从未被要求。

## 4. Riccati 的比较类型与均值路径反馈

在每个有限参数 \(s\)，零场完整四点配对给

\[
 \begin{split}
 0\le (G_s)'_{xy}
 &=\sum_{i<j}A_{ij}
    \operatorname{Cov}_s(\sigma_x\sigma_y,\sigma_i\sigma_j)\\
 &\le\sum_{i<j}A_{ij}
       [G_s(x,i)G_s(y,j)+G_s(x,j)G_s(y,i)]
 =(G_sAG_s)_{xy}.
 \end{split}
 \tag{RTSc6}
\]

配对包括重合标签；\(x=y\) 时左侧为零，也在范围内。TG 的配对递推与其独审已全文核读，本式是在各个 \(s\) 直接微分有限配分函数，没有微分 TG 的 mgf 上界。

有限正支持使 \(G\) 正定。\(GA\) 与实对称 \(B=G^{1/2}AG^{1/2}\) 相似，故 \(\rho(GA)=\|B\|_{\rm op}=b\)。对 \(sb<1\)，

\[
 X_s=(I-sGA)^{-1}G,\qquad X_s'=X_sAX_s
\]

的 Neumann 展开逐项非负。映射 \(M\mapsto MAM\) 在非负矩阵锥内单调；在任一紧时间段，正部误差满足有限维积分 Gronwall 界。因此 \(G_s\le X_s\) 是**逐项序**，没有被换成 Loewner 序。

对正场路径，有限微分和 RTSc4 给

\[
 0\le m_s'\le C_s(Am_s+u)\le X_s(Am_s+u).
 \tag{RTSc7}
\]

其中
\(\operatorname{Cov}(\sigma_x,\sigma_i\sigma_j)
=C_{xi}m_j+C_{xj}m_i+\kappa_3(x,i,j)\)。
令 \(v=Am_0+u\)。候选 \(y_s=m_0+sX_sv\) 的导数为
\(X_sv+sX_sAX_sv=X_s(Ay_s+u)\)，故是比较方程的精确等式解。得到

\[
 m_s\le m_0+sX_sv,\qquad
 Am_s+u\le(I-sAG)^{-1}v.
 \tag{RTSc8}
\]

全部系数、均值和比较核均非负，正锥比较可用。\(b=0\) 时 \(A=0\)，按常值 resolvent 处理，仍保留可能的线性场源。

把上述界代入每个 \(s\) 的真实评分方差。迹展开及相干二次型的各项均非负，所以逐项替换合法。设 \(w=G^{1/2}v\)，得到

\[
 I_s\le\tfrac12\operatorname{Tr}[B^2(I-sB)^{-2}]
       +w^{\mathsf T}(I-sB)^{-3}w.
 \tag{RTSc9}
\]

第二项有两个均值反馈因子和一个 covariance 因子，故为三次逆矩阵。具体地，
\((I-sAG)^{-1}v=G^{-1/2}(I-sB)^{-1}w\)，直接代回即可核清。负特征值没有被删除。

## 5. Fisher 路径、两倍似然与谱积分

有限族的 \(g(s)=\log E_0e^{s(F-E_0F)}\) 满足 \(g''(s)=I_s\)。正向似然的精确身份是

\[
 \log(1+\chi^2(\mu_\delta\Vert\mu_0))
 =g(2\delta)-2g(\delta)
 =\int_0^\delta\int_0^\delta I_{s+t}\,ds\,dt.
 \tag{RTSc10}
\]

所以整个证明需要 \(2\delta b<1\)。不是只在基准 Fisher 上放一个上界，也没有忽略两倍参数。

对任意特征值 \(\lambda\ne0\)，分别积分 RTSc9 的两类项：

\[
 \frac{\lambda^2}{2}\int_0^\delta\int_0^\delta
       \frac{ds\,dt}{(1-\lambda(s+t))^2}
 =\frac12\log\frac{(1-\delta\lambda)^2}{1-2\delta\lambda},
\]
\[
 \int_0^\delta\int_0^\delta
       \frac{ds\,dt}{(1-\lambda(s+t))^3}
 =\frac{(1-2\delta\lambda)^{-1}
        -2(1-\delta\lambda)^{-1}+1}{2\lambda^2}
 =\frac{\delta^2}{(1-\delta\lambda)(1-2\delta\lambda)}.
 \tag{RTSc11}
\]

零特征值连续延拓分别为零和 \(\delta^2\)。当 \(\lambda<0\) 时分母同样为正，且对数中比例
\(1+\delta^2\lambda^2/(1-2\delta\lambda)\ge1\)。这核清 TSc22 的符号与因子。

用 \(\log(1+x)\le x\) 并将分母放宽至 \(b\)，得到

\[
 \log(1+\chi^2)
 \le\frac{\delta^2(T/2+W)}
 {(1-\delta b)(1-2\delta b)}.
 \tag{RTSc12}
\]

第一项再乘较大的 \(1/(1-\delta b)\) 只是明确放宽。非负场一般路径、零场特例、原正边界以及全体翻转后的负边界都在已证范围内；任意混合边界的新 \(\Xi_R\) 似然不在范围内。

## 6. 原 NN 六面计数与整个磁化剖面

旧 TG 的已核壳层点数 \(24r^2+2\) 给

\[
 b_R\le474C_{\rm IR}R^2,\quad
 T_R\le51516C_{\rm IR}^2R^4,\quad
 S_R\le2133C_{\rm IR}R^5.
\]

其中 \(51516=36\cdot27\cdot53\)，\(2133=27\cdot79\)。迹界可以从定向邻边展开和 \(2uv\le u^2+v^2\) 独立得到，或用 Hilbert–Schmidt Cauchy–Schwarz；不要求 \(A_R\succeq0\)。此外 \(G_{xy}^2\le G_{xy}\)、\(0\le v_R\le6\mathbf1\)，因此
\(\Xi_R\le18S_R+36S_R=54S_R\)。

设 \(d_R(x)=R-|x|_\infty\)。当深度 \(j\ge1\)，\(k_x=0\)，六个内部邻居均能放入中心在该邻居、半径至少 \(j-1\) 的盒。正边界域单调性给 \((v_R)_x\le6a_{j-1}\)。外层用 \(v_R\le6\)。故 \(c_0=1,c_j=a_{j-1}\) 正确，未少一层活动自旋。

每个深度壳层包含在六张格平面内。固定 \(x\)，一张面上的切向位移和满足

\[
 1+\sum_{r=1}^{2R}\frac{8r}{1+r}
 \le1+16R\le17R\qquad(R\ge1).
\]

法向距离只会进一步增大 IR 分母；六面因子为 \(102R\)。另一层大小至多 \(6(2R+1)^2\le54R^2\)，于是每对壳层

\[
 \sum_{x\in\Sigma_j,y\in\Sigma_l}G_R(x,y)
 \le5508C_{\rm IR}R^3.
 \tag{RTSc13}
\]

中心单点层也满足；棱角重复计数只增大上界。对全部 \(j,l\) 求和，不截去深层相干项，获得

\[
 W_R\le36\cdot5508C_{\rm IR}R^3
       \Big(1+\sum_{j=0}^{R-1}a_j\Big)^2
 =198288C_{\rm IR}R^3H_R^2.
\]

因为 \(a_j\downarrow0\)，\(H_R/R\to0\)，所以

\[
 \Xi_R/R^5
 \le25758C_{\rm IR}^2/R
   +198288C_{\rm IR}(H_R/R)^2\longrightarrow0.
 \tag{RTSc14}
\]

这是已支付的 \(\Xi_R=o(R^5)\)。它不证明 \(\Xi_R/S_R\to0\)，也不证明 \(H_R=O(R^{1/2})\)。额外磁化幂界若未来成立，才可升级为 \(O(R^4)\)。

## 7. 从正边界预算到任意实际无限 Gibbs 态

固定已经存在的 \(\nu\in\mathcal G(\beta_c+\delta,0)\)。对它的真实外界作有限盒 DLR 条件化，并用同温度单调热浴，可得 TSc29 的两套序夹逼。不同温度的全自旋测度从未被宣称有序。

若 \(F\) 的坐标全振幅至多 \(2\ell_x\)，令 \(L=\sum\ell_x\sigma_x\)。在任一有序配置对 \(\sigma\le\tau\) 上，
\(|F(\tau)-F(\sigma)|\le\sum_x\ell_x(\tau_x-\sigma_x)\)。
因此

\[
 |\nu F-P_\delta^+F|\le2P_\delta^+L,\qquad
 |P_0^+F-\mu_cF|\le P_0^+L.
 \tag{RTSc15}
\]

第一式用下侧极端态的均值为上侧的相反数，第二式用临界自由态的翻转对称均值零。它们对非单调 \(F\) 也有效。

在 \(P_0^+\) 下 \(L+F,L-F\) 均递增，FKG 给
\(\operatorname{Var}F\le\operatorname{Var}L\le\ell^{\mathsf T}G_R\ell\)。
正边界 \(L^2\) 似然于是同时控制 \(F\) 的跨温度变化和 \(L\) 的上侧源均值：

\[
 |P_\delta^+F-P_0^+F|\le\varepsilon\sqrt{\ell^{\mathsf T}G_R\ell},
 \quad
 P_\delta^+L\le m_R\cdot\ell+
            \varepsilon\sqrt{\ell^{\mathsf T}G_R\ell}.
\]

三项相加正是

\[
 |\nu F-\mu_cF|
 \le3\varepsilon\sqrt{\ell^{\mathsf T}G_R\ell}
       +3m_R\cdot\ell.
 \tag{RTSc16}
\]

这个机制控制的是归一化源加权均值，没有把逐点温度误差乘以活动体积。它允许任意 signed 实际环境及不平移不变的 \(\nu\)，却不产生该 signed 条件核的新 \(\chi^2\) 界，也不控制整个无限配置空间 TV。

## 8. 均值、高矩与真正无限的 Schwartz 尾

先核清参考源预算：固定正 plateau 使一个半径 \(c_\psi N\) 的格点盒方差受 \(C_\psi\Gamma_N^2\) 控制；有限平移覆盖与临界 \(L^2\) 三角把它推广到任一固定倍数 \(O(N)\) 盒。这只需 GKS 非负二点、临界平移不变性和充分大实 \(N\)，无需 H2 或未知纯幂。按物理单位块求和，\(m>3\) 给 TSc31。截断和不光滑正包络均可用；后面 \(\rho\) 的多项式包络也可用同一块和，或先作具有统一 \(p_4\) 的光滑截断。

上侧有限自由二点并非输入。TSc23 的零场特例有较小预算 \(T_R/2\le\Xi_R\)，故同一个 \(\varepsilon\) 控制该自由温度似然。基准四阶配对给
\(\operatorname{Var}(M_{|b|}^2)\le2V_b^2\)，所以 TSc32 的系数 \(1+\sqrt2\varepsilon\) 正确。

同温度正负边界夹逼及正边界似然还给任意实际边界下

\[
 |\gamma^\eta_{R,c+\delta}M_b|
 \le m_R\cdot|b|+\varepsilon\sqrt{V_b}.
 \tag{RTSc17}
\]

任意 signed 场只在**线性源**指数界中使用 DSS：对有限配分函数沿 \(h+tb\) 两次积分，
\(b^{\mathsf T}C_{h+tb}b\le|b|^{\mathsf T}G_{\rm free}|b|\)。
这不需要也没有假定 signed 四点分解。内半盒上 \(m_R(x)\le a_{\lfloor R/2\rfloor}\)，结合 RTSc17，均值成本为
\(C(\kappa+\varepsilon)p_m(f)\)，没有被置零。Gaussian 尾积分给 \(C\sqrt p\,p_m(f)\) 的完整 \(L^p\) 界。

每个物理块附近选整数中心的半径 \(R\ge8N\) 盒。该块处于内半盒，平移后的临界 \(G_R,m_R,\Xi_R,a_r\) 相同；原上侧态的外界分布可以随块改变。统一的条件高矩在真实 DLR 混合后仍成立，故 TSc36 对全部块有效。

不要求不同块独立。Minkowski 和
\(\sum_{|j|\gtrsim R/N}(1+|j|)^{-m}\le C_m(N/R)^{m-3}\)
给两边真实尾：

\[
 \left\|\Gamma_N^{-1}\sum_{x\notin\Lambda_r}
 f(x/N)\sigma_x\right\|_p
 \le C_m\sqrt p\,p_m(f)(N/R)^{m-3}.
 \tag{RTSc18}
\]

非对齐块通过截断系数处理。固定 \(N\) 的源绝对可和，块和的 \(L^p\) 极限就是原无限格点场；没有发散的确定性 \(N^3/\Gamma_N\) 尾因子。

## 9. 全场 BL、所有混合矩、entire 与强对偶拓扑

在 \(\mathcal H_s=\{T:\rho T\in H^{-s}\}\)、\(s>3/2\) 中，
\(\|\delta_u\|_{H^{-s}}=C_s\)。内半盒场的 Lipschitz 观测半振幅是
\(C_s\operatorname{Lip}(F)\rho(x/N)/\Gamma_N\)。
第 8 节块方差和临界内盒磁化给 RTSc16 所需两个预算，分别为 \(C\operatorname{Lip}(F)\) 与 \(C\kappa\operatorname{Lip}(F)\)。

单块的 Fourier 系数使用同一配置的
\(\rho(x/N)e^{-i\xi\cdot x/N}\)。实虚部分别应用 TSc36，再积分 \((1+|\xi|^2)^{-s}\)，得到单块 \(L^2(\mathcal H_s)\) 范数至多 \(C_s(1+|j|)^{-4}\)。Hilbert 空间 Minkowski 给尾范数 \(C_sN/R\)。这验证 TSc38：

\[
 |\nu F(Z_N)-\mu_cF(X_N)|
 \le C_s(\varepsilon+\kappa+N/R)\operatorname{Lip}(F).
 \tag{RTSc19}
\]

这里不是将每个 Fourier 频率的不同耦合拼成一个场耦合，也未使用 Loewner 次序。

固定阶乘积沿 \(\nu\to P_\delta^+\to P_0^+\to\mu_c\) 分三项。两个同温度有序耦合分别给单源差 \(L^1\) 成本 \(C(\kappa+\varepsilon)\) 与 \(C\kappa\)；两边一致 \(L^4\) 界允许

\[
 \|D_i\|_2\le\|D_i\|_1^{1/3}\|D_i\|_4^{2/3}.
\]

乘积望远镜分解中，Cauchy–Schwarz 支付源差，余因子以固定高矩及 Hölder 支付。中间温度步用 \(P_0^+\) 的中心化 \(L^2\) 密度，成本 \(C_k\varepsilon\)。RTSc18 处理真实尾，故 TSc39 的
\(\varepsilon+(\varepsilon+\kappa)^{1/3}+(N/R)^{m-3}\)
完全成立。固定 \(k\) 的常数不被宣称统一于所有阶。

全块和给 \(\mathcal H_s\) 的一致二阶界。对
\(\mathcal K_s=\{T:(1+|u|^2)^{-3}T\in H^{-s-1}\}\)，嵌入是
\(M_h:H^{-s}\to H^{-s-1}\)、\(h=(1+|u|^2)^{-1}\)。
紧支撑乘子由局部 Rellich 的对偶紧；尾乘子及控制 Sobolev 乘法所需有限阶导数范数趋零。因此这是紧算子的算子范数极限，\(\mathcal H_s\) 大球在 \(\mathcal K_s\) 中相对紧。

对任意 Schwartz 有界集 \(\mathcal B\)，

\[
 \sup_{f\in\mathcal B}|T(f)|
 \le\|T\|_{\mathcal K_s}
   \sup_{f\in\mathcal B}\|(1+|u|^2)^3f\|_{H^{s+1}}.
 \tag{RTSc20}
\]

故 \(\mathcal K_s\to\mathcal S'_\beta\) 强对偶连续。较弱 Hilbert 空间的 BL 测试拉回 \(\mathcal H_s\) 后仍 Lipschitz，RTSc19 因而使其法则距离趋零。可分 Hilbert 紧性、紧集上可数 Schwartz 坐标的分离性，确定同一组极限及同一强 \(\mathcal S'\) 像。若一族已有强 \(\mathcal S'\) 极限，另一族任意 Hilbert 紧子序列的像必须相同。没有将同一 Hilbert 大球认作其自身范数紧集。

固定有限源与复紧集上，TSc37 的 \(\|V\|_p\le C_K\sqrt p\) 给
\(\sum_{k\ge0}E|V|^k/k!\le\sum_{k\ge0}(C_K\sqrt{k\vee2})^k/k!<\infty\)
及统一小尾。先截 Taylor 级数再用固定阶矩比较，得到 entire 变换在复紧集上的一致接近；固定阶导数再由 Cauchy 公式处理。固定 \(N\) 的绝对可和源保证其本身 entire。

## 10. 三预算、非空全实窗口与同一个固定纯幂

TSc5 保留三项：

\[
 R_N/N\to\infty,\qquad
 \delta_N\sqrt{\Xi_{R_N}}\to0,\qquad
 N^3a_{\lfloor R_N/2\rfloor}/\Gamma_N\to0.
 \tag{RTSc21}
\]

因为 \(b_R^2\le T_R\le2\Xi_R\)，两倍域条件和 \(\varepsilon\to0\) 最终自动成立。取整只发生于有限盒半径；全部充分大实数 \(N\) 均覆盖，没有网格子序列或温度子序列选择。

GKS 正 plateau 给 \(\Gamma_N^2\ge c_\psi N^3\)。作者的确定 \(R_N\) 满足 \(R_N\ge N^2+8N\)、\(a_{\lfloor R_N/2\rfloor}\le N^{-2}\)，故 \(\kappa_N\le C N^{-1/2}\)。连续性保证每个该整数选择有限。非平凡 NN 盒的 \(T_R>0\)，所以 \(0\le\delta_N\le1/(N\sqrt{\Xi_{R_N}})\) 有定义并满足 RTSc21。

由 RTSc14，这个显式上界相对旧 IR 选择 \(1/(NR_N^{5/2})\) 的倍率趋于无穷。但 \(R_N\) 没有已证多项式上界，所以没有无条件 \(N^{-q}\) 温度宽度。旧 TL 完整窗口被包含，仅由 \(\Xi_R\le54S_R\) 与相同边界/尺度预算得出，不包含 \(\Xi_R/S_R\to0\) 的声明。

固定 \(c>0,\Delta\in(1/2,1)\)，令 \(d_N=cN^{\Delta-3}\Gamma_N\)。临界标准源均值零、二阶矩一；TSc39 的一阶二阶比较给

\[
 EZ_N(\psi)\to0,\qquad EZ_N(\psi)^2\to1,\qquad
 \operatorname{Var}Z_N(\psi)\to1.
\]

因此即使上侧“参考方差”按中心化意义解释，只要在同一个固定规范下该方差趋于 \(v_\psi\in(0,\infty)\)，也有

\[
 d_N^2
 =\frac{\operatorname{Var}\widehat\Phi_N(\psi)}
        {\operatorname{Var}Z_N(\psi)}
 \longrightarrow v_\psi.
 \tag{RTSc22}
\]

临界侧方向由精确标准源方差一同样成立。乘以有界且收敛的 \(d_N>0\)，整个场、固定混合矩及复紧集变换均双向转移。这里采用明确的矩/方差收敛，不以弱法则收敛单独推出二阶矩。

## 11. 有限 signed 校准与 checker 的准确证据等级

TSc41 的两活动点原 NN 图确实能实现外邻和 \((3,-3)\)：两个点的外邻集合不重合，各五点分别取四正一负及相反图样。令 \(t=\tanh\beta=1/8\)，有
\(u=\tanh(3\beta)=193/536\)。两点公式独立给

\[
 m=\frac{u(1-t)}{1-tu^2}=\frac{103448}{323017},
 \qquad c_*=\frac{t-u^2}{1-tu^2}=-\frac{1528}{323017}.
\]

其 covariance 对角为 \(1-m^2\)，非对角为 \(c_*+m^2\)。故错误 signed 代理是 \(1+c_*^2-2m^4\)，真实 bond 方差是 \(1-c_*^2\)。差为 \(2(m^4-c_*^2)>0\)：例如
\(103448^2-1528\cdot323017=10207918728>0\)，直接证明 \(m^2>|c_*|\)。这核清 signed 扩展确实失败；该评分只改内部 bond，外场固定，不冒充均匀温度导数或 \(\beta_c\) 计算。

源码使用有理 Gibbs 权重、XOR 处理重复标签、两份独立副本的矩展开。基准与端点各核对正场 Fisher、covariance、均值响应与全部三阶 GHS 指标。副本检查开关的实际范围如下：

| case | 全部重复副本指标 | 本 case 静态断言数 |
|---|---|---:|
| 两点，外邻和 \((5,5)\) | 是 | 127 |
| 方形，\((4,4,4,4)\) | 是 | 1334 |
| 方形，\((0,2,4,2)\) | 是 | 1334 |
| 立方八点，全 \((3,\ldots,3)\) | **否，replica_checks=false** | 1044 |
| signed 两点 | 校准四个严格身份/不等式，另两个模型检查 | 6 |

合计 **3845**。上述分项由源码循环静态计数：副本开启时，两个状态各有 \(4+n^2+2n^3+2n^4\) 次检查，另有模型和端点检查；立方不进入该副本循环。没有运行程序来获得此分项。

在端点校准中，以 \(s=t_\delta/(1-t_\delta^2)\ge\delta\) 替代真实 \(\delta=\operatorname{atanh}t_\delta\)。\(GA\) 的最大行和控制 \(b\)，非负 Neumann 系数保证放宽至较大 \(s\) 的方向合法。最后使用 \(e^q-1\le q/(1-q)\)、\(q<1\)。所以有限数值核对是 Riccati/均值端点和精确 \(\chi^2\) 对**有理放宽预算**的检查，不能计为整条连续路径的数值认证。

JSON 保存一次执行：Python 3.12.14，2026-10-12T00:36:13.136549+00:00 至 00:36:14.096261+00:00，execution_index=1，PASS / 3845，failure=null。源码 SHA-256 与回执记录完全匹配。没有估计 \(\beta_c\)、模拟临界三维或以这些算例证明无限体积。

**本独审数学程序执行 0；作者 checker 重跑 0；旧 checker 重跑 0；模拟 0。** 不存在需要新数值执行的未决风险。旧 pyc 保留。

## 12. 完整阅读、原始来源与修订边界

本审查新完整读取：TS v1 和 v2 全文、两个版本交接、279 LF checker、109 LF JSON，以及 TG/TW/TL 三篇旧主稿和三份完整正式审查。数学采用范围分别是：TG 的重复标签零场配对及 IR 计数；TW 的同一参考规范和拓扑接口；TL 的 signed DSS、半振幅、原临界磁化、真实尾与强对偶步骤。本票在正文逐项重建实际采用论证，没有以旧 PASS 标签代替证明。

旧六件身份由本次只读调用核对，详表在[本审查交接](../msg/review-thermal-score.md)。没有读取其他 unit 原始文件、TG/TW/TL 的旧 checker 或其他祖先全文；那些名称只出现在已读文本的来源记录，不增加直接阅读范围或祖先审票。

原始来源采用保持准确：

- DSS 的有限任意 signed 场截断比较，由本次全文读过的 TL 与完整正式审查绑定；本审查者在同批此前 AR 任务已经新鲜核读原 PDF v3 的模型、Theorem 1.1、Corollary 1.3、Remarks 1.2/1.4（renderer LF38–141，另读至 LF406）。没有新声称读完 DSS 的整套双归纳证明。
- 原临界 IR 点态界和临界 plus 磁化消失，按本次完整核读的 TG/TL 与正式审查中明确的 Duminil-Copin–Panis 和 ADS 原始来源范围采用。未新增未知磁化幂率，没有重复授予其完整长证明的新审票。
- Percus–Lebowitz 历史归属按作者原始来源记录保留。作者所读 Lebowitz 六页提取文本有 OCR 缺损，截图只返回占位，不能计图像验证。本票依靠第 2–3 节的完整有限重建，不以损坏公式认证一般结论；也未冒称审查者新看过那些原图。

本 TS 独审没有新网络访问或新原 PDF 渲染；未出现需要再取来源页才能解决的数学歧义。此前 AR 的 CMR 来源阅读不计为本 TS 新来源或 TS 输入。实际来源方法均有明确原始归属，没有历史首次声明。

v1 的 §9 句子容易让人误读为四个正场 case 都检查全部副本指标。本审查在完整读源码后请求作者修正执行范围，作者仅修改版本标记、该句和交接身份，形成 v2；数学证明和 py/json 未改。本票绑定完整回读的 v2。一次合并输出使 v2 交接中段出现短截断，随后将完整交接单独全文重读，未把截断回执计为完整阅读。

本独审仅新增本文件与交接；没有改作者四件、旧稿、共享汇总、Git、Forum 或其他 unit。Python 仅通过指定 uv/runtime 做只读元数据，不执行作者模块。

## 13. 最终裁定与未解决的原题

**PASS：** TSc9–14 的正场分歧集合、重复指标、GHS 和中心化复合评分；TSc17–23 的逐项 Riccati、均值反馈、真实 Fisher 路径和两倍谱积分；原 NN 正负边界 \(\Xi_R\) 似然；TSc25–27 的六面深度剖面及 \(\Xi_R=o(R^5)\)；TSc30 的任意真实无限态半振幅输运；TSc31–39 的全部实 Schwartz、高矩、真实尾、强 \(\mathcal S'\) 和 entire 转移；TSc40 的非空全实窗口及固定纯幂双向继承；TSc41 的 signed 有限适用边界校准。

本票保留 RTSc21 的三项预算，不包含任意 signed 边界的 \(\Xi_R\) 条件似然、\(\Xi_R/S_R\to0\)、无条件 \(\delta R^2\) 无限态窗口、无条件 \(N^{-q}\) 温度宽度，或任何新的正边界磁化幂律。TS 无需 H2，但也未证明 H2、固定纯幂存在性、完整全实网格唯一标度极限、严格非 Gaussian、OS/聚类或全部 Möbius/SCT 协变。完整原三维临界共形极限继续 **OPEN**。
