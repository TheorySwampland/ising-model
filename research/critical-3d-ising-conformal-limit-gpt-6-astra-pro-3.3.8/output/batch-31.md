# Batch 31：源插入控制整个孤立叶点源项

Unit **Ising 3.3.8**，2026-10-12 UTC。
数学作者：**/root/linear_response**。
完整非作者审者：**/root / Lacia**。
本报告与来源账编写：**/root/remote_intake**。

**状态：完整 LM1–LM26 及未编号论证已独审 PASS，必修 0；
作者已实际全文接收。原始问题仍 OPEN。**
本报告是已审成果摄取，不新增数学独审票。

## 1. 本批支付的具体缺口

[B29 的 LP 证书](../work/full-parity-leaf-product-obstruction-batch-29.md)
在选定的孤立叶点事件中，把簇质量与奇偶事件的联合期望经 FKG
下界成两个期望的乘积。本批的
[完整 LM 主稿](../work/source-insertion-leaf-contribution-batch-31.md)
直接处理该联合项，并保留整个携带叶点源权 \(w_a\) 的条件协方差部分、
实际关闭概率、当前补边分母，以及所有非空偶边界和有序分块选择。

所得逐历史最大证书满足
\[
 0\le\mathfrak L_K\le\mathfrak U_K\le R_K\le V,\qquad
 E_\nu\mathfrak U_{K_H}(w)\le\min\{V,24tF_*^2\}.                 \tag{R1}
\]
这里 \(\mathfrak L_K\) 是 LP 的乘积证书，\(\mathfrak U_K\)
是下文定义的更大、仍具体限定的贡献。新上界由源插入推导，
不由反转 LP 的 FKG 不等式得到。原方差一全 Gaussian 的结果是
\[
 E_{\nu_N}\mathfrak U_{K_H}(w_N)
 \le \frac{24t}{c_{\rm eff}N}\longrightarrow0
 \quad\text{对每个实 }N\ge4.                                \tag{R2}
\]
精确依据为 LM1、LM23–LM26；完整响应 \(R_K\) 的上界仍未支付。

## 2. 保持不变的目标、图与原概率

有限证明从自由立方格子子图开始，删边后保留所有顶点。
无限结论用指定的临界自由态及其真正有限删边自由态。
源 \(w\ge0\) 非零，在抽样之前固定；无限时 \(\sum_xw_x=W<\infty\)。
记
\[
 t=\tanh\beta,\quad p=\frac{2t}{1+t},\quad
 G_J(x,y)=\varphi_J(x\leftrightarrow y),\quad
 F(a)=\sum_xw_xG_E(a,x),\quad F_*=\sup_aF(a),\quad
 V=\sum_aw_aF(a)>0 .
\]
对固定有限 \(K\)，每次恢复边时都使用同一可观测量
\[
 S^K(\omega)=\sum_{x,y}w_xw_y
 1_{\{x\leftrightarrow y\text{ 仅经 }\omega\cap(E\setminus K)\}},
 \qquad
 R_K=E_{\varphi_E}S^K-E_{\varphi_{E\setminus K}}S^K .
\]
上法是原完整 FK 法，下法是真正删去全 \(K\) 的 fresh 法；
已经恢复到概率法中的 \(K\) 边仍不得用于 \(S^K\) 的路径。

当前图满足 \(E\setminus K\subset J\subset E\)，非空块 \(B\subset K\)
尚未加入 \(J\)。令 \(I_A\) 表示每个开簇均含偶数个 \(A\) 标记，
\(\Psi_J(A)=E_{\varphi_J}I_A\)。任意偶集合 \(A\) 的指标递增，
空集合的指标为一。\(\partial C\) 是 \(C\subset B\) 的奇度顶点集。
精确当前分母与增量为
\[
 Z_{J,B}=\sum_{C\subset B}t^{|C|}\Psi_J(\partial C),\qquad
 \Delta_B=\frac{\sum_{C\subset B}t^{|C|}
          \operatorname{Cov}_{\varphi_J}(S^K,I_{\partial C})}{Z_{J,B}},
 \qquad 1\le Z_{J,B}\le(1+t)^{|B|}.                           \tag{R3}
\]
公平簇着色的有限 spin 展开给出该恒等式。空边界项，包括非空环，
协方差为零，但其全部权重保留在真实分母中。（LM2–LM5）

## 3. 证书保留整个叶点源权部分

给定 \(a\in A=\partial C\ne\varnothing\) 及 retained 边
\(f=\{a,z\}\in E\setminus K\)，定义
\[
 L_{J,a}=J\setminus\operatorname{star}_E(a),\qquad
 H_{K,a}=E\setminus(K\cup\operatorname{star}_E(a)).
\]
把当前 \(J\) 中除 \(f\) 外 incident 于 \(a\) 的边全部关闭，事件为
\(Q_{J,a,z}\)，实际概率为 \(q_{J,a,z}\)。由于 \(a\in\partial C\)，
至少一条 incident \(B\) 边还缺失，因此至多支付四条关闭：
\[
 (1-p)^4\le q_{J,a,z}\le1 .
\]
已在前面恢复的边也列入该实际事件；没有独立关闭假设。

在当前外部法 \(\varphi_L\)，\(L=L_{J,a}\)，令
\[
 M=\sum_{x\ne a}w_x
 1_{\{z\leftrightarrow x\text{ 仅经 }\omega\cap H_{K,a}\}},\qquad
 J_A=I_{A\triangle\{a,z\}} .
\]
\(M\) 的路径只能用真正 retained 图 \(H_{K,a}\)，而 \(J_A\)
检验完整当前 \(L\) 的奇偶。条件在 \(Q_{J,a,z}\) 后，叶位
\(Z=\omega_f\sim{\rm Bernoulli}(t)\) 与 \(\varphi_L\) 独立，且
\[
 I_A=ZJ_A,\qquad S^K=S_{\rm ext}^K+w_a^2+2w_aZM .
\]
这里 \(S_{\rm ext}^K\) 的两个源指标均不等于 \(a\)。即使 \(z\in A\)
导致标记抵消或转移集合为空，公式仍成立。完整条件协方差分解为
\[
 t\operatorname{Cov}_{L}(S_{\rm ext}^K,J_A)
 +2w_a\left[tE_L(MJ_A)-t^2(E_LM)(E_LJ_A)\right].               \tag{R4}
\]
方括号等于
\(t(1-t)E_L(MJ_A)+t^2\operatorname{Cov}_L(M,J_A)\ge0\)。

本批保留的具体量是
\[
 \Lambda_{K,J,a,z}(A)
 =2q_{J,a,z}w_a
   \left[tE_L(MJ_A)-t^2(E_LM)(E_LJ_A)\right],
 \quad
 \alpha_{K,J}(A)=\max_{\substack{a\in A\\\{a,z\}\in E\setminus K}}
                    \Lambda_{K,J,a,z}(A).                  \tag{R5}
\]
空候选与空边界的 \(\alpha\) 都定义为零。固定 pattern 的 FK 关联、
条件均值随 pattern 单调及 pattern 边际关联，分别支付全协方差
两项的非负性，因而
\(\alpha_{K,J}(\partial C)\le\operatorname{Cov}_J(S^K,I_{\partial C})\)。
不同 \(C\) 所选事件不必同时发生。（LM6–LM12）

取
\[
 \mathcal U_{K,J}(B)=
 \frac1{Z_{J,B}}\sum_{\substack{C\subset B\\\partial C\ne\varnothing}}
                         t^{|C|}\alpha_{K,J}(\partial C),
 \qquad
 \mathfrak U_K=\max_{\mathbf B}\sum_i\mathcal U_{K,J_{i-1}}(B_i),       \tag{R6}
\]
其中 \(\mathbf B\) 遍历有限 \(K\) 的所有有序分块，
\(J_{i-1}=(E\setminus K)\cup\bigcup_{j<i}B_j\)；空 \(K\) 用空分块。
块可任意大小、形状，也可共享顶点。部分 packing 可补齐为分块，
随机或依赖原历史的选择均受逐历史最大值支配。由同一 \(S^K\) 的
增量望远镜求和得到 \(\mathfrak U_K\le R_K\)。
实际 \(q\) 下界和 FKG 又给
\(\mathfrak L_K\le\mathfrak U_K\)。（LM17、LM20–LM24）

## 4. 新上界：连接转移标记，再精确插入源

对每个 \(x\ne a\)，有逐配置包含关系
\[
 1_{\{z\leftrightarrow x\text{ 经 }H_{K,a}\}}
 I_{A\triangle\{a,z\}}
 \le I_{A\triangle\{a,x\}}\quad\text{在 }L_{J,a}\text{ 上}.    \tag{R7}
\]
当 \(x=z\) 时连接自动成立且两奇偶集合相同；否则连接把 \(x,z\)
放入同一簇，同时切换两个标记保持该簇奇偶。\(x,z\) 原先已经在
\(A\) 中的分支也包括在内。故
\[
 E_L(MJ_A)\le T_{J,a}(A)
 :=\sum_{x\ne a}w_x\Psi_{L_{J,a}}(A\triangle\{a,x\}),\qquad
 \alpha_{K,J}(A)\le2t\sum_{a\in A}w_aT_{J,a}(A).              \tag{R8}
\]
先用 \(q\le1\) 并丢掉被减的非负乘积，再以非负和支配端点最大。
右侧已与 \(z\) 无关，因此不产生额外邻边选择数。

对 \(a\ne x\)、边集与 \(B\) 不交的 \(L\)，完整 spin 展开给
\[
 \sum_{C\subset B}t^{|C|}
       \Psi_L(\partial C\triangle\{a,x\})
       =Z_{L,B}\,G_{L+B}(a,x).                              \tag{R9}
\]
证明是在补边因子 \(\prod_{e\in B}(1+t\sigma_u\sigma_v)\)
中插入 \(\sigma_a\sigma_x\)，按每点模二次数展开；公共 cosh
因子消去。这是当前有限图的自含恒等式。

取 \(L=L_{J,a}\) 时，\(a\) 孤立。若 \(a\notin\partial C\)，
转移集合留下单独标记 \(a\)，对应项恰为零。因此限制
\(a\in\partial C\) 的和可以精确补齐为所有 \(C\subset B\)。
结合 R8–R9，得到
\[
 \mathcal U_{K,J}(B)\le
 2t\sum_{a\in V(B)}w_a
       \frac{Z_{L_{J,a},B}}{Z_{J,B}}
       \sum_{x\ne a}w_xG_{L_{J,a}+B}(a,x)
 \le2t\sum_{a\in V(B)}w_a(F(a)-w_a).                         \tag{R10}
\]
\(V(B)\) 是块端点集。第一个比值至多一，来自 \(L_{J,a}\subset J\)
和每个 parity 项的单调性；两点比较则用
\(L_{J,a}+B\subset J+B\subset E\)。全程排除 \(x=a\)，最后才使用
\(G_E(a,a)=1\) 写出准确对角扣除 \(F(a)-w_a\)。（LM13–LM19）

## 5. 支付分块端点重数及原历史平均

令 \(h_w(a)=w_a(F(a)-w_a)\ge0\)。每块的每个端点至少 incident
一条该块边，因此即使块共享顶点，
\[
 \sum_i\sum_{a\in V(B_i)}h_w(a)
 \le\sum_{\{u,v\}\in K}[h_w(u)+h_w(v)] .
\]
只需边不交；端点重数完整付入 \(K\) 边和。于是
\[
 \mathfrak U_K\le
 \min\left\{V,2t\sum_{\{u,v\}\in K}
    [w_u(F(u)-w_u)+w_v(F(v)-w_v)]\right\}
 \le\min\left\{V,2tF_*\sum_{\{u,v\}\in K}(w_u+w_v)\right\}.     \tag{R11}
\]

原法为
\[
 \nu(x,y,h)=\frac{w_xw_yG_E(x,y)}{V}\pi_{x\to y}(h).
\]
原 deterministic-neighbor-order parity trail、所有零查询、
不重复查询边，以及对角源对的空历史均保留。
[BH 的原 hit 与完成输入](../work/local-block-response-and-history-obstruction-batch-26.md)
给 \(K_H\) 几乎处处有限和
\(\nu(a\in V_H)\le F(a)^2/V\)；该路线在可选 M0 之前成立。

把每条查询边赋给实际 active endpoint，每个访问点最多承担六条，
另一端即使是零查询也不必被访问。于是端点源和受
\(\sum_{a\in V_h}(6w_a+\sum_{|d|_1=1}w_{a+d})\) 支配。
再用 \(F(a)^2\le F_*F(a)\) 与
\[
 \sum_aw_{a+d}F(a)=E(X_dX)\le V,\quad
 X=\sum_aw_a\sigma_a,\quad X_d=\sum_aw_{a+d}\sigma_a,
\]
平移不变性使两个源场的方差同为 \(V\)。六个零位移系数加六个
邻位移系数总共为十二，故
\[
 E_\nu\!\left[F_*\sum_{\{u,v\}\in K_H}(w_u+w_v)\right]
       \le12F_*^2 .
\]
R11 给 R1；没有调用历史长度、分块数或 \(|K_H|\) 的均值。

明确保留
\(g_N(x)=e^{-|x|_2^2/N^2}\)、
\(A_N^2=\sum_{x,y}g_N(x)g_N(y)G_E(x,y)\)、
\(w_N=g_N/A_N\) 及 \(V_N=1\)。
[PB25–PB31](../work/pinned-prefix-budget-batch-18.md)
给全谱/Poisson 的
\(n_{{\rm eff},N}=F_{*,N}^{-2}\ge c_{\rm eff}N\)，对每个实 \(N\ge4\)
成立，直接得 R2。对 \(\epsilon>0\)，还有
\[
 \nu_N\{\mathfrak U_{K_H}(w_N)\ge\epsilon\}
 \le\frac{24t}{\epsilon c_{\rm eff}N}.                       \tag{R12}
\]
没有新临界温度数值界或纯幂归一化假设。（LM22–LM26）

## 6. 极限顺序与仍未支付的部分

先固定有限 \(K\)、有限源、相关 stars 和分块，在自由盒中证明。
增盒耦合中 retained 连接有有限路径见证；有限偶标记事件也可在
每簇配对标记并选择有限路径，故有有限见证。有限和与乘积通过，
实际关闭事件的条件期望用正概率比值通过，所有 \(Z\ge1\)。

随后补可和源：尾质量 \(\epsilon\) 的二次目标误差至多
\(2W\epsilon\)，\(M\)、\(EM\)、\(E(MJ_A)\) 的误差至多 \(\epsilon\)。
固定 \(K\) 的选择有限，再过最大值；之后用已完成的原历史法平均，
最后变化实 \(N\)。不假定 \(W_N\) 对 \(N\) 一致有界。

本批仍未控制 R4 中
\[
 q_{J,a,z}\,t\,\operatorname{Cov}_{L_{J,a}}(S_{\rm ext}^K,J_A),
\]
该项没有显式 \(w_a\)。其他关闭 pattern 的贡献及 pattern 间协方差
也未获得本批上界。因此 \(\mathfrak U_K\le R_K\) 不支持反向推论；
证书均值趋零不证明原响应消失或 Gaussian 性。
有限 \(K\) 正性和 OF/CF 的衰减响应下界仍与本结果相容。

本路线的正宏观响应仍未支付；原题要求的固定纯幂归一化、全实网格极限、唯一非 Gaussian
\(\mathcal S'\) 全场、全部实 Schwartz 混合矩、OS/聚类、
光滑分离核和完整 Möbius/SCT 协变均未由本批完成。

## 7. 整稿审查、真实接收与来源边界

| 对象 | 完整冻结身份 |
|---|---|
| [LM 主稿](../work/source-insertion-leaf-contribution-batch-31.md) | 473 LF / 20,007 B；SHA256 0cd16193f4db5b1b9a5ce1837613aaa4197c6485220b3bd939693682b6e94528；blob 5052565803d1feadba3a68b343dd831978f4c6a5 |
| [完整独审](../msg/review-source-insertion-leaf-contribution-batch-31.md) | 172 LF / 10,255 B；SHA256 375b86d70e7d0795ddc3d454c35ec1b227684c2dedbeb8bbee68432c54d42da3；blob 605ef1b48c25e322663cbc4c47ef189f763a4984 |
| [最终形成记录](../msg/formation-source-insertion-leaf-contribution-batch-31.md) | 219 LF / 12,353 B；SHA256 8bda0a7aadb25620e99076b63f05aaf8959126f3b3d83b63b84557e7b400fac0；blob a6c4ad1764e504bd1ca312e489ccaefa9fdfdf4a |

作者完整读主稿 1–280、281–473 后冻结。Root 完整读
1–255、256–473、交审 formation175，并完整回读最终审稿172，
给全部 LM1–LM26 与未编号内容 PASS、必修0，未参与新证明形成。
作者随后实际全文读审稿172，clock 13:50:47 UTC，接受全部结论，
仅追加 formation176–219；最终44 LF 已完整回读。

本报告编写者完整读主稿1–250、251–473和审稿172；
在作者 append 已落盘后，分别完整读原 formation1–175 前缀和
176–219 接受段，并核实旧175的精确字节身份。所有显示完整。
这是报告来源摄取，不新增 LM 独审票。

BH850/审稿321、LP442及 PB746 的直接前件与逐人读域保留在
[本批来源账](../input/batch-31-source-ledger.json)。
原 SP/HS/HC 当前与旧审稿对象、未取得旧 blob 的边界沿 BH 来源账保留；
本任务没有新增 peer 或原论文全文阅读。作者在 LM 形成时尚未接收
LP 审稿的历史事实保持不变；后来 LP 接收和 B32 候选不倒加为 LM 前件。

数学程序、数值实验、枚举、CAS、形式证明器与旧诊断重跑均为 **0**。
Python 仅经 uv run 核文档身份、控制字节、来源绑定、标签与链接。
本报告不预填 B30 发布回执、B31 实际父提交或其他尚未发生的发布事实。

