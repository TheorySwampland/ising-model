# 四点零场铁磁 star 的预测能量非次模性

第58批经[完整非作者审稿](review-star-prediction-nonsubmodularity.md)采用；下文待审措辞属于原冻结阶段，全部数学正文保持。[固定16态证书](../checks/conditional-likelihood-star/README.md)及[来源与严格范围](../input/conditional-likelihood-source-audit.md)同时保留。本反例未否定较弱的原current命中比较。

2026-10-08 UTC。Ising 3.3.3，作者 retained_profile_continuation。root 提出了本稿的四点 star、r=9/10 和 t=1/2 参数及条件二值 gain 的快速构造；当前作者推导一般参数族的精确符号式，并用独立原 spin 枚举校准。均属作者侧贡献，完整非作者审稿待做。本稿与已冻结 CL v1 分开，不修改其正文。

## 1. 原零场有限模型

图的顶点是 {0,1,2,3}，中心为 0，只有三条边 01、02、03，couplings 全部有限且为正，外场为零，free boundary。置
\[
 X=\sigma_0,\quad A=\{1\},\quad
 r=\tanh J_{01},\quad t=\tanh J_{02}=\tanh J_{03},
 \qquad 0<r,t<1.
\tag{ST1}
\]
全局翻转对称使 X 公平。在原树 law 中可精确写成
\(\sigma_j=X\epsilon_j\)，其中 X 与三个 ε_j 独立，Eε_1=r、Eε_2=Eε_3=t。这是零场 tree 的边变量分解，没有改变成外加的独立-spin 模型。

对确定观察集 S，记 \(P(S)=E[E(X\mid\sigma_S)^2]\)。要检验的更强捷径是 P 的 set-submodularity，尤其是
\[
 D(r,t):=P(\{1,2,3\})-P(\{1,2\})-P(\{1,3\})+P(\{1\})\le0.
\tag{ST2?}
\]
下面证明存在严格相反的符号。这里仍是原 μ 下的平均 prediction energy，未选择一个稀有 pin 事件来替代平均。

## 2. 原条件二值 gain 与解析参数族

若当前 X 的均值为 m，再观察 Y=Xε，ε 独立且 Eε=t，则
\[
 \Pr(Y=\eta)=\frac{1+mt\eta}{2},\qquad
 m_\eta=E[X\mid Y=\eta]=\frac{m+t\eta}{1+mt\eta}.
\tag{ST3}
\]
Y 是二值变量，因此其回归恰为线性。协方差 Cov(X,Y)=t(1−m²)、方差 VarY=1−t²m² 给精确新增预测能量
\[
 k_t(m)=\operatorname{Var}(E[X\mid Y])
 =\frac{t^2(1-m^2)^2}{1-t^2m^2}.
\tag{ST4}
\]
给定共同 leaf σ_1，中心均值为 rσ_1；翻转全部 spins 后两个背景的后续能量相同。因此可在 σ_1=+1 背景计算，再按实际 μ_A 平均，所得值完全不变。由 ST3、ST4，
\[
 D(r,t)=\frac{1+rt}{2}\,k_t\!\left(\frac{r+t}{1+rt}\right)
 +\frac{1-rt}{2}\,k_t\!\left(\frac{r-t}{1-rt}\right)-k_t(r).
\tag{ST5}
\]

令 u=r²、v=t²。利用
\(1-m_\eta^2=(1-u)(1-v)/(1+rt\eta)^2\) 和
\(1-vm_\eta^2=(1-v)(1+v+2rt\eta)/(1+rt\eta)^2\)，先求出
\[
 E[k_t(m_{\sigma_2})\mid\sigma_1=+1]
 =\frac{v(1-u)^2(1-v)(1+v+2uv)}
 {(1-uv)((1+v)^2-4uv)}.
\tag{ST6}
\]
再减去 k_t(r)=v(1−u)²/(1−uv)，即得
\[
\boxed{\quad
 D(r,t)=
 \frac{2v^2(1-u)^2\bigl((3-v)u-(1+v)\bigr)}
 {(1-uv)\bigl((1+v)^2-4uv\bigr)}.
\quad}
\tag{ST7}
\]
分母严格为正，因为 \((1+v)^2-4uv\ge(1-v)^2>0\)。于是对整个有限参数族有
\[
\boxed{\qquad
 D(r,t)>0\quad\Longleftrightarrow\quad
 r^2>\frac{1+t^2}{3-t^2}.
\qquad}
\tag{ST8}
\]
任意固定 0<t<1 都可选有限 J_{01} 满足该条件。因此一般零场 pair-ferromagnet、正关联、最大度 3 这些条件，并不保证平均预测能量次模。产生正二阶差的是共同 hard 记录后的真实偏置与后续观测，而非无共同背景的两个弱观测。

## 3. 四个预测能量的精确有理证书

取 r=9/10、t=1/2，即
\(e^{2J_{01}}=19\)、\(e^{2J_{02}}=e^{2J_{03}}=3\)。
ST3 的两种更新均值及实际权重为
\(m_+=28/29\)、\(m_-=8/11\)、\(p_+=29/40\)、\(p_-=11/40\)。直接计算得
\[
 k_t(r)=\frac{361}{31900},\quad
 k_t(m_+)=\frac{1083}{723260},\quad
 k_t(m_-)=\frac{1083}{16940},\quad
 E k_t(m_{\sigma_2})=\frac{358473}{19203800}.
\tag{ST9}
\]

独立 spin 枚举不使用 ST3—ST9。对每个 σ∈{−1,1}⁴ 给整数权重
\[
 W(\sigma)=19^{\mathbf1_{\{\sigma_0=\sigma_1\}}}
 3^{\mathbf1_{\{\sigma_0=\sigma_2\}}+
 \mathbf1_{\{\sigma_0=\sigma_3\}}},\qquad
 D_{\rm int}=\sum_\sigma W(\sigma)=640.
\tag{ST10}
\]
μ(σ)=W(σ)/640 正是原 Ising law，因为与原 Gibbs 权重只差一个共同常数。D_int 不是 HP 的归一化 current partition Z_V，二者不混用。按观察 atoms 分组，独立计算
\[
 P(S)=\frac1{640}\sum_\eta
 \frac{\bigl(\sum_{\sigma:\sigma_S=\eta}W(\sigma)\sigma_0\bigr)^2}
 {\sum_{\sigma:\sigma_S=\eta}W(\sigma)}.
\tag{ST11}
\]
16 态 exact Fraction 枚举给下表，与解析式逐项一致。

| 观察集 S | P(S) |
|---|---:|
| {1} | 81/100 |
| {1,2} | 262/319 |
| {1,3} | 262/319 |
| {1,2,3} | 50567/60200 |

因此
\[
\boxed{\quad
 D(9/10,1/2)=\frac{141151}{19203800}>0.
\quad}
\tag{ST12}
\]
这是一个原 finite zero-field ferro law 的严格反例。程序与完整 16 态权重、四个能量 atoms 另存；没有 current occupations 截断，也不把浮点近似作为正号证据。首次六点有理筛查只用于发现需要检查的捷径；本稿的四点解析证明和独立枚举不依赖它，参数及图搜索已经停止。

## 4. 较弱的原 current 命中比较没有被否定

本稿只否定将 P 的一般次模性当作证明捷径。对同一 star、root target X，原 double-sourceless current 每条边的两条 currents 独立为偶数，union 中该边非零的概率为 tanh²J；各边相互独立。故对 T={2,3}，原 HP 命中质量是
\[
 H_{00}(T)=1-(1-t^2)^2=\frac7{16},\qquad
 P(A\cup T)-P(A)=\frac{361}{12040}<\frac7{16}.
\tag{ST13}
\]
这未反驳 CL8? 的 \(P(A\cup T)-P(A)\le H(T)\)，更没有反驳原 critical strip 的 hard／erasure 恢复。这里 couplings 为固定但不相等的 \(\frac12\log19,\frac12\log3,\frac12\log3\)，没有声称它们都是 β_c，也没有把四点 free graph 认作完整 Z³ critical free state。

CL v1 的同一 L_C martingale、精确正／负分解和 once-pin 的指定 current hit 子和二次凹性条件，均保持原冻结范围。本稿的 P-submodularity 反例不等于那个更弱 current 子和条件的反例。原总体 inflation 支付、CS 的 R-first hard-tail 零值、microscopic-plane recovery 与原非高斯共形标度极限仍未解决。

## 来源、读取与作者角色

ST1—ST12 是本文给出的原有限自旋计算，ST13 的 current 校准在正文从树上偶数 current 分布直接证明。背景的 HP 精确 normalizer 与 labelled-root convention 已在 CL v1 的 immutable source blob 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da（474 LF）中全文读取；CL v1 本身不是 ST7 或 ST12 的额外假设。root 提供四点构造、具体参数和 ST4 的条件 gain 提示；当前作者推导 ST6—ST8 并做独立 spin 枚举，两者都是作者贡献。完整非作者复核另做，source ledger 与冻结身份随稿保存。其他 unit、repo 与 CL 等旧 frozen 文稿未修改。
