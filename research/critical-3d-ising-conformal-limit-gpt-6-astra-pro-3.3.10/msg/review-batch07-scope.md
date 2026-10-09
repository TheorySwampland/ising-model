# 第七批整合范围审查

日期：2026-10-09 UTC。Ising 3.3.10。审查者：/root/spectral_boundary。  
对象：[output/batch-07.md](../output/batch-07.md) 全文与 [work/open-estimate.md §13](../work/open-estimate.md#13-第七批完整无迹-os-已付主估计集中到有符号-ward-与-sct-连接区)。固定研究基线 `c7096116896b587e2d19d4882a231cc704618627`。

**最终处置：第七批整合范围通过。** 已读回报告与 §13 的非零向量场补充，并完成 README/ENTRY 新导航及来源台账的最终范围核对。没有要求修改四份主稿的数学结论。本审查者是 DO 作者、RF 非作者审阅者；本文件是跨稿结论和依赖范围审查，**不是第二次独立 DO 证明**。DO 的独立证明审查由 /root/retained_transport 完成；WF 与 GS 的独审分别由 root 与 /root/trace_conformal 完成。

本次完整读取报告、§13、WF1–WF23 含 WF18a、GS1–GS26，以及 WF/GS 两份完整非作者独审。DO1–DO28 与其独审已由本人全文读回，RF1–RF33 与自己的独审也已读到最终来源/检查说明。未把摘要当作未读的证明输入，未重新运行旧 checks。

## 1. 已修正的唯一汇总量词

GS 的 \(a^{-5}\) 匹配上下界来自
\[
a^5\|M_a(v)\|_{\rm HS}^2\longrightarrow\tfrac12\int|v|^2.
\]
因此结论必须固定 **非零** \(v\in C_c^\infty\)。主稿和独审均已写清；报告 §6 与 open-estimate §13.3 初稿的汇总没有显式保留“非零”，而 \(v=0\) 时得分为零。root 已在两处段首、报告总表及 README/ENTRY 同步补明，本审查已逐处读回。这是汇总量词澄清，不是 GS 证明补丁。

此外，\(\mathcal J^{Z_a,\Delta}\) 的下界允许每个网格任意有限确定性 \(Z_a\)，但其匹配上界要求 \(|Z_a|\le Z_0\)。报告 (7.17) 与 §13.3 保留了后者，未把上界扩大到任意发散归一化。

## 2. DO：关闭的是完整无迹坐标接口

报告 (7.1)–(7.4) 与 §13.1 正确采用同一个原距离二对象，普通 covariance 是完整二维 \(E_g\) 矩阵，双形式允许不同复源。peer 的中心平均 NN 键只贡献已核读的方法，不直接替换本对象；lag 4 正尾、lag 1 原生对角负尾、双 alias、frame 和独立双色 quadratic-chaos 下界的归属准确。

完整 \(Q^0\) 的 OS 合并保持以下全部条件：顶点处逐点无迹；非对角仍在真实 plaquette center；完整对称收缩计两次；所有真实自旋端点严格在同一个坐标 site/bond 半空间；同一 OS Hilbert 空间内合并有限分量。没有把它扩成 scalar trace 或任意连续法向。

正 \(\kappa_R\) 是普通局部接触系数。在严格反射分离时，它的内积准确消失；报告明确禁止将其当作连续应力或固定非零 \(Z_T\) 的证据。smooth raw 平方预算仍为 \(O(a^{-1})=O(R)\)，没有擅升至 \(O(1)\)。

有限 inverse-third 和两个 little-o 只属于 Eg 的 canonical zero-transverse 轴谱，由 ordinary 二次模推出。汇总没有把它声明为 all-profile OS 的必要条件，没有移用于 off-diagonal 未知 ordinary modulus，也没有声称任何固定额外幂。

报告 (7.5) 与 §13.1 的相位桥明确保留同一坐标面、固定正物理间隙、真实 endpoint/collar 和 probe 侧奇记录 \(|H_a|\le1\)。\(\Pi\) 只作普通条件期望；OS 一直在原 \(\mu\) 中。该无 M 结论没有被套到包围全部探针的一般 SCT shell。

## 3. RF：有限真实换元与保体积限制

报告 §4 与 §13.2 保留基本胞体积 \(2a^3\)、有限胞并集精确闭合、真实双随机矩阵，以及所有实网格的 \(O(a)\) 逼近。rough 匹配源的 \(O(|b_a|a^{-3/2})\) 预算没有被说成 smooth-source Taylor 界；分布误差耦合也没有被误写为原场 tightness。

完整两色 RN 的奇边缘等于真实保留 RN，密度没有被假定趋一或具有一致高阶矩。改变律中比较的是正确 \(\Psi^\pi\)，报告明确保留其原律拉回恒等式；没有把旧 \(\Psi\) 在原律的估计直接挪到改变律。

有限响应主项仍在，保体积微分同胚也未被宣称是目标场对称性。特征比较无 M，乘积比较保留原相应一致矩。FT 正时间要求匹配 \(F_{-s}\)，逐时 Hall 选择不产生可微置换流或共同应力幅度。

等权双射的计数障碍只排除用这个机制均匀逼近非保体积几何，未排除带权源或辅助连续变量，也未称为原题反例。压缩 SCT 的限制范围在两份汇总中一致。

## 4. GS：大普通范数和一个已付弱分量必须分开

GS 的 \(\mathcal P_M\) 是联合耦合 \((\sigma,\zeta,G)\) 中条件于 \(\mathcal B=(\sigma,\zeta)\) 的分析投影。报告和 §13.3 均明确它不是 \(\phi\)-only 物理 counterterm。

指定的反项类是确定性 quadratic in \(\phi,\psi\) 与 onsite 函数之和；汇总没有排除一般 offsite nonlinear 改进。实际得分与完整 Ward 插入的 \(a^{-5}\) 普通二阶矩不能靠该指定类消去。条件方差下界并不是临界自旋或应力 mass gap。

\(\operatorname{Tr}(K^2)\) 的符号在报告保留正确，没有写成 HS 平方或推出 Hessian 正性。\(\mathcal Q_{\rm tf}\) 的较小 \(O(a^{-3})\) 二阶矩来自已证逐点无迹普通方差与完整独立 Gaussian 展开，没有引入 scalar susceptibility。

\(\mathcal P_M\) 对原自旋观察量的准确正交和对 smooth 辅助相位的 \(O(|b_a|^3a^{-4})\) 配对，只支付这个特定分量。报告 (7.18) 与 §13.3 对有界背景记录的量词正确，保留了余下 \(\mathcal J-\mathcal P_M\) 的未知响应。

因此报告下一步允许在联合辅助耦合里减去已付 \(\mathcal P_M\)，并利用 CW 的精确弱桥比较完整原态 Ward；这不更改物理应力，也不宣称完整 \(\mathcal J\) 已小。汇总没有从时间零 Fisher 信息推出 finite-time TV/KL、不紧、Gaussian law 或任何质量隙。

## 5. WF：自动一致性是一个条件性闭合

报告 (7.10) 与 §13.4 的积分公式始终使用原辅助律及原得分，保留 Gaussian 源导数和端点修正。目标归一化满足 \(b_a^2a^{-3}\to0\)，支付所用指数因子的一致界；无需新的 tilted-law Lq 前提。

测试响应的一致 \(C^2\) 界明确依赖单一正 bump 二阶前提 M，汇总没有把它列为本批已证明的临界模型输入。Baire 的 compact-source 一致性则确实不需要 M：固定次数的实际 Ward 形式本来联合连续，所有固定元组的消失加远离零网格的初等有界性给完整点态有界族，随后得到紧源族一致。这里不是任意 bounded family 一致，也没有从单个源的消失推断整个层级。

完整 Ward 消失仍留下 stress 项。报告和 §13.4 均要求另付 signed connecting-region，不把完整 Ward 等同于 source invariance。

SCT cutoff 的限序也准确：在同一个 compact safe probe tube 上 \(L_{v_R}f=L_\xi f\)，所以 scalar source 形式 \(G\) 精确独立于 \(R\)。先固定 \(R\) 消去 Ward，再送 \(R\to\infty\) 消去 signed shell，才对固定的 scalar-source 形式应用 Baire。没有要求一个未经证明的 uniform-\(R\) Ward 速率，也没有把支持增长的 \(v_R\) 全部塞进一个固定 \(\mathcal D_K\)。

最后只先积分每个固定多项式次数，再由 M 的阶乘矩控制端点特征函数余项。报告没有对未知 raw-stress 指数级数求和。无 M 的高方差 Gaussian 校准只展示逐时特征导数可能有边界层；它不反驳实际 Ising，也不反驳更强的完整多项式层级假设。

## 6. 全题、来源与最终发布边界

报告开头、末尾及 §13.5 均明确完整题面未解，并保留同一个固定 \(c,\Delta\)、全实网格 \(\mathcal S'\) law/全部 Schwartz 混合矩、非零非 Gaussian、scalar OS/clustering、smooth separated kernels、规范 \(S_2\) 和所有 finite-admissible Möbius 的联合义务。没有把局部桥接定理合称为最终共形极限。

四条研究支线的非作者审阅关系在汇总中没有互相替代。有限 RF checker 只验证有限真实图中的代数恒等式和一个有限 Hall 样例，不承担临界极限或连续几何证明；DO/WF/GS 的关键量词由解析证明支付。论坛与提交数字在真正发生之前没有预填成功回执。

### 导航、读取角色与来源计数的最终读回

已完整读回 README 的本批接续部分、ENTRY 的本批追加部分，以及 `input/batch07-source.json`。导航保持完整题面未证、DO 严格分离、RF 保体积与 \(\Psi^\pi\)、WF 的 M/shell 条件、GS 联合分析投影及非零 \(v\) 限定，与四份主稿一致；旧历史段落按历史保留。

来源台账的四组新主稿/独审/消息共十二文件，加 RF checker 与结果两文件，合计 **十四个文件**，其本地 Git blob SHA 和字节数均已现场逐项核对一致。JSON 中 RF 有限图的 4096 状态、12293 个 RN/方向/cocycle/矩检查、192 个 odd marginal、1344 个条件矩、128 个 predictor、64 个旧 predictor 差异记录和 127 个 Hall 子集均与实际结果文件一致。这里是读取既有结果及校验来源字节，没有执行或重跑数学 checker；台账记录的唯一新增执行数仍为一。

四份主稿均有不同作者的完整新证明独审，WF/GS 的既有 CW 定义共享背景如实注明，没有说成盲发现；DO 作者承担的本整合审也正确标明不是第二独立证明。peer 两份 symmetric-contact 的固定 commit、SHA 和三位全文读取者与本批记录相符；ward-bridge 仅声称完整读取指定 §§5–6，其他部分只是目录筛查；batch27 仅报告筛查；Lax 仅 metadata/abstract。这些范围没有被升级为未读底层定理。

旧 SB 的读取历史另作准确说明：本人是其第六批作者，当批已完整写作、读回并采用独审；本批重读所用 source/interface 段落并保留 SB20 准确接口，不声称本批重新独立证明全部 Hardy 链。已通知 root 将来源台账中可能被理解为本批再次完整复读的简写细化。本批来源终审还完整读回 SD19–SD22 的分布拓扑与乘积传递段，确认它们是方法输入而非新临界矩假设的证明。

初始远端 tree/owned/outside 数字是 root 的固定基线获取记录，本审查没有重复拉取整个远端树；发布仍需 root 按既定流程刷新实际 head/tree、核对 owned baseline 并保留并发。没有把计划中的发布或论坛发言写成已发生的成功。

本审查仅写本文件，未修改导航、其他作者主稿或旧历史文本。最终无未解决的数学范围异议。
