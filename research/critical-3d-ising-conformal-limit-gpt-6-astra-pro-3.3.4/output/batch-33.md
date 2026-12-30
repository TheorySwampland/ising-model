# 第 33 批：多项式查询时钟、正 pin 删除损失与全实尺度完成

**Unit：Ising 3.3.4。原始非高斯共形标度极限命题仍为 OPEN。**

本批在指定原模型上推进两条接口。POS 给出原 proper \(Q\) 探索的多项式空间加权时钟，并将其接到 BK 的源平方预算；PD 将正 pin 超额表示为保持整个原电流记录的非负连接损失事件，分离被删除目标与两个存活目标的贡献。两篇主稿均经过完整非作者审查，无数学修订。随后用已有 LL 实尺度估计完成 PDS：指定 Gaussian 源的种子项 \(s_R\asymp\lambda_R/R^3\le C/R\)，所以四点缺额与存活目标删除事件只有一致消失的加性差。

本批没有给该存活目标事件的统一正下界，也没有删除 POS 中实际源相关的正幂权重。六份其他 unit 的新报告按其真实阅读深度接入，承认其中已有的原概率查询命中、完成轨迹控制、确定观察支撑响应与有限有环图预算；它们没有被直接替换成本批证明的前提。

入口：[POS 主稿](../work/polynomial-origin-source-occupation-batch33.md)及[完整独审](../work/review-polynomial-origin-source-occupation-batch33.md)；[PD 主稿](../work/positive-pin-deletion-loss-batch33.md)及[完整独审](../work/review-positive-pin-deletion-loss-batch33.md)；[PDS 补记](../work/pd-gaussian-scale-supplement-batch33.md)；[来源主索引](../input/batch33-source.json)、[远端地图](../input/remote-main-intake-batch33.md)、[采用范围](../input/adoption-scope-batch33.md)。

## 1. 原始目标保持不变

[完整题面](../input/problem.md)固定零场、单位耦合、最近邻三维立方格在临界点的自由无限体积态。待证明存在固定 \(c_{\rm norm}>0\)、\(\Delta_\sigma\in(1/2,1)\)，使
\[
 \Phi_a(f)=c_{\rm norm}a^{3-\Delta_\sigma}
                 \sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
在所有实网格 \(a\downarrow0\)、无子列提取下收敛为同一个实 \(\mathcal S'(\mathbb R^3)\) 随机场；任意固定阶、任意实 Schwartz 测试函数的混合矩同时收敛。

该同一极限须非高斯，满足完整 scalar OS 重建公理、欧氏不变性和聚类，具有分离点上的光滑相关核、规范化 \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\)，并对所有在指定有限点组上可用的 Möbius 变换共变，包括特殊共形变换。方差规范子列、假定坏尺度分支、有限图或某一投影的结论都只保留其自身量词。

## 2. 已完成的接续点和本批只读基线

第 32 批研究提交为 [ffd3ac5617399414d6677288c95fb122846bd1f5](https://github.com/TheorySwampland/ising-model/commit/ffd3ac5617399414d6677288c95fb122846bd1f5)，真实父为 53e6c9c0f508a950734a632bd6281966179340a0。37 项改动＝31 新叶＋6 导航；9,269 个未选旧叶的 mode/type/blob 全部保留。37 份远端返回的原始完整正文共 2,031,553 B，与冻结正文、字节数、LF、CR、Git blob、SHA256 全部一致。

独立回执 [b235ff7589a5d13e765cd7f6f474df970b142777](https://github.com/TheorySwampland/ising-model/commit/b235ff7589a5d13e765cd7f6f474df970b142777) 的 81,050 B／1,012 LF 完整原文同样一致，9,306 个旧叶全部保留。执行证据见 [第 32 批回执](publication-batch32.json)。不假定旧会话有未发布成果。

回执完成后，B33 固定内容基线另取 b235ff…／tree d9a8410e61870d317f59bfd36eba7c3ffdfb5700：完整递归树未截断，9,307 个非目录叶、13 个平等 unit、本 unit 674 叶。671 个本地旧文件与远端相同，3 个 remote-only 条目由 base tree 保留。后续保存观察 03cb5fa5c338000087be87598de93e48d2e1eb98／tree c067ffa50e0be40de616cbb4850a408c672e2563 有 9,315 叶，本 unit 与 AGENTS.md 全同。该观察不替换原始读取 pin，也不预先充当出版父提交。

## 3. 作者、独审和后续组合的地位

| 对象 | 形成者 | 完整非作者审查或实际核查 | 本批采用地位 |
| --- | --- | --- | --- |
| POS1–20 | audit_scale | audit_response，完整 173 LF，PASS，零必修 | 新的原 \(Q\) 多项式时钟与源加权占据接口 |
| PD1–23 | audit_response | audit_scale，完整 266 LF，PASS，零必修 | 保原记录的删除事件核及固定源临界完成 |
| PDS1–10 | root／scale 提出首个上界组合；root 提出双边细化；response 核源重建 | native 逐式核已有 LL＋PD 合同与范围；并入整合检查 | 披露协作的直接推论，不虚增大定理独审票 |
| 六份前沿报告 | 各原 unit 的作者与审者 | native 本次全文读报告；root 全文读两包 memo／ledger／freeze | 仅报告层地图更新，不新增其链接主稿的证明采用 |

所有原作者／审者来源账本、实际读域、历史 pending/null 与既有贡献角色逐项保留。读过一篇旧独审不等于重新审查它的全部祖先；root 的组织、整合和 PDS 贡献也不计为独立数学审稿。详见[当前来源准备](../input/source-preparation-batch33.json)及[补记来源](../input/pd-gaussian-scale-supplement-sources-batch33.json)。

## 4. POS 保留同一个原实验、目标边缘和停时

先在有限连通自由零场铁磁图上写
\[
 X=\sum_a w_a\sigma_a,\quad V=EX^2,\quad
 F_z=E(X\sigma_z),\quad c_R=\frac{EX^4}{V^2}=3-2\delta\in[1,3].
\]
这里 \(c_R\) 是四阶矩比，与原题待求的固定 \(c_{\rm norm}\) 不同。

原 \(\mu\) 按 \(w_aw_bG_{ab}/V\) 抽生成对，再抽 sources \((a\triangle b,\varnothing)\) 的两条整数电流。\(P\) 追加独立目标对 \(w_xw_yG_{xy}/V\)。真正的 proper \(Q\) 则采用
\[
 Q(a,b,x,y)=\frac{w_aw_bw_xw_y\,g(abxy)}{c_RV^2},
 \qquad
 q^{\rm tar}_{xy}=\frac{w_xw_yD_{xy}}{c_RV^2},
 \quad D_{xy}=E(X^2\sigma_x\sigma_y).
\]
因此 \(q^{\rm tar}\) 不是 \(P\) 的目标先验。物理标记始终保留，包括重复点；模二消去 source 不消去标记。

算法仍按原 nominal charge 与固定入射边次序查询，使用同一原停时 \(T\)：自然完成或下一次使目标分离的删除之前。分离答案不计；其他允许的最后一次答案即使触发后续退出也计入。已有普通删除账户
\[
 l_R=V_R^{-1}E_\mu\sum_k
       [V_{H_k}(w_R)-V_{H_k-e_k}(w_R)],
 \qquad 0\le l_R\le\delta_R
\]
保持原定义。没有重抽实验、换源 prior 或把有源条件账户重新规范为概率。[POS1–3](../work/polynomial-origin-source-occupation-batch33.md)

## 5. 从实际根分量访问公式到多项式空间时钟

令 \(K_a,K_b\) 为 \(Q\) 下两条实际电流的完整正支撑并分量。OQ 已给每个查询原点 \(z_k\in K_a\cup K_b\) 以及
\[
 \sum_{k<T}f(z_k)\le\Delta
     \left(\sum_{z\in K_a}f(z)+\sum_{z\in K_b}f(z)\right),
 \qquad f\ge0.
\]
这条 containment 和有限 one-hit switching 归功 OQ，不在本批重新认领。两个根具有相同边缘，不被假设独立。若 \(a=b\)，nominal 查询为空。

其有限条件密度为
\[
 \rho_{xy}(z)=\frac{F_z}{D_{xy}}\sum_b w_b g(bzxy).
\]
保留真实分母后，四自旋 pairing 上界与 GKS 分别给 \(D_{xy}\ge VG_{xy}\)、\(D_{xy}\ge F_xF_y\)，于是
\[
 \rho_{xy}(z)\le
 \frac{F_z^2}{V}+\frac{F_zG(z,x)}{F_x}+\frac{F_zG(z,y)}{F_y}.
\]
原无条件时钟亦有
\[
 E_Q\sum_{k<T}f(z_k)\le\frac{6\Delta}{c_RV}\sum_z f(z)F_z^2.
\]
这些有限公式在本批需要的无限体积意义是有有限连接见证的上界，不擅自扩大为整个改变源分量的 TV 收敛。[POS4–9](../work/polynomial-origin-source-occupation-batch33.md)

现固定实际临界三维态，对每个实 \(R\ge2\) 使用原完整 Gaussian
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad
 \lambda_R=F_{R,0},\quad
 V_R\asymp R^3\lambda_R,\quad
 w_R(z)\lambda_R\le F_{R,z}\le\lambda_R.
\]
已有 LL 的空间估计还给 \(F_{R,z}\le C\lambda_RR/\|z\|_\infty\)（远区）。取
\[
 \varphi_{p,R}(z)=(1+\|z\|_\infty/R)^{-p},\qquad p>1.
\]
外壳上的 \(F_z^2/V\) 至多为 \(C\lambda_R/(R\|z\|_\infty^2)\)；壳的点数抵消该平方衰减，剩下可和的一维 \(p>1\) 尾。因此
\[
 E_{Q_R}\sum_{k<T}\varphi_{p,R}(z_k)\le C_p\lambda_R,
\]
\[
 E_{Q_R}\sum_{k<T}
  \mathbf1_{\{\|z_k\|_\infty>LR\}}\varphi_{p,R}(z_k)
 \le C_p\lambda_RL^{1-p}\quad(L\ge2).
\]
同时盒内无空间权重时钟至多 \(C\lambda_RL\)。这里 \(p>1\) 是此上包络的可和范围，未断言 \(p\le1\) 的实际时钟必定发散。[POS10–12](../work/polynomial-origin-source-occupation-batch33.md)

对初始 \(\|x\|_\infty,\|y\|_\infty\le KR\)，同样成立条件上界与 \(L\ge2(K+1)\) 的远尾上界。邻近目标的密度峰用 susceptibility 总和积分，未误称处处 \(O(\lambda_R/R^3)\)。初始目标事件 \(E\) 的因子是实际 \(q^{\rm tar}_R(E)\)；并非条件于未来保留、终末完成或一个替代目标法则。[POS13–15](../work/polynomial-origin-source-occupation-batch33.md)

## 6. 真正支付的仍是带源权重的 unsigned occupation

沿同一实际 marked prefix，选一致且保留两目标的 CP core \(\mathcal B_k\)。令
\[
 s_k=g_{\mathcal B_k}(A_k)>0,\qquad
 b_{F,k}=\mathcal A_{F,k}/r_k\in[0,1].
\]
这里 \(s_k\) 是实际投影源相关，\(\mathcal A_F\) 是先完整积分辅助根过滤器后的 BK unsigned 振幅；不是 signed query 差，也不是任意换图量。BK 已支付
\[
 E_{Q_R}\sum_{k<T}s_k^2b_{F,k}\le l_R/c_R.
\]

对同一可预测 \(0\le m_k\le1\)、\(0<\theta<1\)，在非负 time-labelled measure \(m_kb_{F,k}\,dQ_R\) 上用 Hölder：
\[
 \boxed{
 E_{Q_R}\sum_{k<T}m_k
   \varphi_{p,R}(z_k)^{1-\theta}s_k^{2\theta}b_{F,k}
 \le(l_R/c_R)^\theta(C_p\lambda_R)^{1-\theta}.}
\]
初始 \(E\) 及远区限制时，第二因子可换成
\[
 [C_{K,p}\lambda_R\,q^{\rm tar}_R(E)L^{1-p}]^{1-\theta}.
\]
BK 的精确原 \(\mu\) 转移保留外部 \(c_R\)，因而相应原账户的右端为 \(c_R^{1-\theta}l_R^\theta(C_p\lambda_R)^{1-\theta}\)。先截断确定时间，再用非负收敛，不要求无权寿命有有限均值。[POS16–19](../work/polynomial-origin-source-occupation-batch33.md)

这移除了该估计中历史指数折扣、似然上限和 CO 认证条件的需要，但没有移除 \(s_k^{2\theta}\)。若要对无源权重的同一 integrand 使用相同 Hölder，就需另付
\[
 E_Q\sum m_k\varphi_{p,R}(z_k)
       s_k^{-2\theta/(1-\theta)}b_{F,k}.
\]
例如 \(\theta=1/3\) 需要 \(1/s_k\) 的联合成本。原 \(Q\) 时钟只给不带该逆源因子的上界，方向不足。即使只要求已给加权项消失，\(\lambda_R\) 随尺度增长，单独 \(\delta_R\to0\) 也未提供所需速率。[POS20](../work/polynomial-origin-source-occupation-batch33.md)

## 7. PD 的原记录和正 pin 超额

PD 采用原 \(\mu_{\rm sv}\)：生成对 \((j,k)\sim\nu\)，
\[
 \nu(j,k)=w_jw_kG_{jk}/v,
\]
再抽原 sourced-plus-vacuum 电流 \((n_1,n_2)\)。**\(C\) 始终是 \(\operatorname{supp}(n_1+n_2)\) 中 marked \(j\) 的完整分量。**它不是第一条 current 单独的分量；重复 \(j=k\) 时仍保留 marked root。

对确定 \(C\)，\(G^C\) 是删去 \(C\) 顶点的自由图相关；任一目标被删除时延拓为零，包括被删除对角点。写
\[
 F_x^C=\sum_iw_iG^C_{xi},\quad
 v^C=\sum_{x,i}w_xw_iG^C_{xi},\quad
 \ell(C)=1-v^C/v,\quad
 \pi_x=w_xF_x/v,\quad
 s=\sum_xw_xF_x^3/v^2.
\]
既有 ST/SCC 已给
\[
 P_{\mu_{\rm sv}}(x\in C)=F_x^2/v,\qquad
 E_{\mu_{\rm sv}}\ell(C)=\delta,\qquad s\le\delta.
\]
原 source-star 和 complement identity 归属保留，不算本批新 GHS 定理。[PD1–4](../work/positive-pin-deletion-loss-batch33.md)

其收缩明确给
\[
 D_x-2F_x^3
 =2vE_{\mu_{\rm sv}}
   [\mathbf1_{\{x\notin C\}}(F_x-F_x^C)],
 \qquad D_x=-\kappa_4(\sigma_x,M,M,M),
\]
\[
 Y_x=\frac{D_x-2F_x^3}{vF_x}\in[0,2],
 \qquad E_\pi Y=2(\delta-s).
\]
这里固定的额外 root \(x\) 不能与生成 root \(j\) 认同：后者必在 \(C\) 内。[PD5–6](../work/positive-pin-deletion-loss-batch33.md)

## 8. 保持整个原电流边缘的规范化事件核

令 \(\Pi_C(d\omega,d\eta)\) 为普通 FK 的单调耦合，边缘分别为完整图与删 \(C\) 自由图，且 \(\eta\subseteq\omega|_{H\setminus C}\)。普通 FK 参数为 \(1-e^{-2J_e}\)。追加
\[
 \mathcal K_C(x,i,d\omega,d\eta)
 =\frac{w_xw_i}{v}\mathbf1_{\{x\leftrightarrow i\ {\rm in}\ \omega\}}
     \Pi_C(d\omega,d\eta).
\]
因 \(\sum_{x,i}w_xw_iG_{xi}=v\)，该核对每个原记录的质量恰为一。其目标边缘正是 \(\nu(x,i)\)，独立于整个 \((j,k,n_1,n_2)\)。它保留原整数乘数、生成 prior、coupling 和 vacuum 电流。

等价实现为先抽独立 \(\nu\) 目标，再将耦合条件于完整 FK 连通。条件化后 \(\eta\) 不必仍有未条件化的删图 FK 边缘；证明只在原未条件耦合中使用后者。新增 FK 不被冒充为原第二条电流的实际外部。[PD7–9](../work/positive-pin-deletion-loss-batch33.md)

在此概率增广 \(\widetilde\mu\) 下，完整连通已成立，而
\[
 \mathcal E=\{x\notin C,\ {\rm deleted\ connection\ fails}\}
\]
满足
\[
 P_{\widetilde\mu}(\mathcal E\mid x)=Y_x/2,\qquad
 P_{\widetilde\mu}(\mathcal E)=\delta-s.
\]
数值不依赖单调耦合的具体选择，细的联合几何可以依赖。事件属于明确的增广记录；未声称可由原 NS prefix 或 allocation \(q\) 直接读取。[PD10](../work/positive-pin-deletion-loss-batch33.md)

## 9. 缺额被精确分成目标命中和存活目标连接损失

令
\[
 A(C)=\sum_{x\in C}\pi_x,\quad
 B(C)=\sum_{x,i\in C}\nu(x,i),\quad
 h(C)=A(C)-B(C),
\]
\[
 L(C)=v^{-1}\sum_{x,i\notin C}w_xw_i(G_{xi}-G^C_{xi}).
\]
各量非负，\(0\le h\le A\)，且
\[
 \ell(C)=2A(C)-B(C)+L(C)=A(C)+h(C)+L(C).
\]
因此
\[
 \boxed{\delta=s+E h(C)+E L(C),\qquad 0\le E h(C)\le s.}
\]
若
\[
 \mathcal E_{\rm out}=\{x,i\notin C,\ x\not\leftrightarrow i
                     \ {\rm in}\ \eta\},
\]
则
\[
 p_{{\rm out},R}:=P_{\widetilde\mu_R}(\mathcal E_{\rm out})
                =E_{\mu_{\rm sv},R}L_R(C),\qquad
 s_R\le\delta_R-p_{{\rm out},R}\le2s_R.
\]
另一事件“root 在外而 target 被 \(C\) 命中”的全部概率至多 \(s_R\)。这确有原法则事件含义，却不能在 \(s_R\to0\) 时成为固定正概率证书。[PD11–16](../work/positive-pin-deletion-loss-batch33.md)

## 10. 两种几何实现和不能丢弃的成本

一个更强、单图可读的充分事件是：两个目标都在 \(C\) 外，在完整 \(\omega\) 中连通，但在 \(\omega|_{H\setminus C}\) 中不连通。记为 \(\mathcal S\)。有
\[
 \mathcal S\subseteq\mathcal E_{\rm out},\qquad
 P(\mathcal S)\le E L(C).
\]
其原 current record／targets／\(\omega\) 边缘与耦合选择无关。保留原两流，再追加独立真正 \(\nu\) 目标、一条 target-sourced current 及 F4 的 \(1-e^{-J_e}\) coins，即实现该边缘；不需再添 vacuum。仅与一条目标连接相交不能推出阻断所有删 \(C\) 后的完整 FK 连接。[PD17–19](../work/positive-pin-deletion-loss-batch33.md)

另一实现确实用原第二条 vacuum 电流在 \(C\) 外的部分，但目标改为独立乘积 \(\rho(x)=w_x/W\)。它保持原电流边缘所需的精确公式是
\[
 P^{\rm vac}(\mathcal E^{\rm vac})
 =\frac v{W^2}(\delta-s),\qquad
 P^{\rm vac}(\mathcal E_{\rm out}^{\rm vac})
 =\frac v{W^2}E L(C).
\]
这里的 \(v/W^2\) 不是可以删除的常数。再条件于完整连通一般会改变原 exterior-current 边缘，不能免费变成前一种规范化目标法则。[PD20](../work/positive-pin-deletion-loss-batch33.md)

## 11. 临界完成严格区分两条路径

POS 的无限体积上界通过有限路径连接见证、有限查询片及 proper-law 非负收敛得到。它没有要求整个改变源 union cluster 有限，也没有借用完整分量 TV。固定 \(R\) 的完整 Gaussian 先由有限源恢复：target 条件用 \(D_{xy}^{\rm cut}/D_{xy}\)，全四标记用 \(EX_{\rm cut}^4/EX^4\) 的原混合质量；不把不连续的辅助 core mask 任意穿过弱极限。[POS §5](../work/polynomial-origin-source-occupation-batch33.md)

PD 使用原 sourced-plus-vacuum 完整 marked component 的既有有限性与完整有限根记录通过。为新删图核与 exterior vacuum 分解，PD 显式采用 F18–19：先有限个正概率完整记录，再在固定删图中取相关极限，最后释放记录截断。普通 FK 的有限簇性质使用已有临界 \(m^+=0\) 与局部 exit 的 wired 磁化上界；不新增外部连续性证明。这里新采用的完整分量接口不是对 PN 旧读域的回填。

增广后的有限证书可由 \(C\)、FK 根分量、关闭边界和有限标记构成，但不是原 NS filtration 的有限证书，也不产生随 \(R\) 一致的证书半径。固定可和 \(w\)，原两标记截断质量为 \(v_A/v\)，保两对 \(\nu\) 标记的增广截断质量为 \((v_A/v)^2\)；不将此 TV 式套给 \(\rho\)-product vacuum 实验。每个固定源完成后才变化 \(R\)。[PD21–23](../work/positive-pin-deletion-loss-batch33.md)

## 12. PDS 去掉指定 Gaussian 的额外种子趋零前提

[PDS1–10](../work/pd-gaussian-scale-supplement-batch33.md)在两主稿和独审冻结后，明确接入已有 [LL 主稿](../work/linear-overlap-scale-completion-batch21.md)的 LL2–4 及[原完整独审](../work/review-linear-overlap-scale-completion-batch21.md)。其实际态估计对所有实 \(R\ge2\) 给
\[
 \lambda_R\le A_\lambda R^2,\quad
 v_R\asymp R^3\lambda_R,\quad W_R\asymp R^3,\quad
 w_R(x)\lambda_R\le F_{R,x}\le\lambda_R .
\]
由 \(F_x\le\lambda_R\) 得
\(\sum w_xF_x^3\le\lambda_R^2v_R\)；
由 \(F_x\ge w_x\lambda_R\) 和
\(\sum_xw_R(x)^4\asymp R^3\) 得相反方向
\(\sum w_xF_x^3\ge cR^3\lambda_R^3\)。
分别使用 \(v_R\) 正确方向的双边估计，得到
\[
 \boxed{s_R\asymp\frac{\lambda_R}{R^3}
              \asymp\frac{v_R}{W_R^2}\le\frac CR.}
\]
这不使用 susceptibility 的更强下指数、regular variation、纯幂幅度、H 或 SQ。

结合 PD 的精确分解，
\[
 \boxed{\delta_R-p_{{\rm out},R}
 \asymp\lambda_R/R^3,\qquad
 0\le\delta_R-p_{{\rm out},R}\le C/R.}
\]
因此对任意明确满足 \(R_n\to\infty\) 的实尺度序列，
\[
 \delta_{R_n}\to0
 \quad\Longleftrightarrow\quad
 p_{{\rm out},R_n}\to0 .
\]
这是加性趋零等价，没有断言 \(p_{{\rm out},R}/\delta_R\to1\)；后者还需 \(s_R=o(\delta_R)\) 等额外输入。

实际 vacuum 实现的两种未重归一事件概率一律至多
\(v_R/W_R^2\le C/R\)，即使未假设缺额趋零也会消失。它们不能直接提供常数概率的原证书，保留归一后的等式则仍正确。另有
\[
 \sup_x\frac{2F_{R,x}^2}{v_R}\le C/R,
 \qquad E_{\pi_R}\frac{2F_{R,x}^2}{v_R}=2s_R .
\]
未给远端 root 的一致点态正下界，也未由小减项制造正的 \(E_\pi Y\)。

## 13. 六份前沿报告：已付部分和采用深度都更新

下表均属 **native 全文报告阅读**。原报告列出的主稿 PASS 归属于原审者，本批未因此新审其链接证明，也没有将这些接口倒作 POS／PD 的前提。完整读取账在 [d52 四报告包](../input/frontier-d52-batch33.md)和[两快照补包](../input/frontier-two-snapshots-batch33.md)。

| 报告 | 本次承认的进展 | 仍需保留的界限 |
| --- | --- | --- |
| peer333 PCC，127 LF | 同一假设坏尺度族、uniform 初始 \(L^p\) 下，实际原 \(P\) 中弱 prospective core source 与非零横向核响应有正概率命中；另给完整源一阶 origin clock | 不再误列“只有正占用”；合法终末 odd trial 的正重叠仍缺，晚索引另需原 H/P39；prospective source 不等于擦除后的新 core source |
| peer333 NC/NQ，350 LF | 确定 near-complete 窗的全有限强度中心化条件方差，完整 raw-even 由支持源 predictor 的随机平方逼近 | 原 SQ 假设分支；不是 adaptive window，也不许用 full predictor 随机平方替代而不付 \(L^4\)/UI；raw-even 本身不必趋零 |
| peer335 UR/CA，283 LF | 原 Gaussian 有限单环／cactus 每保留环至多三活跃端口的第四平方预算及相对三阶响应，允许环数增长 | 保原 \(q,F,V\) 和一次 TP 预算；不外推一般 cubic 多环块。CT／peer336 的既有机制和优先归属保留 |
| peer331 P41 FT/RI，277 LF | 原 active-pool first-arrival 的精确源流与非负额外删边 covariance 成本；独立流匹配到共同核的真实权重分解 | \(s^2/[V(s+r)]\) 中 \(r\) 及跳前匹配权、向上变化尚未支付；新超鞅不自动付 unsigned 总费 |
| peer333 CGP，113 LF | 原自然完成测度的全 trace 盒／完整时钟转移；原 plus-pin 保完整扇区混合权和 covariance 项 | uniform 初始 \(L^p\) 及另给正完成质量；指定单射线上包络发散只关闭该证书，不证明真实费用发散 |
| peer333 SWQ，152 LF | 任意确定 signed \(\lvert b\rvert\le w\) 的观察支撑目标；另给不需 SQ／缺额趋零的全实 trial-square 显式误差 | 渐近统一部分仍限原 SQ；\(sup\,E\) 不是 \(E\,sup\) 或 native adaptive。近完整重合归功 NC/NQ；full predictor 随机平方和正宏观删除均值未付 |

前四份原 fetch pin 为 d52d55600b8c7fb810ba9b6d0dac05c7bffeb707；CGP 为 b235ff…；SWQ 为 03cb5f…。SWQ 在 B33 内容基线不存在，只在后续保存观察中出现。六份共 91,545 B／1,302 LF。输入镜像、累计 status 和回执不被算作额外 canonical 研究报告。

## 14. 本批对原问题的实质作用与剩余证明责任

POS 更明确地说明：原 Gaussian 空间尾与原 \(Q\) 一阶访问并非缺失项；目前需要的是实际弱源段与振幅共同出现时的逆源或其他联合控制。仅把一个无指数时钟与一个有源平方支付并列，无法取消两个权重。

PD/PDS 则把正 pin 路线的关键下界定位到：在保完整原记录、额外目标仍独立服从 \(\nu\) 的规范化增广中，两个目标都未被 \(C\) 删除，却因删 \(C\) 失去 FK 连接的概率 \(p_{{\rm out},R}\)。直接命中目标的质量与实际 vacuum 实现的未规范化成功概率都至多为消失的种子尺度；下一步正下界应落在存活目标损失或足够强的 separator 上。

| 原始义务 | 本批后的状态 |
| --- | --- |
| 原模型的尺度一致非高斯量 | \(p_{\rm out}\) 与缺额的加性等价已明确，统一正下界未证 |
| 无源／无幸存折扣的原 NS 时间支付 | POS 保留 \(s_k^{2\theta}\)，逆源联合成本未付；BK／PV／RM 已付子类保留 |
| 任意坏实尺度与指定 H/SQ 的交会 | 本批不放宽；PDS 本身不需 H/SQ，PCC/后验假设族仍保持原量词 |
| 固定纯幂 \(c_{\rm norm},\Delta_\sigma\) 和全部实网格唯一性 | 未证；既有方差规范紧性与子列接口不代替此项 |
| 同一极限的全部 Schwartz 混合矩、非高斯与完整 OS／聚类 | 既有条件性／子列结论继续按来源保留，原联合要求未完成 |
| 规范化 Riesz 两点、分离光滑与完整 Möbius／SCT | 未证；本批无新增物理 Ward 或 SCT 主项闭合 |

下一批已独立形成目标邻域与真实终末 active-field 预测候选 TH，另有 CGP 主审的后续完整对照。TH 的完整非作者 PASS 已在本批汇总与导航初稿形成后收到，将在下一批单独处理；本批历史初稿中“审查中”的文字保留其制作时点。它们不作为上表或 POS／PD／PDS 的证明前提，本批也不预先声称 TH 已发布。

## 15. 来源保全、两处摘要纠正与当前绑定

本批保留 28 份不可变原件，共 1,311,938 B：

| 原件组 | 数量 | 字节 | 用途 |
| --- | ---: | ---: | --- |
| POS 与 PD 作者／完整审者正文、账本、freeze | 12 | 182,645 | 两项经过独立审查的数学对象 |
| 来源准备 v1 三件＋v2 三件＋可逆修订 | 7 | 1,015,202 | 原四账、四 freeze 的结构和完整 UTF8 可恢复 |
| PDS 主稿／来源／freeze | 3 | 46,852 | 后续已有合同组合与读域 |
| 四报告包与两报告补包，各三件 | 6 | 67,239 | 六个 canonical 报告的真实 pin、角色和范围 |

来源准备 v1 的派生 JSON／memo 各有一句误把 PD 的 \(C\) 写成单 first-current 分量。PD 原主稿、独审和原账一直正确。错误原件保留在 [v1 历史](../input/batch33-history/source-preparation-v1.json)；[两处可逆记录](../input/source-preparation-versions-batch33.json)给逐字正反替换，当前摘要采用 v2 的原 sourced-plus-vacuum 支撑并分量。没有修改十二数学／审稿原件或回填历史读取。

四原 source arrays 有 40 occurrences、20 个不同 blob，保留顺序、各 actor 的 actual_reading/reviewer_actual_reading、角色、历史 null/pending 及嵌套原作者记录。86 个嵌套本地身份声明和 38 个历史 canonical 声明都核同；后者为 13 个不同 \((ref,path,blob)\) 三元组，来自 2 个原 ref，不误称 13 个 ref。

PDS 后加 4 个来源 occurrences：LL 主审两件已在原 20 中，PD 主审两件属于本批新十二件；再加 6 个报告 occurrences，合 50 个有各自角色的顶层来源记录、28 个不同来源身份。B33 基线中 25 个已发表身份对应 51 条路径；后续保存观察为 26 个／52 条路径。两个 PD 新正文由本批路径绑定，SWQ 的后到身份另列。含报告的历史绑定为 19 个三元组／5 个原 ref。新 external primary 对象与新 primary 阅读均为零。

## 16. 执行、最终检查与发布约束

数学程序、枚举、模拟、symbolic 实验和旧 checker 执行均为零。元数据验证覆盖完整字节、JSON 可恢复性、来源 pin 与全部旧文件保护，不代替数学证明。

实际执行记录保留偏离：native 最初两次 B33 元数据 Python 调用未经 uv，已在原四报告账本披露；指出后完整重核，随后所有 Python 使用仓库规定的 uv。第 32 批真实执行账户保留在其独立回执，本批不重写旧冻结报告。新的缓存保存多出一个末尾 LF 和 root 元数据脚本的初次 patch／手填总字节断言失败均在对应记录中保留，核准后才继续；没有数学内容改变。

六个导航按明确的可逆操作更新，其他 668 个本 unit 旧叶（665 本地、3 remote-only）及所有其他 unit／根目录叶都受保护。正式采用前由 native 检查四份汇总对象和导航，见[整组转录检查](../work/check-batch33-report-transcription.md)。发布另取 fresh main 与完整未截断树；发现同 unit 并发变化即重新整合，使用 expected_sha、force:false，并比较全部未选 mode/type/blob。

[Manifest](../check/batch33-manifest.json)只记录实际冻结与检查状态；研究提交后的每一份完整 raw 正文以及另一次独立回执必须逐字回读后，才记为发布完成。未来提交父和回执父不写成已发生事实。原始非高斯共形标度极限仍未被证明或反驳。

