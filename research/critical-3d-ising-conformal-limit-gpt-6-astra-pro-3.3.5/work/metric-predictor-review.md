# MX 独审：增长实倾斜、真实颜色核与第二层接触

2026-10-08，第十六批。非作者审查者：root。被审作者：metric_predictor。

**结论：PASS，限于下列明确对象和量词。** 本次全文重构 MX1–MX43，
未发现需要修改的数学错误。审查没有参与 MX 的推导或作者校准程序，
没有执行或复跑该程序；本次独立工作是证明审查和来源核对。
作者稿与来源记录保持原冻结字节，作者头部“待独审”是当时的历史状态；
最终判定由本文件给出，不反向修改该历史状态。

| 对象 | bytes | LF 行数 | Git blob |
| --- | ---: | ---: | --- |
| [metric-predictor-response.md](metric-predictor-response.md) | 26088 | 605 | 84ebed7ba02a307205b3fb12d39a91d4fc56560d |
| [metric-predictor-source.json](../input/metric-predictor-source.json) | 11916 | 225 | dc7cbc35ef90adc992b147f92e9835a2dfc67d50 |

来源身份、读取范围和本审稿身份绑定在
[独审来源记录](../input/metric-predictor-review-source.json)。
这些新稿是本批工作树对象，不把它们冒称为基线 ref 中已有文件。

## 1. 本次重新读取和采用的输入

完整读取 MX 作者主稿、来源记录、新校准程序 326 LF 和结果 110 LF。
重新全文读取上一批 MT 主稿 548 LF 与完整独审 471 LF，
独立重构其中实际 signed 多体 DLR 核比较、加权均值/方差及真实条件场。
RR 只重新读取 469–594 行，采用完整 RR42–51；
SS 只重新读取 1–180 行，采用 SS2 的完整陈述作为 MX38 的条件输入。
SS 的 HQ/DR/EL 祖先证明链本批没有重新审查。
原临界 plus 磁化趋零和唯一性沿 MT 已审核的 ADCS 输入采用，
没有把本次对 MT 的重构称为重新证明 ADCS 的随机流核心定理。

本次自行打开 Fortuin–Kasteleyn–Ginibre 原文
[*Correlation Inequalities on Some Partially Ordered Sets*](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf)，
Commun. Math. Phys. 22 (1971), 89–103，doi:10.1007/BF01651330。
实际显示并读取解析文本 0–375 行，包括 Proposition 1 的完整证明和 (3.9) 的 elementary-square 判据。
采用的公开结论仅为有限 Boolean 格的 log-supermodularity 蕴含正关联。
无限原边缘、具体曲率和倾斜强度由 MX 自己处理；没有逐页视觉或全文 PDF 字节认证。

所有旧仓库对象核对到本批固定 ref
7404060d9785cf63ea89bda20f6b87b621e46131，完整 tree
d06d87cc0e6ef25fa82b10ec5494388c10f259ff。
根 AGENTS 的实际远程版本为 997 bytes / blob a25aef365903faa0f4faed1f8b6255385620b25d；
本地副本多一个末尾 LF，不影响条款，本批未改根文件。

## 2. MX7–MX12：对有限 N 的真实 law 先求导

固定任意实 N，原 F、M、I 均为一致范数绝对可和源，故
\(\mu e^{tM+\lambda I}\) 在每个有限实参数处严格正且有限。
不需要 N 一致的压强上界即可微分。
给定全部奇记录后，指数中的 \(tM\) 和 \(-\lambda M\) 是常数；
实际偶点场为 \(\beta H_x+\lambda B_x\)。因此
\[
 \partial_\lambda\Delta_1(t,\lambda)
 =\nu^{t,\lambda}J_1(\lambda),\qquad
 J_1(\lambda)=\sum_xB_x[\tanh(\beta H_x+\lambda B_x)-\tanh(\beta H_x)].
 \tag{MXR1}
\]
实轴上 \(\tanh''\) 有界，且 \(\sum_x|B_x|^3\le C_hN^{-3/2}\)，
所以 \(\|J_1(\lambda)-\lambda V_1\|_\infty\le C_h\lambda^2N^{-3/2}\)
对全部实参数成立。这是本次改进的关键：在实际导数中只需 V 的均值。

源 \(\lambda F+(t-\lambda)M\) 给原规格的局部势强度
\(\delta_{\rm loc}\le C_h(|t|+|\lambda|)N^{-3/2}\)。
MT 的盒比较已经计入所有跨盒多体势；其常数不依赖未知全局归一化。
V 的带权局部展开和偶子格密度给
\[
 |\nu^{t,\lambda}V_1-\chi_1|
 \le C_h[N^{-1}+m_c(R-1)+R^3(|t|+|\lambda|)N^{-3/2}].
 \tag{MXR2}
\]
从 0 到 \(\lambda\) 沿真实导数积分，得到 MX10；
负参数改用有向积分，绝对余项分别为二次和三次，符号处理无误。
这不把 MT 中的 L1 方差误差强行乘上一个可能巨大的指数。

若 \(\rho_N=T_NN^{-3/2}\to0\)，
\(R_N=\lfloor\min(N^{1/4},\rho_N^{-1/6})\rfloor\) 最终趋于无穷，
且 \(R_N^3\rho_N\le\rho_N^{1/2}\to0\)。
故除以 \(\lambda^2\) 后的全部误差一致趋零，证明 MX12。
在 \(\lambda=0\) 处，原条件均值精确为零；
连续延拓值分别为 \(\nu^{t,0}V_1/2\) 和 \(\nu^{t,0}V_1\)。
这个量词包含全部实尺度 N，没有选取便利子序列。

通过的是相对压强和相对条件均值，不能改写为增长窗口的绝对误差、
增长参数 CLT、或整个 F 的二阶导数收敛。

## 3. MX13–MX20：真实诱导边缘仍可吸引，但源不单调

对同一完整星中的两个坐标，\(\log\cosh(\beta H)\) 的离散二阶差是
\(\operatorname{sech}^2\) 在 \([-\beta,\beta]^2\) 上的积分；
其它四点固定后，总场绝对值至多 \(6\beta\)，故下界
\(4\beta^2\operatorname{sech}^2(6\beta)\) 正确。
扰动 \(t\tanh(\beta H)C\) 的四项差绝对值至多
\(4|t|\sum|c|\)。MX15 因而保证每个受扰完整星严格超模。

混合边缘 MX16 也没有漏掉原条件积分的归一化：
\[
 \log\cosh(\beta H+\lambda B)+(t-\lambda)\tanh(\beta H)B.
 \tag{MXR3}
\]
当 \(T_N\rho_N^{\rm edge}<\beta\) 时，第一项的每个自旋系数保持正，
其双积分宽度至少为 \(2(\beta-T_N\rho_N^{\rm edge})\)，
总场至多 \(6\beta+6T_N\rho_N^{\rm edge}\)。
第二项四项差至多 \(48T_N\rho_N^{\rm edge}\)，与 MX16 一致。
这里 \(\rho_N^{\rm edge}=\sup|b_{N,e}|\)，不要和上一节的增长窗口误差混淆。

无限正关联的限序也成立：先截断源到有限个完整内星，
再取原自由盒极限。边界不完整星没有源，基础凸势仍满足非负 squares。
最后以固定 N 的一致范数源尾恢复完整倾斜。
这证明特定实际原边缘的 FKG，未对任意非极端 Gibbs 混合态作无依据推断。

MX17 的六次乘积形式来自四元集与二元补集配对：
补集系数和变号，公共乘子 \(\gamma_\beta<0\) 不能单独删去。
新吸引性由完整局部曲率给出，不要求各 Walsh 系数非负。
非平凡偶源不可能同时为坐标单调函数：全 minus 和全 plus 的值相等，
单调性会把所有中间配置夹成同一值。
所以此处没有直接的 FKG 压强推论，也未证明多体 family 的 GHS 或 DSS。

对一个奇点 y，六个实际 log-cosh 星因子的 half-difference 相加得到 \(L_y\)，
源的 half-difference 得到 \(A_{N,y}\)。MX18–20 的系数与符号均正确。
每项基础 half-difference 至多 \(\beta\)，故 \(|L_y|\le6\beta\)。
它依赖 y 周围的 18 个距离二奇点，绝不是下一次又用原最近邻单点场。

## 4. MX21–MX32：正确的第二层独立核和严格正幅度

模七颜色的六个星邻居分别有增量 \(\pm1,\pm2,\pm3\)，两两不同。
固定一个颜色并保留其它全部奇点后，每个实际边缘因子至多含一个未保留自旋，
所以任意有限颜色集合的条件核为积 law。
核只依赖保留记录，条件期望塔由此确定无限颜色积核，无须另加无限条件唯一性假设。

M 的零和修正源逐星分解后为
\(M^0=M_{\rm const}+\sum_{y\in\mathcal C_r}A_y\sigma_y\)。
系数和场都对保留记录可测，替换 \(\sigma_y\) 为 \(\tanh L_y\)
即得真实 \(M_1\)。它仍是固定有限范围势的绝对可和和；
每点参与势的数量有固定上界，局部强度保持 \(O_h(N^{-3/2})\)。
因此 MX28 的第二层混合倾斜可直接在完整原 Ising 上使用 MT，
不需要把诱导多体模型当作最近邻 pair 模型。

颜色集的密度为 \(1/14\)：映射
\(y\mapsto(\sum y_i\bmod2,\ y_1+2y_2+3y_3\bmod7)\)
从 \(\mathbb Z^3\) 到 \(\mathbb Z_2\times\mathbb Z_7\) 满射，
沿 \(e_1\) 的平移已遍历全部十四个值。Schwartz 余类 Riemann 和适用于实 N。

第二层幅度非零的检验没有使用 Ising 相关的未知大尺度下界。
点 y 与 \(y+2\varepsilon e_i\) 只有一个公共偶中心，
原 RR50 的相应二次系数为 \(2\alpha_\beta u_i\)。
对 y 作 half-difference 后，这是 \(a_u\) 的线性 Walsh 系数，
四次项只生成三次项而不能取消它。六个轴向系数平方和为
\[
 \sum_{i,\varepsilon}(2\alpha_\beta u_i)^2=8\alpha_\beta^2|u|^2.
 \tag{MXR4}
\]
其它非零线性系数只会增加均匀 L2 值；不需要枚举它们来证明下界。

原最近邻单点有限能量给所有条件概率至少
\(p_*=(1+e^{12\beta})^{-1}\)。逐点条件化后，每个 18 点符号模式概率至少
\(p_*^{18}\)，故其相对均匀 law 密度至少 \((2p_*)^{18}\)。
再用 \(\operatorname{sech}^2L_y\ge\operatorname{sech}^2(6\beta)\)，
MXR4 与密度 \(1/14\) 恰给
\[
 \chi_2\ge\frac47\alpha_\beta^2\operatorname{sech}^2(6\beta)
 (2p_*)^{18}|u|^2\|h\|_2^2>0.
 \tag{MXR5}
\]
因子 8、18 和 1/14 均核对无误，整个论证无需数值 \(\beta_c\)。

在第二层真实 law 中，场为 \(L_y+\lambda A_y\)。
同一实轴 Taylor、原弱局部比较及新的密度给 MX29–31。
这里局部函数半径为二，磁化误差必须是 \(m_c(R-2)\)；主稿已正确保留。
MX32 是所有实参数的同参数 log 差预算，仅证明有界性等价。

## 5. MX33–MX38：两层顺序、方差与固定参数 law

第一层积分可使用任何奇记录可测且局部强度受控的背景。
取背景 \(tM_1+\lambda_2I_2\)，先积分 \(\lambda_1I_1\)；
之后才对没有第一层创新倾斜的第二层 law 应用 MX31。
这给联合压强差 MX33–34，不需要两层核同时独立。
恢复 F 时唯一附加项为 \(M-M^0\)，一致范数代价
\(C_h|s|N^{-1/2}\)。固定参数得 MX35；在 \(1\le|s_N|\le T_N\) 时
除以 \(s_N^2\) 仍趋零。主稿没有把这一粗线性转移误差说成对趋零 s 的相对二次界。

原态正交分解给 \(\operatorname{Var}M^0=\mu V_2+\operatorname{Var}M_1\)。
即使 M 的方差未知或发散，L2 三角不等式仍允许
\(\sqrt{\operatorname{Var}M}\ge\sqrt{\operatorname{Var}M^0}-\|M-M^0\|_2\)。
因此 MX37 的 \(\liminf\operatorname{Var}F\ge\chi_1+\chi_2\) 不依赖 SS2。
只有 MX38 的精确剩余方差极限采用 SS2，使用范围清楚。
两层严格正接触既未令最后剩余方差为零，也未消去热浴慢谱原子。

在固定真实三参数倾斜中，创新向量的 mgf 是两个联合压强差的差，
将参数从 \((\lambda_1,\lambda_2)\) 平移到 \((\lambda_1+s_1,\lambda_2+s_2)\)。
MX33 给独立 Gaussian 的 mgf；稍大固定窗口给绝对指数 UI 和全部固定阶混合矩。
这项固定窗口推论正确，没有从增长相对误差免费推导增长 CLT。

## 6. MX39–MX43：保持未知尺度的 Fisher 比较

对任意记录可测 \(A\in L^2(\nu)\)，精确塔公式为
\(\operatorname{Cov}(A,I)=\operatorname{Cov}(A,J)\)，
其中 \(J=\nu(I\mid\mathcal R)\)。Cauchy 后再用 \(2xy\le x^2+y^2\)
给 MX41 的两侧相对二次型界，常数不依赖 A 的方差规模。
保留记录的参数 score 确为 \(J-\nu J\)，故其信息为 \(\operatorname{Var}J\)。
只优化 A 时，平方相关系数由 A=J 取到；主稿未将其误称为对任意 \(g(I)\) 的最大相关。

固定参数下，第一层 MT 与第二层原加权 DLR 方差界给
\(\operatorname{Var}J\to0\)、\(\operatorname{Var}I\to\chi_j>0\)。
第二层这里使用 MX28，而不是先加入第一层参数后仍假称有精确颜色积核。
取 A=M、物理参数 \(t=\lambda\)，MX41 给
\[
 \frac{\operatorname{Var}_{\nu^{t,t}}F}
 {\operatorname{Var}_{\nu^{t,t}}M+\chi_1}\longrightarrow1.
 \tag{MXR6}
\]
分母最终至少为 \(\chi_1/2\)，所以替换创新方差的绝对小误差也是相对小误差。
这并不令 \(\operatorname{Cov}(M,J)\) 绝对趋零；未知大方差仍可以放大它。

## 7. 校准的实际范围和最终边界

本次只读作者程序及结果，没有新增研究程序执行。
其整数/Fraction 阶段校准实际自由 \(4\times2\times2\) 图全部 65536 配置，
有限边界使用真实 star 度数并另作实际均值中心化。
完整六星的 \(2^{18}\) 外记录 Walsh 变换只认证有限多项式身份，
没有把均匀 law 当作原 Gibbs law。
两个无迹基方向合计 524288 个系数身份、12 个轴向系数与两个 L2 下界。
涉及 log、exp、双曲函数与真实倾斜的阶段为浮点校准，最大绝对误差
\(5.684341886080802\times10^{-14}\)；不是区间认证。
作者已执行一次 PASS，本审查不另计为第二次或独立计算。

| 结论 | 独审结果及限制 |
| --- | --- |
| MX7–12 | PASS；全部实 N，任何 \(T_N=o(N^{3/2})\) 的相对接触压强，背景压强未知 |
| MX13–20 | PASS；真实奇边缘的局部吸引性和正确多体场，不给 signed 源的压强界 |
| MX21–32 | PASS；一个真实颜色层的严格正接触及同类增长窗口，未控制深度累计成本 |
| MX33–38 | PASS；顺序联合压强、无 SS2 的方差 liminf、仅条件使用 SS2 的精确剩余极限 |
| MX39–43 | PASS；任意记录 L2 量的相对 Fisher/方差预算，不是绝对交叉误差或增长 CLT |

原剩余 \(M_1\) 的两个符号压强上界仍 OPEN。
磁化非高斯正幅度、重整化应力、Ward 恒等式、去接触后的长程控制、
唯一全标度极限和完整 Möbius 协变均没有由本批结果完成。
