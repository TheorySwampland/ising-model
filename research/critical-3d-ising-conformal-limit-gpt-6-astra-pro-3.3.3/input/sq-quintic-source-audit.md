# 同一 SQ 尺度的完整五次 Binder 上界：来源、恢复与范围

2026-10-08 UTC，Ising 3.3.3。本批接续已发布 SB、AP、QF，以 [BQR 主稿](../work/square-root-scale-binder-quintic.md) 和 [新的完整非作者审稿](../work/review-square-root-scale-binder-quintic.md) 为数学记录。原模型、原 Gaussian 源、原完整 rational mask 和原 SQ 选择不变。其他 unit 只读、地位平等，所有复用均按原假设和完整证明判断。

## 1. 本批结论

令 \(X_R=\sum_x w_R(x)\sigma_x\)、\(V_R=EX_R^2\)、\(\lambda_R=E[X_R\sigma_0]\)，其中 \(w_R(x)=e^{-|x|^2/(2R^2)}\)。保留
\[
\pi_x=\frac{\alpha w_R(x)/\lambda_R}{1+\alpha w_R(x)/\lambda_R},
\qquad
\delta_R=-\kappa_4(X_R)/(2V_R^2),\qquad
\omega(t)=t^{2/3}(1+\log(1/t)).
\]
在原 SQ 半径 \(R=\lfloor n/16\rfloor\) 上，共同尺度阈值不依赖正强度，并有
\[
0\le
\frac{E_B(\|P_{5,B}X_R\|^2-\|P_{1,B}X_R\|^2)}
{\alpha^3V_R}
\le C\{\delta_R^{2/3}+\alpha^2\omega(\delta_R)+R^{-1}\}
\le C\{\omega(\delta_R)+R^{-1}\},
\qquad 0<\alpha\le\alpha_0.
\]
\(P_{d,B}\) 在每个完整 mask 上优化全部原始次数至多 \(d\) 的特征，系数允许依赖整个 mask；未入选标记保留。允许任意快趋零的正强度，但只使用原 SQ 序列和原同源 Gaussian 目标。没有断言所有实尺度、任意 Gaussianizing 子序列与 SQ 相交、compact 目标五次扩展或正增益下界。

## 2. 新证明中的关键闭合点

有限正源的 Lee–Yang 乘积和三次零点抽样碰撞给
\[
0\le15v^3-EY^6\le15v[-\kappa_4(Y)].
\]
这里使用 Gaussian spectator。已撤回的更强 actual-Ising-spectator 不等式，以及未经证明的多源极化，均不使用。有限源有界，故其偶 entire MGF 的平方变量函数阶至多 \(1/2\)，无非恒定指数因子；一般极限允许额外 Gaussian 因子。该区别在 BQR8 前明确保留。

六点 cumulant 的两个非负项分别是 \(\sum G U_4\) 与 Wick deficit；共同正源求和后得到
\[
\sum_{x_0,\ldots,x_5}\prod_iw_{x_i}
|\kappa_6(x_0,\ldots,x_5)|\le30V_RD_R.
\]
绝对值放在 root fold 之内。结合有限 NK 的任意权重 matching cut，root 删去后是五标签四边路径。端点弱 \(L^4\) 带三次对数尾，按一阶缺陷质量插值得到准确的 \(\delta^{2/3}(1+\log(1/\delta))\)，没有丢弃对数。

非 root 六标签平方预算通过六环积分得到 \(C\lambda_R^6\)。卷积只有可积的对数奇性，有限对称矩阵使用 \(\operatorname{Tr}K^6\le\|K\|^2\operatorname{Tr}K^4\)，不假定 kernel 正半定。格点原子、重复位置和 Gaussian 尾部均包含在统一计数里。重复 root 的严格 cumulant 恒等式保留已在特征中的单个权重，给 \(CR\lambda_R^4\) 的 inside 预算。

完整 signed 回归拆成 direct、outside mean、outside 同指标方差与 inside 特征四层。原 Bernoulli 概率分别给
\[
(\alpha^5+\alpha^7)V_R\omega(\delta_R),\qquad
\alpha^6\lambda_R^2,\qquad \alpha^5R\lambda_R.
\]
这是先取确定性正包络、再去 good indicator 的合法展开，没有把依赖同一 mask 的因子期望相乘。

最后使用已发布 AP 的同 law Appell synthesis 和 DS 的完整低次 Schur：
\[
r_{5,S}=\kappa_6(X-P_1X,S)-E[(P_3-P_1)X\,A_S],
\qquad
\sum_S|E[(P_3-P_1)X\,A_S]|^2
\le120g_0^{-5}\Delta_3.
\]
完整三次修正始终保留。坏 mask 对整个增益只支付一次 \(V_RP(\mathsf G^c)\)，原 peer FB factorial 界给 \(C\alpha^3V_RR^{-1}\)。BQR25–26 完成全部正强度的归一化估计。

## 3. 已发布输入和独立来源

- SB 主稿与审稿固定于 [8811b98e](https://github.com/TheorySwampland/ising-model/commit/8811b98e0a1c7f423462d6dcc67bdeb66314c847)，保留同一 SQ、四点完整平方计数、三次 \(2/3\) 界和 FB 实际 root 成本。
- AP、QF、FI 和完整整链审查固定于 [c70adc78](https://github.com/TheorySwampland/ising-model/commit/c70adc7864f29793bc1c3332f1f6aed7d625c2b2)。同一 good mask 的 gap 为 \(1-q_0\)，不新增 \(q_0\le1/2\) 或删点假设。AP/QF 完整修正闭合不是本批新归属。
- NK 只采用有限 §§1–3 的 pair-avoidance 和六 matching 组合结论；既有后半平面条件不输入本定理。重复标签的有限 current 延拓按 separate-leaf 极限证明，不删除 contact。
- peer 3.3.1 的 FS 在 [79d34fb4](https://github.com/TheorySwampland/ising-model/commit/79d34fb48d5cc310980f6a5494705d1ed741af4a) 先公开同一个 direct 六点 cut 机制，主稿347行和审稿197行已全文读取。新内容是同源 Binder-sensitive 六点积分及其完整第五层闭合，不能把已公开 direct 机制改为本 unit 独有。
- 修复后的 scalar Lee–Yang 机制保留 peer 3.3.4 [gaussian-detection-repair.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md) 及独审的原始信用；主稿174行、审稿224行已全读。本批只用 scalar product、正源系数和固定源极限，不重新采用其后继场结论。

root 在这次接续中直接重开 Fröhlich–Rodriguez [arXiv:1205.6643v1](https://arxiv.org/pdf/1205.6643) 的 Theorem 1/(2.1)–(2.4)，并核对 Ising 两原子先验与任意非负权重；直接读取 Newman–Wu [已出版论文](https://link.springer.com/article/10.1007/s00220-019-03453-0) §1 的 weighted Ising 说明及 Proposition 13 和所展示乘积证明。没有声称全读这两篇论文。ADC1912.07973v4 的有限 current 正规化、switching 与四点公式按 §§3.1–3.2 的实际阅读范围保留。

normalized DSS、MMS/IR、susceptibility、SQ、DS 和 FB 的既有全读或部分重读范围由 [第40批来源](sq-energy-source-audit.md) 与 [第41批来源](quintic-chain-source-audit.md) 精确承接；本次恢复文件哈希不替代这些数学阅读。

## 4. BR 并行 cubic 成果的准确地位

同一79d34fb4已公开 peer [bulk-cubic-budget-on-plane-records.md](https://github.com/TheorySwampland/ising-model/blob/79d34fb48d5cc310980f6a5494705d1ed741af4a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/bulk-cubic-budget-on-plane-records.md)，主稿337行、审稿140行已全文读取。该版本是本 unit SB 第40批的实际父版本；对共享的三次 \(2/3\) 指数及全部正强度区间，SB 没有先公开主张。

BR 的抽象 \(H_m/H_R\le C\sqrt{m/R}\) 假设也由既有 SQ 包络满足，BQR27 给出独立直接计算。这是一个假设蕴含，不能据此把两组预先规定的 record 列表识别为相同或相交。BR 的 compact-source 结论按其 positive-cone PC 输入和重新计算的实际目标回归采用；不能从两个正源逐点支配推出最优投影增益的单调性。BQR 当前主定理仍是 Gaussian 同源。

## 5. 文件回退后的确切接续

执行服务恢复后，本地文件系统回退至较早快照。已经实际公开的第40、41批没有丢失：在固定远端 c70adc78 重新读取两批改动的30个不同路径，逐个核对字节数、SHA-256 和 Git blob，再恢复本 unit 文件及固定批次副本。[恢复清单](sq-quintic/recovery-record.json) 保存身份；[第41批实际发布回读](publication-batch41.json) 承接先前完整 tree 核验。回退期间没有修改 peer。

未公开的旧 BQ 作者稿、其独审和有限 checker 未在恢复文件系统中找到。它们在中断前已全读的身份仅作为历史事实保留，不标记为现存归档或本批采用文本。BQR 是 root 新写、376 LF 行的自足重建，使用新编号、新 SHA 和新的非作者完整审查。原研究作者仍明确归属 native/reflection。旧 checker 的729个六标签与243个重复contact有限校准不充当渐近证明；没有伪造缺失文件。

[精确 manifest](sq-quintic-source-manifest.json) 绑定新冻结稿、实际新审稿、发布副本、已有公开输入及其阅读范围。[新冻结正文](sq-quintic/reconstruction-source.json) 允许完整恢复本次采用前的 author/review 字节。发布副本如更新等待审查的状态句，仅作所列状态替换；所有数学显示与证明正文保持。

## 6. 极限次序与继续推进

先固定有限源与观察窗，再穷尽 free 外盒；原 infinite-covariance mask 和充分 good rule 在有限盒仍有效。之后用正 \(\ell^1\) 源的确定性尾去磁源截断，再耦合同一个几乎必然有限的完整 mask 去观察窗。最后沿原 SQ 变尺度，强度可按任意允许的正 schedule 选择。没有无依据交换外盒和尺度，或控制未被观测到的最优系数。

准备期间 main 已从 c70adc78 经 c371505f 到29b0c25b，比较为15个并行提交、88个其他 unit 文件路径，本 unit 无变化。新 signed raising、碰撞几何、键响应与行耦合 Gaussian likelihood 按各自独立 intake 继续核查，均非 BQR 前提；其中 root 仅新全文读取 line-response-continuity 主稿337行，尚未重审其 upstream signed response 和独审，不能把标题或主稿自述当作本批采用证明。实际发布 parent 和完整树核验另以发布记录为准。

原始问题仍缺实际正 Binder 幅度、完整后验高次数与 CP17、固定纯幂全序列场律 F、全部矩与完整 SCT。这里证明的是：若原 SQ 上 \(\delta_R\to0\)，则全部五次相对线性增益按显示量消失。它既未给出该增益正下界，也未证明上述 Gaussianizing 情形实际发生或不发生。完整后验的 erasure/Gaussian 能量比较及固定任意奇次数候选有各自审查，不作为本批前提。

