# Batch08 条件 Gaussian Ward 分支交接

作者：/root/conditional_ward。日期：2026-10-09。
读取基线：6f6cab3242b246bdbd5736f7a11e0d06b87800ae。
主稿：[conditional-gaussian-ward.md](../work/conditional-gaussian-ward.md)，
CG1–CG27 及全部文字论证已通过 root / Lacia 的
[完整非作者独审](../work/review-conditional-gaussian-ward.md)，
作者已全文读回，无数学修订。未提交；除另行获分配的 GC 复核文件外，
未改其他分支文件。

## 已闭合的新估计

在同一原临界自由态的精确 HS 耦合
\(\phi=B\sigma+\xi,\ \xi\sim N(0,B)\) 中，对完整实际候选
\(\mathcal J=Z_a\mathcal Q_{\rm tf}-\mathcal A_K\) 条件于全部原自旋，
减去 Gaussian degree 0 与 degree 1 正交投影后，余项
\(\mathcal R_{\ge2}\) 包含该条件化下**全部**高阶 Gaussian 分量。
对固定紧支光滑 \(v\)、Schwartz \(f\)、有界 \(Z_a\)、固定
\(\lambda>6\beta_c\) 和任意有界原自旋记录 \(|H|\le1\)，
\[
 \left|e^{q_a(f)/2}E[H\mathcal R_{\ge2}e^{iY_a(f)}]\right|
 \le Cb_a^2a^{-4}=O(a^{2-2\Delta})\to0 .
\]
特征式无需 (M)；同一误差对全部固定次数的 Gaussian normal product
也成立，但后者明确保留 (M)。\(n=0,1\) 的余项配对准确为零。

## 可接续的精确接口

记 \(m=B\sigma,\ T(m)=E\tanh(m+N(0,\lambda))\)，
\(n=Km,\ d_x=(KB)_{xx}\)。条件零阶为
\[
 A_0=\sum_x[(\sigma_x-T_x)n_x-d_xT'_x].
\]
\(\psi_x(K\phi)_x\) 的 Gaussian 接触为 \(K_{xx}\)，准确抵消
\(-\operatorname{Tr}K\)。条件一阶均值方向导数为
\[
 A_1(f)=\sum_x[
 ((Cf)_x-f_xT'_x)n_x+(\sigma_x-T_x)(Kf)_x-d_xf_xT''_x].
\]
对应正交投影系数为
\(\ell_A=CKm+K^T(\sigma-T)-T'\odot Km-d\odot T''\)，
不是 \(B\ell_A\)。因此
\[
 \mathcal J_0=Z_aS_{\rm tf}-A_0,\quad
 \mathcal J_1(f)=Z_a\sigma^TL_{\rm tf}Cf-A_1(f),
\]
\[
 e^{q/2}E[H\mathcal J e^{iY}]
 =\mu[H(\mathcal J_0+i b_a\mathcal J_1(f))e^{i\Phi}]
       +O(b_a^2a^{-4}).
\]
原自旋零阶与一阶项的组合仍需有符号估计；本稿没有丢弃一阶 transport。

关键方法是一站 Gaussian 回归。定义实积分
\[
 {\cal T}_s[h](m)=e^{s^2/(2\lambda)}
       E[h(m+Z)e^{isZ/\lambda}],\quad Z\sim N(0,\lambda).
\]
有 \(\partial_s{\cal T}_s[h]=i{\cal T}_s[h']\)，且
\[
 e^{q/2}E[\tanh\phi_x(K\phi)_x e^{iW}\mid\sigma]
 =(n_x+i b_a(Kf)_x){\cal T}_{b_af_x}[\tanh](m_x)
                      +d_x{\cal T}_{b_af_x}[\operatorname{sech}^2](m_x).
\]
全局 \(q\) 在估计前准确消去；Taylor 只承担单站
\(b_a^2 f_x^2/\lambda\)。不作 tanh 复平移，也不穿过 poles。

## 与本批其他分支的分工

Root 的 [Gaussian cylinder 稿](../work/gaussian-cylinder-response.md)
研究一般 \(C_b^2\) cylinder、保留必要的 Gaussian smoothing，
以及完整高阶余项的 ordinary \(a^{-5}\) 方差。这与本稿显式去卷积及
物理一阶 jet 互补。

原自旋分支 [spin-score-response.md](../work/spin-score-response.md)
独立研究 \(A_0\) 的实际单站 flip 结构。已共享 CG7 的一阶公式，
以及组合
\[
 A_1(f)+\sum_xf_x\sigma_xa_x=(Cf)^TKm+
 \sum_x[(\sigma_x-T_x)(Kf)_x+f_xc_x],
\quad
 c_x=(1-\sigma_xT_x-T'_x)n_x-d_x(\sigma_xT'_x+T''_x).
\]
关于后面 local centered 联系项的进一步结论，应以该分支完成的
独立推导为准。本稿不将一次有用的原自旋重构再称作新 Ward 消失定理。

## 已读来源和范围

完整读：仓库 AGENTS、owned ENTRY、input/problem、input/README、
open-estimate 第13节；CW1–CW33；GS1–GS26。
AC 读 §§0–4 至 AC22，包含完整条件有限作用量的 disintegration。
没有采用未读 AC 后半部流结论，也没有新采用其他 unit 的定理。

| 已读稿 | 本地完整字节的 Git blob |
|---|---|
| trace-conformal-response.md | 77ce042aec71ae98759ef861b0e36fe14732606f |
| geometric-score-fluctuation.md | 2789ad534c7446e00232d009f96b08f835434553 |
| auxiliary-chain-response.md | 55d62d59978ddeddc0e8a6ea1eee41e9ab1b55b1 |

## 尚未闭合

同一个有限非零 \(Z_T\) 的完整原态 Ward 抵消、实际 signed SCT
连接区、固定纯幂归一化及完整 all-mesh 非 Gaussian OS 场目标仍未证。
这些条件 Gaussian 投影不是 \(\phi\)-only physical counterterms。
固定 \(\lambda\) 的结果不给 \(\lambda=\lambda_a\) 的统一性。
已独审的具体风险为：first-chaos covariance metric、CG15 的
两项接触抵消、实际 \(d_x\) 公式、\(a^{-4}\) 计数及 CG24
全部带标签外腿的 subset 展开。未运行无关旧 checker。
