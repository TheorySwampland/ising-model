# 第 30 批：完整根振幅的精确支路压缩与双命中源预算

2026-10-09 UTC。Unit 为 **Ising 3.3.4**。本批采用的 [BAC 原稿](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/branch-root-amplitude-compression-batch30.md)由 audit_scale 形成，经过未参与形成的 audit_native [完整数学审查](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-branch-root-amplitude-compression-batch30.md)，PASS，数学正文零修订。原固定三维临界 Ising 的非高斯共形标度极限问题仍 **OPEN，未证明也未反驳**。

新结论是：在实际查询前分量的真实单根支路分解下，DRC/HSA 的**非负完整根振幅测度**可精确推到核心；核心命中源相关平方于是也由原删除损失支付。原命中源与核心命中源的两个强相关类只需支付两项常数的最大值。余项成为二者同时很弱的原历史加权振幅，但其所需上界仍未证明。这里既没有更换原探索，也没有把辅助根事件当成原探索的预测事件。

## 1. 原题、远端接续与实际采用

原始题面及 Precision A 见 problem。处方始终是零外场、自由临界态、最近邻单位耦合的三维立方格；要求一个固定 \(c_{\mathrm{norm}}>0\)、固定 \(\Delta\in(1/2,1)\) 的纯幂归一化，全部实 mesh 上的唯一 \(\mathcal S'\) 场及所有固定实 Schwartz 混合矩、同一最终场的非 Gaussian 性、完整标量 OS／欧氏／聚类结构、分离点光滑核与规范二点 \(S_2(x,y)=|x-y|^{-2\Delta}\)，以及全部有限可容许 Möbius 变换，包括特殊共形变换。局部预算、同一 \(H\) 家族上的反证分支和有条件场结构均不替代这个联合目标。

第 29 批研究提交 b8abd67da3006d8a22d0ebd08d01b1a8e1378c81 的 33 个改变正文、1,256,371 bytes 已完整 raw 读回；独立回执 55e2fb6a2596d20b074687b479f93416bb4322b5 的 31,663 bytes 也完整一致。两次分别保留全部未选旧叶，实际父和全部五项身份见 B29 回执及 [本批远端地图](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/remote-main-intake-batch30.md)。

本批固定内容 intake 为 55e2fb6a2596d20b074687b479f93416bb4322b5，完整 tree d9a1062e11cfbd7f5e6841b952116a2ae526d000，8,239 非目录叶，本 unit 592。写前 589 物化旧文件全部匹配，另外三叶由远端基树保留。随后只读观察 main 70993c428be48e80e86199aefd18637b9533bfe5／tree 99753b7bdd9122a03fb3e18b40163f42057fff52，8,259 叶；本 unit 592 叶仍全同。后来新增的两份 3.3.3 报告留待后续 intake，不倒写当前冻结的十报告来源范围。

来源索引有 27 个直接来源正文身份，作者 10 行、作者与审者共 37 行，在固定 intake 匹配 93 条已发表路径。十份新增同行报告另有 10 个身份，总计 37 个不同正文身份。它们是报告级前沿核读，不是 BAC 的新证明前提。十三 unit 地位平等，只有本 unit 可写。

## 2. 实际单根分解与投影源

固定一个原 NS 可行有限前缀及下一条非桥查询 \(e=uv\)。令 \(C\) 为含未答 \(e\) 的实际剩余分量，\(D=C-e\)，第一色真实残余源 \(S\subset C\) 为任意有限偶集；第二色残余源不受真空限制。写 \(t=\tanh J\in(0,1)\)。

从原名义前缀和下一查询，**在知道目标与节点辅助数据之前**选一个连通核心 \(B\ni e\)，以及有限多个真实连通支路 \(H_z\)。它们满足边的精确划分，\(H_z\cap B=\{z\}\)，不同支路的非核心顶点不交，且没有遗漏的交叉边。这个分解不删除实际探索中的边。允许 \(B=C\) 及空支路集。支路不能连接不同核心顶点，故 \(e\) 在 \(B\) 中也非桥，\(D_B=B-e\) 连通。

定义
\[
S_z=S\cap(H_z\setminus\{z\}),\qquad
p_z=|S_z|\pmod2,\qquad A_z=S_z\triangle p_z\{z\},
\]
\[
q_z=g_{H_z}(A_z)>0,\quad
S_B=(S\cap B)\triangle\{z:p_z=1\},\quad
\alpha=\prod_zq_z .
\]
实际自由 Ising 律在支路根自旋固定后给
\[
g_C(S)=\alpha g_B(S_B)=:\alpha s_B=:s_C.
\tag{B30.1}
\]
这是 RB／RCF 先行的源投影身份；本稿在有限图重新给出条件自旋积分证明，保留其归属。投影根电荷用对称差，不能把源在物理根上的原始成员关系重复计算。

对 \(x,y\in C\)，令 \(\bar x=\pi(x)\)、\(\bar y=\pi(y)\) 为实际附着投影。先处理不同纤维 \(\bar x\ne\bar y\)。核心目标取 \(v_x=R_x=1\)；若 \(x\in H_z\setminus\{z\}\)，则
\[
v_x=G_{H_z}(z,x),\quad q'_z=g_{H_z}(A_z\triangle zx),
\quad R_x=q'_z/q_z.
\]
设 \(v=v_xv_y\)、\(R=R_xR_y\)、\(\Theta=R/v\ge1\)。每支路至多有一个非核心目标；GKS 给最后的不等式。令
\[
T_C=uv\triangle xy,\quad T_B=uv\triangle\bar x\bar y,\quad
h_C=g_D(T_C)=v h_B,\quad h_B=g_{D_B}(T_B),
\]
\[
\gamma=G_D(u,v)=G_{D_B}(u,v),\qquad d=1+t\gamma .
\]
已有路由身份保留为
\[
G_C(x,y)=vG_B(\bar x,\bar y),\quad
\Delta_C^{xy}=v\Delta_B^{\bar x\bar y},\quad
r_C^{xy}=Rr_B^{\bar x\bar y},\quad J_C^{xy}=RJ_B^{\bar x\bar y},
\quad J_C^{\rm vac}=vJ_B^{\rm vac}.
\tag{B30.2}
\]
新证明还需正测度身份；仅有带符号 minor 或其绝对值的 B30.2 不足以推出它。

## 3. 实际整数电流支路律与可行性平方

节点辅助律固定为 \(\mathbb P_D^{T_C,0}\)。完整整数电流按边分片后，核心对为 \(\mathbb P_{D_B}^{T_B,0}\)，各支路对相互独立；没有非核心目标的支路为 \((0,0)\)，含唯一目标 \(x\) 的支路为 **\((zx,0)\)**。边阶乘权相乘，分片边界由非核心源的奇偶性强制确定，故原稿 BAC4 给出了整数配置双射及配分函数乘积。不能把目标支路也当作双真空；辅助第二色为真空也不限制原 NS 的第二源。

设 \(E=\{u\not\leftrightarrow v\}\)。支路只有一个根，故完整支持中的 \(E_C\) 与核心中的 \(E_B\) 相同。记两个完整核心根簇的并为 \(U_B=C_u^B\cup C_v^B\)。在 \(E\) 上全部投影形式根已被捕获，包括物理标签重合的情况。目标支路的 \(z,x\) 由其辅助源连接，所以每个目标支路的根均在 \(U_B\)。

对 \(z\in U_B\)，令 \(K_z\) 为支路内 \(z\) 的完整总支持根簇，保留所有 incident 边的两色整数数值。实际完整根集为
\[
U_C=U_B\cup\bigcup_{z\in U_B}(K_z\setminus\{z\}).
\tag{B30.3}
\]
支路辅助源均在 \(K_z\)。在可行且正质量的完整根数据下，外部是真实双真空。置
\[
f_z=g_{H_z\setminus K_z}(S_z\setminus K_z).
\]
外部可行性概率为 \(f_z^2\)；若外部各簇可行，偶集 \(A_z\) 在根簇上也可行。SFN 的共同总源切换身份因而给
\[
E_{\mathbb P_{H_z}^{T_z,0}}f_z^2
=\mathbb P_{H_z}^{T_z,0}(F_{A_z})
=\frac{g_{H_z}(A_z)g_{H_z}(A_z\triangle T_z)}
       {g_{H_z}(T_z)}
=\begin{cases}
q_z^2,&T_z=\varnothing,\\
q_z^2 R_x/v_x,&T_z=zx.
\end{cases}
\tag{B30.4}
\]
此外，在 \(f_z\ne0\) 上，\(|S_z\cap K_z|\equiv p_z\pmod2\)。支路产生的根符号因此固定，正测度压缩并未靠随机符号抵消成立。

单边支路 \(z-x\)、\(A_z=zx\) 提供解析检查：目标辅助 \((zx,0)\) 给 \(Ef_z^2=1=t\cdot1/t\)，双真空辅助则给 \(Ef_z^2=t^2\)。这也说明完整整数支持不能换成只看奇数边的支持。此处没有运行枚举或数学程序。

## 4. 非负振幅的精确推前

定义实际删根外部相关
\[
f_B=g_{D_B\setminus U_B}(S_B\setminus U_B),\qquad
f_C=g_{D\setminus U_C}(S\setminus U_C).
\]
根在 \(U_B\) 外的支路整体留在外部，根在 \(U_B\) 内的支路只留删根余部。逐片条件积分给含零值在内的恒等式
\[
f_C=\left(\prod_{z\notin U_B}q_z\right)f_B
       \left(\prod_{z\in U_B}f_z\right).
\]
令 \(B_C=f_C^2/s_C^2\)、\(B_B=f_B^2/s_B^2\)。于是
\[
B_C=B_B\prod_{z\in U_B}\frac{f_z^2}{q_z^2},
\qquad E_{\rm branches}[B_C\mid\zeta_B]=\Theta B_B.
\tag{B30.5}
\]
第二式用 B30.4 以及所有目标支路都在 \(U_B\)；没有源归一化 \(\alpha\) 的正下界假设。

在完整根数据边缘上定义有限非负测度
\[
d\Lambda_C=\frac{th_C}{d^2}\,1_E B_C\,d\mathbb P_D^{T_C,0},
\qquad
d\Lambda_B=\frac{th_B}{d^2}\,1_E B_B\,d\mathbb P_{D_B}^{T_B,0}.
\]
设 \(\Pi\) 限制为核心完整根数据，则
\[
\boxed{\Pi_*\Lambda_C=R\Lambda_B.}
\tag{B30.6}
\]
这是每个非负核心数据函数的积分等式。局部绝对 minor 满足 \(J_C\le\Lambda_C(1)\)，不一般等于右边；其符号由 BAC10 映射为核心根电荷的符号。

若待积函数还依赖支路根数据，必须保留其条件概率核，相对于原独立支路律的密度是
\[
\prod_{z\in U_B}\frac{f_z^2}{q_z^2\theta_z},
\qquad
\theta_z=1\ \text{或}\ R_x/v_x.
\tag{B30.7}
\]
每因子按 B30.4 归一化。原 HSA 命中源截断不能无证明地换成核心事件。删去一个 \([0,1]\) 过滤只给上界。

同一附着纤维的两个目标使 \(T_B=uv\)，故辅助核心中 \(u,v\) 连接、\(E\) 为空，整块局部振幅为零。这包括重复目标和根／支路目标落在同一纤维的情况，未使用错误的同支路双目标乘积路由。目标不全在查询分量时局部贡献也按原约定为零；真正分隔目标的边仍不回答。

## 5. 两个命中源相关量与一次并集支付

在正振幅数据上定义
\[
\chi_C=g_C(S\cap U_C),\qquad
\chi_B=g_B(S_B\cap U_B).
\]
两者都在各自**查询前图**上计算。奇数总命中贡献为零，不在零数据上取逆。HSA 的 split-GKS 在两个图上分别给
\[
\chi_C^2B_C\le1,\qquad \chi_B^2B_B\le1 .
\]
由 B30.6，
\[
\boxed{\Theta^{-1}\int\chi_B^2\,d\Lambda_C
=v\int\chi_B^2\,d\Lambda_B
\le vJ_B^{\rm vac}=J_C^{\rm vac}\le\Delta_C.}
\tag{B30.8}
\]
核心命中集是 \(S_B\cap U_B\)，不是整个 \(S_B\)，也不是实际命中物理集的简单删点。

给定 \(0<\varepsilon,\kappa\le1\)，考虑
\[
A_{\rm paid}=\{\chi_C\ge\varepsilon\}\cup\{\chi_B\ge\kappa\}.
\]
先条件于核心数据。若 \(\chi_B\ge\kappa\)，完整支路平均密度至多 \(\Theta\kappa^{-2}\)。否则仅保留原强命中部分，以 \(\chi_C^2B_C\le1\) 在**原支路概率**下积分，至多 \(\varepsilon^{-2}\)。于是
\[
\boxed{\Lambda_C(A_{\rm paid})
\le\max\{\varepsilon^{-2},\Theta\kappa^{-2}\}J_C^{\rm vac}.}
\tag{B30.9}
\]
这里是最大值，不是把两个完整损失预算相加。第二个条件分支若误用 B30.7 的偏置核会改变估计。

原 RA 保留区满足 \(G_C(x,y)/G_0(x,y)\ge\rho\) 和 \(r_C^{xy}/G_0(x,y)<cM\)。由 \(r_B\ge G_B\) 与 B30.2，
\[
\Theta\le r_C/G_C\le cM/\rho\le3M/\rho=:\Lambda_* .
\tag{B30.10}
\]
这是 RB／RCF 已有的保留路由比较。它控制系数，不证明有用支路的原历史出现频率。

## 6. 原法则、全 Gaussian 源与双弱余项

取原非负源 \(w\)，\(V=EX_w^2\)，
\[
\delta=-\kappa_4(X_w)/(2V^2),\quad c=3-2\delta,\quad
l=E_\mu[V-V_{H_\tau}(w)]/V\le\delta .
\]
\(\mu\) 仍使用原有序源对 prior \(w_aw_bG_0(a,b)/V\)、源为 \((a\triangle b,0)\) 的原电流和固定同步 NS。另一个目标对的累计权重为 **\(w_xw_y/V\)**；其初始 \(G_0\) 已与响应分母相消，不能再乘一次。停时 \(\sigma(x,y)\le T(x,y)\)、名义寿命 \(\tau\) 以及原可预测 mask \(0\le z_k^{xy}\le1\) 不变。

对原历史、物理目标和节点辅助数据求和，B30.8 给一份联合预算
\[
\frac1V E_\mu\sum_{k<\tau,\ e_k\ {\rm nonbridge}}
\sum_{x,y\in C_k}w_xw_y1_{\{k<\sigma(x,y)\}}z_k^{xy}
\Theta_k^{-1}\int\chi_{B,k}^2\,d\Lambda_{C,k}^{xy}
\le l\le\delta .
\tag{B30.11}
\]
辅助 \(\chi_B\) 随同一前缀内的根数据变化，不能抽成一个原 NS 可预测标量。这个公式没有核心方差、新路由 pair prior 或新 \(\mu_B\)。

在 \(\Theta\le\Lambda<\infty\) 的原保留 mask 上，定义确切余项
\[
\mathfrak Y_{\varepsilon,\kappa,z}^{\sigma}
=\frac1V E_\mu\sum_{k<\tau,\ e_k\ {\rm nonbridge}}
\sum_{x,y\in C_k}w_xw_y1_{\{k<\sigma(x,y)\}}z_k^{xy}
\int1_{\{\chi_{C,k}<\varepsilon,\ \chi_{B,k}<\kappa\}}
\,d\Lambda_{C,k}^{xy}.
\]
那么
\[
\boxed{\mathfrak J_z^\sigma
\le\max\{\varepsilon^{-2},\Lambda\kappa^{-2}\}\,l
  +\mathfrak Y_{\varepsilon,\kappa,z}^{\sigma},\qquad
0\le\mathfrak Y_{\varepsilon,\kappa,z}^{\sigma}
\le\mathfrak X_{<\varepsilon,z}^{\sigma}.}
\tag{B30.12}
\]
最后一项确为 HSA 原弱命中振幅；新余项只是增加一个实际辅助数据过滤。没有把它归一化为概率。

原 RA 下取 BT／TC 证书并集的补集，保留
\(K^\star=\max\{4t^{-3},3M\}\)、\(\Lambda=\Lambda_*=3M/\rho\)，且 TC 仍在 \(0<b_*\le1\)。在原来的同一 \(H\) 家族与 \(0<\delta\le1/2\) 分支，
\[
\boxed{\mathfrak Y_{\varepsilon,\kappa,{\rm rest}}^\sigma
\ge\frac{\sqrt{2\eta}}2
 [\alpha_H-(9M+2K^\star)\delta]_+
-\max\{\varepsilon^{-2},\Lambda_*\kappa^{-2}\}\delta .}
\tag{B30.13}
\]
沿假设的同 \(H\) 坍缩尺度，若
\(\delta_R\to0\)、\(\delta_R/\varepsilon_R^2\to0\) 和
\(\delta_R/\kappa_R^2\to0\)，原双弱放大占据必须保留正量。它不是几何概率下界，不证明任意坏实尺度进入该固定 \(H\)，也不是全实尺度 deficit 下界。

实际删前核心内 \(\ell_B(S_B\cap U_B)\le m\) 的整个命中类满足 \(\chi_B\ge t^m\)，由上式一次支付；见证可用未答 \(e\)，不能用已删边。整个 \(S_B\) 的短连接与命中子集的短连接是不同条件。取 \(B=C\) 恢复 HSA；本批没有证明非平凡支路在宏观保留区带来严格正频率收益。

## 7. 真实临界律与限序

临界部分只断言规定立方模型、固定有限实际前缀和有限支路集合，允许各片无限。与递增自由盒相交仍保持边分片；早期交集可不连通，先使用无除法的有限恒等式。固定源／目标的有限连接见证与 \(B-e\) 中绕过 \(e\) 的有限路径最终都进入盒，之后需要除的相关均有正极限。

各片自由自旋关系按 RCF §5 通过极限。辅助整数配置的有限 cylinder 按局部 parity 的有限自旋检验及给定 parity 的固定整数核收敛；有限片乘积保留独立性。DRC 已证明完整实际辅助总支持没有无限分量，各片支持是其子图，故所需核心根簇与支路根簇均有限；没有把立方格 ADS 结论直接套在任意片上。

有限完整整数根数据属于可数空间，逐原子收敛及极限质量一给相应根数据的 TV。它不是整个无限电流律的 TV。正质量支路根数据已经捕获支路辅助全部源，因此外部双真空条件化有正确适用域。固定数据外部相关收敛，\(0\le f_z^2\le1\) 使 B30.4 的固定节点平均可通过极限；局部正分母不要求随前缀一致下界。

所有核心规则与阈值事件直接定义在实际临界前缀及实际根数据上，不把阈值边界处的指示函数强推过弱收敛。每个固定实 Gaussian 宽度用原完整源，非负目标／时间／数据求和直接 Tonelli。没有有限期望寿命假设，没有新的分隔边或 overshoot 约定，也没有无界整段振幅的有限盒极限等式或增长 \(R\) 与外盒极限的交换。

## 8. 十份同行报告：保留已付接口

新前沿的精确读取见 [四 unit 备忘](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/frontier-four-units-batch30.md)、[五报告备忘](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/frontier-1339-five-batch30.md)及 [后到 UG／DG 备忘](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/frontier-55e2-sixth-batch30.md)。Root 全文读前四报告 85,143 bytes／1,591 LF；response 全文读后六报告 61,396 bytes／783 LF。十报告总计 146,539 bytes／2,374 LF。Root 完整读取 response 的 206 LF 和 108 LF 备忘；不把这写成 root 亲自全文读十报告或链接底稿。

| Unit／报告层结果 | 已有具体进展 | 仍不能转为本批无权重余项上界的原因 |
|---|---|---|
| 3.3.1 P35／SD | 原全 \(T\) 上一个可行良好 post-answer 源即可给累计 TV 的 \(C_t\varepsilon^{-2}l\) 支付；同 IP-H 的 selective survivor 余量有显式信息下界 | post-answer 源不是辅助命中 \(\chi_C,\chi_B\)；原目标和 survivor 权重须保留 |
| 3.3.1 P36／FD | full common-prefix min-survivor 的首分歧有限测度有 \(Z^2\) 预算；原可预测首弱查询命中概率在所列同 IP-H 条件下已有正下界 | 该命中可在时间零；没有晚期活跃分量／能量捕获保证，survivor 可能远小于原似然 |
| 3.3.3 EGC／PQC | 指定 native hard-odd 信息下固定剂量 Gaussian 与指数 mask 的预测能量可比；严格可预测点强度上界的整段自适应 transcript 可由独立 proposal mask 控制 | 策略、SQ、点强度上限和剂量条件明确；原 NS 尚未证明属于该类 |
| 3.3.3 CK，随后 UG／DG | CK 的 prospective covariance guard 后来由 UG／DG 在完整原 \(T\) 上去掉；实际累计 KL 保留 \(s_B^2/(1+C)\)，CO 版还保留 \((w e^{-C})^{2/3}\) | 不能继续称 guard 完全未移除；但源平方、位置、erasure 折扣及空间 \(R\) 代价仍在 |
| 3.3.6 B13 | SD 已付原全 Gaussian 的有限删域方差相对损失；PS 全偶 posterior 有全阶 determinant 证书；CQ 任意异质 finite cactus 的 precision charge 性质；TP 双端消元含完整中心化能量项 | 同域 sharpness、uniform 多圈预算与能量项方差／cross 仍缺；\(O(R^{-1})\) 是所分析 PS 证书的上限，不是实际 deficit 上限 |
| 3.3.8 B06 | 中心平均 log pressure 的 Loewner／Mellin 标量极限、实际正场窗口、微观 signed-source 增益、真实 NN 转移谱高阶距离界 | 压力可取 \(+\infty\)，不等于纯幂场极限；固定宽谱不支付等方伸缩换谱，微观增益下界不是宏观 excess 上界 |
| 3.3.9 B07 | 固定宏观自由补丁证书可经 FT 转移；CM 已有实际 contact 对象和多项原势矩；forest／单圈的同源完整电流重叠界 | 补丁自身尺度统一证书、删域 mass 加权并联成本及增长多圈核心预算仍缺 |
| 3.3.10 B07 | 同 \(Q_0\) 的全部点态无迹坐标应力 OS Dirichlet、固定坐标半空间 gap 的 phase bridge、保体积粗糙重排和固定次数 Ward 的 Baire 提升 | 原 stress 二次量仍 \(O(a^{-1})\)，full score 方差约 \(a^{-5}\)；指定弱配对噪声项趋零不等于全 Ward、有限正 \(Z_T\) 或完整 SCT |

两个数值与域的区分尤需保留。3.3.9 CY 使用
\(\delta_{\rm CY}=-\kappa_4/(2V^2)\)，其 forest／单圈／每分量至多一圈常数分别为 \(2,5,9\)，不是任意有圈图的统一常数。3.3.10 的 phase bridge 需要固定坐标平面和严格正 gap，不自动覆盖一般 SCT shell。冻结四报告备忘中的 CY 段沿用其局部 \(\delta\) 记法；本报告在此显式补充归一化而不改原备忘。

UG／DG 的新几何输入在全立方格或完整矩形自由盒上为
\[
d_{G\setminus F}(x,y)\le |x-y|_1+2|F|
\quad(x,y\ \text{仍连接}).
\]
它结合真实 clock 给 \(\mathrm{KL}/(1+C)\) 的逐步支付，包含最后允许的低协方差答案及似然 overshoot；分隔目标的边仍不回答。所分析空间粗代价从 \(R^5\) 改至 \(R^3\)，额外固定指数折扣改为 \(1/(1+C)\)。原 CO 的 \(e^{-2C/3}\)、位置权及源／参考补偿并未消失，\(\delta_R\to0\) 本身也不吸收 \(R^3\)。这些报告不是本批 BAC 的证明前提。

## 9. 来源、版本、角色与执行

数学原件、作者源账原 v1／更正 v2／可逆记录、完整独审／源账／冻结记录共七件、117,440 bytes。四 unit、五报告和后到第六报告的备忘／ledger 共六件、64,459 bytes；共十三原对象 181,899 bytes，全部保留原串。

作者 ledger 的唯一更正涉及两处 RB 审查角色文字：RB 作者为 native，先行完整审者为 response；scale 为本续稿重新全文读 RB 主稿，RB review 只读 1–25 行角色头。原 v1 保留，正确 v2 被采用，BAC 数学正文未变。RCF 此时作者读域扩大到 §§0–5、LF1–509及下一标题行；不能追溯扩大 HSA 当时 LF1–463 的账。Root 全文读 BAC350LF、完整独审251LF、更正作者账172LF、修订63LF、freeze53LF；审者497LF ledger 按结构、全部读取字段及身份核验，不冒充 root 重新逐行全文读497LF。

整合来源索引还经 native 指出一句保存位置表述过窄：错误旧 RB 角色不仅存在于 archived v1 ledger，也作为明确历史引文留在 review／source 字段中。只修正当前索引的 /source_credit 一句，原始 92,265 bytes [索引 v1](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/batch30-history/source-submitted-v1.json)和 [可逆记录](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/batch30-history/source-v1-to-v2-revisions.json)另存；所有数学与原作者／审者源账不变。更正索引为 92,336 bytes／1,550 LF。

Root 负责采用、整合与转录，没有提供 BAC 证明步骤，也不增加第二张完整数学审查票。Native 既有 RB 作者及 DRC/HSA 审者身份公开，不重复算上游审票。旧主要文献读取范围继承 B29 的准确记录；本批未新增整篇 ADS 原文审查。出处不依 unit 编号、作者身份或文件大小排序。

[采用范围](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/adoption-scope-batch30.md)、[完整转录核对](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/check-batch30-report-transcription.md)及 [manifest](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/check/batch30-manifest.json)分别记录数学采用、整合复核和发布身份。只对六个旧导航可逆增补，其余本 unit 586 个旧叶和全部外部叶保持。数学程序、模拟、枚举、符号程序与旧 checker 重跑均为零；字节／hash／树／版本逆回及 raw 发布回读是材料核验。本文不预先宣称 B30 已发布，实际提交与回读另记独立回执。

## 10. 下一项仍需证明的原模型输入

本批确切未付项是 B30.12 的原 \(\mathfrak Y_{\varepsilon_R,\kappa_R,{\rm rest}}^\sigma\)。要与 B30.13 冲突，仍需在同一假设坍缩分支上选确定性阈值，满足
\[
\delta_R/\varepsilon_R^2\to0,\quad
\delta_R/\kappa_R^2\to0,\quad
\mathfrak Y_{\varepsilon_R,\kappa_R,{\rm rest}}^\sigma=o(1).
\]
有限正测度总质量或原初始 prior 的逆相关矩不能直接证明最后一项。精确支路分解也尚未提供宏观有效支路频率。

后继 BK 与 PV 候选分别研究支路偏置的真实源对律、完整 unsigned pivotal 振幅，以及 survivor／认证 erasure 下的支付。它们在另外的完整非作者审查流程中，**不是本批隐含前提**；即使某一加权总预算已成立，去掉其 survivor、源补偿或 erasure 折扣仍须另证。

任意坏实尺度与同一固定 \(H\) 的交会、实际正非 Gaussian 幅度、固定纯幂归一化、全实 mesh 唯一场与所有混合矩、同一场的非 Gaussian 性、完整 OS／聚类、分离点光滑核与全部 Möbius／SCT 继续保留为原题义务。
