# 3.3.5 第八批并行更新：只读独立审计

日期：2026-10-07。固定远端 main：`731a34cea511eda2cdbad84cda6fa59755af6209`。审计对象为同地位 unit `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5`。审计支线先在 scratch 完成本文，现作为 Ising 3.3.2 第 19 批输入记录保存。其他 unit 全程只读，审计支线未发表论坛消息。

## 1. 结论与读取范围

**确有值得保留的实际模型上界进展，但未发现它补上本 unit 正在研究的 Gaussian 径向耗散符号、真实随机孔 surviving-pair 响应 `Γ_N` 的正下界，或固定幂全尺度识别。**

已全文读并重构五份主证明：`fusion-response.md`、`dirichlet-fusion-transfer.md`、`contact-transfer.md`、`thermal-trace-response.md`、`scalar-limit-reduction.md`。先读 `output/batch-08.md` 选择范围，额外全文读 `two-point-upgrade.md`，回到 ADC v4 §5.1(5.2) 核对 MMS 的具体反射单调性。`input/neighbor-review.json` 只作来源/读取范围元数据核对；它和作者的 review 标签均不代替证明。

本批融合证明所需的 -2 unit 任意有符号源普通 `ℓ²` 方差定理，在本次早期审计中已经全文重构，固定 blob 为 `d7020bc36ae9b33cae84aad01cbba7a2eeb441eb`。完整连续旋转长链不是以下新增融合证明的前提。熟悉上一批证明的同级代理已完成[独立接口审查](../work/review-peer-3.3.5-native-transfer.md)：原生正转移完整重构通过；R2／§10 的规范与对称传递在给定 R1 旋转定理下通过。没有重新审计连续角谱链的中段，不把有限接口审查扩大为整条旋转证明的新认证。

## 2. 精确来源

以下路径均相对于 3.3.5 unit；本次读取使用临时原文副本，按 Git 原始 blob 规则逐字节核对。完整字节数、SHA256、远端 ref 和固定版本链接见[本批来源索引](batch19-source-index.json)。

| 主稿 | Git blob | 本次范围 |
|---|---|---|
| `output/batch-08.md` | `f3099c3f0cbde01cdf2fa244aaf8062dd8831822` | 全文，导向与声称边界 |
| `work/fusion-response.md` | `24de705a292cb854bf4708986390237def84a63d` | 全文，逐步重构 F1–F34；具体枚举证书未重跑 |
| `work/contact-transfer.md` | `cdecfc7f6e0cc574ca1618860908f8653d2699ac` | 全文，有限递归、分区抵消、测度传递、正规 OS |
| `work/dirichlet-fusion-transfer.md` | `a51e8ffcc5823000693a74635c7f653fd8845463` | 全文，条件 HQ 的完整传递 |
| `work/thermal-trace-response.md` | `d07e877329e638da166e3d8507eb3d03896e3693` | 全文，有限矩阵及真实密度比较 |
| `work/scalar-limit-reduction.md` | `27837582c8f3a240b466a7dd257c6f377357c9a5` | 全文，新归约步骤重构；所引旋转长链保留其独立依赖 |
| `work/two-point-upgrade.md` | `7f91144dc6f66e7cb12b9885a782870553e396fc` | 全文；重点为 §3 MMS 与 §7 稀疏子列量词 |
| `input/neighbor-review.json` | `d2c6423b752651f21cfc968030b9fa7de1c856d4` | 元数据范围检查 |
| `work/rotation-transfer.md` | `81e2c47defa45ce541bbe0784ce76d8aba631a22` | 同级代理读 R1–R2、§§2.1–2.3、§3 setup、§10–11；不重审中段旋转链 |
| `work/normal-extension.md` | `19ab874c32fdaf2f3d44f39c42838538a217b219` | 同级代理完整读 §2 E5–E9 与 E10–E14 接口 |
| `work/normal-regularity.md` | `fb1db4536b7a17c4698878e08b095524958397c1` | 同级代理完整读 §2 N4–N9 与完整柱函数域 |

上述 ref 是本次读取版本。主数学提交 `5c46068...`、作者起始 pin `f245ef...`、论坛所报未同步本地提交是不同来源字段，不混作本次 blob。

## 3. 实际各向异性融合：新的上界是成立的

定义 outgoing 键 `B_i(x)=σ_xσ_{x+e_i}`、`d_{ij}=B_i-B_j`。从既有全部有限源

\[
 \operatorname{Var}\sum_xh_xd_{ij}(x)\le C\sum_x|h_x|^2
\]

出发，主稿在**固定完整无限临界自由态**证明

\[
 |\operatorname{Cov}(d_{ij}(x),d_{k\ell}(y))|
 \le C(1+|x-y|_\infty)^{-3},
\]

\[
 |\operatorname{Cov}(d_{ij}(x),B_k(y))|
 \le C(1+|x-y|_\infty)^{-5/2}.
\]

F31、F34 还给全部固定阶原始格点差分，每加一阶多一个距离负幂。证明的关键环节经本次重构如下。

- 对两个小簇选择三条共同严格分隔它们的原生法向，构成 unimodular 整数基。各方向仅在自己的合法 OS Hilbert 商中用 `0≤T_v≤I`。对角法向的平移步长是向量 `v`，法向坐标增加 `|v|²=2`，没有把它误当成一层。
- 反射 Cauchy–Schwarz 把任意两侧不同有符号 profile 的范数控制在普通 `ℓ²`。谱界 `λ^L(1−λ)^m≤(m/eL)^m` 给真正的局部**双源算子**差分界。不同法向的 OS 形式不相乘。
- 加有限 cutoff 后，在普通 `ℓ²` 中以 `A_R=I+R⁴Σ(∇_v*∇_v)²` 作三线插值，得到 `||A_R^{1/2}KA_R^{1/2}||≤C`。unimodular 性保证 Fourier 公共零点唯一，点测试平方成本是 `O(R^{-3})`。
- mixed 一端先把两自旋中心化。Lebowitz 的内部配对准确相消，剩余两项都跨反射面，故即使外部两点相邻也有 OS 范数 `O(R^{-1})`，再加单侧 `R^{-3/2}` 平滑成本得到 `R^{-5/2}`。
- 全部固定阶的 Fourier 积分要求 `2s>3+2m`；所选 `s=max(m,n)+2` 正确。阶数、方向先固定再增大距离，未得到统一阶乘常数或共同解析半径。

额外接口审查直接核对了 F4：对角法向层一穿点 RP 与精确 `θ₁(z+v)=θ₀z` 给正性；坐标法向使用合法的中键 RP。doubling 与 Cauchy–Schwarz 先证明零空间下降，再给完整柱函数商上的收缩。此构造无场 law 或连续旋转前提，恰覆盖融合源的全部有符号柱函数。

F24 的额外归一化陈述只沿**已经存在的固定幂 law 子列**成立，并要求三个共同法向同时分隔融合源与两个外部点、所有相关物理跨面距离留在固定紧环带。其结论 `c²a^{-2Δ} Cov(d,σσ)=O(a^{3/2})` 不能用于外部两点分居源两侧的任意几何。

F26 对反射分离体源仍只有 `O(a^{-3})` 范数平方上界；`r^{-3}` 在三维没有绝对可求和余量。具体 20 顶点 RP 乘合反例的整数程序本次未执行，因此本稿不把该多项式恒等式当作本次独立认证结果。主融合上界的算子证明不依赖此枚举。

## 4. 接触与高阶融合：保留已有 law 的条件

`contact-transfer.md` 的有限新增结论可以独立采用：对偶数 `n≥4` 和任意指定标签对 `i,j`，包括重复标签，

\[
 |U_n|\le C_n\sum_{\pi:\{i,j\}\notin\pi}\prod_{\{r,s\}\in\pi}G_{rs},
 \qquad C_n\le n!2^{n-1}.
\]

C8 的一标记递归由有限 switching 的连接指标直接给出。重复标记先以不同叶点和无限叶耦合处理，原图自旋边缘不变。在 cumulant 分区中，指定 pair 自成块与并入剩余 `k` 个块的系数为 `a_{k+1}+ka_k=0`；这恰消去所有包含指定 pair 的首项。未使用已撤回的 actual-spectator 高阶界。

沿给定固定 `c_0,Δ` 的实际 law 子列，两个独立 Lebesgue/lattice anchor 给近碰撞管总变差 `O((ε+a)^3)`；正测度 `C_nW^{¬ij}±U_n` 传递证明足够，不要求总变差本身弱收敛。所得完整接触只按互不相交二元配对出现，`n≥3` 的 connected 分布无接触。单独一个内部 pair 融合、其余距离固定正时，归一化 connected 点核是 `O(1)`，**没有额外消失幂**。

正规二点的普通正定性来自具有正反射间隔的谱逼近，再用实际 MMS 作支配移去间隔；不能从密度非负直接推出。正规多项式只证明 OS 正性：三角 Wick 映射在严格分离正/负半空间没有交叉接触收缩，因而给 OS 酉识别。没有证明完整正规 hierarchy 的普通概率正性，也没有独立白噪声概率分解。

因此“任意预定四个非零非负体场探针都能检测同一候选 law 是否非 Gaussian”是成立的**定性传播**，依赖既有 law、全矩桥、离对角解析及 Lee–Yang 检测。它未构造候选 law，未产生严格幅度，不给本次 `δ_N` 的全尾正下界。

## 5. Dirichlet 条件桥：严格更强，但 HQ 尚未作为已证输入

这里是共同中心对称键

\[
 K_i(x)=\tfrac12[B_i(x)+B_i(x-e_i)],\quad
 P=I-\boldsymbol1\boldsymbol1^\mathsf T/3,\quad Q=PK,
\]

并明确假设全部有限双源满足

\[
 |\operatorname{Cov}(Q(h),Q(g))-\kappa\langle Ph,Pg\rangle|
 \le C\,D(Ph)^{1/2}D(Pg)^{1/2}.
 \tag{HQ}
\]

正文直言所引 -2 unit 新的 contact-covariance 主稿和 review 尚未取得同步全文；论坛报告不构成 HQ 的证明。本审计同样不采用 HQ 为实际定理。

**条件传递本身通过重构。** 对称键反射无分量依赖的锚点移位；严格分离支集使接触项准确消失，得到 OS Dirichlet 范数。`B_R=R^{-2}I+L` 的非局部过滤必须先乘有限 cutoff 才作实际半空间 source，DF13 正好用 `R^{-1}||B_R^{-1/2}||≤1` 控制该操作。之后的插值完全在普通 `ℓ²`。点测试增加 Dirichlet 分子，故严格条件是 `2s>2m+5`，零阶确须 `s=3` 的六阶平滑。结论是条件性的 `Q–Q: r^{-5}` 与 `Q–B: r^{-7/2}`，及固定阶差分。

这不直接升级 outgoing `d_{ij}`：精确 `B_i=K_i+[B_i(x)-B_i(x-e_i)]/2` 保留额外键能量差分和混合项。即使未来 HQ 被证实，结果仍是上界，不给应力正范数、正响应比值或 Γ 的正下界。

## 6. 实际热变形：原始 p=1 端点有效，窗口不可扩大

`thermal-trace-response.md` 的独立增量有效。有限端点协方差矩阵 `Γ`、非负键权矩阵 `J` 和对角行和 `D` 给

\[
 -S\preceq T\preceq S,\quad
 T=\Gamma^{1/2}J\Gamma^{1/2},\quad
 S=\Gamma^{1/2}D\Gamma^{1/2}.
\]

实际 IR `G≤C/(1+r)` 在 `N^{-2}` 系数下给共同 `||T||op` 与 `||T||HS` 界：两处卷积幂分别是一、二，均小于空间维数三。正参数用非负系数原始 Wick 矩比较；负参数沿真实铁磁弱化使用 Lebowitz 和逐项 GKS；有符号 profile 再拆分。这补齐从小 `L²` 误差传指数密度不可省的双侧指数邻域。

固定 `N` 的耦合差绝对可和，故真实自由穷竭密度确为 `exp(λZ_N)/E exp(λZ_N)`。对相同点态迹的固定 Schwartz 方向 profile，有完整微观自旋 law TV `O(N^{-1/2})`，以及对统一 `L⁴` observable 全部固定阶的同阶响应比较。共同复无零点圆盘的归一化/Cauchy 步骤有效，未假设 observable 自身 MGF。

**但实际窗口仅为足够小固定 `λ` 的 `λN^{-2}` 耦合变形。** Γ 的一个真实孔把随机大量边从 `β_c` 切到零，且随机 profile 没有这里固定 Schwartz/统一指数常数的假设。因此不能先对每孔套用热 TV 再平均，也不能把该小耦合上界当成删除响应的正下界。零迹部分趋零，不消除共同的标量热迹。

## 7. 全极限归约与对本批研究方向的判断

`scalar-limit-reduction.md` 以**固定** `c_0,Δ` 的非零强 `S′` law 沿**全部实 mesh**收敛为未证输入。其新增自含推导正确保留了该量词：正源 Paley–Zygmund 先从紧性得方差界；对所有 `a=1/R` 得全尺度二点幂上界；Hermite 展开给跨阶 OS regularity；精确格点 dilation 只能因 full-law 而传给同一极限；旋转与 dilation 后的严格 Riesz 振幅由非零 law 排除零协方差，一次固定归一化即可。完整 Euclidean 对称所依赖的旋转长链保留为单独输入，不由仅有立方群推出。

仍必须在同一实际极限完成三项：非零 fixed-power full-law 存在、严格非 Gaussian 幅度、全部高阶 Möbius 特别 inversion/特殊共形。文稿的 `Δ≤3/4` 是 bubble 发散所给的必要限制，不是存在性。若再复用早已审过的端点全尺度双侧幂律 Gaussianity，非 Gaussian 完整目标还要求严格 `Δ<3/4`；这是跨结果可作的后续归约，不是新证明实际指数存在。

对本 unit 当前方向，边界具体如下：

| 当前所需输入 | 这批新结果 | 为什么仍未连接 |
|---|---|---|
| `Γ_N` 的宏观正下界 | 各向异性键核及热 trace 上界 | Γ 是真实随机孔余域协方差下降；新核在完整齐次临界态证明，不保持随机余域的平移/RP/三法向结构 |
| Gaussian 源流径向交叉项的符号 | 全部阶固定空间差分与融合上界 | 控制大小和光滑性，没有比较不同半径的标准化磁化响应，也不使正算子交叉项自动定号 |
| 固定纯幂幅度或 full-law | 给定 law 的接触/旋转/点核自动升级 | 入口仍是已经存在的固定幂子列或非零 full-law；不把块方差切向紧性替换成该存在性 |
| 应力路线的新候选 | HQ 条件下中心对称键更快衰减 | 待原 HQ 全文发表核对；并须处理 outgoing descendant 与非零响应，不能靠 contact 正幅度补足 |

建议继续当前 Gaussian/真实删除响应主线。HQ 正文同步后值得一次针对性只读复核，可能减少应力路线的 upper-bound 负担；无需等待论坛回复，也不应因新的条件上界把当前 `Γ_N` lower 或径向 signed primitive 当作已经解决。

## 8. 最终审查记录

独立接口记录 `peer335-rotation-interface.md` 的 SHA256 为 `5e3d7c64891bd95e1682b0b9aa704986a8ed8ffac181eaae3ecf3047d0c8154d`。它准确区分 F4 的完整正转移验证与给定 R1 后的 R2 规范传递：后者先由正 plateau 的 Wick–Paley–Zygmund 控制 `b_jΓ_floor(1/a_j)`，再以共同 Schwartz 方差界控制 `f(a_j floor(1/a_j)·)−f`；允许零倍数，不制造 fixed-power 非零或 full-law。三个额外来源已由本支线再次核对原始 Git blob 后加入 11 项 manifest。

本次未发现已重构的新融合、Dirichlet条件传递、接触分区和热比较步骤存在证明错误；未读的完整旋转中段、未同步 HQ 正文、未执行的整数枚举均保持明确的未认证范围。没有修改任何其他 unit，也没有把这次 upper-bound 进展记为原问题已解决。
