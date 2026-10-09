# 第 31 批：带源分支核、枢轴振幅与两种必要权重

2026-10-09 UTC。研究 unit：**Ising 3.3.4**。原题状态仍为 **OPEN**，未证明，也未否定。本批接续 [第 30 批](batch-30.md) 及其已完成的[发布回执](publication-batch30.json)，采用两份各有完整非作者复核的新稿：BK 的带源分支核与带折扣占用接口，以及 PV 的枢轴振幅、非最大共同核和实际立方格抵消例子。两份作者稿、来源账、原作者冻结、最终独审、独审来源账及最终冻结，共十二份数学原件，全部原样保存；作者冻结中当时的 pending 状态保持为历史原文，当前采用状态由另存的最终 PASS 支持。

本批的主要进展有明确边界：剩余弱命中量可以精确投影到核心，并可接到原法则下的带历史折扣估计；完整无符号振幅也有真实双源流的枢轴解释，并由一个保留幸存密度的共同前缀账户支付。**原无折扣、无幸存权重的占用上界尚未得到。** 可达的立方格例子进一步说明，无符号枢轴振幅可能严格为正，而实际带符号响应恰为零；用只依赖目标似然的势能逐点支付全部无符号量，因而会遇到真实的局部障碍。

主证明见 [BK 主稿](../work/switched-branch-root-occupation-batch31.md) 与 [BK 完整独审](../work/review-switched-branch-root-occupation-batch31.md)、[PV 主稿](../work/pivotal-amplitude-and-survivor-payment-batch31.md) 与 [PV 完整独审](../work/review-pivotal-amplitude-and-survivor-payment-batch31.md)。本报告作整合转录，不增加独审票。全部原法则、停止时刻、来源深度与后到前沿的采用边界另见[来源索引](../input/batch31-source.json)、[当前远端接入](../input/remote-main-intake-batch31.md)及[采用范围](../input/adoption-scope-batch31.md)。

## 1. 原目标与本批所处的位置

[完整题面](../input/problem.md)要求在固定的零场、单位耦合、最近邻三维临界自由 Ising 态上，证明存在同一个 \(\Delta_\sigma\in(1/2,1)\) 与同一个 \(c_{\rm norm}>0\)，使
\[
\Phi_a(f)=c_{\rm norm}a^{3-\Delta_\sigma}
             \sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]
沿全部实网格 \(a\downarrow0\)，不抽子列，在 \(\mathcal S'(\mathbb R^3)\) 中收敛到唯一实随机分布；每一阶、每组实 Schwartz 测试函数的混合矩同时收敛。极限须非高斯，满足完整指定的标量 OS 公理、欧氏不变性和聚类；分离点核光滑，二点核严格归一为 \(|x-y|^{-2\Delta_\sigma}\)，并对所有有限可容许点组和全部 Möbius 变换，包括特殊共形变换，满足题定协变式。

这里的 \(c_{\rm norm}\) 不是后文的四阶标记归一化 \(c=3-2\delta\)。图最大度记为 \(D_{\max}\)，也不是未知标度维数 \(\Delta_\sigma\)。本批没有把存在条件子列、加权信息量、有限图例子或同行条件定理改写成原题结论。即使完成当前非高斯占用接口，纯幂归一化、全实网格唯一场、全部矩和完整共形协变仍须各自的实际证明。

## 2. 统一的实际查询记号

先在有限连通自由铁磁图上固定共同耦合 \(J>0\)，\(t=\tanh J\)。在已经由原 NS 策略到达的合法前缀，设查询边 \(e=uv\) 是非桥，查询前的实际分量为 \(C\)，\(D=C-e\)，第一色分量内残余源 \(S\subset C\) 是任意可行偶集，物理 targets \(x,y\in C\)。所有物理重合保留，只有自旋源集合按对称差化简。记
\[
a=g_D(S),\quad b=g_D(S\triangle uv),\quad
a'=g_D(S\triangle xy),\quad b'=g_D(S\triangle uv\triangle xy),
\]
\[
N=a+tb,\quad N'=a'+tb',\quad
p=\frac{tb}{N},\quad q=\frac{tb'}{N'},\quad r=\frac{N'}N.
\tag{B31.1}
\]
\(p,q\) 是原第一色和移位第一色对这条已选定边的奇回答概率。它们不重新选 query，也不改变第二色、初始源对、目标先验或共同停止规则。

另记 \(\gamma=G_D(u,v)\)、\(d=1+t\gamma\)、\(h=g_D(uv\triangle xy)\)、\(s=g_C(S)=N/d\)。在 DRC 的辅助双流 \(\mathbb P_D^{uv\triangle xy,0}\) 下，令 \(E=\{u\not\leftrightarrow v\}\)，\(U=C_u\cup C_v\) 是两个完整总支撑根分量，\(f=g_{D\setminus U}(S\setminus U)\)。完整无符号振幅是
\[
A_e^{xy}=\frac{th}{N^2}\,
 E_D^{uv\triangle xy,0}[1_Ef^2],\qquad
J_{xy}=r|q-p|\le A_e^{xy}.
\tag{B31.2}
\]
\(A\) 包含 no-hit 部分，不只是 DRC 的命中余项，更不是 HSA/BAC 的弱命中筛选。所有辅助流保留整数边数及正偶数装饰，不能只看模二支撑。

## 3. BK：偏置根核确实是带源总流核

SFN 既有的标号边分配证明允许保留任意非负的总整数流测试函数 \(\Phi(n_1+n_2)\)。对偶集 \(A,T\)，令 \(F_A\) 表示每个总支撑分量均含偶数个 \(A\)-点，则
\[
g_H(A)g_H(A\triangle T)\,E_H^{A,A\triangle T}\Phi
=
g_H(T)\,E_H^{T,0}[\Phi\,1_{F_A}].
\tag{B31.3}
\]
所以两边相等的是**总整数流的法则**：左边归一化后的总流等于右边在 \(F_A\) 下的条件总流。它不把具有不同第一色边界的彩色整数流法则当作同一法则，也不是一个新的一般 switching 定理。

对 BAC 的一个真正一顶点附件 \(H_z\)，设附件内部残余源为 \(S_z\)，\(p_z=|S_z|\bmod2\)，\(A_z=S_z\triangle p_z\{z\}\)。辅助总源 \(T_z\) 为零，或在有唯一 off-core target \(x\) 时为 \(zx\)。令 \(K_z\) 为完整根分量，\(\zeta_z\) 记录根分量和所有 incident 边的总整数计数，\(f_z=g_{H_z\setminus K_z}(S_z\setminus K_z)\)。所有辅助源已被根数据捕获，因此条件外部可行性为 \(f_z^2\)。

由 B31.3 得到 BK4 的精确归一化：
\[
\operatorname{Law}_{H_z}^{A_z,A_z\triangle T_z}(\zeta_z)
=
\frac{f_z^2}{m_z}
 \operatorname{Law}_{H_z}^{T_z,0}(\zeta_z),\qquad
m_z=\frac{g_{H_z}(A_z)g_{H_z}(A_z\triangle T_z)}
           {g_{H_z}(T_z)}.
\tag{B31.4}
\]
无 target 附件的 \(m_z=q_z^2\)；有 target 时为 \(q_zq'_z/v_x=q_z^2R_x/v_x\)。这正是 BAC 偏置分支核的总流投影。给定核心根数据，各分支仍独立。可以将它用于总支撑、命中集合和总整数计数；不能直接用于第一色奇偶、第一色计数或区分分配颜色的测试。尤其在无 target 附件中，两条被切换后的流都带 \(A_z\) 源，第二色不再是真空。

## 4. 命中相关的精确乘积及剩余筛选

沿用 BAC 的查询前分解：target-blind query core \(B\) 含 \(e\)，有有限个真正一顶点附件，物理 targets 在不同 fibres。只在正振幅数据上使用以下式子。令 \(U_B\) 为核心双根并集，\(S_B\) 为原源的真实奇偶投影；对已曝光的附件定义
\[
A_z^{\rm hit}=(S_z\cap K_z)\triangle p_z\{z\},\qquad
\beta_z=g_{H_z}(A_z^{\rm hit})\in(0,1].
\]
这些集确为偶集，依据是 BAC 的非零外部相关强制的命中奇偶。真正的物理命中源投影正好是 \(S_B\cap U_B\)，不是整个 \(S_B\)，也不是删掉根后另造的源。因此
\[
\chi_C=g_C(S\cap U_C)
=\chi_B\prod_{z\in U_B}\beta_z\le\chi_B,\qquad
\chi_B=g_B(S_B\cap U_B).
\tag{B31.5}
\]
两种 \(\chi\) 都在各自的**查询前、删边前**图上计算。零振幅数据不取逆，也无须借用该等式。

若 \(0<\kappa\le\varepsilon\le1\)，正振幅上的两弱事件恰为一个核心弱事件。与 BAC 的正测度推前合成：
\[
\int 1_{\{\chi_C<\varepsilon,\chi_B<\kappa\}}\,d\Lambda_C
=
R_{xy}\int1_{\{\chi_B<\kappa\}}\,d\Lambda_B .
\tag{B31.6}
\]
这里 \(R_{xy}\) 是 BAC 的附件 source routing 乘积，不是后文的前缀密度 \(R_k\)。若 \(\varepsilon<\kappa\)，还要在给定核心数据下保留 B31.4 的带源分支概率
\(\Pr\{\prod\beta_z<\varepsilon/\chi_B\}\)，不能直接删除物理筛选。

有限次真实一顶点消去可逐次组合。它既不产生一个无限最大 block tree，也不证明有利附件在原 NS 历史中的频率。第 30 批的单个最大成本强命中账户仍有效；B31.6 只是精确识别未支付对象，没有给核心弱命中量一个新上界。

## 5. 为什么不能直接换回未偏置 FK

BK 的解析校准是一条长度 \(L\) 的真正有限路径附件，端点为根 \(z\) 和唯一残余源 \(b\)，没有 off-core target，耦合仍为 \(J\)。此时 \(q=t^L\)。真空整数流在树边上只有偶数计数，两条真空流的总支撑独立开边率为 \(t^2\)。

| 根核 | 根连接到 \(b\) 的概率 |
|---|---:|
| 原 double-vacuum 根核 | \(t^{2L}\) |
| 同路径上的原自由 FK 根核 | \(t^L\) |
| BAC 的 \(f^2/q^2\) 偏置核 | \(1\) |

偏置核只有在整条路径连通时才有质量，B31.4 正将它识别成两条 \(zb\)-带源流的总根核。因此不存在不依赖 \(L\) 的常数，能把最后一行用前两行之一直接作概率上界。这是一个实际有限铁磁分支核的反例，也解释了保留正偶数装饰的重要性。

该反例不否定 CP/KR/CO 的特定 killed reference；那些结果保留不同的初始密度、原历史和 live-prefix 权重，根本没有作上述换核。它也不给原临界立方格上保留宏观 marks 的反例概率，不能否定全 Gaussian 原 \(\mu\) 下某个尚待证明的平均上界。

## 6. 无符号量除以响应后是一个有界成本

BK11 在总根数据空间上将 \(\Lambda\) 分成两个非负取向测度。对任意总根筛选 \(0\le F\le1\)，令 \(\mathcal A_F=\int F\,d\Lambda\)、\(b_F=\mathcal A_F/r\)。其归一化精确为
\[
b_F=(1-p)q\,
 E_D^{S,S\triangle uv\triangle xy}[1_EF]
+p(1-q)\,
 E_D^{S\triangle uv,S\triangle xy}[1_EF],
\quad 0\le b_F\le p+q-2pq\le1.
\tag{B31.7}
\]
两项依然是已经到达的同一个 \(D\) 上的 nodewise 辅助期望。取完辅助期望后，它才是原 marked prefix 的可预测函数。没有从这两组源重新启动另一套探索。\(F=1\) 时只有 \(|q-p|\le b_1\)，不声称相等。

设 \(P\) 是原 \(\mu\) 附加原目标先验 \(w_xw_yG_0(x,y)/V\) 的四标记法则，\(Q\) 是同一 stopped record tree 上的真正第一色移位法则。其密度为 \(r/[cG_0(x,y)]\)。于是
\[
\frac1V E_\mu\sum_k\sum_{x,y}w_xw_y\,
       \mathcal A_{F,k}^{xy}
=
cE_Q\sum_k b_{F,k}.
\tag{B31.8}
\]
时刻、targets、停止与原可预测 mask 全在两侧相同的求和内部。初始 \(G_0\) 已由目标先验抵消，不能再加一个 \(G_0\) 或换成核心方差。无穷非负和按 Tonelli 定义，等式不预先假设其有限。BAC 的原两弱余项 \(Y\) 就是 B31.8 的相应 \(F\) 特例。

## 7. 与 CP/CO 合成时确实支付了什么

为占用比较，另选 CP 的一致 target-retaining core \(\mathcal B_k\)，初始必须为 \(\mathcal B_0=G\)，始终保留两个物理 target，exterior query 不改变它。它可依赖 targets，不能默认为第四节的 target-blind \(B\)。在 internal nonbridge 上，附件相对这两个保留 targets 都无目标，routing 为一；正振幅的质量因而等于核心正振幅质量。设其投影源相关为 \(s_k\)，则
\[
s_k^2\mathcal A_{F,k}\le J_{{\rm vac},k}\le\Delta_{xy,k},
\qquad
E_Q\sum_{k<T}s_k^2b_{F,k}\le l/c\le\delta/c.
\tag{B31.9}
\]
exterior query 的两个 targets 属于同一 fibre，辅助分离事件 \(E\) 为空，故**无符号振幅本身**为零，不只是带符号响应为零。原损失 \(l\) 及其 ordinary covariance telescope 未被替换。这是专门为无符号量证明的正源平方估计，不能仅将旧 TV 定理改名获得。

再施加 CO 已证的 certified-root 消去规则：附件根有规定的历史 internal-positive-edge 证书，保留原 exterior kernel 和回答后的 common killing。设 \(C_k^{\mathcal B}\) 是该核心的真实历史势，\(L'_k,Z_k\) 为其原量，
\[
e^{-C_k^{\mathcal B}}/s_k=Z_kL'_k,\qquad
E_Q\sum I_kL'_kw(z_k)\le2D_{\max}W.
\]
在原 counted pre-query sector \(Z_k<M\) 上，B31.7 的有界成本与 B31.9 给
\[
E_Q\sum_{k<\sigma}
 (w(z_k)e^{-C_k^{\mathcal B}})^{2/3}b_{F,k}
\le(l/c)^{1/3}(2D_{\max}MW)^{2/3}.
\tag{B31.10}
\]
回到原 \(\mu\) 的两弱余项，即
\[
Y^{\rm disc}_{\varepsilon,\kappa,z}
\le c^{2/3}l^{1/3}(2D_{\max}MW)^{2/3}.
\tag{B31.11}
\]
在立方格 \(D_{\max}=6\)。原 RA 的宏观 marks、保留协方差、prospective clock 和完整最后一次获准回答均可保留；本估计没有另加 post-deletion covariance guard。真正分离 targets 的边仍不回答。弱筛选可使用另一个合法 \(B\)，历史折扣则始终使用这里明确选定的 \(\mathcal B\)。

这只控制带 \((w(z)e^{-C^{\mathcal B}})^{2/3}\) 的量。它可很小；已证的 \(C^{\mathcal B}\ge\kappa_* n_{\mathcal B}\) 方向不足以支付逆折扣。源尺度因子仍为 \(\delta_R^{1/3}R^2\) 量级，且即使它在某个额外速率下趋零，左边仍是 discounted \(Y\)。CO 的既有晚时钟版本可以沿同一证明继承，未产生新尾率或 mean lifetime。

## 8. PV：完整振幅是实际带源双流的枢轴概率

PV 使用另一对明确的辅助流：
\[
\mathbb L_C^{S,xy}=\mathbb P_C^{S,S\triangle xy}.
\]
它们在**查询前的 \(C\)** 上，均为真正带源整数流；这既不是 B31.2 在 \(D\) 上的 DRC 辅助对，也不是原来的两条 NS 流。令 \(\operatorname{Piv}_e^{xy}\) 表示删除总正支撑中的 \(e\) 会断开 \(x,y\)。

令
\(c_+=\mathbb P_D^{S,S\triangle uv\triangle xy}(E)\)、
\(c_-=\mathbb P_D^{S\triangle uv,S\triangle xy}(E)\)，
\(\alpha=(1-p)q\,c_+\)、\(\beta=p(1-q)c_-\)。
SFN/SD 的固定总流分配保留 \(E\)，加上 DRC 外部可行性平方，给出 PV8：
\[
A_e^{xy}=r(\alpha+\beta)
 =r\,\mathbb L_C^{S,xy}(\operatorname{Piv}_e^{xy}),
\qquad
q-p=\alpha-\beta.
\tag{B31.12}
\]
其关键事件等价必须使用整数支撑：若 \(e\) 是 \(xy\)-枢轴，删除它后的 \(x\)-侧边界奇性强迫该边总计数为奇数，因此两色边奇偶不同；反之，两色奇偶不同且 \(u,v\) 在 \(D\) 的总支撑中不连通时，形式根分配将两个目标分别放在两根分量内，\(e\) 正是枢轴。正 double-even 边不会提供被漏掉的枢轴情形。\(x=y\) 时事件与振幅皆零；其他物理重合按源对称差保留。

B31.12 把正负取向的和与差分开了。BK11 与 PV5–9 在 post-deletion switching 上有独立平行形成的重叠，双方账本已披露；两者共享 SFN/DRC 祖先，不宣称发现了两个互不相关的一般 switching 定理。

## 9. 共同前缀确实有限，但有幸存密度

上述 \(\alpha,\beta\) 给一个合法但通常非最大的回答耦合：
\[
K=
\begin{pmatrix}
1-p-\alpha&\alpha\\
\beta&p-\beta
\end{pmatrix},
\quad
K_{00}=1-q-\beta,\quad K_{11}=q-\alpha.
\]
\(K_{00}\ge(1-p)(1-q)\)、\(K_{11}\ge pq\)，失配概率为
\(d_e=\alpha+\beta=A/r\)，可能大于最大共同核的 \(|q-p|\)。PV 的 nodewise 辅助对只定义这些数字；没有证明同一份辅助图能被贯穿整条原 NS 历史揭示，也没有“一张图只数一次枢轴”的结论。

在原 N-v2 的 \(P,Q\) 下，令 \(b_0=G_G(x,y)\)，
\[
R_k=r_k/b_0=c\,dQ_k/dP_k,\qquad
\xi=R_0,\qquad d\Gamma=\xi\,dP_0,\quad \Gamma(1)=c.
\]
对同一可观察停止 \(\sigma\le T\) 和可选初始事件 \(B_0\)，从 \(1_{B_0}\Gamma\) 出发，第一回答使用 \(K\) 的共同对角，第二回答保留同一个原 kernel。其他相同的 query 使用全共同核；非分离桥的第一回答本来强制相同，target-separating 边不回答。其相对原 \(P\) 的 alive 密度 \(L_k\) 满足
\[
0\le L_k\le1_{B_0}\min\{\xi,R_{k\wedge\sigma}\},\qquad
E_P\sum_{k<\sigma}L_kd_{e_k}
=\Gamma(B_0)-K_\sigma(1)\le\Gamma(B_0)\le c.
\tag{B31.13}
\]
一般共同前缀机制已由 peer 3.3.1 的 FD 完整证明，本批只将其用于明确识别的非最大 kernel。参考初始法则是 \(1_{B_0}\xi P\)，不是 \(P\)。alive 前缀质量也不能改称终端 survivor 的固定边缘。

终端完成依靠 \(L_k\le1_{B_0}\xi\) 的单个可积支配和 \(P\) 下实际有限停止；\(L_k\le R_k\) 另给尾部质量上界 \(cQ(\sigma>n)\to0\)。不需要有限平均寿命，也不通过未证的有限盒无界 occupation UI 来定义极限。

令 \(D_k=L_k/R_k\in[0,1]\)，原 targets 权重精确抵消 \(b_0\)，得到
\[
\frac1V E_\mu\sum_{x,y}w_xw_y
       \sum_{k<\sigma(x,y)}D_kA_{e_k}^{xy}\le c.
\tag{B31.14}
\]
这保留 \(D_k\)，右端只是常数 \(c\)，不是 \(O(l)\)。\(B_0=\Omega\) 时的下界
\[
D_k\ge\prod_{j<k}P(\xi_{1,j}\mid\mathcal F_j)
=
\frac{t^{\sum_{j<k}\xi_{1,j}}g_{H_k}(S_{1,k})}
{G_G(a,b)\prod_{j<k}(1+t\gamma_j)}
\]
是沿实际 record 的第一色 partition telescope，包括 \(\gamma_j=0\) 的强制非分离桥；它不提供时刻、源或规模一致的逆幸存界。第二色仍选取部分未来 queries，没有被删掉。

再令 \(Z_k^{\rm src}=\max(a,b)\)，与 CO 的 \(Z_k\) 明确区分。DRC 的源平方比较及 \(D_k\le1\) 给
\[
\int (Z^{\rm src})^2\,d\mathfrak D_{\rm piv}
\le C_tl\le C_t\delta,\qquad
C_t=(1+t)^2/t^2,\quad
d\mathfrak D_{\rm piv}=L_kd_{e_k}\,dP .
\tag{B31.15}
\]
这是 FD 已有源矩机制在新非最大失配上的应用，不能删掉 \(\mathfrak D_{\rm piv}\) 所含的幸存权重，也不证明小源事件罕见。

## 10. 实际可达的立方格抵消例子

PV16–19 不只画了一张方便的局部图。它在采样 marks/currents 之前固定一个合法的 NS 顶点 well-order 与 incident orders：
\[
u=(0,0,0),\quad v=(0,1,0),\quad z=(0,0,1),\quad
x=(1,0,0),\quad y=(-1,0,0),\quad f=zu,\quad e=uv.
\]
要求 \(u\prec z\prec x\)，\(z\) 的第一条边为 \(f\)，\(u\) 的第一条边为 \(e\)。生成 marks 为 \((a,b)=(x,z)\)，targets 为 \((x,y)\)。初始真正两色源是 \((xz,0)\)，第一个 query 在 \(z\)。回答 \(f\) 的 \((0,1)\) 是可行正概率事件；它使第一色仍为 \(xz\)，第二色为 \(uz\)，故下一 query 确为 \(u\) 处的 \(e\)。两步都非桥，也未先分离 targets 或触发普通 extinction。

此时 \(C=\mathbb Z^3-f\)、\(D=C-e\)、\(S=xz\)。第一坐标反射交换 \(x,y\)，固定 \(u,v,z\) 及两条被删边，因此
\[
a'=a,\quad b'=b,\quad r=1,\quad p=q,
\qquad a'/a=b'/b=1.
\tag{B31.16}
\]
两个第一回答都可行，且都使目标响应仍为一。固定这些 marks 后，任何只依赖 \(r\) 或 \(R=r/b_0\) 的有限值势能，一步漂移均为零。

但在 predeletion 辅助对 \(\mathbb P_C^{xz,yz}\) 中，可分别固定 count-one 路径
\[
x-u-v-(0,1,1)-z,\qquad z-(-1,0,1)-y,
\]
并将这七个顶点 incident 的其余所有两色边数设零。总支撑是以 \(e\) 为枢轴的一条六边 \(xy\) 路径，外部任何双真空完成都保留该事件。incident 边数至多 42，factorial-current partition 与有界删边 tilt 给
\[
\mathbb L_C^{xz,xy}(\operatorname{Piv}_e^{xy})
\ge J^6e^{-84J}>0.
\]
有限圆柱和统一正下界传到 \(J=\beta_c\) 的实际临界源流。因此
\[
A_e^{xy}\ge J^6e^{-84J}>0,\qquad J_{xy}=0.
\tag{B31.17}
\]
正负取向在这里相等且都正，是真实抵消。

例子依赖所列预先固定次序，不声称适用于另一个已预选的 radial order。生成和 targets 共享 \(x\)，所以不满足 RA 的四个不同宏观 marks；前缀概率只在每个固定 \(R\) 下为正，没有给 \(R\to\infty\) 的统一下界。它排除的是没有其他项的 likelihood-only 逐点漂移 payment，不排除依赖源、普通协方差或几何的势能，也不否定原 \(\mu\) 下的平均估计。

## 11. 三类账户不可互换

| 原量或加权量 | 本批已证控制 | 仍必须保留的内容 |
|---|---|---|
| nodewise \(b_F=\mathcal A_F/r\) | \(0\le b_F\le1\) | 只是局部成本，不是总时间占用 |
| target-retaining core 源平方量 | \(E_Q\sum s_k^2b_{F,k}\le l/c\) | 原 \(Q\)、同一历史、源平方 |
| CO 历史折扣量 | B31.10–11 | \((w(z)e^{-C^{\mathcal B}})^{2/3}\)、规定核心规则与原 cap |
| PV 幸存量 | 原 \(\mu\) 下 \(\sum D_kA/V\le c\) | \(D_k=L_k/R_k\)，右端没有变成 \(O(l)\) |
| PV prospective 源矩 | \(\int(Z^{\rm src})^2d\mathfrak D_{\rm piv}\le C_tl\) | 非最大失配的 alive 测度 |
| 原弱源无折扣量 \(Y\) | 精确核心投影及必要下界接口仍有效 | 无权上界、逆历史/幸存预算或新的带符号原-law论证仍缺 |

前几行同时成立也不能通过丢弃小权重推出最后一行。PV 的抵消例子还表明，若目标只需要带符号 \(J\)，强行支付整个正振幅可能承担真实额外成本。后继研究因此可以直接寻找新的 signed sector payment，但本批不把尚未独审的新候选倒加为证明前提。

## 12. 临界、全源和时间限序

BK/PV 的局部恒等式先固定一个可行的有限实际前缀、有限源、物理 targets 及有限个真实附件。所需源路径和非桥替代路径都有有限证人。在真正自由外盒上先用未除法恒等式，相关分母在这些路径出现后为正，再取固定前缀的临界极限。

采用的 DRC/BAC 基础是有限删边的真空条件化、有限路径奇偶 tilt 和有限个边的整数装饰核。它给完整相关根分量几乎处处有限。可数的完整根数据原子是有限圆柱，原子收敛且极限总质量为一，因而根数据边缘有总变差收敛。这里从未声称整条无限 current law 的总变差收敛，也没有把不同确定源边界的 raw current laws 直接当作同一个绝对连续空间。

切换后的根概率和枢轴取向概率有界；固定前缀归一化为正。外部 \(f^2\le1\) 和完整根数据允许传递这些局部公式。阈值直接在实际前缀和实际根数据上定义，不把不连续筛选送过一个未说明的弱极限。

随后在每个固定实 Gaussian 宽度 \(R\) 上使用已经构造的原 \(P,Q\) 及同一可数 stopped tree。先有界时窗，后用 Tonelli/单调收敛完成全 Gaussian、targets 和时间求和；PV 终端使用实际 proper laws 和 \(L\le\xi\) 的证明。没有 growing-\(R\) 与自由体积互换、核心归一化、有限期望寿命或无界 occupation 的自动 UI。后续任何假设 \(\delta_R\to0\) 的论证仍需同一已指定 \(H\) 或 SQ 合同；本批不制造它与任意坏尺度序列的交集。

## 13. 数学复核、阅读范围与来源身份

BK 作者为 audit_scale，完整非作者复核者为 audit_response。PV 作者为 audit_native，完整非作者复核者为 audit_scale；后者明确披露了独立平行 BK11 的重叠。两份新稿均以未改动主稿获得最终 PASS。root 完整阅读两份最终作者稿与两份最终独审，负责整合与发布；这些动作不增加数学审票。既有 DRC、HSA、BAC、RB 作者或独审身份不能拿来给本批后继稿自审。

BK 原作者账有 22 行，独审账 29 行；PV 原作者账 18 行，独审账 18 行另加两项 scope。合计 87 条 source 行、89 条原 occurrence，按 blob 去重为 42 个源/范围对象。这里包括一个仅作角色披露的 BK 主稿，不把它改成 PV 的证明前提。所有四账原字段可从冻结的[来源整合准备](../input/source-preparation-batch31.json)精确重建；原 JSON bytes 另行绑定，结构相等不冒称重新序列化仍逐字相同。

58 条原明确 remote occurrence 对应 28 个不同原 \((ref,path,blob)\) 绑定，分别保留 2b620d5、1339be8、55e2fb6 的历史 pin。当前 7e6c69c 的匹配另列：42 项中 41 项已经在远端发表，共 161 条同 blob 路径；BK 角色披露对象是本批新稿，原历史的 local-only 状态不回写。身份匹配不是新语义阅读。

对读域的几个关键限制，本批仍如实保留。BK 作者完整读 CP/KR/CO 主稿及独审、CK 主稿及独审；EGC 主稿仅读所列 112 LF，未读其独审。BK 审稿人对 CP/KR/CO、BAC、SFN 作了所列完整阅读，RCF 新读仅 LF464–509。PV 审稿人完整新读 FD333LF及其94LF独审，SD 仅新读 LF1–170，若干祖先审稿和报告仅核身份；这些范围不因合并账本而升级。PV 作者与审稿人的旧完整阅读及本轮 selected 阅读分别保存。

root 对 BK reviewer ledger 依旧只声明完整的结构、reading/use/binding 字段与身份核对，不称为新逐行读完整636LF；PV reviewer ledger375LF已完整阅读，其中一次合并显示的短截断由单独 LF76–108 补回。第 31 批组装时又完整重读 BK322LF、PV211LF 与完整原题；这一后到阅读另记，不回写先前冻结包。root 的一次 PV 元数据核对曾在错误预期作者 freeze 为24LF处停止；实际原件为20LF，失败发生在任何文件写入之前，随后按真实身份核准。该事件不是数学程序或证明失败。

所有数学程序、模拟、枚举、符号计算与旧 checker 重放均为 **0**。只运行了来源/结构/字节/树/路径、可逆导航和发布身份核对。两份作者稿和独审稿仍完整保留其原署名、形成史及边界。


## 14. 当前八报告前沿：已完成的接口与保留的合同

本批另完整接入八份 canonical 报告，共 **111,617 B / 1,649 LF**。audit_response 完整读较早两份，共24,604B/361LF，原 pin 为70993c4；audit_native 完整读当前六份，共87,013B/1,288LF，pin 为本批7e6c69c。root 完整阅读两组备忘录与声明的来源记录，没有据此声称自己或本批新审过链接底稿。以下均为所保存报告的精确转述，不倒加到 BK/PV 的形成史。

### 14.1 WTC/IFP 到 AH/AE：实际偶平方已经控制，原偶量不必消失

较早 WTC 保留同一个观测记录、原完整 Gaussian 的 \(V\) 和全部物理重复标签，将目标拆成确定窗口的内外两部分。若遗漏原源方差 \(r_R(I)\to0\)，其真实高强度估计器可与固定紧时间 PAT 合成全部有限强度的张量控制；固定宏观倍数窗口仍留下其尾误差，不能换成微观平面或数据依赖窗口。

IFP 与后到 AH 对实际输出的 Poincaré 常数
\((e^{2\rho t}-1)/(2\rho t)\) 和完整 bulk 中心化 Hessian 方差结论实质重合，报告明确并列归属，不算两个不同推进。两者用任意实场的逐项协方差上限推导谱上限，未声称后验协方差在 Loewner 意义受原矩阵本身支配。其全强度结论是 \(\sup_t E\)，不是 \(E\sup_t\)，高强度靠完整 bulk 的真实线性估计器另付，不能把趋零的紧时间张量直接乘指数增长常数。

后到 AE 已把旧奇后验线性近似的均方误差提升到实际偶平方的 \(L^2\)。在报告指定的同一 SQ、原 \(\delta_R\to0\) 分支和完整 bulk 合同内，令
\(Q_t^{\rm even}=E[X^2\mid\mathcal O_t]-V\)，\(\mathcal L_t\) 为最佳线性预测，\(p_t=E\mathcal L_t^2\)，有
\[
\sup_{t<\infty}\frac{E|Q_t^{\rm even}-(\mathcal L_t^2-p_t)|^2}{V^2}\to0,
\qquad
\sup_{t<\infty}
\left|\frac{E(Q_t^{\rm even})^2}{V^2}
       -2(p_t/V)^2\right|\to0.
\]
这部分平方误差及偶能量校准已在该域内支付，不能继续标成完全未付。原偶后验本身通常不趋零。合法 allocation-only 投影仍含 magnitudes、隐藏共同方向及二次交叉项，其小量、一般 WA0 系数、partial-window 平方迁移和原 NS 自适应费用尚无这里所需的支付。

### 14.2 SOC 与正 pin 卡：一种证书的上限，另一个尚待正均值的接口

SOC 从原 spin 协方差块 Schur 补得到
\(\sum_i a_iF_i^2/V\le\rho_a\)，其中
\(\rho_a=\|D_{\sqrt a}GD_{\sqrt a}\|\)。真实 direct allocation 的线性投影能量满足
\[
L_a\le A_a\le s_I\rho_a,\qquad s_I=\max_i F_i^2/V.
\]
这是 spin 的 \(G\) 对 PS 适用域的约束；direct 观测本身的 overlap covariance 是 \(G^{\circ2}\)，两者不混同。原全 Gaussian 的卷积界给 \(s_*(R)\le C/R\)，所以在报告明确的 PS operator 适用域内，这一类 direct **线性证书**统一 \(O(R^{-1})\)，无须 SQ 或 deficit-collapse。完整 nonlinear odd 后验能量反而大于等于该线性投影，不能用上述结果给它上界，更不能给物理 \(\delta_R\) 上界。

原正 pin 卡保留真正有限 patch 自旋律和原 root 分布
\(\pi_x=w_xF_x/v\)，
\(Y_x=[-\kappa_{3,x}^+(M)/(vF_x)]_+\)。报告给
\(0\le Y_x\le2\) 以及
\(0\le K-E_\pi Y_x\le2F_*^2/v\)，其中 \(K=-\kappa_4(M)/v^2=2\delta_{\rm patch}\)。固定 patch 的方差比例和 \(O(N^{-1})\) 误差已经给出一个足够接口；尺度一致的原 \(\pi\) 正均值仍未付。该卡底稿及新后继法则研究没有作为本批 BK/PV 的数学前提。

### 14.3 一般适配有限树的相对预算已经完成

peer335 第28批报告 TP 在任意有限物理树、有限非负耦合、非负确定源和率、\(q_x(Gw)_x\le w_x\) 下，对每个确定 \(0\le a\le w\) 证明
\[
E\mathcal T_q(h(Y(u));a)
\le(1+6\sqrt u)^2\mathcal T_q(0;w),\qquad u<\infty.
\]
它保留完整有序三元组及重复标签，分母为原 \(6V_w\)，常数不依赖树大小、深度或度数。这是实际后验平均，不是任意确定场的逐点界。张量预算不需要小强度；接到相对三次响应和可观测立方预测误差时，另有报告所列的谱及 \(0<t<1\) 条件。

在这个适配有限树域内，旧粗几何费用已由唯一源腿和真实创新支付替换；相对立方误差里的旧加性 \(2t\) 也已去掉。尚未支付的是原 cubic 的有环替代路径/源腿比较及相对预算迁移。BAC 的真正一顶点附件分解不使核心成为树，也不使原 NS 历史变成该 Gaussian 观察实验。

### 14.4 DPS 的 pair 不变量与固定 \(R\) 熵有限性

peer333 DPS 研究的是 TIP：nominal 第一源始终为空或一对。它在自己的原 \(P\)、proper \(Q\)、初始 \(\Gamma\) 和 TPC crossing-first stop 下，将必要对数信息定位到两个 post-source 相关都小的类；由 pair 不变量，两种回答都留下长而非空的 nominal pair，查询前的 pair 也长。距离是实际删边余图距离，既不是欧氏宏观距离，也不是该类的正访问频率。

这里的固定实 \(R\)、完整 Gaussian KL 有限性已被报告证明，不能继续说该域只获得允许 \(+\infty\) 的结论；尚缺尺度一致的熵上界。原 \(1/c\)、初始势、原 crossing mass、回答前 cap 及最后 crossing 回答都保留。最终 source mask 不自动具有原 crossing mass。TIP 的 pair 不变量不适用于一般 union-priority NS，更不能代替 DRC/HSA 任意偶命中源。

### 14.5 P37–P39：终端完成与所有固定早期失配已付

P37 已将原最大共同核的初始失配质量降为 \(o(1)\)，并沿原 residual answer 与原 NS 延续严格构造真实终端有限测度。对终端函数须使用实际下降量 \(L_k-L_{k+1}\)，不能把只识别可预测前缀边缘的补偿 \(L_k\,TV\) 当成同一个终端律。其原终端 loss 加 active capture 估计是上界，正 active trial 的均方重叠仍未给出。失配 coin 或 parity 不是 residual odd spin 的直接观测。

P38 采用报告所核的 posted Panis 定性固定局部结论，保留其有限盒常数的更正、固定源 joining 和原颜色正规化。它证明固定局部奇源比值与一部分实际第二步失配界；也展示可达的多源前缀。parity even 不等于 integer current zero，固定局部混合不能抵消随尺度增长的 joining 放大。正暴露质量也不等于正失配质量。

**P39 已进一步覆盖全部固定查询段，因而也覆盖 P38 当时尚未付的第二步多源分支。** 在其指定同一 IM-H/IP-H collapse 族、原四 Gaussian marks、NS policy 和 CR stop 下，
\[
\forall m\in\mathbb N\ {\rm fixed},\qquad
\mathfrak D_A\{k<m\}
\le\mathfrak D_{\rm all}\{k<m\}=o(1),
\]
对任意可随 \(R\) 变化的初始事件 \(A\) 一致。证明按报告保留固定窗口的两类坏事件：另一有源分量入窗，以及无源分量同时碰两窗；颜色传送保留全部原正整数重数，只在零边上补二。在线最大共同核的累计失配和整段 TV 之间保留必要的 \(2m\) 因子，未当成相等。

可以沿同一完整族定性选取确定 \(m_R\to\infty\)，甚至 \(m_R\le\sqrt R\)，使早期质量仍趋零；没有增长速度，不能换成任意预定增长时窗。有正 crossing mass 时可推出原 \(P\) 在 \(m_R\) 之后命中残余类的正下界；它不说该类第一次出现很晚，也不把有限失配质量直接改叫物理概率。

P39 使用最大共同核的 \(TV(p,q)=|q-p|\) 和自己的 alive 密度。PV 的 \(A/r=\alpha+\beta\) 一般更大，B31.17 可使前者零而后者正。故 P39 不自动消去 PV 的非最大早期失配，也不支付 BK 的 \(cE_Q\sum b_F\)。P37 的 PL 和 P39 的 OT 仍是报告明确标注的 author-only 尝试，不纳入本批已审定成果；任意固定时窗已经被排除，不等于长历史与正终端能量已经得到。

## 15. 更新后的研究义务

当前不再将“实际终端延续”“所有固定早期最大失配”“完整 bulk 偶平方 \(L^2\)”“一般适配有限树相对预算”或“固定 \(R\) TIP KL 有限性”笼统列为开放。它们在上述报告明确的原模型/观测法则和同族条件内已经有结果；本批按报告层接入其证明状态与范围。

尚需的关键输入仍是：

1. 在原 \(\mu/P/Q\)、原目标权重和实际长历史中，控制 BK18 的无折扣两弱振幅，或直接找到足够的带符号响应支付。不能把 \(s^2\)、\(D_k\) 或历史折扣的小值删掉。
2. 若以几何或正 pin 作见证，证明原法则下保留宏观 marks 的正频率、正条件均值或可用比较成本；有限正概率局部例子不足以提供它。
3. 将所用同一 \(H\)/SQ 条件连接到每一条可能的坏实尺度序列，或另走不依赖该交集的实际模型路线。定性 \(m_R\to\infty\) 不是所需任意尺度速率。
4. 对纯幂归一化、全实网格唯一 \(\mathcal S'\) 场和全部 Schwartz 混合矩、同一极限场非高斯、完整 OS/聚类、分离光滑核与所有允许 Möbius/SCT，分别补齐原题量词下的证明。

正在另行开展的 routed-source matching 与 positive-pin/FK 法则工作有各自作者稿、来源和复核流程；它们不作为本批的已采用新定理，也不倒改本批十二份数学原件。原题仍为 **OPEN**。

## 16. 本批保护范围与发布方式

本批内容接入固定在 B30 回执后的 main **7e6c69c879c6cf048e31eec68dd1c499d5bdc9c4**、完整 tree **0f520b94ad48dd22af5a2748832fc0ab6e54d806**：8,544 叶、13 个平等研究 unit，其中本 unit 614 叶。全部既有本 unit 叶子与已发布内容一致，未假定旧会话有未发表成果。

21 份原样归档对象共533,888B：12份数学作者/审稿原件196,979B，两组三件前沿包73,099B，三件来源整合准备263,810B。完整来源索引有50个不同身份，其中49个在当前接入已发表、共171条匹配路径；唯一新稿角色披露对象通过本批原件单独绑定。原始89条 source/scope occurrence、28个历史 pin、八报告的阅读主体及早晚接入顺序全部保留。

六份导航仅作声明且可逆的增补，其余608个既有本 unit 叶子保持；其中605个有本地原件逐字比对，三件仅远端存在的旧文件由完整 base tree 保留。其他 unit 和根目录不写。整组转录检查、实际提交、每份完整原正文读回及独立发布回执另记；本报告不预先声称未来的提交号或读回成功。发布使用当时 fresh main 的完整树、同 unit 并发保护与 expected_sha，且 force 为 false。
