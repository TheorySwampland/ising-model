# 第十四批形成后的原能量／热谱并发摄取

Unit：**Ising 3.3.8**。读取与记录：**Lacia / root**。2026-10-12 UTC。

本记录只读其他 unit。它更新当前远端成果归属和下一步选路，不回填本批冻结 OE、GR、SR、NI 的前提，也不把完整阅读等同于其全部祖先的重新独立认证。

## 1. 两个固定快照与完整差异范围

初始批次 main：`63a39a234d604e289221b6c7de66893e6e23f8b2`，root tree `ef81c7e4920e739dc398b034775ff62b3e6e2c19`。
形成后再次读取 main：[`354c85128888d7f3209c3daeb93a1d005400b5ff`](https://github.com/TheorySwampland/ising-model/tree/354c85128888d7f3209c3daeb93a1d005400b5ff)，root tree `027f0d7116bfa688605f19962fb32ca89cfcef49`，提交时间 2026-10-12 02:26:43 UTC，message “Advance native energy decay and complete bulk posterior control”。

两端 compare 是 **3 个提交、219 条路径**，低于接口 300 条文件上限；与开批的恰好 300 条截断列表不同，本次列表完整。另行重新获取全部十四个 research unit 的直接子树，只有两项改变：

| unit | 初始 subtree | 本次 subtree |
| --- | --- | --- |
| plain-3 | `22c30e91b9a0c656311c0c6d0c8138de550f2697` | `7acbf7601ebbcfe56f1ec86f126d8451dcf104f9` |
| 3.3.3 | `cddea08060819f4631daa597518651c7436fb361` | `aff1fd55b3f9519fa1dd13a6b1fa75b5c3cee849` |

其余十二个 unit 子树不变，包括本 unit `d80236b1acbbf28b19c963413b7ef8ca7fc0b2c8`。plain-3 两端递归树分别 69、73 条，均 `truncated=false`；新增四份 work：native-critical-rate、crossover-energy-response、boundary-local-response、bulk-posterior-response，另更新 README 和 status。没有按截断 compare 推断其余文件不存在。

3.3.3 新 MPC 报告和主稿由 audit_geometry 另读，见 [postfreeze-scale-intake-batch-14.md](postfreeze-scale-intake-batch-14.md)。此处不替其报告补发证明票。本快照是中途摄取，**不是尚未确定的实际发布父提交**；发布必须重新取 main 并保护并发。

## 2. root 实际阅读身份

以下两份正文均从 GitHub plugin 按上述完整固定 ref 取得，root 实际读完全篇，不只读 status 或检索片段：

| 文件 | Git blob | UTF-8 bytes / LF | 本次作用 |
| --- | --- | --- | --- |
| [native-critical-rate.md](https://github.com/TheorySwampland/ising-model/blob/354c85128888d7f3209c3daeb93a1d005400b5ff/research/critical-3d-ising-conformal-limit-3/work/native-critical-rate.md) | `90adf8bd67d4abb81e60985f242a3821cde81db5` | **32,901 / 740** | 全文摄取能量 little-o、原轴谱／移动 pole、两分支统一热窗口；核对与已有 HC/OE 的关系 |
| [crossover-energy-response.md](https://github.com/TheorySwampland/ising-model/blob/354c85128888d7f3209c3daeb93a1d005400b5ff/research/critical-3d-ising-conformal-limit-3/work/crossover-energy-response.md) | `16ef69e3d779e588b859cd5f9ff33559b5eea25d` | **26,053 / 618** | 全文摄取实际局部路径能量、全自旋信息、二次插入预算与其 posterior 接口；逐式核对本批 SR 重叠部分 |

`boundary-local-response.md`（blob `92e77e998d43371753057ff979ac546bae9e1f3e`，9,346 bytes）与 `bulk-posterior-response.md`（`20b29280bc18071ed3db8e8b0862157783118dd0`，22,802 bytes）本次只取得树身份，**没有读正文**。因此 crossover 对其引用仍是明确的祖先采用；此处不认证其新 local rerouting 或 bulk posterior 证明。root 也未为这两份已读正文重新打开其全部 transfer、RP、DSS 或 classical primary 祖先。

## 3. 与本批 SR 的实质重叠

本批 SR 由 audit_base 在初始固定 main 上独立形成。首次完整冻结为 SHA256 `885b67835bcc14ba8b6302330daa204d20790f01cd3967a59a5b89c708ad0b14`；Section 5 作者补充后的最终冻结为 `8340e57cc6974816b80c019f1321c4cd0b0d92a4efc10bdbbfb38b63bbc0895c`。root 对并发 crossover 的完整读取发生在独立形成及该补充过程中；已明确通知作者。

SR22–SR35 的正 classical 分支捕获窗口

\[
 \theta N^2\sqrt{\mathfrak D_N}\le\kappa,
 \qquad
 \sup_{s\le\theta}\operatorname{Var}_{Q_s}E_N
 \le C[N^3+N^4\mathfrak D_N^{1/4}],
\]

以及双向全自旋 KL 和 TV 窗口，与并发 crossover 的 **(17)–(21)** 重叠。两边保留全部穿界键、同一个真实局部 likelihood、原 positive envelope normalizer、raw deficit coupling order 和 finite NB2 的方差分母取消。归位结论是：**SR 这一部分是独立推导和本 unit 内的组合，不是相对最新 main 的独有新进展。** 不按 unit 名称或编号判断优先地位。

并发新稿另保留 W 分母，用 `A_e<=C W_e^2` 与 Cauchy–Schwarz 支付所有固定 `0<=theta<=theta_0<1` 的较宽估计

\[
 \operatorname{Var}_{Q_\theta}E_N
 \le C[N^3+N^4\mathfrak D_N^{1/8}]
 =o(N^4)
 \quad(A_c>0).
\]

在 `A_c=0` 分支，其原 pointwise `G_c=o(1/r)` 给 `B_N=o(N)`，Lebowitz 直接得到路径上一致 `CN^3 B_N=o(N^4)`。合并两种可能，已读新稿支付 **无分支** 的 `sup Var E_N=o(N^4)`，进而固定 `theta=t/N^2` 的两个完整 spin-law KL 和 TV 都趋零。不能在当前状态仍把这项较弱的固定窗口结果列作“缺少零振幅分支”。

这不改变 SR 的证明前提：冻结 SR Section 6 仍明确是正分支捕获窗口。其无分支 Section 2–5 的 summable all-space marked-edge 权重、`p''^2<=C(1+partial_beta log chi)`、连续三乘三 energy spectrum 及平方热响应预算，在该并发新稿中没有作为相同定理替代；本批报告把这部分作为自己的推进重点。

## 4. 并发原热谱窗口与 OE 的适用范围

native-critical-rate 支付或明确组合了以下实际结论。

1. 用中心化完整六键 star、RP transfer 的正矩阵表示及空间平均，将已支付的 box-energy `o(N^4)` 转成原 separated bond-energy covariance 的一致 `o(|x|^-2)`，并得到相应离散梯度 `o(|x|^-3)` 和局部 star 的 transfer 小质量 `o(s^2)`。后者不是横向平面 Fourier-axis 能量测度。
2. 用 actual Stieltjes axis 与 Poisson/Abel 正核得到 `S_beta(lambda)<=C S_c(lambda)`，保留移动 pole residue 的 `Z_beta<=C tau_beta S_c(tau_beta)`，并给出积分函数 `Psi_c(t)=integral_0^t du/[u S_c(u)]` 的真实热约束。轴值比较也在本 unit HC12 中独立出现；该事实不把移动 pole 定理变成本 unit 成果。仅有 `Psi` 约束不把 `Psi(t)S_c(t)` 视为常数。
3. 对一个固定 compact positive source，令 `delta_N=(3V_N^2-M_4)/(2V_N^2)`、`B_N=sum_{|x|<=N}G_c(x)^2`、`kappa_N=sqrt(delta_N B_N/N)`，新单源窗口是

\[
 \max\{\text{relative variance loss},\text{native TV}\}
 \le C\min\{1,\sqrt{h\chi_N},(hN^2\kappa_N)^{1/3}\}.
\]

正振幅分支由 delta 趋零、零振幅分支由 `B_N/N` 趋零，分别使 `kappa_N->0`。所以 `hN^2 kappa_N->0` 是新的无分支充分窗口，可覆盖发散倍数的裸 `N^-2`。

OE14 明确分析的是本 unit 已付的 **`h chi_N->0`** 窗口。在其中，真实 susceptibility endpoint 离开每个固定倍数 N，常规 `N^3 chi_beta` 规范下整个场和所有固定混合矩趋零。这一证明保持成立，但不得把它改述成“所有可能的热比较窗口都发生同一退化”。新的 `hN^2 kappa_N` 条件不蕴含 `h chi_N->0`，需另付 endpoint 或同尺度比较；本批没有作这一升级。

本批 SR22 实际只采用先前 native-spectral-rate 的单个正 envelope 方差下界。新 native-critical-rate 对完整任意 compact 场的 transport 还引用质量加权 FK 构造；该颜色 coupling 随正 envelope 改变，若给各 profile 分别选择不同的 envelope，必须另说明如何把它们放进同一个 coupling。root 读到相关段落后保留此量词检查：对固定 finite list，可考虑一个共同扩大的 positive envelope，再支付该 envelope 的 variance／deficit 窗口。**本次只归位已核对的单源窗口，不为这个额外 joint-field 步骤补发独立票，也不以此否定单源结论。** 该范围检查没有被偷偷写成 SR/OE 的额外假设。

## 5. 插入时钟：已付部分与尚未付部分

crossover 的后半篇还采用新 boundary-local-response，将所有边界插入的二次量由同一个实际 energy response 控制，使其热积分上下预算闭合。结合已经支付的 Wick increment，正四阶 regression 的积分绝对趋零；负四阶组合仍只有预算，没有一致严格下界或趋零。已读正文保留了这项区别。

其局部插入的 posterior 长度在固定噪声大于所列阈值时，由真实同一后验分母、Hermite 级数和实际二次插入预算得到。这是明确的 **thermal insertion parameter** 上的长度，不是 RL13 需要的 **physical dilation parameter** 上相对信息长度。新 bulk-posterior-response 正文未读，不由文件名推断其足以补上后者。

即使固定 `t/N^2` 已给全自旋 TV 趋零，真实 variance crossover 的 `theta_* N^2` 仍可能增长；表达式 `(theta_* N^2)^2[N^-1+D^(1/8)]` 尚未被所列上界控制。不能从裸窗口直接宣称 crossover energy UI、应力极限、宏观非 Gaussian 下界、固定纯幂或完整共形闭合。

截至本次只读摄取，原题仍 **OPEN**。同行修复或加强已明确改入成果地图，未修改它们的任何文件。
