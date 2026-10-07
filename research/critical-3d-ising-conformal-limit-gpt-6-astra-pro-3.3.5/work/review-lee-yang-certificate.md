# Lee–Yang 标量证书的独立复核

日期：2026-10-07。复核人：本单元 literature_route。对象：[lee-yang-certificate.md](lee-yang-certificate.md) 及 [lee_yang.py](../check/lee_yang.py)。

**结论：通过。** 原模型的实际场依分布极限、非负 Schwartz 探针的 Lee–Yang 闭性、规范乘积、最近零点界、逐系数全矩缺陷界及非负紧支撑四阶证书的充要性均成立。主要条件是已经存在相应的实际 Ising 场依分布极限；本稿没有把它替换成待证的纯幂全极限，也没有从零点位于虚轴推断零点的标度高度。

独立核对中要求补明两点，已获根节点授权并直接补入主稿：一是任意规范 \(s_a\) 的全 mesh 共同 Banach–Steinhaus 范围；二是 \(h=s_a z\) 中 h 为生成函数指数里的无量纲磁场参数。这两处是量词与约定的澄清，不改变主结论。下文保留完整证明供后续接续。

## 1. 实际无限体积正探针的整函数性质

设
\[
X_a(f)=s_a\sum_{x\in\mathbb Z^3}f(ax)\sigma_x,\qquad f\ge0,\quad f\in\mathcal S.
\]
每个固定 a 上，\(\sum_x|f(ax)|<\infty\)，所以 \(X_a(f)\) 是有界随机变量。其生成函数在整个复平面解析，不能把这一步误写成仅在零点附近解析。

对固定有限支撑 f，有限自由盒的场分布收敛到题面指定的无限体积自由态。观测量有同一个确定性界，故生成函数在任意复紧集上一致收敛。对一般 Schwartz f，在固定 a 下截去大盒外的采样系数，若尾误差为
\[
\delta_R=s_a\sum_{|x|>R}|f(ax)|\longrightarrow0,
\]
则截断前后随机变量相差至多 \(\delta_R\)。在 \(|z|\le A\) 上，生成函数差至多一个依赖 a、f、A 的有限常数乘 \(\delta_R\)。这给第二次局部一致极限。

有限图的非负权重射线由 Newman Theorem 1 满足 Lee–Yang 定理；部分权重等于零亦允许。因此以上两次极限在左右开半平面分别应用 Hurwitz。极限在 0 取值 1，故不会成为恒零函数；固定 a 的无限体积正探针也只有纯虚零点。

这里从有限支撑扩大为 Schwartz 支撑是固定 a 的确定性 \(\ell^1\) 论证，不需要临界相关衰减，也没有交换 a 与体积极限。

## 2. 场依分布极限到局部一致的 MGF 极限

正探针满足 Lebowitz 四阶界
\[
\mathbb EX_a(f)^4\le3V_{a,f}^2,\qquad
V_{a,f}=\mathbb EX_a(f)^2.
\]
Paley–Zygmund 给
\[
\mathbb P\!\left(|X_a(f)|\ge\sqrt{V_{a,f}/2}\right)\ge\frac1{12}
\]
（\(V_{a,f}>0\) 时）。因此探针依分布收敛所给的紧性已强制 \(V_{a,f}\) 在充分小的 a 上一致有界。这一步避免了把依分布收敛直接误用为二阶矩收敛。

沿非负外场射线应用 GHS，再用零场自旋翻转对称性，有
\[
\mathbb Ee^{tX_a(f)}\le e^{V_{a,f}t^2/2},\qquad t\in\mathbb R.
\]
所以对固定 \(z\in\mathbb C\) 与任意 \(p>1\)，
\[
\mathbb E|e^{zX_a(f)}|^p
=\mathbb Ee^{p(\operatorname{Re}z)X_a(f)}
\]
在同一极限范围内一致有界。复随机变量 \(e^{zX_a(f)}\) 一致可积，依分布收敛于是给逐点的复 MGF 收敛。

此外
\[
|M_{a,f}(z)|\le
\exp\!\left(\tfrac12 V_{a,f}(\operatorname{Re}z)^2\right)
\]
在复紧集上提供共同界。正常族紧性和逐点极限唯一性将收敛提升为局部一致；Cauchy 公式给所有阶导数收敛。于是极限生成函数是偶整函数、Gaussian 阶增长、仅有纯虚零点，并且各阶导数就是实际极限变量的矩。

这些结论对已选子序列与全 mesh 逐一适用，始终沿已经给定的同一收敛索引范围。没有把某子序列的结论升级为全族收敛。

## 3. 任意 \(s_a\) 时共同小 mesh 范围的补充

主稿采用的共同 \(L^2\) 半范数需要一个对所有 f 都相同的尾部索引集合。仅说“每个 f 在其各自充分小的 a 上有界”本身还不足以直接使用 Banach–Steinhaus；补法如下。

固定 \(g_0\in C_c^\infty\)、\(g_0\ge0\)、\(g_0(0)>0\)。由上一节，存在 \(a_0>0\)，使
\[
\sup_{a<a_0}V_{a,g_0}<\infty
\]
（a 限于既定索引范围）。GKS 与 \(G(0)=1\) 给
\[
s_a^2g_0(0)^2\le V_{a,g_0}.
\]
因此 \(\sup_{a<a_0}s_a<\infty\)。

现取任意实 f。选择固定非负 Schwartz 包络 \(g\ge|f|\)。GKS 给 \(V_{a,f}\le V_{a,g}\)，故由 g 的紧性，存在依赖 f 的 \(a_f>0\)，在 \(a<a_f\) 上 \(V_{a,f}\) 一致有界。剩下的索引满足 \(a_f\le a<a_0\)。对任何 \(N>3\)，
\[
\sum_x|f(ax)|
\le p_N(f)\sum_x(1+a_f|x|)^{-N}<\infty
\]
一致成立。结合前述 \(s_a\) 共同上界，得到这一剩余区间的确定性 \(L^\infty\) 界。因此
\[
q(f):=\sup_{a<a_0}\|X_a(f)\|_2<\infty
\]
对所有 \(f\in\mathcal S\) 成立。

每个固定 a 的映射 \(f\mapsto X_a(f)\) 连续且线性。q 是连续半范数族的逐点上确界；集合 \(\{q\le m\}\) 闭，且其并覆盖 Fréchet 空间 \(\mathcal S\)。Baire 定理使 q 连续。这正是所需共同 \(L^2\) 控制。子序列版本的上述证明同样有效。

这段同时涵盖不预先假定 \(s_a\) 是固定幂的块方差规范。若 \(s_a=0\)，对应场为零，不影响任一不等式。

## 4. Newman 规范乘积与四阶缺陷

已直接读取 C. M. Newman 原论文，见文末来源。Proposition 2 对上述 Type L 生成函数给
\[
M(z)=e^{\gamma z^2}\prod_j(1+q_jz^2),\qquad
\gamma\ge0,\quad q_j=\rho_j^{-2}>0,\quad \sum_jq_j<\infty.
\]
乘积允许为空；纯虚零点按 \(\pm i\rho_j\) 成对并计重数。非负 \(\gamma\) 是原命题的一部分，不是一般形式 Hadamard 分解自动给出的符号。

在原点的无零点邻域取对数，局部一致可和性允许逐项求导。独立计算得到
\[
V=2\gamma+2\sum_jq_j,\qquad
D=-\kappa_4=12\sum_jq_j^2,
\]
以及
\[
\kappa_{2m}=(-1)^{m-1}\frac{(2m)!}{m}\sum_jq_j^m,\qquad m\ge2.
\]
符号与常数均与主稿 (2.2)–(2.3) 一致。

特别地 \(D=0\) 当且仅当乘积为空，因此当且仅当该正探针是中心 Gaussian，允许方差为零的退化情况。这里使用的不是“一般分布的第四累积量决定高斯性”，而是 Type L 的规范乘积。

## 5. 最近零点两方向及其极限量词

当 \(D>0\) 时至少存在一个零点。由于 \(M(0)=1\) 且零点离散，最小正高度 \(\rho_1\) 存在。设 \(q_1=\rho_1^{-2}\) 为最大 q，则
\[
q_1^2\le\sum_jq_j^2\le q_1\sum_jq_j\le \frac{q_1V}{2}.
\]
故
\[
\left(\frac{12}{D}\right)^{1/4}
\le \rho_1\le \sqrt{\frac{6V}{D}}.
\]
主稿左右方向正确。变量除以 \(\sqrt V\) 后，零点高度乘以 \(\sqrt V\)，也确认了主稿的无量纲形式。

沿同一实际场极限，\(V_a\to V\)、\(D_a\to D\)。若最近零点沿全部充分小 a，或仅沿该收敛范围内一个子序列，满足 \(\rho_{1,a}\le R\)，则
\[
D_a\ge12/R^4
\]
沿相应索引成立，故共同极限 \(D\ge12/R^4>0\)。反之 \(D>0\) 给 \(D_a\) 最终有正下界，配合 \(V_a\) 有界及右侧零点界，得到所有充分小 a 的最近零点一致有界。

若 \(D=0\)，左侧界使有限最近零点逃向无穷；无零点时取高度 \(\infty\)。这一约定同时覆盖 Gaussian 极限及零变量。

## 6. 独立推导逐系数误差

以 \(\preceq\) 表示逐系数比较。对 \(q\ge0\)，
\[
0\preceq e^{qw}-(1+qw)
\preceq \tfrac12q^2w^2e^{qw}.
\]
这是 \(k\ge2\) 时 \(1/k!\le1/[2(k-2)!]\) 的直接结果，不是由实轴函数大小反推系数。

记 \(E_j=e^{q_jw}\)、\(L_j=1+q_jw\)。有限 N 的精确望远镜恒等式为
\[
\prod_{j=1}^NE_j-\prod_{j=1}^NL_j
=\sum_{j=1}^N
 \left(\prod_{k<j}L_k\right)(E_j-L_j)
 \left(\prod_{k>j}E_k\right).
\]
用 \(0\preceq L_k\preceq E_k\)，乘以 \(e^{\gamma w}\)，再由 \(\sum q_j<\infty\) 取局部一致的无限乘积极限，得
\[
0\preceq e^{Vw/2}-M(\sqrt w)
\preceq \frac{D}{24}w^2e^{Vw/2}.
\]
没有遗失任何交叉项；右侧的指数始终包含全部 q 之和。

取 \(w^n\) 系数并乘 \((2n)!\)，右侧系数为
\[
\frac{(2n)!}{24\,2^{n-2}(n-2)!}\,V^{n-2}D
=\binom{2n}{4}(2n-5)!!\,V^{n-2}D.
\]
所以主稿 (3.3) 的常数正确，且 \(n=2\) 恰好为 D；\(n=3,4\) 分别为 \(15VD\)、\(210V^2D\)。

由非负的系数缺陷，在复数 z 上三角不等式给
\[
|M(z)-e^{Vz^2/2}|
\le \frac{D}{24}|z|^4e^{V|z|^2/2}.
\]
实射线的对数界则单独来自
\[
u-\frac{u^2}{2}\le\log(1+u)\le u,\qquad u\ge0.
\]
该不等式全实射线有效，主稿没有把局部累积量展开错误延伸到其收敛圆外。

## 7. 混合矩、紧支撑证书及一个独立解析证明

已核对 [scalar-contact.md](scalar-contact.md) 第 2 节使用的 switching 证明：对偶数不同标签，含固定源的 current 分支必含另一源，给 Wick 递推上界；重复标签可先用 \(\sigma_x^2=1\) 消去，再把相同点配对嵌回 Wick 和。因此有限标签的
\[
0\le S_{2n}\le W_{2n}
\]
包括重复标签，且不需要连续 Riesz 核或离对角正则性。

若 \(g\ge\max_i|f_i|\)，对 \(W_{2n}-S_{2n}\) 这一非负标签核先取采样系数的绝对值，再用正包络，正好得到主稿 (4.2)。它控制有符号混合缺陷的绝对值，并没有推出任意有符号二次源的自身 Wick 反射范数上界。后者在本研究中已有真实铁磁有限图反例，两者不可混同。

主稿由全矩传递、共同包络与矩确定性证明 Gaussian 等价条件，逻辑成立。另可给一个不依赖高阶逐标签 Wick 上界的独立证明：

设所有非负 \(h\in C_c^\infty\) 都有 \(D_h=0\)。取任意有限组实 \(f_1,\ldots,f_m\in C_c^\infty\)，并取非负紧支撑光滑 g，使 \(g\ge\max_i|f_i|\)。令
\[
Y=(\Phi(g),\Phi(f_1),\ldots,\Phi(f_m)).
\]
GKS 与正包络给这些变量所有实线性组合的亚 Gaussian 指数界，因此联合生成函数 \(F(z)=\mathbb Ee^{z\cdot Y}\) 在 \(\mathbb C^{m+1}\) 上为整函数。这里不使用错误的随机变量逐点不等式 \(|\Phi(f_i)|\le\Phi(g)\)；使用的是由有限格点相关非负性传递的指数矩上界。

对实向量 \(\lambda\) 满足
\[
\lambda_0>\sum_{i=1}^m|\lambda_i|,
\]
测试函数 \(h_\lambda=\lambda_0g+\sum_i\lambda_i f_i\) 非负且紧支撑。其第四缺陷为零，Type L 乘积于是使 \(\Phi(h_\lambda)\) 为 Gaussian。因此
\[
F(\lambda)=
\exp\!\left(\tfrac12\lambda^{\mathsf T}\operatorname{Cov}(Y)\lambda\right)
\]
在这个实开锥上成立。开锥包含实开长方体；逐坐标应用一复变量解析唯一性，将恒等式延伸到所有 \(\mathbb C^{m+1}\)。所以 Y 联合 Gaussian。

这证明任意紧支撑有限测试组的联合 Gaussian 性；再以光滑 cutoff 在 \(\mathcal S\) 中逼近，并用第 3 节共同 \(L^2\) 控制，得到全部 Schwartz 测试组的 Gaussian 性。它提供了主稿 (4.3) 必要方向的另一条完整证明，并与 Newman Theorems 8、10 的解析结构相符。

因此，实际 Ising 场极限非 Gaussian，当且仅当存在一个固定非负紧支撑光滑 g 使 \(D_g>0\)。结论不需要预先建立应力张量、径向 Hilbert 空间或精确标度维数。

## 8. 原始磁场与场规范不可混用

设原始无量纲生成函数为
\[
Z^{\rm raw}_{a,g}(h)=
\mathbb E\exp\!\left(h\sum_xg(ax)\sigma_x\right).
\]
则规范后生成函数满足
\[
M_{a,g}(z)=Z^{\rm raw}_{a,g}(s_a z).
\]
当 \(s_a>0\) 时，原始零点高度 r 与规范后高度 \(\rho\) 的关系是
\[
r=s_a\rho.
\]
因此 \(D_g>0\) 等价于相应规范后最近零点最终有界；在原始变量上需要的是 \(r=O(s_a)\)。仅有 \(r\to0\) 没有控制 \(\rho=r/s_a\)，不足以给非 Gaussian 证书。若把物理磁场乘 β 后写入 Gibbs 指数，必须先将该 β 吸收入 h；主稿现已明确此约定。

## 9. 精确脚本核查与显示式失败记录

已阅读脚本，并独立以项目要求的 uv 运行 [lee_yang.py](../check/lee_yang.py)。脚本使用有理数精确枚举四个零场铁磁模型，不含浮点拟合：

| 模型 | 配置数 | 方差 V | 第四缺陷 D |
|---|---:|---:|---:|
| 单自旋 | 2 | 1 | 2 |
| 权重 1、2、3 的三个独立自旋 | 8 | 14 | 196 |
| 非均匀铁磁方环 | 16 | \(595/37\) | \(578411/1369\) |
| 含零探针权重的四点链 | 16 | 6 | 57 |

四个模型的 4、6、8、10、12 阶缺陷均非负并满足 (3.3)，四阶均精确取 D。独立运行返回全部通过；结果保留在 [lee_yang.json](../check/lee_yang.json)。

十个重复标签同为一个零场自旋时，
\[
W_{10}-S_{10}=945-1=944.
\]
把原模型剩余六阶矩代入所审计的原显示式，得到
\[
\tfrac32\binom{10}{4}\cdot1\cdot2=630<944.
\]
本稿系数证明的正确上界则为
\[
\binom{10}{4}\,5!!\,D=6300,
\]
并没有该问题。重复点精确反例限制的是显示式的字面适用性，不是对 ADC 四维平凡性定理的反驳。

这些有限图测试验证常数、零权重处理和反例算术；不能充当规范乘积的证明，也不是三维临界非 Gaussian 性的数值证据。后两类结论的证明边界在主稿和本复核中均已保留。

## 10. 原始来源与冻结范围

直接读取的主要原始文献为：

- C. M. Newman, *Inequalities for Ising Models and Field Theories which Obey the Lee-Yang Theorem*, Commun. Math. Phys. **41**, 1–9 (1975)，[原论文 PDF](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf)。核验 Theorem 1 的非负射线、Proposition 2 的非负 Gaussian 因子与可和乘积、Theorem 3 的累积量结构、Theorems 4–5 的生成函数/矩界、Theorem 7 的零点控制，以及 Theorems 8、10 的解析 Gaussian 判据。访问日期：2026-10-07。
- 本复核所需的实际 Ising 场 law-to-moments 与共同 Schwartz 连续性，已另读并核对 [review-neighbor-moment.md](review-neighbor-moment.md)；这里没有把另一个研究单元当作权威，使用的是本单元已经逐步重证的接口。
- 混合 Wick 包络采用 [scalar-contact.md](scalar-contact.md) 第 2 节有限标签 switching 证明；本节不依赖该稿后续的连续核假设。

本记录及对主稿的两处已授权澄清可冻结。剩余原模型缺口仍是找到某个固定非负紧支撑探针，使实际预极限 \(D_{a,g}\) 有统一严格正下界，或证明等价的正确规范零点上界。Lee–Yang 定理与本记录均没有填补这一缺口。

