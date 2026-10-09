# 第十批：真实磁化交叉尺度、完整零谱与一端口响应的原尺度边界

**Unit：Ising 3.3.9。日期：2026-10-09 UTC。状态：四份主稿均经指定非作者全文复核通过；最终采用范围及冻结身份见各审查记录。**

研究对象仍是 [完整题面](../input/problem.md) 中的三维临界最近邻 Ising 无限自由态。固定纯幂归一化、所有实数网格趋零、全场分布及 Schwartz 混合矩、非高斯性、完整 OS 与 Möbius 协变都没有被替换。**完整问题仍未解决，也未被否定。**

本批在真实磁场和 Lee–Yang 零点上取得新的尺度控制，同时证明第九批留下的一项具体正幅度候选在其既定分解下必然消失。四条结果相互补充，但没有任何一条被冒充为原模型的统一正非高斯幅度。

| 主稿 | 本批实际进展 | 关键范围 |
|---|---|---|
| [MS10：磁化交叉与零谱](../work/magnetic-scale-10.md) | 直接优化真实 \(m_c(h)/h\)，控制所有保留固定方差比例补丁的完整加权零谱；给显式分数矩误差 | 收缩坐标为 \(\sqrt{q_N}\rho\)，还不是原方差规范下的有界零点 |
| [PC：完整正钉曲率预算](../work/pinned-curvature.md) | 固定一端口分支的全部非线性四阶修正至多 \(C_f\chi_n/N^3\)；CCR9 的剩余曲率候选因而归零 | 分支与实际源在核心变化时固定；不限制核心自身的四阶量 |
| [CR：共享核心与跨边立方证书](../work/core-response.md) | 一般源块提升、至多五个源端口的任意核心、含真实跨边立方子图的全偶源精确证书；独立活跃端口预算 | 立方证书要求八条环边同强度；少端口核心响应在原尺度仍消失 |
| [RLC：径向局部比较](../work/radial-local-comparison.md) | 用局部符号条件概率及真实小场磁化，去掉返回 Ising 时的外图总体积成本；支付任意大实数钉扎参数的指数矩 | 是实际辅助场的逼近定理；不创造原模型的非高斯输入 |

## 1. 统一的原源与归一化

原尺度结论固定非零非负 \(f\in C_c^\infty(\mathbb R^3)\)，对全部充分大的实数 \(N\) 取
\[
 w_N(x)=f(x/N),\qquad n=\lceil N\rceil,
 \qquad V_N=E_{\mu_{\beta_c}^{\mathrm f}}M_{w_N}^2.
\]
既有、已审的原二点输入为
\[
 V_N\asymp_f N^3\chi_n,\quad
 W_N:=\sum_xw_N(x)\asymp_fN^3,\quad
 Q_N:=\sum_xw_N(x)^2\asymp_fN^3,
\]
\[
 \chi_n\to\infty,\qquad \chi_n\le Cn^2,
 \qquad\Phi_N:=\sup_z\sum_xw_N(x)G_c(z-x)\le C_f\chi_n.
\]
最后一条是全空间源势界，来自 MT30 的卷积平方及协方差 Cauchy–Schwarz 证明；不要求相关函数沿半径单调。MS10 中按实数半径定义的 \(\chi_N\) 与这里的 \(\chi_{\lceil N\rceil}\) 在所用固定比例比较下相容。

为避免把不同量混为一谈，本报告记原规范四阶亏损为 \(K_N=D_N/V_N^2\)，其中 \(D=-\kappa_4(M)\)。MS10 的补丁量为 \(\delta_S=D_S/(2v_S^2)=K_S/2\)。零谱中的 \(q=V/W^2\) 是饱和尺度参数，而 \(r=v_S/V\) 才是补丁保留的方差比例。核心插值的 \(\Delta V/V_N\) 又是另一项实际响应。

## 2. 真实磁化给出的交叉场和完整零谱

### 2.1 优化实际磁化曲线

令 \(w\ge0\) 为非零可和源，\(A=\|w\|_\infty\)、\(W=\sum w\)、\(V=EM_w^2\)，并设
\[
 q=V/W^2,\qquad a=AW/V.
\]
对原临界耦合下的任意真实有限自由补丁 \(S\)，要求其实际方差 \(v_S\) 满足 \(r=v_S/V\ge\eta>0\)。此处不声称任意指定形状都保留该比例；既有 FT 固定正平台补丁定理可在它的范围内支付这一前提。

磁场约定为指数中加入 \(h\sum_x\sigma_x\)。原临界磁化 \(m_c(h)\) 是真实无限体积磁化；有限 GKS 及先固定源、再穷竭的次序给
\[
 \mathcal M_S(u):=\frac{d}{du}\log E_S e^{uM_S/\sqrt V}
 \le\frac W{\sqrt V}m_c(Au/\sqrt V).
\]
这是对实际倾斜自旋均值的比较。旧稿 real-response 已有的 Jensen 下响应给
\[
 \frac{\mathcal M_S(u)}u
 \ge\frac{r}{1+r u^2\delta_S/3}.
\]
本批保留整条真实磁化曲线，定义
\[
 E(h)=a\frac{m_c(h)}h,
 \qquad u(h)=h\sqrt V/A.
\]
若 \(E(h)<\eta\)，则对所有保留比例 \(r\ge\eta\) 的实际补丁，同时有
\[
 \rho_{1,S}^2\le
 \frac{\eta E(h)u(h)^2}{\eta-E(h)},
 \qquad
 \delta_S\ge
 \frac{3[\eta-E(h)]}{\eta E(h)u(h)^2}.
\]
这里 \(\rho_{1,S}\) 是补丁按**自身方差**规范化的首零点。对全部合法裸场 \(h\) 取下确界给优化尺度 \(\mathcal B_\eta(w)^2\)，不需要假设最优场存在。

也可用明确的第一交叉场
\[
 h_\eta(a)=\inf\{h>0:a m_c(h)/h\le\eta/2\},
 \qquad\Lambda_\eta(w)=\eta Vh_\eta(a)^2/A^2.
\]
临界易感度发散与 GHS 凹性保证交叉场严格为正且有限，并在交叉点取等。于是
\[
 \rho_{1,S}^2\le\mathcal B_\eta(w)^2\le\Lambda_\eta(w),
 \qquad\delta_S\ge3/\mathcal B_\eta(w)^2\ge3/\Lambda_\eta(w).
\]
这将缺失的幅度输入定位为：能否独立证明原源的 \(\mathcal B_\eta(w_N)\) 或 \(\Lambda_\eta(w_N)\) 一致有界。

### 2.2 完整的易感度加权零点测度

记补丁自身规范化的全部正虚零点为 \(\rho_j\)，重数保留。有限源的 Lee–Yang 乘积给概率测度
\[
 \mu_S=2\sum_j\rho_j^{-2}\delta_{\rho_j}.
\]
本批证明对每个 \(s>0\)，
\[
 \boxed{\quad
 \mu_S\{\sqrt q\,\rho>s\}
 \le\min\left\{1,\frac{2}{s\sqrt\eta}
                      m_c\!\left(\frac{as}{\sqrt\eta}\right)\right\}.
 \quad}
\]
证明保留精确 Stieltjes 响应核，选取 \(u=R/\sqrt r\)，然后直接使用真实磁化上界。它控制整个加权谱，未把加权测度当成无权零点计数。

当 \(a\to0\)，只用已知的定性临界连续性 \(m_c(h)\to0\)，便有一致的概率收缩，并且对每个固定 \(0<p<1\)，
\[
 \sup_{S:r_S\ge\eta}
 \int(\sqrt q\,\rho)^p\,d\mu_S(\rho)\to0.
\]
若 \(m_0=m_c(a)\le\eta/2\)，显式误差为
\[
 \sup_{S:r_S\ge\eta}
 \int(\sqrt q\,\rho)^p\,d\mu_S
 \le\frac{2^p\eta^{-p/2}m_0^p
          +2\eta^{-1+p/2}m_0^{1-p}}{1-p}.
\]
两个积分端点由 \(p>0\) 与 \(p<1\) 分别支付。已有 PL 的有限分数零点 Mellin 身份被明确归属；本证明没有使用未付的热力学 Mellin 端点积分或空间平均替代。

原源满足 \(a_N\asymp_f\chi_n^{-1}\to0\) 和 \(q_N\asymp_f\chi_n/N^3\to0\)，所以这确是原模型、所有大实数尺度上的新结论。不过 \(\sqrt{q_N}\rho\) 收缩仍允许 \(\rho\to\infty\)，并不等于正非高斯幅度。

### 2.3 一个严格的真实有限模型校准

取 \(L^2\) 条各含 \(L^2\) 个顶点的独立链，链耦合为 \(J_L=L^4\)，再加 \(L^5\) 个独立自旋，所有源权为一。它是每个 \(L\) 上的真实有限两体铁磁模型，但不是原三维固定临界耦合模型。

独立键表示将每条链与锁成同一颜色的链耦合，失败概率至多 \(L^4e^{-2L^4}\)。这一误差同时支付规范化二、四阶矩及固定复场盘。所得真实模型满足
\[
 a_L\sim L^{-1},\quad q_L\sim L^{-4},\quad
 \delta_L\sim L^{-2},\quad \rho_{1,L}\sim\pi L/2,
\]
且其规范化整个生成函数趋于 \(e^{z^2/2}\)。它另有共同、在零点连续的真实总磁化上界
\(F(h)=\min\{1,\tanh h+\sqrt h\}\)。因此上述完整零谱收缩与高斯化可以同时发生。

这一例子还显示保留交叉优化的价值：交叉场给 \(\Lambda_\eta\asymp L^2\)，与真实首零点平方同阶；只代入 \(F(a_L)\) 的首零上界却是 \(L^{3/2}\) 阶。它校准了尺度损失，没有反驳原三维模型的非高斯预期。

完整证明、来源和指定审查分别见 [MS10](../work/magnetic-scale-10.md)、[交接](../msg/magnetic-scale-10.md)、[独立审查](../msg/review-magnetic-scale-10.md)。

## 3. 完整一端口曲率不能支付 CCR9

### 3.1 有限正钉收缩与尖锐常数

在任意实际有限零场自由铁磁模型，令 \(M\) 为非负源，\(u\) 为一个真正钉成正号的自旋，记
\[
 F=E(\sigma_uM),\quad V=EM^2,\quad
 c=\operatorname{Var}(M\mid\sigma_u=+)=V-F^2,
 \quad b=-\kappa_3(M\mid\sigma_u=+).
\]
实际钉扎密度是 \(1+\sigma_u\)。GHS 给 \(b\ge0\)，GKS 展开 \(E(\sigma_uM^3)-FV\) 给
\[
 0\le b\le2Fc.
\]
这个条件方差版本不需要除以 \(F\)，包含零源、重复自旋标签、钉点自带源和不连通的情形。每个与钉点正耦合连通、未被钉住的正源自旋还给严格正的对角三阶贡献；有限严格性不被当成原尺度正幅度。

对固定的一端口源分支，令 \(b_j,f_j,c_j\) 为相应量，物理根源只计一次；令 \(d_i=\mathsf F_+(i)-\mathsf F_-(i)\) 为改变核心耦合后的实际完整源势增量。CCR 的真实非线性场身份给
\[
 \mathfrak B_H:=\Delta D_H-\Delta D_\Gamma(a)
 =4\sum_jb_jd_{r_j}\ge0.
\]
分支的第四累积量没有固定符号，仅因分支固定而在差分中消失。真实分支边缘为自由态，所以 \(\mathsf F_-(r_j)\ge f_j\)，从而
\[
 f_jd_{r_j}\le f_j[\mathsf F_+(r_j)-f_j]
                 \le\mathsf F_+(r_j)^2/4.
\]
因此得到尖锐的有限常数
\[
 \boxed{\quad
 0\le\mathfrak B_H
 \le2\sum_j\mathsf F_+(r_j)^2c_j.
 \quad}
\]
一个三自旋叶分支加核心边的解析例达到常数二；它没有声称大尺度 \(N^{-1}\) 上界也达到。

### 3.2 原尺度上的统一消失

条件方差分配是关键：
\[
 \mathcal C:=\sum_jc_j
 =V_H-V_\Gamma(a)\le\sum_jV_j\le V_H.
\]
每个分支拥有的实际源只出现一次，交叉项非负。对任意有限原格点删边图，\(0\le J_e\le\beta_c\)、\(0\le u_N\le w_N\)，全空间源势界及自由穷竭给
\[
 \mathsf F_+(r_j)\le\Phi_N,
 \qquad\mathcal C\le V_N.
\]
于是
\[
 \boxed{\quad
 0\le\frac{\mathfrak B_H}{V_N^2}
 \le\frac{2\Phi_N^2}{V_N}\frac{\mathcal C}{V_N}
 \le C_f\frac{\chi_n}{N^3}\le C_f/N.
 \quad}
\]
界对任意核心大小、分支数、根位置、内部环数及有限外图深度一致；分解可随 \(N\) 改变，但在每次核心插值中必须固定。

桥分支的精确式为
\[
 b_j=2t_j(1-t_j^2)F_j^3+t_jX_j,
 \qquad X_j=-\kappa_{3,C_j\mid u_j+}(M_j)\ge0.
\]
所以第九批 CCR9 中的完整剩余量满足
\[
 0\le\mathcal A_N\le\mathfrak B_H/V_N^2
                  \le C_f\chi_n/N^3\to0.
\]
**原来等待正幅度的 CCR9 候选，在该固定一端口分解下已被排除。** 旧下转移 \(K_N\ge\mathcal A_N\) 仍真，不能反向读成 \(K_N\) 的上界。核心自己的 \(\Delta D_\Gamma(a)\) 没有被控制或删去。

本批还给出源重用的必要成本。若一组比较以 \(\theta_k\ge0\) 加权，其分支源对系数满足
\[
 \sum_{k,j}\theta_kv_{k,j}(x)v_{k,j}(y)
 \le L_Nw_N(x)w_N(y),
\]
则其数值曲率和至多 \(C_fL_N\chi_n/N^3\)。要达到 \(\varepsilon\) 量级，必须 \(L_N\ge c_f\varepsilon N^3/\chi_n\)。这不是允许把重叠证书相加的授权，也不排除把完整源分配给每个根的另一种方案；后者不能使用这里的互不重叠方差预算。

完整证明、交接与独立审查见 [PC](../work/pinned-curvature.md)、[交接](../msg/pinned-curvature.md)、[审查](../msg/review-pinned-curvature.md)。

## 4. 真正跨边的有限证书与核心端口成本

### 4.1 任意源块提升和一个真实立方子图

记
\[
 C_e(A)=\operatorname{Cov}_0(\sigma_u\sigma_v,\sigma_A),
 \qquad e=uv.
\]
CR-A 证明：若核心在其允许的奇偶投影源集合上满足
\[
 C_e(A)\le\sum_{\{i,j\}\subset A}
                 C_e(ij)G_{A\setminus\{i,j\}},
\]
则任意单顶点附着的铁磁源块可将该式提升到全部实际物理源。证明使用精确奇偶条件矩和普通零场 pairing bound；不同核心源对分配到互不重复的实际源对，零幅度保持未除形式。

特别地，允许源区域经至多五个核心端口进入时，所有偶投影至多四点，已有四源 clock 定理就支付全部偶源。这允许**任意大的核心**及真正跨边，不是只允许五个核心顶点。

另一个新结果越过五端口范围。单位立方体按
\[
 000,001,011,010,110,111,101,100
\]
排列为八环，环边统一传输 \(t\)。添加跨边 \(\{1,6\}\)，传输 \(s\)；响应边为 \(\{0,3\}\)。另外两条立方体边仍删除。删除响应边后，每个偶源的高温分子只有四项，分母为
\[
 Z=1+s(t^3+t^5)+t^8\ge1.
\]
全部十三种非平凡六源摆放的完整系数差，都有精确分解
\[
 Z^3(\mathrm{RHS}-\mathrm{LHS})
 =c_At^{m_A}(1-t^2)^2
 [P_{0,A}+sP_{1,A}+s^2P_{2,A}+s^3P_{3,A}
                         +s(1-s^2)D_A],
\]
其中各多项式系数非负，正文保留完整表格。其余偶源由既有四源式或两端点 GKS 式覆盖，公共消边因子再将响应边提升到任意有限非负强度。反射交换两条弦边，故保持环边统一且固定时，两条弦边均可改变。源块可附着在全部八个根。

这是整个 \(0\le t,s<1\) 参数矩形上的精确证书；不是有限数值采样“没有反例”。它包含原 \(t=\tanh\beta_c\) 及不超过 \(\beta_c\) 的弦边强度，但没有证明八条环边独立变强度或补齐另外两条立方边后的结论。

在这些明确合法的变边族上，保留完整正场分母可得实际压力比较
\[
 0\le\Delta p(h)
 \le h^2\Delta V/2
 \qquad(h\in\mathbb R).
\]
没有对这个压力不等式求导来获得磁化比较。

### 4.2 任意核心都要支付活跃源端口

此项与 EF13 无关。将每个根及其一端口源块记为 \(B_s\)，定义真实传输系数
\[
 a_s=E_{B_s}(\sigma_sM_s),\qquad
 A_{\Gamma,N}=\sum_sa_s,\qquad
 m_{\Gamma,N}=\#\{s:a_s>0\}.
\]
分支固定时，条件方差抵消给精确式
\(\Delta V=\sum_sa_s\Delta F_s\)。原源不重复计数，且 \(a_s,\Delta F_s\le C_f\chi_n\)，因此
\[
 \boxed{\quad
 0\le d_N:=\Delta V/V_N
 \le\min\{1,C_fA_{\Gamma,N}/N^3,
                  C_fm_{\Gamma,N}\chi_n/N^3\}.
 \quad}
\]
已审的有限四阶次序进一步给**整个核心变化引起的四阶增量**
\[
 0\le\Delta D_H/V_N^2\le6d_N.
\]
所以固定数目的活跃源端口，即使连接任意大的高环核心，耦合响应也在原尺度消失。新的八端口立方基本图亦然。这里没有声称未变化的大分支自身的方差或四阶量消失。

宏观方差增量或固定正四阶增量的必要条件是
\[
 A_{\Gamma,N}\gtrsim N^3,
 \qquad m_{\Gamma,N}\gtrsim N^3/\chi_n.
\]
加很多零源或极弱传输的远根不能代替第一条。条件未被证明充分。在合法 EF13 结构上，原方差规范的压力误差为 \(z^2d_N/2\)；固定端口时每个 \(T_N=o(\sqrt N)\) 的真实场窗口都可比较。

完整证明和证书见 [CR](../work/core-response.md)、[作者交接](../msg/core-response.md)、[精确脚本](../tools/core-response-crosslink.py)、[完整输出](core-response-crosslink.json)、[独立审查](../msg/review-core-response.md)。审者另保留 [独立核验脚本](../tools/review-core-response-crosslink.py) 与 [核验输出](review-core-response-crosslink.json)：从正文四项闭式出发，在形式 t 的系数环上用 s 次数至多三的四点恒等唯一性核对十三个配置，未运行作者的边子集枚举。正文及 JSON 的两套完整正系数证书均通过；这不是参数网格判号。

## 5. 径向返回：用局部场误差支付符号法则

沿用 RS 的实际连续场
\[
 d\nu_T(\phi)\propto\prod_x|\phi_x|^T
 \exp[-\tfrac12\sum_x(T+d_x)\phi_x^2
                   +\sum_{x<y}J_{xy}\phi_x\phi_y]d\phi.
\]
设 \(S=\operatorname{sign}\phi\)，\(P_T\) 为其实际符号边缘；原有限 Ising 法则记 \(\mu_J\)。取绝对耦合行和界 \(B\)、对角界 \(D\) 及足够大的任意实数 \(T\)。旧 RS 的带符号径向界给 \(\delta_T=O_{B,D}(T^{-1})\)。

写 \(P_T\propto e^R\mu_J\)。单自旋翻转只改变与该点相邻的耦合，带符号插值仍满足原行和界，所以
\[
 |R(\sigma^x)-R(\sigma)|\le2B\delta_T.
\]
在铁磁 \(J\ge0\) 下，共同热浴构造四个真实边缘的耦合：
\[
 \sigma^-\le S\le\sigma^+,
 \qquad\sigma^-\le\sigma^0\le\sigma^+,
\]
其中 \(\sigma^0\sim\mu_J\)，两侧 Ising 场为 \(\pm B\delta_T\)。这只要求两侧 Ising 模型具有吸引性，不要求未知的符号边缘具有吸引性。

正源规范变量 \(X=M_w(S)/\sqrt V\)、\(Y=M_w(\sigma^0)/\sqrt V\) 满足
\[
 E|X-Y|\le2\alpha,
 \qquad\alpha=\frac{E_{\mu_{J,B\delta_T}}M_w}{\sqrt V}
 \le\frac{W}{\sqrt V}m_c(B\delta_T).
\]
只有真实 Ising GHS 被用于指数矩；随后条件采样真实径向变量。因此 RS17 的连续场指数矩条件被支付，既不要求整数 \(T\)，也没有假定连续场具 Lee–Yang 或 GHS 性质。

对原模型保留 \(d_x=6\beta_c\)，包括边界点。三个充分误差可写为
\[
 a_N^{\rm rad}\le\frac{C_f}{T_N}\sqrt{\frac{N^3}{\chi_n}},
 \qquad b_N^{\rm rad}\le\frac{C_f}{T_N\chi_n},
\]
\[
 \alpha_N\le C_f\sqrt{\frac{N^3}{\chi_n}}
                       m_c(C_{\beta_c}/T_N).
\]
它们对任意包含源的有限外图一致，**不再含 \(|H|/T_N\)**。定性连续性允许按源尺度选取足够大的 \(T_N\)，例如选单调 \(T_n\ge n^8\) 使磁化值不超过 \(n^{-8}\)，并取 \(T_N=T_{\lceil N\rceil}\)。这不声称需要的 \(T_n\) 本身有多项式上界。

RLC14 给出完整复生成函数误差。若 \(e_N=a_N^{\rm rad}+b_N^{\rm rad}+\sqrt{\alpha_N}\to0\)，则 \(R_N^2=o(\log(1/e_N))\) 是充分的增长复场盘；用整个变换的 Cauchy 导数估计及实轴 \(L\ge1\)，可比较实际压力、磁化、易感度与磁熵。有限多个有符号源由同一正包络控制，混合变换与混合矩亦可传递。

主稿还证明固定 \(T\) 的局部紧性、极限坐标在零点无原子及 DLR 核的极限传递，保证先取零外界热力学极限、再随源尺度钉扎的次序合法。结论针对这些有限零外界径向法则的任意局部弱极限，不假定固定 \(T\) 唯一，也不扩张为任意可能的径向 Gibbs 态。

Rouché 仍要求实际误差小于已指定轮廓上的原变换最小模。所有比较都允许共同极限为高斯。它们改善模型返回的误差，不支付原模型非高斯性。

完整证明、交接和独立审查见 [RLC](../work/radial-local-comparison.md)、[交接](../msg/radial-local-comparison.md)、[审查](../msg/review-radial-local-comparison.md)。

## 6. 来源、失败与指定复核

完整来源对象、不可变身份、实际读者和读域见 [source-10.json](../input/source-10.json)；初始接续见 [intake-10.md](../msg/intake-10.md)。初始远端为 1b13e762a9e22e6ad3301324844fcd07a5fa73c1，相对前批有 965 个新增、26 个修改、合计 991 个变化的非树路径，零删除；组装时核对完整双树，纠正了初始总数转录错误，记录保留在 intake。数字只表示元数据盘点，不是读完其他 unit 全部新结果的声明。其他 unit 只读且地位平等。

- PC 作者全文阅读 3.3.4 的 PN、PG、PD 及 PD 审查，保留真正正钉 FK 边缘与标记根偏置的区别；其完整源根平均不被本批互不重叠预算排除。未新读的无限电流祖先不作为 PC 新证明前提。
- MS10 作者全文阅读 3.3.6 B15 MR 与 3.3.8 query-zero；定向完整阅读 PL 第 3、5、7 节的指定公式及证明。旧 Jensen 下响应、MR 的定性 \(\delta/q\) 放大、PL 的分数零点身份都明确归属；不是本批新定理。
- root 全文阅读 3.3.7 radial-phase，以核对固定圆柱返回、相位界及未付的相位稳定条件。本批没有采用其未重新核读的 GC/RE/FSS/Wells 祖先为 RLC 前提，也未把这次来源阅读算作它的指定审查。
- ADCS 的实际模型约定、定理及最近邻应用重新定向核读，采用既有的定性临界连续性；没有新审完整历史电流证明，也没有从中取得定量磁场幂律。Hamiltonian 磁场与本批指数磁场的 \(\beta_c\) 因子已核对。
- Camia–El Dakkak–Peccati 2025 原文的高维讨论有条件性尺度假设；Hutchcroft 2020 的定量定理要求非 amenable 图。两者均没有支付原 \(\mathbb Z^3\) 所需的磁化上界。早期进度中误写的 2025 作者名单已在交接中显式更正。

本批唯一的新探索性程序是实际跨边立方图的精确系数计算：512 个边子集，不用浮点符号判断；保留全部整数证书。初版因 SymPy 不可用在导入时停止，成功版只用标准库；初始 4+4 通道因补响应边后出现奇环，在计算前改为真正立方的 3+5 通道。旧 1600/3500 等诊断没有重跑。独立证书审查的实际方法与范围由其审查记录给出，不能把作者的表格转录核对再算一票。

| 主稿 | 作者 | 指定完整非作者审查 | 冻结 Git blob |
|---|---|---|---|
| PC | multi_terminal | root；[记录](../msg/review-pinned-curvature.md) | a3882433170458bad7f7f5c117c96968dea6333e |
| CR | cycle_scale | multi_terminal；[记录](../msg/review-core-response.md) | 813296a116fce7d68d949466156f074b23bd8854 |
| MS10 | patch_response | cycle_scale；[记录](../msg/review-magnetic-scale-10.md) | 6ea0035516a3711a4d1861556b1c0709b2a3ad57 |
| RLC | root | multi_terminal；[记录](../msg/review-radial-local-comparison.md) | a784e0ef34451e4958d5cd46dd85d67bd337a9b6 |

RLC 审阅要求两处来源/范围文字修订：均值界仅适用未倾斜径向法则；原源尺度改指精确展示全组估计的 RS23–RS24、CCR7、MT29。公式没有改变。批次范围及最终采用状态见 [汇总边界](../msg/assembly-scope-10.md) 与 [批次审查](../msg/review-batch-10.md)。

## 7. 下一批有证据支持的方向

第一优先仍是原模型的真实小场非线性。MS10 把可用输入写成同一源尺度上实际可检查的条件：对某固定 \(t_0>0\)，
\[
 \frac{W_N}{t_0\sqrt{V_N}}
 m_c\!\left(\frac{A_Nt_0}{\sqrt{V_N}}\right)\le\eta/2.
\]
它会给正四阶量及有界首零点。定性连续性不足以支付该不等式；不能继续把趋零的裸场和固定的规范场混同。直接优化交叉场比只估计 \(m_c(A_NW_N/V_N)\) 更有用，即使假设通常预期的匹配幂律也存在这个区别。

核心路线需要同时有真正交互的环结构与体积阶传输源质量。更多一端口分支的局部正钉估计无法突破 PC14；任意大核心配固定少数源端口也无法突破 CR24。多端口附着改变了分支边缘和条件方差，或一个有充分活跃源质量的核心，才是尚未被这些定理排除的方向。该必要性不是其非线性下界。

RLC 的源尺度返回可以继续作为比较接口：有了真实连续场或符号场上的独立正证书，并支付其与原 Ising 场的轮廓或矩误差，才能向原目标转移。仅使辅助族接近原族不会创造证书。

原输入、旧冻结证明、反例及未付来源线索均保留。即使今后支付正非高斯幅度，完整题面中的固定 \(\Delta_\sigma\in(1/2,1)\)、全实网格唯一场极限、全部 Schwartz 混合矩、完整 OS/聚类、分离点核的光滑性、精确二点幂律与特殊共形协变仍须分别证明。
