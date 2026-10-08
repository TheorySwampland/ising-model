# 原 reserve 捕获与 W² 接受接触成本

日期：2026-10-08，第十四批。固定 main 3e02da8521761cc4eb9cde1e75f6026c16565fb2，
tree 45fb2888826361d9261de65d627c3f58cff23fbf。
本稿继续 [AC](accepted-cost-response.md) 的原接受积分及 [AD](accepted-domain-response.md) 的局部插入成本。
同行 native reserve 的原 law 和有限证书方法已完整读取并按本用途重构；
精确来源、缓存身份及采用范围见 [来源索引](../input/native-recovery-source.json)。

新的有限结论是：真实不连接接受律中的一类接触成本，能由原物理碰撞概率支付。
固定合法 base 后，先在删除目标 base 分量的域内揭示 reserve，最后留下目标边界上的独立捕获试验。
这一操作给准确指数恒等式，而不只是一个路径二阶矩下界。
把 base 改写成最终内部记录上的独立抽稀，再优化辅助揭示比例，
对至多经过 D 条可抽稀边的接触得到 O(D+1) 系数的原接受平均界。
辅助比例不改变源、partner、原两电流或忘掉辅助标签后的接受测度。

这只支付靠近真实奇边分量的**直接接触**，没有支付 AD 的全部局部偶消息。
AC 的小偶分量事件也不限制可串联的奇分量数量。
本稿没有得到固定热时间的严格正四阶差或原题的非 Gaussian 共形极限。

## 1. 原物理 law 与不连接次概率

H 为有限自由零场铁磁图，现存边 \(J_e>0\)；零耦合边可删去。
w≥0 固定，\(F_x=\sum_aw_aG_H(x,a)\)，原 partner
\(\pi^x(a)=w_aG_H(x,a)/F_x\)。
先按任意确定根对概率 ρ 抽 x,y，其支撑满足 \(F_xF_y>0\)，再独立按原 πx、πy 抽 a,b，
取边界 x△a、y△b 的两条原电流 n1,n2。记此概率为 \(\mathsf P_\rho\)。
重复标记只消去奇偶源，根和 partner 的物理标签都保留。
\[
 E=\{x\leftrightarrow y\text{ in }\operatorname{supp}(n_1+n_2)\},
 \qquad r=\mathsf P_\rho(E),\qquad
 \mu=\mathbf1_{E^c}\mathsf P_\rho,\quad \mu(1)=1-r.
 \tag{NR1}
\]
在非连接上，K,L 是 x,y 的完整正支撑分量。
AC3 已逐内部记录证明：在 L 内交换两色并忘掉外部双 vacuum 后，
\[
 \mu=\mathbf1_{K\cap L=\varnothing}W_H(K,L)^2
       \rho(x,y)Q_H^x(dK)Q_H^y(dL).
 \tag{NR2}
\]
这里 Q 是 sourced-plus-vacuum 的完整分量 law；物理实验 NR1 仍只有两条 sourced currents。
本稿所有积分均为这一未归一 μ，允许保留内部两色奇偶和正支撑。
\[
 h=\mathbb P_{\rho Q_H^xQ_H^y}(K\cap L\ne\varnothing),\qquad
 J=\int\log W\,d\mu,\qquad r\ge h-2J.
 \tag{NR3}
\]
根对为原 \(\nu\otimes\nu\) 时 r=δ；
采用原固定热时间根对时，r 仍是原 PR 的响应，不重新选 surviving 根。

## 2. 原奇边并集和可变辅助 reserve

固定原四标记及两条完整奇偶场。定义
\[
 O=\{e:n_{1e}\text{ 或 }n_{2e}\text{ 为奇数}\},\qquad
 p_e=\tanh^2J_e.
 \tag{NR4}
\]
这是**两个奇边场的并集**，不是总电流的模二异或图。
两条都为奇数的边也在 O；不要把它错当作待抽稀边。
在 O 外，两计数均为偶，准确的正支撑概率为
\(1-\operatorname{sech}^2J_e=p_e\)，且逐边独立。
这是对原 factorial current 权重分别求 cosh 和 sinh 得到的条件 law，
不对原奇偶场施加新的倾斜。

取确定辅助参数 \(0\le\eta<1\)，独立抽
\[
 B_\eta=O\cup\mathcal B_0,\qquad
 \mathbb P(e\in\mathcal B_0)=\eta p_e,\qquad
 \mathbb P(e\in\mathcal B_1)=q_e^\eta
       =\frac{(1-\eta)p_e}{1-\eta p_e}.
 \tag{NR5}
\]
因为 \((1-\eta p_e)(1-q_e^\eta)=1-p_e\)，
\(B_\eta\cup\mathcal B_1\) 恰有原支持 law。
O 上的辅助变量无作用。给定整个 base、奇偶与标记后，
尚未读的 reserve 仍为独立 Bernoulli；保留所有无标记 base 分量。
η=1/2 就是同行 NB 的分层，η=0 则仅 O 被强制。
改变 η 是同一原实验的不同辅助表示，不是改变物理耦合。
记
\[
 r_\eta=\mathsf P_\rho\{x\leftrightarrow y\text{ in }B_\eta\}\le r,
 \qquad
 \alpha_e^\eta=-\log(1-q_e^\eta)
 =\log\frac{1-\eta p_e}{1-p_e}.
 \tag{NR6}
\]

## 3. 删除目标 base 分量后的真实捕获

给定 base 记录，先处理 x,y 已在同一 base 分量的通道：最终必连接，贡献 rη，
没有不连接接受质量。
在其余通道中，令 C 为 y 的完整 base 分量，x∉C。
在诱导图 \(H\setminus C\) 内揭示 reserve，并记 x 的完整分量为 K°。
所有 K°–C 边的 reserve 尚未读取，也没有 base 边跨出 C。
由近邻图路径的首次进入 C：
\[
 x\leftrightarrow y\text{ in }B_\eta\cup\mathcal B_1
 \quad\Longleftrightarrow\quad
 \text{至少一条 }E(K^\circ,C)\text{ 的 reserve 边打开}.
 \tag{NR7}
\]
不需要把目标以外的无标记分量删掉；它们全部参与 K°。
在完全揭示 \(H\setminus C\) 的 reserve 后，再定义
\[
 Y_\eta=\sum_{e\in E(K^\circ,C)}\alpha_e^\eta.
 \tag{NR8}
\]
则条件非连接概率正好是 \(e^{-Y_\eta}\)。
其它 C 的边界边、以及 C 内的 reserve，可继续独立抽取，不影响此判定。
在非连接上原完整根分量 K 就是 K°，而 C⊂L。

更准确地，若 \(\lambda_\eta\) 是原 marks/parities/base、
在 x∉C 通道及 \(H\setminus C\) reserve 上的未归一 law，则
\[
 \lambda_\eta(1)=1-r_\eta,\qquad
 d\mu_{\rm reduced}=e^{-Y_\eta}d\lambda_\eta.
 \tag{NR9}
\]
这里 reduced 只忘掉该判定不需的 reserve；没有将 λ 归一。
因此有限图上准确成立
\[
 \boxed{\quad
 \int(e^{Y_\eta}-1)\,d\mu=r-r_\eta,\qquad
 \int e^{Y_\eta}\,d\mu=1-r_\eta.
 \quad}
 \tag{NR10}
\]
Y 在 μ 上按 K 与目标 base C 解释。
尤其 \(\int Y_\eta\,d\mu\le r-r_\eta\)，
\(\mu(Y_\eta\ge u)\le(r-r_\eta)/(e^u-1)\) 对 u>0 成立。
这个界不含 \(1/(1-r)\)。r=1 的零接受退化按下段处理。

有限图每条 reserve 的关概率都严格正，故 base 不连接就有正条件非连接概率。
因此 r=1 当且仅当 rη=1；同理，每个零接受源通道不引入不存在的条件 law。
根重合或跨两组标记重合时，原各对的奇路径已使 base 相连，自动属于 rη 通道。
本稿没有删除这些对角贡献。

NR7 允许在已揭示的 reserve 中选择 K°，但最后用于捕获的边完全未读。
这不同于看完所有 reserve 后再挑一个“成功路径”套 NB 的无偏证书；
后者会破坏其一阶矩。此处的自适应选择有明确的剩余独立边，NR9 给其准确密度。

## 4. 回到同一个最终接受记录：内部抽稀捕获率

给定原两电流的奇偶及最终支撑 F。
在双偶且占据的边上，
\[
 \mathbb P(e\in\mathcal B_0\mid e\in F)=\eta,
 \tag{NR11}
\]
因为分子为 ηpe、分母为 pe。各边仍独立。
双偶但未占据的边两层皆关，O 边始终在 base。
可以先按奇偶与最终支撑构造分层标签，再按原 law 补回计数；
若已经保留了完整计数，也可独立添加同样的标签核。
这给 NR1 原 law 的辅助扩充，其物理边缘不变。

在 μ 的一个完整记录上，C 必在 L 内。
故 C 的条件 law 只需在 L 中保留全部 O 边，
并对 \(F\setminus O\) 的每条占据边独立以概率 η 保留。
记该有限抽稀期望为 \(\mathbb E_\eta^L\)，y 的抽稀分量为 \(C_y^\eta\)，
并令
\[
 \kappa_{\eta,L}(v)=\mathbb P_\eta^L(y\leftrightarrow v).
 \tag{NR12}
\]
所有未带根的 O 分量保留在这次计算里。
NR10 因而可以只用最终内部记录写成
\[
 \boxed{\quad
 \int\mathbb E_\eta^L
 \left[\exp\!\left\{\sum_{e\in E(K,C_y^\eta)}\alpha_e^\eta\right\}-1\right]
 d\mu=r-r_\eta.
 \quad}
 \tag{NR13}
\]
对指数取线性下界，得实际捕获概率加权的接触预算
\[
 \int\sum_{\substack{e=\{u,v\}\\u\in K,\ v\in L}}
 \alpha_e^\eta\,\kappa_{\eta,L}(v)\,d\mu
 \le r-r_\eta.
 \tag{NR14}
\]
NR13–14 不要求逐点捕获概率下界；其被积量是有限内部 percolation 和，
可作为真实数据入口。

设 \(\ell_e=\log\cosh J_e=-\tfrac12\log(1-p_e)\)。
log 的凹性给
\(\log(1-\eta p_e)\ge\eta\log(1-p_e)\)，所以
\[
 \alpha_e^\eta\ge2(1-\eta)\ell_e,\qquad
 \int\sum_{e=\{u,v\}\in E(K,L)}
       \ell_e\kappa_{\eta,L}(v)\,d\mu
 \le\frac{r-r_\eta}{2(1-\eta)}.
 \tag{NR15}
\]
该有限不等式不需临界温度上界或三维几何。

## 5. 按未强制边距离支付接触：线性代价

对 v∈L，定义
\[
 d_L(v)=\min_{\gamma:y\to v,\ \gamma\subset F|_L}
                |\gamma\setminus O|.
 \tag{NR16}
\]
O 边花费零，双偶占据边花费一；在完整 L 上连通，所以距离有限。
它收缩的是**全部 O 分量**，不是只保留带标记的奇分量。
选一条最小路径，保留其可抽稀边的概率为 \(\eta^{d_L(v)}\)，故
\(\kappa_{\eta,L}(v)\ge\eta^{d_L(v)}\)。
对整数 D≥0，设
\[
 T_D(K,L)=\sum_{e=\{u,v\}\in E(K,L)}
                 \ell_e\mathbf1_{\{d_L(v)\le D\}}.
 \tag{NR17}
\]
NR15 给 \(\int T_Dd\mu\le r/[2(1-\eta)\eta^D]\)。
对 D≥1 优化 η，取 \(\eta=D/(D+1)\)；对 D=0 直接取 η=0，
得到
\[
 \boxed{\quad
 \int T_D\,d\mu\le c_Dr,\qquad
 c_0=\tfrac12,\quad
 c_D=\frac{(D+1)^{D+1}}{2D^D}
       \le\frac{e(D+1)}2\ (D\ge1).
 \quad}
 \tag{NR18}
\]
这里 η 只用于证明，TD 和原 μ 本身都不依赖 η。
固定半分层会给指数损失，允许同一物理 law 的辅助分层优化后变为线性损失。
特别 d=0 是 y 在原双奇边并集中的完整分量，允许 y 为孤点。

还有不选 D 的可和权重预算。对 NR15 用
\(\kappa\ge\eta^d\)，乘 \(2(1-\eta)\) 后在 η∈[0,1] 积分：
\[
 \boxed{\quad
 \int\sum_{e=\{u,v\}\in E(K,L)}
       \frac{\ell_e}{(d_L(v)+1)(d_L(v)+2)}\,d\mu
 \le\frac r2.
 \quad}
 \tag{NR19}
\]
有限图 Tonelli 合法。常数来自
\(\int_0^1(1-\eta)\eta^d\,d\eta=1/[(d+1)(d+2)]\)。
这不去掉深层接触的惩罚权重。
交换 x,K 与 y,L 可得另一侧的同一界；
若对“任一侧距离≤D”的接触计数，用 union bound 得 \(2c_Dr\)，不能免费取其中较小距离而仍沿用 cD。

## 6. 与 AC 好历史及 AD 成本相接

固定第一分量的一个确定插入顺序 π。AD19 给
\[
 \log W\le T_{\rm all}+\mathsf C_H^\pi,\qquad
 T_{\rm all}=\sum_{e\in E(K,L)}\ell_e.
 \tag{NR20}
\]
在临界三维，整条右侧逐记录≤5|K|，可用 AC19。
以 C(K)=5|K| 定义该稿的同一好事件 Gε，不按好事件重新归一。
把剩余成本明确写成
\[
 \mathcal R_{D,\varepsilon}
 =\int\mathbf1_{G_\varepsilon}
       [T_{\rm all}-T_D+\mathsf C_H^\pi]\,d\mu\ge0.
 \tag{NR21}
\]
NR18 与 AC 的坏历史预算给
\[
 J\le c_Dr+\mathcal R_{D,\varepsilon}+\varepsilon(1-r).
 \tag{NR22}
\]
代回 NR3，0<ε<1/2 时得到
\[
 \boxed{\quad
 r\ge
 \frac{[h-2\mathcal R_{D,\varepsilon}-2\varepsilon]_+}
 {1+2c_D-2\varepsilon}.
 \quad}
 \tag{NR23}
\]
这一式已经把有限未强制边距离内的全部直接接触，从待证明的小误差中移到原 r 一侧。
但 \(\mathcal R_{D,\varepsilon}\) 还含深层接触及全部 AD 局部偶消息，目前没有足够的小量估计。
对原固定热时间使用既有 r 与 δ 的 PR 转接时，D、ε须先固定；
令 D 随 N 增长会损失分母，不能据此宣称固定正幅度。

NR5–19 的 reserve 恒等式与接触预算也在给定 marks/parities 的任一兼容纤维中成立，
其右侧必须使用该纤维的真实连接概率，而不是无条件 r。
回到 μ 的平均才使用原 partner 和原奇偶分布。
NR21–23 使用 AC 的原接受平均尾；不能在任意固定两色奇偶纤维上重新声称相同尾。

## 7. 两个必要的失败记录

第一，线性 D 代价不能无条件改为统一常数。
在长有限路径上取两个端点为根，各自 partner 等于自身，并条件两电流奇偶均空。
这是真实双 vacuum 通道，剩余支撑为独立 Bernoulli(p)，p=tanh²J。
有 n 条边时，r=p^n。在根不连接且恰缺一条边的记录中，
两根分量相邻，该边的右侧距离 d 可为 0,…,n−1。
其余非连接记录没有 K–L 接触。
所以该条件 law 下准确有
\[
 \frac{\int T_D\,d\mu}{r}
 =\min\{D+1,n\}\frac{(1-p)\log\cosh J}{p}.
 \tag{NR24}
\]
J→0 时后一个系数趋于 1/2；对任何固定 J>0，n>D 时仍线性增长。
这是一般有限图/纤维界的校准，不是原三维 Gaussian 平均的反例。

第二，AC 的偶分量控制不强迫 dL 有界。
在三维格点中放一列互不相交的小 plaquette，每两个相邻 plaquette
用两条直边及一个中间顶点连接；把每个 plaquette 的边赋为第二 current 的奇计数一，
连接边赋为偶计数二，第一 current 在 L 内为零。
所有奇度源相消，可在首 plaquette 保留 y=b 的双根标记。
总奇边 O 为全部小圈，每条连接走廊是独立的三顶点正偶分量；
最后一个小圈上的 v 却满足 dL(v)=2m，其中 m 是已走过的走廊数。
在其旁取一个未占据跨边相邻的独立 K 根，x=a；
其余边计数全零。此配置能放进真实自由立方盒，原 Gaussian 端点权严格正，因而有正有限概率。
所有正偶分量大小≤3，满足 AC 的阈值，但 dL 可任意大。
额外盒内边均保持零计数，不影响这一逐记录构造。
该配置可能极罕见，不能据它断言实际平均余项大。

这两条机制说明，需估计可串联奇分量及接触处的实际捕获概率，
不能仅改进单个偶装饰大小的指数尾。

## 8. 同行采用边界、验证与极限

3.3.4 的 native-collision-bridge 与非作者 review 已全文读完。
本稿采用 NB1–NB4 的原奇偶/padding 机制并独立重构；
NB 的重叠证书能量、完整 base 收缩及稀有纤维警示作为方法对照。
没有采用其 susceptibility 下界、plane 临界值、全部旧占据/定位链作为新证明前提。
本稿的有限新结论在任意正有限耦合成立，不需这些尺度输入。

3.3.2 的 native-collision-and-occupation 审读也已全文阅读。
其 one-native/independent-augmented 比较已存在，缺口是原实际相交正下界；
其物理占据对象是非连接上的完整 union 分量，不能替换成一条 native 奇分量。
这里没有重新采用其整个源转移或 infinite-record 链；
只以这些明确区别校准本稿的 law 命名和未解范围。

准确有限校准使用有理 p 与 η，检查 reserve 指数恒等式的指数因子
\((1-\eta p)/(1-p)\)、base 已连接项和内部抽稀捕获率；
不截断整数电流，不将测试当作临界证明。
四顶点枚举覆盖全部 64 个简单环境图、729 个环境/强制子图对，
在四个 η 值上核对 46656 个指数恒等式和 212992 个捕获距离不等式；
另核对 4416 个删目标捕获概率及 63 个长路径系数，全部通过。
这些是条件 Bernoulli 定理的精确校准，包括比可实现 current 奇偶纤维更广的强制图；
没有重新枚举完整 Gaussian 源混合或所有整数计数。
脚本、输出与本稿冻结指纹在来源索引中保留。

所有主式先在有限原源、有限自由盒成立。
完整 Gaussian 保留既有顺序：固定实 N,t，外盒 M→∞，源截断 S→∞，最后 N→∞。
对 NR23 可直接取同一原实验的上下极限；不要求先构造无限外部奇偶纤维、
无限 reserve 条件 law 或 W 的无穷配分商。
当前得到的是一部分原接受成本的真实平均支付及剩余成本的更窄接口，
不是正非 Gaussian 幅度、全标度 law、Ward 恒等式或 Möbius 协变的完成。
