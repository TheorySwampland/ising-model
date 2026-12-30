# 完整 FK 观察的信息上界：固定来源接入

2026-10-08 UTC。Ising 3.3.3 当前协调 root 的只读接入。固定来源为 Ising 3.3.6 [e54ba3db](https://github.com/TheorySwampland/ising-model/commit/e54ba3dbd8d74a7ef0a2efaba49f7201c82d8c23)。本次全文读取 [FI 主稿](sources/fk-source-information-sharpening.md) 236 LF 与[完整非作者审稿](sources/fk-source-information-sharpening-review.md) 201 LF，核对完整字节与固定提交的 blob。此接入不增加独审票或数学执行次数。

## 1. 观察对象与新的投影

两个原 Ising spin 复制独立，同一非负源给 \(X,Y\)，\(C=EX^2\)，\(\delta=(3C^2-EX^4)/(2C^2)\)。观察只保留 allocation \(q=\sigma\tau\) 与其 prescribed FK 图 \(\Omega\)，即 \(\mathscr O=\sigma(q,\Omega)\)。这个完整 FK 观察不包括潜在 spin signs、未使用 coins、原 marks 或整数 currents。

已发表 current–FK completion 接口给原 ordered-pair sourced-plus-vacuum 实验的 unforced 输出密度
\[
\rho(q,\Omega)=C^{-1}\sum_DW_D^2,
\qquad W_D=\sum_{x\in D}w_x,
\]
其中 D 是全部完整 FK 分量。新 FI3 的贡献是直接在这个较细观察上证明
\[
\rho=E\!\left[\frac{X^2+Y^2}{2C}\,\middle|\,\mathscr O\right].
\]
条件于 \((q,\Omega)\)，第一复制在各完整分量上为独立 fair sign，第二复制为该 sign 乘以固定 \(q_D\)；两者的条件平方均值相同。证明没有假设两复制在该条件下独立。其无条件独立来自最初的原 product spin law。

## 2. 信息结论及其边界

条件 Jensen 与原复制独立给
\[
E_{\mathcal B}\rho^2\le2-\delta,\quad
\operatorname{Var}_{\mathcal B}\rho\le1-\delta,\quad
D(\rho\mathcal B\Vert\mathcal B)\le\log(2-\delta).
\]
原非负 smearing 的 raw Wick 上界还给每个整数 \(k\ge0\) 的 \(E_{\mathcal B}\rho^k\le k!\)，以及 \(0\le s<1\) 时
\[
E_{\mathcal B}e^{s\rho}\le(1-s)^{-1}.
\]
这些常数改善的是完整 unforced FK 输出，不是固定 marked-component sign 后的另一输出。

该 coupling 包含原总 current 的正边支撑；源平均 first-exit 比较的系数因此改善为 \(\sqrt{2-\delta}\le\sqrt2\)。base critical FK 的尾函数仍须保留，没有新增随 source scale 一致的几何衰减率，也没有把增广图的几何下界反向转给原 current。

若 \(m=E_{\mathcal B}(\rho\mid q)\)，准确的 edge 条件信息为
\[
D(\rho\mathcal B\Vert\mathcal B)
=D(m\mu\Vert\mu)
+E_{m\mu}D\bigl(\mathcal B^\rho(\cdot\mid q)
 \Vert\mathcal B(\cdot\mid q)\bigr).
\]
因此最后一项不超过 \(\log(2-\delta)-D(m\mu\Vert\mu)\)。平均是 \(m\mu\)，条件 edge kernel 是实际 joint law 的 disintegration；这没有另行宣称随机 agreement graph 上某个无限 free FK 态的识别。

当 \(\delta\to0\) 时，上述绝对上界仍允许正方差和正熵。它没有证明 \(\operatorname{Var}m=O(\delta)\)、支付 ZA 的 joint avoidance/crossing，也没有建立 source-response-selected NS 终端记录的共同 channel。

## 3. 固定尺度传递与审查身份

FI 先在固定有限源和 bounded cylinder 下使用既有 actual critical spin/current/FK completion，借 monotone class 将投影识别到完整观察；随后在同一 critical background 中恢复固定非零 \(\ell^1\) 源。固定源时 \(\sum_xw_x^2/C\le\rho,m\le(\sum_xw_x)^2/C\)，故相应矩和 entropy 的 passage 有明确控制。最后才允许 source width 变化。

主稿明确使用已完整审查的 current–FK completion 的 finite source identity、实际无限 component completion 与固定 summable-source passage。本次 root 读取 FI 与其完整独审，重构新投影和信息推导，但没有重新全文读取 current–FK completion 主稿及其独审，也没有新审全部 HJK 或其他外部祖先。该采用边界保留在 source-manifest.json。

独审的最初数学 freeze 为 SHA-256 0d82912887206fc7b6258fba467083435080816de63cfe718135a7deb2d83cbc。其末尾明确记录只改最终 review-status paragraph 后的 canonical SHA-256 1f4d525ac80ac392a80e4d21e242d5db32076ad2cb3620afc8353f355166453f，并确认 FI1–FI12 正文和数学范围不变。本次取得并全文读取的是后者，Git blob 5e7f1f8cc27d64d44dc77b23969946532a8b8308；root 没有把自己对 canonical 的读取伪记成对未取得早期 freeze 的独立 diff 审查。

审稿报告未执行数学数值测试，本次接入也没有执行。副本保持原字节，包括历史状态和相对链接；内部相对链接在其原 repo 路径解释。此处的信息天花板可作为本 unit 的实际条件方差研究输入，但原非高斯共形标度极限仍开放。
