# CSH 完整非作者独审：单环任意源 singleton 与邻根命中曲率

审查者：`/root/advance_current_occupation`。日期：2026-10-12 UTC。
被审作者：`/root/advance_matrix_marks`。
对象：CSH-author-v1 正文、source、author-freeze 三件，不以旧 CNH 的审稿替代本次审查。

## 1. 审查资格、范围和决定

本审查者未参加 CSH 的构造，未给其作者提供任何证明步骤，也未参加其冻结前作者讨论。
CSH source 所披露的主要作者、root 的作者侧反馈、SFE 的强制场启发均不是本审查者。
本审查者曾是另立 OM／PG 的作者；那些结果不进入 CSH 的数学前提。
本次收到的是已完成并冻结的 CSH 三件，下面的重构属于对原证明的独立检查。

**决定：PASS；required changes = 0。**
这是 CSH 三件自己的 **1 张完整、非作者独审票**。
CSH 作者、root 及 SFE 作者侧贡献不计独审票；CNH、THS、MCC 或其他已有票不转移。
这张票不自动成为采用票，也不代替对任何后续实际平均预算的审查。

完整覆盖 CSH1–33、未编号的弧恒等式证明、有限 signed fields、所有重复标签、
单坐标 cavity 定位、原 full-source 混合、邻根 coverage 正锥、
原固定 B 与 fixed-D 全有序 g、零耦合连续边界和末节的未付目标。
没有发现需要修改被冻结正文、来源或冻结记录的数学或身份缺口。

## 2. 固定输入身份与实际阅读

| 冻结输入文件 | bytes / LF | SHA256 | Git blob SHA1 |
|---|---:|---|---|
| `cycle-source-complete-hitting-curvature.md` | 21782 / 434 | `0d580d928caec72070e18754779fb012a2cd6267bed85dca709d6b2099eea461` | `af895103d9d38f4ce08a618cce2ac516ebf38107` |
| `cycle-source-complete-hitting-curvature-source.json` | 14362 / 276 | `3d0840cfdb052b32a5b63eea589845abe697dbf91ef4c79e29a06ec2a8dcfe14` | `4b7006eac3d7680395c732ab2dfaf24e32e2696f` |
| `cycle-source-complete-hitting-curvature-author-freeze.json` | 12292 / 217 | `bfa007f80b62bd49bd27d03f4bb3cf481c6b77cc2fcd855b21a66df96596496a` | `e7d9c4cfe7fbe962c7eeb478b185f793880e0814` |

三件均 CR=0、NUL=0、末尾 LF 存在。本审查中原三件未改动。

本持续审阅实际完整读过正文 1–217、218–434，source 1–276，freeze 1–217；
随后又完整复核正文，回显范围为 351–434、1–180、181–350。
上述各次输出均未截断。三件初次完整阅读合计 927 LF。

直接前提的实际阅读范围如下。完整身份另外写入相邻 evidence；下列「局部」不解释为全文。

| 本地载体 | 本次实际范围 | 在本次审查中的用途 |
|---|---|---|
| `work/marked-current-coordinate-concavity.md`（629 LF） | 1–135，随后同范围再读 | 采用 MCC3–9 的原 current、分区规范化、有限曲率及未标记协方差身份；不以 MCC1–2 支付单环结果 |
| `general_field_followup/cycle-neighbor-source-hitting-curvature.md` | 1–214，全文 | 对照旧邻居 source 特例；本次重新推导全部新 source，不移入旧票 |
| `general_field_followup/cycle-neighbor-source-hitting-curvature-source.json` | 1–197，全文 | 来源、范围与冻结前提核对 |
| CNH freeze、CNH 旧独审与作者接收 | JSON 绑定／身份核查；无本次全文阅读主张 | 只保护历史对象，不以其 PASS 代替 CSH 证明 |
| THS manifest 及其程序、证书、诊断记录 | 解析身份字段；无本次全文阅读主张 | 保护链，不执行、不作为 CSH 符号证明 |
| SFE 正文/source 与 BHR 正文 | 绑定身份核查；无本次新增正文阅读 | 原作者披露的启发与历史边界，不作为未证的一般图前提 |

本次没有外部论文检索或新外部定理采用。旧 MCC 的有限 current 恒等式是明确采用的本地前提，
它不把一般图全标记曲率当已知。所有 CSH 新符号和常数均由下述手工解析重构核验。

## 3. 原 law、原分母与单坐标曲率（CSH1–5）

图是至少三个顶点的有限简单环，每条 \(0<J_e<\infty\)；
所有物理场 \(h_v\) 独立、实且有限，不要求同号或统一。
根 r、source x、更新 i、singleton j 可任意重合。
\(W_{xr}(C)\) 对两份整数 current 的全部占据数求和，
source 是 \((\{x\}\triangle\{r\},\varnothing)\)，完整 union 组件必须含两个标记端点。
当 x=r 时只是 parity source 消去；根仍在组件中，且 \(W_{rr}(\{r\})=1\)。

由 CSH1 相乘直接消掉零场分区：
\[
 Q_{xr}(C)R_C(h)^2
 =\frac{W_{xr}(C)Z_{V\setminus C}(h)^2}
        {G_{xr}Z_V(h)^2}.
 \tag{R1}
\]
因此 CSH2 的 \(N/(G_{xr}Z_V^2)\) 正规化准确。
原 full-model \(Z_V\) 没有被删除分区替换，所有 exterior partition squares 都在。
在正耦合连通环上 \(G_{xr}>0\)，重复渠道 \(G_{rr}=1\)。

固定其余物理场，以 \(m=m_i\) 作单坐标。
\(\partial_i=(1-m^2)\partial_m\)；
MCC8 的 \((\partial_i^2+2m\partial_i)U=-2\mathcal G\)
正好给 \(\mathcal G=-\frac12(1-m^2)^2U''(m)\)。
这里的凹性变量是后验均值 m，并非 \(h_i\)。
在这一步 Q、mark 和 q 均固定，不能求导后暗中改变 source law。

对 singleton，强制集合 \(S=\{r,x,j\}\) 去重。
每个贡献组件都含 S，故 N 不依赖 \(h_S\)；
这并不使 \(Z_V\)、全均值或 cavity 比值与 \(h_S\) 无关。
若 \(i\in S\)，删域均值 \(m_i^C=0\)，逐项曲率就是
\((1-m_i^2)R_C^2\phi_j\)。全图 current 权重正，
所以 CSH14 的严格正性直接成立，无需任何 cavity 比较。

## 4. 传递矩阵、弧恒等式与任意 signed-field 下界（CSH6–10）

弧 A 的矩阵只对内部自旋作归一化求和；
端点场与端点的 \(1/2\) 均不进入 \(M_A\)。
按 \(+,-\) 排列，
\[
 \det L(J)=4\sinh J\cosh J=4o,\qquad
 \det D(h)=1/4.
\]
有 \(\ell\) 条边及 \(\ell-1\) 个内部顶点，因此 \(\det M_A=4O_A\)，
从而 CSH7 的
\(M^{++}M^{--}=F_A+2O_A\)、
\(M^{+-}M^{-+}=F_A-2O_A\)
包含正确的 2 和 4，不缺规范化因子。

我分别核验了 CSH9 的等式和不等式。
单边 A 没有内部顶点，\(H_A=0\)，
\(F_A=\cosh(2J)=2e+1=V_A\)。
若至少两边，添加一条正耦合 k 连接两个不同的抽象端点，
得到至少三顶点的辅助简单环。该辅助模型只证明路径恒等式；
内部 signed fields 保持原样，两个辅助端点场置零。

对这个辅助环，原 current 分子按第 5 节的完整奇偶枚举为
\[
 o_k(H_A+V_A)+O_AV_k.
\]
MCC5 给它等于 \(Z^2\operatorname{Cov}(\sigma_a,\sigma_b)\)。
另一方面，两个端点各归一化一次的二自旋表给
\[
 Z^2\operatorname{Cov}(\sigma_a,\sigma_b)
 =\tfrac14\{e^{2k}M^{++}M^{--}-e^{-2k}M^{+-}M^{-+}\}
 =o_kF_A+O_AV_k.
\]
除以 \(o_k>0\) 得 \(F_A=H_A+V_A\)。
这一推理只用原有限 current 协方差恒等式和独立的奇偶权重计数，
不调用待证 singleton 或 full-hit 曲率，因而没有循环。

对每个诱导域 D，零场自旋翻转配对给
\[
 Z_D(h)/Z_D(0)
 =E_{0,D}\cosh\!\left(\sum_{v\in D}h_v\sigma_v\right)\ge1.
\]
这对任意 signed vector h 成立。
\(H_A\) 的区间项系数全非负，所以 \(F_A(h)\ge F_A(0)\)。
零场路径矩阵直接给
\[
 F_A(0)=C_A+E_A=O_A^2/E_A+E_A,\qquad
 \delta_A:=F_A-C_A-E_A\ge0.
 \tag{R2}
\]
正有限耦合还给 \(O_A>E_A>0\)。
特别 \(F_A\ge2O_A\)，差为
\((O_A-E_A)^2/E_A+\delta_A>0\)。
这些是弧函数的下界，不能宣称为整个原 U 或全分母的 domination。

## 5. 全部整数 current 和全环奇偶项（CSH11–13）

proper 根组件在单环中必为诱导顶点路径，其边界两份 current 均为零。
其中 source current 的奇边恰是唯一 x–r 路径，vacuum current 全偶。
每条源奇边的两 current 总权重为 \(\sinh J\cosh J=o\)；
其余路径边须两份偶 current 不同时零，总权重
\(\cosh^2J-1=e\)。
切向 exterior 的两边没有额外 cosh 因子。
重复 source 的奇路径为空，所有组件内边都用 e；单根空边积为 1。
这已完整保留所有正偶和任意高整数占据数。

全环与 proper 路径不同，必须额外保留奇偶绕环选择。
不同 r,x 将环分成非空 A、B 两弧。
source 奇边集是 A 或 B，vacuum 奇边集是空或全环。
vacuum 全偶时，源奇弧保证连通；另一弧的正偶 union 可以缺零条或一条边，
缺两条以上便有未连接顶点。
vacuum 全奇时全环自动占据；两个对应权重是 \(E_AO_B\) 和 \(O_AE_B\)。
合计恰为
\[
 W_{xr}(V)=O_AV_B+O_BV_A.
 \tag{R3}
\]
其中全奇 vacuum 两项均已包含，不能只算全偶情况。

x=r 时两 current 都无源。
两者全偶贡献 \(E_{\rm cyc}+\sum_f\prod_{g\ne f}e_g\)；
恰一份全奇贡献 \(2O_{\rm cyc}\)；两份全奇贡献 \(E_{\rm cyc}\)。
故 \(W_{rr}(V)=V_{\rm cyc}+2O_{\rm cyc}\)。
将 omitted edge 按 A 或 B 分组立即得
\(V_{\rm cyc}=E_AV_B+E_BV_A-2E_AE_B\)。
CSH11–13 是精确原权重恒等式，未用 Bernoulli 或单一 vacvac 替换原 source-current。

## 6. 严格凹二次式与有限场 cavity 端点（CSH15–20）

假设 \(i\notin S\)。
对避开 i 的组件，外部分区是 \(h_i\) 的两个正指数项；
平方后系数非负，含 i 的组件只贡献常数。
所以
\[
 N=\alpha e^{-2h_i}+\beta+\gamma e^{2h_i},\quad
 Z_V=a e^{-h_i}+b e^{h_i},\quad
 \alpha,\beta,\gamma\ge0,\ a,b>0.
\]
\(C=V\setminus\{i\}\) 是含 S 的原路径组件，完整 current 权重严格正。
其 exterior 是单点 i，分区平方 \(\cosh^2h_i\)，
故 \(\alpha\ge W_{xr}(C)/4>0\)。

令 \(\lambda=b/a\)。
直接用 \(e^{-h_i}/Z=(1-m)/(2a)\) 和 \(e^{h_i}/Z=(1+m)/(2b)\)，得到
\[
 U=\frac1{4G_{xr}}\left\{
 \frac{\alpha}{a^2}(1-m)^2+
 \frac{\beta}{ab}(1-m^2)+
 \frac{\gamma}{b^2}(1+m)^2\right\}.
\]
两次求导而不是略去正因子，给
\[
 \mathcal G=\frac{4a^2}{G_{xr}Z_V^4}
  [\beta\lambda-\alpha\lambda^2-\gamma].
 \tag{R4}
\]
这核实 CSH16 的全系数。记括号为 \(\mathscr Q(\lambda)\)；
其二次项系数 \(-\alpha<0\)。

按 S 切环后，原分区前因子是 \(2^{-|S|}\)，
每个物理强制顶点的场只出现一次。
含 i 的弧 A 在 i 处拆成 L、R：
\[
 M_A^{st}=\tfrac12(e^{-h_i}L_{s,-}R_{-,t}
                  +e^{h_i}L_{s,+}R_{+,t}).
\]
两段均至少含一条正耦合边，且正矩阵行列式均严格正。
于是
\(\lambda_{st}=(L_{s,+}/L_{s,-})(R_{+,t}/R_{-,t})\)
对 s、t 分别严格递增，最小和最大分别为
\(\lambda_{--}\) 与 \(\lambda_{++}\)。

原 b/a 是各条件 b/a 的加权平均，正确权重是各条件 a 系数
乘上强制场因子与其余弧分区，而不是无权平均。
这些系数全正；所有有限强制场下全减和全加赋值都有正质量。
因此 \(\lambda_-<\lambda<\lambda_+\)。
若 \(|S|=1\)，展开弧的两个抽象根端点必须取同一个物理自旋；
只平均两个同号赋值，仍严格位于区间内部。
这里没有把原有限场换成钉边界模型，也没有在趋零的曲率前因子上取极限。

最后，若 \(N=\kappa F_A+L_0\)，其中 \(L_0\) 与 A 内部场无关，
则 \(N=\kappa M^{++}M^{--}+L_0-2\kappa O_A\)。
将两个 M 写成 \(a_-e^{-h_i}+b_-e^{h_i}\) 和
\(a_+e^{-h_i}+b_+e^{h_i}\)，其乘积对应的多项式恰为
\[
 -a_-a_+(\lambda-\lambda_-)(\lambda-\lambda_+).
\]
故在两个端点贡献零，而常数剩余贡献
\[
 \mathscr Q(\lambda_\pm)=\lambda_\pm(L_0-2\kappa O_A).
 \tag{R5}
\]
严格凹二次式的线性插值余量恰是
\(\alpha(\lambda-\lambda_-)(\lambda_+-\lambda)>0\)。
所以非负端点支付足以给所有原有限场严格正，两个端点都为零也没有例外。

## 7. 三个不同强制点：三类原分子支付（CSH21–24）

按环向写 \(r\xrightarrow A x\xrightarrow B j\xrightarrow C r\)。
非全图组件的 exterior 是某弧内部的非空区间；
在 A、B、C 中时，源奇路径分别为 B∪C、A、A。
故其 H 项系数依次为 \(O_BO_C,O_AE_C,O_AE_B\)。
加上 R3 的完整全环项并整理 V，得到
\[
 N=O_BO_CF_A+O_AE_CF_B+O_AE_BF_C-2O_AE_BE_C.
 \tag{R6}
\]
负常数来自代数整理，不能解读为负的 current 质量。

若 i 在 A 内，由 R5 需要支付
\[
 \mathcal P_A
 =O_A[E_CF_B+E_BF_C-2E_BE_C-2O_BO_C]
 =O_A\!\left[
 E_BE_C\left(\frac{O_B}{E_B}-\frac{O_C}{E_C}\right)^2
 +E_C\delta_B+E_B\delta_C\right]\ge0 .
 \tag{R7}
\]
代入 R2 后交叉项和两个常数项准确抵消；没有剩余符号未定项。
耦合积相等、内部场为零时可以等于零，
但 R4–R5 的严格插值余量仍支付原有限场。

若 i 在 B 内，剩余项是
\[
 O_BO_CF_A+O_AE_BF_C-2O_AE_BE_C-2O_AE_CO_B.
\]
分别用 \(F_A\ge2O_A,F_C\ge2O_C\)，得到
\(2O_A(O_B+E_B)(O_C-E_C)>0\)。
i 在 C 内交换 B、C，得到
\(2O_A(O_C+E_C)(O_B-E_B)>0\)。
强制顶点上的更新已由 §3 支付；这些情况覆盖全部不同 r,x,j 的 singleton。

## 8. 重复标签不经零长弧处理（CSH25–29）

**x≠r 且 j∈{r,x}。**
标记恒为 1，两非空 r–x 弧给
\(N=O_AF_B+O_BF_A\)。
若更新在 B，R5 的支付为
\[
 O_B(F_A-2O_A)\ge O_B(O_A-E_A)^2/E_A>0.
\]
更新在 A 则交换；更新端点直接用 CSH14。
没有虚构第三条零长度弧。

**x=r 且 j≠r。**
proper 组件全用 e，完整绕环项使用 R3 之后的重复 source 计数，得到
\[
 N=E_AF_B+E_BF_A+2(O_AO_B-E_AE_B).
\]
更新在 B 的剩余为
\[
 E_B(F_A-2E_A)+2O_B(O_A-E_A)
 \ge2(O_A-E_A)(E_B+O_B)>0.
\]
这一界只用 \(F_A\ge2O_A\)；交换 A、B 处理另一弧。
\(G_{rr}=1\) 和指定根支持始终保留。

**x=j=r。**
原根是唯一强制物理顶点。
把整环打开为两个抽象根副本之间的路径，内部是所有其他物理顶点。
proper exterior 为内部非空区间，贡献 H；full current 贡献 \(V+2O\)。
所以 \(N=H+V+2O=F+2O=M^{++}M^{--}\)。
原分区仍是 \(\frac12(e^{h_r}M^{++}+e^{-h_r}M^{--})\)，
并非对两个独立根自旋求和，根场也不出现两次。
若 \(i\ne r\)，两个端点支付均为 0，但 \(\alpha>0\) 与严格 cavity 区间给严格正；
若 \(i=r\)，直接支持给严格正。

以上三种重复情形加上 §7 与强制更新情况，完整证明定理 A。
它包括 i,j 同位、source 与 observer 重复和重复无源两 current，未遗漏标签。

## 9. 从 singleton 到邻根命中、full w 和原固定 Gram（CSH30–33）

假设 i 邻接 r。
删 i 后的环是以 r 为端点的路径；
任何避 i 的原完整根组件都是沿该路径的前缀，还须含原 x。
如果 x=i，则无这样的组件，不产生额外负项。

给定非空 P，若 \(P\setminus\{i\}\ne\varnothing\)，
选该集合在路径顺序中最靠近 r 的 j。
在每个避 i 组件上，hit P 与 hit j 完全相同。
在全部组件上
\(\psi=\mathbf1_{C\cap P\ne\varnothing}-\mathbf1_{j\in C}\ge0\)，
且 \(\psi\) 仅在含 i 的组件上非零。
因此
\[
 \mathcal G^{\phi_P}
 =\mathcal G^{\phi_j}+(1-m_i^2)E_Q[R_C^2\psi]
 \ge\mathcal G^{\phi_j}>0.
 \tag{R8}
\]
P={i} 直接由含 i 的正质量全图事件支付。
常数可写成 hit {r}，有限非负 coverage 组合按线性给非负，非零表示严格正。
这是负支持上的精确相等，未使用「标记逐点更大就曲率更大」的错误规则。

full-source 版本使用原固定权重 \(w_xG_{xr}/F_r\)，
其中 \(w\ge0,F=Gw,F_r>0\)。
同一物理场下 R、m、删除均值和 mark 不依赖 source 求和标签 x，
所以 CSH31 逐项线性恒等式成立。
权重非负、和为 1，至少一个为正，因此严格性传给原 full w。
所有 x=r 项保留，q 没有被当作 source 或重新调定。

再看固定删除矩阵。
对 u,v≠r（包括 u=v），删根图是路径 T；
令 \(P_{uv}\) 含两端点，\(\rho_{uv}=\prod_{e\in P_{uv}}\tanh J_e\)。
原 C 含 r，外部诱导图是 T 的森林。
若 C 不碰 \(P_{uv}\)，外部相关为 \(\rho_{uv}\)；
若碰到，端点删除或断开，零延拓相关为 0。
故
\[
 b_C(u,v)=(G_{uv}-\rho_{uv})
           +\rho_{uv}\mathbf1_{C\cap P_{uv}\ne\varnothing}.
 \tag{R9}
\]
在全图高温展开中，将每个偶边子图与固定 u–v 路径作对称差，
得到奇端点子图的双射。
沿路径每边的权重比是 \(\tanh J_e\) 或其倒数，均不小于 \(\tanh J_e\)。
求和得 \(G_{uv}\ge\rho_{uv}\)；
u=v 时 \(\rho_{uu}=G_{uu}=1\)，R9 正是 singleton。
根行列的外部相关为 0，故 \(b_C=G\) 为非负常数。

所以原 \(B_C(u,v)=\sqrt{q_uq_v}b_C(u,v)\) 确在已付 coverage 正锥，
q 是原固定非负率。
若 \(q_uq_v>0\)，非根项的 \(\rho_{uv}>0\) 和根项的 \(G_{uv}>0\)
连同已证的 singleton／常数标记严格性，给该条目严格正。
对 fixed-D 结论，**D 仍属于同根 r 的原支持，特别 \(D\ni r\)**；
R9 同样给 \(b_D\ge0\)。
于是完整 Gram
\[
 g(C,D)=\sum_{u,v\in V}q_uq_v\,b_D(u,v)b_C(u,v)
 \tag{R10}
\]
具有逐项非负、与 C 的求导无关的原系数。
根行列、全部对角、重复标签及两个非对角次序都保留；
若 \(q_r>0\)，rr 项是正常数 \(q_r^2\)，给严格正。
不需要 B 为 PSD，也没有把完整有序和换成上三角和。

上述 B/g 结论适用于邻根更新；若更新就是根，每个原组件含 i，
任意固定非负标记直接支付。
若 i≠r 且不邻接 r，定理 A 仍支付全部 singleton 和对角 B，
但避 i 组件成为含内点 r 的二维区间族，R8 的前缀依据失效。
正文没有声称这种几何下全部路径命中或 full g 已付，本次亦不扩大它。

## 10. 零耦合极限和原实际目标边界

允许同一环拓扑上部分 J 降为零时，有限 current 级数在耦合紧邻域
受 \(\exp(2\sum_eJ_e)\) 支配；有限组件数、严格正有限分区及其有限场导数
允许对原 raw 恒等式连续取极限。
单渠道归一化结论仅对极限 \(G_{xr}>0\) 保留。
full-source raw 分子直接除以 \(F_rZ_V(h)^2\)，只需极限 \(F_r>0\)；
零质量渠道无须单独定义 Q，不能制造 \(0/0\)。
CSH32–33 的矩阵若来自原零场有限模型，同样连续。
只保留非负性，不在 \(E_A=0\) 时继续使用 R7 的除法，不延续严格性。

CSH 保持原 w、q、law、固定 B 和 fixed-D 完整 g。
若原应用有 \(qF\le w\)，该条件原样保留；这里的符号证明没有产生新谱帽。
固定 D 的同场曲率不等于对移动 D、\(R_D^2\) 或两组件联合实际权重求导的结果。
本审查不从它推出一般更新的全局原 \(\Pi\) 预算，
不支付 actual 的 \(R_C^2R_D^2,N_{CD},p_t^{-3}\) 与共同输出相关性，
不把原 Q 直接替换为 \(\Pi\)。

一般 theta、一般图 B/g、任意递增全标记和标记乘积均未被本稿证明；
旧全标记曲率障碍保持有效。
三维临界非高斯共形全标度极限及其全空间、全尺度要求继续 OPEN。
本次 PASS 仅针对本稿精确定理和明确连续边界。

## 11. 来源绑定、保护和最终交付规则

2026-10-12 19:22:19 UTC 的保护检查实际逐项核对：
CSH source 14 个描述对象、CSH freeze 15 个、
CNH source 10 个、CNH freeze 11 个、THS manifest 19 个，
合计 69 次来源绑定，全部匹配，重复绑定冲突为 0。
CNH source+freeze+THS 的 40 次旧描述去重为 29 件；
再加 CNH freeze 本体及 CSH 另列 4 件，得到 34 件旧保护对象。
加 CSH 三件及本审查者同时保护的 OM／采用附注／独审／作者接收／PG 十三件，
本次总保护集合为 50 件。

全部保护对象的 bytes、LF、SHA256、Git blob 与冻结预期一致；
CR、NUL、末尾 LF 也已记录。
排序完整身份清单 SHA256 为
`9b3a5f54adf94751b0672acfb96afa2936ec21b2b3bf1f2195acea042fec2cb0`。
既有带额外终末 LF 的缓存按其原字节保护，不改写缓存。
JSON 结构与文件身份程序只通过 `uv run python` 执行；
没有运行数学扫描、枚举、旧 THS 证书或任何随机程序。
身份核验不计作正文阅读，解析历史 manifest 不计作历史独审接受。

本次仅新增本目录的 review 正文和 evidence 两件。
原 CSH 三件、CNH／THS／SFE／BHR、其他旧稿、其他 unit 和远端均未改动；
未读 AGENTS2 正文，无 Git 或远端写入。
这篇审稿与 evidence 的最终实际全文读回、二者非递归身份及保护终验，
将在最终交接中报告；不预先宣称尚未进行的自身证据读回。

**最终审查结论保持 PASS，required changes 0；新完整 CSH 独审 1 票，作者票 0，历史票转移 0。**

