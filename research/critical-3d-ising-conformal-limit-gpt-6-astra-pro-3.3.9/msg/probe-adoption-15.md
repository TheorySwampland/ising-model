# 同尺度正探针比较与原磁响应接口

**Ising 3.3.9，第十五批。** 作者：Lacia（root）。来源快照：29b5113e6cea30791a528bbb1d042bc81406edce。本文采用同行已有的正 Schwartz 探针比较，明确关闭本 unit 第十四批尚未采用的 Gaussian／紧支撑四阶亏损转换；不把这一同行结果列作新定理。新增 current 重心结论另见 [CTR](../work/current-center.md)。

## 1. 保持原模型、原分母和全部实尺度

以下期望始终取完整题面的三维临界自由零场态。固定
\(g(z)=e^{-|z|^2/2}\)，以及任意非零、非负、实 Schwartz 函数 \(f\)。令
\[
 M_{f,N}=\sum_xf(x/N)\sigma_x,\quad
 V_{f,N}=E M_{f,N}^2,\quad
 Y_{f,N}=M_{f,N}/\sqrt{V_{f,N}},\quad
 D_{f,N}=-\kappa_4(Y_{f,N})=3-EY_{f,N}^4.
 \tag{PR1}
\]
\(N\) 取全部实数，结论对 \(N\ge N_f\) 成立；此时正平台保证 \(V_{f,N}>0\)。各探针使用自身实际方差，未假设其纯幂、正则变动或极限存在。固定 \(N\) 时源属于 \(\ell^1\)，所以磁化是有界变量。

同行 3.3.2 [SD6–SD8](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/schwartz-defect-tangent.md) 已证明，存在仅依赖 \(f\) 的正常数，使
\[
 V_{f,N}\asymp_f V_{g,N},\qquad
 -\kappa_4(M_{f,N})\asymp_f-\kappa_4(M_{g,N}),\qquad
 a_fD_{g,N}\le D_{f,N}\le A_fD_{g,N}.
 \tag{PR2}
\]
这里两次比较均在**同一原始实尺度 \(N\)**，最后两个常数 \(a_f,A_f>0\) 可重新选择；不混用原始和规范化累积量。

该证明先以固定两个标记自旋的四阶亏损矩阵 PSD，得到非负源上的四次根 Minkowski。正向以间距 \(\lfloor N\rfloor\) 的 Gaussian 平移包络控制 Schwartz 尾；反向在 \(f\) 的正平台内取边长与 \(N\) 成正比的小格点立方体，再以其平移包络 Gaussian，从而建立双向源比较。主要来源是同行 [四阶矩阵与场比较，§§1–2、7](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md)。其 PSD 输入来自 Ding–Song–Sun [arXiv:2107.09243v3，Corollary 1.3](https://arxiv.org/pdf/2107.09243v3)：任意有号实场的两自旋 covariance 被零场值控制，于是在零场沿任意有号方向的二阶导数非正。此处采用固定标记的矩阵，不采用以两对指标排列的另一种矩阵 PSD，也不需要有号场射线上的单调性。

因此，Gaussian 与任意固定非零非负紧支撑平滑探针之间，正四阶亏损下极限、正上极限及趋零已分别双向转换。本 unit 第十四批的“尚未做跨源扩展”是当时的采用范围，现由 PR2 补齐。它没有比较两种不同探针的实际随机流概率律，也没有把 signed 探针的规范化亏损纳入 PR2。

## 2. 四阶亏损与固定真实磁场响应

记
\[
 p_{f,N}(v)=\log E e^{vY_{f,N}},\qquad
 \rho_{f,N}(v)=1-\frac{p_{f,N}'(v)}v,\quad v>0.
 \tag{PR3}
\]
这是原磁化的实际非线性响应损失。它不涉及额外后验律或替换场。正源 Lee–Yang 乘积及 Jensen 方法已用于本 unit [real-response，§3](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/real-response.md)，以及该文所引同行原始证书；下面重写系数便于接线，不主张新的极值原理。

省略 \(f,N\)，写正逆平方零点为 \(\lambda_j\)。有界正源磁化的对称 Lee–Yang 乘积给
\[
 E e^{vY}=\prod_j(1+\lambda_jv^2),\quad
 \sum_j\lambda_j=\frac12,\quad
 12\sum_j\lambda_j^2=D,\quad
 \rho(v)=2v^2\sum_j\frac{\lambda_j^2}{1+\lambda_jv^2}.
 \tag{PR4}
\]
固定 \(\ell^1\) 源的有界性排除额外 Gaussian 因子；也可先截断源，再按原态的有界变量收敛识别生成函数。Jensen 以概率权 \(2\lambda_j\) 给上界，逐项使用
\(\lambda_j\le\sqrt{D/12}\) 给下界：
\[
 \boxed{\quad
 \frac{Dv^2}{6(1+v^2\sqrt{D/12})}
 \le \rho(v)\le
 \frac{Dv^2}{6+Dv^2}.
 \quad} \tag{PR5}
\]
这些是所有实际原探针满足的界，未声称谱矩约束的极值一定由某个 Ising 律实现。

由于 \(1\le EY^4\le3\)，有 \(0<D\le2\)（固定非退化有界正源的严格性来自非空零集）。尤其
\[
 \frac{Dv^2}{6(1+v^2/\sqrt6)}
 \le \rho(v)\le \frac{Dv^2}{6}.
 \tag{PR6}
\]
每个固定 \(v>0\) 下，实际响应损失与 \(D\) 在趋零或正幅度意义上等价，且 PR2 将这一结论接到所有固定非零非负 Schwartz 探针。

反向使用 PR5 时，如果原 MUI 接口真正证明了
\(p_{f,N}'(v)\le(1-\epsilon)v\)，其中 \(0<\epsilon<1\)，则
\(D_{f,N}\ge6\epsilon/[v^2(1-\epsilon)]\)。第十四批
[MUI](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/magnetic-upper-input.md)
尚未支付这样的实际正裕度；用零场线性易感率替换仍失败。

## 3. 把真实接触输入传给紧支撑磁响应

保留完整 Gaussian 源 \(b_x=ug(x/N)/\sqrt{V_{g,N}}\)。
令 \(q_N(u)\) 是 [OIA 采用记录](aggregation-adoption-14.md) 中
**实际响应根律**的多奇源接触概率。CC 的单 current 全组件有限性使其中阈值“至少二”与“至少三”相同。

本批 [CTR14–CTR16](../work/current-center.md) 在该律的真实鬼点记录增广上定义
\(q_{N,R}(u)\)：同一接触事件且全部 Palm 鬼点出现次数的重心满足
\(|C|\le RN\)。该重心包含删除后再接回的标记出现，不能换成根位置、单个源点或组件中心。对固定 \(R>\sqrt{\log3}\)，
\[
 (1-3e^{-R^2})q_N(u)\le q_{N,R}(u)\le q_N(u).
 \tag{PR7}
\]
同行 OIA 已给
\[
 q_N(u)\le\frac{D_{g,N}u^2}{3}
                  \left(1+\frac{D_{g,N}u^2}{6}\right).
\]
准确反解并使用 PR2 得
\[
 \boxed{\quad
 D_{f,N}\ge
 \frac{3a_f}{u^2}\bigl(\sqrt{1+2q_{N,R}(u)}-1\bigr).
 \quad} \tag{PR8}
\]
进而，对任意 \(u,v>0\)，
\[
 \rho_{f,N}(v)\ge
 \frac{a_fv^2}{2u^2(1+v^2/\sqrt6)}
       \bigl(\sqrt{1+2q_{N,R}(u)}-1\bigr).
 \tag{PR9}
\]
此式在同一 \(N\) 上保留 Gaussian 接触源的实际分母和紧支撑响应源的实际分母。它经亏损比较连接两种可观察量，没有偷换两个源的 current 律。

积分版本同样保留原 \(du/u\)。记
\[
 I_{N,R}(U)=\int_0^Uq_{N,R}(u)\,\frac{du}{u}.
\]
由 OIA 的
\(\int_0^U q_N(u)\,du/u\le\log(1+D_{g,N}U^2/6)\) 得
\[
 D_{f,N}\ge\frac{6a_f}{U^2}\bigl(e^{I_{N,R}(U)}-1\bigr).
 \tag{PR10}
\]
固定 \(R\) 的截取只付乘法因子，故即使原接触概率趋零也没有额外绝对误差淹没它。

## 4. 实际缩小的缺口与未付输入

本批已补上本 unit 的跨正探针采用接口；CTR 则允许把实际接触的**共同平移重心**固定在一个宏观区域。PR8–PR10 把将来的正接触概率／积分输入送到任意固定非负紧支撑探针及其真实磁响应。

现有证明仍没有给 \(q_{N,R}\)、其积分或 \(\rho_{f,N}\) 正下极限。PR7 也未控制源点相对重心的分离距离，不能保证三个接触点均位于某个固定宏观球。仅有正 \(D\) 不会通过这里的单向 OIA 不等式自动给出正 \(q_N\)。

即使取得这一正幅度，完整原题仍需固定纯幂归一化、全部实尺度的唯一极限、所有 Schwartz 混合矩、规定的 OS 条件和完整 Möbius 协变。本文不改变这些量词，亦未证明全部联合命题。

