# 第十一批：全实尺度观测接口的独立采用与路线调整

2026-10-07 UTC；Ising 3.3.4。原完整题面仍未解决。本文由 root 撰写；逐字读取同行文件，另行核算下列推导。同行地位平等，旧稿保持原样；本次对旧 SO 选尺度结论的加强，在本文和新状态页登记，不改写其历史证明。

本轮固定来源为 main **047b2744f581ba861fe41424c559588792a20d72**。开始时本 unit 的 162 份已发表文件全部与上批回执 7836e7516166b4fda2a4a293a7bea261830cfa1e 一致。来源身份、阅读者及实际采用深度归入 [本批来源](../input/batch-11-sources.json)。本文证明复核的重点是 AL1–AL30 以及 AL31 的原磁缺陷推论；AL32 的额外热比较只登记为有归属的既有接口，不在本次重新认证其全链。

## 1. 本次应当更新的结论

同一临界自由态、同一完整 Gaussian 磁化源、同一平面正光滑剖面下，
\[
\lambda_N/N^{1/3}\longrightarrow\infty
\quad\hbox{对全部实数 }N\to\infty.
\tag{AI1}
\]
因此上批 [SO](sparse-observation-equivalence.md) 的完整微观线性比较不再只限于所选尺度。同行 3.3.2 的 AL 稿已经明确做出这个加强，并给了一个可同时趋零的观测强度；这两个成果归属该稿，本文不重报为新定理。

其中较弱的 \(\lambda_N\ge c_\rho N^{1/3}\) 已足以控制所有显式误差。严格发散没有提供新的普适幂，也没有提供发散因子的速率。全部量都仍来自无限临界自由态的相关函数，有限外盒只用于概率实验及先行极限。

## 2. 临界易感率输入的独立重构

这里的
\[
G(x)=E_\infty\sigma_0\sigma_x,\qquad
q(k)=G(ke_1),\qquad
\chi_R=\sum_{|x|_\infty\le R}G(x)
\]
不是有限自由盒的易感率。原 unit 的 susceptibility-bound 与 susceptibility-growth-refinement 两稿已全文读取。其两条一级输入本次另行打开核查：

* Duminil-Copin–Panis，[arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)，Theorem 1.3、(1.13)，并读 Definition 1.1 的 \(L(\beta_c)=\infty\)、MMS 脚注及 (1.6)。在 \(d=3,\beta=\beta_c\) 给
  \[
  q(n)\ge \frac{c}{\chi_{4n}+n H_{4n}},
  \quad H_R=\sum_{k=0}^{\lfloor R\rfloor}(k+2)q(k).
  \tag{AI2}
  \]
* Aizenman–Duminil-Copin，[arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6)，Theorem 5.6、(5.23)–(5.24) 及临界延拓说明。其适用维数是 \(d>2\)，不是仅限论文题名中的四维；固定 \(\beta_c^{-1}\) 吸收进常数后，
  \[
  \chi_L/L^2\le C\chi_K/K^2,\qquad L\ge K\ge1.
  \tag{AI3}
  \]

未把这两个已发表定理声明为从头新证。以下从其明确形式出发的整个演算另行检查。

MMS 及三维壳计数给
\[
\chi_N\asymp \sum_{k=0}^N(k+1)^2q(k),
\quad q(N)\le C\chi_N/N^3,\quad \chi_N\le CN^2.
\tag{AI4}
\]
对 \(1\le r\le N\) 把 \(H_N\) 在 \(r\) 分开：前半以 \(q(k)\le C/(k+1)\) 控制，后半以带平方壳权的和控制，故 \(H_N\le C(r+\chi_N/r)\)。取 \(r\) 近于 \(\sqrt{\chi_N}\)，越界时使用 \(H_N\le CN\)，得到 \(H_N\le C\sqrt{\chi_N}\)。将其与 AI2、AI4 组合，令 \(X=\chi_{4n}\)，得
\[
c n^3\le X^2+nX^{3/2}\le CnX^{3/2};
\]
最后一步使用 \(X\le Cn^2\)。于是 \(\chi_N\ge cN^{4/3}\)，包括把 \(n=\lfloor N/4\rfloor\) 换回全部大整数 \(N\)。

严格发散需要 AI3。记 \(a_K=\chi_K/K^2\)。对 \(k\ge K\)，AI3–AI4 给 \(q(k)\le Ca_K/(k+1)\)。在 \(K,r\) 两处拆和后，
\[
H_N\le H_K+Ca_Kr+C\chi_N/r
 \le H_K+C\sqrt{a_K\chi_N}.
\tag{AI5}
\]
第二步的最优点 \(r_*=\sqrt{\chi_N/a_K}\ge K\)；若 \(r_*>N\)，直接以 \(Ca_KN\) 控制 \(K\) 后的全部和即可，仍得所示界。

若有 \(\chi_{N_j}\le M N_j^{4/3}\)，则 \(\chi_{N_j}/N_j^2\to0\)。AI3 把这一列的小量控制扩展到所有后续尺度，故 \(a_N\to0\)。固定 \(K\) 先令 \(N\to\infty\)，再令 \(K\to\infty\)，AI5 于是给 \(H_N=o(\sqrt{\chi_N})\)。令 \(n_j=\lfloor N_j/4\rfloor,X_j=\chi_{4n_j}\)。AI2 又要求
\[
c\le X_j^2/n_j^3+X_jH_{4n_j}/n_j^2.
\]
右侧第一项是 \(O(n_j^{-1/3})\)，第二项等于
\((X_j/n_j^{4/3})^{3/2}H_{4n_j}/\sqrt{X_j}\to0\)，矛盾。因此
\[
\boxed{\chi_N/N^{4/3}\longrightarrow\infty.}
\tag{AI6}
\]
真实半径 \(R\) 用 \(\chi_R=\chi_{\lfloor R\rfloor}\)；\(\lfloor R\rfloor/R\to1\)，故保留全实尺度量词。这个证明没有使用猜测的 \(\eta\)、径向连续对称、固定纯幂、bubble 发散或唯一标度极限。

## 3. 从三维易感率到平面谱规范

固定非零 \(\rho\ge0\)、\(\rho\in C_c^\infty(\mathbb R^2)\)，置
\[
\lambda_N=\lambda_{\max}
 (\sqrt{\rho_i}\,G((0,i-j))\sqrt{\rho_j})_{i,j:\rho_i>0},
\quad \rho_i=\rho(i/N).
\]
以下是旧 WT/SO 机制在新 AI6 输入下的重新核算。取一个边长与 \(N\) 可比且 \(\rho\ge\rho_0>0\) 的平面方块 \(B\)，记 \(Y_B=\sum_{i\in B}\sigma_{(0,i)}\)。Rayleigh 变分给
\(\operatorname{Var}Y_B\le C\lambda_N |B|\)。对任意三维平移 \(z\)，真实态平移不变性和协方差 Cauchy–Schwarz 给
\[
E(Y_B\tau_zY_B)\le\operatorname{Var}Y_B.
\]
展开左侧是正相关的三角重叠和。在内层平面方块内其重叠系数至少 \(c|B|\)。用有限个平面平移盖住每个法向高度上的 \(\Lambda_{\lfloor N\rfloor}\)，再对 \(O(N)\) 个高度求和，准确得到
\[
\chi_{\lfloor N\rfloor}\le C_\rho N\lambda_N.
\]
此外平面红外行和给 \(\lambda_N\le C_\rho N\)。故
\[
c_\rho\chi_{\lfloor N\rfloor}/N\le\lambda_N\le C_\rho N,
\quad
\varepsilon_N=\frac{\log(2+N)}{\lambda_N}
=o(N^{-1/3}\log(2+N)),
\quad d_N=\frac{\lambda_N}{N^2}\le C_\rho N^{-1}.
\tag{AI7}
\]
法向层所用的测度始终相同。这一步不需要任意删域上的反射正性。

完整源为 \(w_N(x)=e^{-|x|^2/(2N^2)}\)，\(X_N=M_N/\sqrt{V_N}\)，\(V_N=E_\infty M_N^2\)。有限盒中分母仍用 \(V_N\)。旧 Gaussian 块平移比较给 \(V_N\asymp N^3\chi_{\lfloor N\rfloor}\)，因而 AL 使用的 \(v,Cv,h\) 均有一致的有界系数包络。\(C\) 的收缩性由有限有符号二次型先取绝对系数，再用无限谱范数得到；没有从逐项 GKS 推出错误的 Loewner 顺序。

## 4. 完整线性比较与同时强度的独立核算

在旧 SO 的 Hilbert 规范
\(\langle f,g\rangle_N=N^{-2}\sum\rho_i f_i g_i\) 下，令
\[
t_i=\alpha\rho_i/\lambda_N,\quad
\pi_i=t_i/(1+t_i),\qquad 0<\alpha\le1.
\]
记录包含整个 mask 及被观测的自旋。Gaussian 记录的单点噪声方差 \(t_i^{-1}\) 与 reveal 权重 \(B_i/\pi_i\) 的条件噪声方差精确相等。

设 \(q^G=\alpha\langle v,(I+\alpha C)^{-1}v\rangle_N\)。由于 \(\|v\|_N\le1\)，有 \(q^G\le\alpha\)。旧 SO 的逐 mask 完成平方恒等式是
\[
Q^B-q^G=E_B[r_B^TG_B^{-1}r_B],\qquad
E_B\|r_B\|^2
\le \Big(\max_j\sum_{i\ne j}\pi_iG_{ij}^2\Big)q^G.
\tag{AI8}
\]
真实最近邻模型的 checkerboard 条件方差给 \(G_B\succeq\eta I\)，\(\eta=\frac12\operatorname{sech}^2(6\beta_c)>0\)。平面平方红外和为 \(O(\log N)\)，所以
\[
\boxed{0\le Q^B-q^G\le C_\rho\alpha^2\varepsilon_N.}
\tag{AI9}
\]
两个 \(\alpha\) 的来源分别是 \(\pi_i\) 与 \(q^G\)，不能只保留上批粗略的 \(q^G\le1\)。AI9 对所有大实 \(N\)、所有包含观测集的有限自由盒及所有 \(0<\alpha\le1\) 一致。只比较完整线性类，没有换成平均协方差的逆，也没有识别全部非线性后验。

为核对 AL 新的同时强度推导，记 \(T(g)=(N\sqrt{\lambda_N})^{-1}\sum\rho_i g_i\sigma_i\)，\(Z^E(g)=T(g)+\zeta^E(g)\)。在给定所有自旋后，
\[
\kappa_k(\zeta^B(g_1),\ldots,\zeta^B(g_k)\mid\sigma)
=\sum_i b_N^k\rho_i^k\prod_jg_j(i)\,
 \sigma_i^k\,t_i^{1-k}P_{k-2}(t_i).
\tag{AI10}
\]
这里 \(P_0,\ldots,P_4\) 依次为
\(1\)、\(1-t\)、\(1-4t+t^2\)、\(1-11t+11t^2-t^3\)、
\(1-26t+66t^2-26t^3+t^4\)；由 Bernoulli cumulant 递推直接重算。奇数阶的剩余 \(\sigma_i\) 必须保留成规范后的 \(T\)，不能换成未规范的站点数。由固定有界系数的正源 pairing 矩包络，
\[
\|\kappa_3\|_q\le Cd_N\alpha^{-2},\quad
|\kappa_4|\le Cd_N\alpha^{-3},\quad
\|\kappa_5\|_q\le Cd_N^2\alpha^{-4},\quad
|\kappa_6|\le Cd_N^2\alpha^{-5}.
\tag{AI11}
\]
这四个界包含噪声奇数累积量与真实自旋信号的相关性。

取旧 WT/SO 的同一个三次试验：\(\widetilde L=\alpha Z(v)-\alpha^2Z(Cv)\)，
\(\mathcal C=Z(h)^3-3(\nu+n_N/\alpha)Z(h)\)，并用 Gaussian 实验中的确定系数 \(k_\alpha=B_\alpha/S_\alpha=O(\alpha^3)\)。
完整 Gaussian 噪声分解给
\[
S_\alpha=6r^3+18\nu r^2
 +9(EY^4-\nu^2)r+E(Y^3-3\nu Y)^2,\qquad r=n_N/\alpha.
\]
所以
\(\alpha^{-3}\mathfrak G^G=A_N^2/(6n_N^3)+O(\alpha)\)，其中
\(A_N=-\kappa_4(X_N,T(h),T(h),T(h))\ge0\)。

AI11 的六阶分区展开保留 \(10\kappa_3^2\) 及 \(60mr\kappa_3\) 项，给三次 score 的 reveal/Gaussian 差 \(O(\alpha d_N)\)。再扣各自完整线性类的 AI9，得到同行 AL 的实际结论
\[
\boxed{\left|\alpha^{-3}\mathfrak G^B_N
-\frac{A_N^2}{6n_N^3}\right|
\le C\left(\alpha+\frac{\varepsilon_N}{\alpha}
                    +\frac{d_N}{\alpha^2}\right).}
\tag{AI12}
\]
本式先在每个有限自由盒证明，且常数一致。固定 \(N,\alpha\) 时观测集和 mask 个数有限，\(G_B^{-1}\) 有统一下界，完整源的 \(\ell^1\) 尾控制所有固定矩；这些事实足以先取外盒极限，不需要完整记录的无限维 likelihood。

取
\[
\alpha_N=N^{-1/6}\sqrt{\log(2+N)}
\]
在充分大 \(N\) 时小于一。AI7 逐项给
\[
\left|\alpha_N^{-3}\mathfrak G^B_N
-\frac{A_N^2}{6n_N^3}\right|
\le CN^{-1/6}\sqrt{\log(2+N)},\qquad
\int_{N_0}^\infty N^{-1/6}\sqrt{\log(2+N)}\,\frac{dN}{N}<\infty.
\tag{AI13}
\]
该积分是校准误差，不能冒充径向 forcing 的符号或有限原函数。数组 \(v,Cv\) 随 \(N\) 和有限盒确定地变化；这没有证明三个固定连续测试的同一速率，也没有在固定强度结果中任意交换极限。

最后，用旧 WT 的正源四次范数不等式
\(A_N^4\le D(X_N)D(T(h))^3\)、\(D(T(h))\le2n_N^2\)，得
\[
\delta_N=\frac{D(X_N)}2
\ge\frac94\left(\frac{A_N^2}{6n_N^3}\right)^2
\ge\frac94[\alpha_N^{-3}\mathfrak G_N^B-E_N]_+^2,
\tag{AI14}
\]
\(E_N\) 为 AI13 的有效上界。这校准了同一个原磁缺陷；\(A_N\) 或右侧正部的统一下界仍没有证明。

## 5. 其他新稿的阅读、采用深度和投入判断

本节所列主稿与注明的 review 均读到全文末尾；“全文读过”不等于其所有历史来源又从头认证。除下列明确重算的代数外，其余长链保持来源前提。

### 5.1 接受相互作用与信息代价

3.3.5 的 positive-response-transfer 主稿及独审把旧 AT 的完整分量权继续为
\[
\mu=1_{\rm disjoint}W^2P,\quad \mu(1)=1-r,\quad
h=P({\rm intersection}),\quad J=\int\log W\,d\mu.
\]
对归一化接受律 \(\widehat P=\mu/(1-r)\)，有限 \(W\ge1\) 给
\[
\|\widehat P-P\|_{\rm TV}=h,\qquad
h-r\le2J,\qquad
2J=(1-r)\left[
D(\widehat P\Vert P(\cdot\mid{\rm disjoint}))
+\log\frac{1-r}{1-h}\right].
\tag{AI15}
\]
root 另行核了支持集差测度及密度公式。对原源两步实际删除律，第二步墓地上独立律为零，不相交非墓地记录的密度 \(W^2/(V_D/V)\ge1\)，所以它对独立完整分量律的 TV 也恰为 \(h\)。\(\delta\to0\) 不推出完整几何近独立；上批 GI 的端点近独立不与此矛盾。

因此本批 entropy 路线应研究更长历史及端点条件几何，而不是重新包装已有两步 KL。原热尺度的 \(J\) 控制仍缺。该同行主稿 §6 的增强 IIC 全链和 §7 的 plane 长链，本次只读其范围说明，不赋予新的完整来源认证。

### 5.2 四点正振幅尝试的真实缺口

3.3.3 的 critical-fourth-lower-bound-attempt 全文保留
\(\delta=A-\mathcal C\) 的补偿，森林源平均 \(A\le(1+\tanh K_{\max})\delta\)，以及格点有环结构尚无相应平均控制。其两点图反例清楚说明
\[
V_H-V_{H\setminus K}\ge c\,(\hbox{Gaussian linear prediction energy})
\]
不是一般有限图事实。DSS 给的实际不等式方向只让这两者分别小于完整后验能量，不比较彼此。root 以 \(M=\sigma_x+\epsilon\sigma_z\) 独立代入，删 \(z\) 的损失 \(2\epsilon t+\epsilon^2\)，线性能量 \((t+\epsilon)^2\)，比值确实趋零。

其固定正系数平面 cubic 的碰撞预算另保持明确：近对角质量为 \(O((\epsilon+a)^2)\)，靠交叉两点配对求和，而非把近对角的 \(G_{12}\) 单独取上界。没有可从 \(\sigma^2=1\) 免费取得的宏观正振幅。该预算依赖所写的 P/R 与固定有界系数，不能覆盖全部随网格增长的微观优化张量。

### 5.3 六点算子入口与宏观识别是两项任务

3.3.3 的 wick-fourth-action 与其独审已全文读取。root 重算 WQ27–WQ28 的重复标签延拓、WQ40 的 \(3/2\)、WQ42 的 \(1/2\) 和 WQ47 的无序 \(1/6\)；它们一致。其四点交叉算子界
\[
\|\mathcal K_{4,B}\|\le2\|G_B\|^2
\]
不需要四点核的 Hilbert–Schmidt 性。相比之下，稿中的实际网格到连续核 action 仍明确使用 P/R、同一已选联合场律、四圈 \(L^2\) 主控、固定有限秩系数与先外盒后网格极限。

这提示本批检查六圈图的直接算子界：如果成功，它会控制完整三次系数空间的有限代数；但从这个空间选出的张量是否为一个固定宏观测试，是另一项尚需证明的识别。不能把随机维数的最优三次信号自动写成原磁化场的第四累积量。

### 5.4 归一四点核的宏观散布

3.3.2 的 normalized-fourth-macroscopic-spread 全文已读。它使用已发表的流均值区间、原 Gaussian 源尾估计和 normalized kernel 紧性；本次没有再全文重审全部三个历史来源。root 另行核算了新转换：共同中心的离散 Gaussian theta 和给
\[
\partial_{\log N}\log\mathcal K_N=3+q_N+O(e^{-cN^2});
\]
与来源中流恒等式结合后，\(q_N\) 的对数尺度下平均至少 \(59/12\)，上包络为 \(9+L^1(dN/N)\) 误差。因此 \(\{q_N\ge2\}\) 的下对数密度至少 \(5/12\)。\(Ee^{U/4}\le81\) 给 \(E[U;U>64]<1/2\)，进而 \(P(U\ge1)\ge1/128\)。

这里 \(U=\frac1{4N^2}\sum_{i<j}|X_i-X_j|^2\)。结论只排除某些极限全部支撑在四点全对角线上。两对各自重合仍可有大 \(U\)；分母已除以未知的 \(B_N\)。所以它不能单独给所有部分对角线消失，也不能给未归一振幅下界。这个归一几何证据值得保留，但当前不以它替代原两电流碰撞概率。

## 6. 本轮可靠采用范围

本批正式升级的是 AI1、AI7、AI9、AI12–AI14 所述的**实际全尺度观测校准**，并将 AI15 作为有归属的有限两步信息基线。两个易感率稿、AL 主稿及 review 的关键演算均由 root 与 observation11 分别重算，一级维数和自由态条件也已直接核对。关于 WQ、MS 及 lower-bound-attempt 的其他长链，采用边界分别如 §5 所述。

本轮后续独立证明分别见新的 ghost 几何、组件信息和观测三次空间主稿及其完整独审。需要继续补足的原始输入仍是：同一真实临界几何与固定宏观源上，有不随尺度消失的四阶缺陷或等价正响应。更多观测、完整优化及归一几何都必须对准这个量，再进入固定纯幂、全族唯一性、OS 和完整 Möbius 协变的剩余义务。

