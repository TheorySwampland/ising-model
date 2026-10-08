# 原 complete 分量空间容量稿的完整独立审查

2026-10-08 UTC。Ising 3.3.5，第十八批。审稿人：peer_survey_b。
**结论：PASS，无必需数学修订。** 本审查完整覆盖主稿 RC1–21 和 §§1–7；
未参与作者推导，收到过结果概述，故为非作者独审而非盲审。

冻结对象是 [original-component-riesz-capacity.md](original-component-riesz-capacity.md)：
15,926 bytes，251 LF；SHA256
`09bcb2303dba0381be8492eecca11c0558d9b7aef329fbf8526c7cc0e3ae82b9`；Git blob
`cb1a202e5876214a080a2fa9e2e9abb064150f7a`。实际回读文件与所报 SHA256 一致。
本审查只新增本文件，不改作者稿、同行 unit 或导航。

接受的结论是：在已有同一 SQ 列表上，对每个固定 \(0<s<3/2\)，原
Gaussian 源的 sourced-plus-vacuum 完整标记正分量 \(C\) 在 \(B_R\) 中，
以一个固定正概率具有 \(c_sR^s\) 的所定义正则核容量。端点保留对数；
实际二点/目标势核得到的是 \(c/\log(2+R)\) 下界。结论不假设
\(\delta_R\to0\)，不提供原单流 odd 分量的下界，也未解决原正 Binder 问题。

## 1. 来源与 SQ 量词

本轮在主稿指定 checkpoint
`48a729d15f7fff5f7a7746963349c7dfac334e9e` 全文读取了 3.3.3 的
`work/square-root-plane-contacts.md`，blob
`77a199ed444beac95363118679e9e1748b455c94`，及其完整独审，blob
`5d845ba5555fd2cf83a6674e034d99c01c8c61fc`。独立复算了所需 harmonic
limsup、bounded/unbounded record 分支、\(R=\lfloor n/16\rfloor\) 及两个
MMS 方向。实际 logarithmic bubble 输入和 MMS/critical-current primary
祖先按该已发表链采用，不冒称本轮重新证明或全文复审原始论文。

同时重读本 unit NW20–21、§8，及 DE 的原 law 定义、DE6、§5 的
positive-profile 证明和 §6 的 Gaussian 规范及 complete-record passage。
这些是实际采用范围；DE 的 cubic Gaussian 展开不是本审查所需新输入。
本轮此前已全文读 3.3.4 SR 主稿 RC 所引版本，其 Gaussian cosh 下界和
source-plus-vacuum/shared-root/native 区分一致。SR 独审、PC 祖先及
batch67 intake 的各条证明不登记为本次新全文审查。

SQ 给的是固定确定列表及同一个有限 \(C_{\rm rec}\)，不是任意大尺度。
在 bounded-amplitude 情形，高于固定 \(\eta\) 的 quasirecord 已足够；
不能要求不存在的无限严格新纪录。主稿保留这一区分，且没有为避开
Gaussianizing 序列而重新选尺度。

在 \(R=\lfloor n/16\rfloor\) 上，\(3R\le n\)，故对
\(z\in B_R\)，下 MMS 给 \(G(z)\ge g(n)=h\)。原完整 Gaussian 在
这个盒中有确定正下界，所以 \(\lambda\ge cR^3h\)。上 MMS 和 SQ
past envelope 则在 \(r=|i-j|_\infty\le2R\) 给
\[
 G(i-j)\le C h(n+1)^{3/2}(1+r)^{-3/2}
          \le C\lambda R^{-3/2}(1+r)^{-3/2}.
\]
这验证 RC8；无需控制盒外 \(G\) 或在删域中使用 MMS。\(r=0\) 也合法，
因为 SQ 的过去尺度比较包含 \(g(0)=1\)。主稿没有靠删对角弥补幂数。

## 2. 原法则、局部质量与概率事件

RC1–4 的 law 完全保持原端点密度 \(w_aw_bG_{ab}/V\)、一条 sourced
current 加独立 vacuum，以及重复物理根。一次访问概率恰为 \(F_i^2/V\)；
两次访问上界来自 NW21 丢弃非负删除平方项，适用于所有有序 \(i,j\)，
含 \(i=j\)。没有把共享根条件法则当作原 law。

\(F_i\le\lambda\) 用原平移不变 covariance 的正谱测度与 Gaussian
Fourier 非负性。偶对称展开独立给
\(F_i\ge\lambda w_i\)。因此
\(\lambda\sum w_i^2\le V\le\lambda W\)，且两端都按 \(R^3\) 计数。
这些只在恢复原无限态后使用，未误用于有限自由边界。

对 \(\mu_i=q_i1_{i\in C\cap B_R}\)，直接计算为
\[
 E m=\frac1{\lambda V}\sum_{B_R}w_iF_i^2
 \ge\frac1W\sum_{B_R}w_i^3\ge a>0,
 \qquad E m^2\le E q(C)^2\le2.
\]
源仍是完整 Gaussian；截断的是被检验的占据测度。\(w_i^3\ge e^{-9/2}\)
于该立方盒，格点数与 \(W\) 的共同 \(R^3\) 比较验证统一 \(a>0\)。
Paley–Zygmund 因而确实给 \(P(m\ge a/2)\ge a^2/8=p_0\)。
后续与能量小事件取交只用并合界，绝无独立性假设。

## 3. Riesz 能量、对角和容量方向

RC9 的核是逐点严格正、有限的
\(k_s(i,j)=(1+|i-j|_\infty)^{-s}\)。本变分容量不需要另证该核的
正半定性，也不调用连续 Riesz 容量定理；不能把它换成对角无穷的核。

由 \(q_iF_i\le w_i\) 与原两次访问上界，
\[
 E I_s\le\frac{2R^s}{V}\sum_{i,j\in B_R}w_iw_jG(i-j)k_s(i,j)
 \le C R^{s-3/2}\sum_{r=0}^{2R}(r+1)^{1/2-s}.
\]
我分别重算了起始的 \(|B_R|\)、\(\lambda R^{-3/2}\) 与
\(V\ge c\lambda R^3\) 三个因子，净幂确为 \(R^{s-3/2}\)。于是
固定 \(s<3/2\) 时有统一有限预算，端点为 \(\log(2+R)\)。对角
贡献 \(O(R^{s-3/2})\) 已在同一个和式内。\(s\uparrow3/2\) 的常数
可以发散，主稿没有将它藏进统一端点结论。

若能量均值至多 \(K_s\)，Markov 在阈值 \(2K_s/p_0\) 上花费至多
\(p_0/2\)。与正质量事件取交后仍有概率至少 \(p_0/2\)。在这个
单一样本事件上，\(\nu=\mu/m\) 是合法概率试测度，给
\[
 \operatorname{Cap}_s(C\cap B_R)
 \ge\frac{m^2R^s}{I_s}
 \ge\frac{a^2p_0}{8K_s}R^s.
\]
这检查了 RC13–15 的常数与不等号方向。所有固定有限多个 s 可通过
分配 Markov 预算同时处理，主稿没有提升成不可数个参数共享常数。

RC16 的覆盖结论也正确。将重叠覆盖分配成不增大直径的分割后，
同块能量至少 \((1+\ell)^{-s}\sum_b\nu(A_b)^2\)，后者至少
\((1+\ell)^{-s}/N\)。故容量至多 \(N(1+\ell)^s\)，容量下界才
推出覆盖数下界。这个论证逐样本对所有 \(\ell\) 成立，不另用随机
尺度并合，也不推出未构造极限集合的 Hausdorff 维数。

## 4. 实际目标势核及准确的对数预算

对 RC17 的实际核，\(F_i>0\)，有限 A 的核是 covariance 的确定性
对角变换。令 \(\nu_i=b_iF_i/\sum_jb_jF_j\)，非负系数 Rayleigh
变分恰等于 \(\operatorname{Cap}_R^F(A)\)。零场均值为零，线性
投影属于 \(\sigma_A\) 的完整预测空间，所以 RC18 的两级上界成立。
该等式只针对非负系数类，不声称它等于全部带符号最优回归。
对随机 A 先固定几何，使用独立的新原 spin 样本，再平均，量词正确。

在同一个 \(\mu=q1_{C\cap B_R}\) 下，每对指标的平均能量为
\[
 q_iq_jP(i,j\in C)\frac{VG_{ij}}{F_iF_j}
 \le 2q_iq_jG_{ij}^2.
\]
所有 \(F_iF_j,V\) 确实完全抵消，没有归一化遗漏。RC8 的平方带来
\(\lambda^2R^{-3}(1+r)^{-3}\)，再乘 \(2/\lambda^2\)、\(|B_R|\)
和三维壳数，正好得到 \(\sum_{r\le2R}(r+1)^{-1}\)。对角没有
消失：\(\mathfrak B_R>0\) 由其保证。故 RC19–21 的明确 bubble
预算和同概率 \(c/\log(2+R)\) 下界正确；它既不是最优容量的对数
上界，也不是固定正常数下界。

## 5. 完整记录 passage 与接受范围

主稿没有把完整 connectivity 假作 cylinder。先固定 R、有限端点
列表及容纳盒，保留闭合分量记录的零穿边，再通过真实自由外盒。
已有标记分量几乎处处有限性容许随后移除容纳盒。固定 R 的
\(\sum_{a,b}w_aw_b<\infty\) 支付端点混合尾，原正分母收敛。
\(B_R\) 是有限集合，因此质量、两个能量和容量事件都是此固定 R
的有界几何函数，complete-record TV 足以传递；无需跨尺度一致
可积性，也不先把自由外盒大小锁为某个 R 倍数。

全部实际 \(G,F,V,\lambda\) 和原 law 先恢复，才使用平移不变 Gaussian
卷积及 SQ 的无限态 MMS。固定 R 的极限次序与 DE 所采用的 ID/FE
输入一致。最后沿指定 SQ 列表变尺度，不添 \(\delta_R\to0\) 条件。

接受的是原完整 C 的实际空间正事件。显式耦合只有 \(S\subset C\)，
容量单调性给 \(\operatorname{Cap}(S)\le\operatorname{Cap}(C)\)，
方向不能反用。因此 RC 对本 unit NPG 的 native 过程尚不构成矛盾，
也未得到其无权 covariance 积分正下界。原非 Gaussian 幅度、固定纯幂、
全实 mesh 唯一场和完整共形协变继续留在原问题的未证部分。

本次为完整解析独审，没有执行数值模拟、枚举或另写校准器；这些
确定性壳和与概率预算不需要有限图实验来作为证明。没有发现需要
修改作者最终稿的数学或量词错误。

## 6. 已审后状态行更新的最终绑定

作者在收到本独审后只将开头的候选/待审说明改为已通过独审并链接
本文件。审稿人回读首段，并对实际最终全文作唯一字符串逆替换：
替换回原候选/待审说明后，全文恰为 15,926 bytes，SHA256 恰为本审查
开头绑定的 `09bcb2303dba0381be8492eecca11c0558d9b7aef329fbf8526c7cc0e3ae82b9`。
该字节检查通过 `uv run --offline python` 实际执行，未修改作者文件。

因此最终采用稿为 16,021 bytes、251 LF，SHA256
`14d38bba92010b8840d4bf2ddeedd5c7ce51a0b39abd4e94099b25118a88772f`，
Git blob `f69e616b5f9132d285a33df8bd3cc67958c647dd`。全部数学与已完整审查的
冻结稿逐字相同，原 PASS 结论继续适用；此次追加只是最终身份绑定，
不记为额外一次独立数学审查，也没有复跑数学程序。
