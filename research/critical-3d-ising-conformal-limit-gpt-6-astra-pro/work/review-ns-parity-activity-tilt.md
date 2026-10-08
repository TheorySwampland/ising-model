# P19 AT1–AT27 整稿独立非作者审阅

2026-10-08 UTC。审阅者：survey_early_unit。对象仅为下列冻结的 P19 activity 稿及指定有限校准；本报告不重开 P17/P18 的全部祖先链，不审查另行提出的 active-boundary padding 稿，不为尚未观察的发布行为作证。

## 1. 冻结对象、角色与结论

作者文件：/workspace/scratch/a42a54005e51/ns-parity-activity-tilt.md。

- SHA-256：8fb6a3bdf367bc8689e2da9639869ac67c3805e05854cf4bfe6655c72cb92960。
- 字节数：20,701；LF 数：393。
- Git blob：10c06baeafbf45a5e59bcd3a766b210070c539ee。
- 本审阅实际读取并保留的逐字快照：/workspace/scratch/a42a54005e51/p19-ns-parity-activity-tilt-audited.md；上述三项完全相同。完成数学及程序复核后再次比较，作者文件仍与该快照逐字相同。

**结论：在正文明确写出的假设和极限顺序内，通过 AT1–AT27 整稿审阅；没有要求作者修改的数学阻断。** 有限定理允许任意有限、无自环、自由、零场铁磁图，原始边参数严格位于 (0,1)，下降参数的零端点仅通过有限多项式连续性处理。无限结果限于每个固定实尺度、确定有限扰动边集和有限扰动参数，宏观条件事件必须有正质量。AT13、AT16–AT17、AT20–AT22 的实际临界 passage 与 AT26–AT27 的内部边计数成立。

本人未写作者正文、未编辑作者文件，也未参与另一个 AB 稿的推导。接到候选公式后先独立重构，向根和作者反馈方向及适用范围；收到最终全文后从头读完并逐式检查。本报告的判断在未读取 survey_334_335 的补充 cross-review 正文时已经形成；其随后发来的通过状态没有被当作本报告的证明依据。根代理提供校准代码，本人全文审查并独立实际复跑，程序作者身份不归本人。

本成果保持原始 Gaussian ordered pair-pair law，按宏观端点事件条件化，未改为 collision-conditioned 或 fourth-deficit-normalized law。它给出精确记录重加权和可估计的低活动尾右端，尚未给出正容量、实际残图预测的正平均或非高斯幅度。原始 O1–O5 全部仍开放。

## 2. 实际阅读与依赖边界

下表的路径以仓库 research/ 为基准；“own”指 critical-3d-ising-conformal-limit-gpt-6-astra-pro/。“本轮”指本 AT 全稿审阅，不把作者自己的阅读记录算作审阅者本轮阅读。

| 对象 | 本人实际范围 | 字节绑定与用途 |
|---|---|---|
| AT 作者稿 | 全部 393 行，含 AT1–AT27、完整 §8、§9 缺口和 §10 来源/角色 | 8fb6a3bdf367bc8689e2da9639869ac67c3805e05854cf4bfe6655c72cb92960；上述冻结对象 |
| peer 3.3.4/work/native-two-parity-stopping-batch14.md | 本轮重读 1–136、191–266 行；其中完整重读 NS1–NS12 的源消去、共同查询 cylinder、核心及 padding 证明和 §6 的 fixed-source/full-Gaussian passage。NS13–NS20 的多端口量不是本稿新输入 | SHA-256 495a0d14addd90e8fd753ba8fb365230f3d58aa8a41bf61710e55561298c3911；29,286 bytes/266 LF；blob 752eb35dc455cb9465d91a05a6bc9d17e31bbd73 |
| own/work/ns-critical-transversal-obstruction.md | 本人在前一批已逐字读全 507 行、独立重构 NC1–NC33；本轮重核该文件未变，复用其四宏观窗口、原始 Gaussian 权重和共同 regular-scale 正质量。没有声称本轮重新审全部 P18 祖先 | SHA-256 62a7614baff27f8d7ee8c04674a44c8f1245838891f9bf47053e011441442db2；27,787 bytes/507 LF；blob 09cd00efecb5db6e897916405dae649ed963923b |
| 本人 P18 全稿报告 | 先前完成并冻结；本轮仅重核身份 | SHA-256 a184dcac83be7cbf855ecb627ad3e8489e65b2cd8f73a2ad366e5126f88d90b2；28,395 bytes/269 LF；blob 4efe1ceb026b8a12924a521b92e3e21c7be6e821 |
| own/work/current-contact-b444-intake/intake-revised.md | 本轮完整读 1–100 行，即 §§1–4，特别 SH3、SH5–SH6 的方法归属、原概率归一化和微分方向；只作有边界的比较，不将其四阶结果作为 AT 证明前提 | SHA-256 cbdcd81e940d55a5e1dcfaa6ced086363abca97907f09995cab6b3afb3894f21；16,192 bytes/142 LF；blob aee3e91854d26260b7ac2df382debf17875692c6 |
| 指定有限 checker 与结果 | 本轮全部 204 行代码、全部 195 行结果，实际原样复跑三个固定 fixture | 精确身份及执行结果见 §8 |

NS peer 字节按本批固定的 82493f8bc3a68db1e1cbff2ad6d7195f9ac1cb04 baseline 采用；NS 文内更早的 peer checkpoint 是该文自身的来源记录，不替换 AT 的固定 baseline。NS 的有限 cylinder 在本轮直接重构，critical fixed-source localization 则保留先前 P17/P18 已详细核查的 NP/GP/ADS 输入边界。本轮没有重新打开 ADS、ADC 全文，没有重审全部历史 current localization、reflection positivity 或 regular-scale 证明，也没有把 NS 页首的审阅状态标签当作证明。

本稿 AT9–AT12 和 AT20–AT22 仅需标准有限图零场 GKS、parity polynomial 与 Gibbs derivative；下文直接核查它们的用法。SH intake 的六份 peer 祖先、其 GHS/clock 链及 thermal-response-metric 没有在本轮重新全读，也没有被用来替代这些有限推导。尤其没有采用旧 CJN deficit monotonicity 或其 integrated-response 结论。本报告不主张全库或文献中不存在同样命题。

## 3. 原始法与同一 stopping cylinder：AT1–AT8

AT1 的 Z 是 even-parity polynomial，既不含 cosh 因子，也不冒充 factorial-current partition function。删边保持全部顶点。固定非负源 w 不随耦合改变，V_q 为该源的 spin 二阶矩；对非零 w，其对角贡献已保证 V_q>0。

独立 ordered source pairs 的分母是 V_q²。把源对的 G_q(a,b) 与 sourced-parity 的归一化相消，每个完整两色 parity 配置的联合权重确为 NS3；重复源只消去 parity charge，四个物理 marks 仍保留。AT3–AT5 因而给
\[
 Q_q(E_*)=C_{12}(q)C_{34}(q)/V_q^2,
 \qquad C_{ij}(q)=\sum_{x,y}w_i(x)w_j(y)G_q(x,y).
\]
这里 w_i 是原始 w 的窗口限制。四个集合不必在一般有限定理中互不相交；critical 应用使用 P18 的四分离窗口。Gaussian bump 在 P18 中只用于证明宏观源事件有正质量，未替换本稿 w_L 的源系数。

相同的确定 vertex/incident-edge order 在所有 q 下运行，只读 marks 与已揭示两色 parity。固定完整记录 α 包含 F 上所有零值，查询顺序可以重放。停止时两色剩余源均为空；任何 H=G\F 上的两份 vacuum parity completion 都沿相同历史停止，反之亦然。因此 AT6 中的 Z_q(H)² 来自实际 cylinder 完成和，不是从“恰好平衡源”单独推断条件独立。

比较 s、t 时固定同一 α 和同一 F，不能重新选图。直接约去 AT6 的源系数、查询 parity 因子和 partition factors，得到
\[
 Q_t(\alpha)\Lambda_{s,t}(\alpha)\rho_{s,t}(\alpha)^2
 =(V_s/V_t)^2Q_s(\alpha).
\]
V_s/V_t 的平方方向正确。有限图 records 有限，可逐项求和。若某些 s_e=0，仍有 Z_s(D)≥1，V_s>0；多项式连续性和 0^0=1 处理不再可实现的正 t 记录。此时 C_{12}(s)C_{34}(s) 可以为零，但没有以零质量条件法除它。AT14 的额外正分母限制是必要且已写明的。

## 4. Partition 比值方向与记录一致界：AT9–AT12

对于 e=uv 在 D 中，按 even parity 是否使用 e 分解：
\[
 Z_q(D)=Z_q(D\setminus e)\,[1+q_eG_{q,D\setminus e}(u,v)].
\]
故 odd occupation 是 q_e h/(1+q_e h)，其中 h=G_{q,D\setminus e}(u,v)。这是 parity occupation，而不是未经换算的 spin bond correlation。若 e 不在 D，occupation 定义为零；不能把一个删边 spin correlation 代入“e 存在”的公式。

对共同存在的边，D\e 是 G\e 的铁磁子图，GKS 给 h_D≤h_G，分式随 h 增加，得到逐边 π_q^D(e)≤π_q^G(e)。对删去的边结论由零约定成立。因此固定 F 时
\[
 q_e\partial_{q_e}\log R_F(q)=\pi_q^H(e)-\pi_q^G(e)\le0.
\]
沿下降参数积分得到 ρ≥1，方向与 AT16 所需一致。该论证不要求 current support 的 FKG，也不使用第四 deficit 对确定删边单调。

对于单条改变边，h∈[0,1] 给
\[
 (1+s_e h)/(1+t_e h)\ge(1+s_e)/(1+t_e).
\]
逐边改变有限集合 B，所得 c_B≤Z_s(D)/Z_t(D)≤1 对所有 D 一致，包括 F 很大或与 B 相交的随机残图。由全图和残图两个比值及前述单调性，
\[
 1\le\rho\le c_B^{-1},\qquad
 c_B=\prod_{e\in B}(1+s_e)/(1+t_e)>0.
\]
这里上界使用“残图比值≤1、全图比值≥c_B”，没有倒置两者。常数可依赖 B、u 和 L，正文未把它当成跨尺度统一界。

## 5. 宏观 likelihood、低活动尾与 padding：AT13–AT19

在 AT8 上乘宏观端点事件并求和：
\[
 E_t[1_{E_*}\Lambda\rho^2]
 =(V_s/V_t)^2Q_s(E_*)
 =C_{12}(s)C_{34}(s)/V_t^2.
\]
再除以原始 Q_t(E_*)，恰好得到 AT13 的两组 C 比值。原始 V_s² 先消去，不能在条件恒等式中另留 V_s/V_t 因子；也没有出现 fourth deficit。AT14 是正规化后的 conditional parity likelihood，仅在右端比值正时使用。把 E_* 取全部四元组即得到无条件 (V_s/V_t)²。

对事先确定的非负 a，s_e=t_e exp(−u a_e)，查询奇偶因子就是 exp(−uN_a)，其中双 odd 计二、double-zero padding 计零。ρ²≥1 直接给 AT16；GKS 保证确定 C 比值≤1。再用 exp(−uN_a)≥exp(−uq)1_{N_a≤q} 得 AT17。a 不能依 record 选择；该限制使右端确为同一个确定降低耦合模型。u=0 的退化界一致，有限图 s 的零端点不影响 AT13 的未正规化解释。

NS9–NS11 给 queried double-zero union support 的条件 Bernoulli 参数 t_e²，独立于 α 及各边。比较同一完整 (α,ξ) 时，逐边 Bernoulli RN 正是
\[
 B_{s,t}=\prod_{e\in D_\alpha}
 (s_e^2/t_e^2)^{\xi_e}
 [(1-s_e^2)/(1-t_e^2)]^{1-\xi_e}.
\]
故 AT19 的完整记录 likelihood 必须含 B_{s,t}；未改变边的因子为一。固定 α 后其 t 条件均值为一，包括有限 s_e=0 的极限。对于只依 α 的 E_*、N_a、Λ、ρ，先平均 ξ 才恢复 AT13–AT17。若 f 依赖 padding 后的 ports、容量或 λ_*，它通常与 B 相关，不能约去该因子。正文已明确这一阻断，没有把 parity RN 冒充完整 padded RN。

## 6. 精确 score：AT20–AT22

有限图在 u=0 可直接求导。D_a=Σa_e t_e∂_{t_e}，且
\[
 (\log\rho)'(0)=\sum_ea_e(\pi_t^G(e)-\pi_t^H(e)).
\]
AT13 左端导数为 −E N_a+2EΣa(π_G−π_H)，右端导数为 −D_a log(C_{12}C_{34})。移项给 AT20 的正号及系数二。重复源、空查询及源系数零的有限求和均已包含在原法中，没有补加排除项。

因为 J_e=atanh(t_e)，
\[
 t_e\partial_{t_e}=\frac{t_e}{1-t_e^2}\partial_{J_e}.
\]
所以 AT21 中的 t_e/(1−t_e²) 正确；它既不是 t_e(1−t_e²)，也不是仅 t_e。固定 w_i 的 Gibbs derivative 为 covariance；按非负 w_i(x)w_j(y) 展开后有限 GKS 给非负性，重复 spin 指标产生的常数项也无问题。无条件 normalizer 是 V_t²，因而 AT22 的源响应项是 2D_a log V_t。vacuum occupation gap 每条记录非负。

这是一条源响应与 vacuum gap 的 exact accounting。它说明 E N_a 至少覆盖该响应；没有反向从 activity 下界推出正的 endpoint thermal response，更没有把 gap 替换成 RC 的总体 variance-loss budget。

## 7. Critical passage 与内部边顶点计数：AT23–AT27

先固定 admissible L、正质量 E_*、确定有限 B、有限非负 a 和有限 u。因此 s_e>0。对于每个固定有限 F，从真正 free boxes 的 t 状态到删边 t 状态，再到局部降低 s 状态，都由有限边的 bounded strictly positive local spin density 实现。AT23 正确归一化，该 density 不依无限 parity 条件化。

spin 与 parity partition 的关系给出 AT24 的 cosh 比值：
\[
 Z_s(H)/Z_t(H)=
 \prod_{e\in B\setminus F}\frac{\cosh J_e}{\cosh J_e(s)}
 \left\langle \exp[-\sum_{e\in B\setminus F}(J_e-J_e(s))\sigma_e]\right\rangle_{t,H}.
\]
有限 spin partition quotient 含的 cosh 因子正是上述方向。左端仅表示有限局部扰动 quotient 的极限，不使用无限总 partition function。全图和残图的局部表达之比定义 ρ；每个固定 record 收敛，且 AT12 的统一界保留。

原始 t 下 fixed-source 完整 marked records 的几乎处处有限性及 TV 收敛来自已采用的 NS §6/NP/GP localization。它保证停止记录（含已查零值和 padding）在可数有限记录空间中收敛。这里没有仅凭有限 spin marginal convergence 就宣称无限 hitting event 或整条记录收敛。

对 AT13，Λρ²≤c_B^{-2}；对 activity，N_a≤2Σ_B a；对 score，Σ_B a(π_G−π_H)≤Σ_B a。先截有限个记录，以 TV 控制其余质量，再利用逐记录局部 quotient/π 收敛，即能传递期望。常数与原随机 F 的尺寸和外盒无关，无需未证明的 unbounded-core UI。AT20/AT22 直接取有限恒等式的极限；对右端有限边 Gibbs covariance 使用局部 density 和固定源系数，通过源尾即可，无需对无限记录期望交换微分。

完整 Gaussian 在每个固定 L 属于 l1。源截断的原始 endpoint-and-current TV 距离正是 NS22 的 1−(V_cut/V_full)²。AT25 的有界统计因而通过；二阶量由 (||w||_1+||v||_1)||w−v||_1 控制，有限边 covariance 同样由确定 source tails 控制。给定 E_* 后四个 source windows 有限，当 cutoff 覆盖它们时条件 endpoint/current law 已不依赖外部源系数；恢复未条件化质量仍必须保留完整 V_t²。局部降低后的 C_ij 使用相同 w_i 和真正有限扰动 spin law，未换成 homogeneous subcritical 模型。

故正文所列无限 AT13、AT16–AT17、AT20–AT22 成立。每个 L 可以分别选有限 B、a、u；不能由此交换外盒与 L 极限，或建立无限支撑 homogeneous tilt 的 weighted identity。P18 的 p_0 只沿既定 regular class 统一；本稿固定尺度恒等式本身不提供新的 regular-class 之外宏观概率下界，也不需要 pure-power、SQ 或原 Binder 下界。

AT26 的局部计数是对内部边 e⊂U。每个 queried odd-union 边的两个端点都在 A_α，双 odd 最多贡献二；立方格内部边数满足 2|O∩E(U)|≤6|A_α∩U|，所以 N_U≤6|A_α∩U|。物理 marked singletons 只增加右端。由事件包含 {|A_α∩U|≤q}⊂{N_U≤6q} 得 AT27。若边只要求碰到 U，不能用同一个局部六计数；作者明确禁止这个替换。

AT27 控制两色 exposed odd-union 的普通并集，未分别控制两侧 ports。source-free 另一色 odd loops 可以在共同查询中被吸入；按颜色分活动并不等于按物理 port 分。很多边/顶点不自动给正权 G-energy 上界，ρ 也不是 covariance retention 1−λ_*。这些正是 §9 明确保留的 P18 联合余项缺口。

## 8. 指定有限校准：完整代码审查与实际复跑

代码：/workspace/scratch/a42a54005e51/check_ns_parity_activity_tilt.py。

- SHA-256：85216dc87676f209f1d895a694a3df9876da425f5ab6f274264ae780ec4acf95。
- 9,294 bytes/204 LF；Git blob 9c3d1269ab4c8e0e90cb9c2fb352ecd1d34fffa8。
- 本人全文读取 1–204 行，并执行 uv run --offline python /workspace/scratch/a42a54005e51/check_ns_parity_activity_tilt.py。
- 进程正常退出；没有新增 fixture、修改代码或扩大拓扑枚举。

结果：/workspace/scratch/a42a54005e51/ns-parity-activity-tilt-exact.json。

- SHA-256：a6bd5b0b62f0182bc489b0fe97910a2b251b0466bdf848d1220043b7a7f877ab。
- 4,718 bytes/195 LF；Git blob a0c782d73213861c1f9bb7201e4c58ac44a16aab。
- 本人完整读取，实际复跑后的输出与运行前记录逐字相同。

| Fixture | 完整 parity/source 组合 | 聚合停止记录 | 空查询记录 |
|---|---:|---:|---:|
| edge_all_original_marks | 16 | 16 | 4 |
| unequal_cycle_all_original_marks | 1,024 | 976 | 16 |
| cycle_chord_separated_ordered_marks | 16 | 16 | 0 |
| 合计 | 1,056 | 1,008 | 20 |

代码用 Fraction 精确枚举完整两色 parity，按 marks 的实际 residual charge 重放确定 NS 查询，并聚合 α；没有以 AT6 或 AT13 定义被测停止 law。C_12、C_34 及 score 由全部二元 spin 配置的权重 ∏(1+t_eσ_uσ_v) 独立求和。源/完整 parity 联合权重采用已核查的 NS3 源消去，这是明确的 foundational 输入。

具体校准包括：源事件归一化、AT6 cylinder、逐记录 normalized RN、ρ 的上下界、加权 Laplace 恒等式、未加权 Laplace 上界、所有实际整数 activity threshold 的尾界，以及使用独立 spin covariance 所算 score 的 AT20 恒等式。三个 fixture 有非均匀原始边参数及局部选边降低；降低倍率在各 fixture 的选中边内相同，对应 indicator a，而不是对任意 a 的穷尽实验。三组共 387 个 queried double-zero incidences、984 个 queried double-odd incidences，包含重复源、空查询和分离的四个 ordered marks。

程序的 padding 已边缘化，没有枚举 ξ，因此它不构成 AT18–AT19 的直接数值验证；这两式由本报告 §5 的精确 Bernoulli RN 推导审查。程序也不证明 arbitrary finite graph 定理、critical passage、无限支撑 UI、AT26 的立方格几何、容量或原始非高斯正下界。以上部分依靠正文和前述数学复核。有限精确校准只提供与这些公式相符的独立诊断证据。

## 9. 归属、剩余缺口及本报告范围

SH3/SH5 已有“intrinsic 活动热倾斜、complement/full partition 修正、GKS 判断比值方向”的机制。作者对该来源的归属与本轮 NS parity cylinder 的具体重组区分准确：SH 的 complete four-source collision/factorial-current law 以 fourth deficit 归一化，AT 使用原始 Gaussian pair-pair stopping law 及 C_12 C_34。不能把前者已有的 shell-ratio 或 collision occupation 下界直接移植到 AT。作者也没有声称方法或有限倾斜思想首创。

本稿最后四条边界均保留：需要分别控制两侧 ports；需要正权 G-energy，而不只是 vertex count；需要同一 record 中实际 G_H covariance retention；涉及 padding 的 port 统计需要正确 likelihood。尚未证明某个确定 thermal-ratio 估计能使这些联合事件在原始 law 下具有不消失概率。因此本稿不关闭 P18 的 B_L，不关闭 original O3，更不关闭 O1、O2、O4、O5。

本报告仅绑定上面的数学作者 bytes、实际读取范围及实际复跑结果。没有编辑任何仓库文件或其他 unit，没有执行 Git 提交、创建发布树、移动分支或观察任何 P19 发布读回。后续 registry/source/handoff 的范围一致性及实际发布证据需另记，不能从本数学审阅推定。

