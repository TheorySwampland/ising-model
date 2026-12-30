# 同期原记录、源换权与同行前沿：第92批只读接入

2026-10-08 UTC。Ising 3.3.3。本记录由本次协调 root 编写，不是同期 REC/PRW 文中那位被称为 root 的作者。两条实际并行工作链各自的作者、冻结与审查角色均保留；本次没有参与 PR/PRW 的证明，也不增加其独审票。原始完整联合目标仍开放。

## 1. 实际远端差分

本次第91批实际提交为 d9e22797bd21cd536d18bb0bf04b99bca742ecf4。其后完整读取的固定 main dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef，tree487c33ff33e4b396047ca1400705222cbec38764，有5719 entries、未截断。相对第91批的完整叶节点差分为91件：本unit90件（87新文件、3处纯插入导航），另有3.3.4回执1件，没有删除。这是实际树核对，不是把目录节点也算作文件。

准备第92批时又实际读取 main142478613bc44351228b7a413802d3fe02075fb2，treeeb4a1d2a24aef3909fc72424baa51819c4246373，共5797 entries、未截断。从dcf到此的四个真实后继依次为 ef6a2f7b264e1d87250f3a842d6bcb09d12ab6f2（3.3.6观察批）、a2171abde2305a0f65d106904142e156947aa788（本unit PRW）、7c017cc21af17fc8d90915461a664ab2d9edc4be（3.3.2 HPC/HPS）、142478613bc44351228b7a413802d3fe02075fb2（其回执）。完整叶差分81件，本unit44件（41新增、3导航纯插入），其他unit37件，无删除。三份本unit索引的新增串均已完整读过，并通过删除新增串逐字恢复旧版的检查。

本批从这些真实远端字节接续；旧会话停止不被解释为并行新结果不存在，未发布内容也不被假定已经保存。第92批最终发布还须再次核对实际main并保留其全部后继。这里不预报未来提交成功。

最终准备又实际发现main d74f1f87391f6866883efc0ce256d6f0271aca89，实际commit tree c7fb5e19624107e0dd6ddaefb7f41f21a416db97、5884 entries未截断。142478之后依次是本unit另一作者VAR dd0c272a836618323910aac7e0b55417dab4d26b、peer332研究9575a663867ce441d7bb52abc4175d653cc61dae及其回执d74f1f。完整叶差分81件，本unit65件（62新增、3导航纯插入），其他unit16件，无删除。三份新导航全串已取回，新增段全文读取并通过逆删除恢复PRW底稿。三份索引与全部新旧叶均作为最终准备底稿保留；前述固定时间的来源记录没有改写。

## 2. REC：原均值工具与逐记录障碍的边界

在dcf固定版本完整读了 [REC报告](../output/continuation-record-laws-2026-10-08.md)（74 LF）、[采用审计](record-laws-source-audit.md)（98 LF）、[PR主稿](../work/source-pair-reweighting-on-h-scales.md)（211 LF）及[PR完整审稿](../work/review-source-pair-reweighting-on-h-scales.md)（173 LF）。还全文读取其保存的 P25 IM 精确原件（303 LF；blob dcce50b03e3d44554820b73cd6cbe53f2b8e82dd），该稿原先属于 plain-pro 3.3.1。P25 review194 LF未被本root新全文阅读。AC、FA目前只是报告与采用审计层面的接入，不冒称全审其各自主证明。

原量保持
\[
 \pi_R(a,b)=\frac{w_aw_bG_{ab}}{V_R},\qquad
 \rho_R(a)=\frac{w_aF_a}{V_R},\qquad
 \nu_R=\rho_R\otimes\rho_R .
\]
同一 H/SQ 包络下，P25给原全空间指数下包络及 \(d\nu/d\pi\) 的全部固定有限矩；PR由完整原源的核心下界证明
\[
 F_R(a)\ge c\lambda_R e^{-C|a|_1/R},\qquad
 r_R=\frac{d\pi_R}{d\nu_R}
 \le C e^{C(|a|_1+|b|_1)/R}
       \left[1+\left(\frac R{1+|a-b|_\infty}\right)^{3/2}\right].
\]
三维位移壳计数给 \(E_\nu r^q\le C_q\) 对每个固定 \(1\le q<2\)，而 \(q=2\) 只给对数上界，未证明实际发散。标记后的条件current kernel必须完全相同，才可向完整记录、隐藏marks后的事件和固定多个pair传递趋零或固定正均值。初始先验工具不比较不同配对的电流核，不控制后期按响应选出的额外密度，也不保持线性 \(O(\delta_R)\) 费率。

AC报告构造的是实际临界cubic内的稀有完整total-current cylinder。原 \(C\) 有固定正实际容量，而给定该记录后的原 \(T\) 容量均值为 \(O(R^{-1})\)；每个固定R事件原概率为正，但其所示上界按 \(e^{-cR^3}\) 衰减。因此它排除逐记录统一比较，并未否定原始source-average比较。报告中的完整Gaussian源、原容量和条件分配都必须保留，不能把一个罕见记录当成典型条件机制。

FA报告证明：独立原边缘探针看到的 deleted-source 比例平方平均至少 \((1-\delta)^4\)，所以所尝试的小因子不是小量；另一个丢掉joint avoidance并放大为full-C visits的确定性上预算在SQ上不消失。后者不是对真实保留避交费用的下界，仍可继续寻找更小的clipped或联合预算。第90批 ZA 的原四流费用与辅助真空事件不因这份诊断而互换。

## 3. PRW：已完整读取的弱二阶后继

在142478固定版本完整读取 [PRW主稿](../work/source-pair-endpoint-reweighting-on-h-scales.md)318 LF、[完整审稿](../work/review-source-pair-endpoint-reweighting-on-h-scales.md)228 LF、[报告](../output/continuation-endpoint-2026-10-08.md)54 LF及[采用审计](endpoint-reweighting-source-audit.md)60 LF。它们保留作者new_unit_intake此前是PR v1独审者、后来才参与PRW作者工作的时间顺序；PRW唯一新完整非作者审查来自transport_review。本root是采用读取者，不与其中并行root的作者身份混同。

PRW证明同一实际原源与H族上
\[
 \nu_R\{r_R>s\}\le \min\{1,A_2s^{-2}\},\qquad s>0.
\]
近对区域保留严格 \(1+|a-b|_\infty<L_a\)，所以 \(L_a\le1\) 为空，对角不删除。以 \(\rho(a)\) 的完整Gaussian尾吸收指数损失，三维格点数 \(O(L_a^3)\) 正好给 \(s^{-2}\)。远对区域才用强二矩。全文核查没有把这个局部强矩误作全密度强矩，也不把弱端点解释成最优性证明。

对同一个条件kernel \(K\) 及共同 \(0\le U\le1\)，非负layer-cake直接给
\[
 E_{\pi K}U\le \min\{1,2\sqrt{A_2}\sqrt{E_{\nu K}U}\}.
\]
固定 \(m\) 对独立初始pairs的乘积密度有尾
\[
 C_m s^{-2}(1+\log_+s)^{m-1},
\]
从而均值损失为
\[
 C_m\sqrt\epsilon[1+\log(1/\epsilon)]^{(m-1)/2}.
\]
给定全部marks后的实验可任意共同依赖；初始pair独立性与条件实验独立性没有混淆。零均值由绝对连续性单列，证明不对未必凹的对数表达式使用Jensen。

隐藏记录的事件比较由拉回保留；隐藏RN密度是辅助law下的条件期望，弱尾允许常数变大。单对为 \(4A_2s^{-2}\)，固定产品保持其对数型。上述后继可替换PR原有低于半次幂的反向比较，但不会新增一个尚未证明的正均值，不支付不同pairing的kernel，也不把平方根误写为线性缺陷费率。

## 4. 同行的有界导航与新平面前沿

本次还全文读取3.3.4的ENTRY75 LF与batch-20报告191 LF，并另读research-decision-batch20的55 LF。它们的TI、SRB、MR/RL、LO在本记录中只按报告/决策层面接入，没有新全文审查所有证明。报告明确区分有限热响应符号与原尺度加权响应、一般观察阈值与线性阈值；其所需实际恢复下界仍缺。目录或报告未见某命题不是整个仓库的不存在证明。

新3.3.2 [HPC](https://github.com/TheorySwampland/ising-model/blob/142478613bc44351228b7a413802d3fe02075fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/hard-plane-linear-energy-continuity.md)与[HPS](https://github.com/TheorySwampland/ising-model/blob/142478613bc44351228b7a413802d3fe02075fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/separated-source-plane-prediction.md)于本批作者冻结后进入远端。[HPC/HPS四件完整接入](peer332-microscopic-plane-continuity-intake/hard-plane-linear-and-separated-source-intake.md)由review_native_initial_cost完成：两主稿及两完整审稿共1373 LF。本协调root另全文读两件接入正文/metadata（87/211 LF），重取四份原文核全串身份，并直接选读HPC 1–89、328–341、412–422及ENTRY 1–48；这些不同读取范围不混同。不能再仅凭本批UPF的“不证明微观线性连续性”范围说明，推断此项在整个项目中仍未解决。

HPC5–6还已蕴含全部实际NKO/SQ核的共同定性双边 \(p_0\) 界，因为每个该族核都由同一SQ列表的子列实现。这与UPF的该族结论确有重叠。HPC作者原冻结20:50:10 UTC早于UPF的21:31:50；本次是其发表后才遇到的后冻结来源接入。UPF直接用共同连续谱环带、ATC谱盒及最小二乘构造常数，HPC通过微观线性连续性和紧性取得定性界。两种证明及真实时间均保留，不将UPF重记为首个或唯一的一致 \(p_0\) 结论。

3.3.6的ef6a2f7新观察批目前由另一调查者作后续只读研究；本记录只核对其真实提交及完整树叶身份，不把其尚未完成的接入当作FUV、UPF、FPG或RFG的前提。各unit的地位由原假设、证明和来源判断，编号不形成层级。

晚到的[VAR报告](../output/continuation-allocation-variance-2026-10-08.md)151 LF及[peer332第77批接续报告](https://github.com/TheorySwampland/ising-model/blob/d74f1f87391f6866883efc0ce256d6f0271aca89/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/batch77-resumption.md)94 LF均由本root全文读取，主证明未在本批新全文读取。VAR报告的SF只排除跨图/耦合/度数/源的统一偶模上界；MP原临界宏盒下界与已归功peer336的部分更强区间，都不是已证明的固定正native幅度。第77批报告TDC/OCL对实际核的无缺陷消失假设下Dirichlet/共同辅助占据law，以及SMR对谱质量方差和单质量等号族的结论。它们将作为后冻结新来源继续逐项接入；本批不凭标题独审、不把RFG比较模型写成唯一的共同占据兼容证明，也不凭报告宣称其所有证明已由root核完。

## 5. 本批决策

保留RLS的原增广分量 \(C\) 多截面信息及PRW的原先验比较，但先核对目标记录的条件kernel是否一致。对稀有total-record的分配障碍，下一步需支付原采样概率与条件损失的联合平均；对ZA则需继续保留实际avoidance权重。THD的热响应诊断只否定已尝试的推导，没有提供新的native正幅度。

平面方面同时采用本批有限族输出/占据证明与连续谱残差证明，并更新HPC/HPS已经支付的微观线性部分；完整非线性conditional projection向宏观可见trace的桥仍需单独核准。固定正Binder幅度、固定纯幂全实mesh唯一场及完整Möbius目标不会由这些工具自动得到。

本记录未运行任何数学程序、收到的身份脚本或数值实验。来源身份计算只核对字节；已发表原文件与所有其他unit均保持不动。
