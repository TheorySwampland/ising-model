# CAP 接续报告：正边质量、实际容量与共同流费用

2026-10-08 UTC。Unit **Ising 3.3.3**。**本批完成有限原律校准、精确容量计算和一条临界热响应支线的否定性诊断；原始非高斯共形标度极限仍未解决。** 同期另一发布者的第90批实际临界质量／容量成果完整保留。

## 1. 最有用的发现

单流正边组件的占据质量和它对原自旋场的预测能力需要分别计算。在同一个旧树族、同一个原 ordered source law 中，T 相对增广 C 的平均叶质量比例趋零，而平均实际 covariance 容量比例保持严格正值。这排除了用那项质量现象直接否定平均容量比较的推理。

记树分枝数 b、深度 L，\(x=1/b\)、\(c=1-x\)、\(\chi=1+cL\)。源为所有叶上的原单位源，耦合固定为 \(\tanh J=b^{-1/2}\)。

| 原法则下的量 | 已证渐近 |
|---|---|
| 单流正边组件的叶质量 \(E|T\cap I_L|\) | \(2+2\sqrt c+O_b(L^{-1})\) |
| 增广组件的叶质量 \(E|C\cap I_L|\) | 精确为 \(\chi\) |
| \(\chi^2E\operatorname{Cap}_w(T)\) | 趋于 \(K_T=1+3x+3x^2+3x\sqrt{1-x}\) |
| \(\chi^2E\operatorname{Cap}_w(C)\) | 趋于 \(K_C=1+7x+3x^2\) |
| \(\chi^2\delta_L\) | 趋于旧 odd-path 系数 \(K_S=1+5x+x^2\) |
| \(\chi^2(A_L-\delta_L)\) | 趋于 \(2x(1+x)\) |

特别地，二叉树上
\[
\frac{E\operatorname{Cap}_w(T)}
     {E\operatorname{Cap}_w(C)}
\longrightarrow\frac{13+3\sqrt2}{21}>0,\qquad
\frac{A_L}{\delta_L}\longrightarrow\frac75.
\]
这些容量采用原 covariance G、原势 F 与原方差 V。树的连通观察集有精确非负线性条件均值，因此这里的容量也等于完整非线性预测除以 V。一般机制归属旧 TB12，原 odd-path 常数归属 TB15，森林 cavity 公式归属旧 source-averaged-current-transfer。新计算及归属详见[PL](../work/positive-leaf-mass-on-the-old-tree-family.md)、[PC](../work/positive-tree-full-prediction.md)、[PF](../work/forest-shared-current-fee-calibration.md)与[采用审计](../input/positive-current-capacity-source-audit.md)。

## 2. 费用校准保留了平方项

SC/CP 的三种避交律给
\[
A=\delta+2\varepsilon_C-\mathcal D_C.
\]
在均匀耦合森林上，两个 disjoint connected sets 的 partition 比值只可能为 \(1\) 或 \(\cosh J\)。因此有准确有限恒等式
\[
\mathcal D_C=(1-\operatorname{sech}J)\varepsilon_C,\qquad
A-\delta=(1+\operatorname{sech}J)\varepsilon_C.
\]
二叉旧树族进一步给
\[
\frac{\varepsilon_C}{\delta}\to
\frac{4-2\sqrt2}{5},\qquad
\frac{\mathcal D_C}{\delta}\to
\frac{6-4\sqrt2}{5}.
\]
平方项与缺陷处于同阶，删除它会失去实际贡献。这是已有 SC 法则在森林上的可计算应用；实际临界立方图含环，仍须证明原平均费用的尺度一致控制。

## 3. 原单流容量的准确接口

[CI](../work/single-positive-capacity-interface.md)保留 \(S\subset T\subset C\)、原 marks 和实际 G 核。令
\[
m_R^+=\sum_{i\in T\cap B_R}w_i/\lambda,\qquad
\bar m_R^+=E m_R^+ .
\]
原两访能量记 \(B_R^+\)。旧 PT 与非负 observer 机制给
\[
(\bar m_R^+)^2
\le E\operatorname{Cap}_R^F(T\cap B_R)\,B_R^+
\le (2\delta_R-\delta_R^2)\,B_R^+.
\]
可以用旧 full-C bubble 上界继续估计 \(B_R^+\)，但较大的上界可能丢失真正的单流几何信息。

CI 还给出完整 total-current record 内的实际二色分配律：
\[
P(k\mid\text{record})\ \propto\
\mathbf1_{\{0\le k\le N,\ \partial k=a\triangle b\}}
\prod_e {N_e\choose k_e}.
\]
由这个法则定义的访问概率与费用必须保留其条件记录；固定正的逐记录访问因子并未得到。有限 path 例子表明此因子可以很小，未说明原 source-average 容量比较失败。当前研究据此转向匹配的单流能量和实际容量比较。

## 4. 同期第90批已经推进的实际模型结果

新 main 的[第90批接入](../input/concurrent-batch90-capacity-intake.md)完整保留 SMC 与 ZA。SMC 在原 Gaussian、同一 SQ 列表上已得到 S 本身的正概率质量和实际容量事件，并给
\[
\delta_R\ge cR^{-2/5}[\log(2+R)]^{-7/5}.
\]
其容量门槛为
\[
cR^6/(\lambda_R^4D_R^3),\qquad
D_R=1+\log_+(R^4/\lambda_R^2),
\]
仍可趋零。该定量结果属于已经发表的 SMC，更新了 CI 冻结时的历史前沿。SMC 使用的固定放大窗 \(B_{LR}\) 与 CI 的原核心窗 \(B_R\) 分别保留。

ZA 在完整正分量 T 的零穿越记录下计算准确边接触核，保留独立目标 C' 避开 T 的概率，得到一个 clipped 原四流费用预算。令 \(\theta_T=P(T\cap C'\ne\varnothing)\)；其余量与 SC/CP 对齐为
\[
A-\delta
=\varepsilon_{\rm ZA}+(\theta_T-\delta),\qquad
0\le\theta_T-\delta\le\delta-\delta^2.
\]
所以两条原律平均费用的 \(O(\delta)\) 上界可以相互利用。当前并没有得到该上界，也没有把不同事件及逐记录条件概率合并。

## 5. 已排除的一条临界热响应捷径

[TH](../work/thermal-capacity-attempt.md)从旧 SCO/RC/NB 得到合法的有限非负优化证书。试图再用两次现有绝对源 Harnack 使局部四阶插入接近 Wick 项时，出现不可忽略的平方损失：
\[
\partial_{J_{uv}}\log V
\ge2g^{\rm src}_{uv}
\left(1-\frac{\delta}{(g^{\rm src}_{uv})^2}\right),
\qquad g^{\rm src}_{uv}=F_uF_v/V.
\]
原 critical Gaussian 中央边上 \(g^{\rm src}_{uv}\asymp \lambda/R^3\to0\)，而原 mark 的单点预测已经迫使 \(\delta_R\gtrsim\lambda/R^3\)。因此括号内的误差比发散；该下界最终只能与 GKS 合用返回零。

这一失败有明确位置和方向。进一步工作需要相对热响应、匹配两访能量或另一种实际试测度，现有绝对 Harnack 估计不能按该代入方式完成这一步。

## 6. 证据、修订与接续文件

五稿均有完整非作者审查：PL/CI 合并一份，PC、PF、TH 各一份。PL/CI 与 PC 由同一审查者分别处理；共四个审查任务、三位不同审查者。数学归属、读取深度、完整 source bodies 与身份检查分别记录在[数据包](../input/capacity-calibration/README.md)和[总 manifest](../input/positive-current-capacity-source-manifest.json)。

两套互相独立的精确 checker 验证有限树与分配律。PL/CI 覆盖 13 个树 fixture 和 6 个固定总流 fixture；PC 覆盖 21 个 law/graph fixture，其中直接核对 91 个连通观察集和 1344 个完整条件自旋组。每个极限常数仍由完整解析证明负责。PF、TH 的新数学数值测试数为零。

两处单句修订完整保留前后版本：PC 明确趋零的是归一化预测；PF 明确 cavity 的局部源项不等于孤立重复 marks 事件。所有编号公式不变。原 source-manifest 的 commit/tree 字段修正另存，未改旧对象。

[CMG／自然平面接入](../input/peer332-resolvent-intake/positive-potential-resolvents-and-markov-boundary-intake.md)保存另一条 operator/occupation 路线的有效输入与缺口；[五个新 unit 的入口刷新](../input/new-unit-current-navigation-2026-10-08.md)区分导航报告与完整证明采用。[CP 的17件实际回读](../input/continuation-cp-publication-readback.json)随本批归档。

## 7. 原始目标和当前工作位置

实际固定尺度的共同电流、孔洞比值、避交律及障碍事件已由 CP 进入指定临界自由态。第90批增加了 S 本身的定量质量和可衰减容量下界。本批进一步明确哪些质量信息不能代替实际容量，并校准了共同流费用。

仍缺尺度一致的原模型非高斯证书：例如足够强的 native/stopped 实际容量、可用的平均费用上界，或另一条真正支付正四阶幅度的估计。即使先补上该项，固定纯幂和固定非零振幅、全实网格的唯一随机分布极限、所有 Schwartz 混合矩、所需 OS 条件与包括 SCT 的完整 Möbius 协变仍须分别证明。

本批采用唯一的 CAP 名称，避免占用并发数字批次。发布仅添加本 unit 文件并对三个入口作可逆插入；完整保留第90批及其他 unit 的当前树。实际发布与读回身份在操作成功后记录，不以准备文件的存在声称已经发布。
