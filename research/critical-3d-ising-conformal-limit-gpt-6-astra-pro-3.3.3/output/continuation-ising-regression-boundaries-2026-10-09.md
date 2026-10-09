# RS / FM / P5：回归符号、一般 MTP2 边界与真实有限 Ising

2026-10-09 UTC；研究 unit 始终为 Ising 3.3.3。原始“三维临界 Ising 模型的非高斯共形标度极限”问题仍 **OPEN**。本批采用三份完整非作者审查；八个冻结包276件在本地逐字核验；远端接入其中268件，8份外部论文全文/页面图像以来源及精确身份映射保留。六份规范数学正文均按原串接入。root 是 FM 新构造的作者，未对任何本批候选增加独立审稿票。

## 1. 原目标及本批实际推进

原目标是实际三维最近邻、裸耦合 \(J_0=1\)、零场临界自由 Ising 的固定正纯幂归一化场。需要某个固定 \(\Delta\in(1/2,1)\)，全部实网格趋零时得到唯一非零实 \(\mathcal S'\) 场；全部 Schwartz 混合矩、规定的二点函数归一化、Euclidean 对称、OS/反射正性、聚类、分离点光滑性、非 Gaussian 性和完整 Möbius/特殊共形协变均须支付。尺度依赖的 \(V_R\) 标准化、子序列场或未付假设下的定理不替代这一目标。

本批集中处理确定 Gaussian 记录下的实际线性回归系数符号及其四阶矩用途。结果分成三种不同法则与量词：

| 结果 | 已证明的范围 | 未支付的推广 |
|---|---|---|
| RS | 假设全部有限实际协方差为 inverse-M，可推出正目标的任意有限观察强度回归系数非负及无增长四阶预算；并有真实两自旋 signed MGF 反例 | 无限临界 cubic 的普遍 inverse-M 前提 RS3 |
| FM | 正支持、自旋翻转对称 MTP2 的 inverse-M 性在四变量普遍成立，五变量已有明确反例 | 反例属于带四体项的比较律；不能当作实际两体 Ising 反例 |
| P5 | 任意非负有限耦合、自由零场、**总顶点数至多五个**的两体 Ising，其协方差逆矩阵为 M 矩阵 | 大图或无限模型中的任意五点边缘、一般六总顶点和增长观察窗口 |

三者的主文、全审及来源分别见 [RS](../work/regression-sign-and-relative-mgf-checkpoint.md)、[RS 全审](../work/review-regression-sign-and-relative-mgf.md)、[FM](../work/five-spin-mtp2-and-ising-boundary.md)、[FM 全审](../work/review-five-spin-mtp2-and-ising-boundary.md)、[P5](../work/five-vertex-pairwise-ising-inverse-m.md)、[P5 全审](../work/review-five-vertex-pairwise-ising-inverse-m.md)。

## 2. RS：把真正缺少的符号条件写成可检验接口

设 \(G\) 是有限真实自旋协方差，确定记录为 \(Z=A\sigma+N\)，其中每行 \(A\) 只有一个非负坐标，\(N\) 是与自旋独立的标准 Gaussian 噪声。线性回归只依赖协方差，因此同协方差的辅助 Gaussian 向量可用于矩阵代数。其增广 precision 为
\[
\begin{pmatrix}
G^{-1}+A^\top A&-A^\top\\
-A&I
\end{pmatrix}.
\]
若 \(G^{-1}\) 为 M 矩阵，增广矩阵及相关 Schur 补保留这一性状，给任意正目标的观察回归系数非负。辅助 Gaussian 只证明这项协方差结论，没有更换实际自旋和噪声的四阶矩。

反方向是一个有明确量词的必要性陈述：若每个有限实际系统中，每个正坐标目标、所有相应观察组及所有有限强度的回归系数都非负，令强度趋于无穷的有限维系数极限便给 \(G^{-1}\) 的非对角元非正。极限用于证明该代数必要性，没有把无限强度当成原观察实验。

FKG 给出的后验坐标单调性与该线性系数符号是不同陈述。混合实场下的后验单调不能直接推出 OLS 非负。RS3 仍须对实际临界 cubic 的每个有限协方差单独支付；本批 P5 的总顶点量词没有支付 RS3。

若 RS3 成立，对同一个正遗漏目标和同一个最终观察集合，
\[
D=P_{\mathrm{lin}(Z_I)}X_o,\qquad ED^2\le rV,
\]
实际自旋加独立噪声表示具有非负系数。全物理标记（包括重复）上的 Lebowitz 四累积量非正，Gaussian 联合四累积量为零，于是
\[
ED^4\le3(ED^2)^2\le3r^2V^2.
\]
可数观察先逼近固定最终目标的线性投影，用 \(L^2\) 投影收敛及已付统一四阶界/Fatou；不能在逼近时同时更换遗漏目标，也不能只凭 \(L^2\) 收敛传四阶矩。

RS 的后验平方组合严格沿用原 NQ 的同一 SQ、\(R=\lfloor n/16\rfloor\) 及给定 \(\delta_R\to0\) 家族。条件平方差为
\[
\frac{\|\,\text{centered square difference}\,\|_2^2}{V^2}
 \le32\sqrt3\,\ell_*r+6r^2,
\]
原 NQ 合成上界为 \(2a_R(\epsilon_R)+64\sqrt3\,\ell_*\epsilon_R+12\epsilon_R^2\)。这不构造新的 collapse 分支或额外坏子序列。

真实两自旋反例还排除了另一条过强捷径。取相关 \(g=1/2\)、\(Y=\sigma_1-\sigma_2\)，则
\[
P(Y=2)=P(Y=-2)=1/8,\quad P(Y=0)=3/4,\quad
EY^2=1,\quad EY^4=4,\quad\kappa_4(Y)=1.
\]
该实际两体铁磁协方差本身是 inverse-M，然而 signed 线性形式不满足常数一的自身方差 Gaussian MGF 上界。有限正强度的真实 noisy 线性回归仍保留正四累积量。它反驳的是该 signed MGF 断言，不反驳正遗漏目标结论、inverse-M 或固定临界 cubic 的某个未指定较大常数。

## 3. FM：一般 MTP2 的精确四／五变量边界

令 \(X,Y,Z_1,Z_2,Z_3\in\{-1,1\}\)，并写
\[
S=Z_1+Z_2+Z_3,\quad T=Z_1Z_2Z_3,\quad
P=Z_1Z_2+Z_1Z_3+Z_2Z_3.
\]
对 \(J>0\) 定义严格正的比较律
\[
p_J\propto\exp\{J[(X+Y)S+P+XT]\}.
\]
其能量自旋翻转不变。每个二坐标条件 log odds 的系数分别是 \(0\)、\(J\)、\(J(1+Z_jZ_k)\) 或 \(J(1+XZ_k)\)，均非负，故 MTP2。这里 \(XT\) 是四体项；“严格正支持”不等于所有 TP2 不等式严格。

给定 \(Z\) 时 \(X,Y\) 独立。记 \(t_k=\tanh(kJ)\)，则
\[
E(X\mid Z)=\frac{t_4}{4}(S+T),\qquad
E(Y\mid Z)=\frac{t_3+t_1}{4}S+\frac{t_3-3t_1}{4}T,
\]
而 \(t_3-3t_1=-8t_1^3/(1+3t_1^2)<0\)。在实际 \(Z\) 边缘内投影到线性坐标后，
\[
s_{XY}=\frac{t_4(t_3-3t_1)}{16}\|T-P_ZT\|_2^2<0.
\]
实际 Schur 补正定，因此 precision 的 \(XY\) 项为正。正目标 \(X\) 对 \((Y,Z)\) 的 OLS 已有负系数，加入足够小的独立 Gaussian 观察噪声后仍连续保持负号。后验单调与线性系数符号的区别由一个具体模型展示。

这不是隐藏的两体 Ising 边缘。取专门的比较参数
\[
J_\star=\tfrac12\log(4/3),\quad
t_1=1/7,\quad t_3=37/91,\quad t_4=175/337,\quad
\rho=4381/10213,
\]
可手算得到四个不同物理标记的
\[
U_4(X,Z_1,Z_2,Z_3)
=2\rho t_4(1-2\rho)
=\frac{6602050}{104305369}>0.
\]
实际零场铁磁 Ising 的四点累积量非正，且此有限坐标不等式在取边缘和有限维弱极限时保留。因此指定 \(J_\star\) 的该比较律不能是任何零场铁磁 Ising 的边缘或这类边缘的弱极限。零耦合/不连通源情形可由有限耦合连续性或独立分量处理，不需要除以可能为零的源相关。这里没有用同一个四点计算宣布所有 \(J\) 的排除结论。

旧 IM 的 Schur 机制在至多四个正支持、自旋翻转对称 MTP2 变量上普遍成立：条件于至多两个剩余自旋的奇条件均值自动线性，而条件 TP2 保证剩余二点协方差非负。FM 将此机制完整重述并接受非作者审查，与五变量例子合起来给一般 MTP2 的精确维数边界。该边界不是实际 Ising 的维数阈值，也没有优先性声明。

## 4. P5：利用真实两体 Ising 消元，支付五总顶点

P5 的额外输入是原始模型的两体非负耦合，而不仅是 MTP2。对五总顶点中的一颗自旋求和，
\[
\log 2\cosh(a s_1+b s_2+c s_3+d s_4)
=\text{constant}+\sum_{i<j}K_{ij}s_is_j+Q\,s_1s_2s_3s_4.
\]
条件二点 log odds 给 \(K_{ij}\ge0\)。写
\[
A=\cosh2(a+b),\ C=\cosh2(a-b),\
B=\cosh2(c+d),\ D=\cosh2(c-d),
\]
有精确式
\[
e^{8Q}=\frac{(A+B)(C+D)}{(A+D)(C+B)}\le1.
\]
分子减分母等于 \(-(A-C)(B-D)\)，故 \(Q\le0\)。这项符号不能从任意 MTP2 表推出。

对待测 \(X,Y\) 及三个剩余自旋 \(Z\)，边缘化另一待测点后，
\[
E(X\mid Z)=\tanh(a_1Z_1+a_2Z_2+a_3Z_3+Q_XT)
\]
中的 \(a_i\ge0,Q_X\le0\)。其三次 Walsh 系数 \(c_X(q)\) 随 \(q\) 单调增加，并且
\[
c_X(0)=-
\frac{\sinh2a_1\,\sinh2a_2\,\sinh2a_3}
{[\cosh2a_1+\cosh2(a_2+a_3)]
 [\cosh2a_1+\cosh2(a_2-a_3)]}\le0.
\]
因此两个条件均值的非线性剩余都具有非正三次系数。令 \(\tau=T-P_ZT\)，实际二变量 Schur 项为
\[
s_{XY}=E\,\mathrm{Cov}(X,Y\mid Z)+c_Xc_Y E\tau^2\ge0.
\]
第一项来自原 \(XY\) 非负直接边；对任意实条件场，二自旋条件协方差精确为 \(8\sinh(2J_{XY})/Z_2^2\)。于是 precision 的非对角项为 \(-s_{XY}/\det S\le0\)。零耦合、不连通和同一有限图的任意边缘由连续性及 M 矩阵 Schur 补保留。

五总顶点以外不能机械重复 \(Q\le0\)。六顶点星形例中，消去中心后的指定四体系数可严格为正，但叶子协方差仍有对角加秩一结构，逆矩阵的非对角元依然非正。P5 的这个例子只阻断该逐步消元证明，不是六点 inverse-M 反例。

## 5. 接入并发 LFR / QVL：采用现有较强预算

[LFR / QVL 固定版本接入](../input/regression-sign-and-ising-boundaries/own-lfr-qvl-intake/intake.md)来自实际远端 632d3f605c360a20b414d7b67dc3151c57e766d4 / 真 tree 360e87d085e0b42a38bc40d5496a8d487b38c7d8。十二次固定 GET、十二份正文与四份规范数学正文的可逆导航均已绑定；八份原冻结正文逐字提取。接入者完整读四份数学正文及各报告/审计，共1153 LF；大 JSON 只按记录的语义投影读取。接入增加零审票，root 未继承并发作者的全部深层 primary 阅读。

LFR 对实际联合自旋和独立噪声的任意 signed 线性形式 \(D=a\cdot\sigma+c\cdot N\)，证明
\[
ED^4\le6\,ED^2\,B_{\rm abs},\qquad
B_{\rm abs}=|a|^\top G|a|+\|c\|^2
=ED^2+4a_+^\top Ga_-.
\]
这里使用旧 LOM/DSS 对任意线性 \(A\) 的混合四累积量符号，再对 \(D=P-M\) 的实际混合矩估计；不假定 \(D,P,M\) 独立，不把 entrywise 协方差顺序当成 Loewner 顺序，也不声称观察后的混合场具有相同四累积量符号。

对实际遗漏预测量，\(ED^2\le rV\)。旧 FUI/SX 已对同一个实际绝对系数二次型支付
\[
B_{\rm abs}\le rV(1+t),\qquad
B_{\rm abs}\le\Theta_IrV,\quad
\Theta_I=\max\{1,H_I/c_\beta\}.
\]
直接代入 LFR 得
\[
\boxed{\quad ED^4/V^2\le6r^2\min\{1+t,\Theta_I\}.\quad} \tag{LI}
\]
这只是已有不等式的直接组合，不新增定理或审票。强度项控制的确是 \(B_{\rm abs}\)，不是未经比较的 MGF proxy。signed 的 \(r\) 是实际遗漏方差，不能换成绝对包络；固定 \(R,t\) 的源/噪声完成、可数空间行和条件和 SX 的 mixed-source 误差照常保留。旧对数因子已可删除，仍不能仅从 \(r\to0\) 得到任意增长强度或行和下的四阶 UI。

同一 SQ 的后验随机平方也保留原 collapse 假设。若 \(r_I\le\epsilon_R\to0\)、\(6\Theta_Ir_I^2\le\zeta_R\to0\)，上界为
\[
2a_R(\epsilon_R)+64\ell_*\sqrt{\zeta_R}+4\zeta_R.
\]
LFR 的较粗窗口例子不是最新最小充分范围：BW 已有任意固定 \(A>1\) 的双源槽 Gaussian 尾窗口，SX 已有指定 dyadic 远点可数扩展。RS3 若能支付，将把正遗漏源预算进一步降为 \(3r^2\)，仍有实质用途。

QVL 使用 proper 四源 \(Q\)，保持四个有序物理根、分母 \(cV^2\)、实际源 \((abxy,\varnothing)\) 与 nominal \((ab,\varnothing)\) 的区别。其有限完整根并身份给
\[
cE_Q\ell(K_*)=4\delta-3s_2+2e_1,\qquad
\frac{\delta}{c}\le E_Q\ell(K_*)\le
\mathcal B(\delta):=\min\{1,3(2\delta-\delta^2)/c\}.
\]
实际 NS 查询边接触根分量，故排除 target-separating answer 的原停止规则下，
\[
E_Q\sum_{k<T}\frac{V_w(H_k)-V_w(H_{k+1})}{V}
\le\mathcal B(\delta)\le6\delta/c.
\]
经有限源/有限 horizon、自由外盒、固定实尺度完整源、最后 horizon 的既定顺序，只把查询上界传到无限临界态。未传递无限完整根并精确恒等式，完整根并的下界也不是实际查询损失下界。

QVL 的 fresh-field 耦合控制新抽自由自旋的 \(W_2\) 距离和有界 record test 的因子化误差；它不是 current 条件自旋恢复，也没有把 parity 响应变成实测奇响应或付出 capacity 到 loss 的反向界。原非 Gaussian 正幅度仍未获得。

另作当前接口校准：冻结 intake §5 的 \(\lambda(1+R)\) 是旧 RM 阶段的费用，不代表当前最强结果。随后已发表的 [LG](continuation-logarithmic-cost-and-spatial-ui-2026-10-09.md) 已将原 \(w/(1+C)\) 高 core 费用改善到 \(\lambda\ell_R\) 级。该历史范围在本报告说明，冻结 intake 原串不改。

## 6. 缺陷约定、来源与采用角色

| 接口 | 缺陷约定 | 比较要求 |
|---|---|---|
| RM / LG | \(\delta_{\rm RM}=3-c=-\kappa_4/V^2\) | 与下行比较须显式乘二 |
| PCC / NC / NQ / FUI / BW / SX / QVL 等 | \(\delta=(3-c)/2=-\kappa_4/(2V^2)\) | 保留原 SQ、实际同法则和同一给定 collapse 家族 |

RS 作者为 new_unit_intake、完整非作者审者为 foundation_audit；FM 作者为 root、完整非作者审者为 transport_review；P5 作者为 foundation_audit、完整非作者审者为 new_unit_intake。三份完整审稿各覆盖全部正文和请求，均 PASS、必改数学项零；独立旧源准备先于各自候选访问。祖先参与角色按包内账本披露，未把同名并发 agent 自动认作本线程 agent，未新增祖先票。

root 已完整接入 RS 主审208 LF、FM 主审273 LF、P5 主审285 LF，合计766 LF；LFR/QVL intake110 LF，总计876 LF。旧 IM 主文116 LF及准备27 LF另计，FM 来源链里的351 LF不与上述重复累计。FM primary 实际选读为 AOS1478 的56解析行和 ADC v4 有限 current / switching / \(U_4\) 的61解析行；没有声称完整论文或 PDF 视觉阅读。八份外部阅读缓存的[来源链接与精确身份](../input/regression-sign-and-ising-boundaries/external-primary-source-index.json)单列，原native freeze不改；所有具体字节、LF/CR、SHA256、blob 和 native freeze 见[来源审计](../input/regression-sign-and-ising-boundaries-source-audit.md)及[清单](../input/regression-sign-and-ising-boundaries-source-manifest.json)。

旧 IM 24件作为作者来源完整保留，没有给整篇 IM 新增独立审查。FM/P5 各自重述并完整审查所用小维 Schur 论证，不借此回填 IM 的全篇审查状态。精确有理数来自本批解析推导，本批 RS/FM/P5/IM/接入均零数学程序；后续 PP 的独立探索另有一次实际精确程序，将在后续批次单列，不能把“本批零”写成整个研究零。

## 7. 并发与提交合同

准备快照为 5347718fe0223d4e4d957537feedf033aec95495，真实 commit.tree 为 9d40c95e61331d256243e56be24ac6e8e060ea99，实际读取时间 2026-10-09 08:38:43 UTC，10614 leaves。相对上一 AR 成功提交 9f7235e8a95a757cba67f6eb201b43ddcd9e910a，共41处叶变化、37新增、零删除；其中同 unit 15处、另一 unit 26处。只读观察到同 unit 的新 source-tail / endpoint-query 第117批（以实际报告标题为准）；此处没有把未完整读审的新正文冒称已采用。

三个导航以该真实远端正文为基底纯插入。修改前本地导航仍逐字匹配上一 AR 已发布并完整回读的对象，避免覆盖未发布本地工作。每个未声明路径的 mode/type/blob 必须保持不变。后台完全停止与不存在未发布并发改动仍未确认；当前可见同 unit 发布足以要求持续执行这一合同。

本批归档[上一 AR 实际回执](../input/regression-sign-and-ising-boundaries/averaged-current-iic-publication-receipt.json)：两次实际 CAS，第一次 UNKNOWN、原因未定，第二次明确成功；113件固定提交正文全量回读一致。不能把首次 UNKNOWN 写成成功或已证明的 lease 失败。

本报告写作时尚未宣称本批发布成功。发布将刷新实际真 parent、按 expected SHA 非 force CAS，只在全部固定提交正文实际回读一致后生成本批真实回执。作者冻结后未改稿；FM 作者冻结前的 TeX 显示修复、metadata marker 修复和本次三次缺失路径读取均按实际非数学事故记账，不影响冻结原串。

## 8. 接续选路

已完成的有限结果继续服务于 RS3 的真实有限／无限接口，不能将一般 MTP2 反例、有限模型计数或一类可解图代替普遍 cubic 证明。并行 IIC 路线从 AR 的原法则一点恒等式推进至根质量与交叠预算；后继稿只有在完整非作者审查和 root 全文接入后另批采用。

原场的固定纯幂归一化、全部实网格唯一性、非 Gaussian 正幅度及完整特殊共形 Ward 支付仍未完成。所有 unit 地位平等；后续选择依实际假设、证明和原始来源，不依 unit 编号或先发表顺序。
