# Batch 34：同一全图 FK 法中的响应下界与完整簇损失上界

**Unit：Ising 3.3.8。日期：2026-10-12 UTC。**

唯一数学作者：/root/linear_response。
完整非作者独审：/root / Lacia。
报告与来源账整理：/root/remote_intake，不新增数学审票。

状态：完整 FH1–FH32 与全部未编号论证已通过内部完整独审，必修 0；
作者已实际全文读取审稿并接受。原始问题仍 **OPEN**。

## 1. 本批完成了什么

本批把 BP33 的完整正奇偶展开精确合并成一个真实连接事件。
固定删边集 \(K\)，若 \(H=E\setminus K\) 中预先选择一条
从 \(u\) 到 \(v\) 的保留路径 \(P\)，则
\[
 R_K(w)\ge c_{|P|}E_{\varphi_E}\!\left[
 M_H(u)M_H(v);
 u\leftrightarrow v\text{ in }E,\quad
 u\nleftrightarrow v\text{ in }H\right].
 \tag{R1}
\]
两份保留簇源质量、全图连接及保留图断开，都来自同一次真正的
全图自由 FK 样本。完整展开的原 normalizer 已由精确换积分法吸收，
不是用一个粗界省略。这个证书允许源点远离 \(u,v\)，
不再要求一个隔离叶点的点源因子。

另一方面，全图中不接触任何删边端点的精确簇，其概率在加边后
不会增加。由此得到整个方差损失的上界
\[
 0\le R_K(w)\le L_K(w)
 \le E_{\varphi_E}\sum_{C\in\mathcal C_E}
       M_w(C)^2\,1_{\{C\cap V(K)\ne\varnothing\}} .
 \tag{R2}
\]
R2 控制完整物理量，独立于先前下界证书的大小。
原历史平均和已付 Gaussian 估计进一步给出
\[
 E_{\nu_N}R_{K_h}(w_N)\le E_{\nu_N}L_{K_h}(w_N)
 \le \mathcal Q_{w_N}
 \le \frac{7M}{c_{\rm eff}N}+\mathcal T_{w_N}(M),
 \qquad N\ge4,\ M\ge0\text{ real}.
 \tag{R3}
\]
这里的尾部是全图 FK 的源质量平方簇尾部，尚未被估计。
本批没有证明正的宏观原平均，也没有证明它消失。

完整证明、完整审稿与实际形成记录分别是
[FH 主稿](../work/full-fk-cluster-response-batch-34.md) 544 LF、
[完整独审](../msg/review-full-fk-cluster-response-batch-34.md) 278 LF、
[形成及作者接受](../msg/formation-full-fk-cluster-response-batch-34.md)
最终 352 LF。旧正文的 pending 是交审时状态；后续接受由
形成记录 §7 接续。确切身份与读域见
[来源账本](../input/batch-34-source-ledger.json)。

## 2. 原模型、保留质量和两个完整核

有限证明允许平行边，全部顶点保留，所有边使用同一正有限
耦合 \(\beta\)。令
\[
 t=\tanh\beta,\quad p=1-e^{-2\beta},\quad
 a_\beta=\min\{t,1-p\},\quad
 c_\ell=t(1-p)a_\beta^{2\ell-2}>0,\quad\ell\ge1.
 \tag{R4}
\]
无限应用取原 \(\mathbb Z^3\) 零场最近邻临界自由态。
常数不使用临界温度的数值估计。

对于 \(H\subseteq J\)，\(\varphi_J\) 是真实自由 \(q=2\) FK 法；
\(H\) 连接始终只用该样本的 \(H\) 位。
非负可和源 \(w\) 的质量与平方量为
\[
 M_H(u)=\sum_xw_x1_{\{x\leftrightarrow u\text{ in }H\}},
 \qquad
 S^H=\sum_{x,y}w_xw_y1_{\{x\leftrightarrow y\text{ in }H\}}.
 \tag{R5}
\]
源对有序求和，孤立点和重复源指标均保留。
令 \(W=\sum_xw_x\)，则这些量由 \(W,W^2\) 支配。
有限论证允许零权；定义归一化历史法时源必须非零。

记 \(G_J(x,y)=\varphi_J(x\leftrightarrow y)\)。
对于 \(H=E\setminus K\)，
\[
 \rho_K=E_{\varphi_E}1_{\{x\leftrightarrow y\text{ in }H\}}-G_H,
 \quad \ell_K=G_E-G_H,
 \quad
 R_K=\sum_{x,y}w_xw_y\rho_K(x,y),\quad
 L_K=\sum_{x,y}w_xw_y\ell_K(x,y).
 \tag{R6}
\]
\(L_K\) 是 BP33 中的完整损失 \(D_K\)。
其 clipping 部分为
\(A_K=E_{\varphi_E}(S^E-S^H)=L_K-R_K\)。
逐项 \(0\le\rho_K\le\ell_K\le G_E\)，对角线为零；
没有把差核声称为正半定矩阵。
若 \(V=E_{\varphi_E}S^E\)，则 \(0\le R_K\le L_K\le V\)。

## 3. 完整奇偶和如何变成一次真实连接

给定 \(H\subseteq J\) 和与 \(J\) 不交的有限新边块 \(B\)，
\(I_A^J\) 表示每个 \(J\)-open cluster 都含偶数个 \(A\)-marks。
其真实密度及 normalizer 是
\[
 \mathscr D_B^J=\sum_{C\subseteq B}t^{|C|}I_{\partial C}^J,
 \qquad Z_B^J=E_{\varphi_J}\mathscr D_B^J.
 \tag{R7}
\]
\(\varphi_{J\cup B}\) 的旧 \(J\) 位边缘恰为
\((\mathscr D_B^J/Z_B^J)\varphi_J\)。
因此同一个固定 \(S^H\) 的增量是
\[
 E_{\varphi_{J\cup B}}S^H-E_{\varphi_J}S^H
 =\frac1{Z_B^J}\sum_{C\subseteq B}t^{|C|}
       \operatorname{Cov}_{\varphi_J}(S^H,I_{\partial C}^J).
 \tag{R8}
\]
每项由 FK association 非负，循环子集与空边界均保留。

若 \(\Xi_{A;u,v}^J\) 表示仅有两个奇 \(A\)-簇，且正是
包含 \(u,v\) 的两个不同 \(J\)-簇，则逐配置恒等式为
\[
 \Xi_{A;u,v}^J
 =(1-I_{\{u,v\}}^J)I_{A\triangle\{u,v\}}^J .
 \tag{R9}
\]
已有 marks 与 \(u,v\) 重合时用对称差消去；
\(A=\varnothing\) 自动给零，不能留下一个额外正项。

定义
\[
 \mathscr N_{B;u,v}^J
 =\sum_{C\subseteq B}t^{|C|}
                    I_{\partial C\triangle\{u,v\}}^J .
\]
在旧 \(J\) 位给定后，实际新 \(B\) 位的条件 FK 连接满足
\[
 \mathscr N_{B;u,v}^J/\mathscr D_B^J
 =\varphi_{J\cup B}(u\leftrightarrow v\mid\omega_J).
 \tag{R10}
\]
这是对收缩后的 \(J\) 开放簇采用 Edwards–Sokal 的同一个
簇符号展开；闭旧边、平行边与商图自环均按真实条件法处理。

在 R8 的每个子集上使用 BP33 已付的同一组 \(u,v,P\) 下界，
再用 R9–R10，便得到
\[
 E_{\varphi_{J\cup B}}S^H-E_{\varphi_J}S^H
 \ge c_{|P|}E_{\varphi_{J\cup B}}\!\left[
 M_H(u)M_H(v);
 u\leftrightarrow v\text{ in }J\cup B,\quad
 u\nleftrightarrow v\text{ in }J\right].
 \tag{R11}
\]
先乘除逐配置的 \(\mathscr D\)，用真实密度换法，再条件平均。
因此 normalizer 是被精确积分吸收的，且整个正展开被保留。

取 \(J=H,B=K\) 得 R1。
若 \(K=B_1\cup\cdots\cup B_m\) 按序恢复，
\(J_i=H\cup B_1\cup\cdots\cup B_{i-1}\)，则得到 R11 的增量和，
每项仍使用各自的 \(\varphi_{J_i\cup B_i}\) 与 \(J_i\)-断开事件。
中间法不能全部换成 \(\varphi_E\)。

路径、端点与恢复选择在 FK 抽样之前固定，可依赖已固定的历史。
可以对已经完成期望的标量证书取可数上确界，
不能把配置依赖路径选择或上确界移进期望。

另对有保留路径 \(P:x\to y\) 的不同源点，直接用 BP12 得
\[
 \begin{split}
 \rho_K(x,y)
 &\ge c_{|P|}\varphi_E(x\leftrightarrow y\text{ in }E,\quad
                           x\nleftrightarrow y\text{ in }H),\\
 \rho_K(x,y)
 &\ge\frac{c_{|P|}}{1+c_{|P|}}\ell_K(x,y).
 \end{split}
 \tag{R12}
\]
第二步用连接损失事件概率 \(=\ell_K-\rho_K\)。
没有保留路径时不作此断言；长路径常数会衰减。
这不推出一般随机多删边的 \(R_K\asymp L_K\)，
BP33 的有限串联反例仍适用。

## 4. 回避删边端点的簇比较控制完整损失

设 \(T=V(K)\)。若一个精确簇 \(C\) 不接触 \(T\)，
没有任何 \(K\) 边与它相接，于是在全图配置中
\[
 \{C_H(x)=C\}=\{C_E(x)=C\}.
 \tag{R13}
\]
在 \(\varphi_H\) 中条件于 \(C_H(x)=C\)，其边界关闭，
内部连接，外部边仍服从真正的自由
\(\varphi_{H_{\neg C}}\)。所有奇偶密度的 marks 都在外部。
于是
\[
 \varphi_E(C_E(x)=C)
 =\varphi_H(C_H(x)=C)
   \frac{E_{\varphi_{H_{\neg C}}}\mathscr D_K^H}
        {E_{\varphi_H}\mathscr D_K^H}
 \le\varphi_H(C_H(x)=C).
 \tag{R14}
\]
密度 \(\mathscr D_K^H\) 单调，删边 FK 比较支付最后一个符号。
这不假定存在同时保留所有远簇不变的自适应耦合。

将连接且回避 \(T\) 的概率记作 \(a_E,a_H\)，则
\(\delta=a_H-a_E\ge0\)。
三个真正的 hit 概率分别是：

- \(b_E\)：全图法中的全图连接，且全图簇触及 \(T\)；
- \(b_{H,+}\)：全图法中的 \(H\) 连接，且 \(H\) 簇触及 \(T\)；
- \(b_{H,-}\)：真正下图法中的 \(H\) 连接，且 \(H\) 簇触及 \(T\)。

精确地，
\[
 \rho_K=b_{H,+}-b_{H,-}-\delta,\qquad
 \ell_K=b_E-b_{H,-}-\delta.
 \tag{R15}
\]
所以 \(0\le\rho_K\le b_{H,+}-b_{H,-}\)，
\(0\le\ell_K\le b_E-b_{H,-}\le b_E\)。
对非负源求和得到 R2。
其中的 \(H\) 簇依赖 \(K\)，不能在历史平均时伪装成独立对象；
R2 中的全图簇则可从独立的原 \(\varphi_E\) 样本产生。

## 5. 原历史平均、簇势与源平方尾部

原 source/history 法始终是
\[
 \nu(\xi,\eta,h)=
       \frac{w_\xi w_\eta G_E(\xi,\eta)}{V}\pi_{\xi\to\eta}(h),
 \quad F(a)=\sum_xw_xG_E(a,x),\quad F_*=\sup_aF(a).
 \tag{R16}
\]
它保留实际补全、所有零查询和空对角历史。
已有 SP/HS–MB 接口给出
\[
 V(K_h)\subset V_h+B_1,\qquad
 \nu(a\in V_h)\le F(a)^2/V,\qquad |B_1|=7.
 \tag{R17}
\]
每条查询的活动端点已访问，零查询的另一端点未必访问，
所以必须付这个七点邻域。

对独立全图 FK 样本中的每个簇 \(C\)，固定该样本后用
可数并集界，得到
\[
 \nu(C\cap V(K_h)\ne\varnothing)
 \le q_w(C):=\min\left\{1,\frac1V
                        \sum_{a\in C+B_1}F(a)^2\right\}.
\]
Tonelli 和 R2 给出
\[
 E_\nu R_{K_h}\le E_\nu L_{K_h}
 \le\mathcal Q_w:=
 E_{\varphi_E}\sum_C M_w(C)^2q_w(C)\le V.
 \tag{R18}
\]
不需要 \(E_\nu|K_h|\)，也没有把原 prior 换成删图或 posterior 法。

对任何实数 \(M\ge0\)，定义
\[
 \mathcal T_w(M)=E_{\varphi_E}
                   \sum_C M_w(C)^2\,1_{\{|C|>M\}} .
 \tag{R19}
\]
无限簇的大小取无穷。有限簇有 \(|C+B_1|\le7|C|\)，故
\[
 \mathcal Q_w
 \le\min\{1,7MF_*^2/V\}\,[V-\mathcal T_w(M)]
       +\mathcal T_w(M)
 \le7MF_*^2+\mathcal T_w(M).
 \tag{R20}
\]
被拆分的是支配量 \(\mathcal Q_w\)，不是宣称响应本身具有
某个独立簇求和分解；小簇的源平方质量恰为
\(V-\mathcal T_w(M)\)。

可将这写为概率测度
\(\widehat P_w(d\omega,C)=M_w(C)^2\varphi_E(d\omega)/V\)。
它是源质量平方加权的“配置加一个簇”分布；
其配置边缘是 \((S^E/V)\varphi_E\)，不是原 FK 边缘。
这只是报告 R18 的归一化记法，不替换历史法或 R18 中的原期望。

## 6. 无限体积与全部实 Gaussian 尺度

先固定 \(K\)、有限块、端点、路径和可和源，再取原临界自由盒。
单调 FK 耦合中的每个连接都有有限路径见证。
有限连接分割最终稳定，支付奇偶多项式及非单调连接差的过限；
\(W^2\) 支配源和，固定块的真实 \(Z\ge1\) 支配密度商。
上界通过有限 \(T\) 的 hit 事件过限，
不需要整个无限精确簇事件的收敛。
无限 FK 簇允许存在，其可和源质量仍有限。
不交换外盒极限与增长源尺度。

使用原
\(g_N=e^{-|x|^2/N^2}\)、\(w_N=g_N/A_N\)、\(V_N=1\)，
\(N\ge4\) 为任意实数。PB25–31 已证明
\(F_{*,N}^2\le1/(c_{\rm eff}N)\)；
它采用完整实际临界谱密度且无遗漏零模原子，
不采用预先假设的纯幂归一化。代入 R20 即得 R3，以及
\[
 \mathcal Q_{w_N}\le
   \widehat E_{w_N}\min\{1,7|C|/(c_{\rm eff}N)\}.
 \tag{R21}
\]

沿任意无界实尺度族，若另有
\(\liminf E_{\nu_N}R_{K_h}(w_N)\ge\delta>0\)，
则每个满足 \(M_N/N\to0\) 的非负阈值都必须满足
\[
 \liminf_N\mathcal T_{w_N}(M_N)\ge\delta.
 \tag{R22}
\]
完整损失的正 liminf 也有这个必要条件。
正簇尾不是正响应的充分条件；本批没有估计这份尾部的正量或消失。

固定历史后仍可用 \(0\le z_h\le w_N\) 代入 R1 或恢复式，
原 source/history 权与 normalizer 均不变。
\(z_h=w_N1_{(V_h+B_r)^c}\) 测试 MB32 的真正 far 响应。
标量证书被 \(R_{K_h}(z_h)\le R_{K_h}(w_N)\le1\) 支配，
因此原平均与可数选择不需历史长度矩。
该 far 证书的正原平均仍未支付。

## 7. 来源、审查和原题状态

数学作者独立形成了完整奇偶和合并、回避簇比较与原平均上界。
Root 选定合并批次并提出完整范围要求，未提供证明步骤或修复；
其对冻结 FH544 的完整非作者审查是唯一新增数学审票。
作者实际完整读取 review278 后，于 15:13:26 UTC 记录接受，
随后仅追加形成记录 §7；冻结主稿与审稿未改。

本报告整理者实际完整读取 FH544、review278、最终 formation352，
并全文读取真实 B33 发布回执。
这些是报告接收，不是第二个完整数学独审。
BP33、MB32、PB18 和 SP/HS 的旧完整或部分读域分别保留在
形成记录及来源账中；哈希核验不扩大任何人的实际正文读域。
P67 的 CFK/cut 比较与后置 current/簇大小探索均不属于 FH 前件。

数学程序、模拟、枚举、CAS、形式检查器和旧诊断重跑：**0**。
文件字节、JSON、链接和控制字符等行政检查使用 uv run，
不充当证明。其他 unit 与本 unit 的冻结前件未修改。

原 [问题目标](../input/problem.md) 仍未解决：固定
\(c>0,\Delta_\sigma\in(1/2,1)\) 的纯幂归一化；
全部正实网格的唯一 \(\mathcal S'\) 非高斯场极限及各阶混合矩；
完整 scalar OS、对称性、反射正性与聚类；
分离点光滑核与标准化两点函数；
包括特殊共形变换的全部有限像 Möbius 协变。
本批给出同法的响应上下接口，并未把必要的簇尾条件当成这些结论。
