# THS-author-v1：完整独立非作者数学复审

审阅者：`/root/review_leaf_norm_final`。日期：2026-10-12 UTC。

**结论：PASS，无必须修订项。** 本票覆盖下列冻结版本的 THS1–20、全部无编号推导、量词和来源边界，并包括完整系数数据的精确重建与逐系数比较。证明类别是**有限 exact computer-assisted 代数证书**；没有把它改称纯手工的一般图证明，也没有使用浮点扫描证明符号。

本审阅者未参与 THS 的作者构造。作者侧包括 `/root/advance_matrix_marks`，以及 root 对森林路径式/正锥与完整有序 fixed-D Gram 扩展的贡献；这些作者贡献不是独立票。此前 LSN 是另一对象，其审票不替代本次审查。原 `uniform_slice_audit` 的作者侧条件检查继续计 0 张完整独审票、0 张采用票；本票来自这里实际完成的全文数学审查与新路径精确重跑。没有给 TMC、MCC、RP 或其他祖先增加审票。原三维非高斯共形完整目标继续 **OPEN**。

## 1. 冻结对象与本次证据

以下身份由实际字节计算，并与委托、source/freeze 绑定核对。完整 freeze 清单另含 19 项冻结文件/旧输入；它们在新程序运行前后均逐项吻合。freeze 自身另行按给定身份保护，不能用清单自证其散列。

| 对象 | bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| `theta-uniform-slice-hitting-curvature.md` | 21789 / 342 | `f455c977c97245a5485a9874664facc672fb9def3423b6ae6d15b9baf82075fe` | `75d0e2c4cde029a11731ea910f80821e05cb9508` |
| `theta-uniform-slice-hitting-curvature-source.json` | 12066 / 221 | `f9ba72f7053727d0e0d1f682ea3dc1b28c76247ae2848466af3ba4c261576ca9` | `6fcd6736240c6c9cd105016b41f1bc4ef7f53dab` |
| `theta-uniform-slice-hitting-curvature-author-freeze.json` | 11217 / 239 | `82d5bd226bd075790a1ab96d29559a105bba31181ea1e851505a377f30bdf323` | `1411362bac3181638bf9436cfa7d875b73fd16ed` |
| `theta_uniform_hitting_certificate.json` | 188863 / 10380 | `0b5d30a9eeb6b078470069ec3e108cdadd7d8f5081e81f76ac03eff97789dc2c` | `8168aec88e2dc6f35754fa5bbd5492464057f3d6` |

本次新建的精确证据位于 `matrix_mark_research/independent_review/`：

- `run_ths_review.py`：9081 bytes / 187 LF，SHA256 `b2ae7a19b04becd04ea5587f47ba27350e022775886e3d2c99a3005675802e03`，Git blob `1872f758fb7079f8c14a55460639f809a075eafa`。这是本审阅者的新 harness。
- `ths_exact_review_results.json`：10866 bytes / 323 LF，SHA256 `15cfa8515b3033f5417ed8b35c95952e49981574a11b6977464a8853df38994b`，Git blob `e7e5e4e4075c14f445f4c39147312acea6fcb5f3`。记录本轮实际执行结果、逐项冻结核查和所有补充校验；执行完成时间为 2026-10-12 12:56:03 UTC。
- `frozen_verifier_replay/independent_verification.json` 是本轮运行冻结 verifier 的原样输出。它保留该旧算法模板中的作者侧状态和历史阅读文字；那些文字不构成本人的阅读声明或审票。本轮结果单独记录在上一项新 JSON 中。

执行命令为 `uv run python -B matrix_mark_research/independent_review/run_ths_review.py`。harness 在导入前设置 `sys.dont_write_bytecode=True`，保持断言开启，将 verifier 的 HERE 改为新 replay 目录，SOURCE 指向原冻结数据，然后调用 main。没有改写原默认输出或冻结对象，也没有生成字节缓存；没有导入作者 generator/helper、旧 FiniteModel、浮点诊断或数值验证程序。

## 2. 本人实际人工阅读与程序解析的区别

以下均是本人的实际工具输出阅读，不继承 root、作者或旧条件代理的“已读”记录：

| 内容 | 实际人工阅读域 |
|---|---|
| THS 正文 | 1–125、126–250、251–342；完整 342 LF，无截断 |
| THS source / freeze | 各自完整 221 / 239 LF，无截断 |
| `theta_uniform_hitting_algebra.py` | 1–145、146–260；完整 260 LF |
| `theta_hitting_probe.py` | 1–120、121–211；完整 211 LF |
| 冻结不同算法 verifier | 1–120、121–240、241–325；完整 325 LF |
| 作者 validation 程序 / JSON | 完整 86 / 31 LF；只读，不执行、不用作全场证明 |
| 新 harness / 新结果 JSON | 完整 187 LF；结果 1–150、151–323，完整 323 LF |
| 证明系数 JSON | 只人工显示 1–90 LF；完整代表性 14 对系数在正文 THS19 表中另已人工读完 |
| MCC 正文 | 1–135、360–420；采用有限原接口、坐标恒等式、零场条目比较及固定标记配对顺序，不声称全文读完 629 LF |
| TMC 正文 | 1–116、150–200、201–285、286–363；即 1–116 与 150–363，不声称读完 410 LF |
| RP 正文 | 本人此前在同一持续会话的 LSN 审查中完整读取 1–267 LF；本轮再核实际缓存身份，未新增祖先审票 |

系数 JSON 的全部 188863 bytes / 10380 LF 在本轮被完整解析；所有 333 cases、113 primitive 列表及 1581 整数对都参加了精确校验。**程序完整解析/比较不等于人工逐位阅读了 10380 行。** 旧 conditional report、其余大诊断 JSON、TMC 的 source/freeze 及两份旧浮点程序仅核身份，未据此采用任何未读证明。正文引用的外部论文没有新读，也不是本证书的证明输入。

根 `ising-model/AGENTS.md` 已由本人在同一持续会话完整读过 31 LF；未读 AGENTS2 正文。Python 全部经 uv run；所有旧对象只读。本报告和上述新证据以外未作写入，未触碰其他 unit 或 GitHub。

## 3. THS1–5：图、路径、初始条目与完整有序 Gram

**THS1–3 的图与量词通过。** 十条边是八环与 08、48，三条 0–4 路径长度为 4、4、2。删去根 0 后恰为路径 1–2–3–4–5–6–7 加叶 4–8，是八点树。无序端点 j≤k 唯一确定含 singleton 的非空树路径，数量为 8·9/2=36；再加常数标记即 37 种，九个原端点共 333 cases。实际校验的索引集合精确等于这一直积，含 x=a=0 的重复端点，没有遗漏、重复或端点替换。

字段限制是固定图、固定 J₀=asinh(1/2)、固定根 0、固定更新坐标 8，以及环上八个相等场 H 和更新场 s，H,s 为任意有限实数。TMC 的 H₀=3J₀+log8、任意有限 hᵢ 的坏场确在此字段形状中；本稿没有借此改变 TMC 的标记，也没有继承其一般参数延伸。

“曲率量非负”的精确含义也已核对：对固定标记 φ，令 U=E_Q[R_C²φ(C)]，δ=mᵢ−mᵢᶜ。原分区给 ∂ᵢlogR_C=−δ、∂ᵢδ=Iᵢᶜ−mᵢ²+(mᵢᶜ)²，故

\[
(\partial_i^2+2m_i\partial_i)U=-2\mathcal G_i^\phi,
\qquad
\mathcal G_i^\phi=-\tfrac12(1-m_i^2)^2\frac{d^2U}{dm_i^2}.
\]

这与 MCC6–8 一致；它是 posterior mean 坐标的凹性，不是 hᵢ 的凹性。MCC 在边/三角块图上的正性定理没有被套用到本 theta 图；本稿必须由自己的系数证书证明正性。

**THS4 通过，包括重复指标和森林断开情形。** 零场树上取一个公平根自旋和独立边积变量，后者均值为 tanhJₑ；相关函数为唯一路径上的乘积。删去 C 后，若端点或路径任一顶点被删，其零延拓相关为零；否则原路径仍在，乘积不变。因此对同一森林分支中 j,k≠a，

\[
G^{V\setminus C}_{jk}=r_{jk}(1-\phi_{P_{jk}}(C)),\qquad
b_C(j,k)=G_{jk}-r_{jk}+r_{jk}\phi_{P_{jk}}(C).
\]

不同森林分支、或含根的条目按正文约定 r=0、无对应路径项，只剩常数 Gⱼₖ。j=k≠a 时 r=1、Gⱼⱼ=1，正好得到 b_C(j,j)=1_{j∈C}。零场 ferromagnetic domain comparison 给 Gⱼₖ≥rⱼₖ，因此 cⱼₖ≥0；这是已明确继承的零场条目比较，而不是矩阵半正定次序。在当前图 tanhJ₀=1/√5，故 r=5^(−dist/2)，严格正。

**THS5 通过。** 原加权条目 B_C(j,k)=√(qⱼqₖ)b_C(j,k) 使 Gram 恰为 ∑ⱼₖqⱼqₖb_C(j,k)b_D(j,k)。固定支持内的 D 后，将上式逐个有序 (j,k) 代入得到正文 γ_D 和路径项。所有 qⱼqₖ、b_D、r、c 非负；j≠k 两个次序分别保留，j=k 全保留。根行、根列不误归入不存在的树路径；根对角给 cₐₐ=b_D(a,a)=1，因此 γ_D≥qₐ²>0（qₐ>0 时）。不存在 PSD 假设、少一倍的非对角计数或丢掉重复根。

在 THS 图上，正率加权的任一条目有非零正锥系数：非根条目有 r>0 的路径项，根条目有 Gⱼₖ>0 的常数项。所以证书完成后其曲率量严格正。fixed-D Gram 在活跃根时有严格正常数部分。一般删根为森林的结构恒等式有效，但一般图的路径标记正性不由结构式自动给出。

无编号的 φ_Pφ_P′=φ_P+φ_P′−φ_{P∪P′} 正确；负系数说明本论证没有给出产品闭包。不是说所有特殊产品都在锥外，而是不能推出任意质量/删除产品标记。

## 4. THS6–9：原分区、half-partition 与 4z² 正分母

**THS6 通过。** 原 source-plus-vacuum current 的 union root component C 包含两个标记端点。重复端点取消的是奇偶源，标记根仍在。分解根分量之后两份外部 current 都为 vacuum，因而原 law 的权重正是 Wₓₐ(C)Z_{V\C}(0)²/(GₓₐZ_V(0)²)。乘 R_C² 后得到 Wₓₐ(C)Z_{V\C}(h)²/(GₓₐZ_V(h)²)，全部原分母与外部平方保留。此图正耦合且连通，零场源和中的一条路径即保证每个 Gₓₐ>0；Gₐₐ=1。

**THS7 通过。** λ=e^{J₀}=(1+√5)/2，X=e^{2H}>0，z=e^{2s}>0。每个 + 环自旋贡献 X，每个 + 更新自旋贡献 z；拿出 exp(−H|D∩K|−s1_{i∈D}) 后正好得到 P_D。每个 half-partition 都继续带完整的 2^{−|D|}，没有在固定更新自旋后改为 2^{−(|D|−1)}。空集 P=1。主算法和重跑算法均逐项保持这一规范化。

记 P_V=A+zB；i∉C 的外部 P=a_C+zb_C，i∈C 的外部 P 无 z。所有实际 partition/half-partition 在 X,z>0 时严格正。

**THS8–9 通过。** 当 i∈C 时，mᵢᶜ=0，外部与全分区的平方比和方差为

\[
\frac{Z_{V\setminus C}^2}{Z_V^2}
=\frac{X^{c(C)}zP_{V\setminus C}^2}{(A+zB)^2},
\qquad 1-m_i^2=\frac{4zAB}{(A+zB)^2}.
\]

相乘得到 THS8 的正项乘公共因子 4z²/(Gₓₐ(A+zB)⁴)。当 i∉C 时，

\[
m_i=\frac{zB-A}{A+zB},\quad
m_i^C=\frac{zb_C-a_C}{a_C+zb_C},\quad
\delta_i^C=\frac{2z(a_CB-b_CA)}{(A+zB)(a_C+zb_C)}.
\]

此时 bracket 为 −δ²。外部平方 (a_C+zb_C)² 恰好消掉 δ² 中同一个分母，留下 THS8 的负平方项，仍乘上述公共正因子。X^{c(C)} 的幂来自删掉的环顶点数，两种情况一致。因此

\[
\mathcal G_{xa,i}^{\phi}(H\mathbf1_K,s)
=\frac{4z^2 L_{x,\phi}(X)}{G_{xa}(A+zB)^4}
\]

精确成立，未作场/时间展开。符号与有限 s 无关，但正因子数值可以依赖 s；这不是丢掉更新场。半分区 a_C,b_C 与 §2 的 b_C(j,k) 是不同对象，正文已区分。

## 5. THS10–14：current 无限和的精确有限化与 2^58

**THS10 通过。** 固定连通总 current 的 M 个可区分 edge copies，连通多重图的奇偶关联矩阵秩为 |C|−1。指定一个偶基数源集作为红边界后，非树 copies 可任意染色，树 copies 由奇偶约束唯一确定，所以恰有 2^{M−|C|+1} 种染色。这里“even boundary”指偶基数源集，不要求 x=a；蓝边界由总边界和红边界自动决定。各边的二项系数与阶乘权重配合，给出 2^{1−|C|}w_{2J₀}(m)。连通性前提没有推广到任意断开支撑；M=0、C={a} 也得到 Wₐₐ({a})=1。

**THS11–12 通过。** sinh(2J₀)=√5/2、cosh(2J₀)−1=1/2。因此每条总 current 边的“缺席/正偶/奇”三态分别重为 1、1/2、√5/2；正偶和奇各自已把所有无穷占据数精确求和。对连通支撑 S、奇边 O⊂S，单项正好是 2^{1−|C|−|S|}(√5)^{|O|}。

图的二分部为 {0,2,4,6} 与 {1,3,5,7,8}。对第一部求奇边度数模 2，得到 |O|≡ε(x) mod2。因为 |C|≤9、|S|≤10，缩放后

\[
\overline W_{xa}(C)=2^{18}W_{xa}(C)/(\sqrt5)^{\epsilon(x)}
=\sum 2^{19-|C|-|S|}5^{(|O|-\epsilon(x))/2}
\]

的每个指数均为非负整数。这一有限式至多使用 3^{10} 个边态，不是把 current 占据截断到 0、1、2。独立重建还得到 Wₐₐ(K)=321/16384、Wₐₐ(V)=1381/65536 和 singleton 权重 1，吻合 TMC 中的显示值。

**THS13–14 通过。** λ^{-1}=(−1+√5)/2，直接乘 λ 或 λ^{-1} 就得到两条 (u,v) 递推。需要的能量指数仅 −10,…,10。缩放 2^{10}P_D 后，每个 spin term 的系数是 2^{9−|D|}(u_k,v_k)，属于整数对。每个 THS8 项包含四个 half/full partition 因子，连同 current 的 2^{18}，公共缩放是

\[
\overline L=2^{18+4\cdot10}L/(\sqrt5)^{\epsilon(x)}
=2^{58}L/(\sqrt5)^{\epsilon(x)}.
\]

负平方项也有四个分区因子，不能只算两个。该缩放对所有 C 与 x 一致。

## 6. THS15–19：reciprocal 结构与全部整数证书

**THS15 通过。** 全 half-partition 在全 spin flip 下由 X⁸A(1/X)=B(X) 互换；外部含 d=8−c(C) 个环顶点时同样以 Xᵈ 互换。i∉C 时，a_CB−b_CA 是中心 (d+8)/2 的反 reciprocal 多项式，平方后为 reciprocal；i∈C 时 AB·P_ext² 有同样 reciprocal 次数 16+2d。再乘 X^{c(C)}，两者中心都是 16，故总和满足 L̄(X)=X³²L̄(1/X)。

每个 C 都包含环上的根 a，所以 c(C)≥1。原 THS8 的分区多项式都只含非负幂，故 ℓ₀=0；reciprocity 给 ℓ₃₂=0。这是消去 T₁₆ 项所需的假设。没有假设 ℓ₁=ℓ₃₁=0；实际家族包含 degree-15 的 F，因而后两项可以非零。

**THS16–17 通过。** X^{−16}L̄ 是关于 X↔X^{-1} 的对称 Laurent 多项式，最高对称阶数≤15。Tₙ(Y)=Xⁿ+X^{−n} 满足 T₀=2、T₁=Y+2、Tₙ₊₁=(Y+2)Tₙ−Tₙ₋₁，因此正文整数转换式精确成立。最高 X 次幂区分各阶，故 F 唯一。对所有有限实 H，

\[
Y=X+X^{-1}-2=(\sqrt X-1/\sqrt X)^2=4\sinh^2H\ge0.
\]

没有把只对 H≥0 的 X−1 变量误用于负场。

**THS18 的完整计算校验通过。** 本轮重新执行的 verifier 采用与作者不同的两处构造：

1. 用正自旋 bit masks 和 Fraction 在 Q(√5) 中计算全部诱导域的规范化 spin sums。记 S_D(x,a)=2^{−|D|}∑σ σₓσₐe^{energy}，则根分量分解给
   \[
   Z_D(0)S_D(x,a)=\sum_{C\subseteq D,\ C\ni x,a}W_{xa}(C)Z_{D\setminus C}(0)^2.
   \]
   按 |D| 递增，从右边减去所有 proper C，唯一恢复 Wₓₐ(D)。这是 exact convolution inversion；没有导入作者的三态 current helper，也没有数值相消误差。
2. 对给定 F 的每一项直接展开
   \[
   X^{16}Y^k=X^{16-k}(X-1)^{2k}.
   \]
   二项式符号为 (−1)^p，因为 2k 为偶数。由此生成全部 33 个 X 系数对，逐项比较从原 THS8 重新构造的系数；没有沿用作者 Tₙ recurrence 来检验它自己。

本人已完整阅读并核对 verifier 的 Fraction 环运算、规范化 spin sums、convolution 递推、tree-path 构造、negative-square 项、幂移、直接展开、索引覆盖及写入位置。数组中的 zero pairs 是不可变 tuple，整数/有理数运算没有浮点转换。新的 harness 另加强了严格整数编码、primitive 表互异性和全使用、gcd=1、degree≤15，以及正文全部摘要/代表性表的对应校验。

本轮实际结果：

| 检查 | 精确结果 |
|---|---|
| 端点/标记索引 | 333/333，九源 × 37 标记，无重复遗漏 |
| 展开的 X 系数对位置 | 333×33=10989，全部逐项相等 |
| primitive 表 | 113 个互异表，全部被索引使用，gcd 均为 1 |
| 存储整数对 | 1581 对，全部 A>0、B≥0、B₀=0 |
| 原始 content | 2²³、5·2²³、25·2²³，出现 129、172、32 次，全部正 |
| ℓ₀、ℓ₃₂ 与 reciprocity | 全部 333 cases 通过 |
| 正 primitive 常数项最小值 | 1202111550 > 0 |
| 正文九个源行的统计 | marks、degree range、带重复 pair 数、min A、min A₀、min B 全部吻合 |
| THS19 代表性公式 | content=2²³；正文全部 14 对整数与证书精确吻合 |

113 个 primitive 表的次数分布为 10:1、11:7、12:28、13:39、14:32、15:6；表数相加为 113，∑(degree+1)×数量=1581。重建的全部展开多项式规范序列 SHA256 为 `94de1d1e1aa1f95cfbcef7c2cdbd75c853394c24f3045198ea423c7af33d03f5`，仅作结果身份，不替代逐系数证明。

由 A₀>0、所有 Aₙ>0/Bₙ≥0、Y≥0，每个 F(Y)>0；再用正 content、X¹⁶>0 和正 √5 源因子，得到 L>0。THS9 的分母及 4z² 都严格正，所以 THS3 的全部 333 种曲率量对任意有限 H,s 严格正。

**THS19 通过。** x=0 的 ε=0，content 2²³ 与 L 的缩放 2⁵⁸ 相除给 2^{−35}；代表性列表最高 n=13，14 对系数逐对一致。因此该 genuine diagonal mark 在 q_{u₁}>0 时严格正，其余 cases 同由完整数据证明。没有拿一个代表性表替代另 332 个表。

## 7. THS20、fixed-D 配对及全部范围边界

**THS20 通过。** 任意固定 w≥0、w≠0 都给 Fₐ=∑ₓwₓGₓₐ>0；混合系数 wₓGₓₐ/Fₐ 非负、和为 1、不依赖 h。各端点使用的是同一个 full-model mean mᵢ，故曲率对 mark 和 channel 的线性性把严格常数/路径结论传到原全源 Qₐ。再用 THS4–5 即得到固定初始 B 条目及 fixed-D Gram 的符号。

TMC 的正源 wₐ=1、其余 wₓ=2^{-17}，以及原 q=w/max F，可原样保留。正性证明不使用或重新设定 qF≤w、真实 operator cap；不能因此宣称一个新的谱估计。标记 B 是固定零场 deletion matrix，不是 moving covariance。

正文随后允许的配对顺序正确：先对每个固定 D 的 g(C,D) 求曲率量，再乘该字段下的 Qₐ(D)R_D² 并求和。这给出的仅是

\[
\sum_{C,D}Q_a(C)Q_a(D)R_C^2R_D^2g(C,D)
\{\mathbf1_{i\in C}-(m_i-m_i^C)^2\}\ge0
\]

这一固定根、单坐标、同字段的配对不等式。没有把 R_D² 纳入“固定标记”后再求导，也没有把上式冒充完整 pair 对象的二阶导数。

本稿确实把 TMC 的 all-eight-vertices 标记与此路径/固定条目/固定-D Gram 正锥区分开；在同一个显式坏场处，两种标记有不同符号。这只关闭所声明的局部问题。八个环场必须相等；没有所有根、所有更新坐标、任意独立有符号场或质量产品的结论。对原九维实际 Gaussian-mixture 输出没有做积分，没有得到 Π₀ 平均、inverse-Gram 支付、moving deletion matrix 或完整第四张量上界。后续真正的实际平均仍须保留同一输出、R_C²R_D²、原 N_CD 和 p_t³ 分母。

正文 §8 的四步计算流程与代码一致。作者两处 floating-point normalization 的记录分别给出低于 3·10^{−15} 的曲率对照误差和低于 2·10^{−14} 的常数-mark covariance 误差；已读其程序和记录，未在本轮执行。常数标记 covariance product 本身可由 MCC9 的条件均值 affine 公式重建。上述浮点记录只作为作者所报诊断范围核对，不参加本轮证明；更早强场残差与修正历史也不构成定理或反例。

source 和 freeze 对作者贡献、条件验证 0 票、程序/人工读取区别、有限范围及原题 OPEN 的限制与正文一致。本审阅者没有由它们推断自己读完任何未读祖先，也没有新增外部优先性、全场或无限体积主张。

## 8. 最终判断及交接条件

THS1–20 与所有无编号数学步骤在所列冻结版本中闭合。原组件概率与重复根、外部分区平方、2^{−|D|} 半分区、THS9 的 4z²/正四次分母、连通染色因子、无限占据的三态精确求和、2¹⁸/2¹⁰/2⁵⁸ 缩放、reciprocal 中心和端点零系数、全部整数表、源混合和 fixed-D 顺序均通过。**没有必须修订项，本次新增一张完整独立非作者 THS PASS。**

最终交接仅在本人实际全文读回这份新审稿、再核 19 项清单与 freeze 自身及实际系数数据后发出；审稿最终 bytes/LF/SHA256/Git blob 在交接凭证单独报告，避免自哈希改变文件。旧对象、其他 unit、根规则与 GitHub 均不改动。原三维非高斯共形完整目标保持 **OPEN**。
