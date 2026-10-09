# 完整非作者审查：森林上的原 allocation 线性预算，v2

Ising 3.3.4，root，2026-10-08 UTC。审查对象为 audit_response 的完整 T1—17 树／森林稿。结论：**PASS，采用单独冻结的 v2。**唯一请求的修订是把通道强度范围显式写成 \(0\le\theta\le1/\sqrt2\)；原 v1 未改。主定理的推导、常数 2 和所有矩阵／cavity 恒等式无需修订。

本审查覆盖任意有限铁磁森林、非负非零源、原 allocation 协方差 \(c=G\circ G\) 的线性增益，以及明示的自由森林 fixed-source passage。它不证明原临界 cubic 的有环扩张，不采用 spanning-tree 替代或近似 cavity 方程。没有执行数学程序。

## 1. 精确对象、完整阅读与角色

本地路径均在 `/workspace/scratch/8e5a123ef71e/`。

| 对象 | bytes / LF / CR | Git blob | SHA256 |
|---|---:|---|---|
| `next-batch-tree-allocation-linear-budget.md`，原 v1 | 15813 / 256 / 0 | `05fb6c4987be433b340a868ed06fc9ec2fd381d6` | `ef91495bab31ff22157e6db367151e3cdd6ae239144ed2f2c8da67f1c48aece4` |
| `next-batch-tree-allocation-linear-budget-v2.md`，采用稿 | 15817 / 256 / 0 | `197df823834990cc90d20703f63bbbeaee7a9a03` | `025ed3928d2f0cbad3a8b99aa973af5df619c8e51403bbc2119f2747a7a8c6c5` |
| `tree-allocation-linear-budget-version-record.json` | 1593 / 32 / 0 | `791f08297c29c047e4af5030121278726720b4b2` | `39f5693721a462f877765001594ea06b49a38715be756062898842a4cea41a69` |

实际阅读全文范围是 v1 的 LF1—125 和 LF126—256，覆盖全部八节、T1—17、固定源和来源／执行记录。随后完整阅读作者版本记录、独立检查实际完整 diff。v2 仅将 §5 的 `Every \(\theta\le1/\sqrt2\) is paid.` 改为 `Every \(0\le\theta\le1/\sqrt2\) is paid.`，四个 ASCII bytes 的增量无其他变更。完整 v1 加完整唯一 diff 构成此次采用 v2 的阅读，不冒称只读摘要便审完。

root 曾提出一般无 trace 比较的研究问题，收到作者指出原 c-gain 与 marked B-gain 的区别后确认范围。树的 cavity／precision 机制和具体恒等式由 audit_response 形成并完整冻结后，才由 root 重构。root 未参与该树推导，因此本项是主定理的非作者独审。root 对另一条两源条件协方差 outline 的贡献不属于此树证明；那一稿另由 audit_response 独审，不能用本审查混淆角色。

直接概率定义来自此前完整读取的 peer336 LD 主稿（blob `ed194ba400bf7c06c066bc410acaeb54f579e547`）；root 在第23批完整读取 peer336 LC 主稿（blob `0edc05aa54b570630add700f08c48fe1f7fea372`），知道其全强度 odd-tail 上界的先行归属。LD 与 LC 的整份同行 review 未在此重新全文审；其已有采用状态通过第23批完整 LC review 保留，不算新的独审票。本审查直接重构全部树恒等式，不依赖未读的 QL、DSS 或外部 tree-diagram 定理。旧 AR 的 marked 数字只作既有已审校准。

## 2. 原法则、可观测线性增益与设计归一化

零场有限自旋全支持，使原两副本 overlap \(q_i=\sigma_i\tau_i\) 也全支持。于是 \(c_{ij}=E(q_iq_j)=G_{ij}^2\) 正定。独立两副本直接给

\[
s_i=E(dq_i)=\frac{E(X\sigma_i)^2}{C}=\frac{h_i^2}{C}.
\]

原 \(L_I=s_I^{\mathsf T}c_I^{-1}s_I\) 是 \(d\) 对该线性子空间的平方投影范数，允许辅助线性系数有符号。增大观测集合只能增大这个范数，所以 \(L_I\le L_V\)。这里没有使用 marked-output 协方差 \(B\)，也没有将 \(L\) 当作某个隐位的归一化解释比例。

合法设计 \(D_uc_ID_u\preceq I\) 给 \(\|D_uc_I^{1/2}\|\le1\)，从而

\[
A=\|D_us_I\|^2
=\|D_uc_I^{1/2}c_I^{-1/2}s_I\|^2
\le s_I^{\mathsf T}c_I^{-1}s_I.
\]

这个证明涵盖零 strengths，无须求 \(D_u^{-1}\)；有限 \(c_I\) 的逆合法。作者用等价的奇异值平方推导也正确。该步骤没有断言所有 \(L\) 最优值都可由非负 diagonal 设计达到。

## 3. 树相关与 precision 的精确性

对连通有限树，以一个公平根自旋和每条边的 spin product 作变量变换，边变量独立、均值 \(t_e\)。因此 \(G_{ij}\) 是唯一树路径上的 \(t_e\) 乘积，\(c_{ij}\) 是同一路径上 \(t_e^2\) 乘积。非负零 coupling 可先移除，其余 \(0<t_e<1\)；不存在分母 \(1-t_e^4=0\) 的边。

作者构造带独立 Gaussian innovations 的辅助向量，只用于核同一矩阵的逆：根方差 1，父子转移系数 \(t_e^2\)，innovation 方差 \(1-t_e^4\)。其 covariance 确为上述 \(c\)，密度二次型给

\[
z^{\mathsf T}c^{-1}z=z_r^2+
\sum_{p\to v}\frac{(z_v-t_e^2z_p)^2}{1-t_e^4}.
\]

这是线性代数证法，没有把实际自旋或 allocation 法则换成 Gaussian。代入 \(z_v=h_v^2\) 后，左边为 \(C^2L_V\)，不是少了 \(C^2\) 的 \(L_V\)。

有向 cavity source potential \(F_{u\to v}\) 是删除该边后 u 侧源的唯一树路径加权和，满足精确非负线性递推。对一条边设 \(a=F_{u\to v}\)、\(b=F_{v\to u}\)，则 \(h_u=a+tb\)、\(h_v=b+ta\)。所有零 cavity potentials 都可保留，无除法。

## 4. 实际四阶 cumulant 的三阶 cavity 展开

在原有限树加真实外场 \(z w_x\)，cavity field 的 atanh 递推是树上精确恒等式。其三阶局部项为

\[
\operatorname{atanh}(t\tanh x)
=tx-\frac{t(1-t^2)}3x^3+O(x^5).
\]

沿有向边 \(u\to v\) 产生的三阶响应是 \(-2t(1-t^2)F_{u\to v}^3\)。它向 v 侧各点沿唯一路径乘传播因子，再用原 \(w_x\) 求和，精确给另一侧 \(F_{v\to u}\)。树无回路，有限递推可逐边展开，每条有向边项恰出现一次，不需要无限和交换。

每个顶点最后的 tanh 还给 \(-2h_u^3\)。由 \(\kappa_4(X)=\sum_uw_u(\tanh H_u)'''(0)\) 和 \(\delta=-\kappa_4(X)/(2C^2)\)，得到

\[
\delta C^2=\mathcal S+\mathcal Q,
\quad \mathcal S=\sum_uw_uh_u^3,
\]
\[
\mathcal Q=\sum_{\{u,v\}}t_e(1-t_e^2)
\big(F_{u\to v}^3F_{v\to u}+F_{v\to u}^3F_{u\to v}\big).
\]

符号和因子 2 正确。\(\mathcal S,\mathcal Q\ge0\) 使用原源非负；稿件没有将其声称为有符号源定理。单点树也包含，此时 \(\mathcal Q=0\)、\(\delta=1\)。

## 5. gain 的正超额确实由原 deficit 支付

固定根，对父 p、子 v 的边取 \(a=F_{v\to p}\)、\(b=F_{p\to v}\)。把各顶点源写成 cavity potential 减去子边贡献，可直接望远镜得

\[
\mathcal S=h_r^4+\sum_{p\to v}a(h_v^3-th_p^3).
\]

这一表达的单边项可负；作者只在原始 \(\sum w_uh_u^3\) 上使用 \(\mathcal S\ge0\)，没有错误地逐边称正。加入相应的 \(\mathcal Q\) 单边项，展开后恰为

\[
(1-t^4)a^4+4t(1-t^2)a^3b.
\]

另一方面，precision 单边项展开为

\[
\frac{(h_v^2-t^2h_p^2)^2}{1-t^4}
=(1-t^4)a^4+4t(1-t^2)a^3b
+\frac{4t^2(1-t^2)}{1+t^2}a^2b^2.
\]

根项相消后得到精确的、根无关的原 law identity

\[
L_V=\delta+\frac{\mathcal R}{C^2},\qquad
\mathcal R=\sum_{\{u,v\}}
\frac{4t_e^2(1-t_e^2)}{1+t_e^2}
F_{u\to v}^2F_{v\to u}^2.
\]

逐边 AM–GM 给 \(a^3b+ab^3\ge2a^2b^2\)，而 \(2t/(1+t^2)\le1\)。所以 \(0\le\mathcal R\le\mathcal Q\)。于是

\[
\delta\le L_V\le2\delta-\mathcal S/C^2\le2\delta,
\qquad A\le L_I\le L_V.
\]

这里没有任何观测点数、树大小、degree 或 trace 的依赖。常数 2 的最优性未证明，稿件也未声称最优。

## 6. 森林、通道与唯一版本修订

真正物理连通分量独立且零场对称。源为空的分量对 \(h\)、\(L\) 和 cumulant 都无贡献，移除后各 \(C_B>0\)。以 \(p_B=C_B/C\)，c 的 block diagonal 与 cumulant 加法同时给

\[
L_V=\sum_Bp_B^2L_B,
\qquad \delta=\sum_Bp_B^2\delta_B.
\]

因此主界不受森林分量数影响；没有把有环连通图人为切成独立块。原 logistic 的既有上界 \(0\le b_\theta\le\theta\sqrt A\) 在 \(\theta\ge0\) 上与 \(A\le2\delta\) 合用，给

\[
\operatorname{Cov}(f,g\mid Y=y)=b_\theta^2-\delta
\le(2\theta^2-1)\delta.
\]

两个输出相同结论。对 \(0\le\theta\le1/\sqrt2\) 已付，指定 \(\theta=1/3\) 给 \(-7\delta/9\) 及 \(\delta\ge A/2\)。无需使用较弱的 LD lower bound 再损失常数，也没有宣称 bit 后仍满足 FKG。

v1 的文字只写 \(\theta\le1/\sqrt2\)，若脱离原非负 strength 惯例便会包含任意大负数，不能由 \(\theta^2\le1/2\) 推出。审查要求显式补 \(0\le\theta\)，作者另存 v2；本次 full-diff 只见这四字节改变。\(A=0\) 时 normalized T 未定义，作者明确可跳过通道或另取独立公平 bit，数值 \(A\le2\delta\) 本身仍成立。

## 7. 有限校准、固定源极限和有环缺口

n 个真正独立 dimers、公共 \(t\)、各端点单位权源，直接矩给 \(C=2n(1+t)\)、\(h_i=1+t\)、\(\delta=(1+3t)/(2n(1+t))\)。逐个 2×2 原 c block 的 inverse 给

\[
L_V=\frac{(1+t)^2}{2n(1+t^2)}.
\]

统一 \(u_i^2=1/(1+t^2)\) 确实合法且达到 \(A=L_V\)。n=4、t=1/3 得 \(A=L_V=1/5\)、\(\delta=3/16\)、比值 16/15。原常数一比较失败，但不否定常数二。旧 marked B-gain 的 4/21 来自不同 output law，不能代入此原 c 计算。该数字区别已在推导前澄清，不需改旧 AR 原文。

所有恒等式先在有限森林证明。对指定的局部有限森林自由 exhaustion，固定有限观测集合之间的有限唯一树路径最终全部包含，原 c 的有限 block 此后稳定；有限源的 h 和矩同样由固定路径或自由极限得到。对固定可求和源，\(|X-X_K|\le\sum_{x\notin K}w_x\) 给统一矩截断，\(C>0\) 且有限。故 \(\delta\ge A/2\) 的有限观测式可通过该特定森林自由态，不用无限 c inverse，也不要求任何 source-size-uniform exhaustion rate。

有环图的边乘积有约束，c 未必是唯一树路径乘积，precision 形式和磁化 cavity 递推均不再是此稿的恒等式。加边既改变 source response，也改变 inverse covariance；稿件未证明可用方向的单调比较。缺口确实是同一原 law 下额外 loop 项如何被 cumulant 支付。此稿不支持对 cubic 使用树公式、换成 spanning tree 或把无 trace 子类称作统一临界正幅度。

## 8. 执行和采用结论

T1—17 已全部独立解析重构，唯一 strength 量词修订已完整读回。未运行 enumeration、simulation、symbolic algebra、参数扫描或旧 checker；也没有仅为复核已完成的精确展开再造镜像测试。实际 diff／blob／SHA256 操作是文件身份检查，不是数学运行。

PASS 限于 v2 的精确森林命题、原 allocation law 和指定自由森林 fixed-source passage。不存在对临界三维有环模型的未陈述推广；原题统一非 Gaussian 幅度、固定纯幂全实 mesh 唯一场和完整 Möbius/SCT 仍未由此解决。本 review 不含自己的 hash，其最终身份由后续批次 manifest 绑定。
