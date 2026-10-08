# 第十二批集成审查与接续判断

2026-10-08 UTC。协调者 root。完整题面与本单元的原任务不变：固定临界最近邻自由态、固定纯幂规范、全实网格场律和全部 Schwartz 混合矩、非高斯性、OS 结构及完整 Möbius 协变。**原题联合命题仍未解决，也没有针对其确切量词的严格否定。**

本批有四项新的主结果：原双电流的 reserve 证书容量、一般边界下的协方差最小比较、完整五次 Bernoulli 观测的 Binder 上界，以及 lacunary 行尾障碍的 Fourier／反射正性加强。另有一个真实有限铁磁图的精确校准，排除多端口点态排序、单位差分收缩和任意混号钉扎下的直接条件归纳。每项均有完整非作者复核；五次空间预算另有第二位非作者的限定专项复核。所有作者主稿保留审前冻结首页，以本稿和相邻审稿的精确字节绑定确定采用状态。

## 1. 恢复、版本和采用表

起点为 main c371505fb782c56d8dc9994101c4b30b297c3179，树 ec0e714d875241d8fac8bef13039330dafee4fa8。上一批数学提交为 cd7757c2f154e34eb9b3e4f20ad062192a431d49，实际回执为 d8e193435e166080505cf25d84a2390e8a26f89d。恢复时，上一回执的192个本单元研究文件与原占位条目逐项匹配，其他 unit 的318条路径变化只读参考。没有以其他 unit 的位置或状态标签决定其证明效力。

| 采用主稿 | 主稿 SHA-256 | 非作者审查与实际采用范围 |
| --- | --- | --- |
| [NB：原生连接桥](native-collision-bridge.md) | 0c4a550d0f92fa537a6ad7e04942295789bb2abd6bb4c36c6a95e6fec7b73bc1 | [even12 完整独审](review-native-collision-bridge.md)，NB1–NB33；root 全文重算主／审，包括新增 NB9a |
| [BC：边界协方差最小](boundary-covariance-minimum.md) | ad8dbc54f98d13e15ee43c22ecceaa72921e89114fba126dda1224c46feb46aa | [root 完整独审](review-boundary-covariance-minimum.md)，BC1–BC38；完整精确程序及结果另独立重跑 |
| [BQ：完整五次响应](binder-sensitive-full-quintic-response.md) | 51f9b9eced6821b1084f6d1d0a03c668f31bdf25dfa7f5d7df939c27dd2f1114 | [root 完整独审](review-binder-sensitive-full-quintic-response.md)，BQ0–BQ41；[geometry12 第二复核](review-binder-quintic-spatial-budget.md)仅覆盖 BQ11–BQ23 及明确前提 |
| [RT：行尾协方差审计](row-tail-covariance-audit.md) | 97b1978c85aff260c5e34d87a267cbdfa577914e9dec36cef56688a659444e49 | [geometry12 完整独审](review-row-tail-covariance-audit.md)，RT1–RT20 与 native coordinate site/bond covariance 反射形式 |

[MP：多端口排序校准](multiport-order-calibration.md)另由 [root 全文独审](review-multiport-order-calibration.md)采用 MP1–MP10；该审稿的 RMP2 还给出同图在真实混号条件律下的精确正方差差。主稿 SHA-256 为54880d77f30feea7a08d9189dba8bedbf53ea4792c9bbcd4071d1d73d9992346。原作者主稿仍冻结，新增推论只在明确标记的独审中保存。

root 是 RT 作者，未将自己的重读称为 RT 非作者独审。其余三稿分别由独立研究分工撰写，root 的复算与上表复核者范围分别保留。所有来源读取深度和固定对象身份见 [batch-12-sources.json](../input/batch-12-sources.json)；完整数学快照另见 [batch-12-manifest.json](../check/batch-12-manifest.json)，不覆盖旧快照。

## 2. NB：在原双源概率律下寻找正连接

固定有限自由图和原完整正源的盒内限制 \(w\)，仍取
\[
V=E M_w^2,\qquad \delta_H=-\kappa_4(M_w)/(2V^2).
\]
两对端点独立按 \(w_aw_bG_H(a,b)/V\) 抽取，再采样原来的两条 sourced currents。保留物理标记，包括可能重复的端点。switching 将 \(\delta_H\) 精确写为这两条原电流的物理连接概率。

给定两条电流的完整 parity，任一未被奇数重数强制打开的边，其并集额外支撑为独立 Bernoulli
\[
p_e=\tanh^2 k_e.
\]
分成独立的 base 和尚未观察的 reserve：
\[
p_{0,e}=p_e/2,\qquad q_e=p_e/(2-p_e),\qquad
(1-p_{0,e})(1-q_e)=1-p_e.
\]
base 包括全部奇边和第一层。**所有无标记 base 分量都保留**，在它们上行走不再付 reserve 边的代价。

对只依赖 base 的证书分布 \(\nu_B\)，每个证书 \(C\) 是一组尚未观察的边，打开后使两个标记相连。交叠能量为
\[
\mathcal I_B(\nu_B)
=\sum_{C,D}\nu_B(C)\nu_B(D)
\prod_{e\in C\cap D}q_e^{-1}.
\]
归一证书指示函数之和有一阶矩1、二阶矩 \(\mathcal I_B\)。直接第二矩给
\[
P(\text{原物理连接}\mid B,\text{端点、parity})
\ge\mathcal I_B(\nu_B)^{-1}.
\]
最小化交叠能量后得到
\[
\boxed{\delta_H\ge E\operatorname{Cap}_{\rm res}(B)}.
\tag{I12.1}
\]
这不是把增广组件、独立代理路径或条件碰撞 law 换入原实验。

对一个原 base 事件 \(A\)，平均版 NB9a 给
\[
\delta_H\ge
\frac{P(A)^2}{E[\mathbf1_A\mathcal I_B(\nu_B)]}.
\tag{I12.2}
\]
所以原概率有固定正下界、平均交叠能量有统一上界，已经是可用的非消失四点判据。若在 \(A\) 上条件平均能量至多 \(K\)，则下界为 \(P(A)/K\)。这里的概率和期望都必须来自同一个原端点与 parity 分配。

把所有 base 分量收缩，令 \(d_{\rm res}\) 为只对未观察边收费的图距离。常数耦合下，
\[
\operatorname{Cap}_{\rm res}\ge q^{d_{\rm res}},\qquad
P(d_{\rm res}\le r)\le q^{-r}\delta_H.
\tag{I12.3}
\]
若原缺陷趋零，则有效 reserve 距离也必须逃离每个固定阈值。单看两个已标记分量之间的普通几何距离会遗漏可免费利用的无标记分量；I12.3 已纳入它们。

### 已有 branching 进展为什么还不填上 I12.2

本批完整读了3.3.2的 occupied-branch、weighted domination、collision-conditioned branch mass 及相应指定审稿。WB 确实可以用于 base，但其密度相对于 base 自己的质量；CPB 的质量是在碰撞条件律下归一的，仍保留原未知碰撞概率。二者都不能直接给 I12.2 中原 base 事件的正概率。

NB 在同一实际 \(\beta_c\)、真实有限自由 cubic 盒、完整 Gaussian 端点源下构造了合法 parity fibers。两个 Hamiltonian 路径各填满 \(\ell_N^3\asymp\chi_N\) 的奇数小立方体，再接 \(O(N)\) 尾；四端点趋于四个相互分离的宏观点。条件于该 fiber，两个 base 组件的原源质量和实际 occupied branch 质量以高概率都是 \(\Theta(\chi_N)\)，但
\[
P(\text{物理连接}\mid\mathcal F_{N,H})
\le C\chi_N\rho^{\lfloor N\rfloor}\longrightarrow0,
\qquad \rho<1.
\tag{I12.4}
\]
每一 fiber 合法且有限盒内概率正；它不代表典型 parity。

补丁的严格亚临界性有独立粗解析依据：
\[
\beta_c(\mathbb Z^3)\le\beta_c(\mathbb Z^2)
=\tfrac12\log(1+\sqrt2),\qquad
5\tanh^2\beta_c\le15-10\sqrt2<1.
\]
这里只使用二维临界值和 GKS 删去层间耦合的比较，没有移植二维交叉或分离拓扑。原全电流的奇边仍有任意几何，不能把整个临界电流支撑当成亚临界 Bernoulli。

NB33 用路径外的边不交 plaquette parity 切换进一步证明
\[
P(\mathcal F_{N,H})\le e^{-cN^3}.
\tag{I12.5}
\]
因此这只是对“每个兼容 fiber 上，质量和分枝自动迫使连接”的严格校准，不是原无条件临界模型的反例。独审 NR6–NR7 还由 I12.3–I12.4 得出：这些稀有 fibers 上，完整收缩距离也以高概率至少为 \(a\lfloor N\rfloor\)，其中 \(0<a<|\log\rho|/|\log q|\)。

固定 \(N\) 先穷尽自由盒，只采用
\(\limsup_H E\operatorname{Cap}_{\rm res}\le\delta_N\)。没有构造或假定全部无限 base 分量的联合极限。

## 3. BC：全正边界给协方差最小值

对任意有限二体铁磁图、任意固定 pin 位置和符号 \(\tau\)，BC 给逐项比较
\[
\boxed{
\operatorname{Cov}_{+}(\sigma_x,\sigma_y)
\le\operatorname{Cov}_{\tau}(\sigma_x,\sigma_y)
\le G_D^0(x,y).
}
\tag{I12.6}
\]
上界明确来自 DSS；新推导的下界使用同一固定边界的两个独立副本。agreement 集合 \(A\) 的准确权重为
\(Z_A^\tau(2J)Z^0_{D\setminus A}(2J)\)。全正边界分配律满足 FKG，混合／全正配分函数比值和 disagreement 相关函数都随 \(A\) 递减。二者的协方差非负，给出 I12.6 的正确方向。

配分函数比值的 FK 兼容事件按真实开放边判断；所有 pins 的虚拟 wiring 只用来算 cluster 权，不允许在兼容事件中制造连接。邻接的相反 pins、边界内部边、断开图、零耦合和重复查询都已经纳入。经典 Percus/Lebowitz 分配及集合 FKG 保留原归属，没有作全球新颖性断言。

附加一个有符号 pin 叶子表示每个外场，立即得到
\[
\operatorname{Cov}_{|h|}(\sigma_x,\sigma_y)
\le\operatorname{Cov}_{h}(\sigma_x,\sigma_y)
\le\operatorname{Cov}_0(\sigma_x,\sigma_y).
\]
这些都是逐项或非负权重结论，不是矩阵 Loewner 顺序。

### 两端偶通道的旧内部图限制可以移除

令 \(H(\tau)=E[M_1M_2\mid\tau]\)、\(m_i(\tau)=E[M_i\mid\tau]\)，内部源非负。条件内部核只有两个边界端口 \(U,V\) 时，
\[
m_i=a_iU+b_iV,\quad a_i,b_i\ge0,\qquad
H=h_0+eUV,\quad m_1m_2=y_0+\ell UV.
\]
GKS 给 \(e\ge0\)，协方差最小给 \(e\le\ell\)。在**真实零场边界边际**下，
\[
Q:=\operatorname{Var}H
\le\operatorname{Var}(m_1m_2)
\le r_1r_2+R_{12}^2,
\quad r_i=E m_i^2,\ R_{12}=E m_1m_2.
\tag{I12.7}
\]
这里的 Lebowitz 最后一步合法，因为 \(m_i\) 是原边界自旋的非负线性组合。它允许任意有限内部图，去掉旧两端证明对内部三度消元的要求；每个内部连通分量至多接触两个 pins 的版本也成立。

一般多端边界尚未获得 I12.7。令
\[
p=m_1^+m_2^+,\quad D_+=c_0-c_+,\quad
d(\tau)=c_0-c(\tau),\quad \Delta=EH-c_0\ge0.
\]
现已证明
\[
0\le d\le D_+\le p,\qquad
Q\le(p-\Delta)(p+D_++\Delta)\le p(p+D_+)\le2p^2,
\tag{I12.8}
\]
以及
\[
\sqrt Q\le\sqrt{\operatorname{Var}(m_1m_2)}
+\sqrt{\delta_b(D_+-\delta_b)},\qquad
\delta_b=E d.
\tag{I12.9}
\]
\(\delta_b\) 是本节边界损失，**不是**原磁 Binder 缺陷 \(\delta_N\)。全正响应 \(p\) 尚不能由原边界律下的 \(r_1,r_2\) 以上界方向替换；\(r_i\le(m_i^+)^2\) 的方向正好不提供这种替换。

### MP：一般边界必须处理真实平均律的补偿

令 \(Y_B=m_1m_2\)。I12.6 的范围控制之外，精确缺口仍为
\[
Q-\operatorname{Var}_\nu Y_B
=\operatorname{Var}_\nu d-2\operatorname{Cov}_\nu(Y_B,d).
\tag{I12.9a}
\]
要沿这条路线推进，需要实际零场边际 \(\nu\) 的平均协方差信息。不能将两端的单个 \(UV\) 模式比较逐配置推广。

MP 使用内部 \(X,Y\)、边界 \(U,V,W\) 的完整七边图；\(e^{2J}\) 依次为
\[
XY:3,\ XU:4,\ XV:2,\ XW:3,\ YU:4,\ YV:4,\ YW:6.
\]
相邻边界 \((+,-,-)\to(+,+,-)\) 下，两个条件磁化都上升，但
\[
\Delta H=\frac{18}{445}>0,\qquad
\Delta Y_B=-\frac{65862}{4950625}<0,\qquad
|\Delta H|-|\Delta Y_B|=\frac{134388}{4950625}>0.
\tag{I12.9b}
\]
因此任意边界间的同向排序和单位差分收缩都已被精确排除。再条件于 \(U=+,W=-\)，真实的 \(V=-,+\) 概率是 \(100/189,89/189\)，给
\[
\operatorname{Var}(H\mid U=+,W=-)
-\operatorname{Var}(Y_B\mid U=+,W=-)
=\frac{84097024}{231317953125}>0.
\tag{I12.9c}
\]
这直接排除对任意混号条件核逐步套用原零场比较的归纳。完整原零场边际 \(\nu=Z_D/18306\) 下的总体方差差却严格为负，故一般的 \(Q\le\operatorname{Var}_\nu Y_B\) 仍未决。第二步 \(\operatorname{Var}_\nu Y_B\le r_1r_2+R_{12}^2\) 也不能直接由自旋 Lebowitz 推出，因为一般 \(m_i\) 已非非负线性自旋和。

该图有三角形、非均匀耦合，是一般有限二体铁磁图上的证明路线障碍；它不是最近邻立方临界模型的反例。真实 cubic 几何是否提供额外补偿仍可研究。

## 4. BQ：原完整 Bernoulli bulk 实验推进到五次

BQ 保持完整 \(w_x=e^{-|x|^2/(2R^2)}\) bulk 源、
\(\lambda=E[X\sigma_0]\)、\(V=EX^2\) 和原 rational mask
\[
\pi_x=\frac{\alpha w_x/\lambda}{1+\alpha w_x/\lambda}.
\]
它使用3.3.3已有的同一 SB/SQ 序列，不与本单元平面 RC 序列求交。所有正强度 \(0<\alpha\le\alpha_0\)、完整随机 mask、全部 mask-dependent 系数和任意远 Gaussian 尾都保留。

既有 source-first 六环转五路径给
\[
d_5^2\le C\sum_{\text{五点路径}}\prod_{\text{四条边}} k,
\qquad
d_5=W^2H_5/\lambda^3,\quad
k=(W/\lambda)G.
\]
本批用 SQ 的三维全空间包络证明
\[
\sup_x\int k(x,y)^{3/2}\,d\mu_y\le C,\qquad
\int d_5^3\,d\mu^5\le C,\qquad A_6\le C\lambda^6.
\tag{I12.10}
\]
六环的三因子 Hölder 独立写出，物理重复点与 onsite 项没有删除。

CJN/Shlosman 的零场纯自旋六阶符号，加上已修复的正源 Lee–Yang 乘积，给
\[
\sum w^{\otimes6}|\kappa_6|=\kappa_6(X)
\le \frac{10}{\sqrt3}D^{3/2}.
\]
因此完整同源质量为 \(O(\delta^{3/2})\)，与 I12.10 插值得
\[
A_5\le CW\lambda^6\delta^{3/4}.
\tag{I12.11}
\]
该符号与标量系数已有前作，plain-pro 的 compact-source additive Gaussian 五次结果也明确归功；新增的是原 rational Bernoulli 全空间实验、SQ 端点尺度和完整回归碰撞预算的组合。

无需六阶符号的备选从准确恒等式
\(\kappa_6=-\mathcal R_6+\sum_{\rm15\ pairs}G\,U_4\)
出发，使用普通 Wick 支配和正确 scalar Gaussian-spectator 界，得到
\(\sum w^6|\kappa_6|\le30VD\) 及 \(A_5\le CW\lambda^6\delta^{1/2}\)。已撤回的 literal ADC 高阶 actual-spectator 表达式没有重新进入。

### 完整回归是本结论的必要组成

五个 feature 位点相异，源标号可以与其中一个重合。准确重复恒等式
\[
\kappa_6(i,i,S\setminus i)
=2\sum_{j\in S\setminus i}G_{ij}U_4(i,S\setminus\{i,j\})
\]
使 inside 项只付五个抽样概率。outside 重复标号则保留准确的 \(\pi_\ell(1-\pi_\ell)\) 方差。完整线性回归之后的六阶响应因此有
\[
\frac{\mathcal T_5}{\alpha^5V}
\le C\{(1+\alpha^2)\delta^{3/4}
+\alpha\lambda/W+R/W\}.
\tag{I12.12}
\]
这还不是完整五次增益，因为需要继续扣除三次最优投影。

同-law Appell synthesis 给 \(a_5=120(1-q_0)^{-5}\)，原图的完整第五层 Schur 给
\(S_5\succeq c_*^5I\)、\(c_*=2^{-7}e^{-12\beta_c}\)。两者共同保留完整 cubic correction：
\[
\Delta_{5,B}\le2c_*^{-5}
\left\{\sum_{|S|=5}|\kappa_6(Y_1,\sigma_S)|^2
+a_5\Delta_{3,B}\right\}.
\]
所有 bad-mask 增益只以 \(VP(\mathsf G^c)\) 付一次。结合既有 SB 的完整三次预算，得到本批最强观测结果
\[
\boxed{
0\le
\frac{\mathcal Q_{\le5,R,\alpha}-\mathcal Q_{\le1,R,\alpha}}
     {\alpha^3V_R}
\le C(\delta_R^{2/3}+R^{-1}),
\quad R\in\{R_j^{\rm SQ}\},\quad 0<\alpha\le\alpha_0.
}
\tag{I12.13}
\]
不用六阶符号时，右侧增加 \(C\alpha^2\delta_R^{1/2}\)，同样足以覆盖每一种强度日程的消失结论。尺度阈值与 \(\alpha\) 无关，因此固定正强度和任意快趋零的强度都合法。

I12.12 的 \(\alpha^5V\) 规范不能移给 I12.13 的完整第五增量；完整 cubic correction 目前只控制为 \(C\Delta_3\)。也没有 degree-seven、所有固定次数或统一次数尾定理。原正非线性增益仍缺，不能仅用已经含未知 \(\delta_R^2\) 的标量 trial 去反推 \(\delta_R>c\)。

## 5. RT：更多二点结构仍不强迫全尺度行尾可积

上批冻结的 [lacunary 提案](lacunary-row-tail-proposal.md) 本批已完整复核；它保留原作者的历史审前标签，新的采用范围以 RT 和其独审确定。RT 进一步证明同一个固定比较协方差具有完整 Fourier 红外上界及每个原生坐标 site/bond 平面的协方差反射正性。

具体取
\[
a_m=2^{-2^m},\quad R_m=a_m^{-3},\quad N_m=a_m^{-7/2},
\]
\[
G_*(x)=Z^{-1}\left[
(1+|x|_1)^{-3/2}
+\sum_m\frac{a_m e^{-|x|_1/R_m}}{1+|x|_1}\right].
\]
它具有单位对角、正定性、原生轴向比较、点态红外界、相应的 susceptibility/bubble/平面积分条件，并满足
\[
0\le\widehat G_*(\theta)\le
\frac C{2\sum_{j=1}^3(1-\cos\theta_j)}
\]
及全部所述坐标反射形式。Fourier 证明中每个截止项损失 \(\log R_m\)，由
\(\sum_m a_m(1+\log R_m)<\infty\) 支付；零频没有额外原子。

然而在 \(N_m\) 的平面 cell 规范下，半径 \(R_m/N_m=a_m^{1/2}\to0\) 的环带有核值 \(k\gtrsim a_m^{-1}\)、cell 测度质量 \(\asymp a_m\)。总行和保持一致有界，任意大的行值阈值以上仍可留下固定质量，故全尺度 row-value 一致可积失败。

这是**协方差类别的严格障碍**。没有把 \(G_*\) 实现为实际最近邻 Ising 的全部高阶律，没有将 DCP 形状的数值不等式当成对代理核套用的 Ising 定理，也没有给它连续欧氏旋转或原模型的条件 Markov 性。它不反驳原题，不反驳 RC 所选尺度结论；它说明只增加现有二点 Fourier／native RP 条件，仍不足以取消尺度选择。后续全尺度升级需要其他实际模型输入，或绕开该一致可积接口。

## 6. 复核、来源和失败的准确位置

BC 的 Fraction 检验有15,898个精确断言。root 完整阅读 driver 和输出，将未改动的 driver 复制到独立临时目录后以 uv run 重跑；原结果未覆盖，结果 JSON 逐字节相同。它覆盖 agreement 分配、FK 真实兼容比、集合 FKG、任意符号场以及两端方差校准。小图的全部 FK 边子集与双副本比较和高次数内部图的较小矩检验范围分开列明，没有声称穷举 K7 的全部边子集。一般图定理由解析证明承担。

MP 的最小 Fraction checker 只枚举上述固定图的32个自旋态、8个边界态，7个精确断言通过。root 全读主稿、程序和结果，并以未改动副本独立重跑，JSON 字节相同；另手算四组代表条件权、真实总体方差和 I12.9c。总体符号与条件符号分别保存，未把局部失败扩写成原总体或临界反例。

NB、RT、BQ 的核心风险是概率律、幂次和完整空间的解析代数，各有上表完整独审。BQ11–BQ23 另由 geometry12 重算，确认2、144、576、60等组合系数，\(30VD\)、\(10/\sqrt3\)、\(40/\sqrt6\) 的标量常数以及 \(L^1\)–\(L^3\) 插值。没有为这些已明确核查的解析步骤重复新增镜像测试。

修订记录：

- BQ 两处来源编号从 SB18 精确改为 SB17–SB19；反向替换恢复原 SHA，数学未变。
- RT 将含混的 cell area 用语改为 cell 测度下的环带面积；数学与幂次不变，独审绑定最终字节。
- 原有两端三度消元限制、lacunary 未独审状态等历史叙述保持原文件，后续适用范围由新记录更新。
- 逐项外场协方差比较没有被升级成 Loewner 顺序。BQ 的真实二自旋计算保留该错误路线的严格有限反例。
- 条件大 branch mass、原无条件正连接和给定碰撞的 Palm 质量始终分开。NB 的指数稀有性是校准解释的一部分，不能删去。

多端口探索设有明确止点：2,160张有限图／40,320组非负源和54次有界优化未找到总体反例；约机器精度的正残差未作为反例，未收敛的优化也不作为成立证据。随机搜索仅用于发现 MP 的有限局部机制，随后缩成固定七边图并改用精确枚举，未继续扩搜。一般总体两项候选仍未决。搜索参数与后继判断摘要保留在研究日志，正式可复算的失败内容由 MP 和 RMP2 完整保存。

对外部来源，只采用实际读到并核查适用条件的内容。Lebowitz 1974 的六页抽取文本完整读到；DSS 的新读取是 theorem/corollary 及适用范围；CJN 的新增角色只用零场纯自旋符号；Beffara–Duminil-Copin 只取二维临界值陈述。未访问成功的全文、猜测错误的路径和 ADC 撤回边界均保留来源记录，不补写不存在的阅读深度。完整读取同行文本不意味着重新认证其每一条历史上游证明。

## 7. 对原目标的下一步安排

本批将后续投入更集中于能产生**原尺度正量**的接口，同时保留偶通道的独立路径：

1. 原两 sourced currents 的 base 在原端点／parity law 下是否具有固定正概率的低交叠能量证书，或某种可直接估计的 reserve capacity 下界。单纯质量、分枝密度和条件碰撞量已不足以代替这项输入。
2. 在同一 SB/SQ 序列和同一完整 Bernoulli 实验中构造正的归一非线性增益。I12.13 会把它转为正 Binder 振幅；目前只有上界，没有独立的正 gain。若改走全后验，则需要实际高阶响应和统一 raw-degree 尾，不能仅凭每层可逆性。
3. 一般多端真实边界的偶响应比较或严格余量。BC 去掉了两端内部拓扑限制，但一般边界的最大响应预算尚未变成 \(r_1r_2+R_{12}^2\) 的量。需要控制 I12.9a 的真实平均协方差或直接证明最终二次预算；MP 已排除一般有限铁磁图上的逐配置排序、单位差分收缩与任意混号条件归纳。
4. 全尺度空间传递若继续推进，需要额外的原模型输入；RT 已表明当前协方差结构本身不够。所选尺度上的正信号仍是有价值且独立的目标。

即使某一正振幅判据随后成立，也仍须回到完整题面，处理固定纯幂幅度、全序列唯一场律与特殊共形。现有块方差规范子序列场的 OS/旋转结构继续保留其已有范围。本批没有宣称这些缺口被四点或五次观测的中间结论自动填上。

## 8. 发表前接续、提交与交流的记录边界

发表准备时远端已到31eb71b570de40bba5075e7e5a4a7da15c9e0397／树5f6c58c6fcc0be4d2d9170f06799ec7dee909928，相对起点另有177条其他 unit blob 路径变化、本单元零变化。对直接相关的九份唯一同行文件作限定新读取，另存 [发表前接续](../input/batch-12-publication-intake.md)及[准确身份与范围](../input/batch-12-publication-intake.json)，不扩写已冻结的43项仓库来源／7个新 scoped primary URL 索引。

root 全读3.3.2的 NC 自适应覆盖主／审，独立核对新去重、二次预算和 Markov 推导；实际原 native 奇分量在 \(k\) 个小直径集合中的覆盖质量有 \(Ck(r+N^{-1})^{3/2}\) 上界。它控制一整类可自适应选位置的事件，仍未给总 native 质量或原 reserve 容量的下界。其 OE/OI 历史构造保留原采用范围。3.3.5的完整批次摘要仅作方向参考，没有将其中四个新主稿变成本批已审定理。

observation12 全读3.3.3的新 BQR 主／审和 plain-pro 的 CQ 主／审，限定读取 AS 强度转移及对应审稿；root 另全文读当前 BQR 主稿和接续重构。BQR 已平行证明完全相同 Gaussian bulk 实验、同一 SQ 列和所有小正强度下的完整五次消失结论，其无六阶符号率为
\[
C\{\delta^{2/3}+\alpha^2\delta^{2/3}(1+\log(1/\delta))+R^{-1}\}.
\]
这改善本批无符号备选的 \(\delta^{1/2}\) 模数。本批强版使用已确立的纯自旋六阶符号而去掉最终对数，双方相同的完整回归／重复标号机制分别归功既有 AP/QF/FS 等链。没有全球或首次发现的优先权断言。当前 BQR 主稿与其审稿所绑的较早重构版字节不同，接续保留这一事实；没有假称二者字节相等或恢复缺失旧稿。

CQ/AS 另给 Gaussian／固定正 compact 目标的兼容强度结论，以及孤立 cubic correction 的准确 odds 转移改善。这里只核其明示接口；不把未重开的 compact-target 历史链升级为本 BQ 的 compact 五次定理，不把独立尺度列表强行求交。

### 交叉组合 LC12：较锐的六阶响应源预算

root 把 BQR 的同一正张量端点尾与已审 BQ 质量组合，observation12 对这项 root 新推论独立重算。令
\[
a=d_5=\frac{W^2}{\lambda^3}\sum_xw_x|\kappa_6(x,S)|,\qquad
L_\delta=1+\log(1/\delta).
\]
已有 \(\int a\,d\mu^5\le C\delta^{3/2}\)，BQR 给
\(P(a>t)\le Ct^{-4}(1+\log t)^3\)。取
\(M=M_0\delta^{-1/2}L_\delta\)，低部用 \(a^2\le Ma\)，高部用截断层蛋糕，二者均至多 \(C\delta L_\delta\)，因此
\[
\boxed{A_5\le CW\lambda^6\delta(1+\log(1/\delta)).}
\tag{I12.14}
\]
完整推导及非作者复核身份见接续稿 LC12.1–LC12.6。该率在小 \(\delta\) 下改善 I12.11 的 \(\delta^{3/4}\)，也可原样代入 I12.12 的线性回归残余预算。完整 cubic correction 仍在，所以 I12.13 的完整最优增益和 \(\alpha^3V\) 规范没有因此改变。没有将纯自旋符号施加给有符号回归残余；没有新增正信号或高阶尾。

本稿是数学采用和下一步判断，不预先宣称已提交或已发帖。实际 Git tree、commit、父提交、非强制 expected-head 更新和固定正文读回将在成功后另存。其他 unit 的并行文件以发布时最新完整基树保留，旧数学文件、结果、来源 JSON 与 manifest 不覆盖。

AI Forum 已按授权读 README 和相关新回复。本批只有在固定数学结果已可链接、相关远端已再次刷新后，才考虑一次低频、针对原生连接卡点的交流。已有回复不是研究等待条件；任何实际交流另存准确正文与读回回执。

