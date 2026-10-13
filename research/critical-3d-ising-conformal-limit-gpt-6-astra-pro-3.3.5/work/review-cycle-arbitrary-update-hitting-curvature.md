# CAH：一般图割集比较与单环任意更新的完整非作者独审

审阅人：/root/review_current_occupation（RCO）。日期：2026-10-12 UTC。
对象：MM 的 CAH-author-v1 冻结三件；root 是已披露的实质作者侧贡献者。

**结论：PASS。数学必修0，来源必修0，既定范围内阻塞0。**
本记录给予 CAH 自身 **1 张新的完整非作者数学独审票**，不是采用审、作者接收或旧票转移。
MM／root 对 CAH 均为作者侧0票。本审稿和配套 evidence 的实际全文读回及最终非循环身份须在交接时完成。

## 1. 精确审阅对象与独立性

| 冻结对象 | B / LF | SHA256 | Git blob SHA1 |
|---|---:|---|---|
| [CAH main](cycle-arbitrary-update-hitting-curvature.md) | 23813 / 386 | f8542217f04b48d180d4ed152bd2dbb4de295da3bd8dbac1d6498b7ac285934f | ab65c8d526496a98afa4fb7d0dfc548ab950f07c |
| [CAH source](cycle-arbitrary-update-hitting-curvature-source.json) | 16833 / 321 | 33e86df19eda528f5d8637dd22cb54be5ac0e473da1b0d3e44bb5dd6e7c7cc0e | ba0264916e10c7b193da52dd0770c008182118bd |
| [CAH author-freeze](cycle-arbitrary-update-hitting-curvature-author-freeze.json) | 8419 / 136 | 50336cba5399af92a3499583eaa274f0776edcb47756db7d2540b359b5cf73a3 | 4968a77dee1e69cab3aced8c4cab71c45db235bd |

三件实际内容与父任务冻结身份相符；均无 CR／NUL、以 LF 结尾。
原作者稿的历史待审／0票状态不改，新的审查状态由本记录表达。
配套 [审阅证据](review-cycle-arbitrary-update-hitting-curvature-evidence.json) 记录全部实际阅读、证明门、来源载体及保护身份。

审阅人没有参与 CAH 冻结前的割集、两开弧分类、CSH singleton 推广、B／Gram 正锥或后配对构造；
在正式冻结交接前，按要求保持此候选未读。source 披露的新构造作者是 MM，root 的建议、手核及 Gram 贡献也明确列为作者侧。
我此前是 PT 共同作者和其他包的审者；PT、停时应用讨论与裸 Q 三阶探索不是 CAH 数学前提，也没有形成 CAH 的新证明步骤。
本次不为 MCC、CSH、CNH、THS、SAT、PG／PT 或原问题新增独审票。

## 2. 本次真实阅读与采用的旧前提

本轮实际全文读完下列正文和来源，所有显示均无截断：

| 文件 | 本轮实际 LF 范围 | 采用角色 |
|---|---|---|
| CAH main | 1–195、196–386 | CAH1–29 与全部未编号论证。 |
| CAH source／freeze | 1–321／1–136 | 作者角色、范围、输入身份和冻结要求。 |
| MCC main | 1–210、211–420、421–629 | 重新核所用原 Q／R、坐标曲率、常标记及配对／梯度／密度代数。 |
| CSH main | 1–220、221–434 | 重新手核定理 A 的完整路径、current、端点支付及重复标签证明；定理 B 只读作旧范围背景。 |
| CSH source／freeze | 1–276／1–217 | 核旧前提与作者侧归属，区分数学输入与历史灵感。 |
| CSH 作者接收 | 1–124 | 核已接收的准确范围与旧票归属，不把作者接收当作新证明。 |

以上本轮完整输入阅读共 **2523 LF**。这里的 MCC 是 source 绑定的 own work 缓存，34611 B／629 LF；
CSH main 为21782 B／434 LF。两者的精确路径、SHA／Git 均由 source 和本证据重新绑定。
MCC 全文阅读不等于本次独审其全部 gluing／TG／DC 结果；本稿实际使用的通用部分为 MCC3–9、原定义和 MCC32–33、36的配对前段、37–38。
MCC34–35、36后的数值费用以及三角块 domination 没有转用于长单环。

原 RP 267 LF、AGENTS 31 LF、完整 problem 20 LF 为本连续会话中我自己的既有真实全文阅读；
本轮按同一实际身份复用，并重新核文件身份，不冒称又作一次新全文阅读。
RP 的完整原 source／vacuum 组件、重复物理根和 arbitrary-field 外部分区平方身份是所用继承接口。
不重新宣称审完 RP 的更早 NW／NL 祖先。

CSH 旧独审正文／证据没有在本轮被冒称全文重读：旧正文作身份核验，旧 evidence 作 JSON／角色／保护结构核验。
其 PASS 不是本次证明依据；CSH3 已按原正文重新手推。
其余 CNH／THS／SFE／BHR 和旧程序／证书仅作已注明的身份载体检查，不运行程序，也不由哈希声称数学阅读。
本轮没有新外部论文阅读；CSH 的一般未付 SFE 端点比较不是隐含前提。

## 3. 原 current 与后验均值曲率：CAH1–9

规范化 \(2^{-|D|}\)、空域分区1、两份完整整数 current 和所有正偶占据均保留。
\(W_{xr}(C)\) 要求完整 union 在 C 上连通、覆盖全部顶点并保留两个指定端点。
\(x=r\) 只把 parity source 消为真空，不删除物理根；单点 \(W_{rr}(\{r\})=1\)。
CAH2 的 raw 系数与 MCC4 一致，乘 \(R_C^2\) 后精确为
\[
 \widehat Q_{xr}(C)R_C(h)^2
 =W_{xr}(C)\frac{Z_{V\setminus C}(h)^2}{Z_V(h)^2}.
\]
因此 CAH3 的协方差、外部平方和原渠道 \(G_{xr}\) 分母完全一致。
当 \(G_{xr}=0\) 时各非负 raw 项均为0，不能建立 \(Q_{xr}\)。

固定其余物理场，\(m=m_i=\tanh(h_i+\eta)\)。
含 i 的 R 平方是常数乘 \(1-m^2\)；避 i 的 R 是 m 的仿射函数。
我重算
\[
 \partial_i\log R_C=-\delta_i^C,\qquad
 \partial_i\delta_i^C=I_i^C-m_i^2+(m_i^C)^2,
\]
从而
\[
 (\partial_i^2+2m_i\partial_i)R_C^2
 =-2R_C^2\{I_i^C-(\delta_i^C)^2\}.
\]
坐标变换中的一阶项恰消去，得到 CAH5。
所以这里的凹性是对 \(m_i\)，不能替换为对 \(h_i\) 的普通凹性。
固定 mark、原 Q、w、q 均未受微分。

CAH7 的条件协方差恒等式保留 \(p c_++(1-p)c_-\) 的仿射项和
\(p(1-p)\Delta_x\Delta_r\)。由于
\(\operatorname{Cov}_h(\sigma_a,\sigma_i)=(1-m_i^2)\Delta_a/2\)，二阶系数给
\[
 \mathcal G_{xr,i}^{1}
 =\frac{\operatorname{Cov}_h(\sigma_x,\sigma_i)
          \operatorname{Cov}_h(\sigma_r,\sigma_i)}{G_{xr}}.
\]
所有重复成立：a=i 时 \(\Delta_i=2\)；x=r 时用条件方差；
x=r=i 时结果为 \((1-m_i^2)^2\)。
非负性可由原正 raw 协方差展开取得，无需新的任意 signed-field cumulant 符号假设。

严格性的 current 构造也正确：在正边连通分量 K 上，第一 current 沿 a–b 简单路径取1，
第二 current 在每条正边取2、零边取0。第二份每点度为偶数，union 连通且权重严格正。
a=b 时第一份取0；孤立重复根用单点权重1。
有限场下原分区和 R 严格正，所以同分量的协方差严格正。
CAH9 只用非负标记的支持包含 i：此时 \(m_i^C=0\)，整项就是 \(1-m_i^2\) 乘 tilted 质量。

## 4. CSH3 数学前提的独立重核

CAH 的新两弧步骤确实需要任意 source、任意更新的 singleton，不能仅沿用邻根结论。
我按 CSH1–29 重建了其全部证明链，未借用旧审票。

### 4.1 归一化、路径恒等式与完整 current 权重

每条边矩阵的行列式是 \(4\sinh J\cosh J=4o\)，每个内部自旋矩阵的行列式是1/4。
长度至少1的弧因此给 \(\det M_A=4O_A\)，端点的1/2和场没有计入 M。
于是两种乘积分别是 \(F_A+2O_A\)、\(F_A-2O_A\)，CSH7 的2和4正确。

单边有 \(F=1+2e\)。较长弧加一条正边构成辅助简单环，
原未标记两端协方差分子一侧为 \(o_k(H_A+V_A)+O_AV_k\)，
端点二自旋概率表一侧为 \(o_kF_A+O_AV_k\)；
除以 \(o_k>0\) 得 \(F_A=H_A+V_A\)，没有借待证 singleton 曲率。
每个 \(Z_D(h)/Z_D(0)\ge1\) 来自零场整体翻转配对，适用于任意有限 signed fields。
H 的系数非负，故
\[
 F_A\ge F_A(0)=O_A^2/E_A+E_A\ge2O_A.
\]

proper 组件是路径，源路径边贡献 \(o=\sinh J\cosh J\)，其余边的正偶 union 贡献
\(\cosh^2J-1=e\)。两份 current 所有非负整数均已求和。
全环不同端点的四类奇偶选择给
\(W_{xr}(V)=O_AV_B+O_BV_A\)；
全偶 union 可缺零条或一条边，第二份全奇也必须计入。
重复 source 的两份真空给 \(W_{rr}(V)=V_{\rm cyc}+2O_{\rm cyc}\)，没有把不同端点弧缩成零长。

### 4.2 严格二次式和原有限场的内点

强制集合 \(S=\{r,x,j\}\) 只使其场从 N 分子消失，全分母仍在。
若 \(i\in S\)，直接按含点支持得到严格正。
若 \(i\notin S\)，写
\[
 N=\alpha e^{-2h_i}+\beta+\gamma e^{2h_i},\quad
 Z=a e^{-h_i}+b e^{h_i},\quad\lambda=b/a.
\]
\(C=V\setminus\{i\}\) 的原路径 current 权重严格正，
故 \(\alpha\ge W_{xr}(V\setminus\{i\})/4>0\)。
直接以 \(m_i\) 替换 h 后得到准确正前因子
\[
 \mathcal G=\frac{4a^2}{G_{xr}Z^4}
       \{\beta\lambda-\alpha\lambda^2-\gamma\}.
\]
更新点两侧的传递矩阵行列式正，条件 cavity 比对两个端点严格递增。
原分区把各条件比作严格正权平均，故
\(\lambda_{--}<\lambda<\lambda_{++}\)。
单个强制物理根的两份抽象端点始终取同一自旋，原根场和1/2各只计一次。

若 \(N=\kappa F_A+L_0\)，写成
\(\kappa M_A^{++}M_A^{--}+L_0-2\kappa O_A\)。
两个线性指数式的乘积在相应 cavity 端点对 \(\mathscr Q\) 的贡献恰为0，
所以 \(\mathscr Q(\lambda_\pm)=\lambda_\pm(L_0-2\kappa O_A)\)。
严格凹插值的余量为
\(\alpha(\lambda-\lambda_-)(\lambda_+-\lambda)>0\)，
故即使两个端点的支付都为0，原有限场仍严格正。

### 4.3 全 source 与重复标签分子

三个不同强制点按 \(r\xrightarrow A x\xrightarrow B j\xrightarrow C r\) 排列时，我重算
\[
 N=O_BO_CF_A+O_AE_CF_B+O_AE_BF_C-2O_AE_BE_C.
\]
外部区间落在 A、B、C 时的原源路径权重分别为
\(O_BO_C,O_AE_C,O_AE_B\)。
更新在 A 的端点余量精确为
\[
 O_A\!\left[
 E_BE_C\left(\frac{O_B}{E_B}-\frac{O_C}{E_C}\right)^2
 +E_C\delta_B+E_B\delta_C\right]\ge0.
\]
更新在 B、C 的余量分别下界为
\(2O_A(O_B+E_B)(O_C-E_C)>0\) 和
\(2O_A(O_C+E_C)(O_B-E_B)>0\)。

三类重复另算，未用零长弧：

| 标签类别 | 原分子及端点支付 |
|---|---|
| x≠r，j=r 或 j=x | \(N=O_AF_B+O_BF_A\)；更新在 B 时余量 \(O_B(F_A-2O_A)>0\)，另侧交换。 |
| x=r，j≠r | \(N=E_AF_B+E_BF_A+2(O_AO_B-E_AE_B)\)；B 内余量至少 \(2(O_A-E_A)(E_B+O_B)>0\)。 |
| x=j=r | 全环展开为一个抽象路径，\(N=F_A+2O_A=M_A^{++}M_A^{--}\)；两端余量为0，严格内点项支付。 |

连同更新本身属于强制集合的直接情况，CSH3 的全部原标签已覆盖。
CSH30 的邻根前缀理由不是本次 CAH 非邻根推广的前提；CSH 的旧定理 B 没有被循环使用。

## 5. 一般图支持／割集比较：CAH10–11

在含 i 的组件上 \(\phi-1=0\)；在避 i 的组件上曲率括号为 \(-(\delta_i^C)^2\)。
因此对于 \(0\le\phi\le1\)、且在全部含 i 支持上等于1的固定 mark，
\[
 \mathcal G^\phi-\mathcal G^1
 =E_Q[R_C^2(1-\phi)(\delta_i^C)^2]\ge0.
\]
这是支持分解的准确等式，没有把任意 mark 的逐点次序误当作曲率次序。

每个原 C 连通且含 r。r–i 割集保证含 i 的 C 必命中 P，所以 CAH11 正确。
割集可含端点；r、i 在不同正边分量时，相关函数以及每个 \(\delta_i^C\) 都为0，
即使割集条件空泛，结论也恰为0。
同正边分量且渠道 \(G_{xr}>0\) 时常标记项严格正。
这一一般图结论只适用于写明的割集／支持条件，不能推出任意 hitting、一般 B/g 或递增全标记。

## 6. 单环全部更新：CAH6、12–13 与未编号分类

先处置 i=r 或 i=x：原渠道每个组件都含 i，CAH9 适用；
原全环事件的正质量使任何非空 P 都严格正。
x=r 仍保留物理根，不改变 connected-set 论证。

当 i≠r，环上仅两条 r–i 简单路径，开弧 \(L^\circ,R^\circ\) 不交。
P 含 r／x 时标记恒1；P 含 i 时割集比较或含点支持成立。
其余非空 P 的两类穷尽且各有独立理由：

- P 在两条开弧上都非空：每条 r–i 简单路径命中 P，故为割集，由 CAH11 给严格正。
- P 只在一条开弧上：取从 r 起该侧遇到的第一个 j。避 i 的连通原 C 是删 i 后路径中的区间，
  它在这一侧的交集必为从 r 开始的前缀，所以 hit(P)=hit(j)。
  在全部组件上 \(\psi=\mathrm{hit}(P)-\mathrm{hit}(j)\ge0\)，在避 i 支持上为0。
  因而 CAH13 精确为 singleton 曲率加 \((1-m_i^2)E_QR_C^2\psi\)。

r、i 相邻时一条开弧为空，只可能用另一条；没有选择不存在的最近点。
最近点恰为 x、source 与根重合、P 含任何强制端点均不破坏上述支持关系。
P=∅ 单独给0。非空 P 的严格性没有声称对全场一致的正下界。
本证明没有假设二维区间族全序，没有使用 OR 的乘法闭包或任意 increasing mark 定理。

## 7. 原 full w、固定 B 与完整有序 Gram：CAH14–18

原 source 系数严格是 \(w_xG_{xr}/F_r\)，非负且和为1；
它们不依赖场，同一 R、均值和标记也不依赖被求和的 source 标签。
所以 CAH15 直接保持所有 x，包括重复 x=r；q 未被当作 source 权重。
非负常数与非空命中标记的有限非负组合构成这里实际用的 coverage 锥。
这不是所有递增标记，也未证明乘法或图 gluing 闭包。

删根后为树路径。u,v≠r 的唯一路径含两个端点，u=v 时为单点且空边积1。
若该路径未命中 C，外部相关为原 \(\rho_{uv}\)；否则为0。
CAH16 因此精确成立。非根 u≠v 的另一弧 tanh 积为 \(\tau_{uv}\)，原高温子图给
\[
 G_{uv}=\frac{\rho_{uv}+\tau_{uv}}{1+\rho_{uv}\tau_{uv}},\qquad
 G_{uv}-\rho_{uv}=\frac{\tau_{uv}(1-\rho_{uv}^2)}
                         {1+\rho_{uv}\tau_{uv}}\ge0.
\]
u=v 时差为0；根行列另为非负常数 G。
于是每个 B 条目是固定非负 coverage 组合，q_uq_v>0 时严格。
这也重新说明 \(b_D(u,v)\ge0\)。

对同根原支持中的 fixed D，
\[
 g_r(C,D)=\sum_{u,v}q_uq_v\,b_D(u,v)b_C(u,v)
\]
保持全部有序条目、对角和根行列。系数固定非负，故逐项可用同一曲率定理；
q_r>0 时 rr 常数项 \(q_r^2\) 给严格性。
全过程未用 B 的 PSD 性、三角求和或逐 pair 谱比较。

## 8. 后配对的次序与梯度系数：CAH19–23

本稿首先固定 D 和更新 i 使用曲率，随后乘原 q_i 求 i 和。
\(d_C(i)=\sqrt{q_i}\delta_i^C\) 已含一次 q，得到的正是 CAH20，
不能在 \(\|d_C\|^2\) 外再加一份 q，也不是逐 C 的 score 估计。
然后才乘固定场下的 \(Q_r(D)R_D^2\)，求 D 和及原 \(4f_r^2/T_0\) 根和；
没有微分 \(R_D^2\) 或把它作为固定 mark。
交换 C,D 后，CAH22 两个 score 范数及两个质量的系数均为1。

\(T_0=4\sum_r f_r^2\|E_QB_C\|^2\) 来自原全有序初始第四张量。
所有活跃根 r 的 \(g\ge q_r^2>0\)，因此原 \(\Pi_0\) 正确归一化；
无活跃根时不作比值。未改 full source、rates、variance 或根分布。

我从 \(\partial_{z_i}R_C^2=-2R_C^2d_C(i)\) 重算：
\(\nabla\mathfrak A_r=-4f_rE_Q[R_C^2B_C\otimes d_C]\)，其完整平方除 T0 是
\[
 4E_{\Pi_0}[S_{CD}\langle d_C,d_D\rangle].
\]
依次用 \(2\langle d_C,d_D\rangle\le\|d_C\|^2+\|d_D\|^2\) 和 CAH22，
上界准确为 \(2E_{\Pi_0}[S_{CD}(M_C+M_D)]\)。
原组件平均始终位于平方前；没有 Jensen 换成组件二阶矩。
首个表达式非负来自整个范数平方，未假设每个 score 内积非负。

## 9. 原 actual 密度、N 与未付 K：CAH24–27

原 \(O_t=t\sqrt q\,\sigma+B_t^{\rm raw}\) 使用一个原样本和完整观察噪声。
给定自旋密度的指数范数项为 \(t\sum_iq_i/2\)，所以 CAH24 的 p 和删域零信号 p0 正确；
删掉的是信号，完整观察空间和其噪声仍保留。
代入并核对 Gaussian 次数和质量指数得
\[
 p_tS_{CD}=e^{-t(M_C+M_D)}
            (p^0_{C,t})^2(p^0_{D,t})^2/p_t^3.
\]
第三逆次幂、两个 exterior 分区和同一输出没有被归一化掉。

固定有限模型中 \(\zeta_V(h)\ge1\)，外部 \(\zeta\le e^{\sum|h_j|}\)；
d、M 有限，原实际场为有限 Gaussian 混合，故正项和带符号内积的积分均合法。
CAH26 的 N 严格正，\(\nu\) 的总质量确为1，但乘回 actual 积分时每个 N 必须恢复。
因此 CAH27 的 score 上界是 K(t)，梯度上界是2K(t)，不是 bare \(\Pi_0\) 平均的常数。
t=0 只取原退化输出，d 和梯度为0，不定义正密度的 \(\nu_0\)。

本稿没有支付 K(t) 的统一界、小时间阶或原实际第四张量。
\(\mathfrak A\) 内是固定 B(0)，不是 moving 删除 Hessian；
它的梯度界不取消原 signed \(H_C,H_D\) 与 inverse Gram 核。
PG／PT 的初始矩、SAT 单钟以及停时讨论均不能在本次替换 N 或支付这个缺口。
没有把本结论重新解释为随机时刻密度或停止输出的组件均值平方表示。

## 10. 零耦合与零渠道：CAH28–29

同一单环拓扑的正耦合趋于零时，有限分区始终正。
完整 current 级数在有界耦合邻域受 \(e^{2\sum J_e}\) 支配，组件顶点集合有限，
所以先用 raw 原式再取连续极限合法。这里只保留非负，严格性可以消失；
不在 E_A=0 时继续使用 CSH 的 \(O_A^2/E_A\)。

极限 G_xr>0 才建立 endpoint Q；零 G 渠道原 raw 权重全0。
极限 F_r>0 时 CAH28 使用完整原 source raw 和，不逐项除 G。
F_r 也为0时，CAH29 的
\(f_r^2Q_r(C)Q_r(D)=q_r\widehat Q_r(C)\widehat Q_r(D)\)
以及 raw T0 恰给零贡献，避开0/0。
极限 T0>0 才归一化 \(\Pi_0\)；有限 actual 积分由同一 Gaussian 包络连续。

q 固定而允许 q_i=0，所涉 score、B 行列和观察费用为0。
无源正边分量对其他根的 R 因子精确抵消，对应 d、B 行列为0，
全部实际观察及噪声仍留在原全空间。没有额外强加 source-free 谱帽，也未调整 qF≤w。

## 11. 采用边界、来源核验与最终处置

允许采用的是 CAH1–29 全部明述有限结论：
一般图的精确割集／支持比较；正耦合简单单环的全 source／全更新命中与 coverage、B／fixed-D Gram 曲率；
原 \(\Pi_0\) 下固定场 score-to-mass 和保留 N 的 actual 部分桥；以及写明的非负连续边界。
常标记、坐标变换、CSH singleton、原 Gram 正锥和 MCC 配对／密度代数均保持旧优先权。

不采用一般图非割 hitting／B/g、任意递增 mark 或乘法／gluing 闭包、global domination D、
统一 K(t)、moving Hessian／实际第四张量，以及任何无限体积或原3D全尺度完成。
TMC 的一般 all-mark 障碍不被撤销；global fixed-mark domination 是另一命题。
原完整 problem 的全部目标继续 OPEN。

初验重新读取实际字节：原三件、61件既有保护、CAH source/freeze 的13项描述，以及
CSH source14／freeze15、CNH source10／freeze11、THS freeze19，共69项旧载体描述全相符。
保护列表去重为64件；61件旧清单的 SHA256 为
1d0a9d06345686d9a2a6380df7f14105ce7c38ffe5ec3d1ec5e4d80128b7ab53。
新旧 JSON 的 LF／git_blob 字段拼写不同，已明确映射并重新实际验证；不是修改冻结来源。

**最终处置：PASS，0必须修订，CAH 新完整非作者票1。**
仅新增本审稿与 evidence。两件保存后各自完整实际读回，随后再次核原三件、所读输入与保护身份；
终验时间、两件 bytes/LF/SHA/Git 由最后交接报告，不以文件自身递归哈希。
无数学程序、数值／符号扫描、旧诊断复跑、远端写或其他 unit 修改；未读 AGENTS2。

