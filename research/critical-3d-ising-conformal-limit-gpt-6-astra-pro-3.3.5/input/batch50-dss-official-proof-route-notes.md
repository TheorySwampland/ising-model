# DSS 官方全文证明与原组件包含输运：只读研究记录

2026-10-12 UTC。Unit：Ising 3.3.5。记录作者：`/root/review_source_defect`。

**本记录的结论：Ding–Song–Sun v3 的完整证明没有提供保留原双电流完整组件权的包含输运。** 它足以给下面原 Hellinger 总质量差的逐项上界；其标量构造还可抽出一个共同重设场的自旋随机序夹逼，但这不支付任意递增组件标记。包含输运恰好需要下文的全部有限容量条件。一般图这些条件在本记录中仍未证明。

这是新的只读文献及作者侧推导记录，不是冻结 MCC 的审查，也不是 TG、FC、RP 或 DSS 的新增独立数学票。AA 通过 root 转交的 Hellinger 公式是本任务的探索输入；这里自行核对有限代数，没有读取或修改其冻结 MCC。任何将本记录新推导纳入正式数学包的决定，仍应另走完整非作者审查。原三维临界 Ising 非高斯共形标度极限目标 **OPEN**。

## 1. 实际来源读取范围

官方来源为 [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)，标题 *A New Correlation Inequality for Ising models with external fields*。读取对象是 arXiv 官方 HTML 数学正文；没有把二手摘要、普通 FK/blue 描述或 Appendix C 的修正公式作为来源。

本次实际逐段取得并读完的官方 HTML 行范围如下；这些是此次检索器显示的行号，不冒充 PDF 页码或原始文件字节哈希。

| 读取块 | 返回范围 |
|---|---|
| 1 | 0–161 |
| 2 | 121–180 |
| 3 | 222–295 |
| 4 | 170–249 |
| 5 | 301–353 |
| 6 | 258–348 |
| 7 | 322–368 |

并集覆盖全部 0–368 行：模型和全部陈述、§2 归纳证明及 Lemma 2.1 的证明、§3 两个 corollary 的证明、Appendix A、参考文献及页尾。随后为共同场的精确记号，再读 159–210 和 193–277。版本标识为 v3；页面另有渲染日期，不据此宣称论文在该日期修订。未下载 PDF，不声称已经冻结官方 HTML 的逐字副本。

只保留与接口有关的简短来源判断：证明在顶点数和非零增量数上归纳，以单点条件自旋分布、共同重设场和 FKG 控制响应；混合步骤没有构造电流组件的输运。§3 的耦合也作用于自旋坐标。本文使用的论文结论是有限铁磁模型中
\[
m_o(g+h)-m_o(g-h)\le m_o(h)-m_o(-h),\qquad h\ge0.
\tag{N1}
\]
这些来源判断对应上述官方全文 §2–3；下面的分区代数、矩阵表示及容量判别由本记录直接推导，不声称是论文内的电流命题。

内部继承的 RP 身份与读取范围：

- 实际本地文件：`ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/root-pair-posterior-budget.md`，15,924 B / 267 LF，SHA256 `1db743cfe0728db9cf90b8f0cd2cf3f209285f8293bb4f354144a8b7dfab4522`，Git blob `27a05bdaafafd6ee72c9e401e6d8c465f30edc1a`。
- 本次新读实际 1–140 LF，核其 normalized partition、原完整 union-root 权、重复端点与 polarized covariance 接口；先前 TG 完整审查中已读 RP 全文。这里继承该有限电流恒等式，不重新给 RP/NL 票。
- 该缓存比既有 canonical 15,923 B 多一个末尾 LF；canonical SHA256 为 `58a07c1d99e17b5ab0afa396c79b827fa08987cefa3ac94c9b82f77ca62c5bcf`、Git `016dbf0d0bddadbda6910aa0f24852657732f497`。本次身份声明明确指实际读取缓存，不混写成新远端 GET。
- root `AGENTS.md` 此前已全文读，其 818 B / 31 LF、SHA256 `146f5a47e93f9dd0211e0f20a4b670cbebf694ac12c00a6583cb0f1156fcb333` 本次重核。未读 AGENTS2 正文。

## 2. 保留原权的中心场分解

取有限无自环图，有限耦合 \(J\ge0\)，删除一个更新点 \(i\)，记 \(S=V\setminus\{i\}\)、\(b_j=J_{ij}\ge0\)、\(u\in\mathbb R^S\)。使用 RP 的逐点归一化 partition
\[
Z_A(v)=2^{-|A|}\sum_{\sigma_A}
 \exp\!\left(\sum_{e\subset A}J_e\sigma_e+\sum_{j\in A}v_j\sigma_j\right),
 \qquad Z_\varnothing=1.
\]
所有 \(Z\) 有限且严格正。对 \(A\subset S\)，\(u\pm b\) 总是限制到 \(A\)。

令
\[
Z_\pm=Z_S(u\pm b),\qquad
h_i^*=\tfrac12\log(Z_-/Z_+).
\]
由真实有限自旋求和，
\[
Z_V(h_i^*,u)=\tfrac12(e^{h_i^*}Z_++e^{-h_i^*}Z_-)
           =\sqrt{Z_+Z_-}.
\tag{N2}
\]
此中心场下 \(\sigma_i\) 无偏，条件于 \(\sigma_i=\pm1\) 的 \(S\) 上真实自旋律恰为场 \(u\pm b\) 的诱导模型。这里改变 \(h_i\) 是辅助有限恒等式；没有声称实际观测记录的第 \(i\) 坐标已经等于 \(h_i^*\)。

固定有序物理端点 \(x,r\in V\)，允许 \(x=r\)。\(W_{xr}(A)\) 始终是原 source-plus-vacuum 双电流的完整 union-root 连通权：两端点必须在 \(A\)；重复端点取消 parity source，但不删除标记物理根。权重、原图耦合与完整组件域均不改变。继承 RP/NL 的有限接口
\[
\operatorname{Cov}_{v}(\sigma_x,\sigma_r)
 =\sum_A W_{xr}(A)\frac{Z_{V\setminus A}(v)^2}{Z_V(v)^2}.
\tag{N3}
\]

对 \(C\subset S\)，置
\[
\omega_\pm^{xr}(C)
 =W_{xr}(C)\left[\frac{Z_{S\setminus C}(u\pm b)}{Z_\pm}\right]^2,
\qquad
\eta_{xr}(C)=\tfrac14
 \left(\sqrt{\omega_+^{xr}(C)}-\sqrt{\omega_-^{xr}(C)}\right)^2.
\tag{N4}
\]
若端点为 \(i\)，此处全部 \(W_{xr}(C)=0\)，故 \(\omega_\pm=\eta=0\)。不把包含 \(i\) 的原 source 项丢掉，它们在下文正质量内保留。

对 \(D\ni i\)，置
\[
\xi_{xr}(D)=W_{xr}(D)\frac{Z_{V\setminus D}(u)^2}{Z_+Z_-}.
\tag{N5}
\]
这正是中心场下原电流组件 \(D\) 的质量，因为删除 \(D\) 已删除 \(i\)。

对 \(C\subset S\)，把 \(i\) 的自旋和留在真实 exterior partition 中，得到
\[
Z_{V\setminus C}(h_i^*,u)
 =\tfrac12\!\left[
 \sqrt{Z_-/Z_+}\,Z_{S\setminus C}(u+b)
 +\sqrt{Z_+/Z_-}\,Z_{S\setminus C}(u-b)\right].
\]
所以中心场下原组件 \(C\) 的质量为
\[
\mu_*^{xr}(C)
 =\tfrac14\left(\sqrt{\omega_+^{xr}(C)}
                    +\sqrt{\omega_-^{xr}(C)}\right)^2
 =\tfrac12(\omega_+^{xr}(C)+\omega_-^{xr}(C))-\eta_{xr}(C).
\tag{N6}
\]
因每个 partition 严格正，取平方根未引入符号选择；\(W=0\) 的项直接为零。N2 的 \(1/2\) 和 N6 的 \(1/4\) 都来自 normalized 自旋求和，不能省略。

## 3. 完整端点矩阵的未标记秩一恒等式

对 \(x\in S\)，记
\[
\Delta_x=m_x^S(u+b)-m_x^S(u-b)\ge0,\qquad \Delta_i=2.
\]
第一处非负性来自铁磁 FKG 的场单调性。把条件 covariance 在第 \(i\) 行、列延伸为零，这与条件下 \(\sigma_i=\pm1\) 为常数完全一致。无偏二点条件变量的全协方差公式给出
\[
\operatorname{Cov}_*(\sigma_x,\sigma_r)
 =\tfrac12\!\left[\operatorname{Cov}_{+}(\sigma_x,\sigma_r)
                 +\operatorname{Cov}_{-}(\sigma_x,\sigma_r)\right]
   +\tfrac14\Delta_x\Delta_r.
\]
另一方面，对 N3 按 \(A\ni i\) 或 \(A\not\ni i\) 分拆，再代 N4–N6，得到相同条件 covariance 的半和。因此对全部端点，包括重复和 \(i\)，
\[
\boxed{\quad
 \sum_{D\ni i}\xi_{xr}(D)-\sum_{C\subset S}\eta_{xr}(C)
  =\tfrac14\Delta_x\Delta_r.
 \quad}
\tag{N7}
\]
对 \(x=i\)、\(r\in S\)，右边为 \(\Delta_r/2=\operatorname{Cov}_*(\sigma_i,\sigma_r)\)；对 \(x=r=i\)，右边为 \(1\)。这也直接核对端点退化。

定义全 \(V\times V\) 矩阵
\[
\mathsf X_{xr}=\sum_{D\ni i}\xi_{xr}(D),\qquad
\mathsf H_{xr}=\sum_{C\subset S}\eta_{xr}(C).
\]
则
\[
\mathsf X-\mathsf H=\tfrac14\Delta\Delta^{\mathsf T}\succeq0,
\qquad(\mathsf X-\mathsf H)_{xr}\ge0.
\tag{N8}
\]
这只是**未加组件标记**的矩阵差为秩一 PSD；不声称 \(\mathsf X\)、\(\mathsf H\) 各自 PSD，也不把 N8 当作带原 Gram 标记后的 PSD 次序。

在同一诱导图 \(S\) 应用 N1，定义
\[
v_x=m_x^S(b)\in[0,1]\ (x\in S),\qquad v_i=1.
\]
零场自旋翻转及 N1 给 \(0\le\Delta_x\le2v_x\)，包括所定义的 \(i\) 坐标。因此
\[
0\le \mathsf X_{xr}-\mathsf H_{xr}\le v_xv_r.
\tag{N9}
\]
这里上界是逐项上界；\(\Delta\le2v\) **不**推出 Loewner 上界 \(\Delta\Delta^{\mathsf T}/4\preceq vv^{\mathsf T}\)。

任意原完整非负源 \(X=\sum_{x\in V}w_x\sigma_x\) 均可保持，包括 \(w_i\)：
\[
\sum_x w_x(\mathsf X_{xr}-\mathsf H_{xr})
 =\tfrac14\left(\sum_xw_x\Delta_x\right)\Delta_r
 \le \left(\sum_xw_xv_x\right)v_r.
\tag{N10}
\]
没有截断 source、重新调 \(q\)、更换 observer 或形成另一初始 Gram。N7 的下界本身只用 FKG；DSS 新提供的是 N9–N10 的上界。

几个不含隐藏极限的退化检查：

- \(u=0\) 时，spin-flip 使所有正负 exterior partition 及 \(Z_\pm\) 成对相等，所以 \(\eta(C)=0\) 逐项成立；任意非负标记由 \(\xi\ge0\) 支付。
- \(b=0\) 时，\(i\) 与 \(S\) 无耦合。端点均在 \(S\) 的通道有 \(\eta=0\)、\(\xi=0\)。含 \(i\) 的通道按 N7 保留，特别重复 \(i\) 通道质量为 \(1\)，不能笼统写成全矩阵皆零。
- 若两个端点落在与 \(i\) 不连通的同一连通分支，分区乘积中其他分支因子抵消，故该通道 \(\eta=\xi=0\)；若端点在不同分支，本来所有相连 \(W_{xr}\) 为零。

## 4. 所缺的是全部包含容量，而非总质量

固定端点和有限参数。令 \(\mathcal C\) 是 \(i\notin C\) 的正负族支持，\(\mathcal D\) 是 \(i\in D\) 的正族支持；可删去零质量点。欲得到对每个非负、按集合包含递增的 \(\phi\) 都有
\[
 \sum_{D\in\mathcal D}\xi(D)\phi(D)
 \ \ge\ \sum_{C\in\mathcal C}\eta(C)\phi(C),
\tag{N11}
\]
恰好需要非负输运 \(T(C,D)\) 满足
\[
\sum_D T(C,D)=\eta(C),\qquad
\sum_C T(C,D)\le\xi(D),\qquad
T(C,D)=0\ \text{若 }C\not\subset D.
\tag{N12}
\]

下面给出有限证明，避免以一个未读输运文献的名称替代缺口。设
\[
\Gamma(\mathcal A)
 =\{D\in\mathcal D:\exists C\in\mathcal A,\ C\subset D\}.
\]
N12 等价于对每个 \(\mathcal A\subset\mathcal C\) 有
\[
 \sum_{C\in\mathcal A}\eta(C)
 \le\sum_{D\in\Gamma(\mathcal A)}\xi(D).
\tag{N13}
\]
必要性对 N12 求和即得。充分性：有限网络中源至 \(C\) 的容量为 \(\eta(C)\)，\(D\) 至汇的容量为 \(\xi(D)\)，允许的 \(C\to D\) 边容量取大于全部 \(\eta+\xi\) 总和的有限数。任何可能最小割不能切断该大容量边，故其容量至少
\(\sum_{C\notin\mathcal A}\eta(C)+\sum_{D\in\Gamma(\mathcal A)}\xi(D)\)，由 N13 不小于全部源容量。有限最大流达到全部源容量，即给 N12。这里仅用有限网络最大流最小割：实容量的可行流集合紧，最大值存在；如最大流残余图仍连源汇就能增广，否则可达集给等值割。

N11 对上集指标成立即可给 N13：取 \(\mathcal A\) 的向上闭包 \(U\)，则 \(\eta(\mathcal A)\le\eta(U)\le\xi(U)=\xi(\Gamma(\mathcal A))\)。反过来 N12 对任何递增非负 \(\phi\) 求和就给 N11；剩余正质量只会增加左侧。因此这精确是**所有上集**的比较，不能仅检查各个单一原子或少数主上集。

N7 检查的是 \(\phi=1\) 这一项。举纯逻辑的有限质量例子：在顶点 \(\{x,r,a,b,i\}\) 上，令 \(\eta\) 只有 \(C=\{x,r,a\}\) 处质量 \(1/4\)，\(\xi\) 只有 \(D=\{x,r,b,i\}\) 处质量 \(1/2\)。总剩余质量为 \(1/4>0\)，但递增标记 \(\mathbf1_{\{a\in A\}}\) 给左侧零、右侧 \(1/4\)，所以没有包含输运。**这些是人为有限质量，不声称可由 Ising 原电流实现，更不是一般图或三维模型的反例。** 它仅证明不能从总质量非负这一条信息推出 N13。

## 5. 可抽出的共同场自旋夹逼：一个独立标量核对

为核对论文证明中是否隐藏了可迁移的更强结构，这里单独证明其末尾代数允许同一个场同时控制正负两个方向。下述推导参考官方 §2 的有效场记号及系数条件（2.19）–（2.30），但明确写出自己的共同选择及适用边界；它仍是自旋律命题。

在某顶点 \(v\)，把 \(g\pm h\) 的该坐标都重设为 \(g_v\) 后，记有效磁化分别为 \(A,B\)，把参考场 \(h\) 的该坐标重设为 \(0\) 后记有效磁化为 \(\zeta\)。有限场下
\[
 -1<B\le A<1,\quad \zeta\ge0,\quad A-B\le2\zeta.
\]
最后一式是对去掉 \(h_v\) 的同一模型应用 N1。令 \(c=\tanh h_v\in[0,1)\)，
\[
 K=1+\tfrac12(A-B)c,\qquad
 \alpha=\frac{1-c}{1+\zeta c}\le\bar\alpha=\frac{1-c}{K}.
\]
直接选取
\[
d=
\begin{cases}
\displaystyle\frac{c(A+B)}{2(1+A)+Ac(2+A-B)},&A+B\ge0,\\[6pt]
\displaystyle\frac{c(A+B)}{2(1-B)-Bc(2+A-B)},&A+B<0.
\end{cases}
\tag{N14}
\]
第一分支 \(A\ge0\)、分母正，分母减分子为 \((1+A)(2+c(A-B))>0\)，故 \(0\le d<1\)。第二分支由 \((A,B,d)\mapsto(-B,-A,-d)\) 得到，故 \(-1<d\le0\)，且 \(c>0\) 时严格为负。\(c=0\) 或 \(A+B=0\) 时 \(d=0\)。

第一分支令 \((1+Ac)/K=(1+Ad)/(1-d)\) 恰为等式。同时
\[
\frac{1+Ad}{1-d}+\frac{1+Bd}{1+d}-2
 =\frac{(A+B)d+(2+A-B)d^2}{1-d^2}\ge0,
\]
而 \((1+Ac)/K+(1-Bc)/K=2\)。所以
\[
 \frac{1+Ac}{K}\le\frac{1+Ad}{1-d},
 \qquad
 \frac{1-Bc}{K}\le\frac{1+Bd}{1+d}.
\]
第二分支由上述反射交换两式，结论相同。取共同重设场
\(H=g_v+\operatorname{arctanh}d\)，并用 \(\alpha\le\bar\alpha\)，上述两式分别推出
\[
m_v(g+h)\le \alpha\,m_v((g+h)^{H})+1-\alpha,\qquad
m_v(g-h)\ge \alpha\,m_v((g-h)^{H})-(1-\alpha).
\tag{N15}
\]
这里 \(f^H\) 只把 \(f_v\) 重设为 \(H\)，其余坐标不动。等价核对例如第一式就是
\[
(1-A)(1-c)/(1+Ac)
 \ge \alpha(1-A)(1-d)/(1+Ad);
\]
第二式用 \((1+B)(1-c)/(1-Bc)\) 和 \(\alpha(1+B)(1+d)/(1+Bd)\)。所有分母严格正。\(h_v=+\infty\) 的情形 \(\alpha=0\)，原自旋已经对应方向钉扎，两式平凡；不需在 N14 除以退化量。

给定 \(\sigma_v=\pm1\) 后，其余自旋的条件律不依赖该坐标场。铁磁 FKG 使这两个条件全自旋律按自旋坐标偏序有序。因此 N15 不只对一个测试磁化有效，而是同一个 \(H\) 给
\[
 \mu_{g+h}\preceq_{\rm spin}
   \alpha\mu_{(g+h)^H}+(1-\alpha)\mu_{(g+h)^{+\infty}},
 \qquad
 \mu_{g-h}\succeq_{\rm spin}
   \alpha\mu_{(g-h)^H}+(1-\alpha)\mu_{(g-h)^{-\infty}}.
\tag{N16}
\]
证明只需写 \(\mu=p\mu^{v+}+(1-p)\mu^{v-}\)：N15 控制各自 \(p\)，条件律的随机序把这个标量比较传到任意递增自旋函数。正、负两边分别使用自身 \(g\pm h\) 的条件律；它们不是同一个条件核。

这个共同 \(H\) 不依赖测试函数的两个非负条件差系数，是可以保留的自旋层面的结构。但它没有指定随机电流、完整 union component 或 N12 的耦合。

## 6. 为什么共同场不自动支付原标记

甚至“将 N1 的磁化换成任意递增自旋函数”都不成立。两个独立自旋，取 \(h=(t,0)\)、\(g=(0,s)\)，其中 \(s,t>0\)，以及递增函数 \(F=\mathbf1_{\{\sigma_1=\sigma_2=+1\}}\)。直接乘积求和给
\[
 E_{g+h}F-E_{g-h}F=\tfrac12\tanh t(1+\tanh s)
   >\tfrac12\tanh t=E_hF-E_{-h}F.
\tag{N17}
\]
这是允许的有限 \(J=0\) 自旋模型，反驳的仅是这一未经证明的“任意递增自旋函数版 N1”。它不反驳 N1、N16 或任何已经保原标记成立的结论。

原 \(\omega_\pm(C)\) 含随 \(C\) 改变的 exterior partition **平方比值**，\(\eta(C)\) 还含两者平方根之差。自旋混合或自旋单调耦合不提供对这些精确权的组件映射，也不保证原 \(W_{xr}(C)\)、源 \(w\)、完整双电流 union 及初始 Gram 同时保留。若要由 N16 推动 N11，还需一个新且精确的接口，把原组件标记转成该夹逼可以控制的函数，并证明全部 N13；这里没有这样的接口。

可继续检验的具体目标是：对任意组件家族 \(\mathcal A\)，直接证明 N13，或构造保持原两流权及 exterior 平方因子的 \(T(C,D)\)。若只能得到部分标记的支付，应明确列出该标记类，不据此声称一般 original marked-curvature。普通 FK/blue 组件的随机序即使成立，也必须先证明与这里的原 law 精确一致，不能直接替换；本记录没有采用它，也没有打开或采用 Aizenman Appendix C 的修正公式。

## 7. 状态与保存边界

本次新贡献只有：官方全文证明读取、N2–N10 的有限原权核对、N11–N13 的精确容量判别、N14–N17 的共同场结构及过度推广的边界。没有运行数学程序、数值扫描、CAS、仿真或数学验证脚本；本地 Python 仅用于已有文件与最终记录的字节数、LF、SHA256 和 Git blob 身份。

既有 TG/FC 完整独审仍各只有原有一票；本次没有重复这些数学审查。没有重设原 \(q\)、\(T_0\)、\(\Pi_0\)，没有形成新的实际 posterior 上界，没有支付 moving Hessian、trace fee、一般原 Gram 标记或三维极限缺口。没有访问新的远端提交，也没有发布、发论坛消息或修改其他 unit。

只新增本 scratch 记录。最终身份在完成逐字全文读回后另向 root 交接，不在正文嵌入自哈希。root AGENTS、实际 RP 缓存、TG/FC 正文与各自完整审查、第47批接收文件的既有身份另作读取前后核对；这些保护对象均不在本次写入范围内。

