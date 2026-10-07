# 第八批集成审查：规范、对象、量词与来源采用深度

日期：2026-10-07。审查者：packet-transfer 分支，非本次 README／ENTRY／status／检查说明与研究日志的编写者。

本记录是**有界的集成审查**，核对入口转录与已通过的主稿／独立复核是否一致；不是第八批所有证明及历史依赖的又一次完整数学重审。尤其 even-port-transfer 与 late-boundary-refresh 由本审查分支撰写，其数学独立审查由 root 完成，本记录不把作者自查重新标记为独立证明认证。

已读范围：README 第八批入口、ENTRY 新接续段、output/status.md 头部和 §§15–19、check/README.md 第八批、research-log.md 第八批，以及完整 batch-8-sources.json 的结构与采用说明。对照各新主稿的接口和独立审查，包括 HQ、三种键源、删除时钟、完整 Gaussian 源、两近端传递、固定目标 IIC、late HQ 和边界刷新。没有浏览新的同行版本、重跑旧枚举或新增模拟。

**最终结论：本次集成审查通过。** 核心数学转录及采用边界一致；已报告的两处导航量词／规范措辞及一处标量条件澄清均由 root 修订，并已逐项读回，见 §8。未发现尚待修复的集成错误；本结论限于上述入口与证明接口的核对，不扩大为历史依赖的重新认证。batch-8-manifest.json 尚待 root 最终生成，属于预期链接，不作为当前缺失错误。

## 1. HQ 的唯一系数与三种键源

status §15 与 HQ 主稿、完整重构和专项审查一致：

- \(\kappa\) 是固定实际状态的**协方差**零动量常数，满足 \(\kappa\ge\operatorname{sech}^4(6\beta_c)>0\)。没有把它称为完整场律的唯一参数，也没有由白协方差断言 Gaussian 场律。
- \(\|F_Q-\kappa\Pi\|\le Cw\) 的余项不声称 PSD。严格分离反射中接触项为零；正普通接触不提供分离 mixed response 下界。
- 轴向二阶补充不被扩大为所有方向共同的 Hessian 展开；横向先无限的极限不改为横向／法向同步尺度。
- 循环二阶差分源的非零 Dirichlet 首项说明现有预算为 \(O(N)\)，不是实际 OS 范数平方必定增长。独立自旋加 Hessian GFF 比较只排除以该二阶结构强迫响应的推论，不被当作实际 Ising 反例。

status §16 的表格正确区分三种源位置。对所有充分大**实** \(N\)，固定紧支撑光滑测试的 \(N^{-3/2}\) 归一化协方差误差为
\[
 \mathrm{sym}:O(N^{-2}),\qquad
 \mathrm{mid}:O(N^{-2}),\qquad
 \mathrm{out}:O(N^{-1}).
\]
同表中的 \(O(N),O(N),O(N^2)\) 则是正物理间隙下**未归一化 OS 范数平方**的上界。主稿 B16、B23 及 review 的实尺度增补支持这些量词；没有把上界等同于实际渐近阶。README 的一处“范数”漏写“平方”已单独报修。

实际核的 \(BB:r^{-2}\)、\(QB:r^{-7/2}\)、outgoing \(DD:r^{-4}\)，以及全部固定阶差分的额外幂，与主稿及 review 一致。切口限制属于一般远端自旋对；最近邻单键满足所需几何。没有把不同原生 OS 空间中的 transfer 相乘，普通 \(\ell^2\) 插值前的 cutoff 条件仍保留。

## 2. 谱指数与补偿源没有被过度解释

status (16.3) 给固定实际正种子的联合低频盒质量
\[
 \mu_{\rm sym}\{E\le\epsilon,\ |p|\le\epsilon\}=O(\epsilon^5),
 \qquad
 \mu_{\rm out}\{E\le\epsilon,\ |p|\le\epsilon\}=O(\epsilon^4).
\]
这与 B23a 及非作者增补复核一致；不是 \(O(\epsilon^6)\)。所需六次谱界及 \(O(1)\) 宏观平方范数仍被明确保留为缺口。旧第七批的六次谱条件等价判据保持历史正确性，没有被当作本批已获得的输入。

精确补偿 outgoing 插入与某个对称无迹插入相同，支持其特定族的改进上界；没有声称该族存在非零分离响应。一次与二次消去是不同标量源条件。为避免把向量源的 \(\sum_i\partial_if_i=0\) 误读成对角张量的完整 transversality，建议导航写出三条件的准确公式，见 §8。

## 3. 初始源规范、线性热正部与完整 Gaussian 源

status §17、README 热式和日志正确保持
\[
 \delta_N=-\kappa_4(M_N)/(2V_N^2),\qquad
 \psi=u/\sqrt V,\qquad \psi^{\mathsf T}A\psi=\delta.
\]
删除历史冻结初始 \(F_0,V_0\)。实际矩阵差逐项非负而不必 PSD，条件均值才是 PSD；导航没有把逐项 heat domination 改成 rank-one Loewner domination。全寿命平滑跳跃平方和为 \(O(K^2\sqrt\delta)\)，宏观跳跃只提供条件证书，尚无实际正事件概率。

局域热式的正部为**一次**：
\[
 \delta_N\ge c_\chi t^{3/2}
 \left[\mu_{N,\chi}-C_\chi t-\tfrac12\mathcal F_{N,\chi}(t)\right]_+.
\]
主稿 7.4 及完整 Gaussian 主稿 5.7 都支持这个改善。必须有一个固定 \(t_0>0\) 上统一正的括号，才得到尺度一致的第四亏损下界；在一个无界子序列上有界，仅给相应子序列结论。入口没有把正观察质量 \(\mu_{N,\chi}>0\) 当成这个缺失括号。

Gaussian 延伸使用完整
\[
 w_N(x)=e^{-|x|^2/(2N^2)},\qquad N\ge1\text{ 任意实数}.
\]
只有观察坐标被 \(\chi\) 截断，磁源及其中两个 \(M_N\)、\(F_N,V_N,\delta_N\) 全部保留。尾部能量和源核心下界均有独立重构；历史 Gaussian potential 的 \(C/N\) 输入只用于寿命筛查，不被当作新热定理的前提。固定时间饱和误差 \(O(\delta t^{-3/2})\) 与变动时间仍须 \(t\gg\delta^{2/3}\) 的区分正确。

## 4. 两近端 IIC 与增广固定目标是不同实验

status §18 及日志的精确 source weights 与主稿一致：
\[
 \pi_x(a)=w_aG(a,x)/F_x,\qquad \nu(x)=w_xF_x/V.
\]
两近端 switching 使用两条独立、**未各自增广**的 pair currents；有限式的分母和重复标记已在主稿补齐。无限体积只使用有限窗口连接下见证，没有把整个连接事件直接穿过局部弱收敛。

三种 peer 范围没有混同：

| 已采用结论 | 精确范围 |
| --- | --- |
| 增长源数局部整数电流 TV | \(k=o(\log D)\)，观察指数 \(d<1/90\) |
| 单 pair 外部根窗 | \(S^\nu,\ \nu<1/5\) |
| 奇源根运输 | \(D^a,\ a<1/30\) |

新两根混合只用 \(k=1\)。原源平台上的损失为 \(2e_d(D)+C\chi_{2D}/\chi_N\)。采用明确归功的 \(\chi_N\ge cN^{4/3}\) 并令 \(D=N^b,\ b<2/3\)，可得到任何严格低于相应 \(bd<1/135\) 的窗口指数；未声称达到端点。任意 \(s=o(N)\) 在固定 \(t>0\) 的热权至多 \(C(s+1)^3/(N^3t^{3/2})\)，导航准确说“单靠直接贡献”不足，没有排除另有有效的多尺度传递。

late-IIC 则是一条原源混合 current **加一个独立 vacuum**。它控制相对移动根的固定有限格点位移目标，其连接可以沿全图发生；不控制增长目标集或物理距离 \(O(N)\) 的目标。联合尺度中补入 \(R\to\infty\) 的修复已保留。精确一访式 \(G(x,y)F_y/F_x\) 与各重复端点 case 相容。导航应将“固定目标”的格点相对位置再写明，见 §8。

## 5. 边界刷新保留真正的 Gram 差和 selected-scale 限制

status §19 与完整 late-boundary 主稿及 root 非作者复核一致：

- 真反射的实际边界密度是 \(V^2\)，预测误差为 \(\|U_X-PV\|_0^2/\|V\|_0^2\)。一般区域仍含 \(V_O/V_D\)，不是无代价替换为普通零场 Gram。
- 新写出的反射四点表达式是有符号 Gram **差**，不是对任意有符号二次测试的第四缺陷核 PSD。任意区域的旧 quadratic 候选仍未证明。
- 正展开低源阶截断失败，不代表最佳 \(PV\) 预测失败，也不交换固定回归空间、外体积、mesh 与增长 degree 的极限。
- \(\sqrt R\) 接触 theorem 属于一条源 current 加 vacuum 的 marked total component，只在确定性无界 selected scales 上以固定正概率成立。不是全尺度、高概率、未增广 component 或 conditional parity-source count 的结论。
- 两个独立此类组件的平面交集一阶矩 \(\asymp R^2h_j^2\) 与既有 \(h_j\ge cR^{-3/2}\) 只给 \(R^{-1}\) 量级下界的说明正确；没有据此断言实际相交概率消失或原模型 Gaussian。

late-HQ 的普通误差 \(\operatorname{Var}R_N\le C(\chi_N/N^2)^{1/2}\) 与原始 OS 平方误差 \(C(\chi_N/N^2)^2\) 也被准确转录。它们消失须给定 \(\chi_N=o(N^2)\)。固定幂 \(\Delta>1/2\) 的结论只用于已经存在的紧子序列；该命题不证明该子序列存在，也不证明两个原始插入各自范数有界。

## 6. 31 项来源记录的采用深度

本次读回 JSON 中确有 **9 组、31 项固定版本来源记录、61 项 late remote path 变化**。31 是来源记录数，不等于31个已独立认证的新定理；同一路径的新旧版本各自固定。额外原生 transfer 输入及直接打开的 primary statements 单列，不混进31项计数。

| 组 | 项数 | 与本地证明／复核相符的采用边界 |
| --- | ---: | --- |
| HQ 与初始轴向补充 | 3 | 完整 (1)–(60) 重构；普通方差旧结果重读；root 再审 |
| Dirichlet fusion | 2 | 主稿／review 全读；cutoff、各自 OS 空间和普通插值接口重新计算 |
| 原源删除历史及访问交换 | 6 | 分支全读；寿命常数和访问交换重构；relative 的历史输入保留来源 |
| 源数与 regular guard | 4 | 分支完整 LC/GS 阅读；root 复读 GS；新推论仅需 \(k=1\) |
| obstruction／bubble 方向筛查 | 3 | 主文用于判断，不升级为全部历史链认证或正振幅 |
| late HQ | 3 | 精确新旧比对；只增加 (61)–(73) 的重构，thermal 历史链未新审 |
| 完整 Gaussian heat 与 survivor lifetime | 4 | 新 Gaussian 主证明独立核准；寿命有限代数已查，历史 \(C/N\) 不冒充新证明 |
| gluing 与 selected plane contacts | 4 | 有限范数、parity、record 与 plane moments 已算；native DCP 和 fixed-component finiteness 保留输入地位 |
| fixed-target augmented IIC | 2 | 完整两稿及新原源推论；Panis 具体陈述已打开，旧可选 reflected rate 有单独采用边界 |

我本人本批读取的两近端及边界组 source blobs 与记录相符。其余组在此按本地主稿和对应非作者复核所记录的读取深度核对，并未宣称自己再次远端取回所有31项。最终字节数、哈希、相对链接和 remote tree 一致性由 root 的 metadata 核验承担。本次 JSON 解析及数量核对是清单检查，不是新增数学测试。

全部61项变化的路径记录属于其他 unit；本记录没有对这些路径作写入，也没有把未采用的并行变化当作证明输入。

## 7. 原题和纠错历史

README、status 头部、日志和来源索引均继续明确：完整联合命题未解，也未获得针对其精确模型／量词的否定。唯一的 bond covariance \(\kappa\) 不解决 spin-field 的纯幂幅度、全场唯一性或 spin 二点接触排除。新的判据没有替代实际正四点振幅、固定热 gap 或特殊共形协变。

第六批撤回的 literal ADC 全阶 actual-spectator 上界仍明确撤回。有效 Gaussian 检测改用 Lee–Yang 与正包络的修复链；本批 clock 使用的 Lee–Yang 系数和新热式没有恢复错误的实际 spectator 公式。第七批无速率／未知 \(\kappa\) 唯一／HQ 不可得的段落已被标记为历史范围，由新 §§15–16 更新，没有回写旧 manifest。

预期的新 batch-8-manifest 链接属于发布前生成步骤。本审查不把计划发布说成已发布，也不验证尚未发生的提交或论坛回执。

## 8. 已报告的集成修订及读回状态

1. **README OS 平方规范。** 初读将 \(O(N),O(N^2)\) 称为“反射范数”上界，主稿及 status 表的精确对象是未归一化反射范数**平方**。已要求加上“正物理间隙”“未归一化”“平方”，并将同段协方差误差明确为 \(N^{-3/2}\) 归一化后。
2. **固定目标的位置量词。** 建议 README／status 的 late-IIC 摘要说明目标为相对移动根的固定有限**格点位移**，避免被理解成固定物理位置而与根相距 \(O(N)\) 的目标。
3. **补偿源的标量条件。** 建议 status §16 显式写 \(\sum_if_i=\sum_i\partial_if_i=\sum_i\partial_i^2f_i=0\)，避免把第一个导数和误读为完整 diagonal tensor divergence。主稿数学没有这个混淆。

以上只向 root 发送了具体修改建议；本审查没有修改 canonical、主稿或导航。其余检查未发现需要改动的数学转录或来源采用深度。

**最终读回（2026-10-07）：三项均已修订并核准。**

- README 已明确协方差误差是在 \(N^{-3/2}\) 归一化后取得；同段 \(O(N)\) 与 \(O(N^2)\) 已明确为“正物理间隙下，未归一化反射范数平方”的上界。二阶协方差范围及尚缺的 \(O(1)\) 预算、非消失 mixed response 均保留。
- README 表格已写“相对根的固定格点目标之全局连接向量”；status §18 已完整写明相对根的固定有限格点位移、全局连接指标向量，并保留不扩成增长目标集、不替换两条未增广电流的限制。
- status §16 已展示三个标量约束 \(\sum_i f_i=0\)、\(\sum_i\partial_i f_i=0\)、\(\sum_i\partial_i^2f_i=0\)，并明确第二式不是完整对角张量的逐分量散度为零。紧支撑源被 Vandermonde 关系迫为零的作用域与主稿一致。

本审查未改动主稿、导航、来源清单或其他 unit。最终核准保留 §§1–7 的采用深度与开放输入，不宣称原题已解决；31 项来源记录的基数不变，待生成 manifest 及发布哈希由 root 后续核验。
