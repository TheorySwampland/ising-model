# OCP／SPL 纯旧来源准备：实际全文接收与角色边界

作者与实际读者：/root/p70_source_recovery，Ising 3.3.3。本文仅为未来可能的整篇审查准备旧合同，不是新稿审查、预审、数学研究或作者接受。形成于 2026-10-13；14 件固定来源的第二路径完整正文比较完成后，实际时钟为 03:13:04 UTC。

## 1. 本次授权、独立性与保存状态

本次仅接收已经闭合的 OCP 与 SPL，必要的 OSF 只保留既有本人原定义读域。root 未向我交付待审新稿的正文、公式、形成记录或证明步骤；我未打开或搜索 root 的新候选／live 目录，也未向其提供新数学、补证明或预审意见。本纯准备不预选未来 verdict。收到完整不可变候选后，仍须另作全部正文、来源、形成和执行审查；本文不能代替那次审查。

此前角色如实保留：我是 CQA 和 DQT 的实际作者，曾为 WMJ、APQ、OCM、SPL 作整篇非作者审查，也做过 OCP／OWC／PE 等来源 intake。早先 restoration／CQA 检查点接触已有账，不是当前新稿贡献。SPL 的实际作者是 /root/blc_adoption_recovery；本人是其原完整 reviewer，不声称主题盲。源作者身份本身不使我成为未来候选作者；未来是否有实际新证明贡献须按真实形成记录判断。DQT 整审已由 reviewer 交付身份与摘要，但环境中断后我尚未全文接收原审包，故 DQT 的实际作者接受继续待办，不能据摘要补成完成。

本地执行环境已被 root 核为 offline；本任务从开启起本地命令、本地写入、远端写入、数学程序、received helper 执行／导入／source／改编均为 0。GitHub plugin 全部 GET 成功，没有权限或状态不同步证据，未作预防性缓存清理。旧后台是否完全停止仍 UNKNOWN。没有读取 AGENTS2。

当前完整 GET 结果、正文及逐件比较保存在本 actor 的 V8 store 中；这不是本地保存、持久冻结或远端提交。没有制造本地 SHA256、Git blob 或文件字节核验结果。下列 blob 是 GitHub 固定路径响应实际给出的对象身份，并由独立 blob GET 全文比较支持。root 可将本文原文以 GitHub 原生 create_blob 保存；取得固定 blob 后，我将另行全文回读并与本次保存的原文比较，之后才确认该远端载体。

## 2. 固定远端范围与当前完整亲读

仓库均为 TheorySwampland/ising-model。O 前缀与固定 ref：

- O = research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/
- ref = bb79581dda8211fc456e6a0e07ce45c12f681a09

S 前缀与固定 ref：

- S = research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/all-real-static-pair-and-first-power-costs/
- ref = a320a01100542d6a113b5bcb152591cedaa14f7b

下表每件均在本任务 fresh 固定路径 GET 后，直接显示并完整阅读 LF1 至最后一行；不是从 root 或源 reviewer 的阅读继承。随后独立 fetch_blob 返回的整个字符串，与该固定路径返回的整个字符串直接比较相同。所有 14 件均为 CR0、末尾 LF，合计 1356 LF。没有仅按标题／选段接收数学主文。

| 范围内实际路径 | 全 LF | 实际 GitHub blob |
| --- | ---: | --- |
| O work/batch39-boundary-load/checkpoint-02-same-color-boundary-load.md | 192 | 9ca76e2232f1c135177c2d672908a1c279157425 |
| O msg/batch39-boundary-load/independent-review.md | 180 | ae157de99c3db004f94adfa98c7a0480909110a2 |
| O work/batch39-boundary-load/author-review-acceptance.md | 57 | ea2cfe99c3d292ec607e5f83835c82066f25ebbf |
| O work/batch39-boundary-load/source-reading-ledger.md | 52 | 228c870cb5149659c3bd41123c4ea4a6cbf9c653 |
| O msg/batch39-boundary-load/source-reading-ledger.md | 62 | b93deb5174cd5cf8b195d21c63785393074d64ef |
| S spl-author/all-real-static-pair-bounds-and-logarithmic-first-power-costs.md | 348 | 75f82c49e6631a16ab084631f202283ceb12099d |
| S spl-review/complete-independent-review.md | 141 | 0e39ae905d8d9ae85ccf3af530a5c46745797fb8 |
| S spl-author-acceptance/actual-author-response.md | 62 | 9f0b7de75851e87fea6f8ccdbb16cde31b1f77db |
| S spl-author/source-reading-and-contracts.md | 53 | 2fd1e630db458ff89db5403dbaa6825909e570dc |
| S spl-review/sources-reading-and-contributions.md | 112 | 8a37e5d4f6cc6822f2e016166b72dd813e5f5b69 |
| S spl-author-acceptance/reading-and-source-scope.md | 53 | 833a214499de987f22d6c237a0adf622afdfd3fa |
| S spl-author/opening-and-formation.md | 22 | af3c96a684d425c40b63a159ee6f952e67775950 |
| S spl-review/opening-and-contact-record.md | 13 | 3aa0c4f68cbe14039d1ef739650d247e7088170b |
| S spl-author-acceptance/opening-and-role.md | 9 | dfef85306bf871f8517529d9bd3825101e1db853 |

执行口径：14 次固定路径正文 GET、14 次相应 blob 正文 GET、4 次 S 内有界目录导航 GET，共 32 次 GitHub 只读调用；14 次完整字符串比较全部相同。4 个目录只取必要名称／路径／size／sha／类型作定位，不称为全库读取。LF／CR／末尾 LF 由已取得字符串直接计数，不是本地文件检查或数学运行。工具发现与一次 UTC 时钟不计入 GitHub GET。

OCP 三件数学／审查／接受的原文绑定分别为 SHA256 1d63725fd440d06554f1ec7774158b938366fc9c401dec92560ecf095ece53de、f45fb653ab65172f51e5368d030430020f9cbbd093859d4373fdd13b32f7f390、e385fa1d7f734f99c4f25bfd96e2b4a95066fd83f1525c4933f92bd9008ea861。SPL 三件对应原文绑定分别为 58ccec5efb35ef2a1be5f03d179263b670ea8b76fc9d9d8100e9000e9f7b8668、131e842cc63b5f115bb5cc52a1276da81f282f01e26abe61fbbe181d040b89e5、6d955dc91e7ccb3cf6bfb3565cabb6d006a48dfec3463e0da89e3d0fd102c715。这些 SHA 是既有完整原件／审查／接受声明的绑定，与当前实际 blob 相符；本次没有重新计算 SHA256。当前结论建立在实际固定对象正文上，未声称另一次 741 路径或 80 对象祖先复查。

## 3. OCP 的原实验、已付合同与不能扩大之处

OCP 固定原 critical、free、zero-field、nearest-neighbor Z3 Ising。两个独立 ordered prior 均为 pi(u,v)=w_u w_v G_c(u,v)/V；原 currents 源是 (a triangle b, empty)，完整整数、正偶数、四标记碰撞和 ordinary future 均保留。完整有限 raw 根 K 及 record 包含四标记、K、两个内部整数阵列及整个 cut 的两个零阵列。实际普通池 E 包含 queried-zero endpoints，X=W_E/lambda；X 不是 W_K/lambda。上一轮 intake 已记录 batch report 的 W_K 写法与真正主文／整审／接受不同，当前仍以三个完整证明载体的 W_E 为准，不修改旧报告。

在一个受支持的完整 record 固定后，H=G minus K 的实际外部是两个独立 vacuum，加原 raw-component 公平 q、原增广硬币和增广分量第一符号；其 spin marginal 是原 interaction 下 mu_H 的双副本。这个固定 complete-root 合同不能替换 live prefix 的实际残余源，也不能把 q given Omega 当成独立公平色。孔图上的 F_H(u)=sum_z in H w_z G_H(u,z) 满足 0<=F_H(u)<=lambda，只用自由自旋相关删除与原 homogeneous Gaussian ceiling，不声明孔图平移不变或 current-domain 单调性。

OCP8 的精确身份为：两倍的 actual same-color distinct-component contact 期望，等于 F_H(u)F_H(v) 减去 E_BH[b f_uv]；其中 f_uv=q_Cu 1{Cu=Cv}、b=sum_C q_C W_C^2 是 signed。OCP9 的非负余项来自固定原 currents 与 coins 后，对独立 raw q 的 odd increasing signed-connectivity functions 应用 product association，再平均。它不是逐点非负、不是 given Omega 的 color association，也不是 late mask 的 covariance 符号。u=v 的 contact 为零，余项恰 F_H(u)^2。

所有实际 cut edges 均保留；同一个外部端点可重复。Bpartial=sum_e F_H(u_e)，a=Bpartial/lambda，Delta=Bpartial^2-sum_e F_H(u_e)^2。每个 distinct touching-component pair 被 edge-pair sum 计 n_C n_C' 次。OWC 的 deterministic hole spread score Psi=V^(-1) E_BH(S^2-2Q)_+ 满足 0<=Psi<=Delta/V<=lambda^2 a^2/V。OSF 原 unordered root coalescence M 的饱和概率 a_C=1-(1-eta)^n_C，eta=1-exp(-2 beta_c)；公平根色提供一半，实际 cut coins 给相应乘积。由此 E[M|record]<=eta^2 Delta/8，C_R(g)=(2/V)EbarP[g X M]<=eta^2 lambda^2/(4V) E_P[g X a^2]。无限右矩允许为无穷，不暗增可积性。

尺度结果的 j 是 RPF 的真正 j^chi 或 j^min，保留其 corridor/image、cap/guard、late horizon、retained mask 与允许的 parity mask，且 0<=j<=B 是统一固定 B。更一般 bounded record-measurable g 可用于条件上界，但不会扩张 J>=p^2 R 的合法密度类。原 unselected pool 仅使用 E_P X<=1/p，p=tanh^2 beta_c，不把 jX 加权积分改成概率或 j-mass。

在已经给定的固定 corridor/image collapse family 上，kappa^2=lambda^2/V<=C_amp delta。若 delta_R L_R^2→0，原 E[jX Psi 1{a<=L}] 与实际 coalescence 的同低负载部分消失。OCP17 的正尾 liminf 结论分别以各自整个 score 有正 floor 为前提；它没有付那一 floor，也没有把 Psi 与 coalescence 两个充分标准变成等价。原 root route 的 OCP18 另应用 OSF 已付误差 B sqrt(376)/p (kappa^2+2 kappa)。root contribution 小不能反向推出 full-pool J 小。

OCP19–20 的 edge subset 必须在 complete record 给定后、exterior 暴露前选定；沿同一 exterior、根色和原 coins 只保留这个 subset。当其个数 m_R 满足 delta_R m_R^2→0，相应 coalescence 部分消失。不能把 exterior 后选最大质量的选择套入此界。先固定 finite root／actual hole law，随后 countable color association 与固定 R summable Gaussian passage，再 complete-record 与两个完整 prior disintegration，最后尺度极限；没有 growing-hole uniformity。

来源角色：新 OCP author 是 /root/noncollision_response_review，完整 reviewer 是 /root/same_color_load_review；root direction/source routing/author-side constant check 是 0 票。实际 author acceptance 时间为 2026-10-13T01:01:39.467657+00:00，接收整篇 OCP5–20／未编号／12 请求，0 修补。其一份原整审已闭合，本文不加第二票。原主文 pending header 保留原形成时间，不回填。

## 4. SPL 的原归一化、全实范围与真正损失

SPL 在同一个原 critical free Z3、每个 real R>=1、完整 Gaussian 上工作。记 F=G_c*w、lambda=F(0)、V=sum_a w_a F_a；pi(a,b)=w_a w_b G_ab/V。原 likelihood xi=g(a triangle b triangle x triangle y)/(G_ab G_xy)，1<=xi、E xi<=3；xi P 保持实际 finite-measure 质量。两 prior、所有 physical-label 碰撞、源对称差、sourced first current、初始 second vacuum、ordinary completion、queried-zero pool 与完整原 physical kernel 不变。

实际 target-blind H 才有 E[xi H]=E[r_ab H]，r_ab=Phi_ab/(V G_ab)、Phi_ab=<sigma_a sigma_b M_w^2>。d_ab=F_a F_b/(V G_ab)、mu(a)=w_a F_a/V，且 max(1,d)<=r<=1+2d、pi d=mu tensor mu、E_pi d=1、E_pi d^2=L。真正的 L=V^(-3) sum_ab w_a w_b F_a^2 F_b^2/G_ab，保留原 1/G_ab；不能先把第二 prior 积成一，也不能再消一次第一源分母。X、rho 及确定阈值是所用 target-blind 对象；任意 j 的推广只靠 0<=j<=xi 的支配，不对 j 本身强作 target collapse。

SPL1 的已审全实 bound 为 1<=L_R<=C{lambda_R^2/R^3+lambda_R^(3/2)/R^2}<=C lambda_R^(3/2)/R^2<=CR。它结合原 homogeneous Gaussian 的谱正性／Poisson dilation、V>=c_G W lambda、原 critical Duminil-Copin–Panis v2 Theorem1.3 的两点下界与原 MMS／infrared 合同，再作完整 Gaussian pair sum。辅助半径仅比较确定性求和，不改变实验源。该非统一上界不证明 L 真发散，也没有变成 uniform endpoint。

实际全场 rho=V^(-1)sum_C W_C^2 不假设 parity-measurable。GRM 的原 ordinary pool cosh bound 与 CMU 的真正 field marginal (Pbar)_(q,Omega)=rho B、E_B rho^k<=k!，在同一个原 joint law 用 Cauchy 给 Y=sqrt(pX)+rho 的固定指数尾。没有 X 与 rho 独立性，也没有把 rho 因子穿过 padding 条件期望。

分析 probability d nu=d_ab dPbar 仅为积分比较，E d=1；它不替代原物理实验。T_R=4 log(K L_R)，K=sqrt(8 B(1/2))，给 nu(Y>T_R+s)<=exp(-s/8)，随后真实第一幂 E[xi X^b rho^c]<=C_bc(1+log L_R)^(2b+c)<=C_bc(1+log R)^(2b+c)，对每个预先固定的 real b,c>=0，常数可依阶数。没有在 sublinear density exponent 中取端点，没有声称 E xi^2 被支付。

SPL24–26 的尾界在确定 moving threshold T 或 U=C0+4log R 上成立，原 finite measure 保持质量至多三；推广到合法 precolor j<=xi 仅靠支配。它们不是 fixed-threshold uniform integrability，也不是 xi 自身尾。SPL27 是整个原 physical kernel 平均后的 J 上费用：0<=J(j)<=3 E[xi X rho]<=C(1+log R)^3；(b,c)=(2,2) 的 mixed cost 有六次对数。它不是 fixed-colored-field 逐点非负或正 lower floor，不能自动支付 adaptive 轮数、likelihood product 或 selection 成本。

SPL 由 /root/blc_adoption_recovery 独立形成，本人 /root/p70_source_recovery 在完整冻结之后作 348 LF／27 式／全部未编号／10 请求的整篇非作者审查。实际原作者随后全文接收并接受 scoped PASS，原稿无修补、本文不加票。完整接受三方角色和形成账均已 fresh 读到；原形成期 pending header 不改写。

## 5. 保留本人旧读域、有限深度与当前缺项

OCP／OWC／PE 上一轮本人完整 intake 已冻结于 oct13-peer336-ocp-source-intake/，43 members 加 freeze 共 44 件，intake-freeze SHA256 dc97fa27b7ac12ce1f6311ed5f48e4c22e781fc96622a057faeeb1516dfbdaf7。它含本人实际完整 OCP 主文／整审／作者接受／形成角色与必要相邻 OWC、PE 的源接收，并保留实际报告差异。本任务不重开该包，不把其旧完整接收计成这次额外 fresh GET；PE 不作为未来未知新稿的隐含前提。

OSF 原定义只按本人已有同身份完整主文168、整审225、实际接受47 的范围留存。OSF main SHA256 a73b53dfadda19a1b9e07c0a4488f72b9552f7bbb1e250e9d1837df317c419f3，blob 7a2f53bc94627f28afde4e9acc39aeac80481372；是固定6069f7595c7159faa5e6ecb01a9dc85e15da49ba 的旧接收。本文只用它识别 OCP 里面真正 unordered M、root-route 与 whole J 的区别，不新增 OSF 定理或取其 finite witness 为 critical floor。本任务未新 GET 或重算这些原件，root 旧读域也不转给本人。

RPF main294／整审200／实际接受15、IRM main198／整审95 的本人既有完整读域与边界继续保留；IRM native author acceptance 未另取得的历史缺项不补成已读。本次 OCP 双方账中的 CFK/SP/GM/HC/GW/MPC 等深层保护路径，只是那些源的明确继承边界，不变成本人新的 whole reading。

本人 SPL 原整审 ledger 完整记有 GRM178/305/48、CMU280/120/92、SSG421/261、FPM335/210/87 共11件2337 LF 的本人完整覆盖，本次按其真实旧角色和精确范围保留，不称2337 LF fresh 重读。本任务重新全文读到的是上表的 SPL 主文／审稿／接受与三方账。SSG native actual acceptance 与缺失 SCL 前驱仍未取得；SP 旧整合角色不改称整篇 author acceptance。

本人已在 SPL 纯准备实际读过 Duminil-Copin–Panis https://arxiv.org/html/2404.05700v2 的 LF0–214，包括模型、MMS／infrared 声明、critical sharp length 和 Theorem1.3 全部短证明。SPL 作者另读过完整 Ising section2 是作者读域，不继承给我；本人没有该论文 raw HTML／PDF 本地 hash，也未全部重读其谱论／MMS／sharp-length 祖先。本任务没有新的外部论文 GET。

有界来源准备已经接收所选两项真实 main／完整 review／actual author response，未发现它们之间的对象错配。上述有限祖先与载体缺项如实保留，不据此制造额外来源否决门槛；若后来的完整候选实际需要更深输入，应在那次审查按真实依赖补读，不能预先宣布已经满足。

## 6. 准备结论

本次完成的是两项已闭合旧合同的直接固定来源接收，0 新定理、0 新独立票、0 未来候选 verdict。OCP 的负载分析仅在其实际固定 B／given collapse family／原 weighted score 下成立；SPL 是所有 real R 的带对数损失第一幂上费用。两者的原 probability、source normalizers、pool、conditional field 和尺度量词须分别保留，不能因变量同名将它们合并成一个更强结论。

高负载正 score、原 J 正 floor、scale-independent first-power budget、fixed-threshold likelihood 尾、adaptive 累计成本、非高斯振幅及完整共形标度极限均未由本准备支付。未来主文未到，当前只具备上述真实旧源准备。root 保存本文为固定 GitHub blob 后，本文作者将另作完整回读确认；现在没有本地 freeze 或 remote publication 完成声明。
