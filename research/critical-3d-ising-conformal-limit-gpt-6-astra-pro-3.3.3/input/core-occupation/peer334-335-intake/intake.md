# Post-freeze intake: peer334 batch26 and peer335 batch24

本接入固定 main `1234c931550c853691e306f335d25ef4360f3d4b`，只读来源，不增加数学独审票，不修改 CP、HC、DH、RH 或任何仓库文件。原最近邻三维临界 Ising 的非高斯共形标度极限目标仍 OPEN。各 unit 的采用地位由假设、证明和来源确定。

此次实质更新是：peer334 的 EA 在真实 nominal NS 法则上支付一个比既有 matched certificate 更大的 affinity 类；RA/EA 将同一原 H 尺度族上的必要正横向占据进一步定位到该类的补集。这细化了 DH/HC/CP 仍需支付的真实历史对象，未给出 core 查询频率、去除指数折扣、无权 TV/KL 总费率的上界。peer335 的 DS 提供明确的 BH 条件下全实尺度分支；DC 给出加强过的辅助二点核和独立标量缺陷，不是实际 Ising 反例。

## 1. 版本、阅读与角色

固定 main 的真实 root tree 为 `21388647015c1a4a3ca0147616c6c7c677d0d123`。依据 commit.tree.sha 请求的 recursive tree 有 7395 项，truncated=false；两批全部 28 个新增叶子的 blob 均与各自研究提交一致。没有把 trees/{commit} 返回的别名当作真实 tree，也没有从截断的 commit patch 输出声称正文阅读。真实 tree 的元数据与 28 叶映射在 commit-and-tree-identities.json；不声称重构 tree hash。

| 对象 | 固定研究提交 | 真实 tree | commit 时间 UTC |
|---|---|---|---|
| peer334 batch26 | `6626acc8eab5c44f1ef2b58439a70d1eb500fbf0` | `089f37969d617a17f1e07e9f5a1a8fcc603b4629` | 2026-10-09 01:41:27 |
| peer335 batch24 | `e2c394801d58df79670d49906fce31910e08e8f9` | `48fbb7d8280372eab5294f6ae8540b8ad3b84187` | 2026-10-09 01:43:16 |
| 固定 main | `1234c931550c853691e306f335d25ef4360f3d4b` | `21388647015c1a4a3ca0147616c6c7c677d0d123` | 2026-10-09 01:54:10 |

peer335 研究提交的直接 parent 即 peer334 研究提交。固定 main 自身是 own100；这里只读其 commit 元数据，未把 own100 正文当成此次新读来源。

18 个 peer 来源原字节和 4 个 context 副本均保存，精确路径、blob、SHA256、bytes、LF/CR 在 source-identities.json；acquisition.json 保存 18 次固定 ref 文件取得结果。17 个 peer 文件完整语义阅读，共 4791 LF：6 篇主稿、6 篇完整数学审稿、2 篇报告、peer335 完整报告审查、peer334 adoption scope 和 AF 版本 JSON。另 RH 完整新读 232 LF，共 5023 LF。peer335 的 5152 LF binding audit 只做完整 JSON 结构解析和所列字段阅读，未把 470 旧文件或 615 link 记录全读记作数学阅读。保留其完整原串及 binding-audit-selected-fields.json。DH 208、HC 266、CP 271 LF 属既有完整阅读/作者上下文，共 745 LF，未重复计作新读。

已识别的显示截断均单独补读：AF 的尾部来源行、UC review LF60–125、peer335 report review LF92–123。完整范围及未读祖先见 read-scope.json。本轮没有数学程序、数值扫描或 ancestor checker。复制、JSON 解析、hash 核对与 freeze 属来源检查。

本接入者是 HC/CP 作者、DH 既有非作者审查者，未参与本次六篇 peer 主稿推导；读取它们只是接入，0 新审票。RH 的 232 LF 仅作接口比较，其独立审查由 foundation_audit 另行完成。下表中的“peer root”是各 peer 自己的代理角色，不是本会话 root。

| 主稿 | 原作者/作者侧贡献 | 原完整数学审查 | 本次采用边界 |
|---|---|---|---|
| AF v2 | audit_native | peer334 root，PASS；该 root 对 UC 的作者身份已分开披露 | 第一颜色 affinity 与 unmatched 下界 |
| RA | audit_native | audit_scale，PASS | retained 停时、原 response 质量、同 H 正下界 |
| EA | audit_native | audit_response，PASS | endpoint-complementary union 的加权 affinity 支付 |
| UC | audit_native；peer334 root 参与构造 | audit_scale，PASS | 固定 microscopic coupling 的有限图原记录平均反例 |
| DS | dcp_scale23；peer335 root 参与 bounded-H 分支 | scale_review24，完整非作者非盲审，PASS | DS1–24 的 BH/尺度/组件法律限定 |
| DC | response_frontier22；peer335 root 参与新权重及 record bands | spectral_review24，完整 DC 审查，PASS | DC1–32；旧 SF 仅选择性引理依赖，非整个 base PASS |

peer335 的 batch22_report_review 是独立报告/来源检查，不增加数学票。audit_scale 的旧 T-v2/G 作者身份、audit_response 的旧 forest 作者身份以及其既有审稿均未转换成新票。

AF v1 blob `77adfc5fbc86d6c21275cb6b69f57b45f510bf70` 没有本轮下载/全读；完整版本记录与 AF review 说明 v2 仅在 LF22 为 `,qquad` 插入一个反斜线，变成 `,\qquad`，公式内容未变。RA 原始来源绑定 v1，EA 绑定 v2，本包保存当前 v2。此唯一差分是所读版本记录和原 review 的结论，没有另行冒称执行 v1/v2 字节比较。

## 2. peer334：实际法则和原 affinity 账户

AF1–24、RA1–22、EA1–17 共用实际 nominal NS policy。令 μ 是原 sourced+vacuum 双流及原 π 源；P 再独立加原 π target。Q1 是 first changed-source law，初始源密度 χ4/c，第一流源为 ab△xy、第二流真空，policy 仍按 nominal ab,0。P2 则使用初始 π⊗π 与第一 ab、第二 xy；不可把三者混成相同 law。

写
\[
r_j=g_H(S_j\triangle xy)/g_H(S_j),\quad b_0=G_G(x,y),\quad
a=r_1/b_0,\quad L_2=r_2/b_0,\quad Z=a/c,\quad c=3-2\delta .
\]
在其历史上 dQ1/dP=a/c、dP2/dP=L2。T 是正常 nominal 消灭时刻或第一条将 target 分离的边被查询之前；分离边答案尚未读。完整 probability laws、终止/一致可积来自明确的 N/HG/KS 祖先，不要求有限期望查询数。记 d=P(separation)≤l≤δ，m=cQ1(separation)=c−1+l≤2，正常终端贡献 E_P[a_T;normal]=1−l。

AF 的初始增量为
\[
A=E_{\pi\otimes\pi}\sqrt{a_0}-1
 \ge B/(\sqrt c+1),\qquad
B=E_{\pi\otimes\pi}\min(c-1,a_0-1).
\]
非减半的 Bernoulli Hellinger 平方 h_j² 给出
\[
H_1=E_P\sum_{k<T}\sqrt{a_k}\,h_{1,k}^2
=2(E\sqrt{a_0}-E\sqrt{a_T}),\qquad
H_1\ge2[A+d-\sqrt{dm}].
\]
来源 peer331 HG 已支付第二颜色完整账户 E_PΣ√L2 h2²≤2l。既有 matched certificate 是实际 query component 的两源相同，或包含当前边和两 target 的实际 one-vertex side 上，两源经奇偶投影后相同。离开 side 的因子在各自颜色内消去；这不是“跨颜色的外因子相同”。

因此 AF 给出完整未截断 matched affinity≤2l 及
\[
H_{1,\mathrm{unmatched}}\ge2[A-\sqrt{2\delta}-\delta].
\]
同一个既有 H 尺度族的初始 B≥β_H 蕴含 A≥α_H=β_H/(√3+1)，假设沿该族 δ→0，则 unmatched affinity 有正下界。其原 μ 加权因子为 ww√(b0r1)/V，而 TV 因子为 ww r1/V；用 h²≤2|q−p| 仍会引入 √(b0/r1)，所以未截断 affinity 下界不能自动改成无权 TV 上界或 KL 上界。

## 3. RA：retained 截断下的真正正横向费用

RA 的停时 σ 同时检查初始 Ω、上界 Z≥M、下界 Z≤η、保留率 κ=G_H(x,y)/b0<ρ、prospective Gaussian-origin clock>sλ，以及原 T。counted prefix 必须满足 Ω、η<Z<M、κ≥ρ、clock≤sλ；最后引发退出的已计查询保留，simultaneous upper/retention 按 upper 归类。这里始终是原 nominal policy、原 Gaussian source 和完整 target，不是重新归一化的宏观端点 law。

使用的时钟尾是原 response 质量界
\[
cQ_1(\mathrm{sep},\,C_{T+1}>s\lambda)\le l+h(s),\quad
h(s)=\min(24/s,576/s^2),
\]
不是所有 Q1 历史的时钟尾。初始坏事件成本 e_Ω=cQ1(sep,Ωᶜ)，也不是初始 Q1(Ωᶜ)。设
\[
\varepsilon_*=cMd+c\eta+e_\Omega+h(s)+cMl/(1-\rho).
\]
上穿越质量、终端平方根分解给出
\[
H_{\mathrm{unmatched},\sigma}
\ge2A-2\sqrt{c/M}-\varepsilon_*-2l.
\]
原横向量 \(\mathcal U\) 与 J=r1|q−p|、J0 的关系为
\[
\mathcal U\le J_{\rm sum}\le\mathcal U+t^{-2}l,\qquad J_0\le t^{-2}\Delta.
\]
在 counted prefix，a>cη，故
\[
\mathcal U_{\mathrm{unmatched},\sigma}\ge
\frac{\sqrt{c\eta}}2
[2A-2\sqrt{c/M}-\varepsilon_*-2l]_+-t^{-2}l.
\]
RA 在同 H 上选 ρ=1/2、M=48/α²、η=α/12、s≥√(4608/α)，用既有 SL 原 response 宏端点控制选 Ω 使 eΩ≤α/8；h≤α/8。随后
\[
H_{\mathrm{unmatched},\sigma}\ge\alpha-(9M+2)\delta,\qquad
\mathcal U\ge\frac{\sqrt{2\eta}}2[\alpha-(9M+2)\delta]_+-t^{-2}\delta.
\]
取其明确小 δ 阈值，原 \(\mathcal U,\mathcal W\) 均至少 α√(2η)/8。源 odds 在这个区间有 1≤r1/G_H(x,y)=cZ/κ≤6M。这里新支付的是一个**必要正占据下界的位置与原法则**，不是使它消失的上界；没有 all-scale、删除域 H-envelope 或 core 访问频率结论。

## 4. EA：较大的已支付 certificate union

EA 将 matched 类扩大到：当前实际 query component，或包含 query edge uv 及两 targets 的实际 one-vertex side 上，两投影源对称差恰为 {u,v}。对 side 删除 e 后的 D，写
\[
a=g_D(T),\ b=g_D(T\triangle uv),\
a'=g_D(T\triangle xy),\ b'=g_D(T\triangle uv\triangle xy).
\]
N=a+tb、N'=a'+tb'，M=b+ta、M'=b'+ta'。两 Bernoulli pair 的参数分别为 (tb/N,tb'/N') 和 (ta/M,ta'/M')，r1=N'/N、r2=M'/M。有 t≤M/N≤1/t、t²≤r1/r2≤t⁻²。交换第二颜色平方根概率坐标后，用归一化 diag(√t,t⁻¹/²) 映射的 Lipschitz≤2/t 得 h1²≤4t⁻²h2²；再乘真实 √r 权重，常数是
\[
K_t=4t^{-3},\qquad
\sqrt{r_1/b_0}h_1^2\le K_t\sqrt{r_2/b_0}h_2^2.
\]
因此**单个 union 指示函数**（不重复相加）支付全源完整账户 H1,+≤2Kt l。全局补集至少 2[A−√(2δ)−Ktδ]。同 RA σ 保留末次 overshoot 和 ε* 原定义：
\[
H_{\mathrm{rest},\sigma}\ge
2A-2\sqrt{c/M}-\varepsilon_*-2K_tl,
\]
\[
\mathcal U_{\mathrm{rest},\sigma}\ge
\frac{\sqrt{c\eta}}2
[2A-2\sqrt{c/M}-\varepsilon_*-2K_tl]_+-t^{-2}l.
\]
同 H 的显式项由 9M+2 改成 9M+2Kt，仍有小 δ 正下界。t 是固定微观耦合，不能默默让其趋零而保持统一常数。

EA 的 plaquette 实例证明该类严格扩大旧 HG matched certificate，未证明宏观 transverse 正频率；该例也可属于别的既已支付类别。源差更新 \(D'=D\triangle[(\xi_1\oplus\xi_2)uv]\) 不能保证下一 query 仍在 union：query edge 会变，current origin 属于 S1∪S2 而不必属于其差。不能把一时 certificate 当成不变的双源结构。

上述有限 identity 的实际临界采用顺序是固定 marks/有限 prefix、free outer limit、固定实 R 的完整 Gaussian 求和，最后才用 H 尺度族取得正初值下界。此次读取没有重新全审 N/HG/KS/SL 祖先；保留原稿与原 review 的依赖范围。

## 5. UC：固定微观耦合的真正退火有限图障碍

UC 对任意固定 t∈(0,1)、β∈(0,1)，将 K_N 的每条边换成 private path 长 L，所有真实边耦合皆 atanh t；令 κ_L=atanh(t^L)、N=⌊β/κ_L⌋，β_L=Nκ_L→β。核心源权重为 1，内部顶点为 0。积分内部自旋后核心 Ising 边际精确等于 Curie–Weiss β_L/N；但 actual nominal NS record 留在细图上，对任意固定合法边次序成立。

一般有限 NS/cylinder/deletion 账户重建 \(\mathcal U\ge B_G-(t^{-2}+2)\delta\)。次临界 CW 展开给 q2=β_L/[N(1−β_L)]+O(N⁻²)、q4=3β_L²/[N²(1−β_L)²]+O(N⁻³)、V=N/(1−β_L)+O(1)、0<δ=O(N⁻¹)。原 π⊗π 中 a=b 或 x=y 时 a0=1；这些重复端点不能丢掉。四端点 distinct 质量趋于 β² 且 a0→3，非重复但共享端点的其余质量 O(N⁻¹)，故 B_G→2β²。

因此 \(\liminf\mathcal U\ge2\beta^2>0\)，\(\mathcal W\ge\mathcal U\)。这是原 NS 记录下真实 annealed 反例，阻断只依 t 的全有限图 \(\delta\to0\) 费用消失模量，强于 rare-record 障碍。其核心度数随 N 无界，内部源为零；不是 bounded-degree/cubic 原 Gaussian 源反例，也没有断言 RA retained sector 自身就是这个反例。它不反驳 CP 带折扣超鞅，后者从未声称无权费用一律消失。

## 6. peer335 DS：明确 BH 条件下的实际模型分支

DS1–24 使用实际临界最近邻三维 Ising。令 g(n)=G(ne1)、H(n)=(n+1)^{3/2}g(n)、M(n)=max_{k≤n}H(k)、A(n)=Σ_{k≤n}(k+1)g(k)、Q(n)=A(n)/√(n+1)。其 DCP v2 Thm1.3 临界形状、MMS/单调性和 A(4n)≤16A(n) 推出
\[
H(n)Q(n)\ge\kappa,\qquad H(n)/2\le Q(n)\le2M(n),\qquad H(n)M(n)\ge\kappa/2.
\]
这是无条件历史平均关系；它**不单独给 H 的正下界**。

BH 假设 \(M_*=\sup_nH(n)<\infty\) 尚未证明。在 BH 下，κ/(2M*)≤H≤M*，全空间 G≈(1+|x|)⁻³/²；于是每个实 R≥1 都有 λ≈R³/²、V≈R⁹/²、box/Gaussian bubble≈log(2+R)。近临界 [βc/2,βc] 使用原定理在 n≤Lβ 的确切范围，得到相应短尺度估计；没有给出指数振幅。原无限域 F≤λ、F≥λw 的界不能改作 arbitrary deleted-domain 下界。

DS 对旧 numeric SQ 的使用是逐半径重新验证其空间假设，未宣称原 SQ 列表本身稠密化或成为所有实尺度。实际 all-real 应用都显式依赖 BH：

- DS13 原 sourced+vacuum augmented component C 对 plane 的交集有 \(\mathbb P(|C\cap plane|\ge c\sqrt R)\ge p\)，宏观分离端点，允许确定性端点混合。
- DS14–16 是这个 augmented C 的 Riesz capacity：s<3/2 时 ≥csR^s；端点 ≥cR³/²/log R，正概率下原源核 \(K^F_{ij}=VG_{ij}/(F_iF_j)\) 容量 ≥c/log R。不能按包含关系把下界转到 odd 或单 sourced-positive 组件。
- DS17 明确另采用既有 SPC4 的 single-positive T 及独立 fresh spin，原 π 法则下 R≥R0 有 \(E\mathrm{Cap}_R^F(T)\ge c/\log^3R\)，且 ≤prediction/V≤2δ−δ²，故 δ≥c/log³R。它是趋零下界，不能写成固定正振幅。
- DS18–19 在 BH 下对所有实 R 重用原 CV/SB/TE/FD 接口：\(J_3\ge(2/3)r_R^3\delta^2\)、\(J_3\le C\delta^{2/3}\)，r_R=V/(λW)≈1；原 odd nonlinear residual \(\mathcal N/(t^3V)\le C\delta^{2/3}+2t\)。后者须 δ→0 且 t→0 才消失，不能推出固定 t 的塌缩。
- DS20–21：BH 当且仅当 Δ=3/4 的 full-mesh 强 S' 紧性；在 BH 下每个 a_j→0 可取非零端点子列，二点分布夹于常数倍 |u−v|⁻³/²。不是唯一性、精确 Riesz amplitude、旋转不变、非高斯性或共形性。Δ<3/4 为零、Δ>3/4 不紧，均保留 BH 分支。
- DS22 的低 H 区间由精确 Q-history split 控制：H≤η 于 [m,n] 时 \((n+1)/(m+1)\le[2ηQ(m)/κ]^2\le[4ηM(m)/κ]^2\)；配合 IR 得 n+1≤Cη(m+1)²。这是绝对低阈值区间，不是原 Binder-good record intersection。

报告另直接组合既有 CV，写出 BH 下 J3≥c/log⁶R 及固定 0<t<1 的相应 residual≥constant(t)/log⁶R；这是来源已标明的应用，不是新的固定正 Binder floor。报告审查已将旧“positive Binder floor”修正为“fixed positive Binder floor”的未付边界。

此次没有重新读取外部 DCP 全文或旧 SPC/CV/SB/TE/FD 正文；这些是新主稿及其完整原 review 明确限定采用的旧输入，不将摘要或别人的阅读计为自己的新 primary 全读。

## 7. peer335 DC：加强必要条件后的非蕴涵，非实际模型

DC1–32 修订旧 spectral profile 的范围。旧 SF base 的 blob 为 `232475dd23f00f5977aa6a846a1a43f6fd1c0749`，888 LF；此次未全文读取或下载该 base，也未下载 11398 LF source archive。原 DC review 只采用 SF6–18 等特定 kernel/反射正性/源 jet 引理，不给整份旧 base PASS。旧说法“只剩 joint 2/4 compatibility”被明确拒绝：旧权重 a_n=e⁻ᵀⁿ 在 r≈e^{(5/2)T_n} 会使 DCP product→0，bubble 也不足。不能继续把旧 profile 当作满足所有已知实际模型必要条件。

新的 T_n=3^n、M_n=e^{2T_n}、a_n=e^{-T_n/2}，配合连续背景 ∫Q_m dm、white term 和归一化，满足相邻质量恒等式 a_{n+1}a_nM_n=1。DC 分别核对临界 DCP Thm1.3 形状和 Thm1.2 的 reflected ordered nearest-pair cube sum；后者通过离散热核差分及相邻质量贡献，不能只从前者推出。bubble/log R→∞；保留 RP、MMS、r⁻² lower、r⁻¹ upper，以及实际 Gaussian λ/V 的比较和 derivative budgets。

真正 H running-records 无界，但每个固定有限 C_rec 的 quasi-records 仅落在所给 log-band \([4T_n/3-O(1),2T_n+O(1)]\)。固定 C0 的 band 有点，不声称所有 strict records 或 peer337 susceptibility records 具有同一描述。坏尺度 R=e^{(5/2)T_n} 有 λ≈e^{(7/2)T_n}、D≈e^{(29/2)T_n}。

在**先固定 C_rec 之后**，另造正 Laplace 标量 K=R³F，用同一个 V 定义 d=K/(2V²)。它满足 DC 所列正性、derivative 与前后传播上界，在 selected scales 保持正而 bad scales 趋零。过去/未来距离使两个既有 GW **充分**传播窗口同时失效。该结论不排除别的传播机制；协方差在 C_rec 之前固定，标量在 C_rec 之后选，不能写成一个标量同时对全部 C_rec 的断言。

这份 profile 没有实现最近邻 Ising DLR、近临界 family、finite-domain/current laws 或重复自旋约束的四点 tensor。实现该 covariance 的 Gaussian 场 κ4=0，不能产生其另设正 K。故这是命名的必要条件包不足以强制 record-window 支付的示例，不是实际三维 Ising 反例，也不是关于所有可能二点约束的穷尽性结果。

## 8. 与已冻结 DH、HC、CP 的确切关系

DH 的 global reciprocal supermartingale 与 common killed measure 初值 α=W²/V；HC 的 χ=global/core 和 Ξ=e^Cχ；CP 的嵌套 target-core、\(L=e^{-C_B}/s_B\)、\(ZL'=L\) 与原 Q 下的折扣三分之二次费用，均保持原冻稿身份。CP 主 SHA256 为 `43110f1252c5473acc3c7b66c7a876bdb9e036e4ce2a3666a71cd60ce3a4a972`。本次先读 peer 全文发生在本会话 CP 作者冻结之后；没有回改 CP，亦不以 commit 时间推断未记录的作者阅读先后。

| 本次已读新增项 | 能用于下一步的范围 | 不能据此声称 |
|---|---|---|
| AF/RA 正下界 | 同 H、小 δ 假设下，原 first-change occupation 必须在明确 retained sector 留下正量 | δ 已有固定正下界；全原 Q clock 已支付 |
| EA union payment | 可把所需未付 affinity/occupation 定位到 matched 与 endpoint-complementary certificate 的共同补集 | core 每次查询属于已支付 union；无权 TV/KL 总成本消失 |
| UC annealed counter | 一般有限图中仅固定 t 和小 δ 不足；须有更多实际法则/几何输入 | 原 cubic 正 Gaussian 源的均值反例；CP 折扣超鞅错误 |
| DS under BH | 实际完整模型 all-real 源/组件估计及端点紧性条件分支 | 任意 history 删除域继承 BH；core query 次数或 e^{C_B} 得到控制 |
| DC auxiliary profile | 两个指定 record propagation 充分窗口与列出的二点必要条件不足 | 实际 current occupancy 或 non-Gaussian limit 不可能 |

One-vertex source parity projection、off-route factorization 和旧 HG/RB payment 归于明确祖先。CP 没有把该局部消因子机制当新创；其新候选是保持可测嵌套 core 和原 marks 的动态 reciprocal process。当前六篇新主稿中未见相同的 \(C_B\) 递归补偿/超鞅构造；这只是本次精确阅读范围中的去重结论，不是全仓优先权判断。CP 的 target-dependent core 仍不能冒充 RB 的一个独立 routed observer。

RA 的 proper Q1/原 response 质量与 CP 的 killed reference 不同；正下界不会被 killed reference 的概率解释自动吞掉。HC/CP 仍须另付 core 剩余源与原 clock 的联合量，或找到保留原 Q 的无权费用上界。末次 overshoot、有限 prefix→free limit→完整 Gaussian 源的顺序仍不可删去。以上 peer 结果没有将 \(e^{C_B}\) 或 Ξ 从随机量变成可控常数。

## 9. RH 接口与后续优先事项

本次已完整读 RH 精确冻结主稿 232 LF，SHA256 `cd3480a9d26bcb4026e481e3059ac2d5970ea770862f945265e86d3d4365fa8b`；其独立审查仍由 foundation_audit 负责，本接入不抢写 verdict。RH 的两层是：有限/完整原 Gaussian 观察下，不需 trace 条件的绝对 \(E(H/V)^2\le20\rho b\,t^2\)、\(E(Q/V)^2\le42\rho b\,t^2\)，原 bulk 有 ρ,b≤1；以及引用已审 PFT 后，同 SQ、小强度的 centered \(E|(H+P)/V|^2\le C_\beta t^2 e_R\) 和原 \((\mu^2-P)/V\) 项保留。这里 signed-vector operator 控制不是任意 covariance 的 Loewner 比较，t 是实际 Gaussian 强度。

AF/RA/EA 的 discrete-current affinity 不给 RH 的 posterior Hessian production 上界；DS 的 J3/odd residual 不等于 RH 所需完整 Q4，也不把 PFT 的 SQ 强行扩成全实尺度。RH 绝对 O(t²) 已有 all-real 层，不需要额外 BH。DC 没有实际 Ising law 可供 DSS/filtering 应用；UC 的有限图原流反例亦不反驳 RH 允许 ρ,b 的绝对界。原 weak-allocation 的 τ²A（τ=t²）预算仍不能由 O(t²)=O(τ) 替代。

可优先研究 EA 未付补集在 CP 实际嵌套 core 中的占据：必须保留目标依赖与原 Q law、对照 RA 正下界以及原 minor 账户，找出新的可加支付结构或真实几何频率输入。这里只定位下一问题，没有写出新数学命题，也没有假定此路线已闭合。DS 的 BH 是另外一个明确条件分支，不得当成已知实际输入替代该缺口。

