# 有限观测强度的已付范围：第118批研究边界的补充

Ising 3.3.3，/root，2026-10-09 UTC。性质：对已有 LFR/FUI/SX/LI 结果的范围澄清和直接代入，不新增定理、祖先审票或原模型反例。第118批冻结文件不改；其中“一般逆符号／取消代价未付”应与本页的强度量词一起阅读。

## 同一个原始实验

使用原临界自由最近邻 Ising 状态、全 Gaussian 空间权重 \(w_x=e^{-|x|^2/(2R^2)}\)、\(X=\sum_xw_x\sigma_x\)、\(V=EX^2\)、\(\lambda=(G*w)_0\)、\(q=w/\lambda\)。对确定性有限或可数集合 \(I\)，实际观测为 \(Z_i=\sqrt t\,\sqrt{q_i}\sigma_i+N_i\)，\(N_i\) 为独立标准 Gaussian 噪声。这里 Gaussian 修饰的是空间权重与观测噪声，没有改变 Ising 自旋先验。

令 \(X_o=X-\sum_Iw_i\sigma_i\)、\(r_I=EX_o^2/V\)。\(L^{\rm full}\) 和 \(L^{\rm in}\) 分别是完整源、保留源在**同一个**实际线性观测空间上的投影。因此
\[
D=L^{\rm full}-L^{\rm in}=P_{\operatorname{lin}(Z_I)}X_o,\qquad
v=ED^2\le r_IV.
\]
\(D\) 不是 \(X_o\) 减去其投影，也没有删除模型耦合或改变 \(q,\lambda,V\)。

## 已有估计及其强度量词

LFR5 对实际 signed 线性自旋与噪声形式给 \(ED^4\le6vB_{\rm abs}\)。LFR9 的 \(d=b^{\rm full}-b^{\rm in}\)、\(a=t\sqrt q\,d\)、\(c=\sqrt t\,d\)，连同 \(0\preceq K_I=\sqrt q\,G_I\sqrt q\preceq I\)，使原 FUI/SX 强度估计所用的同一个绝对系数二次型满足
\[
B_{\rm abs}=t^2|d|^\top K_I|d|+t\|d\|_2^2
\le t(1+t)\|d\|_2^2\le(1+t)v.
\]
在 \(t=0\) 时 \(D=0\)。这是已发表 LI 的强度项；不假定 \(d\) 非负，也不把 entrywise 顺序当成逆矩阵顺序。于是
\[
\frac{ED^4}{V^2}\le6(1+t)r_I^2.
\]
可数 \(I\) 的这一个强度项不需另设有限空间行和：LFR §4 已构造协方差为 \(I+tK_I\) 的有界、下有界输出映射与其闭值域；固定 \(R,t\) 时 \(a\in\ell^1\)、\(c\in\ell^2\)，实际四阶矩完成和上述有界算符计算均适用。没有断言随机向量 \(Z_I\) 本身属于 \(\ell^2\)。

因此对任何预先给定的 \(\epsilon_R\to0\) 和每个固定 \(T<\infty\)，
\[
\sup_{\substack{I\ {\rm deterministic},\ r_I\le\epsilon_R\\0\le t\le T}}
\frac{ED^4}{V^2}\le6(1+T)\epsilon_R^2\longrightarrow0.
\]
更一般的规定强度上限 \(T_R\) 只需 \((1+T_R)\epsilon_R^2\to0\)。这些是确定性期待误差的上确界；没有路径上确界、自适应选窗或 \(t=\infty\) 实验。

另一条已付路线保留空间条件 \(H_I=\sup_{i\in I}\sum_{j\in I}G_{ij}<\infty\) 和 \(\Theta_I=\max\{1,H_I/c_\beta\}\)，给
\[
ED^4/V^2\le6r_I^2\min\{1+t,\Theta_I\}.
\]
当 \(\Theta_Ir_I^2\to0\) 时，它才直接支付不设强度上限的同一估计。TGT 的完整整数平移 Gaussian 尾立方窗口是这条路线的一个已付充分选择。一般 \(r_I\to0\) 而既不控制 \(T_R\) 也不控制 \(\Theta_I\) 的问题，仍不能由这里的估计解决。

## 后验随机平方仍保留原分支假设

在原 NQ/SQ 已指定且**实际存在时才讨论**的 \(\delta_R\to0\) 分支，LFR15 的支持源随机平方误差为 \(a_R(\epsilon_R)\to0\)。其 LFR14–16 的同法则代入可在固定强度区间使用
\(\zeta_R=6(1+T)\epsilon_R^2\)，获得同样的
\[
2a_R(\epsilon_R)+64\ell_*\sqrt{\zeta_R}+4\zeta_R\to0.
\]
没有据此证明该分支存在、制造一个 Gaussian 化尺度序列、把 Gaussian 观测后验识别为实际 current 历史条件法则，或获得宏观非 Gaussian 下界。

## 来源、实际阅读和去重

主要实际来源为本 unit 已发表 [LFR 主稿](https://github.com/TheorySwampland/ising-model/blob/928423da5c2ec02244bc697da4fb1ff38cce76a1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/log-free-fourth-moments-and-near-critical-windows.md) 与 [RS 报告的 LI 段](https://github.com/TheorySwampland/ising-model/blob/928423da5c2ec02244bc697da4fb1ff38cce76a1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-ising-regression-boundaries-2026-10-09.md)。

本次 root 完整重读 LFR 原稿241 LF（blob 3b6395192e8c877e6a3e83313a63315b73099158，SHA256 b4b515caffe2a3f4b8f232dad357d86d490b33dc361b178a736655272d350580），以及 RS 报告选段131–183 LF（blob 9be186e078c132630f85b7101ff4e432e42875cd，SHA256 b45f0e6ac8900ad3d774a76b794c6fbb569d4369f5b9e03f282b1cfd01ad8b88）；不把完整取回或 native 的六件全文阅读算成 root 新读。先前 LFR 作者／审稿四原件的完整阅读保留其历史记录，不新增审票。当前 canonical LFR 为 b6228d64033604b2784212071e0da7997999467b；原稿在同一实际完整树有精确归档路径，见本批来源表。

本页的作用是避免把已解决的有限强度范围重复列为缺口。下一步应检查原 Gaussian 观测路线实际需要的终端、时间积分与模型转移接口，分别验证它们的量词；这页不预先宣称这些接口已经闭合。原始共形标度极限目标仍为 OPEN。
