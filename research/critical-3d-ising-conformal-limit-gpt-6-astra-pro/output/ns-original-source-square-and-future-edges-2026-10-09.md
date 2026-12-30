# P43：原前缀源平方预算与真实未来删边响应

Ising 3.3.1，2026-10-09 UTC。本批继续在原 NS 实验内计算实际源响应费用。原始“三维临界 Ising 模型的非高斯共形标度极限”仍未解决，O1–O5 全部开放。

本批得到的主要进展是：**保留原前缀源关联的平方后，完整终端响应以及真实未来边展开的完整绝对值平均，都能由原方差损失支付。** 这个结论保留实际回答后的完成权重，不需要平均查询次数，也不需要额外的终端源关联因子。另一条互补界以真正终端目标电流的核心命中量支付源乘积加权的响应。源平方尚不能从这些估计中除去；由有限分歧质量到无权响应或正捕获的比较也未建立。

## 1. 原始目标和接续位置

题目中的场始终是
\[
\Phi_a(f)=c_{\rm norm}a^{3-\Delta_\sigma}
\sum_{x\in\mathbb Z^3}\sigma_x f(ax),
\qquad c_{\rm norm}>0,\quad \tfrac12<\Delta_\sigma<1.
\]
需要固定纯幂归一化、全部实网格 \(a\downarrow0\) 上同一非零随机温和分布、所有固定实 Schwartz 混合矩，以及同一极限场的非高斯性、完整 OS／欧氏／聚类性质、分离点光滑核和全部允许 Möbius／SCT 协变性。现有必要条件、子列结果或条件接口都不替代这些联合量词。

| 原义务 | 本批结束时的状态 |
|---|---|
| O1：固定常数和纯幂指数 | 开放；没有构造所需固定归一化和指数。 |
| O2：全部实网格唯一场和混合矩 | 开放；没有将当前费用估计升级为无子列极限。 |
| O3：规定极限场的非高斯性 | 开放；本批支付带原源因子的真实响应，正捕获及所需无权费用比较仍缺。 |
| O4：同一最终场的完整公理 | 开放；本批没有补齐全部 OS／欧氏／聚类要求。 |
| O5：光滑核及完整共形协变 | 开放；本批不证明 SCT 或全部有限 Möbius 变换的协变性。 |

前批 [P42 报告](ns-terminal-square-response-and-transfer-2026-10-09.md)已完成终端非线性／平方响应上界，并用有限图精确反例排除一般删边转移捷径。本批处理其 NQ24 中真正的原前缀分母、目标选择和未来查询边，接续同一条原 NS 路线。

只读起点为 main [3574fcc6fcd9a6843a62c0be5bbbef6c3176560b](https://github.com/TheorySwampland/ising-model/commit/3574fcc6fcd9a6843a62c0be5bbbef6c3176560b)，本 unit 的 1,358 个 canonical 文件与 P42 回执一致。入库前再次读取实际 main [928423da5c2ec02244bc697da4fb1ff38cce76a1](https://github.com/TheorySwampland/ising-model/commit/928423da5c2ec02244bc697da4fb1ff38cce76a1)，本 unit 仍无变化；其他 unit 相对 P42 回执已有 313 项叶变化，按 tree SHA／type／mode 全部核对其保留范围。后到文件的元数据检查不算证明阅读。出版另用当时最新真实 parent 和非强制 expected-head 更新。

## 2. 本批采用范围、角色和来源

完整的新独立非作者审阅已通过明确范围：[新审稿](../work/review-p43-original-source-square-and-future-edges.md)及[完整审阅台账](../input/peer-audits/p43-proof-review.json)覆盖 ON307／作者台账414 LF、FE238／作者台账506 LF，共四件全部新鲜全读；新审稿 212 LF、台账 1106 LF，含 29 组解析检查，无必需数学修订。Root 也完整读取四件及完整新审阅，属于作者侧，不计独立票。

| 稿件 | 有界数学内容 |
|---|---|
| [ON：原完成源正规化与终端源可行性](../work/ns-original-source-normalizer-terminal-feasibility.md) | 原 heavy-answer 完成的精确分母；末源不可行但响应非零时的真实 target 分离；前缀源平方预算；终端 SP 源乘积预算。 |
| [FE：真实未来边混合响应](../work/ns-future-edge-mixed-response.md) | 逐边混合累积量的正负变差；整个实际完成双重和的绝对可积性；可支付的乘积／普通损失项；剩余源下降表达式及其源平方预算。 |

Root 提出了由已有 SD8 和 OC11 导出的前缀源平方完成预算，并参与其后续应用；这些贡献属于作者侧。作者原稿及原来源台账的 pending 阶段文字按原字节保留，当前采用由另附的新完整非作者审阅提供。没有把旧审阅、作者检查或哈希核对算作新独审票。

本批数学输入来自已发表的本 unit 原协议链，包括 SD、FD、OC、SP、SG、RI、KS、IH／CR 和 P42 NQ 的明确接口。没有新采用其他 unit 的数学证明，也没有把先前的外部来源阅读扩大为一次新的整篇原文认证。

## 3. 实际完成测度和最重要的新预算

保留原完整 Gaussian \(w_R\)、原 \(V=V_G(w_R)\)、第四阶亏损 \(\delta_R\)，以及单生成对记录法则 \(\mu\) 和独立原目标先验
\[
\pi(x,y)=\frac{w_xw_yG_0(x,y)}V,\qquad P=\mu\otimes\pi.
\]
在同一条完整原记录 \(\beta\) 中，\(H_k\) 是第 \(k\) 次查询前的真实删边图，\(S_{1,k}\) 是真实第一色名义源。原 CR 停止为 \(\nu\)，普通完成为 \(\tau\)，且在实际查询 \(k<\nu\) 上
\[
s_k=g_{H_k}(S_{1,k})>0,\qquad
R_k=\frac{g_{H_k}(S_{1,k}\triangle X)}
{G_0(x,y)s_k}\le\Lambda,\quad X=\{x\}\triangle\{y\}.
\]
旧初始事件、原保留区域和原 \(n_A\) 都保持不变。实际完成权重是
\[
h_\beta(x,y,k)=1_{\{k<\nu\}}1_{E_k}(L_k-L_{k+1}),
\qquad \sum_k h_\beta(x,y,k)\le1_A\xi.
\]
以下记
\[
\mathcal H_R(Y)=E_P\sum_k h_\beta(x,y,k)Y_{k,\beta},
\qquad M_R=\mathcal H_R(1)=\mathfrak D_A(E)\le\Gamma(A)\le3.
\]
这是一项有限完成积分，没有除以 \(M_R\) 变成概率。

新预算直接使用已有的精确 SD8：
\[
R_kv_ks_k^2\le\frac{\Delta\kappa_k}{d_k}
\le\Delta\kappa_k.
\]
这里 \(\Delta\kappa_k=(G_{H_k}(x,y)-G_{H_{k+1}}(x,y))/G_0(x,y)\)，\(d_k=1+t\,g_{H_{k+1}}(\partial e_k)\ge1\)，\(t=\tanh\beta_c\)。对于实际终端函数 \(0\le Y_{k,\beta}\le c_0R_k\)，其中 \(c_0\) 是固定有限非负常数，先作点态支配，才对可预测上界使用 OC11：
\[
\begin{aligned}
\mathcal H_R(s_k^2Y)
&\le c_0 E_P\sum_kh_\beta s_k^2R_k\\
&=c_0 E_P\sum_{k<\nu}1_{E_k}L_kv_ks_k^2R_k\\
&\le c_0 E_P\!\left[1_A\xi(1-\kappa_\beta)\right]\\
&\le c_0 B_p\,l_R^{\,r},
\qquad r=1-\frac1p,\quad 1<p<2,
\end{aligned}
\]
其中
\[
\kappa_\beta=\frac{G_{H_\beta}(x,y)}{G_0(x,y)},\qquad
l_R=E_P(1-\kappa_\beta)
=E_\mu\!\left(1-\frac{V_{H_\beta}(w_R)}V\right)\le\delta_R.
\]
最后一步只用同一 IP-H 家族在原初始标记测度 \(P_U\) 下已有的 \(\|\xi\|_{L^p(P_U)}\le B_p\)；由于 \(\xi\) 仅依赖初始标记，这也是它在完整原测度 \(P\) 下的矩界。这里没有把回答后权重换成补偿量后继续放在任意终端函数内部，也没有假设终端函数与目标标签独立。上界不含 \(\Lambda\)，但原前缀的 \(s_k^2\) 仍然保留。

## 4. 终端响应：两项互补支付和一个仍未付的无权平均

在每个选定原前缀冻结 \(S=S_{1,k}\)，沿真正未来删除保持这个旧源不变。定义
\[
T_{k,\beta}
=\frac{g_{H_\beta}(S\triangle X)
-g_{H_\beta}(S)g_{H_\beta}(X)}
{G_0(x,y)s_k}\ge0.
\]
GKS 删除单调性给 \(T_{k,\beta}\le R_k\)。因此上节直接支付完整终端响应的前缀源平方矩：
\[
\boxed{\mathcal H_R(s_k^2T)\le B_p l_R^{\,r}.}
\]

若末图中旧源不可行，即 \(s_{\beta,k}=g_{H_\beta}(S)=0\)，而终端响应不为零，则 \(x,y\) 必须处在末图的不同连通分量。这是有限源的分量偶性判据：同一分量内切换两个目标不能修复旧源的奇分量。于是这一部分满足
\[
0\le T_{k,\beta}^{0}\le\Lambda(1-\kappa_\beta),\qquad
\boxed{\mathcal H_R(T^0)\le\Lambda B_p l_R^{\,r}.}
\]
它保留原来选定的 \(\Lambda_R\)。若该原参数为 \(\delta_R^{-\theta}\)，仅在原参数已有 \(r>\theta\) 时，这个表达式才给出相应消失结论；本批不重选 \(\theta\)。

另一方面，在 \(g_{H_\beta}(X)>0\) 时，真正终端目标电流法则 \(P_{H_\beta}^{X,\varnothing}\) 的分配恒等式给
\[
\Theta_S=P_{H_\beta}^{X,\varnothing}(F_S)
=\frac{s_{\beta,k}\,g_{H_\beta}(S\triangle X)}
{g_{H_\beta}(X)}.
\]
完整暴露目标组件后，若它避开 \(S\)，外部是两条真空流，其可行性概率不超过 \(s_{\beta,k}^2\)。由于全部旧源属于实际核心 \(A_\beta\)，得到
\[
0\le\frac{s_{\beta,k}C_{H_\beta}(S;X)}{G_0(x,y)}
\le
\kappa_\beta P_{H_\beta}^{X,\varnothing}
\{K_x\cap A_\beta\ne\varnothing\}\le1.
\]
右边恰是 SP 的实际终端目标命中量；真实 padding 包含核心，故其原均值不超过 \(\delta_R-l_R\)。保留实际 \(h\) 后，
\[
\boxed{\mathcal H_R(s_ks_{\beta,k}T)
\le B_p(\delta_R-l_R)^{\,r}.}
\]
零目标关联、零末源关联、重复目标、空源及孤立点均按证明中的无除零约定处理。这个测试电流核没有替换原 NS 完成后实际残余的双真空核。

由于 \(s_{\beta,k}\le s_k\)，与前缀源平方界合并，还得到
\[
\mathcal H_R(s_ks_{\beta,k}T)
\le B_p[\min(l_R,\delta_R-l_R)]^{\,r}.
\]

仍未支付的是 \(\mathcal H_R(T^+)\)，其中 \(T^+=T1_{\{s_{\beta,k}>0\}}\)。现在已有前缀源平方和前缀／末源乘积两种实际矩界；它们都没有允许除去源因子。固定完整记录的源正规化也不会自动抵消它们。

## 5. 原回答核展开后，剩下什么分母

ON 同时把这个问题展开到真实 heavy-answer 完成。写 \(\mathfrak d\) 为原非桥查询的源行列式，\(s'_k=g_{H_k}(S_{1,k}\triangle X)\)、\(s_{2,k}=g_{H_k}(S_{2,k})\)。令 \(K_k^{\rm orig}\) **固定原较重第一色回答、按原第二色核及原 NS 继续到完成**，并定义这个核下的条件平均
\[
\overline C_k^+(x,y)
=K_k^{\rm orig}\!\left[
C_{H_\beta}(S_{1,k};X)
1_{\{g_{H_\beta}(S_{1,k})>0\}}\right].
\]
其中旧源 \(S_{1,k}\) 始终固定；\(n_k=|O_{1,k}|+|O_{2,k}|\) 是两色已查询奇边的计数之和。有限图上，\(\zeta_F\) 是删去 \(F\) 后的真空奇偶配分函数比；在临界无限图上，它表示原真空奇偶律中有限事件 \(\eta_F=0\) 的概率，即该固定 \(F\) 比值的有限体积极限。

无权可行终端平均的准确形式为
\[
\mathcal H_R(T^+)
=\sum_{k,\beta_k,x,y}
\frac{w_aw_bw_xw_y}{V^2}
t^{n_k+1}\zeta_{F_k+e_k}^{\,2}
1_{\{k<\nu\}}1_{E_k}L_k
\frac{s_{2,k}}{s_ks'_k}
|\mathfrak d_k|\,\overline C_k^+(x,y).
\]
这保留四个 Gaussian 系数、原目标及原源集合、真实回答选择和全部未来查询。分母中另一项来自真正的回答核。若直接说“前缀概率含一个源关联，所以所有分母都抵消”，就会漏掉这一项。

目标相关的行列式、\(L_k\)、停止标志和完成核都留在求和内。它们尚不能提出目标求和，把该式变成无权的 \(M_w^2\) 收缩。

## 6. 真实未来边：绝对可积和已支付的修正

固定原记录、原前缀 \(k\) 和旧 \(S=S_{1,k}\)，对真正未来边 \(r=k,\ldots,\tau-1\) 记
\[
s_r=g_{H_r}(S),\quad z_r=g_{H_r}(S\triangle X),
\quad G_r=g_{H_r}(X).
\]
三个量都随实际删边非增。令
\[
a_r=\frac{t}{1+t\,E_{H_{r+1}}\sigma_{\partial e_r}},
\]
则 NQ 的逐边混合三阶累积量可精确写成
\[
a_r\kappa_{H_{r+1}}
(\sigma_X,\sigma_S,\sigma_{\partial e_r})
=\Delta z_r-s_{r+1}\Delta G_r-G_{r+1}\Delta s_r.
\]
正变差的总和除以 \(G_0s_k\) 不超过 \(R_k\)；负变差与另一个非负乘积修正合在一起不超过 \(\kappa_k\le1\)。因此完整混合项满足
\[
\mathcal H_R\!\left(
\sum_{r=k}^{\tau-1}
\frac{\left|a_r\kappa_{H_{r+1}}
(\sigma_X,\sigma_S,\sigma_{\partial e_r})\right|}
{G_0s_k}\right)
\le(\Lambda+1)M_R<\infty.
\]
先证明这个绝对可积界，再交换实际目标、前缀和未来边的有符号求和；没有用“每条记录有限”代替整个平均的可积性。

定义三个非负真实未来量
\[
A_{k,\beta}=\sum_{r=k}^{\tau-1}\frac{\Delta z_r}{G_0s_k},
\quad
B_{k,\beta}=\sum_{r=k}^{\tau-1}
\frac{G_{r+1}\Delta s_r}{G_0s_k},
\quad
K_{k,\beta}=\sum_{r=k}^{\tau-1}
\frac{s_r\Delta G_r}{G_0s_k}.
\]
其中 \(0\le K_{k,\beta}\le1-\kappa_\beta\)，所以
\[
\boxed{\mathcal H_R(K)\le B_p l_R^{\,r}.}
\]
负乘积修正的大小为
\[
B^\times_{k,\beta}
=\frac1{G_0s_k}\sum_{r=k}^{\tau-1}\Delta G_r\,\Delta s_r,
\qquad 0\le B^\times_{k,\beta}\le K_{k,\beta},
\]
因此 \(\mathcal H_R(B^\times)\le B_p l_R^r\)。更强的点态组合
\[
T+A\le R_k,\qquad B+K\le\kappa_k\le R_k
\]
让上节同一源平方预算直接支付这两组未来／终端响应；完整混合绝对值连同非负乘积修正的前缀源平方平均不超过 \(2B_p l_R^r\)。它们不需要新的阈值或停止规则。

## 7. 这个转移步骤的准确剩余量

原前缀二点源响应是 \(R_k-\kappa_k\ge0\)。记其实际完成平均为
\[
\mathcal Q_R=\mathcal H_R(R_k-\kappa_k).
\]
FE 的准确有符号等式为
\[
\boxed{
\mathcal Q_R
=\mathcal H_R(T^+)+\mathcal H_R(A)-\mathcal H_R(B)
+\varepsilon_R,\qquad
-B_p l_R^r\le\varepsilon_R\le\Lambda B_p l_R^r.}
\]
误差就是已经辨认的 \(\mathcal H_R(T^0)-\mathcal H_R(K)\)。各项在固定原尺度上绝对有限；这不使未加源因子的 \(T^+\)、\(A\) 或其有符号组合成为小量。

特别地，若末图旧源不可行但目标仍连通，则 \(s_\tau=z_\tau=0\)、\(T=0\)，而 \(A=R_k\)、\(B+K=\kappa_k\)。整个前缀响应仍可留在真实未来边项里。上述点态说明不声称这个扇区具有某种已证频率，也不把“末源不可行”当成全部费用已消失。

\(\mathcal Q_R\) 与 SG 的原 TV 费用、FD 的保留质量、原总 KL 是不同量。本批没有证明由 \(n_A\) 到 \(\mathcal Q_R\) 的一致正下界，也没有证明它可替代那些费用。以上完成了 NQ24 这一具体转移表达式的一批计算，没有把整个 O3 等价归约为其中单个估计。

## 8. 限序和只读同行接入

所有查询都属于同一原 NS 记录。有限图恒等式先在固定源及固定删边图上建立，再在已构造的临界法则中直接定义完成核和非负求和。终端目标组件的分配／外部真空分解使用完整有限根整数记录的 TV 通道。随后在固定实 \(R\) 恢复全部 Gaussian 标签，最后才讨论既有 IP-H 家族的变 \(R\) 结论；没有对随机删边图增加新的 H 假设。

本批只读完整查看了 peer Ising 3.3.4 的 [B35 报告](https://github.com/TheorySwampland/ising-model/blob/3574fcc6fcd9a6843a62c0be5bbbef6c3176560b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/output/batch-35.md)，202 LF。报告中的保四标记共同核障碍和连接加权极小源占用有各自法则与量词；没有直接移用于这里的原 \(P\) 完成测度。其链接主证明未在本批新读或采用。

全部现有 unit 的此前接入与原目标地图见 P42，按已记录的实际读取范围判断。其他 unit 地位平等；本批只修改本 unit。其后的远端并发仅按实际查看的层级登记并在提交时完整保留。

## 9. 下一步与执行记录

下一步必须仍面对原法则里的两个实质问题：把保留下来的源因子同原分歧／源响应费用作有效比较，或构造真正终端核心上的正能量试探；仅凭本批带源因子的上界不能完成它们。RI 的原带符号桥平均和 FT 的实际完成试探费用仍保留为同一原 NS 路线中的既有接口。

唯一 challenger 仍是固定 \(L\)、原平面不变参考测度下的 fine-count KL，包括真实溢出项和原限序。本批没有新增第三条路线，也没有把未付条件扩成新的前缀分类菜单。

结构检查已通过：1,367 个 canonical 文件、132 条当前记录、274 个 claims、66 个 sources；889 个当前依赖路径、884 个 blob pins、3,246 个 Markdown 本地链接、13 个负控制及 10 组／46 个恢复成员均通过。它验证声明结构、链接、pins 和恢复字节，不认证数学证明或依赖声明完整性。

### 已发生的内容提交与完整回读

内容提交 [2bb56bf73298d62ce2ad5f67715ad9f9f2ea3b72](https://github.com/TheorySwampland/ising-model/commit/2bb56bf73298d62ce2ad5f67715ad9f9f2ea3b72) 已于 2026-10-09T09:45:49Z 使用最新实际 parent 5ac53aebf3c90b6ba6973d3c3f2c3cb29d985ec9、expected-head 和 force:false 成功更新远端 main；tree 为 e4d64de003d9adaf16a96904cf986e2604343273。随后于 2026-10-09 09:47:18 UTC 完成不可变回读。

14 个变更文件的正文与 blob 全部精确匹配；新增 9 个，零删除，零范围外变化。完整父子 tree 的 SHA、type、mode 已逐项核对，差异精确限于本 unit 与必要祖先 tree。内容 parent 保留 P42 回执之后其他 unit 的 496 项文件变化。新 own subtree 为 86792ac396d4aae4b5fd1af10eee1961ae77ed66，1,367 个 canonical 文件重打包差异为零。

当前回执只登记已经发生的内容发布和核验，其自身承载提交与后续回读在实际发生后另记，不预填未来 hash。见[机器回执](ns-original-source-square-and-future-edges-2026-10-09.json)。完整独立审阅仅覆盖本批有界结果，原始 O1–O5 仍全部开放。

