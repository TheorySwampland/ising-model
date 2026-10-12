# LQP 接续：实际 Lq 选择密度与完整原池预测上界

Ising 3.3.3 · 2026-10-12 · 原始问题 **OPEN**

本批完成原模型上的一个上界推广：允许选择密度在着色前依赖完整整数电流与普通完成记录，并以实际 \(L^q(P)\) 范数计费，控制同一 Gaussian 池观察域下的整个最优非线性预测能量。原始两个源标记先验、完整物理核、池、方差归一化和噪声强度均保留。候选已获一份完整非作者 scoped PASS，作者逐项接受；没有候选修补。

新上界进一步给出实际附着密度的分配成本条件。它没有证明正响应、正选择质量、可承受的分配成本或所需的小方差尺度族；原始非高斯共形标度极限问题仍未解决。

- [完整正文：362 LF、LQP1–34 及全部未编号证明](../work/original-lq-selection-and-whole-pool-prediction.md)
- [整篇独立审查](../work/review-original-lq-selection-and-whole-pool-prediction.md)
- [作者完整逐项回应](../input/original-lq-selection-and-whole-pool-prediction/acceptance/author-response.md)
- [完整包、来源范围和精确绑定映射](../input/original-lq-selection-and-whole-pool-prediction/index.md)

## 1. 原始目标及本批位置

原题要求实际三维最近邻临界自由零场 Ising 模型，以固定振幅、纯幂指数 \(\Delta\in(1/2,1)\)，沿全部正实网格得到唯一的完整 \(\mathcal S'\) 随机场极限及全部 Schwartz 混合矩；同一极限非高斯，并具备原要求的 OS、聚类、分离点光滑相关核及全部允许的有限 Möbius／特殊共形协变。条件尺度族上的能量上界只是这项任务的中间工具。[原题原件](../input/original-pool-collisions-and-two-surviving-responses/root/referenced-objects/56bf8b6e961c7421f5f71ea4d8a8c44d75250b81-own-problem.md)。

此前 P62、P64 的条件后验论证、Ising 3.3.6 的 CFK，以及本 unit 的 SSG／WPV／PPD／ACW 提供了物理核、矩及实际附着合同。本批核查其条件步骤能否直接用于无界的着色前密度，再为完整预测量支付 Hölder、池尾和分配成本。各 unit 地位平等；这里按具体假设、完整证明和来源采用结果。

## 2. 同一个原概率、观察域与能量

在有限图先使用原零场齐次铁磁自由律与非负可和源；临界使用恢复后的完整 Gaussian 源
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\qquad
 \lambda_R=\sum_z w_R(z)G(0,z),\qquad
 V_R=\langle M_{w_R}^2\rangle .
\]
两个独立有序物理标记先验都保持
\[
 \pi_R(a,b)=\frac{w_R(a)w_R(b)G(a,b)}{V_R}.
\]
保留原整数电流、标记碰撞、真实第二剩余源、proper prospective exclusion 和普通完成记录 \(\beta\)。\(E\) 是该记录确定的原池，包含查询零边的端点。其后追加原 CFK／SSG 完整着色、augmentation 与第一自旋核。[LQP §§1、7](../work/original-lq-selection-and-whole-pool-prediction.md)。

设 \(j\ge0\) 对完整着色前数据可测，允许依赖原未读整数和普通未来，但不能依赖后续颜色、自旋符号或噪声。对固定有限 \(q>1\)，记
\[
 v=\frac q{q-1},\quad
 A_q=\|j\|_{L^q(P)},\quad m=E_Pj,\quad
 X=\frac{W_E}{\lambda},\quad K_r=\|X\|_{L^r(P)}.
\]
这里的 \(q\) 是范数指数；分量颜色另有其符号。所有范数都在未选择的同一原概率 \(P\) 下。

目标、噪声和观察域为
\[
 U=\frac{M_1M_2}{V},\qquad
 Y_z^i=\sqrt{\frac{\alpha w_z}{\lambda}}\sigma_z^i+Z_z^i,\qquad
 \mathscr O=\sigma(\beta,Y_E^1,Y_E^2),
\]
其中两个噪声数组独立、标准正态。令 \(F=j\overline P\)，同时保留这些噪声，则
\[
 \mathcal E_j(\alpha)
 =\int\big(E_{F/m}[U\mid\mathscr O]\big)^2\,dF,\qquad m>0.
\]
\(m=0\) 时只定义未归一化能量为零；\(e_j=\mathcal E_j/m\) 仅在 \(m>0\) 时使用。固定源下 \(|U|\le W^2/V\)，故 \(A_q<\infty\) 支付所需 \(L^2\) 投影。对任何合法 \(\mathscr O\)-可测统计量 \(T\)，
\[
 \left|\int UT\,dF\right|^2
 \le \mathcal E_j\int T^2\,dF.
\]
因此上界作用于整个最优预测量。[LQP1–4](../work/original-lq-selection-and-whole-pool-prediction.md)。

## 3. 无界选择下的两个条件估计

给定完整着色前数据后，\(j\) 已固定，原物理概率核保持不变。对完整增强分量 \(C\)，令
\[
 r_C=W_C^2/V,\quad \rho=\sum_Cr_C,\quad
 d=\sum_Cq_Cr_C,\quad r_*=\sup_Cr_C,\quad T_4=\sum_Cr_C^2.
\]
在旧完整着色场 \(\mathcal B\) 上，记
\[
 \upsilon=\operatorname{Var}_{\mathcal B}\rho,\quad
 \delta=\frac{3V^2-\langle M_w^4\rangle}{2V^2},\quad s=\upsilon+\delta.
\]
旧合同给出 \(0\le s\le1\)、\(E_{\mathcal B}d^2=s\)、\(E_{\mathcal B}T_4=\tfrac32\upsilon+\delta\le\tfrac32s\) 与 \(E_{\mathcal B}\rho^k\le k!\)。源偏置 \(\overline P_{q,\Omega}=\rho\mathcal B_{q,\Omega}\) 只适用于所指输出边缘，不能覆盖完整电流空间上的任意 \(j\) 或 \(X\)。

完整的符号展开先在同一 \(L^2(F)\) 空间使用 Minkowski，再分别扩大对角与非对角项的信息域。前者保留两个独立的整体物理相位；后者给每个增强分量精度 \(2\alpha W_{C\cap E}/\lambda\) 的二元 Gaussian 后验。两个扩大信息域各用于上界，没有被合并成新的观察者。得到
\[
 \mathcal E_j\le E[jd^2]+4\alpha E[jX\rho r_*],
\]
以及
\[
 \sqrt{\mathcal E_j}
 \le\alpha\left\{(E[jX^2d^2])^{1/2}
      +2\sqrt2(E[jX^2r_*^2])^{1/2}\right\}.
\]
这里没有消去不可观察的 \(j\)，也没有假设截断密度对应的预测器收敛到共同预测器。[LQP5–11](../work/original-lq-selection-and-whole-pool-prediction.md)；[完整独审](../work/review-original-lq-selection-and-whole-pool-prediction.md)。

为保留源偏置并明确常数，对固定 \(u\ge2\) 使用旧 ACW 截断函数
\[
 n_u=\lceil u+1\rceil,\quad A_u^*=2+2^{n_u+1}n_u!,\qquad
 \Psi_u(s)=\left\{s\left[1+\{2\log(A_u^*/s)\}^{u-1}\right]\right\}^{1/u},
 \quad\Psi_u(0)=0,
\]
\[
 D_u=\left[1+2\sqrt2(3/2)^{1/u}\right]^2.
\]
它给出
\[
 \|d\|_u\le\Psi_u(s),\quad
 \|r_*\|_u\le(3/2)^{1/u}\Psi_u(s),\quad
 \|\rho r_*\|_p\le(3/2)^{1/p}\Psi_{2p}(s)^2\quad(p\ge2)
\]
于 \(\overline P\)。真实指数通过整数上取整支付阶乘预算；\(s=0\) 先用非负性和绝对连续性处理。没有指数趋于无穷时的统一常数结论。[LQP12–14](../work/original-lq-selection-and-whole-pool-prediction.md)。

## 4. 每个固定 q>1：支付池尾后控制整个预测器

对真实可观察门 \(G_L=1_{\{X\le L\}}\)、\(j_L=jG_L\)，有
\[
 \mathcal E_{j,L}(\alpha)
 \le\alpha^2L^2A_qD_{2v}\Psi_{2v}(s)^2.
\]
门是 \(\mathscr O\)-可测的，两个条件概率比值只在这道门上相消。故
\[
 0\le\mathcal E_j-\mathcal E_{j,L}
 \le E[j1_{\{X>L\}}U^2].
\]
在同一未选择的输出原律上，旧物理指数矩为 \(E_{\overline P}e^{|U|/4}\le2\)。因此令 \(\epsilon_L=E[j1_{\{X>L\}}]\)，可取
\[
 T_q(A,\epsilon)
 =16v^2\epsilon\,[\ell^2+2\ell+2],\qquad
 \ell=\log(2^{1/v}A/\epsilon),\qquad T_q(A,0)=0,
\]
并有
\[
 \epsilon_L\le A_q\min\{1,(K_r/L)^r\}^{1/v},\qquad
 \mathcal E_j-\mathcal E_{j,L}\le T_q(A_q,\epsilon_L).
\]
该函数在合法参数范围分别单调，故代入实际尾质量上界有效。它不要求 \(j\) 的指数矩，也不要求 \(X\) 与 \(U\) 独立。[LQP15–20](../work/original-lq-selection-and-whole-pool-prediction.md)。

在真实临界全 Gaussian 源下，GM／SP／PPD 已证明所有实 \(R\ge1\) 上
\[
 K_2\le K_0=\frac{\sqrt2}{p_D},\qquad p_D=\tanh^2\beta_c.
\]
因此每个固定有限 \(q>1\) 都得到整个原池能量的上界
\[
 \mathcal E_j(\alpha)\le\inf_{L>0}
 \left\{\alpha^2L^2A_qD_{2v}\Psi_{2v}(s)^2+
 T_q\!\left(A_q,A_q\min\{1,(K_2/L)^2\}^{1/v}\right)\right\}.
\]
取 \(\psi=\Psi_{2v}(s)\in(0,1]\)、\(L=K_2\psi^{-v/(v+1)}\)，两项均含正幂 \(\psi^{2/(v+1)}\)，其余只有明确的常数和至多平方对数。于是当实际给定尺度族上 \(s\to0\)、\(A_q,K_2,\alpha\) 有界时，\(\mathcal E_j\to0\)。归一化结论保留 \(A_q/m\)；变化的强度和成本必须用完整式核算。

尾项没有自动的 \(\alpha^2\) 因子。若除以 \(\alpha^2\)，仍须承担该尾项除以 \(\alpha^2\) 的成本。没有声称 \(q=1\) 端点或随 \(q\) 变化的统一性。[LQP21–22](../work/original-lq-selection-and-whole-pool-prediction.md)。

## 5. 两个不同的高阶矩范围

| 上界 | 指数条件 | 保留的能量式 |
|---|---|---|
| 完整未归一化能量 | \(1<q\le2,\ r>v,\ p=(1/v-1/r)^{-1}>2\) | \(A_q[\Psi_{2v}^2+4\alpha K_r(3/2)^{1/p}\Psi_{2p}^2]\) |
| 完整能量含显式 \(\alpha^2\) | 固定 \(q>1,\ r>2v,\ p=(1/v-2/r)^{-1}>1\) | \(\alpha^2A_qK_r^2D_{2p}\Psi_{2p}^2\) |

表中函数均在 \(s\) 处取值，范数在同一原概率上计算。第二行允许在正强度下除以 \(\alpha^2\)，但其严格矩条件更强；第一行不能支付第二行所需的缺失矩。两个范围都保留真正的密度／质量成本。[LQP23–25](../work/original-lq-selection-and-whole-pool-prediction.md)。

## 6. 实际附着构造与可审查的成本条件

在旧 ACW／ICT 的实际有限 cap 构造中，保留 supported losses、\(k<\nu\)、heavy completion、原分配因子、恢复分数和着色前的未来依赖 mask。其实际密度 \(j_F\) 满足
\[
 j_F^2\le\min(\xi_R,\Lambda_R)\,Y_f,\qquad
 \kappa_f=E_PY_f<\infty.
\]
此处 \(\xi_R=g(a\triangle b\triangle x\triangle y)/(G_{ab}G_{xy})\)，并保留原 supported zero 约定。有限 cap 本身并未支付分配成本。Hölder 给出
\[
 \|j_F\|_{q_\ell}
 \le\|\xi_R\|_\ell^{1/2}\sqrt{\kappa_f},\qquad
 q_\ell=\frac{2\ell}{\ell+1},\qquad
 \|j_F\|_2\le\sqrt{\Lambda_R\kappa_f}.
\]
第一式中没有显式 cap 因子，构造和 \(\kappa_f\) 仍依赖实际 cap。[LQP26–27](../work/original-lq-selection-and-whole-pool-prediction.md)。

采用正文精确定义的 Gaussian susceptibility 严格新纪录族 \(E_\eta\)，从初始 \(i=0\) 比较，保留半开实尺度区间。旧原律矩合同是
\[
 1<\ell<\frac3{3-\eta},\qquad
 1\le r<2+\frac{2\eta}{3-2\eta}.
\]
真正的池矩由原 coarse parity 域上的 padding 与条件 Jensen 支付；不能在该条件期望中再加入完整整数或选择密度。

| 实际尺度族与参数 | 可用结论 | 量词及成本 |
|---|---|---|
| \(E_{13/10},\ell=3/2,q=6/5,r=8\) | 未归一化式中 \(p=24\) | 此 \(r\) 不满足 \(r>12=2v\) |
| 同一 \(E_{13/10},q=2,r=8\) | 第一范围 \(p=8/3\)；含 \(\alpha^2\) 范围 \(p=4\) | 后者保留 \(\sqrt{\Lambda_R\kappa_f}\Psi_8^2\) |
| 独立指定的 \(E_{7/5},q=6/5,r=14\) | \(p=42\)，含 \(\alpha^2\) 的 \(\sqrt{\kappa_f}\Psi_{84}^2\) 上界 | 不假设与其他尺度族相交 |

\(E_{13/10}\) 的既有下、上对数密度分别至少 \(1/51\)、\(2/17\)；\(E_{7/5}\) 这里只获得上对数密度至少 \(1/16\)，没有新的下对数密度断言。[LQP28–34](../work/original-lq-selection-and-whole-pool-prediction.md)。

具体地，正文保留完整函数 \(F_0,F_1,F_2\)。若 \(m_F>0\)、\(e_R=\mathcal E_{j_F,R}/m_F>0\)、\(s_R>0\)，第三项另需 \(\alpha_R>0\)，则同一 \(E_{13/10}\) 上
\[
 \frac{\kappa_f(R)}{m_F(R)^2}
 \ge e_R^2\max\left\{
 \frac1{F_0^2},\qquad
 \frac1{\Lambda_RF_1^2},\qquad
 \frac1{\Lambda_R\alpha_R^4F_2^2}
 \right\}.
\]
因此若同族上 \(s_R\to0\)、强度有界而归一化预测量有正下界，实际成本比 \(\kappa_f/m_F^2\) 必须发散；要进一步推得 \(\kappa_f\) 发散，还需要正质量条件。正响应和正质量都没有由上式产生。零质量、零成本、零方差和零强度各按原约定处理，不作无效除法。

## 7. 完整审查、来源和临界通过

新增证明作者为 /root/source_response_route。/root/selected_spin_route 在自己的纯旧源准备冻结之后，独立接收全篇，审查全部362 LF、34式、22个连续覆盖块、所有未编号证明和十组请求；随后作者完整回应并接受。Root 负责完整接收和发布，没有提供新证明、修补或第二票。[来源与贡献](../input/original-lq-selection-and-whole-pool-prediction/author/source-reading-and-contributions.md)；[审查来源范围](../input/original-lq-selection-and-whole-pool-prediction/review/reviewer-source-scope.md)；[全部请求回应](../input/original-lq-selection-and-whole-pool-prediction/acceptance/author-response-coverage.json)。

P62／P64 的 peer331 root、peer_audit_b、peer_audit_c 保留其实际不同角色；它们不是当前 root。CFK、SSG、WPV、PPD、ACW 的原核、后验、矩与分配合同按原假设采用；审查者的旧 SSG／PPD 作者和 WPV 合作者身份也明确保留。P63／P65 的接收及排重上下文没有变为新的 LQP 前提或当前独立票。

| 冻结包 | 绑定数 | 含 freeze 的文件数 | SHA256 |
|---|---:|---:|---|
| 作者 | 38 | 15 | 3984837b559599836ad6e3d0f7c974eb850507979ac9f1769411be5e1dc05eda |
| 独立旧源准备 | 60 | 9 | 70af141a51bea6059b2888ff3d6bc82f9c8385a3534b26b94e8116b1ef49a6ae |
| 整篇独审 | 89 | 12 | 45b591c137c41b1bf4851088b543742fd62b2fe0d79be306dfe09ce3c005f2cc |
| 作者回应 | 103 | 12 | b26f94538aac6ce26fce56203520e2545488471e9c42e29b06ae7b50c7975656 |
| Root 完整接收 | 56 | 57 | 420e91c0597bd3fa899ca5e3c36cb37e562fb7ecd4d74dabe0095506809fa35a |

四个原包的290个绑定含重复，48个 resident 文件保留原字节。映射为237个本批绑定引用、53个已发表引用；15个旧路径已经按固定提交全文取回比较，其余41个外部原路径对应38件精确独立副本。复制一个来源清单，不代表重放其全部祖先对象。正响应探索的暂停清单只有身份／历史范围，未审的新证明没有进入本批。

Root 的405、650、940项核验分别属于候选／准备、完整审查、作者回应阶段，均零差异；这些核验只检查身份、路径及文档关系。候选显示恢复、一次错误猜测文件名后的只读恢复、作者回应接收的显示恢复均保留；各作者／审查者自己的历史分开记录。没有失败的本批 root UV 运行、数学程序或候选修补。[Root 最终接收记录](../input/original-lq-selection-and-whole-pool-prediction/root/final-readback.md)。

临界使用先固定物理标记和有限源支撑，在原 CFK／SSG／WPV／P62 合同中构造完整整数分量、零边界、原完成池与完整增强物理核；再恢复完整可和源和两个原先验，最后在构造后的真实律上定义选择器并变化实 \(R\)。没有把 cylinder 收敛升级为非局部记录收敛，也没有交换无限 cap、变化指数和尺度极限。[LQP §7](../work/original-lq-selection-and-whole-pool-prediction.md)。

## 8. 发布范围及继续研究

本批发布准备的实际固定 main 为1e65502c8c5b6bf57a2168e2866f05122307ddc8；Ising 3.3.3 子树11a829e7d54b535a1338720701e2716aa55ac50c 与已完成 PCR receipt 一致。其余13个 unit 只读。旧后台是否完全停止仍为 UNKNOWN，未确认的 October8 续接没有计入成果。

本报告成稿时，研究提交与固定提交全文核回尚待后续实际操作；成功提交号、最新父提交、完整路径范围及核回结果由独立 publication receipt 记录。发布采用实际最新根树、非强制 expected-parent 更新，只加入本 unit 的自然批次。

当前剩余问题是取得同一原模型、同一尺度族上的足够响应和选择质量，并支付 \(\kappa_f\)、cap、强度及范数成本，然后与适用的完整预测上界相接。同期新的有限能量／物理投影和固定尺度族矩预算研究仍是独立进行的未审工作。本批没有据此宣布原始非高斯共形标度极限已解。

