# 第十七批：真正响应加权分布的矩与第二次前缀停止

Unit **Ising 3.3.8**。2026-10-12 UTC。
接续已发布的 [第十六批 ca654c91](https://github.com/TheorySwampland/ising-model/commit/ca654c912fd184e6dacb18fa0ef2a2eeaf971501)。
原题仍是完整题面指定的固定常数、固定纯幂、全正实网格、
全部实 Schwartz 混合矩、非高斯场、完整 OS／聚类与 Möbius/SCT 的联合命题，
**仍为 OPEN**。

本批增加的是一个精确的相对控制：在第十六批的方差截断之后，随机总响应
在其自身响应权重下有统一指数矩。由此还能按当前前缀再停止一次，在每个
样本上限制累计响应，同时只损失任意指定比例的响应质量。这个比例不需要
已保留响应的正下界。它仍没有支付第一次方差截断相对于完整响应的成本，
也没有证明完整响应具有正振幅。

## 1. 原概率法和两个不同的响应量

固定非零非负可和源，令 \(X=\sum_xw_x\sigma_x\)、原方差 \(V=EX^2>0\)。
普通单复制 FK 下

\[
 S=\sum_C M_w(C)^2=E[X^2\mid\omega],\qquad E_\varphi S=V.
\]

使用 PT 的同一个原 source-pair/history prior 和独立普通 FK 样本：

\[
 \nu(x,y,h)=\frac{w_xw_yG(x,y)}{V}\pi_{x\to y}(h),\qquad
 \mathbb P=\nu\otimes\varphi.
 \tag{B17.1}
\]

对角空历史、零查询和奇查询全部保留。每个历史确定有限删边集 K，并确定
允许的可预测公平扫描。原 upper prefix 的非负响应为

\[
 q_j=\frac{G_j^+-G_j^-}{1+G_j^-}d_j,\qquad
 T=\sum_{j\ge0}q_j,
 \qquad \mathcal R=E_{\mathbb P}T.
 \tag{B17.2}
\]

\(T\) 是沿真实样本扫描得到的**随机可预测响应之和**；\(\mathcal R\) 是它的
期望，不应把二者混同。\(q_j\) 是条件漂移，实际实现的条件方差增量仍可带符号。
本批直接采用已发布 PT 的完整条件未来恒等式

\[
 E_\varphi\left[\sum_{k\ge j}q_k\mid\mathscr F_j\right]
   =C_j\le B_j=E_\varphi[S\mid\mathscr F_j].
 \tag{B17.3}
\]

尾和包括当前已可测的 \(q_j\)。所有新求和和停止论证都保留这一点。

## 2. 完整随机响应的矩，以及保留首阶因子的更强矩

[RT 完整证明](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/response-weighted-tightness-batch-17.md)先证明对每个实
\(p>1\)，

\[
 \boxed{\|T\|_p\le p\|S\|_p.}
 \tag{B17.4}
\]

有限时域内把累计和的 \((p-1)\) 次幂增量与其后包含当前项的响应尾和配对，
用 B17.3 条件化，再由 Hölder 得到该界。先有有限时域可积性，之后才用
非负单调收敛完成整个扫描，没有用一个未经证明的终端可积性。

PT 的原 FK 正源 Wick 矩因而给

\[
 E(T/V)^n\le n^n(2n-1)!!\quad(n\ge1),\qquad
 E[T;T>MV]\le\frac{12V}{M}.
 \tag{B17.5}
\]

这是原方差规范下的绝对一致可积性。正文另给显式伸缩指数概率尾。

取第十六批方差停止时 \(\tau_R=\inf\{j:B_j>RV\}\)，\(R\ge1\)，并令

\[
 a_j=q_j1_{\{j<\tau_R\}},\qquad T_R=\sum_j a_j,\qquad
 c=RV,\qquad \mathcal R_R=E_{\mathbb P}T_R.
 \tag{B17.6}
\]

有 \(a_j\le c\)，且在每个实际前缀，包含当前项的未来 a 尾条件均值也至多 c。
非递减多重索引求和保留重复索引，并逐次条件化最后一个索引，支付

\[
 \boxed{E_{\mathbb P}T_R^n\le n!c^{n-1}\mathcal R_R\quad(n\ge1).}
 \tag{B17.7}
\]

这里保留了**实际首阶响应 \(\mathcal R_R\)**，没有把它粗化为 V。这正是下一步
归一化时分母能够消去的原因。估计先对固定 K 成立，再按原 \(\nu\) 平均；
没有历史长度或删边数的矩条件。

## 3. 明确定义的响应概率，而非替换 FK 法则

若 \(\mathcal R_R=0\)，则非负 \(T_R=0\) 几乎处处，质量估计仍成立，但不定义
归一化响应概率。若 \(\mathcal R_R>0\)，在历史、FK 样本和标记阶段 J 上定义

\[
 \widehat{\mathbb P}_R(dh,d\omega,\{j\})
   =\frac{a_j(h,\omega)}{\mathcal R_R}\nu(dh)\varphi(d\omega).
 \tag{B17.8}
\]

这是明确的响应加权概率。它的几个投影保持不同的密度：

| 投影 | 相对于原法的密度／权重 |
| --- | --- |
| 历史和完整 FK 样本 | \(T_R/\mathcal R_R\)，相对于 \(\nu\otimes\varphi\)。 |
| 历史 | \(\ell_R(h)/\mathcal R_R\)，其中 \(\ell_R(h)=E_\varphi T_R(h,\omega)\le V\)。 |
| 固定历史、标记阶段和已见前缀 | 原 \(\nu(h)\)、每次真实 upper 条件开／关概率的乘积、当前已可测的 \(a_j\)，最后除同一个 \(\mathcal R_R\)。 |

lower fresh 删除图仍只以 MH 规定的方式出现在 \(q_j\) 内，没有被换成前缀的
抽样概率。完整响应倾斜后的过程转移不应被说成原 FK 转移。

若扫描还使用独立种子 \(\theta\sim\rho\)，初始变量扩成 \((h,\theta)\)，
基底为 \(\nu\otimes\rho\otimes\varphi\)。必须先平均未归一化响应质量，再用
一个全局 \(\mathcal R_R\) 归一化。响应法的 seed 边缘为
\(r_R(\theta)\rho(d\theta)/\mathcal R_R\)；不能按原种子概率混合各自已归一化
的响应法，零响应 seed 也不产生一个要除零的概率。

对每个具有正权重的**固定完整初始变量、标记阶段及已见前缀**，B17.8 中的
\(a_j\) 是前缀常数。条件化时它可直接消去，故未观测 FK completion 仍是
原 upper law 在该前缀下的条件分布。下节的第二次停止也保留这一性质，因为
其指示量只看已见前缀。这是 RT20–22 明示权重的直接条件化后果，不等于
说完整样本边缘未受倾斜，也不把响应过程的所有转移都改称原转移。

## 4. 自身响应权重下的指数矩与真正第二次停止

B17.7 的首阶因子在 B17.8 下逐项消去，给

\[
 \boxed{
 E_{\widehat{\mathbb P}_R}e^{\lambda T_R/(RV)}
       \le(1-\lambda)^{-2}\quad(0\le\lambda<1),\qquad
 \frac{E[T_R;T_R>uRV]}{\mathcal R_R}\le\min\{1,4e^{-u/2}\}.}
 \tag{B17.9}
\]

这只是 Gamma(2) 型矩界，没有认定强度服从 Gamma 分布或有相应随机序。
它允许 \(\mathcal R_R/V\) 任意小。按最终 \(T_R\) 事后筛选已能控制质量，但
那个事件依赖完整扫描；为了保留真实前缀，正文另证明第二个停止。

令 \(P_j^R=\sum_{i<j}a_i\)，并定义

\[
 \sigma_{R,u}=\inf\{j:P_j^R>uRV\},\qquad
 b_j=a_j1_{\{j<\sigma_{R,u}\}},\qquad T_{R,u}=\sum_jb_j.
 \tag{B17.10}
\]

这是当前前缀可决定的停止。造成第一次超阈值的增量仍保留，其大小至多 RV，
所以每个样本上 \(T_{R,u}\le(u+1)RV\)。未超阈值的样本没有损失；其余损失
至多 \(T_R\)，由 B17.9 得，对任意 \(0<\varepsilon<1\)，取
\(u_\varepsilon=2\log(4/\varepsilon)\) 即有

\[
 \boxed{
 T_{R,u_\varepsilon}\le(1+2\log(4/\varepsilon))RV,\qquad
 E T_{R,u_\varepsilon}\ge(1-\varepsilon)\mathcal R_R.}
 \tag{B17.11}
\]

在标记空间，新的归一化响应法恰是旧法在 \(J<\sigma_{R,u}\) 上的条件化。
采用 \(\|\mu-\nu\|_{\rm TV}=\sup_A|\mu(A)-\nu(A)|\) 的约定，便有

\[
 \boxed{\|\widehat{\mathbb P}_{R,u_\varepsilon}
                  -\widehat{\mathbb P}_R\|_{\rm TV}\le\varepsilon.}
 \tag{B17.12}
\]

完整样本、实际前缀和历史等投影继承同一界。它比较两个明确的响应法，
不声称它们与原未加权历史法有不依赖振幅的任意小事件控制。

## 5. 第一截断和原问题的正量仍不能省略

第十六批仍只给
\(0\le\mathcal R-\mathcal R_R\le V\eta(R)\)，其中
\(\eta(R)=\min\{1,\sqrt2(R+4)e^{-R/4}\}\)。相对完整响应比较时，仍要保留
\(V\eta(R)/\mathcal R\)。本批的相对消去只发生在**第二次**截断。

若另有指定尺度族上的 \(\mathcal R\ge\delta V>0\)，可选一个固定 R 使
\(\eta(R)\le\delta/2\)，再取 \(\varepsilon=1/2\)，使两次停止后的平均响应
至少 \(\delta V/4\)，且整个样本响应和每个保留前缀的方差都被固定常数乘 V
控制。这个正量局部化接口仍以 δ 的存在为前件。

原 Gaussian 源仍为 \(w_N=A_N^{-1}e^{-|x|^2/N^2}\)，\(A_N\) 是其原标准差，
故 \(V_N=1\)。本批所有结论对每个实 \(N\ge4\) 成立，源在历史、seed 和 FK
抽样前固定。采用 PT 已构造的无限概率空间，先固定尺度与 K，再做新的
非负时域极限，最后平均原历史；没有把移动停止事件当成有限盒柱事件。

新的一致矩及 TV 界不选择临界谱形、固定纯幂或幅度，不给空间历史的紧性，
不证明正反馈或非高斯锚点。完整历史损失中的直接 FK 碎裂项也仍是另一个量。

## 6. 并发摄取、审查与保存

本批保存 [B16 发布回执](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/publication-batch-16.json)：实际父提交
`caa91ce1`，16 个文件共 212,369 字节的逐字与 Git blob 回读，其他十三个
unit 子树不变；B15 之后两个并发提交、16 个外部路径均作为祖先保留。

该父提交新增的 3.3.6 B25 另作[冻结后摄取](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/postfreeze-concurrent-intake-batch-16.md)。
其 GS 使用实际 Gaussian 源和原零场方差，支付自身双复制 disagreement
实验的空间余项；其 RH 将谱峰谷构造成满足所列完整 reflected functional
的同一辅助空间模型。这些进展按实际证明和审查范围保留，不把 GS 的概率法
换成普通 FK/history，也不把 RH 的辅助模型当作原最近邻 Ising 的反例。
它们没有回填为 PT、CM 或 RT 的前件。

RT 由 audit_scale 形成，完整非作者审查由 audit_response 完成。
root 选择研究接口、全文读最终正文和完整审查后接收，不增加数学独审票。
最初冻结为 599 LF；作者交审后自查提出 seed 归一化澄清，只插入 19 行，
最终为 618 LF。完整审查确认全部其余字节不变，并以最终 hash 给出 PASS。
来源、接收及唯一修订的实际身份由[账本](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/input/batch-17-source-ledger.json)
和[形成记录](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/formation-and-acceptance-batch-17.md)绑定。

本批没有新数学程序、数值实验、旧 checker 重跑或形式证明器。解析推导与
完整非作者阅读是数学检查；字节、链接和发布核对另计。新增文件只在既有
Ising 3.3.8 内保存，原完整共形极限问题的未解量词没有被更换。
