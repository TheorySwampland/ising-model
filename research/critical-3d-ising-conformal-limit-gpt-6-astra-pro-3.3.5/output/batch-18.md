# 第十八批：原完整簇的空间容量与正信息转移的精确缺口

研究日期：2026-10-08 UTC。研究单元始终为 **Ising 3.3.5**。
本批接在已发布第十七批之后。完整原题仍未证明；没有把条件性结论、
完整簇的几何下界或有限图基准改写成三维临界非高斯性。

本批的正进展是一个直接作用于原三维临界模型的空间定理：在已有 SQ
尺度列上，原 Gaussian 源所选的 sourced-plus-vacuum 完整正分量，
以统一正概率具有 \(R^s\) 量级的正则 Riesz 核容量，任意固定
\(0<s<3/2\) 均成立。这不以四阶缺陷趋零为前提。把同一证明中的核
换成磁化预测真正需要的二点势核后，现有预算保留一个 \(\log R\)
损失。所得下界还属于完整分量 \(C\)，尚未下传给原单 current 的
odd native 分量 \(S\)。

另外三份证明定位了此前几种正见证候选的限制。完整图的一族原
pair-Ising 模型同时具有 native/complete 质量的 \(W_3\) 指数谱律、
发散的磁化率及 hard 自旋熵，而全时间宏观后验差仍趋零。P22 的正
source-extinction 质量被精确分解为替代配对扇区和一个缺陷大小的
真正碰撞余量。原 native 的完整轨迹确实有正微观信息预算，但其
trace 与所需的磁化方向 covariance 差积分不是同一个量。

| 本批证明 | 准确对象与结论 | 尚未提供 |
| --- | --- | --- |
| [RC](../work/original-component-riesz-capacity.md) / [非作者独审](../work/review-original-component-riesz-capacity.md) | 原三维 complete 簇，同一既有 SQ 上的正概率空间容量；实际目标核有 \(c/\log R\) 下界 | odd native 容量及尺度一致的正磁化预测 |
| [MF](../work/mean-field-native-mass-gap.md) / [非作者独审](../work/review-mean-field-native-mass-gap.md) | 一族明确完整图 pair-Ising 模型，原 native/complete 质量均满足 \(W_3\) 谱律，而全时间 \(W_1\) 后验差消失 | 不是三维最近邻临界反例，不满足其空间几何包 |
| [ES](../work/source-extinction-pairing-separation.md) / [非作者独审](../work/review-source-extinction-pairing-separation.md) | P22/KS 原 nominal 查询下的精确扇区分解、同一 coloured law 条件 TV 等式和损失加权放大比逃逸 | 原 native law 中的正碰撞或正预测下界 |
| [TI](../work/trajectory-information-source-gap.md) / [非作者独审](../work/review-trajectory-information-source-gap.md) | 原 native 全轨迹微观 trace 等于两倍条件熵；精确有限基准分离该量与磁化积分 | 微观信息到原宏观源方向的统一正传递 |
| [晚期 SH 连接](../work/source-extinction-sq-horizon.md) / [非作者独审](../work/review-source-extinction-sq-horizon.md) | 采用新到 P23 早期查询界，同一 SQ 上强化为任意 \(n_R=o(R)\) 的 extinction 早期预算趋零 | 不给原未加权查询时间下界或正 native 预测 |

## 1. 原题与安全接续

原题固定最近邻、零场、自由边界临界 Gibbs 态。须构造一个固定指数
\(\Delta_\sigma\in(1/2,1)\) 和固定常数 \(c>0\)，使

\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}
       \sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]

沿所有实 \(a\downarrow0\) 收敛到唯一非零实
\(\mathcal S'(\mathbb R^3)\) 随机分布，并给出全部 Schwartz 混合矩、
完整标量 OS、公理要求的聚类、严格非 Gaussian 性、离对角光滑点核、
单位 Riesz 二点以及全部有限 admissible Möbius 构型的协变。
特殊共形变换也在要求内。原题见 [完整题面](../input/problem.md)；
先前的证明与必要指数限制见 [第十七批报告](batch-17.md) 及其引用。
本批没有构造固定指数或改变这些量词。

本轮只读基线为 main
48a729d15f7fff5f7a7746963349c7dfac334e9e。根树为
bfb2b6dc5e7d913914e02b91ab9865ffa50d16b9，research 树为
90606d2c120d0fe0e0a23391d8d7778a4260a3de。本 unit 仍是上一批已发布的
217541ed94453d6ec7f0a4130c2099e4ea4ae653，完整递归清单
417 项，即 411 个 blob 和 6 个目录，未截断；隔离副本逐路径、mode、
type 和 Git blob 全部一致后才开始新增工作。

八个 unit 的树身份均只读核对。上批对各 unit 的
[完整盘点与阅读边界](../input/batch17-peer-survey.md) 继续保留；
本轮新增采用的完整同行证明是 3.3.1 的 SE/KS、3.3.3 的 SQ 及审查、
3.3.4 的 SR。3.3.2 的容量 intake 只作为来源映射；3.3.4 PC 仅采用
明确读过的容量段；defect 新稿仅作开头筛查，不增加数学前提。
各 unit 的地位没有因编号、发布时间或文件数量改变。

旧目录仍可见 1,231 个文件，旧本 unit 的 385 个文件仍与其原先
第十六批基线一致。其最新可见文件仍是 13:32:23 UTC 的
batch16-final-readback.json。可见远端仅 main、零 open PR、零
Actions run；进程读取不能把可见 codex 进程映射到旧会话。
这些证据不证明旧云后台已停止，也不恢复任何未发布旧稿。
安全依据是隔离写入、同 unit 树门控和非强制 expected-parent 更新，
不是对后台状态的猜测。准确读取范围见
[本批重启核对](../input/batch18-restart-audit.json)。

只允许本 unit 的新文件和必要导航变更。其他 unit、根 AGENTS.md、
STATUS.md 及旧目录保持只读；未读取 AGENTS2.md 内容。本批没有发送
Forum、邮件或其他对外消息。提交前还须刷新 main，要求完整本 unit
基线保持不变，在最新父树上构造本 unit 覆盖，并核对全部兄弟树；
实际发布成功只能在提交和回读后报告。

## 2. 必须分清的原抽样对象

在三维原模型一个固定实尺度 \(R\) 上，沿用完整 Gaussian 源

\[
 w_i=e^{-|i|_2^2/(2R^2)},\quad X_R=\sum_iw_i\sigma_i,\quad
 F_i=E(X_R\sigma_i),\quad V_R=EX_R^2,
\]
\[
 \lambda_R=\sum_i w_iG(i),\qquad q_i=w_i/\lambda_R,\qquad
 \delta_R=\frac{3V_R^2-EX_R^4}{2V_R^2}.
\]

原 ordered source 法则以 \(w_aw_bG(a,b)/V_R\) 选择物理根对，
包括 \(a=b\)。一个 sourced current 的原 odd 分量称为 \(S\)。
在同一 current 上增加独立 vacuum 后的完整正支撑分量称为 \(C\)；
这个特定几何耦合给 \(S\subset C\)。需要独立几何副本的命中恒等式
仍须使用独立副本，不能把上述嵌入耦合偷换进去。

磁化后验实验另抽独立的新 Ising 自旋与 Brownian 噪声。原几何
metadata 为 \(U\)，观测为

\[
 dY_i(t)=\sqrt{q_i}\sigma_i\,dt+dB_i(t),\quad
 \mathcal G_t=\sigma(Y_i(s):s\le t),\quad
 \mathcal K_t=\mathcal G_t\vee\sigma(U,\sigma_S).
\]

第十七批 [NPG](../work/native-process-globalization.md) 已证明：
在同一 SQ 的缺陷趋零分支上，允许目标的
\(E\sup_{t\ge0}|E(F\mid\mathcal K_t)-E(F\mid\mathcal G_t)|^2\)
和无权 covariance 差平方全积分均趋零。因此一个真正的反证下界
必须落在这个原实验和同一尺度列中。本批没有改变 native 法则、
丢弃 Gaussian 坐标或事后按输出重选几何。

## 3. RC：原三维完整簇的正空间容量

### 3.1 同一既有 SQ 与正局部质量

令 \(g(r)=G(re_1)\)，\(H(r)=(r+1)^{3/2}g(r)\)。采用的 SQ 来源给
\(\eta>0\)、有限 \(C_{\rm rec}\) 和 \(n_j\to\infty\)，使

\[
 H(n_j)\ge\eta,\qquad H(r)\le C_{\rm rec}H(n_j)
 \quad(0\le r\le n_j),\qquad R_j=\lfloor n_j/16\rfloor.
\]

这是一条已经确定的可用尺度列，不是任意大尺度结论，也不自动给
任意预指定 Gaussianizing 坏尺度的缺陷保持提取。

设 \(B_R=[-R,R]^3\cap\mathbb Z^3\)，并对原 complete law 取
\(\mu_R(i)=q_i1_{\{i\in C\cap B_R\}}\)，\(m_R=\sum_i\mu_R(i)\)。
原一次访问等式、两次访问界及质量二阶矩给

\[
 \mathsf Q(i\in C)=F_i^2/V_R,\qquad
 \mathsf Q(i,j\in C)\le2F_iF_jG(i-j)/V_R,\qquad
 E_{\mathsf Q}q(C)^2\le2.
\]

完整 Gaussian 的 \(F_i\ge\lambda_Rw_i\)、\(F_i\le\lambda_R\) 和
\(V_R\asymp\lambda_RR^3\) 因而给一个固定 \(a_0>0\)：
\(E m_R\ge a_0\)、\(E m_R^2\le2\)。
Paley–Zygmund 得
\(\mathsf Q(m_R\ge a_0/2)\ge p_0=a_0^2/8\)。
截断的只是被测试的占据测度，原 source 始终是完整 Gaussian。

### 3.2 能量、容量和覆盖数

在 SQ 上，MMS 的实际方向比较给

\[
 G(i-j)\le C\lambda_RR^{-3/2}
           (1+|i-j|_\infty)^{-3/2},
 \qquad i,j\in B_R.
\]

对角 \(i=j\) 已由 SQ 的过去尺度包络支付。定义有限正则核容量

\[
 \operatorname{Cap}_s(A)=
 \left[
   \inf_{\nu\in\mathcal P(A)}
    \sum_{i,j}\frac{\nu_i\nu_j}{(1+|i-j|_\infty)^s}
 \right]^{-1}.
\]

约定 \(\operatorname{Cap}_s(\varnothing)=0\)。这是本稿明确给定的离散核定义；没有把它自动等同于某个连续容量，
也没有删掉对角项。原两次访问上界给

\[
 E\!\left[
  R^s\sum_{i,j}\frac{\mu_R(i)\mu_R(j)}
                     {(1+|i-j|_\infty)^s}
 \right]
 \le C R^{s-3/2}
       \sum_{r=0}^{2R}(r+1)^{1/2-s}.
\]

右边在每个固定 \(0<s<3/2\) 时一致有界；端点为 \(O(\log R)\)。
将能量小事件与上述正质量事件相交，只花费 Markov 预算，无需
独立性。样本内用 \(\nu=\mu_R/m_R\) 得

\[
 \boxed{\quad
 \mathsf Q\{\operatorname{Cap}_s(C\cap B_R)\ge c_sR^s\}
       \ge p_0/2,\qquad 0<s<3/2,\ R\in SQ.
 \quad}
\]

端点同理给 \(cR^{3/2}/\log(2+R)\)。在同一容量事件上，所有
\(1\le\ell\le R\) 的直径不超过 \(\ell\) 的覆盖数同时满足
\(N_\ell(C\cap B_R)\ge c_sR^s/(1+\ell)^s\)。
这里没有构造随机集合的标度极限或宣称其 Hausdorff 维数。

### 3.3 磁化预测所需的核与两项真实缺口

实际目标势核是

\[
 K_R^F(i,j)=\frac{V_RG(i-j)}{F_iF_j}.
\]

其非负线性预测容量有准确 Rayleigh 表达式

\[
 \operatorname{Cap}_R^F(A)
 =\sup_{\substack{b_i\ge0,\ b\ne0\\\operatorname{supp}b\subset A}}
   \frac{(\sum_i b_iF_i)^2}
        {V_R\sum_{i,j}b_ib_jG(i-j)}
 \le \frac{E[E(X_R\mid\sigma_A)^2]}{V_R}\le1.
\]

该下界机制与先前 3.3.4 PC 的思路明确相接，不声称首次引入回归
容量。新占据试测度的期望能量中 \(F_iF_j,V_R\) 全部抵消，得到

\[
 E\sum_{i,j}\mu_R(i)\mu_R(j)K_R^F(i,j)
 \le\mathfrak B_R:=
 \frac2{\lambda_R^2}\sum_{i,j\in B_R}w_iw_jG(i-j)^2
 \le C\log(2+R).
\]

因此同类正概率事件只给
\(\operatorname{Cap}_R^F(C\cap B_R)\ge c/\mathfrak B_R
\ge c'/\log(2+R)\)。
这不是最优容量的对数上界，不能据此断言常数下界不可能；
它准确标出当前这个试测度证明的损失。

即使去掉这项对数，结论仍属于 \(C\)。已知嵌入只有 \(S\subset C\)，
容量单调性给 \(\operatorname{Cap}(S)\le\operatorname{Cap}(C)\)，
方向不能反用。空间容量向原 odd native 的传递，以及实际源方向的
统一正幅度，仍需新的模型估计。固定 \(R\) 的真实自由外盒、完整
闭合分量记录和全 source 混合先行，最后才沿 SQ 变尺度。

## 4. MF：满足质量谱律仍可全时间宏观无信息

### 4.1 明确有限模型

取 \(n\) 个顶点的完整图，所有边耦合
\(K_n=\operatorname{arctanh}((1-\varepsilon_n)/n)\)，均匀 source
\(w_i=1\)。设 \(X_n=\sum_i\sigma_i\)、\(\chi_n=EX_n^2/n\)。
原 source 势、方差和 rate 是
\(F_i=\chi_n\)、\(V_n=n\chi_n\)、\(q_i=1/\chi_n\)。
常数 source 是 \(G/\chi_n\) 的特征值一方向，所以其 source-weighted
谱参照在每个 \(n\) 上已经精确等于 \(\mathrm{Exp}(1)\)。

采用同一个原 ordered source law、其原 odd 分量 \(S_n\) 和同一
current 加独立 vacuum 的完整分量 \(C_n\)。取
\(\varepsilon_n\downarrow0\)、\(n\varepsilon_n^2\to\infty\)，则

\[
 \varepsilon_n\chi_n\to1,\qquad
 X_n/\sqrt{V_n}\Longrightarrow N(0,1)
 \quad\hbox{且所有固定矩收敛},
\]
\[
 \boxed{\quad
 q(S_n)\xrightarrow{W_3}\mathrm{Exp}(1),\qquad
 q(C_n)\xrightarrow{W_3}\mathrm{Exp}(1),\qquad
 P(S_n=C_n)\to1.
 \quad}
\]

这强于仅有正一阶质量和若干矩上界。3.3.4 SR27--SR31 先前已经给
固定耦合连通路径上正 native 质量与缺陷趋零共存的反例，本稿明确
归属。这里新增的基准强度是同时支付精确 source 谱参照、两种质量的
\(W_3\)、增长磁化率及下面完整时间的 posterior law。

### 4.2 路径子律与第三矩的支付

高温奇子图展开给原 native 恰为单路径、长度 \(k\) 的精确子概率

\[
 p_n(k)=
 \frac{(n)_{k+1}t_n^k\Xi_{n-k-1}(t_n)}
      {n\chi_n\Xi_n(t_n)},\qquad 0\le k<n.
\]

\(k=0\) 保留重复物理根。对 vacuum 奇子图，固定顶点落入简单环的
并合界控制分区函数比例，给一个显式
\(h_n=(1-\varepsilon_n)^n+O((n\varepsilon_n^2)^{-1})\to0\)；
实际 native 大小与参数 \(\varepsilon_n\) 的正整数几何律之间的
TV 不超过 \(h_n\)。正偶装饰则另以条件偶 multiplicity 概率
\(1-\operatorname{sech}K_n\le t_n^2\) 支付。没有把奇支撑当成完整
正支撑。

磁化 Gaussian 全矩由 Hubbard 一维混合直接证明，显式处理
\(n\varepsilon_n^2\to\infty\) 的四次余项与支配收敛。
第三矩收敛另按三标记全相同、恰两点相同、全不同计算四阶平方
\(J_3\to0\)，再用已证明的原 DE 恒等式

\[
 E\{M^3+3M\Gamma+6T\}=6+6J_3.
\]

正余项与弱指数律共同迫使 \(EM^3\to6\)；由此才取得 \(W_3\)。
仅有 \(EM^3\le10\) 并不足够，这个一致可积性问题没有略过。
嵌入耦合仅用于质量支配，不用于要求独立 current 的命中公式。

### 4.3 全时间后验界与发散的微观熵

再要求 \(n\varepsilon_n^3\to\infty\)，例如
\(\varepsilon_n=n^{-1/4}\)。每条边的 heat-bath influence 在任意外场
下不超过 \(t_n\)。有限单调耦合给：钉住任意 \(k\) 个点时，全部
磁化的期望变化至多 \(2k/\varepsilon_n\)。Gaussian 观测后验只是
同一 pair-Ising 模型加实际外场，因此该确定界在每个输出和所有
时间同时成立。设 \(\widehat X_n=X_n/\sqrt{V_n}\)，则

\[
 \boxed{\quad
 E\sup_{t\ge0}
 W_1\!\left(
   \mathcal L(\widehat X_n\mid\mathcal K_t),
   \mathcal L(\widehat X_n\mid\mathcal G_t)
 \right)^2
 \le \kappa_n:=\frac8{n\varepsilon_n^3}\to0.
 \quad}
\]

所有坐标 oscillation 至多 \(2L/\sqrt{V_n}\) 的目标也有相应
\(L^2\kappa_n\) 过程界。真实两-filtration 漂移、早时间过程界和
晚时间 \(1/T\) MMSE 相接，给归一化源的无权积分

\[
 \int_0^\infty E\sum_iq_i
 |\operatorname{Cov}(\widehat X_n,\sigma_i\mid\mathcal K_t)
  -\operatorname{Cov}(\widehat X_n,\sigma_i\mid\mathcal G_t)|^2dt
 \le\kappa_n+6\sqrt{\kappa_n}\to0.
\]

另一方面，任意单点条件场的绝对值小于一，条件熵具有固定正下界。
链式条件熵与 \(\,E|S_n|/\chi_n\to1\,\) 给

\[
 c_*E|S_n|\le H(\sigma_{S_n}\mid U_n)
                \le(\log2)E|S_n|,\qquad
 H(\sigma_{S_n}\mid U_n)\longrightarrow\infty.
\]

所以正质量、正确谱形状、增长磁化率乃至发散的簇自旋熵，仍不能在
一般 pair-ferromagnet 类中单独保证正宏观后验差。本例改变了相互作用
图，不能冒充三维最近邻模型满足全部 SQ 空间性质时的反例。
RC 正是引入本例未支付的实际空间信息。

## 5. ES：正 extinction 质量的实际法则

采用 3.3.1 P22/SE/KS 的原 synchronous parity 查询及其原停止规则。
设原查询结束图为 \(H_\beta\)，
\(\ell=1-V_{H_\beta}(w)/V\)、\(l=E_\mu\ell\)。
已发表的来源恒等式是

\[
 0\le l\le\delta,\qquad
 E_\mu\mathcal X_1/V=2-2\delta+l,\qquad
 E_\mu\mathcal X_2/V=l.
\]

本批没有重新声称这些正响应等式。新的问题是：当第一项趋于二时，
其实际 changed-source 法则把质量放在哪里？

令 \(c_4=3-2\delta\)。四物理标记法则 \(\mathsf Q_4\) 以
\(w_aw_bw_xw_yG_{abxy}/(c_4V^2)\) 选标记，并抽边界
\((a\triangle b\triangle x\triangle y,0)\) 的两 currents。
算法仍按原 NOMINAL 边界 \((a\triangle b,0)\) 初始化，
在首次出现 nominal 剩余源不可行的分支被杀死，记为 \(K\)。
设 \(E_{ab|xy}\) 为完整正支撑中两指定对各自连通，
\(\mathcal A\) 为四标记同分量，\(B=E_{ab|xy}^c\)。

总记录 switching 与三配对分割给
\(\mathsf Q_4(E_{ab|xy})=1/c_4\)、
\(\mathsf Q_4(\mathcal A)=\delta/c_4\)。
KS 的 first-killed-prefix 消去，按各自 source 正确归一化，给
\(\mathsf Q_4(K)=(2-2\delta+l)/c_4\)。
关键新步骤是逐记录证明正常停止必属 \(E_{ab|xy}\)，并在
\(E_{ab|xy}\setminus\mathcal A\) 中用未查询的另一分量
\(x\)--\(y\) 路径证明 nominal completion 始终可行。因此

\[
 \boxed{\quad
 K=B\mathbin{\dot\cup}(K\cap\mathcal A),\qquad
 \mathsf Q_4(B)=\frac{2-2\delta}{c_4},\qquad
 \mathsf Q_4(K\cap\mathcal A)=\frac l{c_4}.
 \quad}
\]

对 \(\delta<1\)，嵌套事件的条件混合给精确等式

\[
 \boxed{\quad
 d_{\rm TV}\bigl(\mathsf Q_4(\cdot\mid K),
                \mathsf Q_4(\cdot\mid B)\bigr)
 =\mathsf Q_4(\mathcal A\mid K)
 =\frac l{2-2\delta+l}.
 \quad}
\]

这比较同一个 coloured marked experiment 中的两个条件法则；
从未对 coloured killing 事件非法使用总记录 switching。
若 \(\delta\to0\)，killing 概率趋于 \(2/3\)，但其条件法则趋向
两个替代配对扇区，各占一半，而真正碰撞所占比例趋零。

另在原记录上用一桥第一色损失 \(L_{1,k}\) 加权，定义
\(\widehat\mu_1(d\beta,k)=
L_{1,k}\mu(d\beta)/[V(2-2\delta+l)]\)。则

\[
 \widehat\mu_1\{L_{1,k}/L_{2,k}\le L\}
       \le \frac{Ll}{2-2\delta+l}.
\]

这给此明确损失加权法则中的放大比逃逸，不能改写成未加权原记录的
高概率结论。有限连通图先证明，固定源尺度的完整 marked current、
真正删边图可行性和 killed-tail passage 再按 KS 完成；不要求 SQ，
也不把固定源可积性变成尺度一致估计。新的分解解释了正 P22
extinction 质量为何不能直接用作原 native 的正 NPG 见证。

### 5.1 提交前新到 P23 的归属与一个 SQ 强化

提交前刷新发现 3.3.1 已在 16:59:47 UTC 的
[4825e9fa](https://github.com/TheorySwampland/ising-model/commit/4825e9fab40d862f52de04ed085cb2b318fd624c)
发表 P23。本批 ES 主稿和完整审查均先于对该新稿的读取形成。
随后完整核读的
[ME](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-marked-extinction-localization.md)
已给四标记 expected-extinction 边缘 \(\nu_1\) 与质量二的
cross-Wick 测度 \(\Xi\) 的非负差，
\(\|\Xi-\nu_1\|_{\rm var}=2\delta-l\)，以及归一化边缘 TV 上界
\((2\delta-l)/2\)。因此“正 extinction 的渐近替代配对解释”在
本批发表时已有同行先发结果，应作为同期独立推导的重合部分归属。

两份结果的法则范围仍有具体区别。P23 明确只对四标记边缘给出
domination，不声称 joint-history domination；ES 证明的是同一
完整 coloured law 上的确定
\(K=B\mathbin{\dot\cup}(K\cap\mathcal A)\)，及条件 TV 的精确等式
\(l/(2-2\delta+l)\)。参照 \(\mathsf Q_4\mid B\) 也不同于
\(\Xi/2\)。ES 的损失加权逐桥响应比逃逸，和 P23 的查询 horizon
逃逸是两个不同的陈述。新到来源没有被倒填成 ES 成稿前已经读过。

P23 ME28 在真实无限临界原 law 中给
\[
 \frac{E_{\mu_R}\mathcal X_{1,R}^{\le n}}{V_R}
 \le\frac{4\chi_{2n}}{\lambda_R}
        +C\frac{(n+1)^3}{R^3}.
\]
本批另写并复核 [SH](../work/source-extinction-sq-horizon.md)：
RC 的同一 SQ 包络使
\(\chi_{2n}/\lambda_R\le C((n+1)/R)^{3/2}\)，\(1\le n\le R\)，故
\[
 \boxed{\quad
 \frac{E_{\mu_R}\mathcal X_{1,R}^{\le n}}{V_R}
 \le C\left[
       \left(\frac{n+1}{R}\right)^{3/2}
       +\left(\frac{n+1}{R}\right)^3\right],\quad R\in SQ.
 \quad}
\]
任意确定 \(n_R=o(R)\) 的早期贡献因此消失，不需要缺陷趋零。
若另在该 SQ 子列上 \(\delta_R\to0\)，晚期归一化总响应趋于二；
令 \(j=k+1\) 为同一损失加权法则中选中的查询编号，则准确有
\[
 \lim_{u\downarrow0}\ \limsup_{\substack{R\to\infty\\
                 R\text{ 沿该缺陷趋零的 SQ 子列}}}
 \widehat\mu_{1,R}\{j/R\le u\}=0.
\]
没有声称 \(j/R\) 紧或存在极限，也没有给原未加权停止时间的下界。
P23 的先有 all-real \(o(R^{2/3})\) 窗口与这里受 SQ 限制的
\(o(R)\) 窗口分别保留；这是晚期来源组合后的新增推论。

P23 的 finite-island 稿另给实际 NS 停止图中 whole-component
普通 source 质量和 first-detachment cut 的预算，但没有补出原
odd native 的正容量或正后验下界。全部新到来源、三条其他 peer
更新的有界筛查和实际阅读范围见
[晚期来源记录](../input/batch18-late-source.json)。

## 6. TI：全轨迹微观信息与磁化方向积分

在原 native 实验中令
\(m_i=E(\sigma_i\mid\mathcal G_t)\)、
\(m_i^+=E(\sigma_i\mid\mathcal K_t)\)。直接对有限 hard 模式的后验熵
应用 Itô，再依次去掉有限 observer 与 hard cutoff，得到

\[
 I(\sigma_S;Y_{[0,T]}\mid U)
 =\frac12\int_0^T E\sum_iq_i(m_i^+-m_i)^2dt.
\]

每个原 Gaussian rate 严格为正，全时间轨迹通过
\(Y_i(t)/(\sqrt{q_i}t)\to\sigma_i\) 同时恢复全部可数自旋。
重复物理根确保原 native 非空，fresh 零场自旋保留一位熵，故

\[
 \boxed{\quad
 \int_0^\infty E\sum_iq_i(m_i^+-m_i)^2dt
 =2H(\sigma_S\mid U)\ge2\log2.
 \quad}
\]

允许等式两边为 \(+\infty\)。固定 \(R\) 的 \(\sum_iq_i<\infty\)
支付有限时间 passage；没有预设 \(E|S|<\infty\) 或一个统一恢复时间。

在固定 \(R\)，对与 \(U\) 无关的有界自旋目标 \(F\)，相应的源方向量是

\[
 \mathcal B_F(t)=E\sum_iq_i
 |\operatorname{Cov}(F,\sigma_i\mid\mathcal K_t)
  -\operatorname{Cov}(F,\sigma_i\mid\mathcal G_t)|^2.
\]

固定几何 law、只对 fresh spin 做 \(e^{sF}/Ee^{sF}\) 倾斜时，
两观测的 Fisher information 差是
\(J_F(t)=E|E(F\mid\mathcal K_t)-E(F\mid\mathcal G_t)|^2\)。
两边全时间都恢复 \(F\)，所以其终时差是零。
保留真实两-filtration 漂移后，准确端点公式为

\[
 \int_0^\infty\mathcal B_F(t)\,dt
 =2\int_0^\infty E[Z_F(t)\beta_F(t)]\,dt-J_F(0).
\]

没有正的免费终时边界项。这里得到的一般下界为
\((\sqrt{\operatorname{Var}F}-
\sqrt{\operatorname{Var}F-J_F(0)})^2\)，会随初始 gain 消失。

一个精确原 native 基准已足以检验这种转移：取 \(n\) 个独立公平
Ising 自旋和均匀 source，原 endpoint law 只选均匀的 \(a=b=I\)，
原 current 为空但保留 \(S=\{I\}\)。此时
\(q_i=1\)、\(V=n\)、\(\delta=1/n\)。
对 \(F=n^{-1/2}\sum_i\sigma_i\)，scalar channel 的
\(m=\tanh Y\)、\(v=1-m^2\) 给

\[
 \int_0^\infty\mathcal B_F(t)\,dt=1/n,\qquad
 E\sup_{t\ge0}|Z_F(t)|^2\le4/n,\qquad
 \int_0^\infty E\sum_iq_i(m_i^+-m_i)^2dt=2\log2.
\]

这些常数来自解析生成元与恢复端点，不是数值 Gaussian 求积。
独立自旋基准没有满足临界 SQ 质量谱律；MF 另行补上正确谱形状及
增长熵，RC 则继续追踪两类有限基准都不能代替的三维空间输入。

## 7. 证明、来源与实际计算

四份主稿各有一份完整非作者审查：RC 作者 A、审稿 B；MF 作者 root、
审稿 C；ES 作者 B、审稿 root；TI 作者 C、审稿 A。晚期 SH 连接
另由 root 成稿、C 完整非作者复核；所用 P23 与 RC 输入和加权
查询编号单独绑定，没有将这份连接算成一次数值执行。
审稿人见过任务提纲或摘要，均按非盲非作者审查记录，不标为外部或
盲审。每份审查绑定具体作者字节，逐项检查假设、法则、重复标记、
归一化、极限次序和未付接口。RC 审后只有开头状态行更新，旧数学
冻结与新状态身份的精确对应另行绑定；其他主稿的作者冻结措辞不
代替现已附上的审查结论。

来源与执行身份见 [batch18-source.json](../input/batch18-source.json)，
RC 的详细来源另见
[original-component-riesz-capacity-source.json](../input/original-component-riesz-capacity-source.json)。
3.3.3 SQ 的已发表 logarithmic-bubble/MMS 链、3.3.1 KS 的已发表
critical-current finiteness 链和本 unit DE/NW/NPG/FNC 的已审输入
按明确范围采用。全文读过当前稿不等于新全文重审其全部原始论文
祖先。MF 的概率极限与 TI 的熵公式均在稿内直接证明，没有用一个
未核读的外部定理补上关键缺口。

| 新校准 | 实际覆盖 | 真实执行与限制 |
| --- | --- | --- |
| [MF Python](../check/mean-field-native-mass-gap.py) / [stdout](../check/mean-field-native-mass-gap.json) | 6 个有限 fixture；140 个 spin atoms、33,930 个 parity candidates、31,375 个五类 current candidates；独立 Gibbs、parity path 与 complete-component 递推及重复标记 \(J_3\) | root 作者运行 1 次，PASS；候选数不是全部合法记录数；不模拟临界尺度 |
| [ES Python](../check/source_extinction_pairing_separation_exact.py) / [stdout](../check/source_extinction_pairing_separation_exact.json) | 4 个 fixture、756 个 compressed candidates、3,912 个合法四标记 atoms；实际 nominal 可行性和精确扇区等式 | B 作者运行 2 次，弱版及逐点增强版均 PASS；未复跑 peer P22 程序 |
| [TI Python](../check/trajectory-information-source-gap.py) / [stdout](../check/trajectory-information-source-gap.json) | 4 个 \(n\) 模型、12 个 mixed posterior fixture、1,410 个有理等式；完整 root/pin 条件化及生成元 | C 作者运行 1 次，PASS；没有 Gaussian 求积或数值时间积分 |
| RC / SH | 原模型确定性壳和、容量共事件及实际 early-query 归一化 | 纯解析证明及各自完整非作者审查，无数学数值程序 |

合计三个新数学程序、四次作者执行；没有把哈希检查、文件整合或
阅读已有 stdout 计作独立程序运行。最终完整报告另作范围审查，
身份和相对链接检查单独记录。有限程序校准系数和实际有限法则，
无限体积与尺度结论依靠正文证明及其明确采用的来源。

## 8. 当前剩余任务与路线上实际改变

原问题仍有三项共同缺口：固定纯幂规范下非零全 law 与全实 mesh
唯一性；原模型的严格非 Gaussian 幅度；高阶 Schwinger 核的完整
特殊共形/Ward 控制。此前自动矩桥、标量 OS、旋转和条件 Riesz
识别不能填入这些缺失的原模型输入。

本批把 native 正见证路线推进到更明确的位置：

1. 在同一既有 SQ 上，已经有原完整簇的空间容量正事件。应研究
   真正 odd native 占据、路径和完整簇附加部分的关系，或直接构造
   native 的源核试测度。仅用 \(S\subset C\) 不能完成这个方向。
2. 实际预测核产生了精确 \(G^2\) bubble 预算。去掉现有试测度的
   对数损失需要新的几何或源对齐估计；不得把较弱 Riesz 核的常数
   预算直接移到目标核。
3. 若采用 P22 正响应，应保留真实 changed-source 权重与本批识别的
   配对扇区。正 killing 总质量已经有替代配对解释，真正碰撞部分
   只有 \(l\) 预算，不能当成现成下界。
4. 若采用信息论，应直接估计磁化目标的后验或 covariance 方向。
   全轨迹恢复 microscopic spins 产生的正熵没有提供该方向的
   常数传递。MF 同时满足正确质量谱律的基准还排除了只补质量
   谱形状就完成这一步的推断。

这些是具体已证界、精确失败机制和待估接口。它们没有证明原题
不可解，也没有把研究终点改成某个有限模型或 Gaussian 极限。
