# 四点高斯探测的来源修复与独立复核

日期：2026-10-07。复核对象为本次完整读回的 [gaussian-detection-repair.md](gaussian-detection-repair.md)。只新增本审查稿，其余失效公式的撤销和依赖更新由主修负责人处理。

**结论：修复通过。** 有界非负加权 Ising 源的 Lee–Yang 零点乘积、实 Laplace 误差、occupation 碰撞证明的全阶标量界、真正无限自由态及固定尺度截断的传递、带符号混合矩的正包络控制，均可独立推出。所需
\[
 P\text{ Gaussian}\quad\Longleftrightarrow\quad
           \mathsf Q_{4,P}=0
 \tag{R0}
\]
得到恢复，但旧的含实际低阶 Ising 矩的普适上界不被恢复。

此前审查记录把该 literal 来源式作为有效全阶有限不等式接受，是一个实际审查失误；出处存在和低阶检查通过都不能代替对所用量词的验证。本记录以新证明替换高斯探测的这一依赖。没有声称来源论文的四维 Gaussian 极限定理错误，也没有猜测尚未查明的勘误形式。

## 1. 失效公式的精确反例

曾使用的式子是
\[
 W_{2m}-S_{2m}\le
 \frac32\sum_{|I|=4}Q_4^I S_{2m-4}^{I^c}.
 \tag{F}
\]
本次直接重开 [ADC v4 §6.3、(6.44)](https://arxiv.org/html/1912.07973v4#S6.SS3)，确认该 literal 显示式确有实际的 \(S_{2m-4}\) 因子。不能把它在事后默认为 Wick 因子。

十个标签都是同一个公平自旋时，\(G=1\)、全部偶矩为 \(1\)、\(Q_4=2\)。故左侧 \(9!!-1=944\)，右侧 \(3\binom{10}{4}=630\)。这是原零场模型任意单点边缘的精确反例，不需要改动耦合或模型。

主稿的不同标记路径反例也正确。自由十点链取 \(t=\tanh K=255/256\)，则 \(G(i,j)=t^{|i-j|}\)。每个五对 Wick 项至少 \(t^{45}\)，所以
\[
 W_{10}-S_{10}\ge945t^{45}-1
 \ge945(1-45/256)-1
 ={199139\over256}>630.
 \tag{R1}
\]
第二步是 Bernoulli 不等式。右側每项 \(S_6\le1\)、\(Q_4\le2\)：后者也可直接从 GKS \(S_4\ge G_{12}G_{34}\) 得到 \(Q_4\le G_{13}G_{24}+G_{14}G_{23}\le2\)。所有耦合有限正。因此要求标记互异仍救不了本单元先前声称的任意有限铁磁图范围。

## 2. 无理非负权重的 Lee–Yang 输入

设有限零场铁磁图上的
\[
 Y=\sum_{x\in V}w_x\sigma_x,\qquad
 0\le w_x<\infty,\qquad M(z)=\mathbb E e^{zY}.
 \tag{R2}
\]
权重可以是任意实数，不要求有理公分母或整数复制表示。

多变量 Lee–Yang 定理给：所有外场的实部严格正时，配分函数非零。对于 Ising 单点先验 \((\delta_{-1}+\delta_1)/2\)，其 Laplace 变换为 \(\cosh h\)，零点均纯虚；有限先验具有定理要求的全部 Gaussian 尾矩。铁磁耦合满足非负条件。精确多变量表述见本次直接核对的 Fröhlich–Rodriguez [arXiv:1205.6643，Theorem 1、(2.2)—(2.4)](https://arxiv.org/pdf/1205.6643)。

若 \(w_x>0\)，直接取外场直线 \(h_x=zw_x\)（若采用含 \(\beta\) 的物理外场约定则吸收该正常数），\(\Re z>0\) 时各分量均在零点禁区。因零场反演对称性 \(M(-z)=M(z)\)，负实部半平面也无零点。

若有零权重，用全部 \(w_x+\epsilon>0\) 逼近。有限源的指数函数在复紧集上一致收敛；Hurwitz 定理给每个半平面的无零点极限或恒零函数。极限在正实轴上是正的真实指数矩，故不可能恒零。于是原非负权重源同样只有纯虚零点。这里没有把含零外场的边界点直接代入只对严格正实部成立的定理。

Newman–Wu [arXiv:1708.08820v3 / 出版版 §1](https://link.springer.com/article/10.1007/s00220-019-03453-0) 也明确表述了 \(\lambda_v\ge0\) 的加权 Ising 源纯虚零点性质。以上逐项说明保证本次适用性不依赖无理权重的额外近似假设。

## 3. 有界源的 genus-zero 乘积

令 \(A=\sum_xw_x\)。逐配置 \(|Y|\le A\)，所以
\[
 |M(z)|\le e^{A|z|},\quad M(0)=1,\quad M(-z)=M(z).
 \tag{R3}
\]
偶性使 \(F\) 可由整个 Maclaurin 级数定义为 \(M(z)=F(z^2)\)。对任意 \(\zeta\in\mathbb C\)，取一个平方根；偶性保证选择无关，且
\[
 |F(\zeta)|\le e^{A|\zeta|^{1/2}}.
 \tag{R4}
\]
所以 \(F\) 的整个函数阶至多 \(1/2<1\)。它的非零零点都是负实数 \(-\alpha_j^2\)，每个 \(\alpha_j>0\)，按重数计一次；\(M\) 的一对 \(\pm i\alpha_j\) 对应 \(F\) 的一个零点，而非重复两次。

阶小于 \(1\) 的 Hadamard 分解是 genus zero，指数多项式只有常数，并有
\[
 \sum_j\alpha_j^{-2}<\infty.
\]
\(F(0)=1\) 确定常数，因而
\[
 M(z)=\prod_j\left(1+\frac{z^2}{\alpha_j^2}\right)
      =\prod_j(1+b_jz^2),\qquad b_j=\alpha_j^{-2}>0.
 \tag{R5}
\]
空乘积对应 \(Y=0\)。乘积在复紧集局部一致，允许提取系数和在原点附近逐项取对数。

这与直接对阶至多 \(1\) 的 \(M\) 使用 genus-one 分解、成对取消指数并以偶性消去线性指数因子一致。主稿使用 \(F\) 的方式更短，也明确排除了有界源中多余的 \(e^{Bz^2}\)。

**范围限制。** 在标度极限中，非零 Gaussian 因子可以由逃向无穷的零点产生。Newman–Wu Proposition 13 的一般乘积确实包含 \(e^{Bz^2}\)。本证明只在有界有限源上使用 (R5)，之后传递不等式；没有把无 Gaussian 因子的乘积形式直接宣布给最终场。

记
\[
 v=\mathbb E Y^2,\qquad q=-\kappa_4(Y).
\]
由 \(\log M(z)=\sum_j\log(1+b_jz^2)\) 的二、四阶系数，
\[
 v=2\sum_jb_j,\qquad q=12\sum_jb_j^2.
 \tag{R6}
\]
系数 \(2\) 和 \(12\) 均准确。小零点离原点有正距离，且 \(\sum b_j<\infty\)，故 \(\sum b_j^2<\infty\)。对任意实 \(z\)，
\[
 0\le {vz^2\over2}-\log M(z)
   =\sum_j[b_jz^2-\log(1+b_jz^2)]
   \le {qz^4\over24}.
 \tag{R7}
\]
最后一步用
\[
 0\le u-\log(1+u)=\int_0^u{t\over1+t}\,dt\le u^2/2
 \quad(u\ge0).
\]
实轴上 \(M(z)>0\)，这里的实对数无分支问题。

## 4. 全阶 occupation 界的常数

设 \(S_1=\sum b_j=v/2\)、\(S_2=\sum b_j^2=q/12\)，先取 \(v>0\)。用概率 \(p_j=b_j/S_1\) 独立抽取 \(m\) 个索引。它们全部互异的概率为
\[
 {\mathbb P}(\text{无重复})={m!e_m(b)\over S_1^m}.
\]
任意给定两次索引相同的概率是 \(\sum_jp_j^2\)。因此重复事件的并集界给
\[
 0\le{S_1^m\over m!}-e_m(b)
 \le{\binom m2\over m!}S_1^{m-2}S_2.
 \tag{R8}
\]
可数概率分布的抽样无需有限支撑；或者由非负系数的有限截断极限取得同一式子。

因 \(\mathbb E Y^{2m}=(2m)!e_m(b)\)，乘上 \((2m)!\) 并代入 (R6)，右端系数是
\[
 {(2m)!\binom m2\over m!\,2^{m-2}\,12}
 ={(2m)!\over24\,2^{m-2}(m-2)!}
 =\binom{2m}{4}(2m-5)!!.
\]
故精确得到
\[
 \boxed{0\le (2m-1)!!v^m-\mathbb EY^{2m}
 \le\binom{2m}{4}(2m-5)!!v^{m-2}q,\quad m\ge2.}
 \tag{R9}
\]
第四阶 \(m=2\) 是等式，采用 \((-1)!!=1\)。若 \(v=0\)，则 \(Y=0\) 几乎处处，全部结论直接成立。

缺陷系数均非负，所以对复杂 \(z\) 先取绝对值再求和是合法的。(R9) 右端除以 \((2m)!\) 后对 \(m\ge2\) 求和，给
\[
 |M(z)-e^{vz^2/2}|
 \le {q|z|^4\over24}e^{v|z|^2/2}.
 \tag{R10}
\]
主稿的常数 \(1\)、\(1/24\) 和 Gaussian spectator 均通过核查。这里没有推出包含任意标签子块 \(\mathsf Q_4^I\otimes\mathsf W_{2m-4}^{I^c}\) 的点态或测度上界；对一个正源的标量界不能凭普通极化就升级成那种正测度比较。

## 5. 三个极限次序

**第一步，固定有限源，扩大自由体积。** 将支持包含于有限自由体积内，令该体积穷尽 \(\mathbb Z^3\)。有限自旋联合律收敛到指定自由态，且 \(|Y|\le A\) 与体积无关。因此全部源矩和整个 MGF 在复紧集一致收敛。式 (R7)、(R9)、(R10) 可直接传递。这里不假设边缘自旋律仍是仅含二体项的有限 Ising 图；Lee–Yang 始终是在扩大后的完整有限自由图上使用。

**第二步，固定 \(L\)，去正源截断。** 对 \(h\in\mathcal S,\ h\ge0\)，格点系数
\[
 w_{x,L}=\Gamma_L^{-1}h(x/L)
\]
在每个固定 \(L\) 绝对可和。有限截断的误差受确定性尾和控制，故全部矩和复紧集 MGF 收敛。固定 \(L\) 的确定性总质量可能随 \(L\) 增长；本步不声称其在 \(L\to\infty\) 一致。

**第三步，沿实际场子列取极限。** 若 \(\Psi_{L_j}\Rightarrow P\)，既有的 Wick 矩界、正 Schwartz 包络和二阶统一界使任意固定有限阶矩一致可积。因此 (R9) 传给 \(X(h)\)。实轴指数矩也可传递：既有统一指数矩在 \(2z\) 处的控制给 \(e^{z\Psi_L(h)}\) 一致可积，遂由分布收敛得到 MGF 收敛。故 (R7) 在最终正测试上也成立：
\[
 0\le {V_P(h)z^2\over2}
       -\log\mathbb E_Pe^{zX(h)}
 \le {q_P(h)z^4\over24},\qquad z\in\mathbb R.
 \tag{R11}
\]
这些传递不用一般 Lee–Yang 类的弱闭包定理，也不重新因子分解 \(P\) 的 MGF。

## 6. 主稿的带符号全场推广

不受失效式 (F) 影响的普通配对递归给 \(0\le S_{2m}\le W_{2m}\)。其证明只用：源电流中一个源的连通分量必含另一个源；切换恒等式对这些连通事件求和。重复标记可用附叶逼近。故同一实际场子列的
\[
 \mathsf D_{2m,P}=\mathsf W_{2m,P}-\mathsf S_{2m,P}
\]
仍是正温和测度。

固定任意实 Schwartz 测试 \(f_1,\ldots,f_{2m}\)。使用 [moment-transfer.md](../../../../../../../../../near-complete-posterior-continuation/mf-source-synthesis/sources/moment-transfer.md) §5 的局部有限平移 bump 构造，取得真正光滑且快速衰减的 \(h\ge\sum_i|f_i|\)。不能把不一定光滑的 \(\sum_i|f_i|\) 本身当作测试，也不能擅自用一个固定 Gaussian 包络所有 Schwartz 尾部。

由正测度性和 (R9)，
\[
 \begin{split}
 |\mathsf D_{2m,P}(f_1,\ldots,f_{2m})|
 &\le\mathsf D_{2m,P}(h,\ldots,h)\\
 &\le\binom{2m}{4}(2m-5)!!
        V_P(h)^{m-2}q_P(h).
 \end{split}
 \tag{R12}
\]
加入任意固定系数 \(|f_i|\le a_ih\) 时，右端乘 \(\prod_i a_i\)，即主稿 (5.2)。如果 \(\mathsf Q_{4,P}=0\)，每个正包络有 \(q_P(h)=0\)，所以全部带符号混合偶矩都等于 Wick 矩，奇矩仍为零。已有指数矩保证每个实线性组合的矩确定性，故所有有限评价族联合 Gaussian。反方向由 Gaussian 第四累积量为零立即成立，证明 (R0)。

特别是，普通二阶协方差可以包含 \(c_P\delta_0\)；这里没有移除白噪声成分，没有假设残余随机场的独立分解，也没有使用旋转、分离解析性、指数或全序列唯一性。

## 7. 正锥 Gaussian 性到全场的另一个独立检验

即使只从 (R11) 出发，也能补足带符号推广。若 \(\mathsf Q_{4,P}=0\)，任意非负 \(h\) 满足
\[
 \mathbb E_Pe^{zX(h)}=e^{V_P(h)z^2/2}\quad(z\in\mathbb R),
\]
故每个正测试评价 Gaussian。该句本身尚不是全场 Gaussian，需要如下开锥论证。

固定任意实 \(f_1,\ldots,f_m\)，选共同 \(g\ge\sum_i|f_i|\)、\(g\in\mathcal S\)、\(g\ge0\)。令
\[
 Z_0=X(g),\quad Z_i=X(f_i),\qquad
 F(\mathbf t)=\mathbb E_P\exp\!\left(\sum_{i=0}^m t_iZ_i\right).
\]
统一指数矩与 Hölder 给每个有限复紧集的可积支配，因此 \(F\) 在 \(\mathbb C^{m+1}\) 整个全纯。设 \(C\) 为这些真实随机变量的协方差矩阵。在非空实开锥
\[
 t_0>0,\qquad \max_{i\ge1}|t_i|<t_0
\]
中，函数 \(t_0g+\sum_i t_if_i\) 非负，因而
\[
 F(\mathbf t)=\exp(\tfrac12\mathbf t^\top C\mathbf t).
 \tag{R13}
\]
两个整个全纯函数在实开集一致，逐变量一维唯一性即给在整个 \(\mathbb C^{m+1}\) 一致。令 \(t_0=0\)，得到任意原测试族的联合 Gaussian MGF。

这独立核对了“所有正测试 Gaussian”确实足够，但所需共同正包络、真实开放参数域和多变量解析性均已明示。主稿采用第 6 节的正 Wick 缺陷测度方法已经充分，不必再把 (R13) 作为额外依赖。

## 8. 来源、保留范围和后续接口

本次直接读取的主源包括：

* [ADC v4 §6.3](https://arxiv.org/html/1912.07973v4#S6.SS3)：确认失效解释所对应的 literal 显示式；不作为修复的上界输入。
* [Fröhlich–Rodriguez, arXiv:1205.6643](https://arxiv.org/pdf/1205.6643)，Theorem 1、(2.2)—(2.4)：精确多变量非零域及 Ising 先验适用条件。
* [Newman–Wu, Lee–Yang Property and Gaussian Multiplicative Chaos](https://link.springer.com/article/10.1007/s00220-019-03453-0)，§1、Proposition 13：非负实权重表述和一般零点乘积的范围。此处有界源的 genus-zero 简化、(R7) 与 occupation 推导均在本稿自含给出。

主修稿已经固定链接并归功于 peer 的先行 Lee–Yang 修复。本复核独立检查现在采用的 occupation 证明，不将这一路线作为本单元首创。

因此，旧的实际 spectator 式 (F) 及其测度版本必须继续保持撤销；新正源标量上界、混合包络预算与 (R0) 可采用。此前 [rotation-audit.md](../../../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/rotation-audit.md) 的原生谱锥、分离解析、插入和连续旋转证明只需普通 Wick 支配与 pair-contact 递归，不受 (F) 的撤销影响；其 Gaussian 检测副结论以及 [compact-detector.md](../../../../../../../../../near-complete-posterior-continuation/mf-source-synthesis/sources/compact-detector.md) 的等价现在应明确转接本修复。

本次仍未证明 \(q_P(h)>0\) 对任何实际临界极限成立。修复的是“第四亏损为零会迫使 Gaussian”的充分性及全阶误差控制，不是临界非 Gaussian 性。
