# Ising 3.3.8 · Batch 29：真实分母下的全部奇偶 leaf 乘积证书仍然衰减

日期：2026-10-12 UTC。

本批次完整主稿为
[full-parity-leaf-product-obstruction-batch-29.md](../work/full-parity-leaf-product-obstruction-batch-29.md)。
唯一新证明作者是 **/root/linear_response**；**/root / Lacia**
完成全部 **LP1–LP26** 及所有未编号步骤的
[完整非作者审查](../msg/review-full-parity-leaf-product-batch-29.md)，
结论 **PASS，必修修改 0**。作者随后实际全文读取并接受审稿，
记录在 [formation §6](../msg/formation-full-parity-leaf-product-batch-29.md)。
本报告与来源账由 /root/remote_intake 编写，其全文摄取不增加独审票。

**本批次的新结果**是：不再限制两个奇度端点，不再用
\((1+t)^{|B|}\) 代替真实分母，并允许使用更大的当前 exterior 法。
把由此形成的 leaf 乘积证书对所有有限块形状、大小、packing
和恢复顺序取最大，仍有
\[
 0\le E_\nu\mathfrak L_{K_H}(w)
 \le\min\!\left\{V,\frac{12c_0}{t}F_*^2\right\},
 \qquad c_0=2t(1-t)(1-p)^4 .
\]
对原方差一 Gaussian、每个实数 \(N\ge4\)，因此
\[
 E_{\nu_N}\mathfrak L_{K_H}(w_N)
 \le\frac{12c_0}{t\,n_{{\rm eff},N}}
 \le\frac{12c_0}{t c_{\rm eff}N}\longrightarrow0 .
\]
这里衰减的是准确界定的一族**真实响应下界证书**。
它不是对真实响应的上界。原始“三维临界 Ising 模型的非高斯共形
标度极限”问题仍为 **OPEN**。

## 1. 沿用原目标和原概率法

在有限自由立方子图中先证明固定图、固定删边集的不等式；
无限结论采用指定的三维临界自由 Ising/FK 法。
所有删边操作保留顶点，源 \(w\ge0\) 在抽样前固定、非零；
无限体积中要求可和。记
\[
 \begin{split}
 t&=\tanh\beta_c,\qquad p=1-e^{-2\beta_c}=\frac{2t}{1+t},\\
 G_J(x,y)&=\varphi_J(x\leftrightarrow y),\quad
 F_J(z)=\sum_xw_xG_J(z,x),\quad F_*= \sup_zF_E(z),\\
 V&=\sum_{x,y}w_xw_yG_E(x,y)>0.
 \end{split}
\]
每一步都使用同一个二次目标
\[
 S^K(\omega)=\sum_{x,y}w_xw_y
  1_{\{x\leftrightarrow y\text{ 只通过 }\omega\cap(E\setminus K)\}},
 \quad
 R_K=E_{\varphi_E}S^K-E_{\varphi_{E\setminus K}}S^K .
\]
因此 \(0\le R_K\le V\)。已恢复的 K 边可以改变分布，却始终不进入
这个目标允许的连接路径；上法仍是原全图法，下法仍是真正删去全部 K 的法。

原历史权重保持为
\[
 \nu(x,y,h)=\frac{w_xw_yG_E(x,y)}{V}\,\pi_{x\to y}(h).
\]
\(\pi\) 是原固定邻居次序的 parity exploration，包含全部零查询和
对角空历史。固定源对的终止性使用 BH 已采用的无 M0 的 HC completion；
没有更换 history law、删除历史分母或增加未加权查询数矩。

## 2. 当前 exterior 与全部奇偶标记

对任意有限偶集合 \(A\)，令 \(I_A\) 表示每个 open cluster 都含有
偶数个 A 标记，\(\Psi_J(A)=E_{\varphi_J}I_A\)。
空集合取 \(\Psi_J(\varnothing)=1\)；两点时才化为通常连接概率。
合并簇保持这个事件，所以它随边状态和图单调增加。

当前图 \(J\) 满足 \(E\setminus K\subset J\subset E\)。
对 retained leaf \(f=\{a,z\}\notin K\)，区分
\[
 L_{J,a}=J\setminus\operatorname{star}(a),
 \qquad
 H_{K,a}=E\setminus(K\cup\operatorname{star}(a)).
\]
质量
\[
 M_{K,a,z}
 =\sum_{x\ne a}w_x1_{\{z\leftrightarrow x
                              \text{ 只通过 }H_{K,a}\}}
\]
只允许真正 H 图中的路径，但其期望
\(\widehat F_{K,J,a}(z)=E_{\varphi_{L_{J,a}}}M_{K,a,z}\)
使用当前 exterior 法。主稿证明
\[
 F_{H_{K,a}}(z)\le\widehat F_{K,J,a}(z)\le F_E(z)\le F_* .
\]
这个区分保留了之前恢复边对外部法的影响。

对非空偶集合定义
\[
 m_{K,J}(A)=
 \max_{\substack{a\in A\\\{a,z\}\in E\setminus K}}
 w_a\widehat F_{K,J,a}(z)
       \Psi_{L_{J,a}}(A\triangle\{a,z\}).
\]
没有 eligible leaf 时取零；空 A 的 m 也取零。
对称差删除 a 并切换 z 的标记，涵盖 z 原本已在 A 内以及转移后为空的情形。

## 3. 精确展开、完整 leaf 转移与真实分母

尚未恢复的块 \(B\subset K\) 与 J 不交。其对旧坐标的精确密度为
\[
 \frac{D_B}{Z_{J,B}},\qquad
 D_B=\sum_{C\subset B}t^{|C|}I_{\partial C},\qquad
 Z_{J,B}=\sum_{C\subset B}t^{|C|}\Psi_J(\partial C).
\]
\(\partial C\) 是 C 的奇度顶点集合；分母使用恢复当时真正的 J。
对应的同目标增量为
\[
 \Delta_B
 =\frac1{Z_{J,B}}\sum_{C\subset B}
     t^{|C|}\operatorname{Cov}_{\varphi_J}(S^K,I_{\partial C}).
\]
所有协方差非负。空边界项，包括非空环子集，协方差为零；
它们的权重仍完整留在分母。每个非空偶边界都进入新证书，
不再只选两个奇端点。

对 \(a\in A=\partial C\)，J 中至少缺一条 incident B 边。
保留 f 后，其他当前存在的 incident 边至多四条，全部关闭的真实概率
至少为 \((1-p)^4\)，包括关闭此前恢复边的费用。
总协方差分解的两部分都已证明非负，故可以支付这个事件的真实概率，
而不是将实际实验条件化后忽略代价。

关闭后 leaf 位 \(Z\) 独立于 \(\varphi_{L_{J,a}}\)，服从 Bernoulli(t)。
两个分支准确给出
\[
 I_A=ZJ_A,\qquad J_A=I_{A\triangle\{a,z\}},
 \qquad
 S^K=S_{\rm ext}^K+w_a^2+2w_a ZM .
\]
Z 关闭时 a 是带单个标记的孤立簇；打开时一个标记转移到 z，
已有的 z 标记按模二抵消。主稿完整展开条件协方差并得到
\[
 \begin{split}
 \operatorname{Cov}(S^K,I_A\mid\text{closures})
 &\ge2w_at(1-t)E_{\varphi_L}(MJ_A)\\
 &\ge2w_at(1-t)E_{\varphi_L}M\,E_{\varphi_L}J_A .
 \end{split}
\]
对每个 C 分别最大化 eligible leaf，再正向求和，定义
\[
 \mathcal L_{K,J}(B)
 =\frac{c_0}{Z_{J,B}}
   \sum_{\substack{C\subset B\\\partial C\ne\varnothing}}
      t^{|C|}m_{K,J}(\partial C)
 \le\Delta_B .
\]
不同项选择的关闭事件无须同时发生；被相加的是同一当前法下已经成立的数值界。

真实分母支付全部正项的关键是另一条自由图比较：
\[
 \Psi_J(A)\ge
 \Psi_{L_{J,a}+f}(A)
 =t\,\Psi_{L_{J,a}}(A\triangle\{a,z\}).
\]
这不是条件事件，因此不用另乘关闭概率；前面真正 leaf 条件化的费用仍保留。
令 \(\eta_w(B)=\max_{v\in V(B)}w_v\)，便有
\[
 \mathcal L_{K,J}(B)
 \le\frac{c_0F_*}{t}\eta_w(B)
 \left(1-\frac{\sum_{\substack{C\subset B\\\partial C=\varnothing}}
                            t^{|C|}}{Z_{J,B}}\right)
 \le\frac{c_0F_*}{t}\eta_w(B).
\]
由此无需估计块大小、路径数量或
\((1+t)^{|B|}/Z_{J,B}\)，也无需新的临界温度数值。

## 4. 对全部分块和恢复顺序最大化后仍有同一费用

对 K 的任意有序非空分块，按真正当前图恢复并累加
\(\mathcal L_{K,J}(B)\)，再对所有有序分块取最大，得到
\(\mathfrak L_K\)。K 固定有限，所有选择有限；空 K 对应空分块。
任何部分 packing 可以用剩余单边补完。

同目标 telescope 给
\[
 0\le\mathfrak L_K\le R_K\le V.
\]
每块选取一个达到最大源权的顶点及本块一条 incident 边。
不同块的所选边不同，即使块共享顶点也不妨碍一次边端权预算：
\[
 \mathfrak L_K\le
 \min\!\left\{V,\frac{c_0F_*}{t}
                    \sum_{\{u,v\}\in K}(w_u+w_v)\right\}.
\]
对顺序、当前分母或 leaf 的最大化不会重新产生块数因子。

当前 L 的两个因子分别支配真 H 中的对应因子。
取两点边界并用 \(Z_{J,B}\le(1+t)^{|B|}\)，逐块包含 AP28 的
粗分母两端点证书，故 \(\mathfrak C_K\le\mathfrak L_K\)。
这是 LP22 已证明的定义比较，不将 AP 证书等同于完整块协方差。

## 5. 原历史下的 12 常数与全实 Gaussian 衰减

每条真实查询边赋给查询当时的 active endpoint，每个真正访问顶点
至多六条边。零查询的另一端无须被访问。BH 重导的原 hit 界与该映射给
\[
 \nu(a\in V_H)\le F(a)^2/V,\qquad
 \sum_{\{u,v\}\in K_h}(w_u+w_v)
 \le\sum_{a\in V_h}\left(6w_a+\sum_{|d|_1=1}w_{a+d}\right).
\]
在完整平移不变临界自由态中，令
\(X=\sum_aw_a\sigma_a\)、\(X_d=\sum_aw_{a+d}\sigma_a\)，则
\[
 \sum_aw_{a+d}F(a)=E(X_dX)\le V,\qquad F(a)^2\le F_*F(a).
\]
零位移系数六加六个邻居位移，于是准确得到
\[
 E_\nu\!\left[F_*\sum_{\{u,v\}\in K_H}(w_u+w_v)\right]
 \le12F_*^2 .
\]
这里每块选择的最大源权顶点不必被访问；真正支付访问次数的是查询边的
active-endpoint 映射。这一区别已在主稿与完整审查中核清。

这里使用完整 Gaussian 及其真实方差归一化
\[
 g_N(x)=e^{-|x|_2^2/N^2},\qquad
 A_N^2=\sum_{x,y}g_N(x)g_N(y)G_E(x,y),\qquad w_N=g_N/A_N .
\]
PB 已证明这个原 Gaussian 的 \(V_N=1\)、
\(n_{{\rm eff},N}=F_{*,N}^{-2}\ge c_{\rm eff}N\)，对所有实 \(N\ge4\)
成立。因此除本报告开头的均值上界外，对每个 \(\epsilon>0\) 还有
\[
 \nu_N\{\mathfrak L_{K_H}(w_N)\ge\epsilon\}
 \le\frac{12c_0}{t\epsilon c_{\rm eff}N}.
\]
这允许 block 长度、形状和奇端点数任意增长。

限序保持为：固定 K、有限源和分块，在自由增盒中用有限连接路径 witness
传递任意有限 parity 事件；分母至少为一，固定关闭事件的条件量用概率比值
传递；再以尾质量 \(\epsilon\) 对二次量的 \(2W\epsilon\) 控制恢复可和源。
固定 K 的有限和、选择与最大化随后传递，再按已完成的原历史法平均，
最后才改变 Gaussian N。没有假定 \(W_N\) 对 N 一致有界。

## 6. 本批次排除的路线和仍未支付的量

仅扩大块、纳入更多奇偶项、使用真实分母或优化恢复顺序，不能通过上述
leaf 乘积构造得到正的宏观证书质量。其余量必须按另一个实际证明判断。

| 量 | 本批次为何没有给出相同上界 |
|---|---|
| \(E_L(MJ_A)\) | FKG 只给它大于等于乘积；LP 上界作用于乘积，方向不能倒转。 |
| LP14 中其他非负协方差项 | 定义证书时没有保留这些量，上界不自动覆盖它们。 |
| 关闭事件外的贡献和完整 \(\Delta_B\) | 支付并保留一个局部条件下界，不等于控制整个增量。 |
| 真实 \(R_K\) 及其原平均 | 已证 \(\mathfrak L_K\le R_K\)，没有反向比较。 |

有限 K 的正响应和 OF/CF 的衰减阶下界仍与本结果相容。
原题要求的固定纯幂常数与维度、全正实格距的唯一非高斯
\(\mathcal S'\) 场极限、全部 Schwartz 混合矩、完整 OS 与聚类、
光滑分离核及有限像 Möbius/SCT 协变性，仍未由这里得到。

精确主稿、审稿、历史与最终形成记录、来源身份和实际读域见
[batch-29-source-ledger.json](../input/batch-29-source-ledger.json)。
报告作者完整读取 LP442、审稿206、交审 formation168 及随后真实追加的
169–208 行；这些读取属于报告摄取，不是另一份 LP 独审。
peer 的 SP/HS/HC 当前与旧冻结差别继续采用 BH 的来源账，不虚称本报告
新读了这些外部全文。AP 审稿接收发生在 LP 形成之后，未倒写进冻结主稿。

数学程序、数值实验、图枚举、CAS、形式证明器与旧诊断重跑均为 **0**。
文档身份和来源绑定核对只通过 uv run；本任务只编写本报告和来源账，
未修改数学冻结件、其他 unit 或共享文件。

