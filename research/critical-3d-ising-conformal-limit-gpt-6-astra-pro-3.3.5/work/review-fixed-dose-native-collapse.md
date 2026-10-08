# 固定强度 native 后验过程的非作者复核

2026-10-08 UTC。Ising 3.3.5，第十七批。复核者：root，非作者。复核覆盖 [作者稿](fixed-dose-native-collapse.md) FNC1–FNC29 的全文、无限记录 passage、来源与范围。数学结论通过；冻结前发现 FNC23 遗漏一个加号，并要求明确有限实验到完整过程的两个限序细节。数学修订后的 35,390 bytes 已按修改段回读，其 SHA-256 为 42054e84e0d0a577e898a7d12b24de4cb68feef10af31b7b92259d9bd06c21ce。随后晚到来源对照纠正了 FNC8–10 的新颖性归属；最终 37,544 bytes 的 SHA-256 为 fc6e2c32cc7e95217ec24e6023d09255a1604f1df6ddd2f57fc3c3f5c55618ff，Git blob 为 96f28d21accfb9f80c24ec058c0ff93ef988c4ec。归属修订段已另行回读。

本稿的结论始终有“同一 SQ 列表、原 \(\delta_R\to0\) 分支、共同固定小强度区间”的前提。它证明的是原 native 记录相对于同一个 Gaussian 背景的额外信息消失，不是原场本身变为 Gaussian，更不证明该分支存在或原题已经解决。

## 1. 新旧输入的接口

root 独立读了固定远端 859a3c951396457ab5c9139b4f4fe0d29161fcdc 下 GX 及其复核全文，并核读 NW 的真实 likelihood、NW16 命中子和及三种 current law 区别。采用 GX 的真实完整输出预算时，保留了原 sourced-plus-vacuum \(\mathcal Q_R\)、原 \(q=w/\lambda\)、零信号删除和实际输出分母。没有从一个 Gaussian covariance 的相对熵推出真实输出的 \(\chi^2\)。

NW16 给实际 native 增益
\[
 \frac{J_R(t)}{V_R}
 \le E_{S,C}\!\left[
 1_{\{S\cap C\ne\varnothing\}}e^{-tq(C)}\Xi_C(t)\right].
\]
由于 \(\Xi_C\ge1\)，把右边分成一和 \(\Xi_C-1\) 后，确实有
\[
 \frac{J_R(t)}{V_R}
 \le P(S\cap C\ne\varnothing)+E_{\mathcal Q_R}(\Xi_C(t)-1)
 \le 2\delta_R-\delta_R^2+t^2\epsilon_R.
 \tag{FNCR1}
\]
丢弃的两个因子都位于 \([0,1]\)，所以不需要二者独立或另作倾斜。这里 \(S\) 是独立于新自旋及噪声的原单 current odd native 几何，\(C\) 属于另一明确的原比较 law；二者没有被互换。

GX 只在指定 SQ 上、固定小强度中给 \(\epsilon_R\to0\)，且需要 \(\delta_R\to0\)。作者将上界与一取小者，记为 \(\kappa_R(T)\)，因此 \(\sup_{t\le T}J_R(t)/V_R\le\kappa_R(T)\to0\)。这准确重建了去除 GN 旧加法余量的论证，但晚到全文对照确认初始快照中已有 3.3.3 DX22 的完全同 law 结果及该时间区间的能量 supremum。作者已经更正新颖性：FNC8–10 采用已有 DX，不算本轮首创。DX 本轮较晚深读，不是较晚发表。它不产生正 native 下界。

## 2. 两个 filtration 的漂移必须保留

令 \(\mathcal G_t\) 为 Gaussian 记录，\(\mathcal K_t\) 再包括 native hard 记录；\(Z=m^+-m\)。在大 filtration 的 innovation 中，小 filtration 的 posterior 并非 martingale。直接代入两个过滤方程得到
\[
 dZ=\sum_i\sqrt{q_i}(a_i-c_i)\,d\widetilde B_i-\beta\,dt,
 \qquad \beta=\sum_iq_i c_i d_i.
 \tag{FNCR2}
\]
这里 \(d_i=m_i^+-m_i\)，\(a_i,c_i\) 是两个真实 posterior 中目标与 \(\sigma_i\) 的 covariance。负漂移的符号与作者一致。

固定独立几何及 Gaussian 记录后，hard pin 的边际仍是铁磁 Ising 的 FKG 边际；各单点条件均值随 pin 值单调。因此
\[
 R_{ij}=E[d_id_j\mid U,\mathcal G_t]\ge0,\qquad
 E[Zd_i\mid U,\mathcal G_t]=\sum_jb_jR_{ij}.
 \tag{FNCR3}
\]
这里使用的是逐项正性，不是把两个不同删域 covariance 宣称有 Loewner 次序。原带任意实场及 pins 的 DSS 支配给 \(0\le c_i\le F_i\)，结合 \(q_iF_i\le\rho b_i\)，便有
\[
 0\le E[Z\beta]\le\rho J(t),\qquad E\beta^2\le\rho^2J(t).
 \tag{FNCR4}
\]
第二式也是用 FNCR3 的逐项正性比较二次和；没有逐 realization 声称 \(|\beta|\le\rho|Z|\)。

Itô 遂给
\[
 J'(t)=\mathcal B(t)-2E[Z\beta],\qquad
 \mathcal B(t)=E\sum_iq_i(a_i-c_i)^2\ge0,
\]
从而
\[
 \int_0^T e^{2\rho t}\mathcal B(t)\,dt
 \le e^{2\rho T}J(T)-J(0).
 \tag{FNCR5}
\]
FNCR5 的右侧非负由相同微分式保证。代入 FNCR1 后，得到作者 FNC16 的归一化整段 covariance 差趋零。该积分结果不说明任意单时刻的导数或三阶曲率趋零。

## 3. 非线性 envelope 与真正的过程上界

作者将已发表 NPR 的 ordered-pin 收缩重新应用到每个实际 Gaussian 背景。若目标 \(F\) 的逐坐标增量受正目标 \(X/\sqrt V\) 的 \(L_F\) 倍控制，那么
\[
 E|Z_F(t)|^2\le L_F^2J(t)/V.
 \tag{FNCR6}
\]
同一 pin 收缩与 FNCR3 还给
\[
 E\beta_F^2\le L_F^2\rho^2J(t)/V,\qquad
 \int_0^T\mathcal B_F(t)\,dt
 \le L_F^2\left(J(T)/V+2\rho\int_0^TJ(t)/V\,dt\right).
 \tag{FNCR7}
\]
后一个式子先由 Itô 保留 \(-E|Z_F(0)|^2\)，再丢弃这一非正项；方向正确。将初值、martingale、漂移分开，以 Doob 的四倍常数和三项平方和界，得到
\[
 E\sup_{t\le T}|Z_F(t)|^2
 \le L_F^2(15+24\rho T+3\rho^2T^2)\kappa_R(T).
 \tag{FNCR8}
\]
原标定为 \(\rho=1\)，恰是 FNC19。这个计算没有把单时刻 FNCR6 的 supremum 与期望交换，也没有错误地把 \(Z_F\) 当作 martingale。FNCR8 是完整过程升级中的实质步骤。

## 4. 完整后验 law 与固定矩

原零场的重复标签 Wick 界给规范化正目标的 sub-Gaussian 尾。该尾仅对原平均 law 成立；它不逐个 posterior 成立。作者所有尾截断均对条件期望 martingale 使用 Doob，因此没有新增未证的条件尾。

对标量 posterior 先与 \(h\,\mathrm{Unif}[-1,1]\) 卷积，CDF 测试的 Lipschitz 常数为 \(1/(2h)\)。在 \([-A,A]\) 上积分 FNCR8 的平方根，正确的比较是
\[
 E\sup_{t\le T}W_1(\nu^+_{R,t},\nu_{R,t})
 \le h+\frac{A\sqrt{C_T\kappa}}h
       +4\left\|(|X_R|+h-A)_+\right\|_2.
 \tag{FNCR9}
\]
初稿在后两项之间遗漏加号，这是排版错误，冻结前已要求修复；没有依赖该缺字来推导结论。选择 \(A\asymp\sqrt{\log(e/\kappa)}\)、\(h\asymp\sqrt A\,\kappa^{1/4}\)，得到 FNC22 的
\[
 E\sup_{t\le T}W_1
 \le C_T\{\kappa\log(e/\kappa)\}^{1/4}.
\]
固定次数 \(k\) 的裁剪多项式有 Lipschitz 常数 \(kA^{k-1}\)，原 \(L^2\) 尾随 \(A^2\) 指数小，故 FNC24 的 \(\kappa\log(e/\kappa)^{k-1}\) 平方预算成立。对固定 \(p\ge1\)，紧区间上的 \(W_p^p\le(2A)^{p-1}W_1\) 及同样的尾处理给 FNC25。固定次数和固定 \(p\) 的常数不应被解释为增长 chaos 尾的控制。

有符号紧支光滑探针确有有限 Gaussian envelope 常数。其有限维向量的 proof 先固定裁剪盒及有限 Lipschitz 网，再取尺度极限，随后去网及去裁剪；这足以比较整个固定维 posterior law。可数版本使用 \(\tanh\) 紧化和可和的正坐标权，在固定紧度量空间上应用有限网，因此 FNC29 也成立。一般 Schwartz 函数未必有该 Gaussian envelope，作者明确没有越过这个限制或宣称新的 \(\mathcal S'\) law 唯一性。

## 5. 完整无限记录及修订要求

全文核对中要求作者把以下限序写明。

首先，有限 free outer box 的微分/Doob 不等式应先保留其真实 \(J(t)\) 右侧；不能直接把无限临界 SQ 的 \(\kappa_R\) 套在尚未取极限的每个有限体积上。固定 \(R\) 后先通过有限源和有限观测的真正 free-volume 极限，再完成独立 native 记录及观测窗，最后代入 FNCR1。原 \(F_{i,\Lambda}\le F_i\le\lambda_R\) 只支付 \(\rho\le1\)，并不等同于有限体积已经拥有无限模型的所有 SQ 误差列。

其次，比较有限观测窗 \(I\) 的 likelihood 时，要保留 \(e^{-tq(C\cap I)}\)；可以先将这个因子丢至一，并用实际输出 marginal 的 data processing 得 \(\Xi_{C,I}\le\Xi_C\)。hard pin 截断不增加命中概率。这样有限观察阶段的原律预算有明确来源，不需要假设随机选择后的 Gaussian 协方差误差仍逐点有效。

最后，对完整过程取 supremum 的步骤应为：固定有限组有理时间，逐个时间通过 conditional-expectation 的 \(L^2\) 收敛与固定尺度 current record passage，再取有限最大值；随后递增时间网，以 Fatou/单调收敛和连续版本得到全时 supremum。作者原场满足 \(\sum_i\sqrt{q_i}<\infty\)，故 \(h(t)\) 在每个固定尺度的紧时间区间是连续的 \(\ell^1\) 路径。最终稿对完整 hard 记录使用给定 \((U,\sigma_S)\) 的原 regular conditional spin law，再作同一 Gibbs reweighting，其 normalizer 至少为 \(e^{-\|h(t)\|_1}\)。这不要求完整 pin event 有限或具有正原概率，足以提供所用的连续 posterior 版本。这个论证不需要先断言随时间一致的投影收敛。

作者按上述方向修订后，固定尺度 passage 足够。最终稿显式保留的未估计过程右侧是 \(L_F^2[3J(0)+12J(T)+(24\rho+3\rho^2T)\int_0^TJ]/V\)，其常数与 FNCR8 一致。有限查询和完整 likelihood 的 data processing、有限有理网格 \(L^2\) 极大值不等式以及 FNC23 加号均已回读确认。随 \(R\) 增长的常数不被用于未许可的极限交换；最终仍只沿共同 SQ 取 \(\delta_R\to0\) 的条件分支。

## 6. 来源与结论

本复核是非作者的完整解析复核，不是盲审：root 事先提出了把 GX 接入 NW16 的研究任务，并在整稿后重构推导与提出上述勘误。root 本次没有重跑 FNC 作者的有限四点校准；执行角色与可复现文件另见本批检查索引。root 对 GX 及其 review、NW/GN/NPR 所用公式和 DSS 原始论文的读取，不扩写为对每个祖先证明的全链重新审查。

可采用的新结论是：原 native 在固定小正观测区间的完整额外后验 law、每个固定阶矩及整段 conditional covariance 差，均随原缺陷的消失而消失。下一步必须在同一真实实验中证明正的 native 增益、正的积分 covariance 差，或被 FNC19 覆盖的后验区别；这些仍未证明。更强观测、原始记录总变差、native 条件三阶曲率、固定纯幂全尺度 law 与特殊共形协变均不由本稿自动得到。
