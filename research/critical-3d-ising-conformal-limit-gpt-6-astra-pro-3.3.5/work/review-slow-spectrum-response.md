# 局部 score 与穷尽慢谱层次：独立全文复核

日期：2026-10-08，第十一批；显示日期采用 Asia/Shanghai。审阅者：even_moment，非主稿作者 slow_spectrum。

**结论：冻结稿 SS1–SS60 在正文明确的实际输入、局部范围和量词下通过。没有发现须暂停采用的证明缺口。** 批准固定偶局部 score 的全部矩 Gaussian 定理、有限 Gram 分拆、实际正谱矩的阶乘界、全部有限局部 score 的最大预算识别，以及充分慢次数的全实尺度实现。原始场、残余场的高阶尾和实际零原子消失仍未证明；本审查不把这些范围扩大为原始非 Gaussian 共形标度极限。

## 1. 冻结版本、实际读取和采用范围

本次全文读取 [slow-spectrum-response.md](slow-spectrum-response.md) 的 **810 行、32691 字节**，逐节重建 SS1–SS60。核验冻结对象：

- Git blob：4d52eee2ad9e8e595c8a98e7dc64acbcfe6a2854；
- SHA256：ce9c6728219e0cfef7ab75e48a7beab877cd48cc4ec919636ece6d4230fc190e。

[slow-spectrum-source.json](../input/slow-spectrum-source.json) 5959 字节也已全文读取；Git blob 为 0e4b18066baf70df605f4bf155e8010905783011，SHA256 为 d524b48d24a956f4483e3d3638cdcb8af68365f80ece5f59415194c93272a062。使用 uv run 逐项核验主稿及清单全部本地输入的字节数、Git blob 和 SHA256，均与记录相同。审查期间没有修改这两份文件，也没有修改本批 EM 主稿或其来源记录。

清单固定 ref 为 41f8ddf40f30c53f0d0038459e74b143c112a009，tree 为 4deaec4b79ecf08d758077a9997df42e7159e39e。实际读取范围如下。

| 文件 | 固定 blob | 本次采用范围 |
|---|---|---|
| [contact-law-response.md](contact-law-response.md) | ff79a636fa5fb57c1a63c753815257caec1d3ca5 | 全文 DR1–DR47，重算局部生成元、谱测度及耗散衰减接口；没有仅据 DR 摘要批准 SS |
| [review-contact-law-response.md](review-contact-law-response.md) | 010ad9d7556d3c646b37a40ba8a3ff0b4c47ffce | 全文，特别是 §8.1 的零动量与大时间极限区分 |
| [even-local-mixing.md](even-local-mixing.md) | 5ee7447e324562e6ad079860b3a785d79717f777 | 全文 EL1–EL10；SS 实际使用固定偶 cylinder 的协方差及加权标准差 \(N^{-1}\) |
| [review-even-local-mixing.md](review-even-local-mixing.md) | 1bd118ad95a651d3a552a23cbc2637c2ce32a408 | 全文，核对 finite-graph switching 到指定临界自由态的有限求和传递范围 |
| [symmetric-contact.md](symmetric-contact.md) | a9b34f065952dd8a0e3788cee346935586a7cc1f | 读取 1–140、535–581 行；采用已经独审的 SC2–SC3/HQ 和普通二阶预算，不宣称在本审查中重新认证整条历史谱证明 |

本单元 ENTRY 与完整题面此前已全文读取，本次再次核验所列版本。没有采用本批新 peer 定理。EL 的原始文献链作为本单元已复核接口使用，没有把本次未重新浏览的原始论文称为重新认证。下述 score、矩、稠密性和慢对角的关键推理均在本审查中独立重建。

## 2. 精确 score 接触与算子域

### 2.1 应检查原势的翻转支撑

对局部 \(\psi\)，令 \(S=\operatorname{supp}\psi\)。只有 \(x\in S\) 的 \(h_x\psi\) 非零，因此 \(H\psi\) 局部，支撑最多扩张一层。若 \(A\) 不依赖 \(S\) 内自旋，则

\[
 \langle H\psi,A\rangle
 =\frac12\sum_{x\in S}\mathbb E[r_x\delta_x\psi\,\delta_x A]=0.
 \tag{RSS1}
\]

这是 SS6 的实际 DLR/Dirichlet 消去，不要求 \(A\) 与扩张后的 \(\operatorname{supp}H\psi\) 不交。等价地，\(\mathbb E[H\psi\mid\sigma_{S^c}]=0\)。令 \(A=1\) 得 score 均值零；令 \(A=\tau_y\phi\) 或 \(\tau_yH\phi\)，即分别得到原势支撑不交时的精确交叉消去和 score–score 有限程普通协方差。

SS8 的无限 Schwartz 源也在所需算子域内。除形式闭性外，可以直接使用更强的闭图论证：对固定 \(N,j\)，有限源截断 \(U_R\) 满足

\[
 H^jU_R=N^{-3/2}\sum_{z\in\Lambda_R} f(z/N)\tau_zH^j\psi.
\]

由于 \(H^j\psi\) 是固定有界 cylinder，源系数绝对可和，右端和 \(U_R\) 都在一致范数、从而在 \(L^2\) 中收敛。逐次使用 \(H\) 的闭性便得到所有有限 \(j\) 的等式。主稿 SS28 后已明确给出这个闭图接口。因此不存在只由形式域闭性误推生成元等式的问题。

对 \(e^{tS_N}\)、\(e^{itS_N}\)、固定幂 \(S_N^k\) 的积分分部，固定 \(N\) 时这些函数有界，有限翻转平方和由 \(S_N\) 的对应界控制。先截断源再传递即可，无须假定原势场的高阶矩一致有界。

### 2.2 翻转 Taylor 及偶局部自平均

重算 SS11：固定局部势的每个翻转差只含有限个 \(z-x\)。将 \(f(z/N)\) 换成 \(f(x/N)\) 的误差为

\[
 C_\psi N^{-1}p(f)(1+|x|/N)^{-8},
\]

再乘原 \(N^{-3/2}\) 得 \(N^{-5/2}\)。两个翻转差乘积求和的交叉误差为 \(N^3N^{-4}=N^{-1}\)，且对配置一致。单点主系数 \(r_0a_\psi a_\phi\) 对偶 \(\psi,\phi\) 确为固定偶局部函数：单点翻转与全局翻转交换，热浴速率为偶函数。

EL7 的加权双和给主随机项方差 \(O(N^{-2})\)，所以 SS12 的标准差是 \(O(N^{-1})\)。同一有限支撑计算给 SS13 的绝对翻转乘积和与最大跳幅。所有常数都允许依赖固定势；没有把这一界直接用于增长次数。

## 3. 静态 Stein、实 mgf 和全部矩

### 3.1 不需要随机接触逐点非负

写 \(U=U_N^\psi(f)\)、\(S=HU\)。有限翻转恒等式给

\[
 \mathbb E[S e^{itS}]
 =\frac12\sum_x\mathbb E\left[r_x\delta_xU\,e^{itS}
                  (e^{it\delta_xS}-1)\right].
\]

线性项是 \(it\,\mathbb E[\Gamma e^{itS}]\)，\(\Gamma=\frac12\sum r_x\delta_xU\delta_xS\)。SS12 将其替换为 \(itv\,\mathbb E e^{itS}\)，误差 \(O(N^{-1})\)。二次以上余项至多

\[
 C_t\sup_x|\delta_xS|
          \sum_x\mathbb E[r_x|\delta_xU\delta_xS|]
 =O(N^{-3/2}).
\]

因此特征函数满足正确符号的 Gaussian 微分方程：若 \(\chi_N(t)=\mathbb E e^{itS}\)，则 \(\chi_N'(t)+tv\chi_N(t)=O_t(N^{-1})\)。固定区间积分给 SS15–SS16。

实指数没有使用 \(\Gamma\ge0\)。直接取绝对值并使用 SS13 的确定界，得到

\[
 |M_N'(t)|
 \le |t|e^{|t|\sup|\delta S|}
       \mathbb E\left[e^{tS}
          \frac12\sum_xr_x|\delta_xU\delta_xS|\right]
 \le C_\psi p(f)^2|t|e^{C_\psi p(f)|t|N^{-3/2}}M_N(t).
 \tag{RSS2}
\]

正函数 \(M_N\) 的对数从 0 积分；对负 \(t\) 也由绝对导数界处理，恰给 SS17。固定 \(N\) 时 mgf 有限来自 score 的有界性，统一界则来自 RSS2；没有用一个尚未证明的统一 mgf 来证明自身。所得所有固定 score 矩一致可积。

### 3.2 \(p(f)^k\) 的统一齐次控制

SS18 的共同半范数可以这样显式核验。先令 \(p(f)\le1\)，由 SS17 在 \(t=\pm1\) 的统一界获得每个固定阶矩的统一常数。积分分部展开

\[
 \mathbb ES^k
 =\frac12\sum_x\sum_{j=1}^{k-1}
     {k-1\choose j}
     \mathbb E[r_x\delta_xU\,S^{k-1-j}(\delta_xS)^j].
\]

其中 \(j=1\) 为 \((k-1)\mathbb E[\Gamma S^{k-2}]\)。SS12 与 Cauchy–Schwarz 控制其误差；每个 \(j\ge2\) 项由最大翻转幅至少多给 \(N^{-3/2}\)。以 \(k\) 归纳得到 Gaussian 矩递推及 \(C_{\psi,k}N^{-1}\) 误差。一般 \(f\) 再用 \(S(f)=p(f)S(f/p(f))\)；\(p(f)=0\) 时 \(f=0\)。因此确实是 \(p(f)^k\)，不存在由 mgf 直接估计产生的非齐次指数常数。

不同局部势和不同 profile 的有限线性组合仍是同一类 \(HU\)。实极化给全部 Schwartz 混合矩。这里只证明 score 场的全部矩，不向 \(U\)、原 \(F_N\) 或 residual 传递高阶矩。

## 4. 有限 Gram 投影及联合独立性

实际协方差块矩阵半正定，故 \(v\perp\ker G\)，即 \(v\in\operatorname{Ran}G\)。这保证奇异情形也有 \(Gc=v\)，且

\[
 c^{\mathsf T}Gc=c^{\mathsf T}v=v^{\mathsf T}G^\dagger v
 =\tau_{\rm loc}.
\]

二阶 SS21 由预极限内积直接推出，不经过未知 residual law。为检查 SS22，记 \(\xi=q-H\psi_c\)。所有交叉接触均为

\[
 \mathfrak b(\psi_i,\xi)
 =v_i-(Gc)_i=0.
 \tag{RSS3}
\]

在 score/residual 联合相位中应用积分分部。相位的翻转幅仍是 \(O(N^{-3/2})\)，因为此时 \(\xi\) 也是固定有界偶 cylinder。一次项只留下 score 的确定 Gram 协方差，RSS3 对 residual 的一次项为零；随机误差全部由 SS12 控制。沿 score 参数的射线解一维微分方程，初值就是 residual 自己的特征函数，给出 SS22 的乘积分解。

该步骤没有对 residual 的绝对值或高阶幂作估计；其指数相位模为一。因此批准的是沿任意 residual law 子列的独立 Gaussian 因子，不要求先知道原场高阶矩。对多项式向量 score，SS33 的完整极化矩阵保证不同方向之间也满足 RSS3，不能只用同一方向的标量等式；主稿已给足这个输入。

## 5. 有序更新词、阶乘常数与实际谱矩

每个 \(h_x\) 的 sup 范数算子界为 2。一个长度 \(j\) 的非零词，每一步只能在当前依赖集合内选更新点，集合大小至多 \(s_0+6j\)。因此逐词绝对范数和确实满足

\[
 A_j\le2^j\|q\|_\infty\prod_{\ell=0}^{j-1}(s_0+6\ell).
\]

该估计按每个词的集合计数，不把所有词的并支撑球体积再次带进乘积。对每个词作平移翻转和只有至多 \(s_0+6j\) 个非零位置，每个差付因子 2，给 SS25。

用 \(\|a_q\|_\infty\le2s_0\|q\|_\infty\)、\(r_0\le1\)，独立重算得

\[
 \begin{aligned}
 |\mathfrak b(q,H^{n-1}q)|
 &\le \frac12(2s_0\|q\|_\infty)
       \left[2(s_0+6(n-1))A_{n-1}\right]\\
 &\le s_0\|q\|_\infty^2\,2^n
            \prod_{\ell=0}^{n-1}(s_0+6\ell).
 \end{aligned}
 \tag{RSS4}
\]

这里 \(s_0=7\)，逐因子有 \(2(7+6\ell)\le14(\ell+1)\)。故 SS29 的常数 **\(7\|q\|_\infty^2\,14^n n!\)** 无漏因子。

SS27 是有限支撑卷积的 Young 界；应用于翻转向量后，预极限谱矩也有相应统一界，常数只多 Schwartz 采样的统一 \(\ell^2\) 预算。对每个固定 \(n\)，SS28 的局部 Taylor 极限给 \(m_n\)。再使用第 \(n+1\) 矩，\(\lambda>R\) 上有 \(\lambda^n\le R^{-1}\lambda^{n+1}\)，所以不能保留任何第 \(n\) 矩高频尾损失。与 DR 的实际弱谱收敛合并，才得到 SS30。

正性由 \(H\ge0\) 的预极限二次型给出。指数矩逐项计算为

\[
 \int e^{\lambda/28}\nu(d\lambda)
 =\kappa+\sum_{n\ge1}\frac{m_n}{28^n n!}
 \le\kappa+7\|q\|_\infty^2\sum_{n\ge1}2^{-n}
 =\kappa+7\|q\|_\infty^2.
\]

因而 SS31、\(b(0)=2m_1\)、\(b'(0)=-4m_2\) 都合法。有限能量给 \(m_1>0\)，再由 \((\int\lambda\,d\nu)^2\le\kappa\int\lambda^2\,d\nu\) 得 \(m_2>0\)，第一层 SS37 的分母合法。

立方置换在 \(\operatorname{Ran}P\) 上的标准实二维表示，其交换子代数为标量；加上 \(P\) 约束，局部平坦矩阵确为 \(m_nP\)。故各单位方向使用同一个实际矩序列。

## 6. 稠密性、零原子与全部固定局部 score 的上界

### 6.1 应使用 \(\lambda^2\nu\)，而不是忽略零点

\(\widehat\nu=\lambda^2\nu\) 有严格正的指数矩。若 \(g\in L^2(\widehat\nu)\) 与全部多项式正交，Cauchy–Schwarz 使有符号测度 \(g\,d\widehat\nu\) 具有较小的双侧指数矩。它的 Fourier–Laplace 变换在连通条带解析，原点全部导数为零，故整个条带为零。有限测度 Fourier 唯一性可由与 Gaussian 核卷积后再取近似恒等核直接验证；于是 \(g=0\)。这证明所需多项式稠密性。

为从 SS38 精确推出 SS39，对任意 \(f\in L^2(\nu)\) 且原子意义下 \(f(0)=0\)，应把 \(f/\lambda\) 视为 \(L^2(\widehat\nu)\) 元素：

\[
 \|f/\lambda\|_{L^2(\widehat\nu)}^2
 =\int_{\lambda>0}|f|^2\,d\nu.
\]

由多项式逼近 \(f/\lambda\)，即由正幂多项式逼近 \(f\)。反向包含关系由每个正幂在零原子上恰为零给出。特别地，取 \(f=1_{(0,\infty)}\) 得 SS38，并保留 \(1_{\{0\}}\) 的完整方向。

Gram 的 Moore–Penrose 解正是常数 1 到 \(\operatorname{span}\{\lambda,\ldots,\lambda^d\}\) 的正交投影。故 SS40–SS41 成立，\(\tau_d\uparrow\tau_\infty\) 而没有推出 \(q_\infty=0\)。SS45 对任意明确系数都成立；SS46 用逐项绝对误差给安全上界，不依赖病态 Gram 矩阵的稳定求逆。

### 6.2 最大性没有暗中要求混合内积极限

对任意 §3 所定义的固定有限局部 score 线性组合 \(S_N=HU_N\)，其原势能量由 SS13 一致有界，即使 \(\operatorname{Var}U_N\) 增长也无妨。对每个固定 \(T\)，

\[
 |\langle P_TF_N,S_N\rangle|
 \le\mathcal E(P_TF_N,P_TF_N)^{1/2}
       \mathcal E(U_N,U_N)^{1/2}.
\]

先取 \(N\) 上极限，DR22 给第一项极限 \(b(T)/2\)；随后 \(T\to\infty\) 时它趋零。对 \((I-P_T)F_N\) 的普通 Cauchy–Schwarz 因而给

\[
 |v|\le\sqrt{\tau_\infty g}.
\]

不必假定 \(\langle P_TF_N,S_N\rangle\) 有独立极限。最优投影满足 \(v=g=\tau_{\rm loc}\)，所以所有固定有限偶局部 score 家族的强度不超过 \(\tau_\infty\)；多项式家族给相反的上确界，SS44 通过。

该“最大”限定在正文定义的局部 score 抽取类和同一个动态预算内，不是所有可能 Gaussian 因子或所有可能慢变量的分类定理。\(q_\infty\) 内仍可能有慢 Gaussian 部分。

## 7. 共同 Schwartz 半范数与全部实 \(N\) 的慢次数

SS50 的固定层常数可统一于同一个 \(p=p_{8,1}\)。一方面 SS18 已有此版本；另一方面 SS22 中参数数目、参数范围和 \(p\)-单位球上的确定翻转及 EL 自平均界都是显式有限常数，不需要在一个不紧无穷族上随意取上确界。

选择 \(A_d\) 覆盖较低层、阶数不超过 \(2d\) 的矩常数及固定层所有协方差、特征函数误差，令 \(N_d\ge dA_d,e^d\)。于是活动层 \(d=d_N\) 满足 \(A_d/N\le1/d\)，且任意固定矩阶最后都进入清单。固定层 Gaussian 方差 \(\tau_d\le\kappa\) 给

\[
 \mathbb E|D_N(h)|^2
 \le\kappa\|Ph\|_2^2+C p(h)^2
\]

对全部实 \(N\ge1\) 一致成立；初始 \(d_N=0\) 的自然约定为 \(P_0=0\)。因为阈值之后的估计原本对全部实 \(N\) 有效，未抽取一条格距网格子序列。

强 \(\mathcal S'\) 紧性也可具体化。令 \(\mathcal H=1-\Delta+|x|^2\)，标准局部 Sobolev 与有限次 Hermite 升降估计给，例如

\[
 p_{8,1}(f)\le C\|\mathcal H^6f\|_2.
\]

对 Hermite 基 \(e_\alpha\)，因此 \(p(e_\alpha)\le C\lambda_\alpha^6\)。在三维，\(\sum_\alpha\lambda_\alpha^{-4}<\infty\)，故二阶预算给

\[
 \sup_N\mathbb E\|D_N\|_{\mathsf H^{-8}}^2<\infty.
\]

这里 \(\|X\|_{\mathsf H^{-s}}^2=\sum_\alpha\lambda_\alpha^{-2s}|X(e_\alpha)|^2\)。\(\mathsf H^{-8}\) 的球在 \(\mathsf H^{-9}\) 中紧，后者连续注入强 \(\mathcal S'\)。同样处理原 \(F_N\) 及差 \(R_N\)。这里的整数阶只是一个足够粗的显式选择，未使用仅有限测试控制推出强紧性的错误捷径。

极化和共同 \(p\) 的齐次矩界使 SS52 对所有有限 Schwartz 混合矩成立。特征函数清单同样给 SS53；SS54 的预极限二阶等式直接由固定层交叉协方差与慢阈值传递。未知 residual 的极限二阶矩仍只有不等式，主稿没有未经 UI 写成等号。

## 8. 精确 OS-null、磁化联合独立和剩余慢性

### 8.1 空间间隙与严格局部性

每个 \(H^{i-1}Q\) 的依赖半径至多按 \(i\) 线性增长；系数大小不改变支撑。紧支正物理间隙源在 \(d_N\le\log N=o(N)\) 时，充分大的每个实 \(N\) 都使原势的翻转支撑与反射后的 score 支撑不交。因此 RSS1 精确给 SS47–SS48。对负侧 bounded 可测 \(A_N\)，可由只依赖有限负侧自旋的条件期望在 \(L^2\) 中逼近，没有产生其支撑体积因子。

反射不变性还使两个交叉项 \(\mathbb E[D\theta F]\)、\(\mathbb E[F\theta D]\) 同时为零，故 SS49 的 OS 等式成立。实际 \(D\) 已经是正侧 cylinder，无须仿照旧动态实现先做准局域冻结。这里批准的都是固定正间隙下的线性与平方配对；没有推广为有限实倾斜的源等价，也没有改善原应力预算。

### 8.2 磁化相位不需要高阶展开

设 \(X\) 为原 score/residual 相位，加入 \(t\Phi_N\) 后，可以先精确拆成

\[
 e^{i\delta(X+t\Phi_N)}-1
 =(e^{i\delta X}-1)
  +e^{i\delta X}(e^{it\delta\Phi_N}-1).
\]

第二项只用 \(|e^{it\delta\Phi_N}-1|\le|t|\,|\delta\Phi_N|\)。Dirichlet Cauchy–Schwarz 给额外误差

\[
 C|t|\sqrt{\mathcal E(U_{N,d},U_{N,d})
                  \mathcal E(\Phi_N,\Phi_N)}
 \le C_{f,h,t}\sqrt{B_d\rho_N},
\]

恰为 SS56。不需要原磁化场的高阶矩、一致二阶矩或联合极限已经存在。先给定 \(\rho_N=N^3\lambda_N^2\to0\)，再将各层阈值提高到对所有 \(N\ge N_d\) 有 \(B_d\rho_N\le d^{-2}\)，才取得 SS57；进一步放慢应同时覆盖较低层。正文的量词正确。

### 8.3 固定时滞的慢性与能量不是同一结论

固定 \(d,s\) 时，平稳性与谱定理给 SS58 的被积函数

\[
 2(1-e^{-s\lambda})|1-P_d(\lambda)|^2.
\]

高于其多项式阶数的一阶谱矩控制高频尾，故可传固定层极限。随后 \(d\to\infty\) 时，\(1-P_d\to1_{\{0\}}\) 于 \(L^2(\nu)\)，而 \(1-e^{-s\lambda}\) 在零点消失且有界，右端趋零。将整数时滞和可数稠密测试加入慢阈值后，谱单调性控制所有固定实 \(s>0\)，共同二阶半范数扩展到所有 Schwartz 测试。这个进一步放慢可与前面全部矩、磁化选择及局部性同时实施。

此论证不控制额外的 \(\lambda\) 权，不能自动写 \(\mathcal E(R_N,R_N)\to0\)。主稿对此保留了正确限制。

## 9. 失败记录、可采用结论及编辑建议

本次没有找到实际模型内的反例或需要撤回的 SS 结论。以下未完成项仍需保留：

1. 正谱矩的阶乘界及多项式穷尽性没有排除 \(q_\infty>0\)。两原子校准可取满足粗矩常数的小正 \(a\)，保留零原子同时满足全部已用谱结构；它只是逻辑校准，不是 Ising 反例。
2. 有限块条件 Poincaré 只控制刷新创新，未估计 SS60 的外部条件预测方差。不能用表面积/体积比例或单个线性协方差代替整个条件投影范数。
3. 抽取场 \(D_N\) 的全部固定矩不传给原 \(F_N\) 或 residual。即使另证 \(q_\infty=0\)，本稿也只自动给 raw law、全部二阶矩及平方 UI；更高 raw 矩仍需残余尾控制。
4. score 是实际局部复合源，其精确分离零配对不把它变为同一个最近邻物理耦合源，不给有界源成本、非零应力幅度或有限 tilt 等价。
5. 最大性只认证 SS44 指定的有限偶局部 score 家族；本稿不分类零原子内的 law，更未解决完整题面的非 Gaussian 共形全极限。

**没有必须修订才能采用的数学位置。** 如需让后续读者更容易复核，可作以下非阻断的文字补充；本审查没有直接修改主稿：

- §2.1、第 107 行：在“形式域闭性”旁加入本审查 §2.1 的有限源一致收敛和生成元闭图一句；主稿 SS28 后已有该依据。
- §5.1、SS38 到 SS39（约第 447–470 行）：补写一般 \(f/\lambda\in L^2(\lambda^2\nu)\) 的等距关系，使“逼近 1”到“整个子空间稠密”的一步完全显式。
- §7.1、SS51（约第 614–620 行）：显式约定 \(P_0=0\)，只涉及有界初始尺度。
- §7.1、强紧性段（约第 637–639 行）：可引用本审查 §7 的一个具体 Hermite 阶数，避免共同半范数的作用被误读为只对有限测试作对角。

在上述边界内，SS 的新增结果是一个实际、可接续的原配置 Gaussian 接触构造；通过判定来自完整重算，而非由旧动态定理或作者摘要直接推定。原始题面保持不变。
