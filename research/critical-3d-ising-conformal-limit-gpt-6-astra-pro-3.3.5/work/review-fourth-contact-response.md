# 独立复核：无残余尾前提的第四接触响应

日期：2026-10-08，Batch11。审阅者：slow_spectrum，与 [fourth-contact-response.md](fourth-contact-response.md) 的作者 root 不同。

全文读取 FC1–FC24、316 行、14,622 字节冻结稿：

- Git blob：6beefc171fb2ff941d287445b54eb0f9f05824d8。
- SHA256：297ad720e65e675fda600634f9959bb9227defeada1b042e1dd9be623a1424c1。

**结论：FC1–FC24 在主稿所述实际模型与归一化范围内通过。**
第四个 source derivative 确为含外部观测量的五变量 cumulant；
全部 \(6+3+4+1\) 接触分拆无漏项；
新的实际固定偶局部 \(L^p\) 界与二阶/确定性插值，足够给
\(O(N^{-1}\log(2+N))\) 的原态第四接触比较。
两个辅助概率校准也成立，分别界定 logarithmic loss 与有限实 tilt 的范围。
本次没有发现需修正的公式或量词。

## 1. 依赖、冻结来源与复核范围

新输入 [even-moment-response.md](even-moment-response.md) 已在本次由同一非作者
审阅者全文重算，冻结 blob
15b12eeb88d2fcd67d4b3a36eda922ee6b9a7141；
完整独审见 [review-even-moment-response.md](review-even-moment-response.md)。
尤其批准的是对实际十外邻接触函数的
\[
\|V_N-\mathbb EV_N\|_p
\le C\left(p/N+p^5/N^{3/2}\right),\qquad p\ge2,
\]
其中常数与 \(p,N\) 无关。只知道每个固定 \(p\) 有某个常数，不足以支持本稿
\(p\sim\log N\) 的选择；EM 的同一 Gaussian 多项式与 hypercontractivity 已补足这一点。

既有本单元来源在固定
41f8ddf40f30c53f0d0038459e74b143c112a009 的 tree 中逐项核对：

| 来源 | Blob | 当前核对范围 |
| --- | --- | --- |
| nonlinear-contact-response.md | d4138bc32479214632f4f02bba952ba580b17fae | NC1–NC18 的完整实际几何、条件生成式、累计量界；NC25–NC29 的第四分拆及有限 tilt 边界；没有宣称再次全审其余全链 |
| review-nonlinear-contact-response.md | 899e1d54fb5d463d7b68c3b1f1b9468596c4ed39 | 完整独审读取，特别是块几何、外部 measurability、五变量 total cumulance 与旧 UI 充分条件 |
| even-local-mixing.md | 5ee7447e324562e6ad079860b3a785d79717f777 | 完整主稿读取，批准既有 \(L^2\) 接触率与二、三响应率的适用范围 |
| review-even-local-mixing.md | 1bd118ad95a651d3a552a23cbc2637c2ce32a408 | 完整独审读取；不把其固定支撑常数当成增长支撑界 |

表内路径均在本单元 work/ 下。NC 的先前六自旋精确枚举没有重跑；
本次证明由下面的解析分拆逐项核对，不用旧计算输出替代新的无限状态估计。
Gaussian comparison 所用 primary 来源已在配套 EM 独审中亲自检查，
本稿的 cumulant、插值和两个校准均直接重算。

## 2. 实际 source 与 conditional contact

FC1 的 positive-edge coefficient 为
\[
g_{N,j}(x)=\tfrac12N^{-3/2}
\big[(Ph)_j(x/N)+(Ph)_j((x+e_j)/N)\big].
\]
这是中心对称 \(K_j\) 的两端锚点贡献之和，
没有再次对 outgoing coefficient 作一个不等价的 \(P\) 投影。

NC 选取的 period-twelve 相邻两点块有限且互不接 Hamiltonian 边。
每块触边数为 \(11\)，外邻为 \(10\) 个不同格点。
固定共同外部 \(\mathcal F_N\) 后，各块内变量条件独立，
source 外部部分为条件确定，因此
\[
\operatorname{Cov}(X_i,X_j\mid\mathcal F_N)
=\sum_e\operatorname{Cov}(P_{N,e}(h_i),P_{N,e}(h_j)\mid\mathcal F_N).
\]
FC2 对 \(V_{ij}\) 的定义与 EM24 完全相同。
每个 conditional covariance entry 都是十个外邻的固定 even function；
EM 的 \(d\le10\) 适用。精确中心化 \(A_{ij}=V_{ij}-EV_{ij}\) 没有引入
Taylor/Riemann deterministic remainder。

由 \(EX_i=0\)、conditional contraction 与绝对 Schwartz source 和，
\[
EM_i=0,\quad \|M_i\|_2\le C_i,\quad
\|M_i\|_\infty\le C_iN^{3/2}.
\]
最后一个界随 \(N\) 增长，主稿没有把它称为统一 moment theorem。

## 3. 比值导数与五变量 total cumulance

设
\[
Z(s,t)=\mathbb E\exp\{sF_N+\textstyle\sum_i t_iX_i\}.
\]
则
\[
\left.\partial_s\log Z(s,t)\right|_{s=0}
=\frac{\mathbb E[F_Ne^{\sum_i t_iX_i}]}
       {\mathbb E[e^{\sum_i t_iX_i}]}.
\]
因此再取四个不同 source derivative，得到的是
\(\kappa(F_N,X_1,X_2,X_3,X_4)\)，含五个变量。
FC3 的定义正确，也涵盖四个测试相同的情形；
形式上先使用四个独立参数，再令测试相同即可。
在每个固定 \(N\) 所有 source 均有界，故这些导数及交换期望合法；
没有从中推断与 \(N\) 交换的无限阶解析结论。

由于 \(F_N\) 在共同 \(\mathcal F_N\) 下确定，
任何把 \(F_N\) 与 source 放进同一非单点 conditional cumulant 的项都为零。
五标签 total cumulance 因而只剩 \(F_N\) 自成一块，
其余四个 source 标签按 partition 分配。扣除全 singleton 项后：

- 选择一个二块与两个 singleton：\(\binom42=6\) 项；
- 两个二块：\(3\) 项；
- 三块与一个 singleton：\(4\) 项；
- 一个四块：\(1\) 项。

所以 FC10 的 \(6+3+4+1\) 分拆是完备的。
每个插入标签恰出现一次，不额外乘排列阶乘。
整个推导保持同一外部 record；不同 conditioning 下的 contact 不能混入该公式。

## 4. 插值的准确指数及 logarithmic choice

令 \(q=p/(p-1)\)，\(p\ge2\)。对 \(2q\in[2,4]\)，
\[
\|M_i\|_{2q}
\le\|M_i\|_2^{1/q}\|M_i\|_\infty^{1-1/q}.
\]
因为 \(1-1/q=1/p\)，两个 residual 相乘的净幂为
\[
\|M_kM_l\|_q\le C_hN^{3/p}.
\]
这验证了 FC7 的指数，不需要 \(M_i\) 的任何统一第四矩。

Hölder 后是
\[
E|A_{ij}M_kM_l|
\le C_hN^{3/p}\left(p/N+p^5/N^{3/2}\right).
\]
主稿选择 \(p=\max(4,3\log(2+N))\) 时，
\[
3\log N/p\le1,\qquad N^{3/p}\le e,\qquad p\le C\ell_N.
\]
故 FC9 成立，常数独立于外部观测量与 \(N\)。
第二项相对第一项的比为 \(\ell_N^4/\sqrt N\)，
这个连续函数在 \(N\ge1\) 有有限最大值，所以可统一写 \(C\ell_N/N\)。
未优化 \(p=4\) 已给 \(N^{-1/4}\)，也说明新第四矩估计本身已跨过旧门槛。

## 5. 所有 cumulant 项的实际界

写 \(F_0=F_N-EF_N\)、\(A=A_{ij}\)。四个变量
\(F_0,A,M_k,M_l\) 均中心化，因此
\[
\begin{split}
\kappa(F_N,V_{ij},M_k,M_l)
={}&E[F_0AM_kM_l]-E[F_0A]E[M_kM_l]\\
&-E[F_0M_k]E[AM_l]-E[F_0M_l]E[AM_k].
\end{split}
\]
这是四变量 cumulant 的中心化公式，即 FC11；
原 response 是五变量，并不意味着每个外层 contact cumulant 也都含五变量。

首项由 FC9 乘 \(\|F_0\|_\infty\le2\|F_N\|_\infty\)。
其余三项各自至少含一个 \(\|A\|_2=O(N^{-1})\)，
所有 residual 只以 \(L^1\) 或 \(L^2\) 出现，故为
\(O_h(\|F_N\|_\infty N^{-1})\)。
没有隐含 \(EM^4\) 或未被证明的 square UI。

两个 quadratic contact 的外层三变量 cumulant 是
\[
\kappa(F_N,V_{ij},V_{kl})
=E[F_0A_{ij}A_{kl}],
\]
所以 Cauchy–Schwarz 给 \(O_h(\|F_N\|_\infty N^{-2})\)。

条件三接触和四接触由固定阶 moment-partition 公式及 NC 的确定振幅界给
\[
\|C_3\|_\infty\le C_hN^{-3/2},\qquad
\|C_4\|_\infty\le C_hN^{-3}.
\]
因 \(EM_l=0\)，
\[
\kappa(F_N,C_3,M_l)=E[F_0(C_3-EC_3)M_l]
\]
只用 residual 的 \(L^1\) 即为 \(O(N^{-3/2})\)。
最终 covariance 为 \(O(N^{-3})\)。
有限项相加证明 FC4，对全部 bounded exterior \(F_N\) 除 sup norm 外一致。
这比较的是两个有限尺度 derivative 的差，不保证任一单独响应收敛。

## 6. 对数损失校准逐项核算

令 \(p_N=P(Z^2>q_N)=N^{-3}\)。
Gaussian tail 给 \(q_N\asymp\log N\)，且充分大 \(N\) 有 \(q_N<N\)。
写 \(T_N=\min(Z^2,N)\)，则
\[
A_N=(T_N-ET_N)/N,\qquad
M_N=N^{3/2}\zeta\mathbf1_{E_N}.
\]
\(EA_N=EM_N=0\)、\(EM_N^2=1\)，
且 \(0\le T_N\le N\) 给 \(|A_N|\le1\)。
Gaussian moments 满足
\[
\|A_N\|_p\le(\|Z^2\|_p+1)/N\le Cp/N .
\]
在 \(E_N\) 上有 \(T_N\ge q_N\)、\(ET_N\le1\)，因此
\[
E|A_N|M_N^2
=N^3E[A_N\mathbf1_{E_N}]
\ge(q_N-1)/N.
\]
用前节的 logarithmic Hölder 也有匹配上界，所以确为
\(\Theta(\log N/N)\)。

再取 \(F_N=\mathbf1_{E_N}\)。
独立对称 \(\zeta\) 使 \(E[F_0M_N]=E[A_NM_N]=0\)；
其他两个需要的项是
\[
E[F_0A_NM_N^2]=(N^3-1)E[A_N\mathbf1_{E_N}],\qquad
E[F_0A_N]EM_N^2=E[A_N\mathbf1_{E_N}].
\]
相减恰得 FC18 的
\[
\kappa(F_N,A_N,M_N,M_N)
=(N^3-2)E[A_N\mathbf1_{E_N}]
=\Theta(\log N/N).
\]
这个 \(-2\) 没有漏掉中心化均值。
\(V_N=1+A_N\ge1-1/N\) 也成立。
该辅助 law 证明的是：仅凭 FC5 和全部 \(Cp/N\) contact norm，
不能自动把实际估计改善成 \(O(N^{-1})\)。
它没有声称实际临界局部 projection 实现了此 joint law。

## 7. 新全部矩仍不消除有限实 tilt

令 \(I_N\) 为概率 \(e^{-N}\) 的 Bernoulli，
\[
M_N=N(I_N-e^{-N}),\qquad V_N=v+bI_N.
\]
对所有实 \(p\ge2\)，
\[
\|V_N-EV_N\|_p
\le b(e^{-N/p}+e^{-N})
\le Cbp/N,
\]
最后使用 \(xe^{-x}\le e^{-1}\)。
常数与 \(p,N\) 无关，因此这个校准满足比 FC6 更强的全部 \(L^p\) 控制。
同时 \(M_N\to0\) 于每个固定 \(L^p\)，所以不是利用一个普通多项式矩失控的例子。

取 \(n_N=\lceil N^3\rceil\) 个条件独立对称符号，每个增量
\(\sqrt{V_N/n_N}\varepsilon_j\)。
条件方差恰为 \(V_N\)，增量为 \(O(N^{-3/2})\)；
其固定阶 cumulant 总和是
\(O(n_N^{1-r/2})=O(N^{3-3r/2})\)，奇阶为零。
条件 Gaussian moment 极限在 \(V_N\) 的两种值上成立；
罕见事件的概率 \(e^{-N}\) 压过 \(M_N\) 的每个固定多项式，
故 \(X_N=M_N+E_N\) 具有 FC21 的 law 和全部固定矩收敛。

但在实 tilt 一下，中心化公因子 \(e^{-Ne^{-N}}\) 约掉后，
纯 \(M\) 的罕见事件概率为
\[
\frac{e^{-N}e^N}{1-e^{-N}+e^{-N}e^N}
=\frac1{2-e^{-N}}\longrightarrow\tfrac12.
\]
增量的条件 mgf 为
\[
\cosh(\sqrt{V_N/n_N})^{n_N}
=\exp\{V_N/2+O(n_N^{-1})\},
\]
其中余项在两种固定 \(V_N\) 上一致。
真实 \(X\) tilt 对 rare/common odds 因而另乘 \(e^{b/2}+o(1)\)，
得到
\[
P_{e^X}(I_N=1)\to
\frac{e^{b/2}}{1+e^{b/2}}>\tfrac12 .
\]
两外部 Bernoulli marginal 的 TV 极限严格为正。
保留随机 \(V_N/2\) 的 action 仍给正确近似；
确定 quadratic contact 在 normalized exterior law 中会取消，
故无法产生这个额外 odds 因子。
这完全支持 FC20–FC24 的逻辑边界。

若将 \(M_N\) 除以预定 \(t_0>0\)，同一事件可在 tilt \(t_0\) 被补偿；
相应额外 innovation 因子为 \(e^{t_0^2b/2}\)，仍严格大于一。
因此主稿末句关于任意固定正 tilt 的延伸也成立。

## 8. 结论与保留范围

FC4 是一个新的实际无条件第四接触比较，确实不再需要旧 NC27 的 residual square-UI
充分前提。旧充分条件依然正确；本稿通过更强的随机接触矩控制绕过它，
没有证明其前提本身。

第五响应的同类 quadratic-contact 项含三个 residual，
已有插值不再给消失。对 stress 的更强源规范，每个 source derivative
带 \(N^{3/2}\)，第四阶净因子 \(N^6\) 将本稿误差放大为 \(O(N^5\log N)\)；
不能把 contact-scale estimate 当成 bounded stress theorem。

批准 FC1–FC24 及上述精确范围。没有批准 individual fourth-response limit、
raw/residual UI、任意有限 tilt 的 deterministic-contact replacement、
非零应力响应或原题非 Gaussian 共形全极限。
