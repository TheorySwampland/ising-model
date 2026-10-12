# 第五十六批：单环任意原 source 与命中曲率

日期：2026-10-12 UTC。Unit：**Ising 3.3.5**。

本批采用已分别完成完整非作者独审及真实主要作者接收的 CNH 五件与 CSH 七件，按各自精确假设记录有限单环的 singleton、邻根命中与 fixed-D Gram 曲率。原三维临界非高斯共形全标度极限及全部原要求继续 **OPEN**。

历史 checkpoint batch55–64 已合并为 `eeae4e81405a754d0312424f293e7496583c1cb0`。自然第55批 PG 已发布为 `fa6fdeae29dc130681241f080832edcf9318a0b1`；[其实际收据](../input/batch55-publication-receipt.json)记录14件472846B固定提交raw全部相等。本自然第56批另建报告，不覆盖恢复的历史第56批路径。

## 1. 本批采用的两个精确结果

本批采用 [CNH](../work/cycle-neighbor-source-hitting-curvature.md) 与 [CSH](../work/cycle-source-complete-hitting-curvature.md)。两者都在有限简单单环上工作，至少三个顶点，每条耦合严格正且有限，所有物理场独立取任意有限实数，允许混合符号。它们保留原两份整数 current 的全部占据数、原根组件和完整外部分区平方。

| 对象 | source 与更新条件 | 本批采用范围 |
|---|---|---|
| CNH | 根 r 与 source b 恰为更新 i 的两个不同邻居 | 每个非空集合的命中标记、其非负 coverage 组合、原固定 B 条目及同根 fixed-D 完整有序 Gram 曲率非负；给出此条件下的严格性。 |
| CSH 定理 A | 任意原 source x、根 r、更新 i 与 singleton j；允许全部标签重合 | 每个 singleton 标记的坐标均值曲率严格正。 |
| CSH 定理 B | 任意原 source x；更新 i 与根 r 相邻 | 所有非空集合命中及其非负 coverage 组合；原固定 B 与同根 fixed-D 完整有序 Gram 非负。 |
| 根更新 | i=r | 每个原组件含 i，任意固定非负标记直接由含点支持支付。 |

CSH 的任意 source 包括 x=r。它将邻根更新的 CNH 特定渠道推广为原完整非负 source 的混合。两个包各有自己的完整非作者审查及真实主要作者接收，不把 CNH 的一票转成 CSH 的票，也不把两票相加为 CSH 的两票。

## 2. 原 current、共同场与曲率坐标

固定原零场相关 G，令 W_{xr}(C) 为 source \(\{x\}\triangle\{r\}\) current 与 vacuum current 的 union 根组件恰为 C 的总权重。指定根仍属于组件；x=r 时仅 parity source 消去。原分区按每个自旋归一化求和，定义
\[
Q_{xr}(C)=\frac{W_{xr}(C)Z_{V\setminus C}(0)^2}{G_{xr}Z_V(0)^2},
\qquad R_C(h)=\frac{Z_{V\setminus C}(h)/Z_{V\setminus C}(0)}{Z_V(h)/Z_V(0)}.
\]
这里的原 G_{xr}>0，重复 source 满足 G_{rr}=1。固定非负标记 \(\phi(C)\)，原同场量与曲率为
\[
U_{xr}^{\phi}(h)=E_{Q_{xr}}[R_C(h)^2\phi(C)],
\qquad
\mathcal G_{xr,i}^{\phi}(h)=E_{Q_{xr}}\!\left[R_C^2\phi(C)
 \{\mathbf1_{i\in C}-(m_i-m_i^C)^2\}\right].
\]
\(m_i^C\) 是原删域均值的零延拓。采用 [MCC](../work/marked-current-coordinate-concavity.md) 的原有限 current 身份，固定其他物理场后
\[
\mathcal G_{xr,i}^{\phi}
=-\tfrac12(1-m_i^2)^2\frac{d^2}{dm_i^2}U_{xr}^{\phi}.
\]
因此本批支付的是后验坐标均值 m_i 下的凹性；原 source、mark、q 和完整分母都固定。它没有把物理场 h_i 的普通二阶导数当成这一曲率。

## 3. 从特定 source 到全部 source 的解析支付

CNH 中避开更新 i 的原组件唯一，为 C_0=V\setminus\{i\}。将原分区写成 \(Ae^{-h_i}+Be^{h_i}=2\sqrt{AB}\cosh(h_i+\eta)\)，严格有限场给 \(|\eta|<J_{ir}+J_{ib}\)。原 singleton 分子在零场的端点费用化为一项解析平方；独立 signed fields 的外部分区平方用全局翻转配对下界支付。再利用标记之差在唯一负支持 C_0 上为零，将 singleton 提升到所有集合命中。完整证明包含全部分区规范化和 current 权重，见 CNH1–17。

CSH 重新处理任意 source 与全部重复标签。将环按强制点 \(S=\{r,x,j\}\) 分弧。每条弧 A 的内部归一化传递矩阵满足
\[
\det M_A=4O_A,\qquad
F_A=H_A+V_A\ge\frac{O_A^2}{E_A}+E_A,
\]
其中 \(E_A=\prod_{e\in A}\sinh^2J_e\)、\(O_A=\prod_{e\in A}\sinh J_e\cosh J_e\)。H_A 是 exterior 区间分区平方的正和，V_A 来自全占据与单缺边项。弧等式先由完整 current 协方差身份独立证明，再用 \(Z_D(h)/Z_D(0)=E_{0,D}\cosh(h\cdot\sigma)\ge1\) 支付任意 signed fields；没有调用待证的命中曲率。

强制点的场只从分子消失，仍留在原全分母中。更新不在 S 时，把原分子与分区写成
\[
N=\alpha e^{-2h_i}+\beta+\gamma e^{2h_i},\quad
Z_V=ae^{-h_i}+be^{h_i},\quad \lambda=b/a,
\]
其中 \(\alpha\ge W_{xr}(V\setminus\{i\})/4>0\)。精确曲率是
\[
\mathcal G_{xr,i}^{\phi_j}
=\frac{4a^2}{G_{xr}Z_V^4}
 (\beta\lambda-\alpha\lambda^2-\gamma).
\]
正行列式沿弧传递，原有限强制场把 \(\lambda\) 严格放在两个同号端点 cavity 比之间。若 \(N=\kappa F_A+L_0\)，两端的括号恰为 \(\lambda_\pm(L_0-2\kappa O_A)\)。三点原分子、完整绕环 current 和各重复 source 分子分别给这些端点非负；关键一类的余量为
\[
O_A\!\left[
 E_BE_C\left(\frac{O_B}{E_B}-\frac{O_C}{E_C}\right)^2
 +E_C\delta_B+E_B\delta_C\right]\ge0,
\qquad \delta_A=F_A-O_A^2/E_A-E_A.
\]
严格凹二次式的插值余量给原有限场下严格正，即使两端支付都为零也成立。x=r、j=r/x 和 x=j=r 分别推导；不以零长度弧代入取代重复标签证明。完整推导见 CSH6–29。

## 4. 命中正锥、原 full w 与完整 Gram

更新 i 与 r 相邻时，删 i 后的环是一条以 r 为端点的路径。每个避 i 的原根组件都是该路径的前缀。给定非空 P，若 \(P\setminus\{i\}\ne\varnothing\)，选其中距 r 最近的 j；则 hit(P) 与 hit(j) 在全部避 i 组件上相同，差值 \(\psi\ge0\) 只支持于含 i 的组件。因此
\[
\mathcal G^{\phi_P}=
\mathcal G^{\phi_j}+(1-m_i^2)E_Q[R_C^2\psi]\ge\mathcal G^{\phi_j}>0.
\]
P={i} 单独由含 i 的正质量事件支付。这一步使用负支持上的精确相等；一般的标记逐点比较本身不足以比较曲率。

对原 \(w\ge0\)、\(F=Gw\)、\(F_r>0\)，混合恰为
\[
\mathcal G_{r,i}^{\phi}
=\sum_x\frac{w_xG_{xr}}{F_r}\mathcal G_{xr,i}^{\phi}.
\]
所有原 source 项及 x=r 均保留，q 没有被代入 w，也没有重定 rates。删根后的路径 T 给非根 u,v（包括对角）
\[
b_C(u,v)=(G_{uv}-\rho_{uv})+
\rho_{uv}\mathbf1_{\{C\cap P_{uv}\ne\varnothing\}},
\]
其中 P_{uv} 含两端点，\(\rho_{uv}\) 是沿路径的 tanh 乘积，\(G_{uv}\ge\rho_{uv}\)。根行列另为常数 G。原 \(B_C(u,v)=\sqrt{q_uq_v}b_C(u,v)\) 因而处于已付正锥。同根原支持中固定 \(D\ni r\) 的完整 Gram
\[
g(C,D)=\sum_{u,v\in V}q_uq_vb_D(u,v)b_C(u,v)
\]
按原全部有序对求和，系数非负；根行列、对角、重复标签及两种非对角次序均保留，无需 B 为 PSD。在正耦合有限场下，B 条目在 \(q_uq_v>0\) 时严格，g 在 \(q_r>0\) 时严格。这不是对所有场一致的正下界。

## 5. 明确保留的边界

若 i 不等于根且不邻接根，避 i 的组件成为含路径内点 r 的二维区间族。CSH 的 singleton 与对角 B 结论仍成立，当前前缀证明不支付任意集合命中、非对角 B 或 full g。

若同一环拓扑的部分耦合趋零，只采用非负连续延伸。单渠道要求极限 G_{xr}>0；原 full-source raw 求和只要求极限 F_r>0，零质量渠道不作 0/0 归一化。不在 E_A=0 时继续使用上面的除法平方式，不延续严格正性。

一般 theta、一般图 B/g、任意递增标记、标记乘积和全局固定标记 domination 仍需另证。原全标记曲率反例边界保持。尤其 fixed-D 的同场曲率不能自动支付移动 D 或额外 \(R_D^2\)；实际两组件共同输出中的 \(R_C^2R_D^2\)、N_{CD}、\(p_t^{-3}\)、移动删除 Hessian 与原相对四阶张量预算仍 **OPEN**。

## 6. 独审、作者接收与精确载体

[CNH 完整独审](../work/review-cycle-neighbor-source-hitting-curvature.md)由 RSC 给出一张 PASS，[主要作者接收](../work/cycle-neighbor-source-hitting-curvature-author-acceptance.md)已完成；此包共五件。CSH 另有 CO 的[新完整非作者独审](../work/review-cycle-source-complete-hitting-curvature.md)及[证据](../work/review-cycle-source-complete-hitting-curvature-evidence.json)，MM 已实际全文[接收](../work/cycle-source-complete-hitting-curvature-author-acceptance.md)并留下[接收证据](../work/cycle-source-complete-hitting-curvature-author-acceptance-evidence.json)；此包共七件。

两个主要作者冻结记录中的原 pending 和零票文字按历史字节保留，后续审查及接收分别生效。[本批来源](../input/batch56-source.json)绑定十二件的原路径、采用副本与精确身份。root 的 Gram 正锥和本轮范围反馈属于已披露作者侧贡献，计零独审票；本批发布采用核对也不新增数学票。

十二件副本按原字节纳入本 unit 的 work/；本批只修改自有目录，原主问题、其他 unit 与共享树项保留。没有数学程序、有限枚举、模拟、符号运算或旧诊断复跑；程序仅作字节、JSON、来源、链接与树的行政核查。

## 7. 本批发布范围与后续接口

[发布采用核对](../work/review-batch-56.md)核验最终报告、来源、十二件副本、三份导航与实际路径集合，计0新数学票；CNH与CSH各自的一张完整非作者票仍分别归属各包。准备草案及数学原件保持冻结，本报告另立最终版。

本批16新文件与3导航合计19变更；own从956 blobs/19目录/975项变为972 blobs/19目录/991项，953旧非导航blob按原mode/type/SHA继承。其他13unit、根和共享项均保留；执行时取届时最新main并确认本unit起始树未变化，非force更新。成功更新及全部固定raw回读后另立实际收据，本报告/source不预填本批未来提交。

已付曲率仍是有限模型的固定标记、同一场接口。原共同输出实际平均、移动张量与其后的三维全尺度识别继续需要各自的证明；PG全矩、PT候选或单钟SAT不作为本批前提。
