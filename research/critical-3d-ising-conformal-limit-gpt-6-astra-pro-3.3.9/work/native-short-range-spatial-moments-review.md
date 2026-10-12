# NSM 指定完整非作者、非盲审查

审者：/root/source_split_review。作者：/root/overlap_subdivision_review。Ising 3.3.9；2026-10-12 UTC。

**数学结论：PASS。** 本票完整重建冻结 NSM1–28 与全部未编号证明，准确保留原 native 法、随机逆平方和显式尺度费用。声明范围内必改数学 0、未解决审查 blocker 0、候选修补 0。原 NE7 的一阶统一常数和原非 Gaussian 共形缩放极限仍 OPEN。原候选与作者 freeze 不作修改。

## 1. 精确对象、实际阅读与独立性

指定主稿为 native-short-range-spatial-moments.md，23,855 B／398 LF／0 CR，SHA256 b172aa513e780821a8b92ab6198e87de6fddbd0905a121beebd1710b1bffe9ec，Git blob aecdbcb60a4e69e9aaf3e136673261de6bc8b415。

配套 native-short-range-spatial-moments-author-freeze.json 为28,623 B／496 LF／0 CR，SHA256 d127e8f3a4e0e78f93878c18d735061fed0cc807c1a70e0bb13f10522f15b2ee，Git blob 923fa9c7bea4e0f51b7603e3f8855ac7fbe0335e。

本轮已经亲自完整读取主稿1–135、136–270、271–398 LF，以及 freeze 1–170、171–340、341–496 LF，所有输出未截断。行政身份核对与正文阅读分开。审查覆盖 NSM1–28、全部未编号证明、条件幂律表、全实尺度、来源和角色陈述，不是局部票。

本人是旧 NMT 的指定非作者非盲审者，也是本 unit QTM/QFM 作者；本人从未参与 NSM 新稿形成、未提供它的推导或修补。NSM 只采用 NMT 与所写 CT 输入，不以本人 QFM 为新前提。本票只计 NSM 的一张完整票，不把旧 NMT、QTM/QFM 或并行 GMR 角色累加。

## 2. 已完成的独立数学重建摘要

在确切原有序 marks／单条 pair-source current 的 complete marked odd-edge 分量 \(S\) 上，\(N=|S|\ge1\) 且几乎处处有限。原短程能量
\[
D_R(S)=\frac{R^3}{\lambda_R N^2}
\sum_{x,y\in S,\ |x-y|_\infty<R}G_c(x-y)
\]
逐样本保留原随机逆平方、所有有序点对和对角。

从 CT2 的尺度二点上界及滑动 susceptibility 比较可得到 \(G_c(z)\le C/(1+|z|_\infty)\)。三维有限集合排布因而给每行 \(Cn^{2/3}\)、总和 \(Cn^{5/3}\)。另一条截断平方核 Cauchy–Schwarz 给每行 \(e^{3/8}\sqrt{n\mathcal B_R}\)、总和 \(e^{3/8}n^{3/2}\sqrt{\mathcal B_R}\)。乘原 \(R^3/(\lambda_Rn^2)\) 后正是 NSM11 的 \(\mathcal P_RY_R^{1/3}\) 与 \(\mathcal T_RY_R^{1/2}\)，\(Y_R=\ell_R/N_R\)。

原 marks 的源自卷积保持 Gaussian 平移系数。因 \(S\) 中含一条连接两个不重合 marks 的简单奇边路径，\(N\ge1+|a-b|_\infty\)。原 marks 边际据此给 \(Q_R(N\le n)\le Cn^2/\lambda_R\)，与已付 NMT 的 \(C\mathcal B_Rn/\lambda_R\) 相交，得到
\[
Q_R(Y_R>t)\le\min(1,C/t,C\eta_R/t^2).
\]
对它分段积分时，\(\alpha=1\) 正好保留 \(1+\log_+\eta_R\)；\(1<\alpha<2\) 保留 \(\max(1,\eta_R)^{\alpha-1}\)。代入两条逐样本空间估计，得到 NSM19–23 的全部范围与端点。

尺度代数给 \(\mathcal P_R/K_R=\xi_R^{2/3}\)、\(\mathcal T_R/K_R=\xi_R^{1/2}\)，所以不能抹去 \(\xi_R\) 费用。确定性付款尺度 \(\mathcal H_R=\min(\mathcal P_R,\mathcal T_R)\to\infty\) 与原随机能量均值是否发散是两件事；原 NE7 一阶常数仍未支付。

以下 §§3–10 给出完整手工重建、已闭合 NMT 实际接收的采用、直接 CT 合同、准确来源归属与全部逐号裁决。它们共同确定本票的采用范围。

### 2.1 本轮已经新增完成的来源阅读

已经实际读完 CT 主稿所需的连续1–150／243 LF，精确 Git 2b6493be12992cd915ec327625fee959b443fab1。其中 CT2 确实声明固定临界 \(\beta_c\)、三维、所有整数 \(n\ge m\ge1\) 的 \(\chi_n/n^2\le C\chi_m/m^2\)，且其有限常数吸收 \(1/\beta_c\)；CT4 直接给 full Gaussian 的 \(V_R\asymp R^3\lambda_R\)。NSM6–7 从这些合同出发的短推论成立。后半 CT、它的独审／接收或 ADC/MMS primary 全文没有因这150 LF被宣称重新全文阅读。

另已亲自完整读取 NMT 实际作者接收全部101 LF，14,880 B，SHA256 ee50000394cb3f53b43b5888d334341b33ed39b57636ef13d74cfe3ec13dfe9e，Git 7dddda07081fafadf8cc76fbbc1e237fb2a1bbf7；原 NMT 完整票由本人此前撰写并全文自读。接收逐项确认同一原 native 法、全实尺度线性下尾、严格低于一阶的逆矩、Gaussian 比较、\(\ell_R\to\infty\) 和旧 \(K_R\) 局域分数费用，0 修补。NSM 采用的旧输入与这条已闭合链相符。

在上述自然边界，本人以另一稿 GMR 的实际作者身份完成该稿完整审票的实际接收，随后恢复本审查。GMR 不成为 NSM 的数学输入或审查组成部分。下面给出本次 NSM 的全部重建、来源账和裁决。

## 3. 原实验、随机对象与确定性尺度：NSM1–5

### 3.1 保留同一原 native 法

固定一个实 \(R\ge R_*\)。原无限临界自由态满足 \(0\le G_c(z)\le1\)、\(G_c(0)=1\)。完整 Gaussian \(w_R\) 绝对可和并逐点正，因此 \(F_R,\lambda_R,V_R,\mathcal B_R\) 均有限且正。特别地，
\[
0<\sum_xw_R(x)^2\le V_R\le\Big(\sum_xw_R(x)\Big)^2<\infty,
\qquad \mathcal B_R\ge1 .
\]
NSM1 的 \(\lambda_R\) 始终是显示的未整体重缩放 Gaussian 的原点源势。即使随后写标准化场或 Binder，也不能在这个符号下改成另一模板。

原 ordered marks 的概率为
\[
\pi_R(a,b)=\frac{w_R(a)w_R(b)G_c(a-b)}{V_R},
\qquad \sum_{a,b}\pi_R(a,b)=1 .
\]
条件于 marks 抽一条 boundary \(a\triangle b\) 的原 sourced current。记录 \(S\) 是这一条 current 含物理标记 \(a\) 的完整奇边分量；其分量顶点数 \(N_R\) 几乎处处为有限正整数。这是已闭合 NMT/NSR 的 complete-record 推送合同，不是 NSM 新证明的无限构造。

当 \(a\ne b\) 时，有限奇边分量的握手恒等式说明包含奇度顶点 \(a\) 的分量必须也包含另一奇度顶点 \(b\)。在无限法中，这同样作用于几乎处处有限的完整分量；不需要把局部 cylinder 收敛误充完整分量收敛。连接性给 \(S\) 内一条简单最近邻路径，至多用 \(N_R-1\) 条边，故
\[
|a-b|_\infty\le |a-b|_1\le N_R-1 .
\]
当 \(a=b\) 时，右式退化为 \(0\le N_R-1\)。奇图为空也保留 marked singleton。完整奇图可有圈，证明没有把它强行改成一条选定路径。

本次最终期望始终在 \(Q_R\) 下。没有加一份 vacuum 后重新定义 \(S\)，没有改用 sourced-plus-vacuum 的正支撑分量、裸 positive-support 分量、FK、独立自旋样本的条件法或包含事件条件法。

### 3.2 原能量、对角与尺度

NSM3 的求和是所有有序 \(x,y\in S\) 中满足 \(|x-y|_\infty<R\) 的项。\(R\ge R_*\ge1\) 保留全部对角，因此逐样本
\[
\frac{R^3}{\lambda_R N_R}
\le D_R(S)
\le\frac{R^3}{\lambda_R}.
\]
上界只用至多 \(N_R^2\) 项和 \(G_c\le1\)。这里的随机逆平方 \(N_R^{-2}\) 未被换成均值、分位数或别的归一化；onsite 下界也没有在后面的估计中删除。固定 \(R\) 下的有界性确保所有固定正阶矩本来有限，本稿有内容的是同时对全部充分大实 \(R\) 的明确费用控制。

NSM4 精确采用 NMT5–6、NMT9–10 和其 §6：
\[
Q_R(N_R\le a\ell_R)\le\min(1,C_*a),\quad
E_{Q_R}(\ell_R/N_R)^\alpha\le\frac{C_*^\alpha}{1-\alpha}
\quad(0<\alpha<1),
\]
\[
V_R\asymp R^3\lambda_R,\quad
\lambda_R^2\le CR^3\mathcal B_R,\quad
\lambda_R,\ell_R\longrightarrow\infty .
\]
这些是不需要 selected SQ、临界纯幂或正第四振幅的同源、同法、all-real 输入。本票不另发 NMT 票。

NSM5 的四个量是确定性的：
\[
\mathcal P_R=\frac{R^3\mathcal B_R^{1/3}}{\lambda_R^{4/3}},
\quad
\mathcal T_R=\frac{R^3\mathcal B_R}{\lambda_R^{3/2}},
\quad
\eta_R=\frac{\lambda_R}{\mathcal B_R^2},
\quad
\xi_R=\frac{\lambda_R}{\mathcal B_R^4}.
\]
它们既不是概率，也没有默认一致有界。\(\eta_R\) 和 \(\xi_R\) 分别出现在不同的后续费用中，不能混用。

## 4. 全局 IR 包络与逐样本空间支付：NSM6–11

### 4.1 CT2 实际可给出的无尺度常数

CT2 在固定 \(\beta_c>0\) 的原无限临界自由态给出：令 \(r=|z|_\infty\)，当该整数 \(r\) 足够大时 \(G_c(z)\le C\chi_r/r^3\)，以及所有整数 \(n\ge m\ge1\) 的滑动比较
\[
\frac{\chi_n}{n^2}\le C\frac{\chi_m}{m^2}.
\]
其中模型常数可吸收固定 \(1/\beta_c\)。取 \(m=1\)，\(\chi_1<\infty\)，得到 \(\chi_n\le Cn^2\)。代入二点上界，并用 \(G_c\le1\) 吸收有限多个短距离，正是
\[
G_c(z)\le\frac{C_{\rm IR}}{1+|z|_\infty},
\qquad
\chi_s\le C(1+s)^2\quad(s\ge0).
\]
这里 \(\chi_s\) 按实际格点球定义，实半径只改变取整常数。第一式不是宣称原关联具有指数 \(p=1\) 的两侧幂律。

在第 \(k\) 个 \(\ell^\infty\) 壳上，点数至多 \(C(1+k)^2\)，而 \(|z|_2\ge k\)。Gaussian 源势的该壳贡献至多
\[
C(1+k)e^{-k^2/(2R^2)}.
\]
对 \(k\ge0\) 求和给 \(\lambda_R\le CR^2\)，对所有实 \(R\ge R_*\) 使用同一常数。NSM6–7 的取整、小距离和 onsite 均已涵盖。

### 4.2 有限集合的排布估计

令 \(A\subset\mathbb Z^3\) 非空有限，\(n=|A|\)，\(x\) 任意。对实 \(L\ge1\) 将点分为 \(|x-y|_\infty\le L\) 与其外，得到
\[
\begin{aligned}
\sum_{y\in A}G_c(x-y)
&\le C\sum_{|z|_\infty\le L}(1+|z|_\infty)^{-1}
   +\frac{Cn}{1+L}\\
&\le C(L^2+n/L).
\end{aligned}
\]
取 \(L=n^{1/3}\ge1\)，每行至多 \(Cn^{2/3}\)，再对 \(x\in A\) 求和即为
\[
\sum_{x,y\in A}G_c(x-y)\le Cn^{5/3}.
\]
这是对任意有限集合的确定性陈述：不需要 \(A\) 连通，不需要 \(A\subset Q_{MR}\)，也不要求由 current 抽取。它尤其适用于实际样本 \(A=S\)。截去远距非负项只会减小总和。\(n=1\) 和 \(x=y\) 已包括，未在优化 \(L\) 时误用 \(L<1\)。

### 4.3 截断平方核估计

对每个 \(x\in A\)，Cauchy–Schwarz 给
\[
\sum_{\substack{y\in A\\|x-y|_\infty<R}}G_c(x-y)
\le n^{1/2}
\left(\sum_{|z|_\infty<R}G_c(z)^2\right)^{1/2}.
\]
在该截断内，\(|z|_2^2<3R^2\)，所以
\[
\sum_{|z|_\infty<R}G_c(z)^2
\le e^{3/4}\mathcal B_R.
\]
开半径或 \(z=0\) 都不损害这个上界。每行常数正是 \(e^{3/8}\)，总 ordered 和不超过 \(e^{3/8}n^{3/2}\mathcal B_R^{1/2}\)；没有少一个平方根或把 \(n\) 错当 pair 数。

在同一记录上乘原 \(R^3/(\lambda_RN_R^2)\)，得到 NSM11：
\[
D_R\le C\frac{R^3}{\lambda_RN_R^{1/3}}
     =C\mathcal P_RY_R^{1/3},
\quad
D_R\le e^{3/8}\frac{R^3\mathcal B_R^{1/2}}{\lambda_RN_R^{1/2}}
     =e^{3/8}\mathcal T_RY_R^{1/2},
\quad
Y_R=\frac{\ell_R}{N_R}.
\]
两项代入 \(\ell_R=\lambda_R/\mathcal B_R\) 后的 \(\lambda_R,\mathcal B_R\) 次方完全相消。证明直接在每个样本结合能量和质量，不需要质量—能量独立，也没有使用全局试探能量 \(I_R\) 的另一次 Hölder 付款。


## 5. 原 marks 近距尾与逆质量积分：NSM12–18

### 5.1 原 Gaussian 自卷积与端点约束

令 \(A_R(z)=\sum_aw_R(a)w_R(a+z)\)。配方给精确恒等式
\[
A_R(z)
=e^{-|z|_2^2/(4R^2)}
 \sum_a e^{-|a+z/2|_2^2/R^2}.
\]
每一维的平移格点 Gaussian 和对所有平移一致至多 \(CR\)，故三维内和至多 \(CR^3\)。因此 NSM12 的系数 \(1/(4R^2)\) 与 \(CR^3\) 都正确；没有把非整数平移直接等同于未平移格点和。

当实 \(n\ge1\) 时，\(N_R\le n\) 强制 \(|a-b|_\infty\le n-1\le n\)。直接在原 normalized marks 边际求和：
\[
\begin{aligned}
Q_R(N_R\le n)
&\le\frac1{V_R}
 \sum_{|z|_\infty\le n}G_c(z)A_R(z)\\
&\le\frac{CR^3\chi_n}{V_R}
\le\frac{Cn^2}{\lambda_R}.
\end{aligned}
\]
最后用 \(V_R\ge cR^3\lambda_R\) 和 \(\chi_n\le C(1+n)^2\le C'n^2\)。当 \(0<n<1\) 时左侧为零，统一写同一上界无问题。重复 marks 对应 \(z=0\)，保留在自卷积与 susceptibility 中；没有另除去其概率。

该路径和源距离机制已有 PC §§1/5.1 的先行版本；NSM13 以本 full Gaussian 原边际重现其可用小距离上界。作者明确保留这一信用，没有把已有源距离思想当作新一般定理。

### 5.2 同法相交而非独立化

NMT5 取 \(a=n/\ell_R\) 给另一项 \(C\mathcal B_Rn/\lambda_R\)。与上式和概率至多一同时使用，得到 NSM14：
\[
Q_R(N_R\le n)
\le\min\left\{1,\frac{C\mathcal B_Rn}{\lambda_R},
                  \frac{Cn^2}{\lambda_R}\right\}.
\]
三个上界作用于同一事件、同一 law；取最小值不涉及独立性假设。用 \(n=\ell_R/t\) 并注意严格事件 \(Y_R>t\) 只让事件更小，得到
\[
Q_R(Y_R>t)\le
\min\left\{1,\frac Ct,\frac{C\lambda_R}{\mathcal B_R^2t^2}\right\}
=\min\{1,C/t,C\eta_R/t^2\},
\qquad Y_R\le\ell_R .
\]
实阈值和 \(n<1\) 的退化区间均已处理；不能把此处原 \(Q_R\) 换成条件于 marks 分离的法。

### 5.3 每个积分区间与两个端点

对 \(0<\alpha<2\)，非负层积分恒等式为
\[
E Y_R^\alpha=\alpha\int_0^\infty
t^{\alpha-1}Q_R(Y_R>t)\,dt .
\]
固定 \(R\) 时也可先以 \(Y_R\le\ell_R\) 截断；以下上界直接将积分延至无穷，所有项均非负。

若 \(0<\alpha<1\)，NMT6 已给 \(C_*^\alpha/(1-\alpha)\)，即 NSM16 中 \(\mathfrak M_\alpha(\eta)=1\) 的情形。若 \(\alpha=1\)，置 \(A=\max(1,\eta_R)\)，在 \((0,1)\)、\((1,A)\)、\((A,\infty)\) 分别用 \(1,C/t,C\eta_R/t^2\)，得到
\[
E Y_R\le1+C\log A+C\eta_R/A
\le C(1+\log_+\eta_R).
\]
当 \(\eta_R<1\) 时中间区间为空，\(\eta_R/A\le1\)，仍成立。

若 \(1<\alpha<2\)，相同分段给
\[
E Y_R^\alpha
\le1+\frac{C\alpha}{\alpha-1}(A^{\alpha-1}-1)
 +\frac{C\alpha}{2-\alpha}\eta_RA^{\alpha-2}
\le C_\alpha A^{\alpha-1}.
\]
这正是 NSM18。后一积分要求严格 \(\alpha<2\)；常数允许随固定 \(\alpha\) 接近端点而变大。合起来得到 NSM17，函数为
\[
\mathfrak M_\alpha(\eta)=
\begin{cases}
1,&0<\alpha<1,\\
1+\log_+\eta,&\alpha=1,\\
\max(1,\eta)^{\alpha-1},&1<\alpha<2.
\end{cases}
\]
这没有证明 \(\alpha=1\) 的一致无费用逆矩，更没有宣布 \(\alpha=2\) 的同式。固定尺度的全部高矩有限与这里保留费用的一致陈述准确分开。

## 6. 同一原能量的尾和全部声明矩：NSM19–24

### 6.1 尾事件的两个幂次

由 \(D_R\le C_0\mathcal P_RY_R^{1/3}\)，事件 \(D_R>\mathcal P_Ru\) 强制 \(Y_R>(u/C_0)^3\)。将这个阈值代入 NSM15，并把 \(C_0^3,C_0^6\) 吸收进模型常数，得到
\[
Q_R(D_R>\mathcal P_Ru)\le
\min\{1,Cu^{-3},C\eta_Ru^{-6}\}\quad(u>0).
\]
平方核界同理给
\[
Q_R(D_R>\mathcal T_Ru)\le
\min\{1,Cu^{-2},C\eta_Ru^{-4}\}.
\]
因此 NSM19–20 对全部 \(u>0\) 都成立；在小 \(u\) 区间保留概率至多一，未把只适合大阈值的幂尾延成错误的小阈值断言。

### 6.2 矩费用与严格端点

逐样本不等式取 \(\theta\) 次并使用 NSM17：
\[
E_{Q_R}(D_R/\mathcal P_R)^\theta
 \le C_\theta\mathfrak M_{\theta/3}(\eta_R),
 \qquad 0<\theta<6,
\]
\[
E_{Q_R}(D_R/\mathcal T_R)^\theta
 \le C_\theta\mathfrak M_{\theta/2}(\eta_R),
 \qquad 0<\theta<4 .
\]
常数只依赖固定模型与固定阶数。对照 NSM21 展开表，全部区间如下。

| 原归一化 | 阶数范围 | 必须保留的右侧费用 |
|---|---|---|
| \(D_R/\mathcal P_R\) | \(0<\theta<3\) | \(C_\theta\) |
| \(D_R/\mathcal P_R\) | \(\theta=3\) | \(C(1+\log_+\eta_R)\) |
| \(D_R/\mathcal P_R\) | \(3<\theta<6\) | \(C_\theta\max(1,\eta_R)^{\theta/3-1}\) |
| \(D_R/\mathcal T_R\) | \(0<\theta<2\) | \(C_\theta\) |
| \(D_R/\mathcal T_R\) | \(\theta=2\) | \(C(1+\log_+\eta_R)\) |
| \(D_R/\mathcal T_R\) | \(2<\theta<4\) | \(C_\theta\max(1,\eta_R)^{\theta/2-1}\) |

严格上端 \(\theta=6,4\) 没有包含在相应无穷尾积分里。没有用“固定尺度存在高矩”消除其费用或补进这些端点，也没有将这里的幂次称为最优边界。

对最初无需 NSM13 的部分，NMT6 直接给更明确的 NSM22：
\[
E(D_R/\mathcal P_R)^\theta
\le \frac{C^\theta C_*^{\theta/3}}{1-\theta/3}
\quad(0<\theta<3).
\]
平方核同样给 \(e^{3\theta/8}C_*^{\theta/2}/(1-\theta/2)\)（若统一记常数则吸收指数常数），范围为 \(0<\theta<2\)。这里的 \(1-\theta/3\) 与 \(1-\theta/2\) 来自原逆矩，次序没有错位。

### 6.3 同一记录上确定性选择付款尺度

置 \(\mathcal H_R=\min(\mathcal P_R,\mathcal T_R)\)。对固定 \(R\)，这个选择只由原二点函数决定，不由抽出的记录决定。若 \(\mathcal P_R\le\mathcal T_R\)，用 \(\mathcal P_R\) 的矩式；否则用 \(\mathcal T_R\) 的矩式。取两个常数较大者即得
\[
E(D_R/\mathcal H_R)^\theta\le C_\theta
\quad(0<\theta<2),\qquad
E D_R\le C\mathcal H_R .
\]
这正是 NSM23。无需假设两个能量上界独立，也不需要交换最小值与期望。统一 \(\mathcal H_R\) 范围仍为严格 \(\theta<2\)；不能因另一分支可到三阶而把它整体写成三阶。

NSM24 的代数为
\[
\mathcal H_R\le\mathcal P_R
=\frac{R^3}{\lambda_R}\ell_R^{-1/3},
\qquad \ell_R^{-1/3}\to0.
\]
因此新一阶上界相对逐样本粗界 \(R^3/\lambda_R\) 有明确趋零因子。此处没有得到 \(D_R\to0\)，也没有得到它的尺度无关均值。


## 7. 旧费用、条件幂律及 NE7：NSM25–28

### 7.1 与同一个旧 \(K_R\) 的准确比较

由 \(K_R=R^3\mathcal B_R^3/\lambda_R^2\)，逐项相除得到
\[
\frac{\mathcal P_R}{K_R}
=\lambda_R^{2/3}\mathcal B_R^{-8/3}
=\xi_R^{2/3},
\quad
\frac{\mathcal T_R}{K_R}
=\lambda_R^{1/2}\mathcal B_R^{-2}
=\xi_R^{1/2}.
\]
因此 \(\mathcal H_R/K_R=\min(\xi_R^{2/3},\xi_R^{1/2})\)。这里没有把 \(\eta_R=\lambda_R/\mathcal B_R^2\) 误放进比值。

若另外有 \(\sup_R\xi_R<\infty\)，则 \((D_R/K_R)^\theta=(D_R/\mathcal P_R)^\theta\xi_R^{2\theta/3}\)，用 NSM22 可得每个 \(0<\theta<3\) 的原 \(K_R\) 归一化无条件矩。这是正确的条件推论，但 NSM 没有支付所需的 \(\xi_R\) 上界。因此旧 NMT 的局域 \(K_R\)、\(\theta<1/3\) 与新的无条件 \(\mathcal P_R\)、\(\theta<3\) 是不同费用的陈述。

本稿确实说明那次 Hölder 的 \(1/3\) 并非“原能量在任何明确归一化下”的矩上限；它没有完整判定在旧 \(K_R\) 下是否能消除全部损失。该限定与主稿吻合。

### 7.2 确定性上界费用确实发散

从 \(\lambda_R\le CR^2\)、\(\mathcal B_R\ge1\)，
\[
\mathcal P_R
=\frac{R^3\mathcal B_R^{1/3}}{\lambda_R^{4/3}}
\ge cR^{1/3}.
\]
从 \(\mathcal B_R\ge c\lambda_R^2/R^3\)，
\[
\mathcal T_R
=\frac{R^3\mathcal B_R}{\lambda_R^{3/2}}
\ge c\sqrt{\lambda_R}.
\]
所以 \(\mathcal H_R\ge c\min(R^{1/3},\sqrt{\lambda_R})\to\infty\)，使用已闭合的 all-real \(\lambda_R\to\infty\)。这验证 NSM26。这里发散的是列明的确定性付款尺度；上界 \(E D_R\le C\mathcal H_R\) 不能倒过来证明实际均值发散，也不否定以后用更细估计支付 NE7。

### 7.3 条件幂律表的每项校准

单独假设原二点函数具有 \(G_c(z)\asymp(1+|z|_\infty)^{-p}\)，\(1<p\le3/2\)。该假设未用于前面 NSM6–26。对 \(1<p<3/2\)，三维壳在 \(\lambda_R\) 和 \(\mathcal B_R\) 中分别给 \(r^{2-p}\)、\(r^{2-2p}\)；Gaussian 截断下的和阶分别为 \(R^{3-p}\)、\(R^{3-2p}\)。在 \(p=3/2\) 时第二个壳和变为对数。后续仅代入定义：

| 量 | \(1<p<3/2\) 的尺度 | \(p=3/2\) 的尺度 |
|---|---|---|
| \(\lambda_R\) | \(R^{3-p}\) | \(R^{3/2}\) |
| \(\mathcal B_R\) | \(R^{3-2p}\) | \(\log(2+R)\) |
| \(K_R\) | \(R^{6-4p}\) | \(\log(2+R)^3\) |
| \(\mathcal P_R\) | \(R^{2p/3}\) | \(R\log(2+R)^{1/3}\) |
| \(\mathcal T_R\) | \(R^{(3-p)/2}\) | \(R^{3/4}\log(2+R)\) |
| \(\eta_R\) | \(R^{3p-3}\) | \(R^{3/2}/\log(2+R)^2\) |
| \(\xi_R\) | \(R^{7p-9}\) | \(R^{3/2}/\log(2+R)^4\) |

所有表格项均为 \(\asymp\)，没有将常数或对数写成精确等式。若 \(p<9/7\)，\(\xi_R\to0\)，\(\mathcal H_R/K_R\asymp\xi_R^{2/3}\to0\)；若 \(9/7<p<3/2\)，\(\xi_R\to\infty\)，较小比值为 \(\xi_R^{1/2}\to\infty\)。在 \(p=3/2\) 的对数端点，同样趋于无穷；在 \(p=9/7\) 时比值保持同阶。这个比较与主稿一致，是附加假设内的校准，不是原临界指数定理。

### 7.4 原 NE7 事件与未解决项

NSM27 保留旧 NSR28 已付的同一事件
\[
\mathcal A_R=
\{S\subset Q_{M_0R},\
 \lambda_R^{-1}\sum_{x\in S}w_R(x)>b_0/\mathcal B_R\},
\qquad Q_R(\mathcal A_R)\ge\eta_0>0.
\]
\(M_0,b_0,\eta_0\) 在考察 \(R\) 前固定。没有改成“较好”的新 selected event，也没有改为条件法 \(Q_R(\cdot\mid\mathcal A_R)\)。

非负性与 NSM23 立即给
\[
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]\le E_{Q_R}D_R
\le C\mathcal H_R .
\]
这验证 NSM28 的已证部分。其随后“原尺度无关的一阶常数仍未证明”的边界也准确：\(\sup_R E[\mathbf1_{\mathcal A_R}D_R]<\infty\) 没有由这个发散费用界导出。

旧 NE 的远距约化、NSR 正容量比较和 NE7 对第四振幅的充分方向保持旧归属。本票只核本新稿所需的对象、引用和范围；NE7 本身继续是未付输入。原
\[
B_R^{(4)}=3-E_c(X_R/\sqrt{V_R})^4=2\delta_R,
\qquad
\delta_R=(3V_R^2-E_cX_R^4)/(2V_R^2)
\]
的因子二正确。本稿没有取得其固定正下界。

## 8. 全实尺度与无限法的次序

先固定实 \(R\) 及完整未重缩放 Gaussian，使用已闭合 complete-record/free-exhaustion 与可和源 passage 得到原 \(Q_R(a,b,S,\xi)\)。NSM 的空间不等式对每个有限 \(S\) 直接成立；marks 公式是这一 law 的精确边际。因此尾与矩都可以在已构造的原 law 上积分，无需先假设一个有限图能量矩上界对增长 \(R\) 一致。

若选择有限外图途径核对固定 \(R\) 的能量 passage，则使用固定的 \(\lambda_R>0\)，逐样本 \(D_R\le R^3/\lambda_R\)；对每个有限记录，有限点二点函数收敛给能量收敛，而完整记录 TV 控制分布差异。这是有界量的固定尺度 passage。若另使用有限图自己的 \(\lambda_{R,H}\)，还需先固定 \(R\) 并用其收敛到正 \(\lambda_R\)；主稿没有把 translation-invariant IR 无条件施加到每个有限盒自身源势上。

所有空间壳、Gaussian 平移界、实 \(n,L\) 取整以及 NMT 的采用常数均对 \(R\ge R_*\) 一致。最后让 \(R\) 遍历全部充分大实数；没有退回 selected SQ、只看整数序列、交换随 \(R\) 移动的外图阈值，或从局部 cylinder 概率直接跳到完整分量量。

本稿的对象仍是一个固定 full Gaussian 探针的原 native 能量。原问题关于全部实 Schwartz 混合矩、固定 \(c>0\) 和固定纯幂 \(\Delta\in(1/2,1)\)、全部正实 mesh 的无子列唯一非 Gaussian 场律、原二点规范化、OS、cluster、光滑分离核与完整有限像 Möbius/SCT 协变均未完成。NSM 没有把这些目标缩减或替换。


## 9. 本审者实际来源读深、旧票和冻结范围

### 9.1 Operative 输入与原目标

主稿与 author-freeze 的全文阅读范围已列于 §1。下表将本人此前真实阅读、本次新增阅读、作者个人 ledger 和纯字节核验分开，不继承别人的全文阅读。

| 来源 | exact Git blob | 本审者实际阅读与本次采用 |
|---|---|---|
| NMT 主稿，33,108 B / 596 LF | 5ad7e458f64370f09736db1a2f332cbbea56b368 | 此前作为指定完整审者已经全文读及重建；本次定向重读 1–155、365–450，核 NMT5–6、9–10 和 \(\lambda_R,\ell_R\to\infty\)。本次不重做整条 NMT 审查。 |
| NMT author-freeze，34,763 B / 624 LF | 980aa4c9e9bf49132ab6d9caf9d53b36f62de467 | 此前完整读取并恢复过初次输出截断；本轮核原身份，未把其 24 件来源重新称为本次全文读。 |
| NMT 最终完整审票，37,137 B / 489 LF | 539946c98bb037f269db8c680631ba2e52880add | 本人为该旧票作者，此前已全文自读；本轮重读 1–80 复核本人的历史源账。不是 NSM 的第二审者。 |
| NMT 实际作者接收，14,880 B / 101 LF | 7dddda07081fafadf8cc76fbbc1e237fb2a1bbf7 | 本次亲自完整读取 101 LF。核实际作者全读旧票、全部接受、0 修补及其未复制审者新增来源的范围。 |
| CT 主稿，20,968 B / 243 LF | 2b6493be12992cd915ec327625fee959b443fab1 | 此前会话已读完整主稿；本次连续全文读取所需 1–150 LF，含 CT1–9，直接采用 CT2 和 CT4。当前读深不是对后半、其审票/接收或 ADC/MMS primary 的新增全文核验。 |
| NSR 主稿，40,742 B / 499 LF | 9c8cc1e49bb6b2d27d25e730c8225e567921865b | 本人在旧 NMT 审查中完整读 499 LF，采用过其原 native passage、事件和容量接口；本次通过已闭合 NMT 与本人的旧源账复核，不声称新全文重读。 |
| NSR 完整审票，32,171 B / 420 LF | 613a684cac8687883b5c3f3e448aa4c054345a80 | 旧 NMT 审查中实际全文读过；本次核身份并保留修订后 PASS 历史，不新增 NSR 票。 |
| NSR scope / 接收，5,892 B / 100 LF | ac070ae69b7efc55fb8e892d0681343621e1b0fc | 旧 NMT 审查中实际全文读过；本次不将作者的新 NSM 读取声明改写成本人的新阅读。 |
| NSR source JSON，12,807 B / 175 LF | ff6f4be1dfca8c92eededa037c66bc99e27aac1f | 本次仅作为 author-freeze 的 bound source 核字节；没有新增全文语义阅读。作者曾全文读 175 LF 的陈述属于作者自己的 ledger。 |
| 旧 NE，18,593 B / 245 LF | 75d39f5daf4901c0fd90d7eeca48bb3f86bc4605 | 本人在旧 NMT 审查中完整读过；本次重读 1–87、142–175，直接核 NE1、原 marks、NE4、NE7 与 Binder 因子。旧 NE 仍不是本票补发的独审闭合稿，NE7 未证明。 |
| OE/NP interface，25,116 B / 240 LF | bf4bbfe71cf89deeeff27189ce5060a77aa0820f | 本次仅读 95–142，直接看到 IW8 为另一 augmented/occupied SQ 测度极限的 normalized Riesz 分数能量，不是本 \(Q_R\) 的 \(D_R\)。其余正文、完整审票和接收未因这段阅读转为本人已读。 |

上述 NMT 主稿、freeze、审票、接收的 SHA256 依次为 bee4989b22bf99ce9a2e8d70d8e58438cd4ca3292246ade50f71adaf2029765a、40a590997907e98a30e030a24d8c9852713bc0b753f9f017ac2b9e030e8d79c9、b344886e83858f60520e61a686819daf9c39fb20d5ef64debec280994d8b04d7、ee50000394cb3f53b43b5888d334341b33ed39b57636ef13d74cfe3ec13dfe9e。其已闭合性按真正旧审者和旧实际作者接收确认，未靠主稿顶部标签代替。

CT/NSR/NE/OE 直接缓存来源固定 ref 为 93a401730c0d8262bf7eeeee05d8dd5cc145657a；NSM 作者已在完整 freeze 中绑定全部精确 SHA256。CT 的 ADC/MMS primary，本轮没有另打开。NMT 的 NO/NL/有限 response scope 等祖先已有本人的旧审查记录，本次未重新全文审它们或它们全部来源；没有把 inherited PASS 说成本次的新祖先审读。

NSR 当前 canonical 与旧完整审票/接收记载仅顶部状态变化。旧票直接绑定的数学 blob 为 666c9631245d3bfe7e665104914cd39eb83f324c；先前请求该旧 blob 的 404 限制继续保留。本票没有声称重新获取旧对象或亲自执行过状态段反向字节恢复。本人所采用的是实际完整读过的当前数学正文与既有完整审票、scope 接收，不扩大字节核验范围。

### 9.2 本次定向查重的准确范围

下列三件 peer 缓存固定于 daffe5c864d86f952614a616d006c610fd778533。它们用于具体范围与先行信用，本稿的新数学前提仍是已闭合 NMT 和直接读到的 CT 合同。

| 同伴来源 | exact Git blob | 本审者本次实际读深与结论 |
|---|---|---|
| same-sq-native-mass-and-capacity.md，22,902 B / 315 LF | a2945c8e5a903866bf181d972cb46f701180bded | 仅连续 1–85 LF，包含原 law、SQ 限定和主要定理。确认它的 native mass/容量事件是同一 retained SQ 范围；未全文核其后续证明、完整审票或实际接收。作者所记全文 315 LF 不转成本人的读深。 |
| signed-native-energy-geometric-obstruction.md，22,229 B / 307 LF | 14084a4d111471ea6214b54fd8a2af88fd424c72 | 仅连续 1–66 LF，包含实际 signed predictor 的确定性 clump 上界、附加幂律和概率非反例限定。不能据此说原随机 \(D_R\) 矩失败；未新增全文审其后部或其审票/接收。 |
| native-path-capacity-anchor.md，27,929 B / 477 LF | 8dc8f628fd6fa2c43707e0d29645d638d53ac6fd | 实际读 1–45、275–299 LF，直接核原 marks/奇分量、重复标记及 §5.1 的 IR/\(\sqrt{\chi_R}\) 源距离机制。未将作者连续 1–305 LF 阅读复制过来，也未声称完整 PC 审查。 |

NSM13 的具体 Gaussian CDF 上界在本票 §5 自行完整重建，不以未读 PC 后段代证。SMC/SE 的正文顶部审定标签没有被转成本人读过它们的票。OE/IW8 已有另一 law、SQ 极限、严格 \(r<1/3\) 的分数矩，本票明确保留该先行信用；没有将 NSM 说成全库第一次出现负质量矩、源距离证书或 normalized 能量分数矩。

本次只读标题搜索曾有一处合并导航输出被工具截断；它仅用于定位，未被记作上述任何全文阅读。所有声称完整的主稿、freeze、CT 1–150 与 NMT 接收阅读都在完整未截断范围内。没有作全仓库或外部文献优先权穷尽性断言。

### 9.3 冻结与行政核验

完整 author-freeze 记载 14 件 local sources、7 条保护记录，以及独立形成和作者自读范围。本人已逐项重算 main + 14 source + 7 protection 共 22 条身份记录，涉及 17 个不同文件，bytes/LF/CR/SHA256/Git blob 均一致，0 mismatch。保护件中重复出现的 NMT 四链只算原字节保护，不算额外 source 阅读或票。

两个 batch26 intake 保护文件 peer-batch26-tcp-gram-intake.md 与 peer-batch26-tcp-gram-intake-freeze.json 仅行政核身份，未为了这次 NSM 数学审查打开其新正文。未打开作者其他未冻稿，不修改 NSM 两冻结件、NMT 四链、旧 NE、snapshot、canonical、其他 unit 或 remote。没有模拟、枚举、CAS、数值拟合、形式证明器或 received-program 执行；Python 仅经 uv run --no-project python 作 JSON 读取与文本字节身份。

主稿声称作者本人形成新推导、root 只给任务范围而未提供证明、送审时 0 新票，与本审者实际没有参与其形成的事实一致。本票的身份是“旧 NMT 审者、QTM/QFM 作者；NSM 新稿非贡献者、非盲完整指定审者”，不声称与整个证明链或本 unit 历史毫无关联。没有辅助子审者参与本 NSM 票。

## 10. NSM1–28 逐号裁决

以下 PASS 均限定于冻结主稿实际写出的定义、已付结论、条件性或 OPEN 范围，不能把已列费用删除。全部未编号的证明已在 §§3–8 逐项覆盖。

| 项 | 裁决 | 核查结果 |
|---|---|---|
| NSM1 | PASS | 原完整未重缩放 Gaussian，\(\lambda_R,\mathcal B_R,\ell_R,K_R\) 定义及正有限性。 |
| NSM2 | PASS | 正确 ordered marks / 单 sourced current / complete marked odd 分量，重复 marks 与 singleton 保留。 |
| NSM3 | PASS | 原 \(N_R^{-2}\)、有序点对、严格近距与 onsite；固定 \(R\) 有界。 |
| NSM4 | PASS（采用旧合同） | 已闭合 NMT 的原 law 线性下尾、\(\alpha<1\) 逆矩、Gaussian 比较及 all-real 发散；零新 NMT 票。 |
| NSM5 | PASS | \(\mathcal P_R,\mathcal T_R,\eta_R,\xi_R\) 确定性费用定义；未默认有界。 |
| NSM6 | PASS | 直接 CT2 合同，固定临界模型，整数 \(n\ge m\ge1\) 与短距离常数处理。 |
| NSM7 | PASS | 全局 \(G_c\le C/(1+r)\)、\(\chi_s\le C(1+s)^2\)、所有实 \(R\) 的 \(\lambda_R\le CR^2\)。 |
| NSM8 | PASS | 任意有限集合分近远、\(L^2+n/L\)，取 \(L=n^{1/3}\)。 |
| NSM9 | PASS | 每行 \(n^{2/3}\)、ordered 总和 \(n^{5/3}\)，无需包含/连接条件。 |
| NSM10 | PASS | 原截断平方核 Cauchy–Schwarz，Gaussian 权 \(e^{-3/4}\)，平方根常数 \(e^{3/8}\)。 |
| NSM11 | PASS | 两个逐样本能量—逆质量界，原随机分母与全部尺度幂次正确。 |
| NSM12 | PASS | 完整 Gaussian 源自卷积的精确配方与平移一致 \(CR^3\) 上界。 |
| NSM13 | PASS | 原 marks 路径约束、\(Cn^2/\lambda_R\)，实阈值与重复 marks 无遗漏；PC 先行机制有信用。 |
| NSM14 | PASS | 同一法三条合法上界取最小值，不作独立化。 |
| NSM15 | PASS | \(Y_R\) 尾中的 \(\eta_R=\lambda_R/\mathcal B_R^2\)，严格事件和 \(Y_R\le\ell_R\)。 |
| NSM16 | PASS | 三段 \(\mathfrak M_\alpha\) 定义，\(\alpha=1\) 对数明确。 |
| NSM17 | PASS | 每个 \(0<\alpha<2\) 的实际逆矩与正确费用，未填端点。 |
| NSM18 | PASS | \((0,1),(1,A),(A,\infty)\) 积分；\(\eta<1\) 与两分母 \(\alpha-1,2-\alpha\) 正确。 |
| NSM19 | PASS | \(\mathcal P_R\) 归一化尾 \(u^{-3}\) / \(\eta_Ru^{-6}\)，全部 \(u>0\)。 |
| NSM20 | PASS | \(\mathcal T_R\) 归一化尾 \(u^{-2}\) / \(\eta_Ru^{-4}\)，全部 \(u>0\)。 |
| NSM21 | PASS | 全部矩区间，\(\mathcal P\) 的 \(\theta=3\) 与 \(\mathcal T\) 的 \(\theta=2\) 对数费用，以及相应严格上端 6 与 4。 |
| NSM22 | PASS | 不需源距离增强即可有 \(\theta<3\) 的 \(\mathcal P\) 矩；平方核为 \(\theta<2\)，常数分母正确。 |
| NSM23 | PASS | 确定性选择 \(\mathcal H_R\)；\(\theta<2\) 统一归一化矩和一阶 \(C\mathcal H_R\)。 |
| NSM24 | PASS | 相对粗界的 \(\ell_R^{-1/3}\to0\) 因子；未宣称绝对能量趋零。 |
| NSM25 | PASS | 精确 \(\xi_R^{2/3},\xi_R^{1/2}\) 比值；同 \(K_R\) 更高矩所需额外比较仍未付。 |
| NSM26 | PASS | 确定性 \(\mathcal P,\mathcal T,\mathcal H\) 发散；不是实际能量均值发散反例。 |
| NSM27 | PASS（采用旧事件） | 原 NSR28/NE7 的固定事件、全 Gaussian、全部实 \(R\)，不换事件或条件法。 |
| NSM28 | PASS | 事件上一阶 \(C\mathcal H_R\) 上界；原 NE7 一致常数明确仍 OPEN。 |

未编号部分的单独结论：条件幂律表及 \(p=9/7\) 比较 PASS；固定 \(R\) complete-record passage、全实尺度和原全场目标限定 PASS；来源、查重、角色与无新祖先审票的限定 PASS。上述结论不依赖 QTM/QFM、GMR 或作者其他形成中稿。

## 11. 最终结论与实际接收待办

本次指定完整审查对冻结 NSM1–28 及全部未编号文字、证明和 freeze 作 **PASS**。声明范围内，必改数学项 0、未解决审查 blocker 0、候选修补 0；原作者两件冻结对象保持原字节。本票没有提出需要形成新版本的修改，也没有将补充说明当作候选已经修订。

实际贡献是同一原 native 能量的逐样本空间支付、真实端点尾的合用、全部显式矩费用与旧 \(K_R\) 的准确比较。没有支付 NE7 的尺度无关一阶常数、固定正第四振幅或原非 Gaussian 共形场极限。本票只是一张本新稿的非作者、非盲完整审票。

本文只在审者完成最终全文自读后作为冻结票交付；精确 bytes/LF/CR/SHA256/Git blob 在交付消息另行绑定，正文不包含自指哈希。冻结后必须由实际数学作者 /root/overlap_subdivision_review 亲自全文读取本最终票并另作实际接收，才能把本新稿的审查—接收链视为闭合。Root 的采用阅读、旧 NMT 审票和本人的 GMR 作者接收均不能替代这一步。



