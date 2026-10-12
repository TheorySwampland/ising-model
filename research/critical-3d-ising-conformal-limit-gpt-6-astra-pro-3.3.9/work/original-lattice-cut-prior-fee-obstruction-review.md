# OLC 完整非作者审查：原临界格点的 cut-prior Gram 费用障碍

Ising 3.3.9；2026-10-12 UTC。指定完整审者：/root/overlap_subdivision_review。被审对象的唯一数学作者是 /root/repeated_sector_bounds。本票是精确冻结之后的一次完整、非作者、非盲审查。

**判定：PASS OLC1–23、全部未编号证明、有限原法则及所列来源范围；0 必改数学问题、0 未解决 blocker、0 候选修补。** 冻结记录的拟任审者通知句按 §1.2 的真实时间顺序作明确限定；这个角色解释不增添数学前提，也不修改冻结字节。实际作者仍须本人全文接收此精确最终票。

通过的是两个显式静态 cut-prior 费用在原临界耦合、原 Gaussian 率的有限 free-box 序列上的发散。原实际 \(\mathcal L(t)\) 的大小、无限归一化 \(\Pi_0\) 的构造、原正第四振幅及完整共形标度极限都不由此决定。

## 1. 精确对象、真实阅读和非盲角色

### 1.1 被审的两件固定对象

以下路径均位于 /workspace/scratch/8adc72944d9b/。

| 对象 | Bytes / LF / CR | SHA256 | Git blob |
| --- | ---: | --- | --- |
| original-lattice-cut-prior-fee-obstruction.md | 27,806 / 325 / 0 | e692cfc072a81ab14eba673801860b95b0861712bf884e0c587aa5eee030a6b9 | 9f3dfdad3b634e9c18815adb15f9d1b3b3b8cb1b |
| original-lattice-cut-prior-fee-obstruction-author-freeze.json | 21,553 / 368 / 0 | 6cc018edefca927c192cfebe5923a3b1b5a5548e726318e4e09feef594f55d19 | 613959902aa56bdd411dcc737ce143875b422b44 |

作者交付的是 OLC-author-v1。收到两件精确身份后，本人实际全文读取主稿 1–115、116–225、226–325，以及 freeze 1–125、126–245、246–368，六段均完整返回。复核阶段又完整读主稿 1–99、100–275、276–325。所有编号、未编号计算、来源表、形成说明、常数选择和原题限定均已读到。

17:51:01.119623 UTC 首次两件身份匹配；17:53:01.921439 UTC 核作者绑定的 22 个不同路径无差异。写票前的 17:59:29.441191 UTC 再次核准这 22 件及 freeze 自身五项身份，0 mismatch。这里的 22 件是主稿 1、直接来源 18、行政保护件 3；不把 hash 当作正文阅读。最终审票的自读及最后身份重核将另以交付消息报告，不在正文嵌入循环自身 hash。

### 1.2 形成隔离及通知句的准确解释

本人在 OLC 冻结前只提供了已缓存旧来源的条号、路径及自己的阅读范围，未提供 OLC 的 core-root 事件、相对盒等周、原 Gram 概率、实际谱下界或时间费用推导。本人没有打开 OLC checkpoint、形成中的正式稿或任何未交付审票，也没有编辑作者稿件。这里的数学重建全部发生在正式冻结交付之后。

本人是旧 OGM、SCF 等稿的完整审者，是 bounded source-navigation 的作者，也是本 unit 其他 native 稿的作者。与本稿作者存在既有合作和交叉审查关系；本票不声称盲审或团队之间毫无关系。旧身份不提供新的 OLC 票数，旧作者接收也不替代本次重建。

freeze 的 authority_and_roles 第三项使用 “notified as intended … only after exact final freeze”。消息历史确有一次**冻结前的拟任角色预告**，同时明确禁止打开形成稿或提供证明帮助；**精确冻结后的正式审查邀请及首次 OLC 数学全文阅读**才开始本次审查。作者正式交付时也明确要求按这个实际顺序解释。因此本票只采用后一个含义，不采用“连拟任角色预告也从未提前发生”的字面加强。这个解释须在实际作者接收中保留，无需回写冻结件。

作者 freeze 中 parent 当时报告 stream error、CPH 当时等待单独审查、CIG 当时尚无交付审票，都是该形成 cut 的历史陈述。后继恢复或交付不倒填到 OLC 形成来源。本人不预签 parent 的全文采用、作者未来接收或任何发布。

## 2. 逐号覆盖与结论

| 编号 | 实际核查内容 | 判定 |
| --- | --- | --- |
| OLC1 | 原无限临界 free covariance、Gaussian 源、原 \(\lambda_R\) 和三个完整和 | PASS |
| OLC2 | Fourier 非负、cosh 恒等式、所有正宽度的 Poisson 比较及 Gaussian 质量 | PASS |
| OLC3 | 每个有限盒全部正源、全部正率，分母仍取原无限态 \(\lambda_R\) | PASS |
| OLC4 | 自由域二点比较、逐点适配、实际完整协方差的 Schur 上界 | PASS |
| OLC5 | 完整 sourced-plus-vacuum 根律、一次 \(g\)、完整 \(T_0\)、严格正支撑 | PASS |
| OLC6 | 旧原根一二矩的准确应用，未加权物理根、完整 HS 余项 | PASS，旧式不计新增 |
| OLC7 | 固定 \(R\) 的确定性极限、窄 Gaussian 比较及统一 core-root 下界 | PASS |
| OLC8 | 每固定尺度有限个根同时成立的充分大盒条件 | PASS |
| OLC9 | 用实际一二矩获得原 \(Q_k\) 概率，常数 \(a^2/8\) | PASS |
| OLC10 | 同一原根律的精确占据式、单物理场二次微分和重复钉点 | PASS，旧恒等式正确重建 |
| OLC11 | 原 pointwise IR 壳求和，所有 core roots 的 \(O(L^2)\) 占据期望 | PASS |
| OLC12 | 相对盒体积的 Markov 尾 \(C_2/L\) | PASS |
| OLC13 | 同一 \(Q_k\) 事件交集、\(p/2\) 概率及 \(|C|\ge a\lambda_R/2\) | PASS |
| OLC14 | 含触碰自由边界的相对盒等周、full fibers 扣除及全部常数 | PASS |
| OLC15 | 全顶点 cut prior、partition 方向及所有跨边项的非负展开 | PASS |
| OLC16 | 原固定 \(J_c>0\) 给真实 cut-relative entropy 下界 | PASS |
| OLC17 | Jensen 只用于 \(T_0\) 上界，未改变均值平方定义 | PASS |
| OLC18 | 原根权、独立双 \(Q_k\) 在倾斜前的概率、一次 \(g\) 和 \(\lambda_R^{-2}\) | PASS |
| OLC19 | 每固定正参数的费用发散、确定性递增盒选择与真实限序 | PASS |
| OLC20 | 固定尺度的确定性二次源和单调极限 | PASS |
| OLC21 | 原同参数实际谱范数的统一正下界 | PASS |
| OLC22 | CPH 显式未放松函数、实际 \(\rho\) 和严格正时间系数 | PASS，定义级输入 |
| OLC23 | 每固定 \(t>0\) 的未放松费用发散及小时间 relaxed fee | PASS |
| 全部未编号段落和 freeze | 原 actual \(P^{-3}\)、源与角色、有限边界、未采用定理和原题 OPEN | PASS，含 §1.2 解释 |

下面给出独立计算及适用范围；这不是仅依据旧审票或作者结论投票。

## 3. 原 Gaussian 归一化和有限谱约束

固定的 \(G\) 是原临界 nearest-neighbor free 状态的二点函数。\(G(0)=1\)、\(0\le G\le1\) 和 Gaussian 可和性保证每个固定 \(R\) 的 \(W_R,W_{2,R},\lambda_R,{\cal V}_R\) 均有限，且 \(\lambda_R\ge1\)。定性临界 susceptibility 发散及非负项单调收敛给 \(\lambda_R\to\infty\)，不需要其速度。

正定 \(G\) 有有限正谱测度 \(\eta\)。在固定 Fourier 约定下，Poisson 求和给
\[
\widehat w_s(\theta)
=(2\pi)^{3/2}s^3\sum_{\ell\in\mathbb Z^3}
 e^{-s^2|\theta+2\pi\ell|_2^2/2}\ge0.
\]
因此 \(F_s(x)\) 是 \(\widehat w_s\,d\eta\) 的 Fourier 系数，绝对值不超过其零点值；实空间和又非负，故 \(0\le F_s(x)\le\lambda_s\)。不要求存在谱密度，也不要求未知的径向单调性。

对每个 \(s>0,\gamma\ge1\)，逐项比较指数给
\[
\widehat w_{\gamma s}\le\gamma^3\widehat w_s,
\qquad \lambda_{\gamma s}\le\gamma^3\lambda_s.
\]
取 \(s=R/\sqrt2,\gamma=\sqrt2\) 得 OLC2 的 \(2^{-3/2}\)。这也覆盖 \(R=1\) 时较窄宽度小于一；没有越过 Gaussian 估计的定义域。

另外，由 \(G(y)=G(-y)\)，成对合并 \(y,-y\) 的指数项确实得到
\[
F_s(x)=w_s(x)\sum_yG(y)w_s(y)
 \cosh(x\cdot y/s^2)\ge\lambda_sw_s(x).
\]
三个一维 Gaussian 和相乘给 \(W_R,W_{2,R}\asymp R^3\)，再将上述下界乘以 \(w_R(x)\) 求和得 \({\cal V}_R\ge\lambda_RW_{2,R}\)。没有把方差除以平方源和当成同一个 \(\lambda_R\)。

在 \(V_L\) 上，\(G_L(x,y)\le G(x-y)\) 和源非负给 \(F_{R,L}\le F_R\le\lambda_R\)。所有率严格保留 \(q_R=w_R/\lambda_R\)。因而 \(q_RF_{R,L}\le w_R\)，且对 \(v_i=\sqrt{w_R(i)}\)，
\[
(A_{R,L}v)_i
=v_i F_{R,L}(i)/\lambda_R\le v_i .
\]
有限矩阵非负逐项，weighted Schur test 给算子范数至多一；协方差 PSD 独立保证其为非负自伴算子。正向量 \(v\) 无需有一致正下界。实际全部观察坐标都保留，并未压到源方向或改选率。

## 4. 完整原根律、Gram 概率和 actual 密度

归一化 \(Z_U=2^{-|U|}\sum e^{J_c\sum\sigma_e}\) 正是零源 factorial-current partition。固定根分量 \(C\) 后，所有跨出 \(C\) 的两条 current 计数均为零；外部两份无源 current 的和为 \(Z_{V_L\setminus C}^2\)。内部 \(W_{xk}(C)\) 要求两条完整正支撑之并连通并张成 \(C\)，保留物理 \(x,k\)。按原 \(w_x\) 求和并除以 \(F_{R,L}(k)Z_{V_L}^2\)，得到主稿的准确 \(Q_k(C)\)。

当 \(x=k\)，parity 边界为空而物理根仍在；单点权一、正偶数边、真空支枝和所有重复标签都保留。全正有限源保证 \(F_{R,L}(k)>0\)，没有未归一化零通道的非法除法。这里始终是两条原 \(J_c\) 物理 current 的 sourced-plus-vacuum 律。

零场自由域 GKS 比较和补域零延拓给 \(B_C\) 对称、逐项非负。对于 \(Q_k\) 支撑内的每个 \(C\)，
\[
B_C(k,k)=q_R(k),\qquad
\langle B_C,B_D\rangle_{\rm HS}\ge q_R(k)^2>0.
\]
非负性来自条目，不需要把 \(B_C\) 认作 PSD。

有限和及倾斜前的 \(Q_k\otimes Q_k\) 独立性给
\[
\sum_{C,D}Q_k(C)Q_k(D)g_k(C,D)
=\left\|E_{Q_k}B_C\right\|_{\rm HS}^2.
\]
因此主稿的 \(T_0>0\)，原 \(\Pi_0\) 恰好归一化。使用的是均值的平方，且 \(g\) 仅一次；不能把倾斜后的 \(C,D\) 宣称独立。

actual 部分也经过直接核算。每个原信号坐标为 \(\sqrt q_i\sigma_i\)，故完整信号平方范数恒为 \(q_\Sigma\)；删去 \(C\) 的输出信号平方范数为 \(q_\Sigma-S_C\)。同一 Gaussian 密度作分母时，
\[
\frac{p^0_{C,t}}{p_t}=e^{tS_C/2}R_C,\qquad
p_tR_C^2R_D^2
=e^{-t(S_C+S_D)}(p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}.
\]
两个比率在同一原输出 \(O_t\) 上相乘。\(p^0_{C,t}\) 是删掉信号坐标后的输出律；后面的全顶点 cut prior 保留了 \(C\) 内自旋，两者不同。\(t=0\) 使用直接比率，不把退化 Gaussian 当密度。这里没有产生任何 actual 下界。

## 5. 旧一二矩、实际占据式及 core-root 事件

### 5.1 旧有限恒等式的应用

QTM5–7 在固定原 \(Q_k\) 下给有限场 covariance identity。其 current 证明保留 factorial 计数：固定总重边图的可区分副本着色后，二项重数恢复每色 current 的阶乘；依赖总图选取的 root-to-ghost path 颜色翻转恰配对被减的 source 扇区。未连接 ghost 的完整根分量给两个外域 partition。正场证明随后用有限实解析性延拓；不赋予负 ghost 耦合概率。

原根向量是 \(v_i=\sqrt{q_i}G_L(k,i)\)，没有额外 \(\sqrt{q_k}\)。取零场及一次加权 Laplacian 得
\[
E_{Q_k}S_C=\frac{v^{\mathsf T}f}{F_k},\qquad
E_{Q_k}\!\left[S_C^2+\|B_C\|_{\rm HS}^2\right]
=\frac{2v^{\mathsf T}Af}{F_k}.
\]
为核准第二式的系数，令 \(H=R_C^2\)、\(d\) 为完整与补域的加权均值差。零场有 \(H=1,d=0\)，\(\Delta H=-2S_C\)，\(\Delta(S_C-\|d\|^2)=-2\|B_C\|_{\rm HS}^2\)，一阶项为零。原 score 恒等式左侧一次迹为 \(-2F_kE(S_C^2+\|B_C\|^2)\)，右侧为 \(-4v^{\mathsf T}Af\)。两边原 \(F_k\) 不随场求导，给上述等式。

适配直接给
\[
(Af)_i=\sqrt{q_i}\sum_jG_L(i,j)q_jF_j\le f_i,
\quad v^{\mathsf T}f
=\sum_iq_iG_L(k,i)F_i\le F_k .
\]
所以一矩至多一，完整二矩组合至多二。所用是旧 QTM23/RP7 及其原根先行恒等式；QTM 的新三阶定理、高阶 Ursell 单调性或任何正指数矩都不是这里的前提。

### 5.2 同一原 \(Q_k\) 的占据概率

对 \(\operatorname{Cov}_h(X,\sigma_k)=F_kE_{Q_k}R_C(h)^2\) 在单个物理场 \(h_i\) 做两次微分。零场删除差对角为 \(1_{\{i\in C\}}\)，故右侧是 \(-2F_kQ_k(i\in C)\)；重复自旋恒等式 \(\sigma_i^2=1\) 给左侧
\[
\kappa_4(X,\sigma_k,\sigma_i,\sigma_i)
=-2F_iG_L(k,i).
\]
于是 OLC10 完全准确，也覆盖 \(i=k\)。这只是同一有限物理场的导数，不是将实际观察率换成全一。

### 5.3 固定尺度以后选充分大盒

固定 \(R\)，零延拓的 \(G_L\) 和 \(F_{R,L}\) 逐项单调增加。OLC6 一矩的分子趋于 \(\sum_iq_R(i)G(k-i)F_R(i)\)，每项由可和的 \(w_R(i)\) 支配；分母趋于 \(F_R(k)>0\)。比值不必随 \(L\) 单调，本稿只使用其极限及最终下界。

由 cosh 下界，\(q_RF_R\ge w_R^2=w_{R/\sqrt2}\)。因而对 \(|k|_\infty\le R\)，
\[
\frac{[G(q_RF_R)](k)}{F_R(k)}
\ge \frac{F_{R/\sqrt2}(k)}{F_R(k)}
\ge 2^{-3/2}e^{-|k|_2^2/R^2}
\ge a_0=2^{-3/2}e^{-3}.
\]
每固定 \(R\) 的 core 只有有限个根，故同一充分大 \(L\) 可使全部根同时满足 \(ES_C\ge a=a_0/2\)、\(F_{R,L}(k)\ge c_F\lambda_R\)，其中 \(c_F=e^{-3/2}/2\)。

令 \(p=a^2/8\)。精确估计
\[
ES_C\le a/2+\sqrt{ES_C^2\,Q_k(S_C\ge a/2)}
\le a/2+\sqrt{2Q_k(S_C\ge a/2)}
\]
给 \(Q_k(S_C\ge a/2)\ge p\)。没有把阈值 \(a/2\) 错当成 \(ES_C/2\) 再替换分母。

占据式、\(F_{R,L}(i)\le\lambda_R\) 及 core 的 \(F_k\) 下界进一步给
\[
E_{Q_k}|C|\le c_F^{-1}\sum_{i\in V_L}G(k-i)
\le C_1L^2.
\]
最后一步使用 \(|i-k|_\infty\le2L\)、半径 \(r\) 壳的 \(O((r+1)^2)\) 个点及原 \(C/(1+r)\) 上界，含 onsite 项。除以 \(|V_L|/2=(2L+1)^3/2\) 得 OLC12。

再要求 \(C_2/L\le p/2\)，则同一原 \(Q_k\) 下
\[
{\cal A}_{R,L}=\{S_C\ge a/2,\ |C|\le|V_L|/2\},
\quad Q_k({\cal A}_{R,L})\ge p/2.
\]
每个原率不超过 \(1/\lambda_R\)，故事件上 \(|C|\ge\lambda_RS_C\ge a\lambda_R/2\)。这里没有先构造无限 current 分量，再要求其有限；所有事件都是确定的有限实验内事件。

## 6. 触碰自由边界仍成立的几何与 cut-relative entropy

令 \(n=2L+1\)、\(m=|C|\)。方向 \(j\) 的非空 fiber 数为 \(|P_j|\)，完全占满的 fiber 数为 \(F_j\le m/n\)。每个非空非满 fiber 沿其有限长路径至少有一条盒内 crossing edge；三个方向的边不重复。因此
\[
|\delta_{V_L}C|\ge\sum_j(|P_j|-F_j)
\ge3m^{2/3}-3m/n .
\]
所需投影不等式可独立用三张 \(0/1\) 投影矩阵证明：\(1_C(x,y,z)\) 不超过三张投影指标的乘积，三重和用一次 Frobenius 内积及 \(\|BC\|_{\rm HS}\le\|B\|_{\rm HS}\|C\|_{\rm HS}\) 控制。这给 \(m^2\le|P_1||P_2||P_3|\)，再用算术几何平均。对于 \(0<m\le n^3/2\)，\(m/n\le2^{-1/3}m^{2/3}\)，故常数正是 \(3(1-2^{-1/3})\)；\(m=0\) 平凡。

这个证明只计算真实存在于盒内的边，不把外部缺失边算进边界，也不要求 \(C\) 与自由边界保持距离。OLC13 中的半盒条件就是使上述扣除后仍留下正系数的条件。

现令 \(\nu_C=\mu_C\otimes\mu_{V_L\setminus C}\)，只移除 crossing couplings，保留全部顶点及内部耦合。设 \(V_C=J_c\sum_{e\in\delta C}\sigma_e\)。正确的 partition 方向是
\[
\mu_{V_L}=\frac{e^{V_C}\nu_C}{\Xi_C(1)},\qquad
\frac{d\nu_C}{d\mu_{V_L}}=\Xi_C(1)e^{-V_C}.
\]
两块独立且各自零场，故每条 crossing edge 的 \(\nu_C\) 期望为零，\(E_{\nu_C}V_C=0\)。因此
\[
I_C=D(\nu_C\Vert\mu_{V_L})=\log\Xi_C(1).
\]
这是显示方向的 cut-relative entropy，未换成原 prior 的 mutual information。翻转整个 \(C\) 保持 \(\nu_C\) 并反转 \(V_C\)，所以 \(\Xi_C\) 偶且至少一。

每条 crossing factor 展开为 \(\cosh J_c(1+\tanh J_c\,\sigma_e)\)。固定一个所选边集后，重复端点按 parity 消去，留下的零场自旋乘积期望由正的高温展开非负；常数边集项为一。故
\[
\Xi_C(1)\ge(\cosh J_c)^{|\delta C|}.
\]
结合原事件上的 \(|C|\ge a\lambda_R/2\)，得到
\[
I_C\ge b_0\lambda_R^{2/3},\qquad
b_0=3(1-2^{-1/3})\log(\cosh J_c)(a/2)^{2/3}>0 .
\]
这个正数使用原固定临界耦合；没有改变温度、增大微观耦合或使用未知指数。

## 7. 完整 \(T_0\)、一次 Gram 倾斜及选择盒的限序

对 HS Hilbert 空间的 Jensen 只给上界：
\[
T_0=4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2
\le4\sum_kf_k^2E_{Q_k}\|B_C\|_{\rm HS}^2
\le8\sum_kf_k^2\le C_3\lambda_RR^3 .
\]
最后使用 \(f_k^2=q_R(k)F_{R,L}(k)^2\le\lambda_Rw_R(k)\) 和完整 Gaussian 和。这里没有将 \(T_0\) 重新定义为平均平方。

每个 core root 的原权满足
\[
f_k^2q_R(k)^2=q_R(k)^3F_{R,L}(k)^2
\ge e^{-9/2}c_F^2\,\lambda_R^{-1}.
\]
core 有至少 \(cR^3\) 个根；倾斜前每个 \(Q_k\otimes Q_k\) 的双事件概率至少 \((p/2)^2\)。恢复完整原式后，
\[
\Pi_0\{|k|_\infty\le R,\ C,D\in{\cal A}_{R,L}\}
\ge\frac4{T_0}\sum_{|k|_\infty\le R}
 f_k^2q_R(k)^2(p/2)^2
\ge c_4\lambda_R^{-2}.
\]
两次源率、根权以及分母的幂均核对正确。这个概率可以趋零；没有将 \(Q_k\) 概率下界直接迁移成 \(\Pi_0\) 的统一正概率。

对每个固定 \(\theta>0\)，双事件上的两份 entropy 下界给
\[
E_{\Pi_0}e^{\theta(I_C+I_D)}
\ge c_4\lambda_R^{-2}
 e^{2\theta b_0\lambda_R^{2/3}}\longrightarrow\infty.
\]
只需 \(\lambda_R\to\infty\)，因为正的 \(\lambda_R^{2/3}\) 指数超过 \(2\log\lambda_R\)。不需要任何关于 \(\lambda_R\) 相对 \(R\) 的定量增长。

每固定整数 \(R\)，core 协方差和一矩下界最终同时成立，尾条件在充分大盒成立，§8 的二次源和条件也最终成立。因此递归取满足全部条件且 \(L_R\ge\max(R,L_{R-1}+1)\) 的最小整数是合法的确定性选择。比值的一矩条件虽未证明单调，但其正极限足以给“最终成立”。没有宣称这个选择具有有效计算率，也没有宣称任意预定 \(L_R\asymp R\) 都已满足条件。

限序是：先固定原无限态 \(G\) 和每个 \(R\) 的 \(\lambda_R\)，再在该固定尺度用确定性二点和的自由盒极限选择有限 \(L_R\)，最后令整数 \(R\to\infty\)。整个论证无需 \(\Pi_{0;R,L}\) 的任何随机弱极限或与 Gaussian 观察的交换极限。

## 8. 实际谱下界与两个固定正时间费用

固定 \(R\) 的有限双源和单调趋于 \({\cal V}_R\ge\lambda_RW_{2,R}\)；总项受可和的 \(w_R(x)w_R(y)\) 支配。故可在同一个最后盒选择中要求其至少为 \(\lambda_RW_{2,R}/2\)。

对实际 \(A_{R,L}\) 用 \(v=\sqrt{w_R}\) 的 Rayleigh quotient，
\[
\rho_{R,L}\ge
\frac{\sum_{x,y\in V_L}w_R(x)G_L(x,y)w_R(y)}
 {\lambda_R\sum_{x\in V_L}w_R(x)}
\ge\frac{W_{2,R}}{2W_R}\ge\rho_*>0.
\]
分母中的有限源和至多完整 \(W_R\)，方向正确。Gaussian 和的均匀比较给固定 \(\rho_*\)，上界仍为一。因此时间系数不能依靠这个实际谱范数趋零而消失。

CPH 主稿 120–170 中的显式定义与 OLC 一致：
\[
u_\rho(t)=3(1-e^{-\rho t}),\qquad
K_C(t)=[\Xi_C(1)^{u_\rho(t)}
          \Xi_C(u_\rho(t))]^{2/(1+u_\rho(t))}.
\]
本票采用函数定义，不采用 CPH 的 hypercontractivity 或 actual sufficiency 证明作为 OLC 前提。

\(\Xi_C(u)\ge1\)，而 \(u_\rho(t)\) 对 \(\rho\) 单调、\(2u/(1+u)\) 对 \(u\ge0\) 单调。故对于每固定 \(t>0\)，
\[
K_C(t)K_D(t)\ge
\exp\!\left\{\frac{2u_{\rho_*}(t)}
 {1+u_{\rho_*}(t)}(I_C+I_D)\right\}.
\]
系数严格为正且与 \(R,L_R\) 无关。应用上一节已证的每固定正参数发散，得到 OLC23。该未放松函数在全部有限 \(t>0\) 有定义；OLC 不需把 CPH 定理的有效时间域扩展到这里。

对于 \(0<t\le\log(3/2)\)，实际 \(\rho\le1\) 保证 \(\rho t\le\log(3/2)\)，恰在 CPH 所列 convexity 放松区间。其系数
\[
\kappa_\rho(t)=\frac{4u_\rho(t)}{1+u_\rho(t)}
\ge\kappa_{\rho_*}(t)>0
\]
也给 relaxed fee 的发散。\(t=0\) 时两种费用均为一，未被纳入发散结论；如果 \(t=t_R\to0\)，本稿没有支付统一结论。障碍确实已存在于 convexity 放松之前。

## 9. 真正结果、原题和未支付事项

这是一条**原 \(J_c\)、原无限 \(\lambda_R\) rate、有限全正 free-box 实验**的费用障碍；不是仅用另一类图或改变原率的校准。具体新增组合是 core-root 占据质量下界、排除几乎填满盒的分量、相对盒边界、以及原一次 Gram 概率的完整支付。旧占据式、一二矩和 classical projection 几何保持既有归属。有限来源查重不构成全仓或全球优先权证明。

整数 \(R\) 的一条确定性序列足以排除这两个费用在全部相关有限 approximants 上的一致上界。它不说明每个预先指定的盒增长规则都失败，也没有构造一个无限 \(\Pi_0\) 期望并证明其发散。原问题仍要求全部实尺度；这里的整数序列用于否定一个更强的统一有限费用准则，不用于缩小原问题的目标。

特别是，函数上界 \(N_{C,D}\le K_CK_D\) 即使经 CPH 独立证明，上方函数的发散也不推出下方 actual 核发散。本票没有建立 actual \(\mathcal L(t)\) 的反例，没有推出 mass-curl、moving fourth tensor 或非 Gaussian 第四幅度的反例，也不宣称原正幅度路线因此不可能。CPH 的正向定理仍归它自己的审查与实际接收链。

原题的固定 \(c>0\) 和固定纯幂 \(\Delta\in(1/2,1)\)、全部正实网格且无子序列替代、全部实 Schwartz 混合矩、唯一非 Gaussian 的 \(\mathcal S'\) 场、规定二点归一化、OS/cluster、光滑分离核及完整有限像 Möbius/SCT 协变均保持 OPEN。当前正 Gaussian 探针及有限盒源没有替代全部 Schwartz 要求。

## 10. 本审者的实际来源读取及精确绑定

本表列作者绑定的 18 件直接来源；“本次”专指 OLC 完整审查。本人仅把实际显示并阅读的范围列为语义阅读。所有行均经过五项身份核对，身份读取不扩大数学阅读。

| 来源路径 | Bytes / LF / CR | SHA256 | Git blob | 本审者实际读深与作用 |
| --- | ---: | --- | --- | --- |
| original-gaussian-off-diagonal-fee-audit.md | 23,621 / 270 / 0 | c80a7edbc71ff23f2fadeacf72546227b8bfadd87963360db1c8fbc8203634bc | 9a55d0a7f9c0c13547586f58da9035cadf48fa1a | 本次部分全文范围 1–145；只用原态、Gaussian/cosh/Fourier；未称本次全读 270 LF。 |
| original-gaussian-off-diagonal-fee-audit-author-freeze.json | 8,722 / 151 / 0 | 866a103cd054c34e4ee38fa831bda6dd07eb636699de58bbc7629af64ef3688c | a23178c05742dab26d849562ca336f664aba64c7 | 本次身份核验；未新增全文阅读；不继承作者的 151-LF 读深。 |
| original-gaussian-off-diagonal-fee-audit-review.md | 18,407 / 177 / 0 | 8debfc68c04e827913914558e3c99cfc1bf3795e57eb176fb36a22094e0e035e | 4729c3c9df2ae06a2673d77f4935daa593fe76dd | 本次全文 1–177；核旧完整审查与原态/归一化边界；0 旧稿新增票。 |
| original-gaussian-off-diagonal-fee-audit-acceptance.md | 8,282 / 69 / 0 | c5ae84f3d66c4ea47534fdd97abd1e6569a289157c1c244222558958c8dd0b28 | e9017accf774b227bef2f589468a009902aa93f4 | 本次全文 1–69；确认具名实际作者接收及其有限范围。 |
| weighted-current-third-moment.md | 29,924 / 446 / 0 | 37cdc5f14a86a0e1ad866f43e321bb73a9e2dc68534e111660db81b21c93052c | d2c2d13b9574f837e7350e869320bfdd1e511b44 | 本次部分 1–165、335–395，共 226 个不同 LF；只用完整有限接口及旧一二矩。 |
| weighted-current-third-moment-author-freeze.json | 9,120 / 166 / 0 | 45e4117ed706ed1a5b7eab777db59929481b5cb31d8a55626ff9c0abcf2800de | 7c097fdb17801b8f475dbbe68586c9654bc9f690 | 本次身份核验；未新增 166-LF 全文阅读。 |
| weighted-current-third-moment-review.md | 18,723 / 240 / 0 | 0fbc12e303b1ac567ef94f9cf36a4e5c40fa6360bcaabd99c4b47dde4e253db3 | d250e1d21f5105cfa13088205fc750c2783a40de | 本次全文 1–240，初次截断已补读；只确认旧链及所需低阶恒等式，0 新票。 |
| weighted-current-third-moment-acceptance.md | 9,883 / 84 / 0 | 8c2e3f4750837e65a84919e0e502462bf4071e2f50bf70eac4fe88acadedeee3 | 4ed7b59f5d5b1e4e9725e43ba892fb92c4e6be71 | 本次独立完整返回 1–84；实际接收内容已读，不继承其祖先阅读。 |
| peer_alb_upstream/root-pair-posterior-budget.md | 15,923 / 266 / 0 | 58a07c1d99e17b5ab0afa396c79b827fa08987cefa3ac94c9b82f77ca62c5bcf | 016dbf0d0bddadbda6910aa0f24852657732f497 | 此前 source-navigation 实际全读 1–205、206–266；本次身份核验，复用原有限合同。 |
| peer_two_terminal_reference/review-root-pair-posterior-budget.md | 18,961 / 217 / 0 | a63c11701a0c4354c7388bb1624d78883837b2adc1a903385cc0aef39e83128d | d8ba732cb9a75395b695a3120ae7a3bfea6b6e9e | 此前 SCF 审查已实际全读 217 LF；本次身份核验，未新增全文或旧稿审票。 |
| off-diagonal-gram-mass-payment.md | 33,458 / 470 / 0 | 010fbe8794ed4482507d10467ee5faf95a454bd8a61b2f6954ecf5236b098172 | 83b12715ebba64c18abbe823cb5ba09babc3a01c | 既有完整独审时全文 470 LF；本次身份核验，原 once-g/full-T0/actual 接口已在本票重建。 |
| off-diagonal-gram-mass-payment-author-freeze.json | 13,422 / 273 / 0 | 200e99248aee3b004aa482081dd78f9842e0eedd05964a8e6af690f49553eeb1 | 755854128820bfee433f90d61c475c7f7e138bcd | 既有 OGM 独审时全文 273 LF；本次身份核验。 |
| off-diagonal-gram-mass-payment-review.md | 43,249 / 494 / 0 | 13491a264687177bf5b298c9ab5ace681e8db7d13b2ceda53697c86ade48805d | c93ac695535a7690f18f32748facfd0d11d1b71f | 本人旧完整审票作者及最终全文自读者；本次只核身份，0 额外 OGM 票。 |
| off-diagonal-gram-mass-payment-acceptance.md | 12,656 / 126 / 0 | f4403b9e648a136ce2a065f7a082b9033df8d539dd74d51b3dc017f7b72aa67c | a9c1c6e22255ab6a4a83eaf793974d04d9c771c1 | 本次只核身份；不登记本次或未核实的旧全文接收阅读。 |
| cut-prior-hypercontractive-gram-transfer.md | 25,817 / 284 / 0 | 84cb6ac682a00daaacb08e546bf4737768e98fb9aa572a5efa6a3ad5c0e5f99e | ad0aabb1c5ceb48dc202ee14e9c67a9ff342c37d | 本次部分 120–170，共 51 LF；只采用 CPH11–16 中显式 fee/density 定义，未采用正向 theorem。 |
| cut-prior-hypercontractive-gram-transfer-author-freeze.json | 18,780 / 333 / 0 | 256328fa3d9da7c6f0025727a263892a9325c37fffded744d44137c143527e60 | 7b8d44d895a779a4ef19e266d67acb45e2b1c50e | 本次仅身份；不读取或借用另行审查 verdict。 |
| fixed-cut-prior-and-score-source-navigation.md | 11,197 / 91 / 0 | d07193b30e8007c56797d8fc7c115f3709f739393ab42dbeac78536fdd6b52ee | 9d98866c8c22403d9baba804216df94b0cd35a97 | 本人旧作者及当时完整 91-LF 自读者；本次只核身份；旧源导航不属于 OLC 新推导。 |
| olc-primary-source-scope.md | 2,673 / 17 / 0 | 37746976b8f6d52cdeaefa2048053b989e1f0c199fdb4f68ddf1a1e51b48caf2 | cf7f901e363cf54f8b35dca834cd3682c058dd5a | 本次全文 1–17；作者读深记录，另有本审者独立 primary 窄范围阅读。 |

QTM 旧审票首次与其他全文合并返回时中间出现截断，不能算一次完整阅读。实际完成的范围是先读到 1–107，再补读 109–240，另将 100–110 完整回读以覆盖被截断的第 108 行；合并后 1–240 无缺口。QTM 作者接收随后另以 1–84 完整返回读完。SFA 旧审票 1–177 及接收 1–69 的返回均完整。这里确认两条旧实际接收的内容，不给旧稿或 OLC 增加票数。

SFA 本次只重新读主稿 1–145；QTM 只重新读主稿 1–165 和 335–395，分别为 145 LF 和 226 个不同 LF。没有以旧审票全文代替这两篇主稿未读部分，也没有因为读过旧 review 就声称重新独审全部祖先。所需 Gaussian、有限 covariance identity 和旧一二矩在这些范围及本票内已核对。更强的 SFA susceptibility/bubble 结论和 QTM 新三阶矩没有进入 OLC 证明。

RP 的 266-LF 全文阅读发生在此前 bounded source-navigation 任务，RP 的 217-LF 旧完整审票阅读发生在此前 SCF 审查；这里保留实际旧读深，不登记为 OLC 新全文。OGM 的旧完整非作者审查是本人既有角色，本次四件只重新核身份；不新增 OGM acceptance 的全文阅读。source-navigation 本身是本人的旧作者文件，本次只核身份，里面被读过的 GL/AC/MC/KH 等原文不会自动变成 OLC 前提。

### 10.1 外部原态输入的窄范围

本人独立重新打开 [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)，实际读取返回的有限 free 模型、Ising 特化、free 无限态、临界参数与 susceptibility 定义，以及 (1.6)、(1.7) 的相关说明；关键返回范围为 40–69。所用仅是规定原 free 状态、三维 pointwise infrared 上界及定性 susceptibility 发散。显示的临界下界已足以通过壳求和给后一性质，不使用估计临界指数。

没有新完整审查该论文的 reflected-current 证明、reflection-positivity/MMS 原始文献或 phi-four 附录，也没有使用其更强 bubble 或指数结论。olc-primary-source-scope.md 的 hash 只绑定 17-LF 本地作者读深记录；它不是整篇外部论文的 hash。本审者的直接阅读与作者的具名阅读分列，不相互继承。

### 10.2 三件保护对象与未开材料

作者冻结的三件行政 guards 是原 OLC checkpoint、CIG 主稿及 CIG author freeze。这三件在 OLC 中仅按原 bytes/LF/CR/SHA256/Git blob 核验保存；没有打开其正文以提供本稿证明，也没有打开、hash 或计入任何 CIG 未交付审票草稿。对 CIG 主稿的更早有限阅读若存在仍属那个旧任务，本次不扩展。

CPH author freeze 仅核身份；CPH main 只读 120–170 定义及紧邻说明。CPH 完整或形成中的 review 未打开，未采用其 verdict 或正向 theorem。没有读取 AGENTS2，没有修改已读 AGENTS.md、任何其他 unit、shared 文件、repo snapshot、远端 ref 或论坛对象。

## 11. 方法、最终处置及下一实际动作

本审查使用有限精确恒等式、Gaussian/Fourier 比较、重复钉点微分、相对盒几何、非负 partition 展开和原概率代数完成数学核查。没有运行数学模拟、current/spin 枚举、数值积分、经验指数拟合、CAS 或作者 checker。Python 只经 uv 用于文本范围、行政身份和新审票写入；这些动作不是数学证明。

最终审票写毕后，本人将分段完整回读全部文字和公式，再核上述 22 绑定件及作者 freeze 未变，随后交付本票的 bytes、LF、CR、SHA256 和 Git blob。正式交付之后保持原字节。作者须亲自读取最终全文并另写 actual acceptance，尤其确认 §1.2 角色时间解释、完整原率/一次 Gram 归一化、每固定正时间以及 actual/infinite-law/原题边界。

**最终数学处置：单次完整非作者、非盲 OLC 审查，PASS OLC1–23 与全部未编号证明；0 必改数学问题、0 blocker、0 候选修补。** 本票新增一张 OLC 完整票，给旧来源新增零票；作者接收和 parent 后继采用是独立的真实动作，不由本票预先宣布完成。
