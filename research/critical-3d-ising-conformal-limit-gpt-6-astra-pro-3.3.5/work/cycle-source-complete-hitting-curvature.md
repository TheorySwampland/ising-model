# CSH-author-v1：单环全部原 source 的任意场 singleton 与邻根命中曲率

主要作者：/root/advance_matrix_marks。Unit：Ising 3.3.5。日期：2026-10-12 UTC。

**状态：完整手工解析作者候选，0 张独审票、0 张采用票，待本稿自己的完整独立复审。** 本稿补全单环上的原 source 渠道，保留重复 source。它证明任意更新点的全部 singleton 命中曲率；当更新点邻接根时，进一步证明全部集合命中标记、原 full w 混合及原固定 B / fixed-D 完整有序 Gram 的曲率。它不证明 i≠r 且不邻接 r 时的一般集合命中，不证明一般 theta、一般图较小类、global domination D 或原 actual 平均。

## 1. 原接口与精确定理

图是至少三个顶点的有限简单单环，每条耦合 \(0<J_e<\infty\)，场 \(h\in\mathbb R^V\) 任意且各坐标有限。根 r、source x、更新点 i 和 singleton 标签 j 都在 V 中，允许其重合。原 source-plus-vacuum current 的 source 集合是 \((\{x\}\triangle\{r\},\varnothing)\)，但当 x=r 时，标记根仍保留在完整组件内。

规范化分区、原零场相关函数、完整组件权重和原渠道为
\[
Z_D(h)=2^{-|D|}\sum_{\sigma_D}e^{\sum_{e\subset D}J_e\sigma_e+\sum_{v\in D}h_v\sigma_v},
\quad G_{xr}=E_0\sigma_x\sigma_r,\quad Z_\varnothing=1,
\]
\[
Q_{xr}(C)=\frac{W_{xr}(C)Z_{V\setminus C}(0)^2}{G_{xr}Z_V(0)^2},
\quad
R_C=\frac{Z_{V\setminus C}(h)/Z_{V\setminus C}(0)}{Z_V(h)/Z_V(0)}.
\tag{CSH1}
\]
这里 \(W_{xr}(C)\) 对 C 内两份 current 的全部占据数求和，要求其 union 连通且覆盖 C 的所有顶点，两个标记端点都在 C 内。正耦合连通图上所有 \(G_{xr}>0\)，包括 \(G_{rr}=1\)。置 \(m_i=E_h\sigma_i\)、\(m_i^C=\widetilde E_{V\setminus C,h}\sigma_i\)。原曲率与其分子写成
\[
\mathcal G_{xr,i}^{\phi}
=E_{Q_{xr}}\!\left[R_C^2\phi(C)
 \{\mathbf1_{i\in C}-(m_i-m_i^C)^2\}\right],
\quad
N_{xr}^{\phi}(h)=\sum_CW_{xr}(C)\phi(C)Z_{V\setminus C}(h)^2,
\]
\[
U_{xr}^{\phi}=E_{Q_{xr}}R_C^2\phi(C)
=\frac{N_{xr}^{\phi}(h)}{G_{xr}Z_V(h)^2},
\qquad
\mathcal G_{xr,i}^{\phi}
=-\tfrac12(1-m_i^2)^2\frac{d^2U_{xr}^{\phi}}{dm_i^2}.
\tag{CSH2}
\]
删域均值在 C 上零延拓。Q 与标记在求导时固定；分母始终是原 full-model 分区。

**定理 A（任意 source、任意更新的 singleton）。** 对上述任意 r,x,i,j，
\[
\mathcal G_{xr,i}^{\mathbf1_{j\in C}}(h)>0.
\tag{CSH3}
\]
这包括 x=r、j=r、j=x、i 与强制标签重合等所有退化标签情形；不使用零长度弧来替代其证明。

**定理 B（邻根更新的任意命中集合）。** 再假定 i 邻接 r。对任何非空 \(P\subseteq V\)，
\[
\mathcal G_{xr,i}^{\mathbf1_{C\cap P\ne\varnothing}}(h)>0
\quad\text{对所有原 source }x.
\tag{CSH4}
\]
固定非负 coverage 标记，即常数与非空集合命中标记的有限非负组合，因线性而非负；非零这种表示给严格正。

原 full-source 权重不作任何修改：对于原 \(w\ge0\)、\(F=Gw\)、\(F_r>0\)，
\[
Q_r=\sum_x\frac{w_xG_{xr}}{F_r}Q_{xr}.
\tag{CSH5}
\]
定理 A、B 按这些原系数直接求和。重复 x=r 保留，未把 q 作为 source 权重，未重新选择 w 或 q。

## 2. 一条弧的规范化传递矩阵

先取有不同端点 a,b 的抽象路径 A，边数 \(\ell\ge1\)，内部顶点集 \(A^\circ\)。固定端点自旋 s,t，定义不含端点场的半配分矩阵
\[
M_A^{s,t}(h)=2^{-|A^\circ|}
\sum_{\sigma_{A^\circ}}
\exp\!\left(\sum_{e\in A}J_e\sigma_e+\sum_{v\in A^\circ}h_v\sigma_v\right),
\quad (\sigma_a,\sigma_b)=(s,t).
\tag{CSH6}
\]
按 \(+,-\) 排列行列。它是边矩阵 \(L(J)_{st}=e^{Jst}\) 与内部矩阵 \(D(h)=\tfrac12\operatorname{diag}(e^h,e^{-h})\) 的交替乘积。置
\[
e_f=\sinh^2J_f,\quad o_f=\sinh J_f\cosh J_f,
\quad E_A=\prod_{f\in A}e_f,\quad O_A=\prod_{f\in A}o_f,
\quad C_A=\prod_{f\in A}\cosh^2J_f=\frac{O_A^2}{E_A}.
\]
所有这些量严格正，且 \(O_A>E_A\)。由于 \(\det L(J)=2\sinh(2J)\)、\(\det D(h)=1/4\)，
\[
\det M_A=4O_A.
\]
令
\[
F_A(h)=\tfrac12\{M_A^{++}M_A^{--}+M_A^{+-}M_A^{-+}\}.
\]
则有精确恒等式
\[
M_A^{++}M_A^{--}=F_A+2O_A,\qquad
M_A^{+-}M_A^{-+}=F_A-2O_A.
\tag{CSH7}
\]
上述 2、4 因子来自规范化内部自旋求和，未把端点各自的 1/2 偷放进 M。

需要一个适用于任意 signed fields 的更强下界。定义
\[
V_A=2E_A+\sum_{f\in A}\prod_{g\in A\setminus\{f\}}e_g,
\quad
H_A(h)=\sum_{\substack{\varnothing\ne D\subseteq A^\circ\\D\text{ 是顶点区间}}}
\left(\prod_{\substack{f\in A\\\text{两端均不在 }D}}e_f\right)Z_D(h)^2.
\tag{CSH8}
\]
内部无顶点时 H=0。空边积为 1；通向 D 的两条切边不乘 cosh 或其他占据因子。下面证明
\[
F_A=H_A+V_A,\qquad
F_A(h)\ge F_A(0)=C_A+E_A=\frac{O_A^2}{E_A}+E_A.
\tag{CSH9}
\]

若 A 只有一条边，直接有 \(F_A=\cosh(2J)=2e+1=V_A\)。若 A 至少两条边，加入一条耦合 k>0 的新边连接 a,b，构成辅助简单环，端点场置零，内部场原样保留。它仅用于证明路径恒等式。写 \(e_k=\sinh^2k\)、\(o_k=\sinh k\cosh k\)、\(V_k=2e_k+1=\cosh(2k)\)。

辅助环上以 a,b 为原 source 端点，任何非全图组件的外部是 A 内的非空区间 D，其原权重为 \(o_k\prod_{f\subset A\setminus D}e_f\)。全图权重是 \(o_kV_A+O_AV_k\)，其完整 current 奇偶推导见下一节。因此原未标记分子为 \(o_k(H_A+V_A)+O_AV_k\)。原 MCC5 协方差身份使该分子等于 \(Z^2\operatorname{Cov}(\sigma_a,\sigma_b)\)。

直接按两个端点求和，全分区为
\[
Z=\tfrac14\{e^k(M_A^{++}+M_A^{--})+
e^{-k}(M_A^{+-}+M_A^{-+})\}.
\]
二自旋概率表给
\[
Z^2\operatorname{Cov}(\sigma_a,\sigma_b)
=\tfrac14\{e^{2k}M_A^{++}M_A^{--}
               -e^{-2k}M_A^{+-}M_A^{-+}\}
=o_kF_A+O_AV_k.
\]
比较并除以 \(o_k>0\)，得到 CSH9 的等式。没有用本稿待证的标记曲率来证明此路径身份。

对任意诱导域 D 和任意实场，零场翻转对称性给
\[
Z_D(h)/Z_D(0)=E_{0,D}\cosh\!\left(\sum_{v\in D}h_v\sigma_v\right)\ge1.
\]
CSH8 全部系数非负，所以 \(H_A(h)\ge H_A(0)\)。零场路径式
\[
M_A^{s,t}(0)=\left(\prod_{f\in A}\cosh J_f\right)
\left(1+st\prod_{f\in A}\tanh J_f\right)
\]
再给 CSH9 的零场值。记
\[
\delta_A(h)=F_A(h)-C_A-E_A\ge0.
\tag{CSH10}
\]
这只是该弧函数的精确下界，不是整个原 U 或全分母的 domination。

## 3. 原两份 current 的完整奇偶权重

若完整根组件 C 不是全环，它是一个顶点路径。两份跨 C 边界的 current 均为零。C 内 source current 在唯一 x–r 路径上为奇数，其余边为偶数；vacuum current 每条边都为偶数。

在源路径上一条边的两份总权重为
\[
\left(\sum_{n\text{ 奇}}J^n/n!\right)
\left(\sum_{m\text{ 偶}}J^m/m!\right)=\sinh J\cosh J=o.
\]
在其余边上，完整 union 连通要求两份偶 current 不同时为零，故总权重为
\[
\cosh^2J-1=\sinh^2J=e.
\]
因此 proper C 的完整权重是源路径边的 o 与剩余 C 边的 e 的乘积。重复 source x=r 时源路径为空，所有 C 边都用 e；特别 \(W_{rr}(\{r\})=1\)。这里对所有非负占据数完整求和，没有 current 截断。

对两个不同端点 r,x，把全环分成非空弧 A,B。source current 的奇边集是 A 或 B，vacuum current 的奇边集为空或全环。若 vacuum 为全偶，源奇弧已全部占据，另一弧为两份偶 current，其正偶 union 允许缺恰好零条或一条边以保持全图连通。若 vacuum 为全奇，全环自动占据。四种奇偶选择完整给
\[
\begin{split}
W_{xr}(V)
={}&O_A\!\left(E_B+\sum_{f\in B}\prod_{g\in B\setminus\{f\}}e_g\right)
 +O_B\!\left(E_A+\sum_{f\in A}\prod_{g\in A\setminus\{f\}}e_g\right)\\
&+E_AO_B+O_AE_B
=O_AV_B+O_BV_A.
\end{split}
\tag{CSH11}
\]
没有删除某一份 current 的全奇可能性。

重复 source 的两份 current 都无源。两份全偶的连通 union 贡献 \(E_{\rm cyc}+\sum_f\prod_{g\ne f}e_g\)；恰一份全奇贡献 \(2O_{\rm cyc}\)；两份全奇贡献 \(E_{\rm cyc}\)。故
\[
W_{rr}(V)=V_{\rm cyc}+2O_{\rm cyc}.
\tag{CSH12}
\]
若把环分成 A,B，则
\[
V_{\rm cyc}=E_AV_B+E_BV_A-2E_AE_B.
\tag{CSH13}
\]
这两式专门处理重复 source，不来自把不同端点的弧缩为零长。

## 4. 固定强制点场的精确二次式

本节取 singleton 标记 \(\phi_j=\mathbf1_{j\in C}\)，令 \(S=\{r,x,j\}\) 为去重后的强制顶点集。每个有贡献的原组件包含 S，所以原分子 N 不含 \(h_S\)，但原 \(Z_V(h)\)、全均值和腔比值仍含这些场。

若 \(i\in S\)，所有有贡献组件包含 i，直接有
\[
\mathcal G_{xr,i}^{\phi_j}
=(1-m_i^2)\frac{N}{G_{xr}Z_V(h)^2}>0.
\tag{CSH14}
\]
全图原 current 事件具有正质量，故 N>0。以下只需 \(i\notin S\)。

写
\[
N=\alpha e^{-2h_i}+\beta+\gamma e^{2h_i},
\qquad Z_V(h)=a e^{-h_i}+b e^{h_i},\quad
\lambda=b/a>0.
\]
\(\alpha,\beta,\gamma\ge0\) 与 \(h_i,h_S\) 无关：避开 i 的组件贡献其外部分区的平方，含 i 的组件只贡献常数项。特别 \(C=V\setminus\{i\}\) 是一条含 S 的路径，原完整 current 权重严格正，外部分区为 \(\cosh h_i\)，所以
\[
\alpha\ge W_{xr}(V\setminus\{i\})/4>0.
\tag{CSH15}
\]
从 \(m_i=(b e^{h_i}-a e^{-h_i})/Z_V\) 直接把 U 写成 m_i 的二次式可得
\[
\mathcal G_{xr,i}^{\phi_j}
=\frac{4a^2}{G_{xr}Z_V(h)^4}\,
\mathscr Q(\lambda),
\qquad
\mathscr Q(\lambda)=\beta\lambda-\alpha\lambda^2-\gamma.
\tag{CSH16}
\]
这是严格凹二次多项式；系数固定时，改变 \(h_S\) 只改变原 \(\lambda\) 与正前因子，没有改变 N。

按 S 切开环，每段弧的内部不含 S。端点相邻的弧可以只有一条边，仍使用 CSH6；当 \(|S|=1\) 时，把唯一根复制为抽象路径的两个端点，但二者的自旋取同一个 s，原根的场及规范化各计一次。准确分区分解为
\[
Z_V(h)=2^{-|S|}\sum_{s\in\{\pm1\}^{S}}
e^{\sum_{v\in S}h_vs_v}
\prod_A M_A^{s_{\ell(A)},s_{r(A)}}(h).
\tag{CSH17}
\]

令 A 为其内部含 i 的唯一弧。固定 S 的任一自旋赋值后，其余弧在比值 b/a 中消去，因此条件腔比只依赖 A 的两个端点自旋 s,t。拆 A 于 i，得到两个正传递矩阵 L,R：
\[
M_A^{s,t}
=\tfrac12\{e^{-h_i}L_{s,-}R_{-,t}
                  +e^{h_i}L_{s,+}R_{+,t}\}.
\]
从端点到 i 的两段均有至少一条正耦合边，所有传递矩阵行列式严格正；故
\[
\lambda_{s,t}
=\frac{L_{s,+}}{L_{s,-}}\frac{R_{+,t}}{R_{-,t}}
\]
对 s,t 各自严格递增。定义 \(\lambda_-=\lambda_{-,-}\)、\(\lambda_+=\lambda_{+,+}\)，于是 \(\lambda_-<\lambda_+\)。

原 \(\lambda=b/a\) 是这些条件比值的严格正权平均，权重正比于各条件 a 系数乘 \(e^{h_S\cdot s}\)。所有有限场下全减与全加赋值都有正权。因此
\[
\lambda_-<\lambda<\lambda_+.
\tag{CSH18}
\]
\(|S|=1\) 时只平均两种同号端点赋值，结论相同。这里采用辅助条件比值给原有限场定位，没有把原模型替换成钉边界模型，也没有在消失的曲率前因子上取极限。

若原分子的弧展开在当前 A 写成
\[
N=\kappa F_A+L_0,
\]
其中 \(L_0\) 不含 A 的内部场，CSH7 给 \(N=\kappa M_A^{++}M_A^{--}+(L_0-2\kappa O_A)\)。两个 M 分别是 \(h_i\) 的正两项式。其乘积对 \(\mathscr Q\) 在 \(\lambda_-,\lambda_+\) 的贡献恰为零：逐项代入 \(\lambda_\pm=b_\pm/a_\pm\) 即消去交叉项。因此
\[
\boxed{\mathscr Q(\lambda_\pm)
=\lambda_\pm\{L_0-2\kappa O_A\}.}
\tag{CSH19}
\]
只需支付大括号。若两端非负，严格凹性及 CSH18 给
\[
\begin{split}
\mathscr Q(\lambda)
={}&\frac{\lambda_+-\lambda}{\lambda_+-\lambda_-}\mathscr Q(\lambda_-)
 +\frac{\lambda-\lambda_-}{\lambda_+-\lambda_-}\mathscr Q(\lambda_+)\\
&+\alpha(\lambda-\lambda_-)(\lambda_+-\lambda)>0.
\end{split}
\tag{CSH20}
\]
这一严格余量还覆盖两个端点支付恰好为零的情形。

## 5. 三个不同强制点的原分子与支付

先设 r,x,j 两两不同。选一个环向写成
\[
r\ \xrightarrow{A}\ x\ \xrightarrow{B}\ j\ \xrightarrow{C}\ r.
\]
三弧都非空。每个非全图贡献组件的外部必须是某一弧内部的一个非空区间 D。D 在 A、B、C 时，源奇路径分别是 \(B\cup C\)、A、A，故其乘积系数分别是 \(O_BO_C\)、\(O_AE_C\)、\(O_AE_B\)。

将 CSH11 中另一条源弧拆成 \(B\cup C\)，并使用 CSH13，得到全图权重；再加入各弧的 H 并用 CSH9，精确为
\[
\boxed{N_{xr}^{\phi_j}
=O_BO_CF_A+O_AE_CF_B+O_AE_BF_C-2O_AE_BE_C.}
\tag{CSH21}
\]
这保留原 full-component 权重和外部分区平方；负的常数项仅来自整理全图权重，并非负 current 质量。

如果更新点在 A 内，CSH19 的支付余量是
\[
\begin{split}
\mathcal P_A
&=O_A\{E_CF_B+E_BF_C-2E_BE_C-2O_BO_C\}\\
&=O_A\!\left[
E_BE_C\left(\frac{O_B}{E_B}-\frac{O_C}{E_C}\right)^2
+E_C\delta_B+E_B\delta_C\right]\ge0.
\end{split}
\tag{CSH22}
\]
这是一条完整解析平方证书，允许 B、C 耦合乘积相等和内部场为零。

如果更新点在 B 内，则使用 \(F_A\ge2O_A\)、\(F_C\ge2O_C\)（由 CSH9）得到
\[
\begin{split}
\mathcal P_B
&=O_BO_CF_A+O_AE_BF_C-2O_AE_BE_C-2O_AE_CO_B\\
&\ge2O_A(O_B+E_B)(O_C-E_C)>0.
\end{split}
\tag{CSH23}
\]
如果更新点在 C 内，同理
\[
\begin{split}
\mathcal P_C
&=O_BO_CF_A+O_AE_CF_B-2O_AE_BE_C-2O_AE_BO_C\\
&\ge2O_A(O_C+E_C)(O_B-E_B)>0.
\end{split}
\tag{CSH24}
\]
由于 \(O_B>E_B\)、\(O_C>E_C\)，所示严格性有效。任意更新位置由 CSH14 或这三种弧内情况覆盖。CSH19–20 从端点支付推出原任意有限场的严格 singleton 曲率。

## 6. 重复标签分别计算

### 6.1 source 不重复，singleton 与某个 source 端点重合

若 x≠r，而 j=r 或 j=x，标记恒为 1。把环分成 r–x 的两条非空弧 A,B；同 CSH11 及 proper 组件分解，原分子为
\[
N_{xr}^{1}=O_AF_B+O_BF_A.
\tag{CSH25}
\]
若更新在 B 内，端点支付为
\[
O_B(F_A-2O_A)
\ge O_B\frac{(O_A-E_A)^2}{E_A}>0.
\tag{CSH26}
\]
更新在 A 内交换 A,B。更新若等于 r 或 x 则用 CSH14。没有引入虚构的零长第三弧。

### 6.2 重复 source，singleton 与根不同

若 x=r 且 j≠r，把环分成 r–j 两条非空弧 A,B。proper 组件所有边都用 e；全图权重按 CSH12–13，故
\[
\boxed{N_{rr}^{\phi_j}
=E_AF_B+E_BF_A+2(O_AO_B-E_AE_B).}
\tag{CSH27}
\]
更新在 B 内时的端点支付为
\[
\begin{split}
\mathcal P_B
&=E_B(F_A-2E_A)+2O_B(O_A-E_A)\\
&\ge2(O_A-E_A)(E_B+O_B)>0.
\end{split}
\tag{CSH28}
\]
更新在 A 内交换标签；若等于 r 或 j，直接用 CSH14。原 \(G_{rr}=1\)、根组件包含 r，以及 \(W_{rr}(\{r\})=1\) 均保留。

### 6.3 source 与 singleton 都等于根

若 x=j=r，只有一个强制顶点。把整个环展开成端点分别为根的两个抽象副本的路径 A，原根只取一个自旋。proper 组件外部是展开路径内部的任意非空顶点区间，权重为 CSH8 的 e 乘积；全图用 CSH12。所以
\[
N_{rr}^{1}=H_A+V_A+2O_A=F_A+2O_A
=M_A^{++}M_A^{--}.
\tag{CSH29}
\]
这不是不同端点公式的零弧代入。若 i≠r，CSH19 两端支付恰为零；CSH15、18、20 仍给所有原有限根场下严格正。若 i=r 则用 CSH14。

CSH21–29 与强制更新情形一起完整证明定理 A，包括全部重复标签。

## 7. 邻根更新、全部命中集合与原 full w

现在假设 i 邻接 r。删 i 后的图是一条以 r 为端点的路径，按距 r 的次序排列。每个避开 i 的原根组件是含 r 的一个前缀，并且必须含原 source x（若 x=i，则不存在这种组件）。

若 \(P\setminus\{i\}\ne\varnothing\)，取其中沿该路径离 r 最近的 j。对每个避开 i 的原组件，
\[
\mathbf1_{C\cap P\ne\varnothing}=\mathbf1_{j\in C}.
\]
对所有原组件，因 j∈P，二者之差 \(\psi(C)\ge0\)。因此 \(\psi\) 只能在含 i 的组件上非零，精确给
\[
\mathcal G_{xr,i}^{\phi_P}
=\mathcal G_{xr,i}^{\phi_j}
 +(1-m_i^2)E_{Q_{xr}}[R_C^2\psi(C)]
\ge\mathcal G_{xr,i}^{\phi_j}>0.
\tag{CSH30}
\]
剩下非空集合是 P={i}，它仅贡献含 i 的组件，且全图 current 事件权重正，所以也严格正。这证明定理 B。所用比较是负支持上的精确相等，不是任意标记逐点顺序推出曲率顺序。

对任意原 \(w\ge0\)、\(F_r=(Gw)_r>0\)，CSH5 的系数固定、非负且和为 1。所有同一输出上的 R、m、删域均值与标记都不随 source 的求和而改变，故
\[
\mathcal G_{r,i}^{\phi}
=\sum_x\frac{w_xG_{xr}}{F_r}\mathcal G_{xr,i}^{\phi}.
\tag{CSH31}
\]
这按原系数支付全部 x，包括 x=r；没有把 full w 混合截成某个邻居渠道。定理 A 的任意更新 singleton 和定理 B 的邻根更新 coverage 都原样传给该混合。

## 8. 原固定 B 与 fixed-D 全有序 Gram

当更新点邻接根时，删根图 T 是一条树路径。对 \(u,v\ne r\)，包括 u=v，令 \(P_{uv}\) 为 T 中含端点的唯一路径，\(\rho_{uv}=\prod_{e\in P_{uv}}\tanh J_e\)。因为每个 C 含 r，
\[
b_C(u,v)=G_{uv}-G^{V\setminus C}_{uv}
=(G_{uv}-\rho_{uv})+\rho_{uv}\mathbf1_{C\cap P_{uv}\ne\varnothing}.
\tag{CSH32}
\]
根行列是非负常数 \(G_{uv}\)；非根对角是 singleton 标记。这里是固定原零场删除矩阵，删域相关函数零延拓。

常数 \(G_{uv}-\rho_{uv}\ge0\)：在全图高温偶边子图上对称差固定 u–v 路径，逐边权重比至少是路径的 tanh 积；对奇偶子图求和即得此界。u=v 时两者都为 1。无需 B 为 PSD。

原 \(B_C(u,v)=\sqrt{q_uq_v}\,b_C(u,v)\)，q 是原固定非负率。CSH4、31–32 对每个原 source 及原 full w 混合给其曲率非负；若 \(q_uq_v>0\)，在本正耦合有限场图上严格正。

固定原支持中的 \(D\ni r\)，完整原 Gram 是
\[
g(C,D)=\sum_{u,v\in V}q_uq_v\,b_D(u,v)b_C(u,v).
\tag{CSH33}
\]
固定系数逐项非负，故同一 coverage 正锥逐项支付。所有根行列、对角、重复标签及两个非对角次序保留。若 \(q_r>0\)，rr 常数项 \(q_r^2\) 给严格正。原条件 \(qF\le w\) 若来自上游，仍沿用；这里的符号证明没有重新调 q/w，也未产生任何新 operator cap。

对于 i≠r 且不邻接 r 的更新，定理 A 仍支付所有对角 B 条目的 singleton 曲率，但本稿不把任意路径命中、整个 B 或完整 g 自动扩展到该几何。此时删 i 后根位于路径内部，避 i 原组件是二维区间族，CSH30 的嵌套前缀理由不再适用。更新若正是根 i=r，则所有原组件含 i，任意非负标记的曲率直接等于其 tilted 质量乘 \(1-m_r^2\)；该直接支持情形无需前缀论证。

## 9. 连续边界、来源及未付目标

若固定同一单环拓扑并允许部分耦合降为零，只对极限 \(G_{xr}>0\) 的原渠道声称非负连续延伸。full-source 版本要求极限 \(F_r>0\)，直接对原等式
\[
\mathcal G_{r,i}^{\phi}
=\frac{1}{F_rZ_V(h)^2}
\sum_xw_x\sum_CW_{xr}(C)\phi(C)Z_{V\setminus C}(h)^2
\{\mathbf1_{i\in C}-(m_i-m_i^C)^2\}
\]
取极限；其中没有逐渠道除以 \(G_{xr}\)，零质量 source 渠道按原 raw 零项处理。全部分区有限且正；原 current 级数在有限耦合紧邻域受 \(\exp(2\sum_eJ_e)\) 一致支配，组件数有限，故可取连续极限。此处不在 E=0 时沿用 CSH22 的除法，不对 \(G_{xr}=0\) 建立未定义的 normalized channel，也不保留严格正性。

本稿的新证明是路径 current 续接式与强制场二次式的组合：弧函数的 signed-field 下界、三点与重复标签原分子的精确表达、端点支付平方及原全 source 结论均在本稿写出。SFE 作者侧的“强制顶点场只从分子消失”观点促成此路线；其一般未付端点正性不是本稿前提。CSH15–20 独立重推所需特殊归约，并用单环正行列式直接证明腔比值区间，不调用未经证明的一般图比较。

主要作者在本连续会话此前已实际全文读 MCC 629 LF；本新稿轮次再次实际读取其 28–116 LF，采用 MCC3–9 的原 Q/R、固定曲率接口和未标记 covariance 身份。CNH 最终主稿 214 LF、source 197 LF、freeze 144 LF、独审 293 LF 和本人的作者接收 109 LF 均已实际全文读回；这些身份保留，但其数学票不转移为 CSH 的独审。SFE 正文 288 LF / source 88 LF 及 BHR 196 LF 的较早作者阅读已在旧 source 记录，本稿不声称再次全文读取。

root 已有的完整有序 fixed-D Gram 正锥属于作者侧贡献，继续披露为零额外独审票。root 对本轮邻根前缀比较、原 full w 系数、非邻根边界和重复标签分别处理给了作者侧反馈；不是本稿独立审查。没有以旧 THS uniform-field 表、有限数值扫描或未审一般场稿支付本稿结论；没有新执行数学程序、有限枚举或系数表。

本稿不证明一般 theta 端点 OR 或一般图 B/g 曲率，不证明任意递增全标记或标记乘积。TMC 的 all-mark 曲率障碍保留；全局固定标记 domination D 是另一个命题。尤其原 actual 的 \(R_C^2R_D^2\)、\(N_{CD}\)、\(p_t^3\) 分母及共同输出相关性没有被积分或支付。对固定 D 的曲率也不允许略去移动 D 权重或 \(R_D^2\)。

原三维临界非高斯共形全标度目标仍 **OPEN**，包括无子列全标度极限、全部实 Schwartz 矩、OS 性质、非高斯性和完整 Möbius 协变。本稿没有 infinite-volume / scaling passage、moving covariance / fourth tensor、inverse-Gram 或新的实际相对上界。

本次仅在新目录 matrix_mark_research/source_completion_followup 新增作者研究文件；不改旧 CNH、THS、SFE、BHR、其他 unit 或远端，不读 AGENTS2。所有 Python 仅通过 uv run 执行身份／来源核查。没有新读外部论文，不作文献优先性主张。本稿保持 0 张独审票、0 张采用票，须按其最终实际全文另行独审。
