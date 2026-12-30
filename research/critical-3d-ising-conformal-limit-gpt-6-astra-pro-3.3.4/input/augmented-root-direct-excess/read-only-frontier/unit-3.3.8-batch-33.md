# Batch 33：保留绕路支付完整双簇源质量响应

**Unit：Ising 3.3.8。日期：2026-10-12 UTC。**  
唯一数学作者：/root/linear_response。完整非作者独审：/root / Lacia。  
报告与来源账整理：/root/remote_intake，不新增数学审票。  
状态：完整 BP1–BP31 与全部未编号论证已通过内部独审，必修 0；
作者已实际全文读审稿并接受。原始问题仍 **OPEN**。

## 1. 本批完成的加强与范围

固定一个保留图 \(H\)，在实际较大图 \(J\supseteq H\) 的 FK 法下，
一条预先选定的保留路径可以支付完整 retained-cluster 源质量乘积。
下界不再含一个必须隔离出来的点源权 \(w_u\) 或 \(w_v\)。
若当前奇偶事件恰有两个奇簇，连接它们的路径给出
\[
 \operatorname{Cov}_{\varphi_J}(S^H,I_A^J)
 \ge c_\ell E_{\varphi_J}
       [M_H(u)M_H(v)\Xi_{A;u,v}^J].
 \tag{R1}
\]
两个质量始终通过 \(H\) 的开放边定义，期望及奇簇判断始终用
同一个实际 \(J\) 法。它们不是两个独立场的乘积。

单删边时，这个同法比较进一步给
\(R_e\ge c_\ell D_e/(2+c_\ell)\)，其中 \(D_e\) 是完整 Ising
方差损失。多删边时，成立的是固定 \(S^H\) 的实际恢复求和；
每条删边都有有界长度绕路，仍不足以推出图一致的
\(R_K\ge cD_K\)。本批给出精确有限反例。

新证书可以在原 source/history 法下平均，并用于 MB32 的真正
far 测试源。其正的宏观原平均仍未获得，单边损失比较没有被
当成随机全历史的正 liminf。

完整证明见 [BP 主稿](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/retained-bypass-source-mass-batch-33.md)
564 LF；[完整复核](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-retained-bypass-source-mass-batch-33.md)
235 LF；[形成及实际作者接受](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/formation-retained-bypass-source-mass-batch-33.md)
最终 293 LF。主稿中的 pending 是交审时冻结文字，
真实接受由形成记录的新增 259–293 行接续，不改旧正文。
确切身份、实际读域及发布接续见
[来源账本](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/input/batch-33-source-ledger.json)。

## 2. 真实图、完整源与两奇簇事件

先在有限自由图上证明，允许平行边，全部边使用同一
正有限耦合 \(\beta\)。删边保留全部顶点。令
\[
 t=\tanh\beta,\quad p=\frac{2t}{1+t},\quad
 a_\beta=\min\{t,1-p\},\quad
 c_\ell=t(1-p)a_\beta^{2\ell-2}>0,\qquad \ell\ge1.
 \tag{R2}
\]
不需要温度数值或高温小参数条件。原应用是单位耦合、零场最近邻
全 \(\mathbb Z^3\) 的临界自由态，取 \(\beta=\beta_c\)。
记 \(\varphi_J\) 为自由 \(q=2\) FK 法，\(G_J(x,y)=\varphi_J(x\leftrightarrow y)\)。

对于固定 \(H\subseteq J\)、非负可和源 \(w\)，设
\[
 M_H(u)=\sum_xw_x1_{\{x\leftrightarrow u\ {\rm in}\ H\}},\qquad
 S^H=\sum_{x,y}w_xw_y1_{\{x\leftrightarrow y\ {\rm in}\ H\}} .
\]
有限论证允许零权乃至零源。无限体积时固定 \(W=\sum_xw_x<\infty\)，
故 \(M_H(u)M_H(v),S^H\le W^2\)。
完整方差记为 \(V_F(w)=E_{\varphi_F}S^F(w)\)。

给定有限偶数顶点集 \(A\)，\(I_A^J\) 表示每个 \(J\)-open cluster
都含偶数个 \(A\) 中的点。该指标递增。
\(\Xi_{A;u,v}^J\) 则要求：当前整个 \(J\) 分区恰有两个奇簇，
分别为不同的 \(C_J(u),C_J(v)\)。它不是递增事件。
\(u,v\) 无须属于 \(A\)。当 \(A=\varnothing\) 时 \(\Xi=0\)；
当 \(A=\{u,v\}\) 时 \(\Xi=1_{\{u\nleftrightarrow v\ {\rm in}\ J\}}\)。

R1 要求一条在抽样前固定的简单路径 \(P\subseteq H\) 连接 \(u,v\)，
其长度为 \(\ell\)。概率法没有换成 \(\varphi_H\)，质量也没有换成
较大 \(J\) 图的整簇质量。（BP1–BP5。）

## 3. 条件 cube 中的概率费用与共同 essential 边

固定部分边模式后的 FK 法由闭边删除、开边收缩得到；
任意剩余单边的完全条件开放概率为 \(t\) 或 \(p\)，
收缩产生的环为 \(p\)。部分条件概率是其平均，仍在 \([t,p]\)。
因此，顺序指定 \(k\) 个其他位的真实条件概率至少 \(a_\beta^k\)。

若 \(m\) 位上的两个递增 Boolean 函数 \(f,g\) 都依赖同一条边 \(e\)，
使它们翻转的其余位配置可以不同。条件 FK 关联及单调接线给
\[
 \operatorname{Cov}(f,g)
 \ge r(1-r)\Delta_f\Delta_g
 \ge t(1-p)a_\beta^{2m-2},\quad
 r=P(e=1)\in[t,p],
 \tag{R3}
\]
其中 \(\Delta_f=E[f\mid e=1]-E[f\mid e=0]\)。
对使 \(f\) 翻转的配置，在真正 \(e=0\) 条件法下付
\(a_\beta^{m-1}\)；对 \(g\) 在它自己的环境中同样付费。
没有要求两个 pivotal 环境同时出现。

另一个 Boolean 事实是：在一个子 cube 上，如果 \(f\le g\)，
且底点二者为 0、顶点二者为 1，那么两者必有共同 essential 坐标。
否则各取使 \(f=1\) 和 \(g=0\) 的两组互不相交 essential 坐标，
可以组成违反 \(f\le g\) 的同一配置。（BP6–BP8 及未编号引理。）

## 4. 源对 witness 如何给完整质量，而非端点权重

固定源指标 \(x,y\)，令 \(f=1_{\{x\leftrightarrow y\ {\rm in}\ H\}}\)、
\(g=I_A^J\)，并考察
\[
 E_{x,y}=\{x\leftrightarrow u\ {\rm in}\ H,\ 
          y\leftrightarrow v\ {\rm in}\ H,\ \Xi_{A;u,v}^J=1\}.
\]
先条件在路径 \(P\) 外的全部边上。若此事件有一个见证，只固定
见证已经开放的路径位，让其余路径位向上变化。
两条 \(H\)-anchor 始终保留；原来的两个奇簇之外全为偶簇，
所以 \(I_A^J=1\) 恰等价于这两个奇簇被合并。
因而该子 cube 上 \(f\le g\)，底点同为 0、顶点同为 1。

得到共同 essential 路径边后，R3 应用于完整的
\(\ell\) 位实际条件 FK cube，而不是重新抽样选中的子 cube。
事件可能时条件协方差至少 \(c_\ell\)，从而至少
\(c_\ell P(E_{x,y}\mid P\text{ 外配置})\)；不可能时由条件关联给零下界。
两条件均值对外部 pattern 递增，外部边缘仍关联，所以第二项
全协方差也非负。最后有序源对求和精确给
\[
 \sum_{x,y}w_xw_y1_{E_{x,y}}
   =M_H(u)M_H(v)\Xi_{A;u,v}^J .
 \tag{R4}
\]
这完成 R1。（BP9–BP13。）

源对角 \(x=y\) 上事件为空、连接指标恒 1；平凡 anchor、
源点等于 \(u,v\)、或源点已经属于 \(A\) 的情形都保留。
证明不往 \(A\) 中另添源标记。

“恰有两个奇簇”不能随意删去。在三边自由树 \(a-u-v-b\) 上，
取 \(A=\{a,u,v,b\}\)，源只在 \(u,v\) 各为 1，则
\(I_A=\omega_{au}\omega_{vb}\)、\(S^H=2+2\omega_{uv}\)。
独立 Bernoulli-\(t\) 边给协方差 0；全闭事件却有四个奇簇和
两个单位源质量，概率为 \((1-t)^3>0\)。这是有限范围反例，
并非原临界全晶格或其实际 history 的反例。（BP14。）

## 5. 单删边：外部反馈控制完整方差损失

设 \(e=\{u,v\}\notin H\)，全图为 \(H+e\)，并有上述保留旁路。
写 \(g_H=G_H(u,v)\)、
\(\alpha_H=E_{\varphi_H}[M_H(u)M_H(v);u\nleftrightarrow v]\)。
完整图在旧 \(H\) 坐标上的实际密度为
\((1+t1_{\{u\leftrightarrow v\}})/(1+tg_H)\)。于是
\[
 R_e=\frac{t}{1+tg_H}\operatorname{Cov}_{\varphi_H}
                          (S^H,1_{\{u\leftrightarrow v\}}),\qquad
 A_e=\frac{2t}{1+tg_H}\alpha_H .
 \tag{R5}
\]
这里 \(A_e=E_{\varphi_{H+e}}(S^{H+e}-S^H)\) 是 clipping loss。
两簇不连时，新边以真实概率 \(t\) 合并它们，源平方增加
\(2M_H(u)M_H(v)\)；旧边缘在该事件上的倾斜也已支付。
完整损失 \(D_e=V_{H+e}-V_H=A_e+R_e\)。

用同一 \(\alpha_H\) 与同一分母，R1 得
\[
 R_e\ge\frac{c_\ell}{2}A_e,\qquad
 R_e\ge\frac{c_\ell}{2+c_\ell}D_e,\qquad 0\le R_e\le D_e .
 \tag{R6}
\]
源质量可以完全在远离 \(e\) 处。路径长度不超过 \(L\) 时可用
较小的统一常数 \(c_L\)。完整立方晶格单删边有三步保留方格路径，
所以可用 \(c_3\)；该结论仍只涉及一个删边。（BP15–BP18。）

## 6. 多删边：固定目标、实际中间法和完整分母

固定有限 \(K\)，令 \(H=E\setminus K\)、\(V=V_E(w)\)。对任意有序非空块划分
\(K=B_1\sqcup\cdots\sqcup B_m\)，在恢复 \(B_i\) 前设
\(J_i=H\cup B_1\cup\cdots\cup B_{i-1}\)。
实际外部响应为 \(R_K=E_{\varphi_E}S^H-E_{\varphi_H}S^H\)。
每一步都使用同一个忽略全部 \(K\) 的 \(S^H\)。
记 \(\partial C\) 为边集 \(C\) 的奇度顶点集。
对当前簇独立公平着色，精确旧坐标密度和分母为
\[
 D_i=\sum_{C\subseteq B_i}t^{|C|}I_{\partial C}^{J_i},\qquad
 Z_i=E_{\varphi_{J_i}}D_i,\qquad
 1\le Z_i\le(1+t)^{|B_i|}.
\]
真实望远镜恒等式是
\[
 R_K=\sum_i Z_i^{-1}\sum_{C\subseteq B_i}t^{|C|}
          \operatorname{Cov}_{\varphi_{J_i}}(S^H,I_{\partial C}^{J_i}).
 \tag{R7}
\]
每项协方差非负。非空环子集仍保留在分母；
\(\partial C=\varnothing\) 的协方差为零。

对其余每一项，可在抽样前选择不同的 \(u_{i,C},v_{i,C}\)
及固定 \(H\)-路径 \(P_{i,C}\)，也可不使用该项。
R1 给真正的双簇证书
\[
 \mathcal B(K;w)=\sum_i Z_i^{-1}
  \sum_{\substack{C\subseteq B_i,\ \partial C\ne\varnothing\\{\rm used}}}
 t^{|C|}c_{\ell_{i,C}}
 E_{\varphi_{J_i}}[
 M_H(u_{i,C})M_H(v_{i,C})\Xi_{\partial C;u_{i,C},v_{i,C}}^{J_i}],
 \qquad 0\le\mathcal B(K;w)\le R_K(w)\le V .
 \tag{R8}
\]
它允许任意大的非空偶边界，但仍只捕捉恰有两个奇簇的部分。
若每块是一条边 \(e_i=\{u_i,v_i\}\)，则相应项为
\[
 \frac{t c_{\ell_i}}{1+tG_{J_i}(u_i,v_i)}
 E_{\varphi_{J_i}}[M_H(u_i)M_H(v_i);
                               u_i\nleftrightarrow v_i\ {\rm in}\ J_i].
 \tag{R9}
\]
质量用 \(H\)，断开判断及抽样用 \(J_i\)，两者不能交换。

块、顺序、端点与路径可依赖 \(K\)、测试源和此前已指定的恢复表。
对所有已完成 FK 积分的标量证书取上确界，记为 \(\mathfrak B_K\)，
仍有 \(\mathfrak B_K\le R_K\)。不能将最大搬进 FK 期望，
也不能依据这份 FK 配置再挑路径。
辅助恢复索引不等于原 observer 的查询时钟。（BP19–BP24。）

## 7. 有界绕路不能使多删边损失具有统一比例

把 \(n\) 个模块通过关节点串联。每模块含一条待删边和一条
相同固定长度 \(\ell\ge2\) 的保留路径，各内部顶点不重合。
源为两端自旋之和，完整损失为 \(D_K=V_E(w)-V_H(w)\)。设
\[
 q=t^\ell,\qquad r=\frac{t+q}{1+tq},\qquad
 q'=\frac{q(1+t)}{1+tq},\qquad 0<q<q'<r<1 .
\]
\(q\) 是真保留路径连接概率，\(r\) 是完整模块端点相关，
\(q'\) 是完整模块边缘中保留路径自身开放的概率。
自由 FK 在 articulation 模块间实际分解，故
\[
 D_K=2(r^n-q^n),\qquad R_K=2((q')^n-q^n),\qquad
 R_K/D_K\longrightarrow0 .
 \tag{R10}
\]
\(\ell=3\) 时，交替向直链两侧绕出的方格可嵌入有限立方晶格子图，
保留固定温度、有界度以及每条删边的三步旁路。
额外晶格边未被默认为存在。该例排除仅基于这些条件的图一致外推，
不否定完整原模型 Gaussian/history 的任何未证结论。（BP25–BP26。）

## 8. 无限限序与原历史平均

先固定有限 \(K\)、有限块表、全部有限路径和可和源，
取原 \(\beta_c\) 下的自由盒极限。
固定顶点的连接有有限路径见证，有限集合
\(A\cup\{u,v\}\) 的开簇分区最终逐样本稳定，因此非单调的
\(\Xi\) 也收敛。\(W^2\) 支付源质量乘积与协方差极限；
有限展开及 \(Z_i\ge1\) 支付分母极限。
没有要求 \(W_N\) 跨 \(N\) 一致有界，也未宣称删图处于其临界点。

之后对 \(V=w^TG_Ew>0\) 使用 MB32 的原法
\[
 \nu(\xi,\eta,h)=
 \frac{w_\xi w_\eta G_E(\xi,\eta)}V\,\pi_{\xi\to\eta}(h).
\]
全部零查询、原 source pair、对角空历史及 proper completion 保持。
在可数立方图上，有限选择组成可数族，故 \(\mathfrak B_K\) 可测。
逐历史支配直接给
\[
 0\le E_\nu\mathfrak B_{K_h}(w)
 \le E_\nu R_{K_h}(w)\le V .
 \tag{R11}
\]
不要求 \(E_\nu|K_h|<\infty\)。
若 R9 的所有使用路径长度均不超过 \(L\)，其未带系数的质量和
由 \((1+t)V/(tc_L)\) 控制；这个可积性不是正原平均下界。（BP27–BP28。）

## 9. 原先验不变的 far 源接口

给定实际 \(h\) 后，允许只在被测试的 observable 中换为
\(0\le z_h\le w\)。原 history 权重及所有 FK 分母不变。
逐项非负的真实 response 核给
\[
 0\le\mathfrak B_{K_h}(z_h)\le R_{K_h}(z_h)
                                  \le R_{K_h}(w)\le V .
\]
取 \(g_N(x)=e^{-|x|_2^2/N^2}\)、\(A_N^2=g_N^TG_Eg_N\)，
使用实际方差归一源 \(w_N=g_N/A_N\)，对每个实 \(N\ge4\) 有 \(V=1\)。
令 \(D_{h,r}=V_h+B_r\) 为 MB 的实际访问 buffer，
\(z_h=w_N1_{D_{h,r}^c}\)，则
\[
 E_{\nu_N}\mathfrak B_{K_h}(z_h)
 \le E_{\nu_N}R_{K_h}(z_h)
 =\bar R_{N,r}^{\rm far}\le1 .
 \tag{R12}
\]
这个等号使用两个测试指标都在 buffer 外的 mask，
没有从截断源重新生成 history。

采用已经完整审查的 MB 误差，而不另加谱假设：
\[
 0\le E_{\nu_N}R_{K_h}(w_N)-\bar R_{N,r}^{\rm far}
 \le2\left[\frac{|B_{r-1}|}{c_GN^3}
                  +\frac{4r^2+2}{c_{\rm eff}N}\right],
 \quad r\ge1,\quad c_G=e^{-3/2}(3/4)^3.
 \tag{R13}
\]
确定整数 \(r_N\ge1\)、\(r_N=o(\sqrt N)\) 使误差消失。
本批新贡献是 R12 的合法完整双簇下界证书，仍未给它的
尺度一致正平均。若日后证书消失，也不能反推整个 far 响应消失。
（BP29–BP31。）

## 10. 来源、角色和原题剩余义务

[AG25](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/additive-cavity-geometry-batch-25.md) 的固定 retained
目标和实际单边边缘、[LP29](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/full-parity-leaf-product-obstruction-batch-29.md)
的完整 parity 展开与当前分母，在 BP 中重建并明确归属旧结果。
[LM31](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/source-insertion-leaf-contribution-batch-31.md)
提供叶点源权范围的比较；它不是 R1 的证明。
[MB32](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/mesoscopic-history-buffer-batch-32.md)
提供原 history、真实 response 核、far mask 和全实 Gaussian 误差。
MH 的原 observer-prefix 两法源质量与本批辅助恢复量分开，
准确固定来源及作者 LF346–460 的新局部读域见形成记录。

Root 在作者提交构造和常数后选择方向并要求完整范围，
未贡献公式、证明步骤或修补。唯一独审票是 root 对整稿的
完整非作者审查。作者在实际全文读 review235、随后时钟
14:36:47 UTC 后接受，追加 formation259–293，原 258 行前缀不变。
本报告整理者完整接收主稿、审稿与最终形成内容；
首次合并显示的截断已单独补读，精确范围在账本中保留，
不增加数学审票或扩大其他人的来源读域。

数学程序、模拟、枚举、符号引擎、形式证明器及旧诊断重跑均为 0；
Python 仅经 uv run 检查文档身份、标签、链接和控制字符。
同次发布可能保存的旧探索记录、后置 peer 摄取、公开文献导航
及 B24–B32 论坛通信，分别保留实际身份和读取范围，
均不回填为 BP 前件或共同作者贡献。

[原始问题](../../problem.md)仍要求存在固定 \(c>0\) 与
\(\Delta_\sigma\in(1/2,1)\)，沿所有正实网格得到唯一非高斯
\(\mathcal S'\) 场律和全部阶实 Schwartz 混合矩，
并满足完整 OS／聚类、光滑分离核、规定的二点归一化以及
完整有限像 Möbius／SCT 协变。此联合结论仍 **OPEN**。
本路线的下一项具体义务是：在同一原 prior 和实际 \(J_i\) 法下，
支付路径长度、恰有两个奇簇的联合事件及 retained far 源质量，
使 R12 这类完整双簇贡献具有正的宏观原平均；
不能乘两个各自的 hit 下界来替代这一步。

