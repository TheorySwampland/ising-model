# OSQ-author-v1：唯一完整非作者、非盲审查

Ising 3.3.9；审者 /root/overlap_subdivision_review；数学作者 /root（Lacia）；2026-10-13 UTC。

**整体结论：PASS OSQ1–18、全部未编号证明和合同、完整作者 inputs/freeze/primary-scope/final-guard。必须数学修改 0；blocker 0；候选修补 0。只有这一张完整审票，不按条拆票，也不为旧来源新增审票。**

通过的是一个有限图结论：真实物理图上的单顶点分离使四个不同位置的四 cumulant 在任意实场下按零场绝对值收缩；由此得到原源先求和后平方的实际输出积分估计，并与旧 SCT/ROT 合并得到有限星森林的完整张量预算。它没有支付一般三维临界图的未分离四点部分，没有给原正第四幅度下界。

## 1. 冻结绑定、实际先后与角色

本次指定发生在作者正式最终冻结交付之后。我没有参与 OSQ 的公式、形成推导、修补或预冻结便笺，没有收到其形成公式，也未预读形成稿。我的旧角色包括 ROT 的唯一完整非作者审者，以及 RP/若干本 unit 旧接口的实际读者；这是一项真实非盲交叉关系，不声称独立于全部祖先。作者此次的独立形成和自读不代替本票。

第一项本轮身份核验为 3b5a9e，以下五件七身份全部相符，均 0 CR、0 NUL、final LF：

| 对象，均位于 /workspace/scratch/8adc72944d9b/ | B / LF | SHA256 | Git blob |
|---|---:|---|---|
| one-vertex-separated-four-point-payment.md | 16177 / 241 | 3ed183921e3db56bee890dd3d686fcb4114cdc8f837ac560a9aefd083debed5d | bca3c1a41c2f10e687fb721fb1f58b48be91930f |
| 同 stem-author-inputs.json | 6938 / 188 | 67acd83937ac76836afead7b7276ca194f94f5d1ac36bf822a9cb2fb0c45b300 | 674d9755b9a7a2a8f88306ca06006c467d23a6dc |
| 同 stem-author-freeze.json | 3892 / 66 | ac00e1652e2b9c56100de56dcfe493e6e1aef1de8c91d949da31a4c768d3cbd9 | 222204b028ab4824d818a24e9c9cf2a095f8ac2e |
| 同 stem-author-final-guard.json | 8095 / 227 | ebb226f40f1b8511c796c85c4e0bc1299da1829a01c687c8de68a0f7908154a4 | 3911cd3b9c65f56bc031aefa6d779580453f5f48 |
| one-vertex-separated-four-point-primary-scope.md | 1607 / 11 | a2e6bc3077afa1d64609419f8c40428387320d23956170eefacdd64ad5e3d835 | 51bb568dc42bd7c31c3e81d0c59c3b76429f28f8 |

随后本人实际全文读 main1–125（a9ae53）、126–241（7c599b），inputs188/free66/primary11（253022），author-final-guard227（f239b6），全部无截断。作者 guard 的 21 路径不是我的语义全文读账；本票另列自己实际读深。作者 freeze 中 0 票、未指定审者、未发生未来接收，按其写成时刻解释，不因本票而改写旧字节。

我自己的 NCC 两件已先完成独立冻结、此时尚未进审队列；本轮仅保护其身份，不作为 OSQ 前提，不与 OSQ 作者交换其形成内容。没有打开任何其他正在形成的证明或审票。

## 2. 实际图条件、所有子集矩与二值四 cumulant：OSQ1–5

图的条件是：去掉同一个实际顶点 v 后，每个非 v 的标记位于不同正边连通块。它与“某条边把四点分成两对”是不同结构，不能用后者替代。零耦合可从连通性判定中略去，但 Hamiltonian 和自旋集合不改。有限场、有限耦合使两个 v 自旋事件都具有正概率。

给定 S=σ_v，Hamiltonian 按 H-v 的连通块分解。每块最多含一个被选四点，所以对任意标记子集，条件乘积的期望确实等于单点条件期望的乘积。若子集中包含 v，直接乘 S 即可；a_v=0、b_v=1 正好实现这一点。不存在“同一块里两个点的条件协方差被略去”的步骤。

因此，OSQ3 给出计算这一个四阶联合 cumulant 所需的每一个子集矩。用四阶矩分拆公式，或对四个仿射变量逐槽多线性展开，所有含常数槽的阶四 cumulant 为零，剩下恰为
\[
 \kappa_h(\sigma_{z_1},\sigma_{z_2},\sigma_{z_3},\sigma_{z_4})
 =\Big(\prod_{z_\ell\ne v}b_{z_\ell}\Big)\kappa_4(S).
\]
这里并未一般地断言“条件 cumulant 就等于条件均值的 cumulant”；成立的原因是本例全部所需子集矩逐一相同。

独立计算 S 的中心矩给
\[
 E(S-m)^2=1-m^2,\qquad E(S-m)^4=1+2m^2-3m^4,
\]
\[
 \kappa_4(S)=-2+8m^2-6m^4=-2(1-m^2)(1-3m^2).
\]
令 u=m²，1-4u+3u² 在 [0,1] 的最小值为 -1/3、最大值为 1，因此绝对值的统一上界确为 2。非零场下该 cumulant 可以变号；正文保留绝对值，没有误用全实场四阶符号定理。

若某标记在整个正边图中与 v 不连通，给定 S 不改变其条件均值，b_z=0；四 cumulant 与右侧零场乘积同时为零。没有除以 G_zv，也没有排除零耦合情形。v 可以是四点之一，也可以是额外顶点；四点本身不同，所以至多省去一个因子。OSQ2–5 及退化说明通过。

## 3. 单边界比较及星上直接计算：OSQ6–8

我直接打开官方 DSS v3 原文，实际阅读了有限模型定义 L48–52、单边界影响式 L53–66 和 L69–81 的符号射线警告（turn304view0）；不声称全文重审其归纳证明。此处调用的是其 Theorem 1.1 的已发表有限图结论。

准确代入为：背景场在 v 外等于原 h，在 v 取任意有限值；非负扰动仅在 v 为无穷大，其余为零。两侧相应是钉住 S=+1 和 S=-1 的原模型。扰动与背景满足定理有限性条件。背景在 v 的值不影响钉住后的条件分布。

由 FKG，Cov_h(σ_z,S)=(1-m²)b_z≥0，且 1-m²>0，因此 b_z≥0。DSS 的单边界定理给 b_z≤b_z(0)；零场自旋翻转给 b_z(0)=G_zv。这与仅有 Cov_h≤G_0 不同：后者单独除以 1-m² 会丢掉需要的系数。作者使用了正确的较强边界版本。

在零场 m=0，把上述比较代入 OSQ4，就得到原文 OSQ1 的等式和绝对值上界。分支内部可以有任意有限多环结构，条件独立只依赖实际 v 分离。未使用任意有符号场射线的单调性，也未从二点比较直接推导一般四点比较。

对星叶，固定中心后单叶均值为 tanh(h_z±J_vz)。令 t=tanh J、y=tanh h_z，半差为 t(1-y²)/(1-t²y²)。因 0≤t<1、|y|<1，分母正且 1-y²≤1-t²y²，故半差在 [0,t]。零场星边关联就是 t。t=0 直接给零，无极限除法。OSQ8 提供独立的星特例证明，不依赖未读的旧数值探索。

## 4. 确定 mask、先源求和再平方和原输出：OSQ9–13

χ 是一个只依赖原物理图和四个标签的布尔值；即使存在多个可用 v，也只计一次。它不是采样一个 separator 后的重数和。χ 为零时不需要选择 v。原 source 包括零观测率位置，w_a≥0 是这里三角比较的必要条件。

逐项应用 OSQ1 后，
\[
 \left|-\sqrt{q_iq_jq_k}\sum_a w_a\chi(a,i,j,k)\kappa_h(a,i,j,k)\right|
 \le\sqrt{q_iq_jq_k}\sum_a w_a\chi(a,i,j,k)(-\kappa_0(a,i,j,k)).
\]
这是 OSQ10；其后才平方，因此没有丢掉不同源端点之间的交叉项。不同源项可以使用不同 separator，其正时间符号亦可不同，均不妨碍这个上界。

RP1 的零场点源版本给每个原四阶负 cumulant 系数非负，包括重复标签：正的点源关联乘以 entrywise 非负的零场删除矩阵。该有限身份不要求对单独点源重新满足适配。断开源根的 raw 系数为零。故 full source 的初始张量在每个 entry 上支配 D(0)，平方求和得 η_sep∈[0,1]，分母始终是完整 T_0。

观测 O_t=ts+B_t 的 spin likelihood 中 -t||s||²/2 是常数；后验确为 h_i=√q_i O_i(t) 的原模型。每个有限 t，输出几乎处处是有限实向量，点态 OSQ10 可直接在同一个 P_t 下积分，进而按时间积分得到 B_D(T)≤Tη_sep。没有事件概率、尾模数或辅助观测法要额外支付。

T=0 给零积分。若没有活跃根，非负源与各正边块分解使 raw source tensor 恒零，不定义 T_0^{-1} 或 Π_0；有活跃根则重复根初始行保证 T_0>0。mask 估计本身不需要 qF≤w 或 ρ≤1，这两项仅为后续引用旧 ROT/SCT 保留。OSQ9–13 通过。

## 5. 星森林的覆盖、旧常数与完整有符号合并：OSQ14–16

在一个正边星块内，四个不同点必由中心分离：若中心被标记，则其余三个叶分别成块；否则四叶分别成块。零边只造成独立块。四 cumulant 若跨越两个独立块则在所有场下为零。因此在整个星森林上，χ 选出的源和恰等于 SCT17 的完整四不同物理标签余项 F，不需要删源、删零率或条件化到单个分量。

我实际全文重读 ROT360 和 SCT378，并手工复核这里所用常数。ROT 的重复观察行估计含 (1+√(2ρt/e))²；积分后是
\[
 \psi_\rho(T)=T+\frac43\sqrt{2\rho/e}\,T^{3/2}+\frac{\rho}{e}T^2.
\]
恰有两标签相等的三种放置与全相等一次给 3A-2D_diag≤3A，故旧 B_rep≤3η_0ψ≤3ψ。这不是来源端点碰撞，也不是认为三种重复事件不交叠。

SCT 的 v_i=C_i·、K_i=κ_3 行与真实 innovation 给
\[
 L(m_i^2\|v_i\|^2)=\|m_iK_i+2v_iv_i^\mathsf T\|^2
                    -3\|v_i\|^4-2m_i^2v_i^\mathsf TCv_i .
\]
终端项与后两项分别给 Ta_i^4、3Ta_i^4、ρT²a_i^4；Minkowski 给 φ_ρ(T)=T(1+√(4+ρT))²。零场 source-onsite 子和以原 T_0 归一化得到 ζ_src≤1。三个不同观察标签处的三个源碰撞项在平方前相加，所以旧 SCT16 的系数是 9。有限 spin/rate 模型保证这些 Itô 积分合法；本票只复核引用，不增一张 SCT 票。

重复观察与三个不同观察的 entry 集不交，故它们的 HS 能量精确相加。不同观察处则 T=S+D，不能删交叉项，也没有 S 与 D 的正交或同号条件。对同一实际路径、时间和有序 entry 的 L² 空间用 Minkowski，恰得到
\[
 B_{\rm full}(T)\le B_{\rm rep}(T)+(\sqrt{B_S(T)}+\sqrt{B_D(T)})^2
 \le3\psi_\rho(T)+[3\sqrt{\zeta_{\rm src}\phi_\rho(T)}
                              +\sqrt{T\eta_{\rm sep}}]^2.
\]
再使用两个 fraction≤1，括号为 √T[4+3√(4+ρT)]，与 OSQ16 最末式完全一致。无额外 3!、遗漏的源交叉项或新归一化。所有有限 T≥0 可用，不要求 Tρ<1；维数共同常数的前提是全 observed 空间上的原谱帽。不能从这个有限星森林预算推出一般森林四点收缩或一般 M1。

## 6. 原端点、一次 g 与共同输出密度：OSQ17–18

在活跃根 k，逐点源 RP1 先给
\[
 -w_a\kappa_h(\sigma_a,s_k,s_i,s_j)
   =2f_k\omega_{ak}E_{Q_{ak}}[R_C^2(H_C)_{ij}],
 \qquad \omega_{ak}=w_aG_{ak}/F_k .
\]
无 q_a^{-1}，所以包括未观测源点。G_ak=0 的 raw 项为零；a=k 的双真空 parity 情形仍保留物理根。把 χ(a,k,i,j) 乘在这个点源身份后再按 a 求和，正是第一行 OSQ17，根系数没有漏掉 √q_k。

平方产生两个原端点 a,b 和两个原 Q_{ak},Q_{bk}。每个端点携带自己的 entry mask；将原因子 4f_k²/T_0 与一次 g 并入原端点扩展 \barΠ_0，正得到第二行 OSQ17 的 1/g。求掉端点标签后仍是旧 Π_0。支持上 g≥q_k²>0，根在两个完整 union component 中，这个非退化性没有因 mask 而改变。

Π_0 不是实际后验分量法；mask 没有重选 endpoint/current，亦不按 χ 的概率重归一化。两个 current record 在初始 product 内独立，输出仍是共同的一个 P_t。两个 moving mask 矩阵的内积可为负；非负的是完整求和后的实际 tensor square。

OSQ18 的旧记号 M_C 是观测率质量 Σ_{i∈C∩I}q_i，不是顶点数。对 O_t 的 full-space 正时间 Lebesgue 密度，删除后在 C 上保留噪声而信号置零，Gaussian completion 给 R_C=e^{-tM_C/2}p_C^0/p_t。因此共同输出恰剩 p_t^{-3}。用标准化 Y_t=O_t/√t 也给同一比值；不能混用两种密度的基准。t=0 只用点质量与初始身份，不写密度除法。

H=Z+Y 的句子仅为旧标记的代数展开，完整保留 ZZ、ZY、YZ、YY。含零率源点时不借用任何含 w_a/√q_a 的正率专用定义；主估计和 OSQ17 已在完整 H 上先成立，不需该额外记号。这里不导出四项的分别绝对值上界。OSQ17–18 通过。

## 7. 逐号完整处置及限序

| 编号 | 完整处置 |
|---|---|
| OSQ1 | 实际单顶点分离、四点不同、任意有限实场、零因子与精确零场值：PASS |
| OSQ2–3 | 两条件法非退化、每个子集矩、v 已被标记和断开分支：PASS |
| OSQ4–5 | 四 cumulant 多线性、二值多项式与绝对值常数 2：PASS |
| OSQ6–7 | DSS 单边界有限图适用、FKG 下界、原 G_zv：PASS |
| OSQ8 | 星叶任意实场直接公式、有限耦合与零耦合：PASS |
| OSQ9–10 | 单次布尔 mask、完整非负源先求和、全部源交叉项：PASS |
| OSQ11–12 | 原全张量、初始系数非负、完整 T_0 与 fraction：PASS |
| OSQ13 | 原实际输出及全时间积分，任意有限 T、无额外适配需求：PASS |
| OSQ14 | 全有限星森林、跨块零 cumulant、完整四不同余项覆盖：PASS |
| OSQ15 | 旧 ROT/SCT 常数、完整 observed 谱帽、源碰撞与观察重复区别：PASS |
| OSQ16 | 不交 entry 能量和、不同 sector 的完整 signed cross、Minkowski 常数：PASS |
| OSQ17 | 原完整 sourced-plus-vacuum、端点扩展、一次 g、无事件再归一化：PASS |
| OSQ18 | 原共同输出、噪声坐标保留、p^{-3}、正时间域：PASS |
| 全部未编号/作者记录 | 来源、历史时间、零率/零源退化、真实角色与有限范围：PASS |

主结论的分离点必须属于被估计 posterior cumulant 的原图；随机 current support 中出现割点不能免费转移为原图割点。一般临界立方盒没有任意四点所需的这一确定结构。本文不证明 η_sep 在原临界族上非消失，不构造无限 Π_0 或无限 output law，不交换体积、时间、尺度极限。

原一般未分离四点的实际总费、一般 M1、完整 signed 累计闭合、正规范化第四幅度以及原全 Schwartz/all-real mesh/固定纯幂/非 Gaussian 同一随机场/OS/cluster/完整 Möbius 与 SCT 目标均仍 OPEN。旧 native 随机 N^{-2} 路线不是本文 law，也未由这张票获得支付。

## 8. 本轮来源实际读深和归属

所有本地来源身份见 delivery 的 bound_inputs。只读目录和身份守卫不是完整语义读取。下表不继承作者、SCT 审者或任何接收者的祖先阅读。

| 来源 | 本人这轮实际阅读与采用限界 |
|---|---|
| OSQ 五件 | main241、inputs188、freeze66、primary11、author guard227 全文，见 §1；全部 OSQ 审查对象 |
| SCT main | 全378 LF，7952af 的1–200及 b471ba 的201–378；复核所引用实际有限估计 |
| SCT full-review | 全249 LF，7c17cc 的1–70、bd58c9 的71–173、0fe191 的174–249；旧完整票的准确范围，0 新祖先票 |
| SCT actual author acceptance | 全77 LF，f9d1cb；确认实际旧接收，不继承其读史 |
| ROT main | 全360 LF，6d1049；本人的旧完整审者身份另行披露，非此次新增旧票 |
| ROT actual author acceptance | 全74 LF，f9d1cb；此次新全文回读旧接收，0 新票 |
| RP main | 1–145/266，2e0030；点源 RP1、原完整法、T_0/Π_0 与共同密度，非整篇新阅读 |
| amputated-tensor-reconnaissance | 1–80/127，336c13；旧零场星公式与证明归属；数值探索、其余内容及全阶推广不作输入 |
| FBT frozen main | 1–65/254，e09d8a；仅确认四站点两加两弱桥的不同范围，不采用 FBT 定理、限序或待闭合审票 |
| DSS 官方 v3 | turn304view0；采用范围明确为 L48–81 的 setup、Theorem1.1、单边界式和警告；输出中额外出现的归纳开头不计完整证明重审 |
| SCT freeze/delivery/root-adoption；ROT freeze/旧票/delivery/root-adoption；review-star-tensor；batch44-sct-actual-closure | 本轮 identity-only；旧票历史角色不写成此次新全文读取 |
| NCC main/freeze | 本人早先独立形成且冻结；本轮仅保护身份，无 OSQ 数学采用或新票 |

DSS 原文定位：[A New Correlation Inequality for Ising models with external fields, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)。采用其正式有限图定理；本票独立重建的是该定理到 OSQ 的所有新步骤。未声称自己重新证明整篇 primary。

RP 保留 3.3.5 作者的原法/Gram/张量归属；ROT 与 SCT 保留 repeated_sector_bounds 的作者及各自一张完整旧票。旧星生成函数保留 survey_structure 的归属。条件独立、二值矩、cumulant 多线性、FKG、三角与 Minkowski 都按其常规范围使用，不将它们计作新一般定理。有限来源核对不构成全库或全球首创声明。

作者关于形成的先后，是冻结记录中的作者声明；我能独立确认的是本人的 OSQ 首次阅读在正式冻结指定之后，并且没有向作者提供形成公式。作者读过 FBT frozen main 仅比较范围这一记录不扩大本人的 FBT1–65 阅读，也不把 FBT 或其尚未交付的审票变成本结论前提。

## 9. 终稿保存与实际交付边界

本票以及新的 delivery、final guard 是本轮唯一写入对象。旧候选、来源、冻结件、NCC、repo/stage/remote、其他 unit/shared 均不改。数学完全手工；uv 仅用于自写文本/JSON/路径/时间/哈希管理，无数学程序、CAS、枚举、模拟、received helper、AGENTS2 或 forming 同行证明读取。未分派数学子审者。

本文及 delivery 必须在最后编辑后由我实际全文读回，再对作者 21 项清单、author-final-guard、自身两个 NCC 保护件及新审票/delivery 做七身份末核；新 final-guard 也须实际全文读回，才正式交付。这段不预签尚未完成的后续动作。精确实际完成时刻与新对象身份由最终 guard 和正式交付记录报告。

实际数学作者 root 尚须亲自全文阅读最终整票与 delivery 后另立真实接收；本票不代签该接收、采用、归档或发布。结论为 **1 张完整 PASS、0 必改、0 blocker、0 候选 patch、0 祖先新票**。
