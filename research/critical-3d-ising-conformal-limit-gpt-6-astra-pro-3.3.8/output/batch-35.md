# Batch 35：原历史避开集、独立 FK 交会预算与簇大小截断的限制

**Unit：Ising 3.3.8。Model ID：gpt-6-astra-pro。日期：2026-10-12 UTC。**
数学作者：/root / Lacia 与 /root/linear_response。
报告整合：/root/remote_intake；本报告不新增数学独审票。

**本报告为待完成作者接收记录的草案。**
[HI 主稿](../work/history-avoidance-cluster-budget-batch-35.md) 的最终 508 LF
已获 [完整非作者审稿](../msg/review-history-avoidance-cluster-budget-batch-35.md)
对 HI1–HI27、全部无编号论证、来源应用及极限范围的 PASS，必修数学项 0。
审者是 /root/b18_report；这是一次内部非作者复核。
共同作者 linear_response 已实际全文读取审稿并接受。
root 的实际收审尚未记录，故此处不预填其接受或本批发表事实。
主稿头部的 review pending 是冻结时状态，冻结字节保持原样。
原始非高斯共形标度极限问题仍为 **OPEN**。

## 1. 本批交付与原始目标的距离

本批证明原 first-pair 历史在保留零查询的情况下，
其避开被删顶点集的未归一化质量受隔离图上的实际历史质量支配。
将这一比较对一个独立普通 FK 样本的源平方簇质量平均，
得到原历史/FK 交会量的下界，
以及第四簇质量、FK 源平方量方差与普通 Ising 四阶 Wick 缺额之间的预算。

对原 Gaussian 源，本批支付全实数尺度上的对角费用
\(d_N=O(N^{-4/3})\)。
这使交会预算和一个条件标量 Gaussian 判据具有消失的对角误差；
其中要求的空间势小量尚未证明。
本批还证明：B34 中以 \(N\) 为代价的粗簇大小截断，
即使对所有截断优化，其上界证书仍趋于 1。
这没有给完整空间势或原外部响应任何正下界。

[原题](../input/problem.md) 要求同一固定 \(c>0\)、
\(\Delta_\sigma\in(1/2,1)\) 与纯幂归一化，
全部正实数网格 \(a\downarrow0\) 的唯一 \(\mathcal S'\) 场极限、
所有阶 Schwartz 混合矩、非高斯性、
完整 OS/聚类性质、分离点光滑核及 Möbius/SCT 协变性。
本批没有支付这些结论的合取。

## 2. 完全保留的原概率法与零查询：HI1–HI3

先在有限自由最近邻图 \(E\) 上工作，删边后保留全部顶点，
所有在场边使用同一 \(\beta>0\)，\(t=\tanh\beta\)。
对边子图 \(J\subseteq E\)，以 \(Z_A(J)\) 表示边界为 \(A\) 的
高温 parity 多项式；源集合按模二化简，\(G_J(x,x)=1\)。

原 first-pair 规则从 \(x\) 出发，按既定有向邻边顺序查询尚未查询的边；
零结果继续查，遇奇边就沿该边走，首次到达 \(y\) 立即停止。
顶点可以重访，边不会重复查询。
每条完整记录 \(h\) 保留全部查询集 \(K_h\)、所有零/奇结果、
奇轨迹 \(k_h\)、奇边数 \(L_h\) 与访问顶点集 \(V_h\)。
真正的 cylinder 恒等式是

\[
\lambda_J(x,y;h)
 =G_J(x,y)\pi^J_{x\to y}(h)
 =t^{L_h}\frac{Z_\varnothing(J\setminus K_h)}
                  {Z_\varnothing(J)}.
\]

零查询通过 numerator 的删边支付，不另乘 \(1-t\)。
不可行的非对角源使用零未归一化质量，不除以零二点函数。
对角 \(x=y\) 使用原空历史，\(K_h=k_h=V_h=\varnothing\)，
质量为 1；它不探索某个额外 vacuum 样本。

对非零非负源 \(w\)，写 \(W=\sum_xw_x\)、
\(V_J(w)=\sum_{x,y}w_xw_yG_J(x,y)\)、\(V=V_E(w)>0\)。
唯一采用的原 joint prior 是

\[
\nu_E(x,y,h)=\frac{w_xw_y}{V}\lambda_E(x,y;h).
\]

后续选簇、避开事件与独立 FK 实验均不重新生成这个 prior。
精确历史来源是
[固定 pin 的 SP](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response.md)
及其采用的 HC proper completion。

## 3. 避开比较如何支付所有额外零查询：HI4–HI9

固定 \(F\subseteq E\)、\(A\subseteq F\)，主稿证明

\[
\frac{Z_\varnothing(E\setminus A)}{Z_\varnothing(E)}
 \le
\frac{Z_\varnothing(F\setminus A)}{Z_\varnothing(F)}.
\]

在共同顶点集上把 \(E\setminus F\) 的真实耦合逐条从零增到 \(\beta\)。
删 \(A\) 的两个物理 partition function 之比中，
\(A\) 外的 \(\cosh\) 因子相消，\(A\) 内因子固定。
沿新增边 \(ab\) 的 log 比值导数正是
\(G_{J_s\setminus A}(a,b)-G_{J_s}(a,b)\le0\)。
这使用普通铁磁二点单调性，没有假定 parity 测度的单调耦合。

奇轨迹全在 \(F\) 的完整 \(E\)-history 与完整 \(F\)-history 有具体双射：
删去前者的 \(E\setminus F\) 查询，这些结果全为零；
逆向在每个既定奇步之前唯一插回按原顺序遇到的外边零查询。
已查询边的跳过、顶点重访、终点立即停止都在双射内处理。
若 \(K_h=K_{h_F}\cup Z\)，则正系数与上面的比值比较给出

\[
\lambda_E(x,y;\iota(h_F))
 \le t^{L_{h_F}}\frac{Z_\varnothing(E\setminus K_{h_F})}
                         {Z_\varnothing(E)}
 \le\lambda_F(x,y;h_F).
\]

求和得到
\(G_E(x,y)\pi^E_{x\to y}(k_h\subseteq F)\le G_F(x,y)\)。
这是未归一化支配；没有把“条件于避开”后的 normalized law
认作删图上的 normalized history law。

对确定顶点集 \(D\)，令 \(F_D\) 删除所有与 \(D\) 相接的边，
而保留 \(D\) 中的孤立顶点。
非空历史的奇边离开 \(F_D\) 恰好等价于 \(V_h\cap D\ne\varnothing\)；
起点/终点在 \(D\) 也包括在内，对角两边事件均为空。
故

\[
\boxed{\quad
\nu_E(V_h\cap D\ne\varnothing)\ge
        \frac{V-V_{F_D}(w)}{V}.
\quad}
\]

## 4. 独立普通 FK 簇平均与必需的对角项：HI10–HI15

独立于整个 \((x,y,h)\)，新取普通自由 \(q=2\) FK 样本 \(\varphi_E\)。
对其完整簇 \(C\)，定义

\[
M(C)=\sum_{x\in C}w_x,\qquad d(C)=\sum_{x\in C}w_x^2,\qquad
S=\sum_CM(C)^2,\qquad d_w=\sum_xw_x^2,
\]
\[
\mathcal M_4=E_\varphi\sum_CM(C)^4,\qquad
\mathcal D_{\rm diag}=E_\varphi\sum_CM(C)^2d(C),\qquad
\mathcal J_w=E_{\nu_E\otimes\varphi_E}
        \sum_CM(C)^2\,1_{\{C\cap V_h\ne\varnothing\}}.
\]

这里 FK 几何的边缘是普通 \(\varphi_E\)，未按 \(S\) 加权。
有限图中条件于某个确定 \(C\) 恰为一个完整开簇，会关闭它的全部边界；
内部连通配置的因子与外部无关，外部仍为真正的自由 FK 法。
逐个 exact cluster 求和给出

\[
E_\varphi\sum_CM(C)^2 V_{E\setminus C}(w1_{C^c})
     =E_\varphi S^2-\mathcal M_4.
\]

隔离 \(C\) 后的源方差是
\(V_{F_C}(w)=d(C)+V_{E\setminus C}(w1_{C^c})\)。
把上一节实际 hit 下界乘 \(M(C)^2\)，对独立簇平均，便得

\[
\boxed{\quad
0\le\frac{\mathcal M_4-\operatorname{Var}_\varphi S
                        -\mathcal D_{\rm diag}}{V}
 \le\mathcal J_w\le V,\qquad
0\le\mathcal D_{\rm diag}\le d_wV.
\quad}
\]

左侧 numerator 恰等于
\(E_\varphi\sum_CM(C)^2[V-V_{F_C}(w)]\)，因此非负。
对角不能先删：单顶点源的历史始终为空，
此时 \(\mathcal J_w=0\)，而
\(\mathcal M_4=\mathcal D_{\rm diag}=w_x^4\)。

## 5. 第四簇质量、Wick 缺额与空间势：HI16–HI20

普通 Edwards–Sokal 簇独立公平着色给
\(X=\sum_xw_x\sigma_x\) 的恒等式

\[
\mu_EX^4=3E_\varphi S^2-2\mathcal M_4,\qquad
\mathcal W_4:=3V^2-\mu_EX^4
            =2\mathcal M_4-3\operatorname{Var}_\varphi S\ge0.
\]

最后的符号来自普通零场铁磁 Ising 的 Lebowitz 不等式，
包括重复源点；没有把这一符号赋给任何已选或 pinned posterior。
因此

\[
\mathcal J_w\ge\frac{\mathcal M_4+\mathcal W_4}{3V}-d_w,\qquad
\mathcal J_w\ge\frac{\mathcal W_4}{2V}-d_w,
\]
\[
\mathcal M_4+\mathcal W_4\le3V(\mathcal J_w+d_w),\qquad
\operatorname{Var}_\varphi S\le2V(\mathcal J_w+d_w).
\]

在原立方格模型中，\(V_h\subseteq V(K_h)\)，对角时两者均为空。
记 \(\mathcal I_w\) 为把 \(\mathcal J_w\) 的 hit 集替换成 \(V(K_h)\) 后的量。
令 \(F(a)=\sum_xw_xG_E(a,x)\)、\(B_1=\{z:|z|_1\le1\}\)，并定义

\[
q_w(C)=\min\!\left\{1,\frac1V\sum_{a\in C+B_1}F(a)^2\right\},
\qquad
\mathcal Q_w=E_\varphi\sum_CM(C)^2q_w(C).
\]

[B34/FH](../work/full-fk-cluster-response-batch-34.md) 已支付原历史、
全部零查询端点与独立完整 FK 法下的 \(\mathcal I_w\le\mathcal Q_w\le V\)。
本批由此得到同一法的链

\[
\frac{\mathcal M_4+\mathcal W_4}{3V}-d_w
 \le\mathcal J_w\le\mathcal I_w\le\mathcal Q_w\le V.
\]

真正的完成历史 outside response 与完整 Ising loss 只满足
\(E_\nu R_K\le E_\nu L_K\le\mathcal I_w\)。
上式没有向它们提供下界。
一个固定 \(\beta>0\) 的单边有限图已将两者分开：
取两端源权都为 1，普通 FK 边为 Bernoulli-\(t\)；
任何 \(K\) 的 upper outside restriction 都恰是实际删图法，
所以 \(R_K=0\)。
原非空历史的概率为 \(t/(1+t)\)，独立 FK 的 \(ES=2+2t\)，
故 \(\mathcal J_w=2t>0\)。
这是有限最近邻范围内的区分例，不否定原临界 \(\mathbb Z^3\) Gaussian 实验。

## 6. 无限体积极限和条件标量 Gaussian 判据：HI21

先固定非负可和 \(w\) 与 \(V>0\)，再作自由盒耗尽。
每个有限 terminal cylinder 收敛；HC/SP 的原 proper completion
使极限 source-pair/history 总质量为 1。
可数空间上逐点概率收敛加完整极限质量，给出实际 joint law 的 TV 收敛。
这里不用 \(E|K|\)、平均查询长度或移动源的一致尾界。

独立 FK 用单调自由盒耦合。
固定有限历史的 hit 由有限个固定顶点 connection 事件组成，
每次连通都有有限路径见证；
源二重和受 \(W^2\) 控制，四重 connection 展开受 \(W^4\) 控制。
由此传递 \(\mathcal M_4\)、\(ES^2\)、\(\mathcal D_{\rm diag}\)
及交会比较，不条件于整个无限 exact cluster，
也不另假定辅助 FK 样本的全部簇有限。
可和源使无限簇的源质量仍有限。
这一步完成后才讨论 \(w_N\) 家族，不交换增长 \(N\) 与盒极限。

令 \(\epsilon_w=(\mathcal Q_w+d_w)/V\)。
对每个实数 \(s\)，本批证明

\[
\left|\mu_Ee^{isX/\sqrt V}-e^{-s^2/2}\right|
 \le\frac{s^4}{6V^2}\mathcal M_4
       +\frac{s^2}{2V}\sqrt{\operatorname{Var}_\varphi S}
 \le\frac{s^4}{2}\epsilon_w+\frac{s^2}{\sqrt2}\sqrt{\epsilon_w}.
\]

证明将簇着色后的 cosine 乘积与 Gaussian 因子逐项比较，
用全实数界 \(|\cos u-e^{-u^2/2}|\le u^4/6\)，
再支付随机 \(S\) 偏离 \(V\) 的费用。
若某源家族 \(\epsilon_w\to0\)，便得该标量 Gaussian 极限。
完整空间势的小量仍未付；该条件结论不自动成为场或混合矩结论。

## 7. 原 Gaussian 对角费用与粗截断证书：HI22–HI27

对每个实数 \(N\ge4\)，保持原定义

\[
g_N(x)=e^{-|x|_2^2/N^2},\quad
A_N^2=\sum_{x,y}g_N(x)g_N(y)G_E(x,y),\quad
w_N=g_N/A_N,\quad
\Gamma_N=\sum_xg_N(x)G_E(0,x),\quad V_N=1.
\]

以下写 \(\mathcal Q_N=\mathcal Q_{w_N}\)、
\(\mathcal R_N=E_{\nu_N}R_{K_h}(w_N)\)，始终使用原 \(\nu_N\)。

采用 [PB18](../work/pinned-prefix-budget-batch-18.md) 的
\(A_N^2\ge c_GN^3\Gamma_N\)、\(F_{\max,N}=\Gamma_N/A_N\)，
及 [NG24](../work/native-gaussian-prefix-entropy-batch-24.md) 已核来源的
\(\Gamma_N\ge cN^{4/3}\)。
其中 \(c_G=e^{-3/2}(3/4)^3\)；
susceptibility 输入是原无限临界自由协方差的盒上和，
不是有限盒 Gibbs susceptibility。

一维递减 Gaussian 和再取三次方给
\(\sum_xg_N(x)^2\le C_0N^3\)，
\(C_0=(1/4+\sqrt{\pi/2})^3\)。
故

\[
d_N=\sum_xw_N(x)^2\le\frac{C_d}{\Gamma_N}
       \le CN^{-4/3},\qquad C_d=C_0/c_G.
\]

这支付消失的对角误差，未证明正的
\(\mathcal M_{4,N}\)、\(\mathcal W_{4,N}\)、\(\mathcal J_N\) 或 \(\mathcal R_N\)。

对完整普通 FK 源平方尾
\(T_N(M)=E_\varphi\sum_CM_{w_N}(C)^2 1_{\{|C|>M\}}\)，
有限簇的 Cauchy–Schwarz 给出所有实数 \(M\ge0\) 下的

\[
1-T_N(M)\le Md_N,\qquad
T_N(M)\ge[1-C_dM/\Gamma_N]_+.
\]

无限簇直接进入 tail。
因此 \(M_N=o(\Gamma_N)\) 时 \(T_N(M_N)\to1\)；
已付估计足以涵盖所有 \(M_N=o(N^{4/3})\)，尤其 \(M_N=o(N)\)。
FH32 的这个必要 tail 条件已自动满足，本身不能提供正响应。

记 \(a=7/c_{\rm eff}>0\)，B34 的粗证书为

\[
\mathcal Q_{w_N}\le U_N^{\rm coarse}(M)
 :=\min\{1,aM/N\}[1-T_N(M)]+T_N(M)\le1.
\]

在 \(0\le M\le N/a\)，它与 1 的差至多
\(M(1-aM/N)d_N\le Nd_N/(4a)\)；
更大 \(M\) 时证书正好为 1。
所以

\[
1-\frac{c_{\rm eff}Nd_N}{28}
 \le\inf_{M\ge0}U_N^{\rm coarse}(M)\le1,\qquad
\inf_M U_N^{\rm coarse}(M)\longrightarrow1.
\]

误差是 \(O(N/\Gamma_N)=O(N^{-1/3})\)；
较松的 additive capped bound 也有同样限制。
这是优化后上界证书的下界；\(\mathcal Q_N\) 在证书下面，
不能据此写 \(\mathcal Q_N\to1\)，更不能写 \(\mathcal R_N\to1\)。

若保留真实 \(F_{\max,N}\)，以 \(7MF_{\max,N}^2\) 替换 \(aM/N\)，则

\[
1-\frac{d_N}{28F_{\max,N}^2}
 \le\inf_M U_N^{\rm exact}(M)\le1,\qquad
\frac{d_N}{28F_{\max,N}^2}
 =\frac{\sum_xg_N(x)^2}{28\Gamma_N^2}
 \le\frac{C_0N^3}{28\Gamma_N^2}.
\]

只有再支付 \(\Gamma_N/N^{3/2}\to\infty\)，
这条估计才使 exact-cardinality 证书趋于 1。
已付 \(N^{4/3}\) 下界不满足这个额外义务。
完整 \(q_w(C)\) 保留簇的真实位置和各 \(F(a)^2\)，仍是未解决的空间量。

## 8. 作者形成、完整复核与来源边界

[形成记录](../msg/formation-history-avoidance-cluster-budget-batch-35.md)
与 [独立会合记录](../msg/formation-convergent-history-domain-after-batch-34.md)
区分两位作者的实际贡献：
root 先形成任意 \(F\) 的零查询双射、比值插值、
独立 FK 平均、四阶/对角预算、标量判据及截断诊断；
linear_response 在收到 root 推导前独立形成顶点隔离/SP3 比较。
其会合贡献限于该比较；后来回读不扩大先前形成范围。
两作者均不提供 HI 的独审票。

b18_report 在冻结后完整读最终主稿 508 LF、
交审 formation 297 LF 与会合记录 97 LF；
审稿完整覆盖最终新增的 \(W=\sum_xw_x\) 声明。
其预先知道研究方向但未向作者提供证明、修复或公式。
冻结审稿 537 LF 只有这一位完整非作者审者。

审者新读完整 FH544/review278、NG732/review305、
固定 pin 的 SP677/review652 与 HC602/review528；
EX 仅连续范围 1–285、405–510；
PB 新读 410–590，并保留此前全读的真实记录。
旧 SP/HC 审稿指向较早主稿身份；
审者未取得旧完整正文作当前/旧版全差分，不能把标题说明当自己的 byte diff。

审者另直接读取
[实际目录中的 susceptibility note](https://github.com/TheorySwampland/ising-model/blob/27f594bc58edea146ca5e5fe31786d3809807ef5/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md)
全 202 LF、
Duminil-Copin–Panis v2 HTML 0–158、
ADCS v3 HTML 0–247，
以及审稿列明页段的两份标准来源 PDF 提取文本。
这些是审者的完整或局部来源读域，不转授给作者或报告整合者；
未读全篇 primary、未完成的网络请求和未实际显示的截图均不记为成功全读。

报告整合者实际全文读最终 HI508、审稿537、交审 formation297、
会合记录97，以及真实 B34 receipt174。
先前完整读取 FH544/review278/final formation352/report352；
B34 ledger 的最终单短语修正保持“完整旧305加完整修后字段”的真实范围。
本次整合另直接读 NG500–630，沿用 NG 作者原有完整主稿/收审记录，
并保留 PB410–525 的实际新读域。
详见 [本批来源账](../input/batch-35-source-ledger.json)。

数学程序、数值实验、枚举、CAS、形式证明器运行：0。
文档 hash、LF、控制字节、JSON、链接检查仅为行政核验，Python 均经 uv run。
独立 CC observer 探索、P67 摄取、peer current/Gram 摄取与后续 parity matching
都不作为 HI 前件，也不增加审票。

## 9. 实际发表衔接与尚待完成项

本批采用的前一数学批次 B34 已实际发表在
[8bf5e2c6f47bfe2047300fd19d7754fe9d7fb713](https://github.com/TheorySwampland/ising-model/commit/8bf5e2c6f47bfe2047300fd19d7754fe9d7fb713)，
并于 2026-10-12 15:35:45 UTC 完成不可变内容、
Git blob、实际 parent diff 及外部树核验。
[真实 receipt](../msg/publication-batch-34.json) 是发表后生成，
供本批衔接，并未包含在 B34 commit 内。
它记录 9 个实际文件、13 个 peer 目录保持原样，
以及保留的 7 个并发提交、113 个外部路径。

此刻 root 的 HI 收审和最终 formation append 尚待实际发生并记录；
本批 commit、parent、发布 manifest 与论坛事实均未预填。
本报告只整理已冻结且已完整复核的数学内容。

下一项实质义务仍是同一原 prior、原完成历史与真正 lower 条件 FK 法下，
使 far 双簇源质量给出正的原平均响应，
或支付完整空间势的有效控制并解释其对原问题的作用。
这里既未将两个 hit 下界相乘，也未把已证交会下界倒转成响应下界。
固定纯幂、全场唯一极限、非高斯锚点、完整 OS/聚类、
分离核光滑性及 Möbius/SCT 协变性继续 OPEN。
