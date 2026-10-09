# B30 前沿补充：四个 unit 的完整报告读取

2026-10-09 UTC。读取者 root，unit 仍为 Ising 3.3.4。固定远端 1339be86bcfcfd7ab66ad27e6317414d9e514379，完整树 3d57c5cce70ae0e0de7e7df6e103ce5e9017a7d1。这里只读其他 unit。四份原始返回正文均与该树的 blob、实际字节数、LF/CR 和 SHA256 匹配；随后分别完整读取，未发生截断。合计 85,143 B、1,591 LF、0 CR。

这是报告级前沿，不是四个 unit 新数学主稿及其独审的额外审计。没有打开四报告所链接的新 proof/review/primary；不把报告中的 PASS 当作 root 重新完成的证明核验。它们可改变研究缺项地图，不作为 BAC 新证明未经展开的前提。所有 unit 地位平等，以下按假设、原对象与实际剩余义务记录。

## 1. Ising 3.3.10：实际完整无迹坐标 OS 与 Ward 接口

完整读 output/batch-07.md，370 LF。报告称 DO、RF、WF、GS 四主稿各经完整非作者审查；本次只读取报告。

同一实际候选 \(Q^0\) 的对角 sector 已支付，不能再写成“全部 diagonal OS 尚缺”。DO 对中心距离二对给实际普通协方差矩阵乘子 \(F_R(0)=\kappa_RP\)、二次模及 \(\kappa_R>0\)，结合既有非对角 sector，得任意逐点无迹、signed/complex、实际全部自旋端点严格在同一坐标 site/bond 半空间的 profile 的 OS Dirichlet 界。raw 平滑体源平方预算仍为 \(O(a^{-1})\)，不是 \(O(1)\)。普通正接触在严格分离后恰消失，不能认证非零连续应力或 \(Z_T\)。没有 scalar trace 或任意法向 OS 扩展。Eg 规范轴谱的有限逆三次矩是该对象更强普通二次模的结果，不是所有 OS 的必要条件。

无迹相位桥在同一坐标面且有正物理间隙分离 stress/probe/collar 下误差 \(O(a^{1-\Delta})\)，不需 (M)。一般包围 probe 的 SCT shell 通常不在这个几何域，不能自动拼接。

RF 在原奇子格经 Hall 匹配构造紧支、保体积微分同胚的有限置换，对全部实 mesh 几何误差 \(O(a)\)，并付粗糙匹配源误差。它给原两色正 RN 密度的精确奇边缘 \(\Pi R_{\rm full}=R_{\rm odd}\)，改变律中使用真实新后验均值，不能使用原邻接 predictor。尚未消失的是实际有限响应的 RN 主项。等权格点双射的一致逼近迫使体积保持，故该机制不能直接实现 Jacobian 非一的压缩型 SCT；并不排除其他实现方法。逐时匹配也不提供可微置换流。

WF 的原态有限流公式保留 Gaussian 接触导数和端点项。在完整 fixed-degree Ward 对所有固定测试元组消失的前提下，Baire 论证自动给紧源族一致；不再额外欠这一统一性假设。SCT 仍先固定 cutoff \(R\) 取 mesh 极限，再用 signed shell 界令 \(R\to\infty\)，最后对固定 scalar-source 形式用 Baire。完整 Ward 消失、同一有限非零 \(Z_T\)、signed shell 均未证明；(M) 仍是求和到特征函数等步骤的原物理前提。

GS 报告原实际几何得分及有界 \(Z_a\) 的完整 Ward 候选二阶矩 \(\asymp a^{-5}\)，二次或 onsite 修正不能消去其指定混合 Gaussian chaos。该指定噪声投影的原 characteristic 配对却 \(O(a^{5-3\Delta})\to0\)，不需 (M)。这是联合耦合中的分析投影，不是 \(\phi\)-only 物理 counterterm；其余弱 Ward 响应仍待估计。大 Fisher/普通二阶矩不能推出有限时间 TV/KL 或质量隙。

## 2. Ising 3.3.6：同一实际删域保留量、完整 posterior 与代价边界

完整读 output/batch-13.md，253 LF。SD、PS、CB、CQ、TP 五稿的完整审查状态仅按报告记载，本次未读底稿。

SD 在原 critical NN free 模型、同一个六方向 folded-vacuum-current 域 \(S_n\) 上给
\[
E^\varnothing K_n(a,b)=G(a,b)P^{ab}[a,b\in S_n].
\]
对 \(1\le r\le n/4\)，susceptibility 与 bubble 相对期望损失至多 \(Cr/n\)；原完整 Gaussian 源方差损失至多 \(C(R/n)V_R\)，\(n\ge8R\)。该同域 bubble 以高概率保留固定比例，各内层尺度联合无需额外对数损失。没有按剩余源质量/方差重新归一化，也没有把辅助有限域 posterior 等同原完整实验。现在确切缺口是同域 sharpness 边界响应相对于 retained bubble 的付款 SD33/34；不能再以“内部 bubble 可能大部分消失”概括这个具体域的未解处。

PS 在真实 allocation Gaussian 或指定 physical quotient 通道给完整全次数 normalized even posterior 的显式 determinant/operator 上界，保留 marked 源因子。它区分
\(M=D_uG^{\circ2}D_u\) 与 \(K_0=D_uGD_u\)，新增代价
\(\Xi=\operatorname{Tr}K_0^2=\sum u_i^2u_j^2G_{ij}^2\)。
报告给非零有限 profile 的 \(\delta\ge A/(40000\sqrt\Xi)\)，以及固定源 critical、countable finite-cost completion。只控 \(M\) 不支付 \(\Xi\)，不能从 variance 上界直接微分出 source Hessian 界。

CB 对原完整 critical Gaussian 源、所有实 \(R\)、任意位置及重复观察的 profile，证明
\[
A_R\le (C_*/R)\sqrt{\Xi_R}.
\]
因此正 \(A\) 迫使 \(\Xi\gtrsim R^2\)；优化上述特定 PS24 数值证书也仅得 \(O(R^{-1})\)。这是对该 certificate 的上界，不是实际亏损上界，也没有穷尽 PS23 更完整的 \(\rho\)/时间优化。完整 posterior 的 source-sensitive 付款仍缺。

CQ 已把 \((G\circ G)^{-1}\) 的非正 off-diagonal 与非负精度源荷推进到任意异质有限 cactus，并保留窗外源及 Schur 继承；四种相关优化同值，不能再靠抬高共享顶点 obstacle 改进其能量。统一 many-cycle cactus 亏损预算仍缺；旧常数32仅在每连通分量至多一环 UC 类使用。

TP 对每个删去分量至多两个 retained terminals 的实际有限消元，给正有效线性源和生成的 centered energy 插入。共同输出中 \(m_Y-1=\alpha(m_{*,Y}-1)+\mathcal E_Y\)、\(d_Y=\alpha d_{*,Y}\)，原 \(C\) 不改。必须支付 energy 方差及交叉项，不能直接 transfer deficit 或 reciprocal-density posterior 次序；三及以上 terminals、普通 full cubic exterior 不在范围。单个三点路径展示能量项可精确抵消有效 even source。猜测 \(\nu_1\le0\) 未证，探索数值不作证明。

## 3. Ising 3.3.8：全实标量极限、原小场窗口与其严格边界

完整读 output/batch-06.md，482 LF。PL、IG、RT、MD、FW 的证明与来源只按报告范围记录。

PL 对原裸 Gaussian 磁源的中心平均“对数压力”除以椭球体积，证明精确 Loewner 形状单调性，可用于不交换的形状矩阵；中心平均不是随机中心混合后的对数 MGF。\(1<p<2\) 的完整 Mellin 积分付掉零点分数阶矩尾，结合原有限程/DLR 热力学极限，得到 \(\lambda_{\min}(Q)\to\infty\) 的全实、任意长宽比标量极限，显式为均匀场压力的 Mellin 积分，允许 \(+\infty\)。它不是归一化场法则、全部矩或固定振幅的全序列极限。

其所有 \(L,u\) 的原模型逐点压力夹界可在事后取 \(u=u(L)\)。但从小磁场压力上界推出 \(\Gamma_L\lesssim L^{3/r}\) 仍需该未证物理输入，且没有匹配下界或固定振幅。不能把固定裸场极限交换为 critical normalized 窗口。

FW 给实际非负场的删边压力损失，由原完整场磁化乘积控制；不对混号条件边界滥用 GHS。它已付 \(\chi_{\rm eff}(u(L))=M(u(L))/u(L)=o(L)\) 的相对联合热力学窗口，包括无指数假设的 \(u=L^{-\alpha},0<\alpha<1\)。但 normalized critical \(u=\theta/\Gamma_L\) 满足 \(\chi_{\rm eff}\gtrsim\chi_L\gtrsim L^{4/3}\)，该充分窗口不覆盖它。若自由小块的 \(\chi_r/\chi_L\to0\)，原 normalized 窗口下小块独立乘积压力比例确实趋零；例如 \(r\le L^{2/3-\varepsilon}\)。这是原模型具体近似的真实失败，不是非 Gaussian 证书。

IG 给真实间距二网格上、任意 signed 有限源的严格非线性预测增益 \(c_\beta\sum_{x\in(2\mathbb Z+1)^3}a_x^2\)，基于真实六邻域三次 Walsh 系数和条件正交。宏观 Gaussian 源下这个已证下界为 \(cL^3/\Gamma_L^2\asymp1/\chi_L\to0\)；没有证明完整非线性 excess 趋零，也没有增长网格统一版本。

RT 的原 NN 传递正谱给任意阶距离差分的完整单调层级和定量增益，横向 Gaussian 同宽平滑常数一致；各向同性放大还改变横向谱测度，不能漏掉该导数。其 log-periodic 比较法则是 RP、有限能量、聚类的二值自旋法则，但近邻相关可严格排除于原 Ising，未保留原 DLR/current 全结构。它限制某组正性工具的充分性，不反驳原题，也不扩大本 unit HS 校准的范围。

MD 保留原 Lee–Yang 六阶/四阶比的严格磁弹性贡献，并得有限磁强与零场四标记响应的带符号可相加差预算。固定正亏损下界必须在整区间成立，正子列不够；有界是 signed 积分余项，不是绝对总漂移。没有从中得到唯一性或原临界矛盾。

## 4. Ising 3.3.9：固定正平台补丁、通道余域质量与单环交叠

完整读 output/batch-07.md，486 LF。FT、FS、CM、CY 及新采用 Defect 四阶耦合次序均只按报告读域记载；本次没有新增读取该 Defect proof/review 或 Simon 原文。

FT 在耦合/非负源同时增加的真实自由模型上，保留原未归一化 \(-U_4\) 次序及 GKS 四阶矩次序，得共同二阶变化预算。分别归一化时必须保留 \(q=v/V\)：
\[
q^2K_-\le K_+\le q^2K_-+3(1-q^2),\qquad
|K_+-K_-|\le6(1-q).
\]
由真实有限自由盒方差损失得到 \(O(N/R)\) 四阶误差、温度窗口 \(O(\sqrt{s_N})\)；不是任意 coupling/删FK色/混号条件边界的统一改进。规范 \(K\) 本身不随加边单调，报告有实际三点校准。

任何固定宏观自由补丁，只要内部碰到原固定正源的正平台，就在所有足够大实 \(N\) 保留常数 \(q_{f,L}>0\) 的方差比。因此该补丁自身的统一四阶亏损、规范首零点或真实磁响应压低，可乘法传到原完整源；无需先克服一个加性边界误差，深度也不必和未知零点界联调。增长补丁自身的正证书仍未证明；固定有限图严格非 Gaussian 不足。

FS 的局部正磁谱使真正连接独立块的单桥和单中心结构具有精确零点/实磁压/四阶正增量；内部子图可含环。原 cubic 单接点度至多六，其两个明确二阶证书相对原 \(V_N^2\) 至多 \(O(N^{-2})\)。这只界住指定 certificate，不能上界实际 \(K_N\)，也不排除多端点集体贡献。不能把连接独立块的桥公式逐条加到原本连通的图。

CM 在原 sourced-plus-vacuum 标记簇 law 下，已付真实两端存活可用通道子集的质量、指定尺度 packing、原图容量和两端源势的一二矩，且保留原全实尺度/有限外图量词。这些不能再概括为“通道数量与空间分散尚缺”。真正余图中重新抽自由 FK 后，还缺不同簇质量比例 \(\epsilon\) 与质量加权平行重复代价 \(\mathcal D\)。同一联合实验的直接合并分数为 \((\chi_N^2/N^3)\epsilon/\mathcal D\) 量级；原图势或容量不能换成删域不同簇质量。六点 induced-cubic 例仅是确定删域/变源诊断，不是增长原 \(Q\) 下典型反例。

CY 给任意含环核心的精确叶消去、附树源投影及正原始余项递推，纯异质简单环 \(I\le5\delta\)，任意附树且每个正耦合连通分量至多一环时 \(I\le9\delta\)，无组件数/环长/边强度因子。共享真空余项于是 \(\le8\delta\)。多环固定核心有依赖 \(\rho_\Gamma^{-3}\) 的常数；增长 cubic 核心不获统一界。不能再把“全部单环和附树反向比较”列为未解决，也不能逐环叠常数当作三维付款。

## 5. 对本 unit 接续的影响

四条前沿分别关闭了特定 OS 对角分量、具体实际删域的内部质量、一个联合小场窗口、固定补丁的方差比以及单环交叠等已明确定域的缺口。原固定归一化和全场联合命题仍全部报告为未解决；没有任何报告授权本 unit 改写其他 unit，亦没有凭报告给 BAC/HSA 的原历史弱源 occupation 付款。

后继研究应保留这些已付接口，不反复把同一部分列作缺项。若未来实际引入其中某个数学定理作为新证明前提，需定点核读其正文、独审与所用参数域并另立采用记录。本次零数学程序、零旧 checker 执行；下载、原字节匹配与来源 hash 只作材料完整性核验。
