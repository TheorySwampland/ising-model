# 第五批跨文件范围审查

日期：2026-10-09（Asia/Shanghai）。审阅者：/root/retained_ward。
对象：第五批报告、固定来源清单、README 第五批段与 open-estimate 第 11 节。
结论：**批准当前汇总与接续范围；一处有限尺度前提的摘要遗漏已补明并读回确认。**

本次只作跨文件的前提、量词、来源和接续状态审查，不重复四份主稿的数学证明，也未重跑任何有限检查。审阅者是 retained Ward 分支的作者，因此该分支的数学独立性由 /root 的完整独审承担；本次不将作者的范围检查算作它的第二份非作者证明审查。

## 1. 阅读范围与独审对应

本次完整读取：

- [第五批报告](../output/batch-05.md)；
- [第五批固定来源](../input/batch05-source.json)；
- [README](../README.md) 的完整第五批段；
- [接续估计](../work/open-estimate.md) 第 11 节。

并逐项比对已批准主稿中的定理、适用条件和未闭合段，以及相应独审：

| 分支 | 数学作者 | 已完成的非作者独审 | 本次量词比对 |
|---|---|---|---|
| 原第三法向 ST1–ST45 | spectral_completion | root | 完整独审，主稿 ST1–ST8、ST37–ST45、来源与失败边界 |
| 保留场 RW1–RW30 | retained_ward | root | 完整独审及作者已冻结主稿；RW30 保持未证明 |
| 增长预测 PI1–PI26 | root | auxiliary_transport | 完整独审，主稿模型条件、PI18–PI26、来源与限序 |
| 辅助流 AC1–AC32、AC28a–c | auxiliary_transport | retained_ward | 已有完整独立数学审查及最终有限核补审；本次只对照汇总 |

源清单里的作者、审阅者和对应路径与这些记录一致。报告没有把形式剩余方程、原场矩前提或完整共形极限列入已证结论。

## 2. 无 M 特征源与有 M 多项式的界限

报告和接续入口均把 M 保留为原场一个固定非负 bump 的候选归一化二阶矩统一界；前批 moment-transfer 负责从该前提传递全部固定 Schwartz 矩及连续半范数控制。第五批没有证明该 bump 界。

各分支的实际使用范围对齐：

- ST 的原态谱、正间隙 raw body OS 范数全部不需要 M。
- RW 的加权特征相位比较、同一确定 Z 的特征 Ward 等价不需要 M。一般固定多项式层级使用 M 与准确的确定性 Gaussian subtraction。原投影张量的二外腿 centered comparison 是无需 M 的特殊情形，源清单保留了这个例外；报告没有把它扩大到任意阶。
- PI 的特征插入与准确分离配对不需要 M，固定多项式混合响应需要 M。
- AC 的得分、流、全部固定 Lp 位移、原自旋端点耦合及有限联合特征比较不需要 M。一般固定多项式跨时间传递继续需要 M；无条件二场跨时间估计有自己的原场二阶预算，未被汇总成无条件全阶定理。

这里的 Lp 差估计与场自身 Lp 统一有界是不同命题，汇总中没有混同。

## 3. 保留场权重与 H 的使用范围

RW 的 \bar q 是原条件方差 V 的确定性期望，特征桥保留 e^{+\bar q/2}。报告 B5.5 与接续 (11.7) 的符号、raw a^{-3/2} 应力权重及误差
$$
b_a²a^{-7/2}+|b_a|³a^{-9/2}
$$
与主稿一致。使用的是 centered V−\bar q 的固定阶原态矩，不是 raw 应力高阶矩，不是变形后测度下的新估计。

任意有界 O-record H_a 的许可仅在 tensor bridge 中。报告 §3.3 与接续 (11.8) 明确不把它附加到实际 plaquette loop identity，因为微观置换也会作用于 H_a。PI 的一次投影可以附加当步的 retained multiplier，但整个任意颜色序列不保留同一个任意 H；接续 (11.10) 已明确排除。

多项式正常积的 pair block 是 centered V−\bar q，三阶及以上 Bernoulli cumulants 保留。汇总正确区分：

1. 整个固定阶层级通过有界有限三角配对变换等价；
2. 单独一个未知高阶 raw 应力响应不能删除其未知低阶收缩；
3. e^{\bar q/2} 趋于一并不单独授权删除它与未知 raw response 的乘积；
4. 整项 Ward vanishing 的等价只需这个因子上下有界，因而不必先证明各个 raw response 有界。

当前方程 B5.6／(11.9) 的原 retained law、明确 Ψ 与同一 \widehat T^0 保持不变。一个有限非零 Z_T 必须对全部固定 h,f 统一；该 vanishing 及幅度均未证明。

## 4. 增长投影的有限尺度条件已补明

本次发现的唯一摘要遗漏出现在报告 B5.7 与接续 (11.10)：初稿展示一般 n 的预算时，没有同时重复主稿 PI20 的有限尺度条件。虽然随后的 κ 窗口已自动满足这些条件，孤立阅读公式仍可能被理解为任意有限尺度及任意 n 均可使用。

已请 root 补明，并实际读回确认两处现在都明确要求
$$
a(\rho_0+n)\le1,\qquad
|b_a|(\rho_0+n)^3\le1.
$$
两处也都在增长窗口后说明：在充分小 a，这些有限尺度条件自动满足。此修订不改变任何已证不等式或 mesh power。

其余 PI 量词一致：

- 支持半径每步至多增加一圈 NN collar，sup norm 不增长；
- 真实中心、保色反射与有限 coset 数目保留；
- 预算是
  $$
  (1+n)^{17/2}|b_a|a^{-3/2}\sqrt{\log(2/a)}
  +(1+n)^7b_a²a^{-3};
  $$
- \(n_a=O(a^{-\kappa})\)、\(0\le\kappa<(3-2\Delta)/17\) 是充分的联合网格／次数窗口；
- \(\kappa=1/20\) 可以用于所要求的整个开指数区间，但常数不被宣称对被排除的 \(\Delta=1\) 端点统一；
- 准确分离配对使用完整原自旋支持的 NN graph distance 大于两侧次数之和，不能换成未注明常数的其他距离；
- 反射可以换色，此时两侧投影序列相应改变，准确配对仍适用；
- 分离 OS 范数在允许范围内相等，没有自动减小；
- 固定网格先取无穷次数再与网格极限交换，没有获得许可。

准确分离等式用于有限局部观测量或固定网格下的紧支源。它没有被扩张为任意非紧支 Schwartz 源的逐配置分离恒等式。

## 5. 谱量级没有被扩大

ST 的对象仍是原 plaquette shear \(q_{12}\) 及同中心的 \(Q^0_{12}=-\beta_cq_{12}/2\)。新的第三法向结果没有被替换成完整张量所有分量的额外 OS 定理。

报告、README 和接续都保持已证的三个量级：
$$
\sigma_0([1-\varepsilon,1])\le C\varepsilon³,
\qquad
\Sigma\{1-\lambda\le\varepsilon,\ |p|\le\varepsilon\}
\le C\varepsilon⁵,
$$
$$
\|q_{12}(h_R)\|_{\theta_3}²\le C_hR
$$
并在第三个式子中保留固定光滑紧支 raw profile 的严格正法向物理间隙。

cube-center 平均后的测度乘数是 \((1+\lambda)^2/4\)，尾起点从四变五；最后准确返回原规范 \sigma_0。汇总没有选择未定义的 sharp p=0 OS 向量。先用对角 RP 得到特定 ordinary covariance 不等式，再对该量使用坐标 RP，未被描述为直接相乘两个 OS 形式。

原态有限逆三次矩仍未证明。当前只有所有 \(0\le q<3\) 的逆矩以及对数边界模连续率。下列命题在汇总中均保持开放：

- 任意 profile 的无对数第三法向 Dirichlet 乘子界；
- 四次轴质量；
- 六次联合质量；
- raw body 的 O(1) 平方 OS 范数；
- 同一非零应力幅度。

五次质量上界没有被称为范数发散下界。密度 \(c\delta²d\delta\) 只是标量不等式的饱和校准，不是原 Ising 谱反例。小 \varepsilon kernel 下界先限定到 \(0<\varepsilon\le1/2\)，再由统一有限总质量扩区间的最终修订，报告与源清单均准确记录。

## 6. 辅助流的有限时间和有限核范围

AC 汇总保留同一个真实有限秩 M_a 和完整非线性速度
\(\dot\phi=M_a(C\phi-\tanh\phi)\)。
源速度次序是
\(-b_a r(M_aCf_a)\)，报告与接续都没有换成 CM。

辅助场的时间一致 sup 位移与原自旋的每个端点位移分开：
$$
\|\sup_{|s|\le T}|Y_s-Y_0|\|_p
\le CT|b_a|a^{-3/2},
$$
$$
\|\Phi_s-\Phi_0\|_p
\le C(1+T)|b_a|a^{-3/2}\quad(|s|\le T).
$$
原自旋阈值路径没有被赋予额外的 uniform-in-time sup 范数。增长时间窗口仍为
\((1+T_a)a^{3/2-\Delta}\to0\)。

严格得分 contact gap 来自辅助独立顶点 Gaussian 的高 Hermite 分量；汇总明确不借目标非 Gaussian 性。它只给初速度的正归一化方差，未被扩大成有限时间位移下界、临界自旋质量隙或 shear 空间谱质量隙。

最终 AC28a–c 已包含在本批独审与报告中：Gaussian block 使用原无限核的限制
\(\begin{pmatrix}B_{II}&I\\I&C_{II}\end{pmatrix}\)，外部线性系数的远自旋贡献准确抵消，因此原自旋更新只读取 I 与 NN collar。\(K_s^*=K_{-s}\) 和时间对称平均的可逆性已证；投影核的半群性质没有被宣布。完整作用量保测流的宏观作用趋于恒等，因此报告没有把它识别为待构造的有限几何输运。

## 7. 来源、检查和完整题面

源清单对 peer 的采用范围清楚：

- even-moment-response 的 EM10–EM21 归属于 unit 3.3.5；本批新增的是同一 raw stress 权重下的应用及接口；
- 两份辅助原稿的精确表示、逆核、条件法则与 IBP 继续保留原来源；
- contact-law-response 只采用并自足重建其 elementary FKG oscillation estimate，不导入其他 raw、动态或变形态结论；
- nonlinear-prediction-response 仅为范围筛查，无定理被采用；
- 一次分离接触的既有机制准确链接 slow-spectrum-response.md 的 SS47–SS49，已修正此前不存在的文件名；
- primary current／Lebowitz 使用有限零场铁磁图范围，没有把四维 triviality 结论外推到三维。

本次只读核对了源清单的 25 个本 unit 既有输入、新主稿、独审与检查路径，均实际存在。两组新检查 JSON 的范围和数目与报告对应：retained 条件 partition 为 1024，带权记录为 64，二腿 contact 为 15；shear geometry 为 288／16／15／6。源清单明确每组运行一次及其有限代数范围。本次没有运行这些脚本，也没有把路径核对当作临界证明。

README、报告及接续末节均保留完整原题：存在固定 c 与 \Delta；全部实网格的 S′ law 和全部 Schwartz 混合矩；非零非 Gaussian 性；scalar OS 包括聚类；分离核正则与规范二点；全部有限可容许 Möbius 变换，尤其 SCT。统一 Z_T、同一张量的迹／Weyl、canonical contacts 与三个有符号 SCT 壳投影继续开放。

当前汇总不含未经证明的完整共形极限或针对原题的严格反例声明。上述有限尺度前提补明后，没有发现尚待修订的跨文件范围问题。

