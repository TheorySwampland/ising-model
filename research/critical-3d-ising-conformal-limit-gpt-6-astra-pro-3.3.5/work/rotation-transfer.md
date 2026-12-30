# 连续旋转的独立重建与既有场极限转移

日期：2026-10-07。第八批；本稿由旋转分支独立重建，所有改动限于本 unit。固定源快照为
[f245ef496b4de1c8fba44871c6b1f1f2afa9163c](https://github.com/TheorySwampland/ising-model/commit/f245ef496b4de1c8fba44871c6b1f1f2afa9163c)。
这是对 peer 连续旋转链的复用、范围核对与本 unit 原题接口证明；没有主张该谱方法或 all-tangent 结论的优先权。

## 1. 结论、条件与来源边界

**审查结论。** 下述证明重建了完整多项式坐标谱锥、规范自伴点插入、对小热余量一致的实点向量谱尾、有界谱截止的复有序产品以及角频归纳。未发现使该链失效的缺口。特别处理了两侧 Cauchy 延拓、正规 OS 空间的来源、点插入不变域、截止误差的实端点位置和 \(t\)-一致阈值；没有仅凭已有 review 标记批准。

可接入的陈述分为两层。

**定理 R1（实际块规范类）。** 固定题面的临界零场最近邻自由态，置
\[
 Q_N=[-N,N]^3\cap\mathbb Z^3,\qquad
 \Gamma_N^2=\mathbb E\Big(\sum_{x\in Q_N}\sigma_x\Big)^2,\qquad
 Z_N(f)=\Gamma_N^{-1}\sum_x\sigma_x f(x/N).
 \tag{R1}
\]
此族在强 \(\mathcal S'\) 中紧，其每个 law 子极限非零、有全部 Schwartz 矩且矩确定。每个子极限的规律在全部 Euclidean 等距变换下不变，并对每个仿射平面满足完整多项式反射正性。无须固定幂上界、Riesz 二点识别、场 law 唯一性、径向协方差预设或临界第四缺陷正下界。

**定理 R2（给定 law 子列的转移）。** 更一般，令 \(a_j\downarrow0\)、\(b_j>0\)，且
\[
 \Psi_j(f)=b_j\sum_x\sigma_x f(a_jx)
       \ \Longrightarrow\ \Psi\quad\hbox{于强 }\mathcal S'.
 \tag{R2}
\]
则 \(\Psi\) 的规律同样 Euclidean 不变，并具有全部仿射平面的多项式 RP。零极限包括在内。特别取
\(b_j=c\,a_j^{3-\Delta}\)，便适用于本 unit 每条已经存在的指定固定幂 law 子列。没有由 R2 宣称这样的非零 law 子列已经存在。

同样，对任一给定 Schwartz 测试元组，(R1) 全序列的旋转矩缺陷对 \(SO(3)\) 一致趋零；(R2) 的缺陷沿那条指定子列一致趋零。固定测试的无穷小旋转矩缺陷也趋零。第 10 节给精确量词。

### 1.1 完整读取的 peer 主稿

以下四篇均按上述固定 ref 读取全文，缓存位于临时来源目录；链接固定到该 ref。

| 文件 | blob SHA | 本次使用范围 |
|---|---|---|
| [3.3.4 rotation-audit.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/rotation-audit.md) | 34e0a5971969d937d6b81ad37b149f3a8637893c | 全文；逐项重建，不以结论标签代替证明 |
| [plain axial-cone-tangent-rotation.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/axial-cone-tangent-rotation.md) | b370be55b0198bf6c3e97caa23de5a71c0ee1732 | 全文；坐标锥和非径向包络的实际输入 |
| [plain spectral-cutoff-rotation.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/spectral-cutoff-rotation.md) | 027f531fbceedafe7ca8b237771f5adda3f7d74e | 全文；有界截止、Gram 与两中点角增长 |
| [plain logarithmic-chain-insertions.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/logarithmic-chain-insertions.md) | 68791e018086884be73a199ef2f893697bfe8acb | 全文；点域、本质自伴及 Coulomb 尾下不有界反例 |

peer rotation-audit 的关键新增来自
[dbc7941005a86ce988657042660e4ed1d69f283f](https://github.com/TheorySwampland/ising-model/commit/dbc7941005a86ce988657042660e4ed1d69f283f)；
它原来引用三篇主稿的 3697dfc 快照。本次直接读取更新后的固定 ref 并记录实际 blob，未将更早档案链整体认证。

本 unit 的
[normal-extension.md](normal-extension.md) 与
[review-normal-extension.md](review-normal-extension.md)
提供已经独立复核的全部 \(\operatorname{Conf}_n\) 解析证明。
[contact-transfer.md](contact-transfer.md)
提供一般规范下的完整配对接触分解及正规 OS 酉接口；第 5 节再次列出旋转链实际使用的代数内容。
既有 [lee-yang-certificate.md](lee-yang-certificate.md) 和
[power-tightness.md](power-tightness.md) 提供普通 Wick、正包络矩控制与强 law/矩接口。
本稿没有使用已撤回的 actual-spectator ADC 高阶上界。

## 2. 实际块规范的输入

### 2.1 强紧性和全矩不需要假定幂律

每个 \(Z_N\) 是实随机温和分布。将 \(\mathbb Z^3\) 按边长 \(N\) 的立方块划分；
每块的未加权磁化方差不超过 \(\Gamma_N^2\)，因为它是 \(Q_N\) 的一个平移子集且 \(G\ge0\)。
若 \(s_m(f)\) 是 \(f\) 在第 \(m\) 个物理单位立方块上的上确界，则普通 \(L^2\) 三角不等式给
\[
 \|Z_N(f)\|_2
 \le\sum_{m\in\mathbb Z^3}s_m(f)
 \le C\,p_4(f),\qquad
 p_4(f)=\sup_x(1+|x|)^4|f(x)|.
 \tag{R3}
\]
格块边界只改变固定常数。这一入口不依赖滑动尺度 susceptibility 比较。

有限标记 Wick 上界、绝对值正包络及自由态极限给
\[
 \mathbb E|Z_N(f)|^{2r}
 \le (2r-1)!!\,C^{2r}p_4(f)^{2r}.
 \tag{R4}
\]
先对有限和成立，再以绝对可和权和相同 \(L^2\) 界取极限。混合矩由 Hölder 及多线性得到共同 Schwartz 半范数界。
因此特征泛函满足
\[
 |\mathbb Ee^{iZ_N(f)}-\mathbb Ee^{iZ_N(g)}|
 \le C p_4(f-g).
 \tag{R5}
\]
Biermé–Durieu–Wang 的 Lemma 5.2 与 Theorem 5.1 适用于强 \(\mathcal S'\) 拓扑，给紧性和所需的子列提取；不是仅有有限维分布紧性。

取非负紧支光滑 \(h\)，在 \([-1,1]^3\) 上等于一，则
\(\mathbb EZ_N(h)^2\ge1\)。上界 (R4) 保证二阶一致可积，故每个 law 子极限非零。
沿任何指定 law 子列，全部固定 Schwartz 混合矩由 (R4) 一致可积而收敛。对任意实线性组合，
\[
 \mathbb E e^{t|Z(f)|}
 \le 2\exp\!\big(C^2t^2p_4(f)^2/2\big),
 \tag{R6}
\]
可先用 \(\cosh\) 的非负级数及 (R4) 再取极限，所以极限的全部有限维 law 由矩确定，特征泛函也由这些矩确定。

### 2.2 原生平面 RP 与实际二点包络

坐标和 \(e_i\pm e_j\) 法向的穿点平面均将最近邻图分成两侧，任一边的整数法向层号变化至多一，故不存在不遇固定平面顶点而跨越两开半空间的边。在反射对称有限自由域中，给定平面自旋后，两半条件独立且互为反射。完整复多项式的反射期望是一个条件均值绝对平方的期望。对称自由域穷尽、固定有限偶矩的 GKS 单调极限和 (R4) 把它传到同一临界自由态及同一场 law 子极限。此处不借用临界 Gibbs 态唯一性。平移与立方对称用格点平移近似和 (R3) 传递。

写
\[
 G(x)=\mathbb E\sigma_0\sigma_x,\quad q(r)=G(re_1),\quad
 \chi_N=\sum_{x\in Q_N}G(x).
\]
ADC v4 的 Proposition 5.1 和 Theorem 5.6 给
\[
 q(|x|_1)\le G(x)\le q(|x|_\infty),\quad q\text{ 单调不增},
 \qquad \frac{\chi_M}{M^2}\le C\frac{\chi_N}{N^2}
 \quad(M\ge N\ge1).
 \tag{R7}
\]
后一个源定理明确包括 \(d>2,\ \beta\le\beta_c\)；本模型固定的 \(\beta_c^{-1}\) 吸收到常数。
配对锚点计数给
\[
 (N+1)^3\chi_N\le\Gamma_N^2
 \le(2N+1)^3\chi_{2N}\le C N^3\chi_N.
 \tag{R8}
\]
又在 \(|y|_1\le r\) 的小立方体上 \(G(y)\ge q(r)\)，故
\(q(r)\le C\chi_r/r^3\)。因此，对 \(m=|x|_\infty\ge1\)，
\[
 \frac{N^6G(x)}{\Gamma_N^2}\le
 C\begin{cases}
 (N/m)^3,&m\le N,\\
 N/m,&m\ge N.
 \end{cases}
 \tag{R9}
\]

这里只需要一个加法梯度界，不使用可疑的二点相对梯度比。固定横坐标，令
\(v_j=G(j,x_\perp)\)、\(w_j=q(j)+v_j\)。
原生正转移的横向两点测试使 \(w_j=\int e^{-js}\,d\mu(s)\)，\(\mu\ge0\)。
由
\[
 e^{-js}(1-e^{-s})
 \le (2/j)e^{-\lfloor j/2\rfloor s},\qquad
 0\le v_j-v_{j+1}\le w_j-w_{j+1},
\]
及 \(v_j\le q(j)\)，得到
\[
 0\le v_j-v_{j+1}\le\frac4j q(\lfloor j/2\rfloor).
 \tag{R10}
\]
若 \(x_1=n=|x|_\infty\ge2\)，两个对角反射依次把
\(x-e_1\) 送到 \(x+e_i\)、再送到 \(x+e_1\)。原点和反射前的点始终在同侧；
平面经过原点时以对称性处理等号。另一个符号同理，故
\[
 G(x-e_1)\ge G(x\pm e_i)\ge G(x+e_1),\qquad
 |G(x\pm e_i)-G(x)|\le\frac{16}{n}q(\lfloor n/4\rfloor).
 \tag{R11}
\]
本 unit 的 [two-point-upgrade.md](two-point-upgrade.md) 已重建同一加法路线；
上面的代入说明其不需要固定幂规范。

(R9)—(R11) 给 \(N^6G/\Gamma_N^2\) 在每个固定离原点物理环带上的一致有界、等度 Lipschitz 插值。
正差分测度
\[
 \mu_N=\frac{N^3}{\Gamma_N^2}\sum_xG(x)\delta_{x/N}
\]
在每个紧集上质量一致有界。沿给定场 law 子列，任何 vague 子极限必须给该 law 的同一二点分布；
离原点插值识别其密度，因此
\[
 \mu=b\delta_0+k(x)\,dx,\qquad b\ge0,\quad k\ge0,\quad
 k\in L^1_{\rm loc},\quad k\text{ 在 }x\ne0\text{ 局部 Lipschitz},
 \tag{R12}
\]
并有
\[
 k(x)\le A E(|x|),\qquad
 E(r)=\begin{cases}r^{-3},&0<r\le1,\\r^{-1},&r\ge1.\end{cases}
 \tag{R13}
\]
实际 \(k\) 的局部可积性来自有限正测度质量，绝不是由不可积的 \(r^{-3}\) 大界推出。
这里没有预设径向性。

### 2.3 全部离对角连续性可沿同一子列取得

本 unit 第七批 normal-extension 的转移估计、Wick 范数界和格点分部求和，除建立二点环带界的入口外，并不使用固定幂系数的特定表达。
把每个点的系数 \(c a^{-\Delta}\) 替换为 \(N^3/\Gamma_N\)，把格距替换为 \(N^{-1}\)：
(R9) 提供完全相同的固定环带界，(R4) 提供全部矩分布和共同半范数。
每个阶数的反射范数由二点 Wick 配对抵消规范系数；差商仍是 \(N^m\Delta^m\)。
故同一原生严格分组方向的阶乘界、投影秩亏处的解析传播和整数路径论证逐步适用。

因此每个 \(S_n\) 在完整 \(\operatorname{Conf}_n(\mathbb R^3)\) 上有唯一实解析代表，并且原格点点核在该指定子列上局部一致收敛。下文只需其连续性。这个一般规范接口没有引入新的候选 hierarchy，也没有另抽一个与原 law 不相容的高点子列。

## 3. 有界 Hankel 引理与完整 OS 平移

本节以及下一节先在完整随机场的多项式 OS 空间工作，尚未去接触。

设矩阵函数 \(F:[0,\infty)\to M_r(\mathbb C)\) 连续有界，且核 \(F(s+t)\) 为正核。
取核的 GNS 向量 \(e_{s,i}\)，形式平移 \(T_a e_{s,i}=e_{s+a,i}\)。
对有限组合 \(v\)，
\[
 g_v(a)=\|T_av\|^2,\qquad
 g_v(a)^2\le g_v(0)g_v(2a).
 \tag{R14}
\]
由于 \(F\) 有界，\(g_v(a)\) 关于 \(a\) 有一个依赖 \(v\) 的有限上界。
若 \(g_v(0)=0\)，(R14) 先给零空间下降；否则迭代并取 \(2^{-j}\) 次幂得到
\(g_v(a)\le g_v(0)\)。所以 \(T_a\) 为对称收缩，且
\(T_a=T_{a/2}^2\ge0\)。核连续给强连续，遂
\[
 T_a=e^{-aH},\quad H\ge0,\qquad
 F(t)=\int_{[0,\infty)}e^{-tE}\,dM(E)
 \tag{R15}
\]
其中 \(M\) 为有限正矩阵测度。这是自含证明；没有预先要求 \(F(|t|)\) 在整实线上普通正定。
Neeb–Olafsson Proposition 3.1 单独带有整线正定前提，其 Remark 3.2(b) 明确覆盖上述有界半群核范围；不应漏读后者。

对完整场的固定多项式 \(B\)，同样用
\[
 \|\tau_{tn}B\|_{\rm OS}^2
 =L((\Theta B)\tau_{2tn}B)\le \mathbb E|B|^2
\]
和 (R14) 得正时间平移收缩。这里的普通 \(L^2\) 上界依赖固定 \(B\)，没有 OS 单位球一致界。
测试矩连续给强连续。横向平移是强连续酉群，并与此半群强交换；
其联合谱记为 \((H,P_1,P_2)\)。这作用于整个多项式 OS 完备空间，不局限于一次场子空间。

## 4. 完整多项式坐标谱锥

### 4.1 轨道标签不能删除

取紧支多项式 \(B\)，所有支持位于半径 \(R\) 球内，取完整有限立方轨道 \(B_g\)。
置
\[
 C_B(x)_{gh}=\mathbb E[\overline{B_g}\,\tau_xB_h].
 \tag{R16}
\]
普通 Cauchy–Schwarz 给有界连续性。
若 \(n\) 是一个原生镜面法向，\(U_n\) 是轨道上的反射置换，则
\[
 C_B(\theta_nx)=U_n C_B(x)U_n.
\]
对 \(A>2R\)，平移后的正半空间轨道向量给正联合矩阵谱测度
\[
 U_nC_B((A+t)n+y)
  =\int e^{-tE+ip\cdot y}\,dM_{B,A}(E,p),\qquad E\ge0.
 \tag{R17}
\]
\(U_n\) 在左侧；它不必和谱矩阵交换。此处从未识别不同时间方向的 OS 空间。

### 4.2 Yukawa 正则与两支 Cauchy 变换

乘以 \(G_m(x)=e^{-m|x|}/(4\pi|x|)\)，\(m>0\)。
有界的 \(C_B\) 使 \(C_BG_m\in L^1\)。标量 Yukawa 的正壳表示为
\[
 G_m(t,y)=\int_{\mathbb R^2}
       \frac{e^{-|t|\omega_m(p)+ip\cdot y}}{2\omega_m(p)}
       \frac{d^2p}{(2\pi)^2},\qquad
 \omega_m(p)=\sqrt{m^2+|p|^2}.
\]
因此其延迟反射核与原核的 Gram 张量积仍然为正。

写
\[
 h_m(t,p)=\int e^{-ip\cdot y}C_B(tn+y)G_m(tn+y)\,d^2y.
\]
直接积分绝对值给
\[
 \|h_m(t,p)\|\le\frac{K_B}{2m}e^{-m|t|}.
 \tag{R18}
\]
先对非负横动量局部权重用反射正性，再用 \(h_m\) 的连续性，得到每个实 \(p\) 的正 Hankel 核。
(R15) 遂给
\[
 U_nh_m(A+t,p)=\int e^{-tE}\,dM_A(E,p).
 \tag{R19}
\]
每个正标量极化的指数衰减 (R18) 排除 \(E<m\) 的质量；故此正测度支持于 \(E\ge m\)。

把完整 Fourier 变换的时间积分分为 \(t>A,\ |t|\le A,\ t<-A\)，得到
\[
 \begin{split}
 F_m(q,p)=W_A(q,p)
 &+e^{-iqA}U_n\int\frac{dM_A(E,p)}{E+iq}\\
 &+e^{iqA}\int\frac{dM_A(E,p)}{E-iq}U_n .
 \end{split}
 \tag{R20}
\]
\(W_A\) 关于 \(q\) 整函数；另两项分别保留正确的左、右 \(U_n\)。
在 \(\Re q>0\) 和 \(\Re q<0\) 各自全纯，且对其余实动量一致有
\[
 \|F_m(q,p)\|
 \le C_{B,m,A}e^{A|\Im q|}(1+|\Re q|^{-1}).
 \tag{R21}
\]
(R21) 本身不声称穿过虚轴。

### 4.3 真正的两变量延拓

选一对互相正交的原生法向。写其正实动量 \(q_1=e^a,q_2=e^b\)。
固定 \(0<\alpha<\pi/2\)，取 \(L>A\tan\alpha\)，乘无零点函数
\[
 d(a,b)=\exp[-L(e^a+e^b)-(a^2+b^2)].
 \tag{R22}
\]
只将一个变量移至 \(|\Im a|\le\alpha\) 或 \(|\Im b|\le\alpha\) 时，
正实无穷端由 \(-L\cos s+A|\sin s|<0\) 控制；
负实无穷端的 \(1+e^{-\Re a}/\cos\alpha\) 由 Gaussian 因子控制。
因此 \(dF_m\) 的所有上述单独移线具有一致二维 \(L^2\) 界。

对每个尚为实数的另一变量，移动 Fourier 轮廓并用 Plancherel。
必要时先缩小 \(\alpha\)，四条移线给
\[
 \int |\widehat{dF_m}(\xi,\eta)|^2
      e^{2\alpha\max(|\xi|,|\eta|)}\,d\xi\,d\eta<\infty.
 \tag{R23}
\]
若 \(|\Im a|+|\Im b|<\alpha\)，Fourier 反演由 Cauchy–Schwarz 绝对且局部一致收敛：
剩余积分有
\(e^{-2(\alpha-|\Im a|-|\Im b|)\max(|\xi|,|\eta|)}\)
衰减，任意固定阶导数也可在内部逐项求取。
由此取得联合全纯性；这里没有把“分开解析”直接当作一个未核对的黑箱。

去掉 \(d\)，再令 \(\alpha\uparrow\pi/2\)，各构造在实正象限相同，按全纯唯一性在重叠域相同。
所得域为
\[
 \Re q_1,\Re q_2>0,\qquad
 |\arg q_1|+|\arg q_2|<\pi/2.
 \tag{R24}
\]

### 4.4 对角圆盘同时连接左右两支

固定坐标时间动量 \(q\)、一个横动量 \(p>0\)，第三动量为任意实数。
改用法向 \((e_1+e_0)/\sqrt2,(e_1-e_0)/\sqrt2\)，相应动量为
\((p+q)/\sqrt2,(p-q)/\sqrt2\)。
当 \(q=x+iy\) 时，(R24) 等价于
\[
 |x|<p,\qquad y^2<(p+x)(p-x),
 \quad\hbox{即 }|q|<p.
 \tag{R25}
\]
这是一个完整圆盘。它在 \(0<q<p\) 等于 (R20) 的右支，在 \(-p<q<0\) 等于左支。
唯一性分别扩展到两个半圆盘，因此两支是同一个圆盘全纯函数的限制。

穿过 \(q=iE_0\)、\(0<E_0<p\) 时，\(W_A\) 和分母 \(E-iq\) 的项均解析。
另一个 Cauchy 变换遂没有跳跃。乘去可逆左因子 \(e^{-iqA}U_n\)，对正矩阵测度的标量极化用 Stieltjes 反演，得
\[
 M_A((0,p),p,p_2)=0.
 \tag{R26}
\]
\(E\ge m>0\) 已处理零能端。空间反射和横坐标交换给正则谱支持
\(E\ge\max(|p_1|,|p_2|)\)。

### 4.5 正卷积支持论证移去正则

正则联合测度确实等于
\[
 M_{B,m,A}=M_{B,A}*\nu_{m,A},\qquad
 d\nu_{m,A}(E,p)=
 \frac{e^{-A\omega_m(p)}}{2\omega_m(p)}
 \delta_{\omega_m(p)}(dE)\frac{d^2p}{(2\pi)^2}.
 \tag{R27}
\]
这是 (R17) 与 Yukawa 正壳表示的乘积。
对 \(m>0\)，固定 \(p\) 时的权重
\(e^{-A\omega_m(p-k)}/(2\omega_m(p-k))\)
有界，故 (R19) 是 (R27) 的横向密度纤维；其每个纤维支持结论给联合支持结论。

若原正测度的迹在某个紧集 \(K\) 上有正质量，且
\(E<|p_j|-\delta\)，选择足够小的 \(m\)，再选择正质量壳邻域满足
\(E'<\delta/4,\ |p_j'|<\delta/4\)。
那么 \(K+\operatorname{supp}\nu'\) 仍严格在坐标锥之外，并且卷积的迹质量严格为正，矛盾。
没有断言 \(\nu_{m,A}\) 是近似恒等算子。

把一个任意紧支正时间多项式充分前移，使其进入 (R17) 的构造；
谱测度只乘处处正的 \(e^{-2tE}\)，支持不变。
这类多项式稠密，故整个 OS 空间上
\[
 \boxed{H\ge|P_1|,\qquad H\ge|P_2|.}
 \tag{R28}
\]
相应乘子
\[
 Q(z)=e^{-z^0H+iz^1P_1+iz^2P_2}
\]
在
\[
 m_1(z)=\Re z^0-|\Im z^1|-|\Im z^2|>0
 \tag{R29}
\]
中为收缩，并在内部局部算子范数全纯。任意能量多项式导数由严格余量吸收。
(R28) 不推出圆锥 \(H\ge\sqrt{P_1^2+P_2^2}\)；例如 \((E,p_1,p_2)=(1,1,1)\) 排除这个错误推论。

## 5. 正规 OS 接口及其准确用途

完整 moment measure 的实际有限标记 GKS/配对递归给
\[
 0\le S_n-S_2^{12}S_{n-2}^{\widehat{12}}
 \le\sum_{j=3}^n S_2^{1j}S_{n-2}^{\widehat{1j}} .
 \tag{R30}
\]
它先在不交变量块上传到极限，再限制到 \(x_1=x_2\)。
右侧各 Wick 支配项把标签 1、2 放在不同 covariance 对，其锚变量是相互独立的 Lebesgue 变量；
所以该限制为零。于是
\(S_n|_{\{x_1=x_2\}}=b\delta_{12}S_{n-2}\)。
三重碰撞同样无质量；按精确的不交配对碰撞分层迭代，得到
\[
 S_n=\sum_{\pi\ {\rm partial\ pairing}}
          b^{|\pi|}\delta_\pi s_{R_\pi},\qquad
 0\le s_{2r}\le
 \sum_{\pi\in\mathcal P_2(2r)}
     \prod_{\{i,j\}\in\pi}k(x_i-x_j).
 \tag{R31}
\]
实际 \(k\in L^1_{\rm loc}\) 且每个乘积使用不交变量对，故右侧局部可积。
详细的测度限制及一般规范量词见 [contact-transfer.md](contact-transfer.md)。

设 \(L_0\) 为 \(s_n\) 定义的正规矩泛函。
对有限测试多项式，定义有限三角映射
\[
 W_b=\exp\!\left[-\frac b2\sum_{i,j}
       \left(\int f_i f_j\right)\partial_i\partial_j\right].
 \tag{R32}
\]
正、负严格半空间测试之间没有接触收缩，所以
\[
 L_0((\Theta P)Q)=L((\Theta W_bP)(W_bQ)).
 \tag{R33}
\]
\(W_b\) 在多项式上可逆，故给正规与完整 OS 完备空间的酉同构；
它交织共同平移、原生反射和真空。(R28)—(R29) 因而在同一个正规 OS 空间成立。

后文的新增单场支持在 \(t\nu/2\) 的小球内，而既有 \(P\) 已平移 \(t\nu\)；
二者严格分离，故 \(W_b\) 不收缩新因子与旧因子，这正是点插入需要的交织。
完全不需要 \(L_0(|P|^2)\ge0\) 的普通全空间概率正性；
也没有从 (R31) 推出实际场可在概率空间中拆成独立白噪声和另一随机场。
\(k=0\)、纯白噪声或零层级均包括在此接口中。

## 6. 点插入的规范自伴闭包

以下全部算子在第 5 节的同一个正规 OS 空间 \(\mathcal H_0\) 中。
令 \(\mathcal D\) 为紧支、严格正时间平滑测试的多项式商，内积第一槽反线性。
取非负径向单位 mollifier，设
\[
 T_{t,\epsilon}P
 =X(\eta_\epsilon(\,\cdot-t\nu/2))\,\tau_{t\nu}P,
 \qquad 0<\epsilon<t/8.
 \tag{R34}
\]
反射加共同平移给对称性，并在原始多项式上给
\[
 \|T_{t,\epsilon}P\|_0^2
 =\langle P,T_{t,\epsilon}^2P\rangle_0.
 \tag{R35}
\]
因此先取得零空间下降。没有在此处假定 \(T\) 有界。

其 \(N\) 次幂的 \(N\) 个特殊中心是
\((j+\tfrac12)t\nu\)、\(0\le j<N\)，端点多项式平移 \(Nt\nu\)。
反射范数中有 \(2N\) 个等距特殊中心。由非径向包络 (R13)，链协方差最大行和满足
\[
 K_{t,N}\le32At^{-3}+4At^{-1}H_{2N},\qquad
 1+K_{t,N}\le B_t\log(e+N),\qquad
 1\le B_t\le B_*(1+t^{-3})
 \tag{R36}
\]
（\(0<t\le1\)，\(H_m=\sum_{j\le m}j^{-1}\)）。
小距离项来自离散的 \(\sum j^{-3}<2\)，没有将 \(r^{-3}\) 作为可积密度使用；
大距离项保留完整调和尾。

任意非负对称矩阵的 \(2r\) 阶 hafnian 不超过最大行和的 \(r\) 次幂：
固定一个顶点，先对它的伙伴求和，再对剩余子矩阵归纳。
删去特殊顶点后同一行和仍有效。
若 \(P\) 的次数至多 \(d\)，至多 \(2d\) 个端点选择特殊链伙伴，选择数只产生固定次数的 \(N\) 多项式。
端点—链距离有固定正下界；端点内部积分使用实际 \(k\in L^1_{\rm loc}\)。
Wick 每项的不同协方差对使用不交变量，所以端点积分可分别支配。
故
\[
 \|T_{t,\epsilon}^NP\|_0^2
 \le C_{P,t}(1+N)^{2d}
       [B_t\log(e+N)]^N.
 \tag{R37}
\]
常数独立于 \(\epsilon\)，但依赖原始 \(P\)。

对每个固定 \(m,P\)，混合 mollifier Gram 极限存在：
两侧所有特殊中心互异且与端点支撑有正距离；
几乎处处的端点元组落在完整 \(\operatorname{Conf}\) 中，故使用第 2.3 节的连续代表；
Wick 支配中的特殊配对有界，剩余端点对有实际局部可积支配。
因此
\[
 v_{m,P}=\lim_{\epsilon\downarrow0}T_{t,\epsilon}^mP
 \quad\hbox{在 }\mathcal H_0\hbox{ 中存在}.
\]
在 \(\mathcal D_t=\operatorname{span}\{v_{m,P}\}\) 上定义
\(T_tv_{m,P}=v_{m+1,P}\)。
对共同 \(\epsilon\) 先使用对称性，再取 Gram 极限；
(R35) 传到每个有限形式组合，若组合为零则它的像也为零。
所以 \(T_t\) 在实际 Hilbert 商上定义良好，域稠密并且不变。

(R37) 使每个域向量都是整个解析向量：
\[
 \sum_{N\ge0}\frac{|z|^N}{N!}\|T_t^Nv\|_0<\infty
 \quad(z\in\mathbb C).
 \tag{R38}
\]
多移一个固定链长度不改变此结论。
为核对本质自伴性，令
\(U(s)v=\sum (is)^NT_t^Nv/N!\)。
该级数和一次 \(T_t\)-像级数均收敛，闭性给
\(U'(s)v=i\overline T_tU(s)v\)；
对称性给 \(\|U(s)v\|=\|v\|\)。
若 \(T_t^*g=\pm ig\)，逐项配对给 \(e^{\pm s}\langle g,v\rangle\)，在两个实方向的有界性强迫它为零。
域稠密消灭两个亏指数空间，故 \(T_t\) 有唯一自伴闭包 \(A_t\)。

这一论证没有把原始平滑域 \(\mathcal D\) 误当作点插入的不变域，也没有选择另一个自伴扩张。
强 resolvent 收敛、全实时间酉群收敛可以沿同一链域推出，但后面的旋转证明并不以它们替代复产品控制。

## 7. 对小热余量一致的实点谱尾

令 \(v(y)\) 为 \(k\) 个严格正时间、互异实点的 OS 向量。
其 mollifier 逼近的全部 Gram 元组分离，故向量存在。
若每个点的时间坐标以及每两个点之间的距离至少为 \(\rho>0\)，则对每个固定 \(N\)，
平滑端点的 \(A_t^N\)-像有分离 Gram 极限。
从 \(N=0\) 起逐次用 \(A_t\) 的闭性，得到
\(v(y)\in\operatorname{Dom}A_t^N\)，且幂像就是对应点链。

反射点链的端点始终在链之外；任一端点—链距离至少 \(\rho\)，任一端点—端点距离也有固定下界。
因此
\[
 \boxed{
 \|A_t^Nv(y)\|_0^2
 \le D_{k,\rho}(1+N)^{2k}
       [B_t\log(e+N)]^N
 }
 \tag{R39}
\]
其中 \(D_{k,\rho}\) 不依赖 \(t,N,y\)，甚至不要求元组直径有界。
真空 \(k=0\) 包括在内。这比固定 \(P\) 的 (R37) 多了一项必须单独核对的统一性。

设 \(q=R^2/B_t\)，谱 Markov 给
\[
 \begin{split}
 \|A_t1_{\{|A_t|>R\}}v\|_0^2
 &\le R^{-2N}\|A_t^{N+1}v\|_0^2\\
 &\le D_{k,\rho}B_t(N+2)^{2k}
 \log(e+N+1)
 \left(\frac{\log(e+N+1)}q\right)^N.
 \end{split}
\]
取 \(N=\lfloor e^{q/16}\rfloor\)。
当 \(q\) 超过只依赖 \(k,\rho,A\) 的阈值后，
\(\log(e+N+1)\le q/8\)，固定多项式因子可由 \(2^N\) 吸收。
于是
\[
 \boxed{
 \|A_t1_{\{|A_t|>R\}}v(y)\|_0
 \le\sqrt{B_t}\exp[-c e^{R^2/(16B_t)}],
 \qquad R^2/B_t\ge q_0(k,\rho).
 }
 \tag{R40}
\]
另有 \(\|A_tv(y)\|\le C_{k,\rho}\sqrt{B_t}\)。
(R40) 的阈值对 \(t\downarrow0\) 一致；这正是后文 \(t\asymp e^{-|b|}\) 时不能省略的量词。

(R39)—(R40) 不提供整个 Hilbert 单位球上的尾估计，也不自动适用于复平移向量。
这不是形式上的担忧：三维 Coulomb Gaussian 协方差 \(C(s)=a/s\) 的规范热夹持点插入确实不有界。
在 Fock 表示令 \(q=e^{-th}\)、\(v_t=e^{-th/2}v\)，相干态上的期望为
\[
 2\Re\langle v_t,z\rangle
       e^{-\langle z,(1-q)z\rangle}.
\]
在有限软能带上优化可得到下界 \(\sqrt{2L_I/e}\)，其中
\(L_I=\int_I e^{-tE}(1-e^{-tE})^{-1}a\,dE\)；
能带逼近零能时 \(L_I\to\infty\)。
因此不能恢复旧的“热夹持点插入有界”引理。
后面的截止证明保留这个反例，并绕开它实际排除的步骤。

## 8. 只由有界产品构造复有序矩与 Gram

### 8.1 小误差传播引理

设连通复域 \(D\subset\mathbb C^d\) 包含一个实立方体 \(B\)，
\(F\) 全纯，\(\|F\|\le M\) 于 \(D\)，且 \(\|F\|\le m\le M\) 于 \(B\)。
对每个 \(K\Subset D\)，有仅依赖 \(D,B,K\) 的 \(\theta_K>0\)，使
\[
 \sup_K\|F\|\le M(m/M)^{\theta_K}.
 \tag{R41}
\]
一变量证明是在上、下矩形中对 \(\log|F|\) 用最大值原理。
例如 \(|x|<a,\ 0<y<T\) 内取
\[
 h(x,y)=\cos(\lambda x)
 \frac{\sinh(\lambda(T-y))}{\sinh(\lambda T)},
 \qquad\lambda=\pi/(2a).
 \tag{R42}
\]
它在底边位于 \([0,1]\)，在其余三边为零，所以给 \(|F|\le M(m/M)^h\)。
在更小矩形上 \(h\) 有正下界。
逐坐标重复，再沿有限串复球以三圆不等式传播，即得任意紧集的 (R41)。
Hilbert 值函数对每个单位对偶向量使用同一标量证明，再取上确界。
这里的 \(\theta_K\) 可以很小，但不随 cutoff 改变。

### 8.2 标量和向量截止

令
\[
 A_{t,R}=A_t1_{[-R,R]}(A_t),\qquad A_{t,R}^*=A_{t,R},
 \qquad\|A_{t,R}\|\le R.
\]
对有序间隔定义
\[
 F_{n,t,R}(\zeta)=
 \langle\Omega,A_{t,R}Q(\zeta_1-t\nu)A_{t,R}
 \cdots Q(\zeta_{n-1}-t\nu)A_{t,R}\Omega\rangle.
 \tag{R43}
\]
在每个 \(m_1(\zeta_j)>t\) 的完整连通域中，它全纯且界为 \(R^n\)。

点簇向量定义为
\[
 V_{k,t,R}(z)=
 Q(z_1-t\nu/2)A_{t,R}
 \prod_{j=1}^{k-1}
 \big[Q(z_{j+1}-z_j-t\nu)A_{t,R}\big]\Omega,
 \tag{R44}
\]
乘积从左到右按 \(j\) 递增。
其域为 \(m_1(z_1)>t/2,\ m_1(z_{j+1}-z_j)>t\)，全域范数界为 \(R^k\)。
由右至左直接代入原始实点作用，最终点正是 \(z_1,\ldots,z_k\)；
例如右端先给 \(t\nu/2\)，下一次平移和插入给
\(t\nu/2,\ z_k-z_{k-1}+t\nu/2\)，最后前缀恢复全部 \(z_j\)。

在固定实间隔立方体上，所有时间间隔有固定正下界。
只让 \(t\) 小于其一半，则每次插入前，已有实点簇均与时间平面保持固定正距离。
从右向左望远镜展开 cutoff 与实点产品的差：
误差右侧只保留实际实点向量，左侧全部为有界 cutoff。
(R40) 给
\[
 |F_{n,t,2R}-F_{n,t,R}|
 \le C R^n\exp[-c e^{R^2/(16B_t)}]
 \tag{R45}
\]
及对应的 Hilbert 向量范数估计。
这不是在复端点上应用谱尾。

把 (R41) 用于 \(R_j=2^jR_0\) 的相邻差；
在任意固定复紧集上，双指数经过任意固定 \(\theta_K>0\) 之后仍正常可和。
所以 (R43)—(R44) 有局部一致的标量、Hilbert 值全纯极限。
在实开集上极限等于原始分离矩和点簇向量。

两个 \(t\) 值的极限在共同的实开集上相同，
各自的有序域是嵌套的连通域，全纯唯一性使它们在交集上相同。
令 \(t\downarrow0\)，得到全部
\[
 m_1(\zeta_j)>0,\qquad
 m_1(z_1)>0,\quad m_1(z_{j+1}-z_j)>0
 \tag{R46}
\]
的有序标量矩 \(s_n\) 和点簇向量 \(V_k\)。

没有声称有限谱 cutoff 与改变 \(t\) 的热夹持恒等式相容；
只有 cutoff 去除后的全纯极限通过实开集得到 \(t\)-无关性。
也没有声称任何复 \(Q(z)\) 保持不有界的 \(\operatorname{Dom}A_t\)。

### 8.3 精确 Gram 恒等式

谱乘子满足
\(Q(w)^*=Q(-\theta\overline w)\)。
在相同有限 \(t,R\) 下，将 (R44) 的内积展开；
中央前缀合并为 \(Q(z_1-\theta\overline w_1-t\nu)\)，其余间隔反射并逆序。
由 (R43) 得对应的有限 cutoff 标量矩。
取已证明的局部一致极限，便得到
\[
 \boxed{
 \langle V_k(w),V_k(z)\rangle
 =s_{2k}(\theta\overline w_k,\ldots,\theta\overline w_1,
                         z_1,\ldots,z_k).
 }
 \tag{R47}
\]
中央余量至少 \(m_1(z_1)+m_1(w_1)>0\)，其余反射间隔保持原余量。
没有残留热余量，也没有用不有界产品作形式交换。

## 9. 两个中间插入与角频归纳

### 9.1 多面体余量已足够

取包含所选坐标时间的坐标平面，记其复旋转为 \(R_u\)。
对实向量 \(d\)，先写 \(y=R_\alpha d\)，若 \(y^0>0\)，则
\[
 m_1(R_{ib}y)
 =y^0(\cosh b-|\sinh b|)
 =y^0e^{-|b|}.
 \tag{R48}
\]
未旋转的第三坐标保持实数，故这里只需要坐标锥，不曾偷换为圆锥。

若 \(s_{2k}\) 已对实连续旋转不变，则 (R47) 和
\[
 \theta\overline{R_{ib}Y}=R_{ib}\theta Y
\]
给
\[
 \|V_k(R_{ib}Y)\|=\|V_k(Y)\|.
 \tag{R49}
\]
准确理由是：相应反射元组在虚角轴附近的一个竖条内始终处于同一有序域；
其标量旋转函数在实小区间上恒定，故由一变量全纯唯一性沿整条竖条恒定。
带小实角 \(\alpha\) 时，范数等于相应实旋转元组的范数；
后一范数在固定的严格时间余量和分离条件下有一致界。
(R49) 只用了低两阶的矩。

### 9.2 两端都使用实点谱尾

取 \(2k+2\) 个实点并按所选时间严格排序。
在中间两个点之前、之后的间隙内选时间轴切口 \(c_L,c_R\)，置
\[
 \begin{split}
 Y_L&=(\theta(x_k-c_L),\ldots,\theta(x_1-c_L)),\\
 Y_R&=(x_{k+3}-c_R,\ldots,x_{2k+2}-c_R),\\
 d_1&=x_{k+1}-c_L,\quad
 d_2=x_{k+2}-x_{k+1},\quad
 d_3=c_R-x_{k+2}.
 \end{split}
\]
每个 \(d_i\) 有正时间分量，两端为正时间有序簇。
定义
\[
 \begin{split}
 H_{t,R}(u)=
 \langle V_k(R_{-\overline u}Y_L),\
 &Q(R_ud_1-t\nu/2)A_{t,R}
 Q(R_ud_2-t\nu)A_{t,R}\\
 &\qquad\cdot Q(R_ud_3-t\nu/2)V_k(R_uY_R)\rangle .
 \end{split}
 \tag{R50}
\]
左端必须是 \(-\overline u\)，因为
\(\theta\overline{R_{-\overline u}Y_L}=R_u\theta Y_L\)。
第一槽反线性使 (R50) 全纯。
切口随 \(d_i\) 旋转；没有把本应复移动的切口固定在实轴上。

在一个固定实宽度 \(2a\) 的角区间内，把所有投影间隔和端点时间余量共同下界记作 \(\gamma>0\)。
目标高度 \(B\ge0\)，取矩形高度 \(T=B+1\)，并置
\[
 t=t_0e^{-(B+1)},\qquad
 0<t_0\le\min(1/2,\gamma/4).
 \tag{R51}
\]
(R48) 保证所有连接乘子在整个闭矩形上为收缩。
(R49) 控制两个端点范数，遂
\[
 |H_{t,2R}-H_{t,R}|\le C_xR^2
 \tag{R52}
\]
其中 \(C_x\) 不依赖 \(B,R\)。

在实底边，将第一个连接乘子的伴随折入左端，将最后一个连接乘子折入右端。
它们都是真实点簇，时间余量和内部距离的共同下界独立于小 \(t\)。
写两个中间 cutoff 的差为
\[
 (A_{t,2R}-A_{t,R})Q A_{t,2R}
 +A_{t,R}Q(A_{t,2R}-A_{t,R}).
\]
第一项把自伴 cutoff 差移到左端，第二项直接作用于右端。
所以只需 (R40) 对这两个实端点的估计，剩余 cutoff 范数至多 \(2R\)，从而
\[
 |H_{t,2R}-H_{t,R}|
 \le C_xR^2\exp[-c e^{R^2/(16B_t)}],
 \qquad R^2/B_t\ge q_0.
 \tag{R53}
\]
这明确补足了旧 log-chain 稿留下的复端点定义域风险：
这里没有估计移动复端点的 \(A_t\)-谱尾。

### 9.3 小调和测度只损失一个对数

(R42) 在目标 \(iB\) 的值为
\[
 \theta_B=\frac{\sinh\lambda}{\sinh(\lambda(B+1))}
 \ge(1-e^{-2\lambda})e^{-\lambda B},\qquad
 \lambda=\pi/(2a).
 \tag{R54}
\]
选择一次固定、充分大的 \(K_x\)，置 \(R_j^2=K_xB_t4^j\)。
它同时吸收 (R53) 的阈值及双指数中的固定常数。
最大值原理给
\[
 |H_{t,R_{j+1}}(iB)-H_{t,R_j}(iB)|
 \le C_xB_t4^j e^{-\theta_Be^{4^j}}.
 \tag{R55}
\]
在底边附近先由局部传播识别真实矩，再由全纯唯一性识别整个矩形的极限；
不把极限解释成未经定义的不有界产品。

对 \(0<\theta\le1\)，直接有
\[
 1+\sum_{j\ge0}4^j e^{-\theta e^{4^j}}
 \le5(1+\log(1/\theta)).
 \tag{R56}
\]
证明：令 \(L=\log(1/\theta)\)，选最小 \(J\) 使 \(4^J\ge2(1+L)\)。
\(j<J\) 的几何和小于 \(\frac83(1+L)\)；
\(j\ge J\) 时 \(\theta e^{4^j}\ge e^{4^j/2+1}\ge4^j\)，
尾和小于 \(\sum_{m\ge1}me^{-m}<1\)，加初项即得。

首个 cutoff 的代价为 \(O(B_t)\)，而
\(B_t\le B_*(1+t^{-3})\le C_xe^{3B}\)。
结合 (R51)—(R56) 得
\[
 \boxed{
 |s_{2k+2}(R_{\alpha+ib}x)|
 \le C_x(1+|b|)e^{3|b|}.
 }
 \tag{R57}
\]
幂指数 3 不依赖阶数。一般 Gaussian 型实谱尾在这个计算中会损失逆调和测度；
真正有用的是链给出的双指数尾。

基例可从 \(k=0\) 的两个空端点簇 \(V_0=\Omega\) 开始：
外侧 \(Q\) 固定真空，(R39)—(R53) 对真空完全有效。
因此不必预先假设 \(s_2\) 径向。
也可用 peer rotation-audit §4 的两点点向量直接证明基例，但本稿的归纳已经自行涵盖它。

### 9.4 全复角粘合与 \(3<4\)

先选一般实构型：在所考察坐标平面内，每个点对位移非零，且任意两个位移不正交。
这些有限非零多项式条件给开稠密集。
在任意实角，若一条坐标时间投影有重合，则另一条坐标时间投影必严格排序全部点；
否则两条导致重合的平面位移会正交，违背一般性。

每个严格排序区间给一个完整竖条，(R48) 使复旋转后的全部间隔一直处于该有序域。
不同竖条的重叠有实开区间，其上均为同一原始对称矩；
一变量唯一性使它们在整个竖条交集一致。
这些竖条覆盖全复角平面，因此得到整函数 \(h_x(u)\)。
有限实角覆盖使 (R57) 的 \(C_x\)、实宽度及间隔下界可共同选取。
立方对称给 \(h_x(u+\pi/2)=h_x(u)\)。

对频率 \(4\ell\) 的 Fourier 系数，将轮廓移至高度 \(b\)，其绝对值至多
\[
 C_x(1+|b|)e^{3|b|+4\ell b}.
\]
若 \(\ell\ne0\)，令 \(b\) 沿相反符号趋于无穷，
严格不等式 \(3<4|\ell|\) 使该系数为零。
故 \(h_x\) 恒定。从真空基例开始归纳得每个偶阶矩的连续旋转不变性；
奇阶由 spin flip 为零。完整 \(\operatorname{Conf}_n\) 的连续性将结论从一般构型延至所有互异点。

三个坐标平面的旋转生成 \(SO(3)\)，原生立方反射给 \(O(3)\)。
恢复 (R31) 时，每个 Gaussian 配对接触及其 Lebesgue 锚点也保持旋转，故完整矩分布旋转不变；
没有遗留只在分离点成立的结论。
矩确定性传给同一实际场 law。联合平移不变性完成定理 R1 的 Euclidean 部分。

## 10. 既有固定幂 law、任意平面 RP 与旋转缺陷

### 10.1 有界标量比例，允许零极限

考虑 (R2) 的任意正系数 \(b_j\)，丢弃有限前缀使 \(a_j<1/2\)，置
\[
 N_j=\lfloor1/a_j\rfloor,\qquad d_j=a_jN_j\to1,\qquad
 r_j=b_j\Gamma_{N_j}.
\]
选一个非负紧支平滑 plateau \(h\ge1\) 于 \([-1,1]^3\)。
由于 \(a_jQ_{N_j}\subset[-1,1]^3\) 且 \(G\ge0\)，
\[
 r_j^2\le \mathbb E\Psi_j(h)^2.
 \tag{R58}
\]
law 收敛使 \(\Psi_j(h)\) 紧。普通 Wick 给
\(\mathbb E\Psi_j(h)^4\le3(\mathbb E\Psi_j(h)^2)^2\)，
而 Paley–Zygmund 给
\[
 \mathbb P\!\left(
 |\Psi_j(h)|\ge\sqrt{\mathbb E\Psi_j(h)^2/2}
 \right)\ge1/12.
\]
因此二阶矩不能沿任何子列发散；(R58) 强迫 \((r_j)\) 有界。
这一步禁止以普通弱收敛直接宣称方差有界。

恒等式为
\[
 \Psi_j(f)=r_j Z_{N_j}(f(d_j\,\cdot)).
 \tag{R59}
\]
任取进一步子列，抽到 \(r_j\to r\ge0\) 且 \(Z_{N_j}\Rightarrow Z\)。
(R3) 给
\[
 \|Z_{N_j}(f(d_j\,\cdot)-f)\|_2
 \le Cp_4(f(d_j\,\cdot)-f)\to0.
\]
由特征泛函唯一性，
\[
 \mathcal L(\Psi)=\mathcal L(rZ).
 \tag{R60}
\]
这只使用固定测试的 \(L^2\) 误差识别给定强 law 极限；
没有从单个测试收敛偷推一个未证明的强随机范数 Slutsky 结论。
\(r=0\) 时正是零场。\(r>0\) 时为 R1 的实际 \(\Gamma\)-tangent 的标量倍数。
所有可能的表示都 Euclidean 不变，故给定 \(\Psi\) 必 Euclidean 不变。

对原题 \(b_j=c a_j^{3-\Delta}\)，(R60) 没有识别
\(c a_j^{3-\Delta}\Gamma_{N_j}\) 的全序列极限，也没有证明它有正下界。
因此它没有证明固定幂非零场存在、唯一或全序列收敛。
若给定 \(\Psi\ne0\)，任何上述表示中的 \(r\) 必为正；
这仍不产生未给定的非零极限。

共同界 \(\sup_jr_j<\infty\) 和 (R4)、(R59) 也给 (R2) 的全部 Schwartz 矩一致可积。
因此所有旋转结论属于原 law 的完整矩，而非另选的矩 hierarchy。

### 10.2 全部仿射平面 RP

设平面 \(H=\{x:\nu\cdot x=s\}\)。
选 Euclidean 等距变换 \(A:x\mapsto a+Rx\)，使坐标平面映为 \(H\)。
其反射为 \(A\theta_0A^{-1}\)。
对支持在 \(H\) 正侧的紧支平滑测试多项式，以 \(A\) 拉回后应用已有坐标 RP，
再用 law 的 Euclidean 不变性，得到 \(H\) 的同一个反射正内积非负。

严格半空间的紧支测试可按 Schwartz 拓扑逼近通常的正半空间测试：
先截掉空间尾部，再将紧支测试向内平移并取极限。
共同矩连续性传递该不等式。
因此这里是完整多项式 RP，不只是协方差 RP；
但没有因此把原题中尚缺的全序列、聚类或共形部分标为完成。

### 10.3 矩缺陷的精确量词

对固定实 Schwartz 测试 \(f_1,\ldots,f_n\)，令
\[
 D_N(R)=
 \mathbb E\prod_{i=1}^n Z_N(f_i\circ R)
 -\mathbb E\prod_{i=1}^n Z_N(f_i).
\]
则
\[
 \boxed{\lim_{N\to\infty}\sup_{R\in SO(3)}|D_N(R)|=0.}
 \tag{R61}
\]
若失败，选 \(N_j,R_j\) 使缺陷远离零。
紧性抽取 law 子极限；紧群再抽取 \(R_j\to R\)。
(R3)—(R4) 和旋转对 Schwartz 测试的连续作用使移动测试替换误差趋零，
而矩收敛将剩余缺陷变为旋转不变 law 的零缺陷，矛盾。
此结论没有给速率，也不推出切向 law 唯一。

对 (R2) 的给定子列，同理
\[
 \lim_{j\to\infty}\sup_{R\in SO(3)}
 \left|
 \mathbb E\prod_i\Psi_j(f_i\circ R)
 -\mathbb E\prod_i\Psi_j(f_i)
 \right|=0.
 \tag{R62}
\]
若令 \(\mathcal L_{uv}=x_u\partial_v-x_v\partial_u\)，则
\[
 \sum_{\ell=1}^n
 \mathbb E\left[
 Z_N(\mathcal L_{uv}f_\ell)
 \prod_{i\ne\ell}Z_N(f_i)
 \right]\longrightarrow0
 \tag{R63}
\]
以及对应的 \(\Psi_j\) 子列结论成立。
证明是在每个 law 子极限的连续多线性矩上微分旋转不变性，再传递这些固定测试的矩。
没有对 (R61) 的无速率小函数序列直接微分。

## 11. 失败记录与原题边界

本次审核逐一排除或修正的捷径如下。

| 被排除的推理 | 本稿保留的正确步骤 |
|---|---|
| 只用普通整线正定版本的 Hankel 定理 | 先自证有界 Hankel GNS 收缩，明确半群核范围 |
| 删除轨道反射 \(U_n\) | 在两条 Cauchy 分支及 Stieltjes 反演中保留左右因子 |
| 只有一个 Cauchy 分支延拓就排除谱质量 | 对角圆盘同时匹配 \(\Re q>0\) 和 \(\Re q<0\) 两支 |
| Yukawa 壳是趋于 Dirac 的近似恒等算子 | 用正卷积支持的严格锥外质量矛盾 |
| \(H\ge|P_1|,|P_2|\) 已给圆锥 | 全程使用 \(m_1=\Re z^0-\sum|\Im z^j|\) |
| 去接触 hierarchy 自动是随机场 | 只用有限三角映射和 OS 酉接口 |
| 平滑多项式域自动被点插入保持 | 加入全部有限点链，先证明形式零向量下降 |
| 固定向量整个解析性给有界点插入 | 保留 Coulomb Gaussian 的实际不有界反例 |
| 固定 \(t\) 的尾阈值足够 | 单独证明 \(R^2/B_t\) 阈值对 \(t\downarrow0\) 一致 |
| 复 \(Q(z)\) 自动保持不有界插入域 | 只定义有界 cutoff 产品，再传播实底边小误差 |
| 两端复点簇需要额外谱尾 | 两中点 cutoff 差在实底边分别移到实左右端点 |
| 有限 cutoff 保持热夹持恒等式 | 去 cutoff 后通过实开集全纯唯一性证明 \(t\)-无关 |
| 投影一般点稠密就足以全域粘合 | 先用完整 Conf 连续；一般角图覆盖后再连续延拓 |
| 强 law 收敛直接界定方差 | 正 plateau 的 Wick–Paley–Zygmund 阻止方差爆炸 |
| 一致旋转小缺陷可直接微分 | 对实际极限的连续矩微分后再传递固定测试 |

本批可以从本 unit “待独立核对”的列表中移去的是：
实际 \(\Gamma_N\) 规范类的连续 Euclidean 对称、
任一已存在固定幂 law 子列的相同对称、
全部仿射平面多项式 RP，以及相应定性旋转矩缺陷。

仍未证明：

1. 原题固定 \(c,\Delta\) 的非零强 \(\mathcal S'\) 全序列极限及其唯一性。
2. 实际临界规范第四缺陷的严格正幅度与目标非高斯性。
3. 原题精确 Riesz 核及缩放 law；旋转只排除角向依赖，没有决定径向函数。
4. 内部距离 \(O(a)\) 的微观融合、应力重整化和带接触项的 Ward 恒等式。
5. 特殊共形变换及全部有限可容 Möbius 协变。
6. 原题完整 OS 联合要求中的其余未解决接口。

(R61)—(R63) 是定性对称恢复，不能提供格点微观融合所需的随最小点距退化一致控制。
此处不继续重复 bounded-insertion 搜索；后续投入应转向实际正幅度、全尺度识别和融合响应。

## 12. 主来源核验与验证范围

本次在线核对以下原始来源；均未引用二手技术摘要。

- Aizenman–Duminil-Copin，
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4)，
  §5.1 Proposition 5.1，§5.3 的正横向谱表示与 Theorem 5.6。
  后者的范围为 \(d>2,\ \beta\le\beta_c,\ L\ge\ell\ge1\)，
  \(\chi_L/L^2\le(C/\beta)\chi_\ell/\ell^2\)。
  本稿没有把该论文的四维 Gaussian 主定理移用到三维，也没有使用其已被仓库撤回的字面高阶 actual-spectator 读法。
- Biermé–Durieu–Wang，
  [arXiv:1706.09326v1](https://arxiv.org/pdf/1706.09326)，
  PDF 页首核对为 v1，2017-06-28；§5 Lemma 5.2 与 Theorem 5.1。
  已核对其紧性和弱 law 收敛使用强 \(\mathcal S'\) 拓扑。
- Neeb–Olafsson，
  [arXiv:1206.2039v2](https://arxiv.org/pdf/1206.2039)，PDF 页首核对为 v2，2013-06-17，
  Proposition 3.1 与 Remark 3.2(b)。
  主命题的整线正定前提与后者的有界半群核范围分别读取；实际 Hankel 证明在第 3 节自含给出。
  固定版本 PDF 链接的工具首次返回 Internal Error，随后通过无版本 PDF 读取上述正文；
  不以失败访问充作已读来源。

四篇 peer 主稿的实际 blob 已在 §1 列出。
本稿的支持是完整书面重建、已独审的本 unit normal-extension、并行 contact-transfer 的精确接口和 primary-source 范围检查。
没有将有限矩阵检查视为谱测度、无穷维定义域或全纯延拓的证明；
也没有声称形式化验证或整个 predecessor archive 已完成审核。
