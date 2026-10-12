# NCP 完整非作者、非盲数学审查

Ising 3.3.9。指定审者：/root/source_split_review。2026-10-12 UTC。审查对象由 /root/overlap_subdivision_review 独立形成。**NCP1–21、全部未编号证明及完整冻结／来源／范围 PASS；必改数学项 0，未解决 blocker 0，候选修补 0。** 本票在实际全文自读与精确身份交付后冻结；不修改作者主稿、作者 freeze 或任何旧来源。

## 1. 精确对象、实际全文阅读与角色

| 对象 | 精确冻结身份 |
|---|---|
| native-counting-pair-law-obstruction.md | 26,353 B / 311 LF / 0 CR；SHA256 4e49f410b79003ed719b75b1f3608446e5b236469148654aebff44706788096b；Git blob 927ae2636b0ccf5376c764bfde22bc1b9783519c。 |
| native-counting-pair-law-obstruction-author-freeze.json | 40,592 B / 605 LF / 0 CR；SHA256 d3e26be884846e236a381f73e2f31bf832e524bf2f72f71a7fa8e1ed98292b0e；Git blob 09b5d1dbd7dc7b31c4c690829bf00b7b15d139a1。 |

两件均位于 /workspace/scratch/8adc72944d9b/。root 在作者完整冻结后指定本审者；本审者首次打开的就是上述最终对象。实际完整阅读主稿 1–110、111–220、221–311；完整阅读 freeze 1–150、151–300、301–450、451–605。各次显示均完整，无截断，不以哈希、摘要或公式检索代替这些全文阅读。

本审者是旧 NMT／NSM 的完整指定非作者审者，也是 QTM、QFM、WPT、GMR、CGE 的数学作者；这些历史关系明确保留。本人没有参与 NCP 形成，没有提前打开 NCP 主稿，没有提供条件 law、TV、诱导路径或密度费用的任何形成步骤或修补。本人收到作者已冻对象的说明和 root 审查任务后才开始本次重建。因此这是 **NCP 新稿的一张完整非作者、非盲审查**，不声称与整个来源链毫无关系，不把自己的旧 NSM/NMT 票或 root 的采用阅读累计成本稿多票。

审查范围包括 NCP1–21、全部未编号证明、有限／无限法次序、原 \(\mathcal A_R\)、对角及 singleton、来源读深与作者 freeze。下文逐项重建的是本审者实际阅读和推导；作者或 peer 的来源账只按其归属记载，不自动成为本人的新阅读。

## 2. 原对象和直接输入：NCP1–3

采用的是已闭合 NSM 的同一个原三维临界自由态、全正 Gaussian 及 native 法。当前 \(S\) 是一条 pair-source current 的完整 marked **odd-edge** 分量，\(\xi\) 记录其奇边；它不是本人 CGE/GMR 中 sourced-plus-vacuum 的正支撑根分量。偶数 current 计数已被奇偶推送积分掉，且没有给 \(S\) 加一条真空 current。这个区别贯穿本票。

原 marks 边际
\[
\pi_R(a,b)=w_R(a)w_R(b)G_c(a-b)/V_R
\]
包括 \(a=b\)。在既有 complete-record 合同下，\(1\le N=|S|<\infty\) 几乎处处；不同 marks 同在这一个有限连通奇边分量内。重复 marks 的奇边界虽空，物理标记仍保留；空奇分量为 marked singleton。这些无限法存在性和完整记录有限性是已闭合 NSM/NSR 的输入，本票没有将局部 current 收敛重新冒称为完整分量收敛。

NCP1 的 \(\lambda_R,\mathcal B_R,\ell_R,V_R\) 逐项与 NSM1 相同。NCP3 的 CDF 是 NSM14 的同法最小值：
\[
Q_R(N\le n)\le
\min\!\left(1,C\mathcal B_R n/\lambda_R,Cn^2/\lambda_R\right).
\]
NSM4、NSM7 直接给 \(V_R\asymp R^3\lambda_R\)、\(\mathcal B_R\ge1\)、\(\lambda_R\le CR^2\)，以及全部实 \(R\to\infty\) 时 \(\lambda_R,\ell_R\to\infty\)。这里没有假定临界纯幂或把有限自由盒自身的 \(\lambda_{R,H}\) 代入无限平移不变红外估计。作者所列常数依赖范围合乎这些闭合输入。

对角 marks 的确切概率是
\[
d_R=\frac{\sum_a w_R(a)^2}{V_R}.
\]
因 \(G_c(0)=1\)，该式无需额外相关因子；标准格点 Gaussian 求和为 \(O(R^3)\)，以 \(V_R\ge cR^3\lambda_R\) 除之，得 \(d_R\le C/\lambda_R\)。这是原 law 中的对角概率支付，后面没有丢掉它。

NCP2 的事件恰为旧 NSM27：
\[
\mathcal A_R=\{S\subset Q_{M_0R},\ \sum_{x\in S}w_R(x)>b_0\ell_R\},
\qquad Q_R(\mathcal A_R)=\alpha_R\ge\eta_0.
\]
由于 \(w_R\le1\)，事件上严格 \(N>b_0\ell_R\)；由于盒由实半径的格点定义，\(N\le(2\lfloor M_0R\rfloor+1)^3\le C_{M_0}R^3\) 对全部充分大实 \(R\) 成立。没有重新选择 localization 事件或改变三个既有固定参数。

原能量仍含随机 \(N^{-2}\) 和全部有序点对。其 on-site 部分精确为 \(R^3/(\lambda_RN)\)，固定尺度总能量至多 \(R^3/\lambda_R\)。NCP 研究的目标始终是原未条件化的受限期望 \(E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]\)。**NCP1–3 PASS（采用旧输入，未新增原律构造或临界尺度定理）。**

## 3. 有限奇图分量因子化与条件 marks：NCP4–5

### 3.1 cosh 消去和准确源分母

在有限自由图上把整数 current 按奇偶求和。记
\[
Z_H^A=\sum_{\partial\eta=A}t^\eta,\qquad
Z_H^\varnothing=Z_H^{\rm ev}.
\]
每条边的偶数和为 \(\cosh K_e\)、奇数和为 \(\sinh K_e\)，所以每个源扇区有共同的 \(\prod_e\cosh K_e\)，余下权是 \(t^\eta\)。自旋相关为 \(G_H(a,b)=Z_H^{a\triangle b}/Z_H^{\rm ev}\)。将原端点概率乘条件奇图概率，得到
\[
\frac{w_aw_bG_H(a,b)}{V_H}
 \frac{t^\eta}{Z_H^{a\triangle b}}
=
\frac{w_aw_b t^\eta}{V_HZ_H^{\rm ev}} .
\]
对零权扇区可从未归一化和理解，不需要定义除以零的条件 law。后续实际全 Gaussian／正格点耦合没有这个退化问题。

固定完整 \(\omega=(S,\xi)\) 时，crossing 奇边全部缺席，权为一；内部权是 \(t^\xi\)，外部两源已不在外域，故外部奇图必须无源，总和恰为 \(Z_{H\setminus S}^{\rm ev}\)。没有第二份 vacuum 或第二个外部因子，也不额外乘 crossing \(\cosh\) 或 \(\operatorname{sech}\)。这给出 NCP4 的准确式
\[
Q_H(a,b,\omega)=
\frac{w_aw_b t^\xi Z_{H\setminus S}^{\rm ev}}
     {V_H Z_H^{\rm ev}}\,
1_{\{a,b\in S,\ a\triangle b=\partial\xi\}}.
\]
这与直接读到的 NL marked-component factorization 和 NT(2) 一致；其前件为任意有限非负耦合，不需要 NT 后半的条件纯幂热窗口。

### 3.2 条件分布的两个 sector

若 \(\partial\xi=\{r,s\}\)，合法有序 marks 只有 \((r,s),(s,r)\)。它们的源积都为 \(w_R(r)w_R(s)\)，外部因子相同，故条件概率各为 \(1/2\)，不随两端源值不同而偏向一个次序。

若 \(\partial\xi=\varnothing\)，合法 marks 必须重合，但任何 \(x\in S\) 都可作物理标记。其条件概率是
\[
p_\omega(x,x)=\frac{w_R(x)^2}{\sum_{z\in S}w_R(z)^2}.
\]
所有非对角提案在此 sector 的原概率为零。若 \(S\) 为 singleton，分母正且条件概率为一。这完整恢复 NCP5 的两支和其余零值，不能把两支混成均匀端点法。

### 3.3 无限法的条件化没有使用无限 partition function

固定实 \(R\) 和有限记录 \(\omega\)。对所有含 \(S\) 的充分大自由外图，有限公式直接给
\[
Q_{R,H}(a,b,\omega)=p_\omega(a,b)\,\overline Q_{R,H}(\omega)
\]
且右侧 \(p_\omega\) 不随外图变化。其原因是 \(w_R\) 在固定 \(S\) 内没有改变，所有合法 marks 共享同一个外部因子。

已闭合的固定源／可和源 complete-record TV passage 使等号的两侧概率分别收敛。故对每个固定记录有同一等式的无限版本；在 \(\overline Q_R(\omega)>0\) 处相除即得 NCP5。有限格点集及其有限奇边记录组成可数空间，总质量由已付有限性合同为一；零概率记录不作条件化。这比只说“有限条件法取极限”更明确，也不要求存在无限 \(Z^{\rm ev}\) 的比值。

这里继承的是 NSR §6 明确陈述且本审者旧 NMT 审查已实际读过的完整记录推送合同。当前再次读到该段，并未把其 FE/ID 全部祖先重新算成新全文审查。**NCP4–5 PASS。**

## 4. 辅助点对、原能量和准确密度：NCP6–9

辅助 law \(\mathsf U_R\) 保留 \(\overline Q_R(d\omega)\)，条件于记录独立均匀抽 \(u,v\in S\)。故
\[
\mathsf U_R(u,v\mid\omega)=N^{-2}
\]
对全部 \(N^2\) 个有序提案成立，包括 \(u=v\)。它既不先以 \(N^2\) 抽分量，也不以 \(N^{-2}\) 重抽分量。对纯记录函数 \(H(\omega)\)，对 \(u,v\) 求和就是 \(H(\omega)\)。

对原短程核做同一条件求和：
\[
E_{\mathsf U_R}
 [1_{\{|u-v|_\infty<R\}}G_c(u-v)\mid\omega]
=
\frac1{N^2}\sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y).
\]
乘原 \(\mathbf1_{\mathcal A_R}R^3/\lambda_R\) 并积分即 NCP7。对角提案质量 \(1/N\) 正好给原 on-site 项，没有假定 marks、质量或能量独立。**NCP6–7 PASS。**

在同一个扩展空间 \((u,v,\omega)\) 上，每个原合法 marks 都有正辅助概率，因此 \(Q_R\ll\mathsf U_R\)，且导数就是 \(N^2p_\omega(u,v)\)。代 NCP5 得
\[
\frac{dQ_R}{d\mathsf U_R}
=
\frac{N^2}{2}\,1_{\{|\partial\xi|=2,\ \{u,v\}=\partial\xi\}}
+
\frac{N^2w_R(u)^2}{W_2(S)}
 \,1_{\{\partial\xi=\varnothing,\ u=v\}} .
\]
其余提案导数为零。第一项没有再乘或除一个源归一化；第二项不等于处处统一的 \(N\)。**NCP8 PASS。**

对于概率测度，作者使用 \(\operatorname{TV}(P,Q)=\sup_E|P(E)-Q(E)|\)。因此共同 \(\omega\) 边际下
\[
1-\operatorname{TV}(Q_R,\mathsf U_R)
=
E_{\overline Q_R}\sum_{u,v}\min(p_\omega(u,v),N^{-2}).
\]
此为重叠质量公式，已含通常绝对差表达式中的 \(1/2\)，不能再除一次。

非对角 sector 有 \(N\ge2\)，两个合法值各为 \(1/2\ge N^{-2}\)，重叠精确是 \(2/N^2\)。偶 sector 只有 \(N\) 个对角合法值，逐项截在 \(N^{-2}\)，所以重叠至多 \(1/N\)；一般源值不匀时不能无条件写成等号。singleton 的两个法完全相同，重叠为一。**NCP9 PASS。**

## 5. 逆平方积分与全部实尺度 TV：NCP10–12

### 5.1 NCP10 的端点对数完整保留

为简写令 \(\lambda=\lambda_R\)、\(B=\mathcal B_R\)、\(\ell=\lambda/B\)。因 \(N\ge1\)，逐样本
\[
N^{-2}=2\int_1^\infty 1_{\{N\le n\}}n^{-3}\,dn.
\]
Tonelli 给作者所写等式；在整数跳点取 \(\le\) 或 \(<\) 不改变 Lebesgue 积分。

若 \(1\le B\le\sqrt\lambda\)，则 \(1\le B\le\ell\)。分别在 \([1,B]\)、\([B,\ell]\)、\([\ell,\infty)\) 使用二次 CDF、一次 CDF、一，得到
\[
\frac{2C\log B}{\lambda}
+\frac{2CB}{\lambda}\left(\frac1B-\frac1\ell\right)
+\ell^{-2}
\le
\frac{2C\log B+2C+1}{\lambda}.
\]
最后一步用 \(B^2\le\lambda\)。各区间的端点次序正确，\(B=1\) 或 \(B=\sqrt\lambda\) 时空区间自然给零。

若 \(B>\sqrt\lambda\)，在 \([1,\sqrt\lambda]\) 用二次 CDF，之后用一，给
\[
(C\log\lambda+1)/\lambda.
\]
用一个固定较大常数统一两支，正是
\[
E_{Q_R}N^{-2}\le
\frac{C[1+\log\min(B,\sqrt\lambda)]}{\lambda}.
\]
这是一项对数有费用的严格二阶端点支付，来自原 CDF 和 \(N\ge1\) 的有限下截；没有把 NSM 的严格 \(\alpha<2\) 无穷层积分无费用延伸到 \(\alpha=2\)。**NCP10 PASS。**

### 5.2 全 law 的分离

NCP9 的非对角重叠至多 \(2E N^{-2}\)。偶 sector 只用 \(h\le1\)，它在原 law 中的总概率就是 \(d_R\)。于是
\[
1-\operatorname{TV}(Q_R,\mathsf U_R)
\le2E_{Q_R}N^{-2}+d_R.
\]
代 NCP10 和 \(d_R\le C/\lambda_R\) 得 NCP11。由于对数不超过 \(\tfrac12\log\lambda_R\)，而 \(\lambda_R\to\infty\) 是全部实尺度的已付极限，误差趋零不需纯幂、不需 \(\mathcal B_R\) 有界，也不需 dyadic 子列。

该 TV 是保留完整奇边记录的联合 law 差异。一般推前只能减小 TV，故不能由此推出忘记 \(\xi\) 后的 TV 也趋一；作者明确没有作这一推断。**NCP11 PASS。**

### 5.3 同一 \(\mathcal A_R\) 上的精确重叠

\(\mathcal A_R\) 只依赖分量，因此两 law 的事件质量严格同为 \(\alpha_R\)。事件上的诊断条件法不会给密度增添两个不同的归一化因子，也没有把目标 \(E_Q[1_A D]\) 改成条件期望。

在该事件上 \(w_R(x)\ge m_0=e^{-3M_0^2/2}\)。于是偶 sector 的每个合法条件质量至少为 \(m_0^2/N\)。由 \(N>b_0\ell_R\to\infty\)，对全部充分大实 \(R\) 可保证 \(N\ge m_0^{-2}\)，故所有这些值都至少为 \(N^{-2}\)。偶 sector 重叠于是恰为 \(1/N\)，不是仅有上界。

将两支重叠按原 law 积分，得到 NCP12 的准确等式。其上界可以直接写为
\[
\begin{split}
1-\operatorname{TV}(Q_R^A,\mathsf U_R^A)
&\le \frac{2}{b_0^2\ell_R^2}
 +\frac{d_R}{\eta_0b_0\ell_R}\\
&\le C\{\ell_R^{-2}+(\lambda_R\ell_R)^{-1}\}
\le C'\ell_R^{-2}.
\end{split}
\]
最后用 \(B\ge1\)，即 \(\ell_R\le\lambda_R\)。对角以真实 \(d_R\) 付款，没有被忽略；未归一化的两个事件限制测度质量同为 \(\alpha_R\)，其 TV 正好是上述条件 TV 乘 \(\alpha_R\)。**NCP12 PASS。**

## 6. 合法提案的拒绝偏置：NCP13

全正 Gaussian 使每个合法提案都有正原概率。只在合法集合 \(\mathcal L\) 上取 NCP8 导数的倒数，得到
\[
\frac{d(1_{\mathcal L}\mathsf U_R)}{dQ_R}
=
\frac2{N^2}1_{\{a\ne b\}}
+\frac{W_2(S)}{N^2w_R(a)^2}1_{\{a=b\}}.
\]
它是受限未归一化测度的密度，未假定其总质量为一。在 \(\mathcal O=\{|\partial\xi|=2\}\) 上，归一化后相对于 \(Q_R(\cdot\mid\mathcal O)\) 的导数为
\[
\frac{N^{-2}}{E_{Q_R}[N^{-2}\mid\mathcal O]}.
\]
系数二在分子和归一化中准确相消。若再限制同一个 \(\mathcal A_R\)，同样在正的条件分母下成立；NCP17 下述正概率路径保证 \(\mathcal O\cap\mathcal A_R\) 在全部充分大尺度非空且有正原概率。

偶 sector 的因子另含 \(w_R(a)^{-2}W_2(S)\)，故作者正确拒绝把整个拒绝法简写成处处相同的逆平方偏置。合法化并没有恢复原分量边际；它把原随机分母搬进接受概率和最终抽样密度。这不支付原能量期望。**NCP13 PASS。**


## 7. 原事件内的真实诱导路径支持：NCP14–17

### 7.1 有限外域 even partition 比

令 \(I(S)\) 为原格点中所有至少有一个端点在 \(S\) 的边。取含这些边和端点的有限自由图 \(H\)。将 \(H\) 上无源奇图分为 \(\eta_I\subset I(S)\) 与完全位于 \(H\setminus S\) 的部分。

固定 \(\eta_I\) 后，若 \(S\) 内某顶点奇度非零，该项不可行；否则它在外域的边界为某有限 \(B\subset H\setminus S\)。剩余外域奇图的总权除以 \(Z_{H\setminus S}^{\rm ev}\) 为
\[
\frac{Z_{H\setminus S}^{B}}{Z_{H\setminus S}^{\rm ev}}
=\left\langle\prod_{x\in B}\sigma_x\right\rangle_{H\setminus S}.
\]
铁磁零场自旋乘积相关非负，且绝对值不超过一。把内部可行性约束放宽、每个该相关上界为一，得到
\[
\frac{Z_H^{\rm ev}}{Z_{H\setminus S}^{\rm ev}}
\le\sum_{\eta_I\subset I(S)}t^{|\eta_I|}
=(1+t)^{|I(S)|}.
\]
空外域和空边界同样包括。此论证作用于有限自旋 partition sums；它没有使用 sourced 奇图的 FKG 或任何未证单调耦合。**NCP14 PASS。**

### 7.2 固定有限诱导路径的原正概率

若格点诱导图 \(S\) 恰为一个含 \(n\ge2\) 个点的简单路径，要让奇边分量完整覆盖 \(S\)，每条路径边都必须在 \(\xi\) 中。故 \(\xi\) 唯一等于路径边集，边界恰为两端点。只有两个端点次序可以产生这个分量；任何对角 marks 都不可能产生它。

该路径有 \(n-1\) 条内部边。原三维格点每点度数为六，incident edge 的总数是
\[
|I(S)|=6n-(n-1)=5n+1;
\]
减去一次内部边，是因为六度总和把每条内部边算了两次，而 incident 集只算一次。NCP4 对两个有序端点相加，再用 NCP14 的比值下界，给
\[
Q_{R,H}(S\text{ 为该集})
\ge
\frac{2w_R(a_S)w_R(b_S)t^{n-1}}
     {V_{R,H}(1+t)^{5n+1}}.
\]
系数二准确来自两个次序，不是独立 vacuum 或第二条路径。

有限外图用原 \(w_R\mathbf1_H\)。自由域相关和非负源逐项比较给 \(V_{R,H}\le V_R\)，故把分母换成 \(V_R\) 得到一个统一于这些外图的正下界。这里不需对有限盒施加无限红外公式。

现在先固定实 \(R\) 和这个有限 \(S\)。完整记录 TV 使固定分量事件概率收敛；由于诱导路径的奇边和合法 marks 只有上述有限个记录，这一推送尤其直接。统一于外图的下界保留下来，得到 NCP15 的原无限 \(Q_R\) 正概率。没有定义无限 partition 比，也没有只用局部 cylinder 收敛来传递“完整分量恰为 \(S\)”事件。**NCP15 PASS。**

### 7.3 三维诱导路径的完整几何计数

平面构造中，\(k\) 条已填行各有 \(2k+1\) 个点；相邻已填行相距二，额外的 \(k-1\) 个点只在交替转弯端连接它们。因此平面顶点数为
\[
k(2k+1)+(k-1)=2k^2+2k-1.
\]
逐类核查最近邻关系：同一已填行只连相邻 \(x\)；不同已填行相距二；每个中间行只含一个转弯点，它只与上下两行同一端坐标相连。不存在横向或斜向额外最近邻 chord。

在 \(k\) 个相距二的已填平面复制该平面路径，按层交替反转遍历方向，使前层终点和后层起点有相同平面坐标。每个中间平面只放这一个竖直连接点。不同已填平面之间没有直接最近邻边；中间平面的连接点只连接上下两层的这两个端点。该点所在平面没有其它点可形成横向 chord。

故总诱导图确实是一条路径，总点数为
\[
k(2k^2+2k-1)+(k-1)=2k^3+2k^2-1.
\]
其全部坐标在 \([0,2k]\) 中。这个构造选择了原格点的一个顶点集；原物理模型仍保留所有格点边。以后仅在“该集是实际完整奇分量”的事件上要求 crossing 奇边缺席，并未把物理图换成一棵树。**NCP16 PASS。**

### 7.4 路径确实位于原 \(\mathcal A_R\)

对每个充分大实 \(R\)，\(k_R=\lfloor M_0R/8\rfloor\ge2\)，且
\(2k_R\le M_0R/4\)。因此路径位于原 \(Q_{M_0R}\)，每个点满足
\[
w_R(x)\ge
\exp[-3(M_0R/4)^2/(2R^2)]
=e^{-3M_0^2/32}.
\]
同时 \(n_R^\star\asymp_{M_0}R^3\)，故其原源质量至少 \(c_{M_0}R^3\)。已付 \(\ell_R\le\lambda_R\le CR^2\) 保证它对全部充分大实 \(R\) 严格超过 \(b_0\ell_R\)。这里用的是原 \(M_0,b_0\)，不是为这条路径另选的事件常数。

又因 \(V_R\le CR^3\lambda_R\le CR^5\)、两端源权有上述固定正下界，固定 \(t=\tanh\beta_c\in(0,1)\) 的路径权满足
\[
t^{n_R^\star-1}(1+t)^{-(5n_R^\star+1)}
\ge c e^{-CR^3}.
\]
代 NCP15 得 \(Q_R(S=S_R^\star)\ge cR^{-5}e^{-CR^3}>0\)。其两个 marks 不同，所以该事件确实包含于 \(\mathcal A_R\cap\mathcal O\)。

\(S_R^\star\) 随 \(R\) 增长不妨碍前节 passage：对每个实 \(R\)，先固定其有限 \(S_R^\star\)，再取自由外图极限。无需一个对全部增长 \(R\) 一致的外图阈值。下界极小但严格为正；它支付支持与本质上确界，不支付尺度无关的坏事件概率或能量均值下界。**NCP17 PASS。**

## 8. 忘记 \(\xi\) 后的 AC、密度费用与单根版本：NCP18–19

### 8.1 忘记奇边仍不能给反方向绝对连续性

在 \(S=S_R^\star\) 的正概率事件上，诱导路径使 \(\xi\) 唯一，原 marks 只能是两端。故在保留 \((u,v,S)\) 的空间上，
\[
Q_R^{S}(S=S_R^\star,\ u=v)=0,
\]
而
\[
\mathsf U_R^{S}(S=S_R^\star,\ u=v)
=Q_R(S=S_R^\star)/n_R^\star>0.
\]
因此 \(\mathsf U_R^{S}\not\ll Q_R^{S}\)。该事件本就在原 \(\mathcal A_R\)，所以对两 law 同时限制或条件化于 \(\mathcal A_R\) 仍得到同一非绝对连续性。

这不是从完整记录 TV 极限经推前推出的；作者另给了在推前空间仍可区分的真实支持事件。由于该事件的概率下界随尺度极小，不能由此宣称推前 TV 也趋于一。作者保留这个边界。

### 8.2 反方向的最优一致密度阶

保留 \(S\) 时，条件于 \(S\) 的物理 pair 概率记为 \(p_R(u,v\mid S)\)。辅助法仍均匀，所以
\[
\frac{dQ_R^{S}}{d\mathsf U_R^{S}}=N^2p_R(u,v\mid S)\le N^2.
\]
保留完整 \(\xi\) 时 NCP8 也有同样上界。两法的事件质量相同，故在 \(\mathcal A_R\) 上规范化后密度仍是同一个函数。事件上的 \(N\le C_{M_0}R^3\) 给两个本质上确界均至多 \(CR^6\)。

在上述真实正概率路径上，两个合法方向的条件质量恰为 \(1/2\)，且对应的辅助概率为正。因此两个本质上确界都至少
\[
(n_R^\star)^2/2\ge cR^6.
\]
这个下界既覆盖完整记录也覆盖遗忘 \(\xi\) 的记录，证明 NCP18 的两项 \(\asymp R^6\)。它表示密度上界的最优阶，未声称常数的精确最佳值或典型记录上的 \(R^6\) 放大。

方向也要保留：\(Q\ll U\) 及其 \(R^6\) 费用给的是物理 law 相对于辅助法的上比较；它本身不是将辅助核期望上界成物理核期望的免费工具。另一个方向已经因支持事件而失败。NCP 没有用方向颠倒的 RN 比支付原能量。**NCP18 PASS。**

### 8.3 单根密度的准确非零支撑

只保留一个根时，完整条件密度应写全为
\[
\frac{dQ_R^{(1)}}{d\mathsf U_R^{(1)}}(u,\omega)=
\frac N2\,1_{\{|\partial\xi|=2,\ u\in\partial\xi\}}
+
\frac{Nw_R(u)^2}{W_2(S)}
 \,1_{\{\partial\xi=\varnothing,\ u\in S\}}.
\]
非对角 sector 其余 \(u\) 的值为零。主稿 NCP19 前的“密度为 \(N/2\)”按 NCP5 及此处已命名 law 的非零支撑理解，不能解读成所有内部提案也有该值；完整公式由其已有定义直接确定，不需要改动候选证明。

该导数至多 \(N\)，原事件上故至多 \(CR^3\)。路径端点处导数为 \(n_R^\star/2\ge cR^3\)，且辅助概率严格为正，所以该阶最优。忘记 \(\xi\) 后，条件物理根概率至多一给同一上界；路径仍强制端点给同一下界。

保留 \(\xi\) 时，非对角条件重叠恰为 \(2/N\)；偶 sector 重叠至多一。因此
\[
1-\operatorname{TV}((Q_R^{(1)})^A,(\mathsf U_R^{(1)})^A)
\le\frac2{b_0\ell_R}+\frac{d_R}{\eta_0}
\le C/\ell_R.
\]
仍用 \(\ell_R\le\lambda_R\)；没有忘记对角概率或将此 TV 界断言到未保留 \(\xi\) 的 law。

### 8.4 固定 \(R\) 无事件限制的无穷本质上确界

完整 Gaussian 在每个格点均严格正。对任意有限远的两个点，保留一条原正耦合格点路径后，其二点相关至少有一个严格正有限路径下界，故实际 \(G_c(a-b)>0\)。所以每一对不同物理 marks 都有正原概率。

原完整分量必包含两端的奇边连接，因而
\(N\ge1+|a-b|_\infty\)。在非对角 sector 上 \(dQ_R/d\mathsf U_R=N^2/2\)，任意大的端点分离都在正原概率、也即正辅助支撑上发生。固定实 \(R\) 时该导数的本质上确界因此就是无穷，不需变换物理图或等待 \(R\to\infty\)。这是主稿 NCP19 后的未编号断言，其范围正确。**NCP19 及这些单根／固定尺度断言 PASS。**

## 9. 原物理根、buffer 与分量统计：NCP20–21

本人实际读到的 MB3 使用历史生成端点的原根边际 \(w_R(a)F_R(a)/V_R\)。MB 的对角历史为空，而 NCP 的 native 分量保留 marked singleton；因此本票不把 MB 的历史访问集等同于 \(S\)。

旧 NSR9 对 augmented 分量给 \(P(z\in C)=F_R(z)^2/V_R\)。同一原实验可耦合 \(S\subset C\)，故当前只采用正确方向
\[
Q_R(z\in S)\le F_R(z)^2/V_R;
\]
没有把 augmented 的等式写成 native 等式。对物理根 \(a\)，原 pair 边际直接给 \(Q_R(a=z)=w_R(z)F_R(z)/V_R\)，包括对角。

令 \(B_r\) 为整数 \(\ell^1\) 球，\(T_r=B_r\setminus B_{r-1}\)。若 \(x\in S+B_r\)，则 \(S\) 命中 \(x+B_r\)。物理根若在严格内球 \(x+B_{r-1}\)，由根边际计费；否则 \(S\) 内从根到命中点的最近邻路径必碰 \(x+T_r\)，根已在球面时根本身就是见证。由此得到逐记录包含
\[
1_{\{x\in S+B_r\}}
\le 1_{\{a\in x+B_{r-1}\}}
 +\sum_{z\in x+T_r}1_{\{z\in S\}}.
\]
\(r=0\) 时第一项为空，第二项就是单点命中；对角 singleton 也被该包含覆盖。取原 \(Q_R\) 期望并与一取最小，正是 NCP20。该证明不需要 marks 与几何独立。

这项组合准确归属于 MB6 的几何机制及 NSR 的原占据界；没有把 MB 其余 full-loss／FK-response 定理搬到 NCP 的另一个随机集合。**NCP20 PASS（注明旧机制的直接组合）。**

NCP6 的条件均匀概率总和为一，所以对每个非负或可积的分量可测 \(H\) 有
\[
E_{\mathsf U_R}H(S,\xi)=E_{Q_R}H(S,\xi).
\]
非负时可直接用 Tonelli；有符号时须可积，主稿已写明。质量、原事件、buffer、容量函数及 \(D_R\) 都在此范围。因而两种 law 甚至可在所有分量统计上完全相同，同时完整 marked 联合法 TV 趋于一。**NCP21 PASS。**

主稿正确把这个结论限制为“不能据这些几何统计识别 marks 条件法”。它不排除某个特定非负核的更细积分比较。原短程核仍通过 NCP7 精确出现在合法辅助法下；是否能针对该核支付 \(E_Q[1_A D]\) 的尺度无关上界，依然是未解决问题。


## 10. 本审者的来源阅读与字节范围

下表是**本审者本人**的记录，不复制作者 freeze 中“十一件已全文读”的人数／范围。主稿与 freeze 已按 §1 实际完整读过；13 个直接来源及 9 个附加保护件的全部身份字段已逐项与作者 freeze 核对，连同主稿共 23 个不同文件、0 mismatch。该行政核验不计作正文阅读。

| 来源及完整 bytes / LF | exact Git blob | 本审者实际读深、采用范围 |
|---|---|---|
| NSM 主稿，23,855 / 398 | aecdbcb60a4e69e9aaf3e136673261de6bc8b415 | 本人作为旧指定审者曾实际全文读并重建 NSM1–28；本次连续回读 1–197、330–376。直接核原 law、NSM4/7/14 尾与尺度、NSM27 同一事件及 OPEN 范围。不是本次重新全文读 398。 |
| NSM author-freeze，28,623 / 496 | 923fa9c7bea4e0f51b7603e3f8855ac7fbe0335e | 旧 NSM 审查实际全文读；本次仅核绑定身份，不扩张祖先阅读。 |
| NSM 最终审票，35,007 / 503 | 8d6d01699e6fe21761544fef973061502f22e113 | 本人所写并实际全文自读的旧完整票；本次只导航其来源账，保留一张旧票身份，不计为 NCP 第二票。 |
| NSM 实际作者接收，13,059 / 105 | 318cbe7d873d2f9cde6d2368635b2087c4574d86 | **本次首次实际全文读全部 105 LF**。此前在 CGE 形成中只有已交付身份和行政 guard；这个新增阅读不回填 CGE 的已冻结来源账。亲见作者对全部 NSM 证明、输入、实际 law 与限制的逐项接受。 |
| MB 主稿，17,342 / 408 | 6ebf543af7c58663a87b643431afdc22c71e4cc8 | 本次实际连续读 1–170；直接核 MB2–8 原历史法、物理根、对角空历史、连通球面几何。后半完整 loss/response 并非 NCP20 前提，本人不声称新全文读 408。 |
| MB 完整审票，10,835 / 194 | 8c72a1bf9de7e19bb4fdd47cc5cd428957c81b54 | 本次实际全文读 194 LF。亲见 peer /root/Lacia 对 MB1–20 的完整 PASS 与其独立性／旧 PB/BH/LM 角色说明；此票不转成 NCP 票或本人的祖先全文阅读。 |
| MB formation／接收，14,260 / 225 | ab17ec6a05f1116cfbfe78b9663001639e4d8967 | 本次实际读 185–225，完整涵盖实际作者接收段。前 184 LF 形成正文没有因此成为本人的全文阅读；当前 main 的历史 pending 行按这条真实接收链解释。 |
| NL 主稿，11,791 / 254 | 5a655cef5f95786339d43bf84fb954cc78f46f44 | 本次实际连续读 1–165，涵盖完整有限 marked-component factorization。其旧 NMT 来源身份保持；本票不额外声称本次读完 254、完整 NL 审票或所有祖先。NCP4 已直接重建。 |
| NT 主稿，19,043 / 291 | 061dd86b6e29d1aa0fbcb857847657b730da735a | 本次实际连续读 1–180，直接核 NT(2) 精确完整记录密度、源分母、crossing 权及固定源顺序。后半条件热窗口与场 law 不被用作 NCP 前提；不声称本次全文读 291。 |
| NSR 主稿，40,742 / 499 | 9c8cc1e49bb6b2d27d25e730c8225e567921865b | 旧 NMT 审查已实际全文读 499，并读过其完整审票 420 与 scope／实际接收 100；本次又连续读 61–180、425–442，直接核原 \(S\subset C\)、NSR9、完整记录推前与限序。没有重新全文读全部祖先。 |
| SE 主稿，22,229 / 307 | 14084a4d111471ea6214b54fd8a2af88fd424c72 | 本次实际读 45–59、220–240，仅核旧 PC 归属、clump-plus-path／偶度分支的原奇图可容许性与“非概率量化”的边界。它不用于 NCP 诱导路径概率证明；没有新读其完整审票／接收。 |
| NH 导航缓存，23,020 / 368 | 14c8c1de19be2fc99ac6df42020191bc570aaf17 | 本审者只核该缓存身份，未打开其正文。作者的 1–130 阅读属于作者自己；本票不采用 root-current IIC 的另一个旧核未来 law。 |
| ML 导航缓存，23,870 / 457 | ebc87fe90cb5138ab45c9da8ae18ecc71472cfb9 | 本审者只核该缓存身份，未打开其正文。作者的 1–130 阅读不归入本人；不采用 surplus-selected 双 current law。 |

所有表内对象的精确 SHA256、路径和字节已绑定于本票 §1 的作者 freeze，且由本审者实际逐字段复核。MB 三件位于 batch27-peer-source-ec5fbe/，固定 ref ec5fbe1dff6a21604f1692ddc777d31847ff8c7b；NL/NT 位于 ne7-source-33001/，实际来源固定 ref 19160e9dede421565ba20ad4490b228bbfda5ea0。NSR 位于 native-short-source-93a401/，固定 ref 93a401730c0d8262bf7eeeee05d8dd5cc145657a；SE 位于 nsm-source-daffe5c/，固定 ref daffe5c864d86f952614a616d006c610fd778533。没有因本地目录名、当前最新 main 或一次 GET 而改写旧来源 pin。

NSR 现 canonical 数学正文与旧审票／scope 的采用关系，按本人旧 NMT/NSM 实际阅读记录保留。旧审票直接绑定的旧数学 blob 666c9631245d3bfe7e665104914cd39eb83f324c 曾 GET 404；本次没有重新取得或反向恢复它，也没有把现 blob 的行政哈希伪称成该旧 blob。NCP 实际使用的原 law／有限性／尺度已在 NSM 的完整审查和真实接收中闭合，本票只按这一明确范围采用。

NCP freeze 所列两次 work-tree 导航、14 个 unit 的旧 intake、其它八九件保护记录与 NH/ML 的未读部分，不是本审者新数学输入。作者确有记录其只读查重与个人完整读深；本票确认这种划分没有把未读材料抬成已用前提。无全库穷尽、全局首创或 source-title 即 theorem 的断言。

## 11. 场论与方法障碍的准确范围

本票确认三个层次分别成立：

1. NCP7／21 精确保持纯分量统计和原随机 \(N^{-2}\) 能量，说明辅助均匀抽点本身合法。
2. NCP8–13 计算的是带 \(\xi\) 的联合 law 区别和合法拒绝的真实密度。它们阻止直接给辅助点对套用物理 marks 先验。
3. NCP15–19 用原事件内的真实正概率诱导路径判定推前后的非绝对连续性，以及相反方向的本质上确界费用。它们不提供典型概率或原短程核均值的发散下界。

原一阶预算仍只有已闭合 NSM 的
\[
E_{Q_R}[1_{\mathcal A_R}D_R]\le C\mathcal H_R,\qquad
\mathcal H_R=
\min\!\left(
\frac{R^3\mathcal B_R^{1/3}}{\lambda_R^{4/3}},
\frac{R^3\mathcal B_R}{\lambda_R^{3/2}}
\right)\longrightarrow\infty .
\]
这个确定性费用的发散不等于真实期望发散。本稿没有降低它，更没有将它改称尺度无关的 NE7 常数。原第四振幅 \(B_R^{(4)}=2\delta_R\) 的固定正下界仍未支付。

全文也没有假定 CFT、临界纯幂或 positive amplitude，没有把 Gaussian 探针替代原全部实 Schwartz 联合要求，没有声称得到固定 \(c,\Delta\)、全部正实 mesh 的无子列唯一非 Gaussian 场、OS／cluster 或完整 Möbius/SCT 结论。原三维临界共形全标度联合目标仍 OPEN。与其它 native／augmented／selected SQ／CGE 原 Gram 法的区别均保留。

## 12. 逐号完整判定、形成和交付

| 项 | 完整判定 | 本票对应重建 |
|---|---|---|
| NCP1 | PASS（采用旧尺度） | §2：全源、原临界自由态、精确 \(\lambda,\mathcal B,\ell,V\)。 |
| NCP2 | PASS（采用同一事件） | §2、§4：原随机逆平方、ordered／on-site、固定参数及原受限期望。 |
| NCP3 | PASS（采用旧尾） | §2：NSM14 CDF、全实尺度及对角真实概率。 |
| NCP4 | PASS | §3.1：cosh 消去、完整 crossing 缺席、唯一外部 even 因子与源分母。 |
| NCP5 | PASS | §§3.2–3.3：两种精确条件 marks、零值、singleton、固定记录 passage。 |
| NCP6 | PASS | §4：分量边际不变的独立均匀有序点对。 |
| NCP7 | PASS | §4：同 \(S\)、同 \(N^{-2}\)、同 \(\mathcal A_R\) 的准确能量恒等式。 |
| NCP8 | PASS | §4：正确方向的 AC、一次条件密度及全部非法提案零值。 |
| NCP9 | PASS | §4：TV convention、两 sector 重叠及对角退化。 |
| NCP10 | PASS | §5.1：原 CDF 的严格二阶积分、两种尺度次序、端点对数。 |
| NCP11 | PASS | §5.2：全 law 的 diagonal payment 与全部实尺度 TV 极限；无推前扩张。 |
| NCP12 | PASS | §5.3：原事件上的精确重叠和 \(C\ell_R^{-2}\)；规范化仅作诊断。 |
| NCP13 | PASS | §6：合法拒绝的未归一化密度、非对角逆平方偏置及偶 sector 差异。 |
| NCP14 | PASS | §7.1：有限 incident-edge 求和、外域相关的 \([0,1]\) 上界。 |
| NCP15 | PASS | §7.2：原耦合下真实诱导路径权、\(5n+1\)、两个次序及固定尺度 passage。 |
| NCP16 | PASS | §7.3：平面与层间无 chord，精确 \(2k^3+2k^2-1\)。 |
| NCP17 | PASS | §7.4：全部实 \(R\) 的原事件包含及 \(cR^{-5}e^{-CR^3}>0\)。 |
| NCP18 | PASS | §§8.1–8.2：遗忘 \(\xi\) 后仍非 AC；两种记录的最优 \(R^6\) 密度阶。 |
| NCP19 | PASS | §§8.3–8.4：合法根支撑、最优 \(R^3\)、单根 TV 与固定 \(R\) 无事件的无穷密度。 |
| NCP20 | PASS（注明旧机制） | §9：正确 native 单点不等式、原根边际、整数球面与 singleton。 |
| NCP21 | PASS | §9：全部非负／可积分量函数同 law 积分，未把几何等同 marks 密度。 |

上述判定同时覆盖所有未编号论证、作者角色、直接来源的实际阅读范围、all-real 次序、条件法与原期望的区别、末尾 OPEN 声明及完整 author-freeze。没有只审局部公式或只核摘要。

**整稿 PASS；必改数学项 0，未解决审查 blocker 0，候选修补 0。** §8.3 对单根密度写出了由 NCP5 自动确定的合法根指标和零值，作为采用时的精确解释；它没有增加新的假设，也不要求改动候选或形成另一版。没有其它需通过未完成计算才能决定的数学项。

本次证明核查全部为手工解析推导；没有运行模拟、数值矩、图枚举、CAS 或形式证明程序。Python 只通过 uv run --no-project python 处理文本身份和 JSON。只写本新的完整审票；作者两件冻结对象、所有旧来源／保护文件、本人 CGE 两件冻结对象、canonical、peer unit 和 remote 均未修改。没有读取 AGENTS2.md 或未冻结候选。

本票写定后，本审者将实际全文自读最终内容并核对作者主稿、freeze 和全部绑定字节，再向 root 及实际作者交付本票的精确 bytes／LF／CR／SHA256／Git blob。最终交付消息记录完成的回读范围与身份；本票不嵌入自指哈希，不把未来自读或作者接收预填为已发生。

root 的后续采用阅读不增加第二票。实际数学作者必须亲自全文读取最终交付的本票并另写真实作者接收，才闭合 NCP 的本轮 author–review–reception 链；此刻不替作者预签，也不把本票结论升级为 NE7 或原场论题的解决。



