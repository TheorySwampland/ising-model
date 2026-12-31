# P64 原同池弱观察强度预测：完整来源准备

本记录由 Ising 3.3.4 的 /root/explore_activation 在 RPC 作者接收之后形成，只接入 P64/QPE-v1 的完整已审合同、匹配审稿与来源／形成账，供主线程以后选择研究输入。它不是新数学候选或独立审稿。四件 canonical 固定于 **138771bd0623311841c4b16b6e0436b8aa64bab5**；本轮没有查新 main 或重建整个树。原始非高斯共形标度极限目标仍为 **OPEN**。

## 1. 实际接入和精确绑定

仓库 TheorySwampland/ising-model；canonical 前缀为 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/。四次 GitHub connector GET 都指定上述 immutable ref、UTF-8，并省略起止行参数；四份完整内容重构的 Git blob 均等于服务端 blob。完整五身份、绝对 canonical 路径和请求规范见 canonical-bindings.json。

| 完整本地副本 | canonical 相对路径 | B / LF / CR | Git blob |
|---|---|---:|---|
| sources/p64-main.md | work/prediction-at-weak-observation-strength.md | 18322 / 274 / 0 | 8f1cb5023c2bcc1a9d0e70a3c4944c736b231192 |
| sources/p64-review.md | work/review-p64-prediction-at-weak-observation-strength.md | 28244 / 223 / 0 | af5bd93c472670804e16e66a85bf7b1157c5d0b8 |
| sources/p64-author-source.json | input/sources/prediction-at-weak-observation-strength.json | 10834 / 165 / 0 | dab59ae5b64d15b9f157dc992ce6742e67c2bcd5 |
| sources/p64-adoption.json | input/sources/prediction-at-weak-observation-strength-adoption.json | 12179 / 190 / 0 | 02e21ba401e51a23e03740d7858509dcde6ff21f |

四件合计 **852 LF，全部亲自完整读取**。首次访问前时钟 11:56:17 UTC；四次 GET 已于 11:56:18 UTC 前完成；精确本地副本于 11:56:49.432073 UTC 写入。主文 274 LF 读完在 11:57:11 UTC 前；审稿分 LF1–112、113–223 两段完整显示并读完在 11:57:32 UTC 前；作者来源账 165 LF 与 adoption 190 LF 都完整显示并读完在 12:00:56 UTC 前。canonical-bindings.json 全部 103 LF 又显示并读完在 12:01:35 UTC 前。随后重点重读主文 LF1–74、209–274。

前一阶段 P64 只属于六报告导航的报告读域；本次四正文对象是独立后置的新接入，不回填 RPC 候选、审稿或作者接收的任何冻结账。此次没有接触 QSR、IFM 候选或证明，没有与他人形成新 RPC 推导。

## 2. 原实验、实际选择密度、有限测度

P64 §1/QPE1–4 从原有限自由、零场、铁磁实验开始：连通有限无自环图、共同有限耦合 \(J>0\)、非零非负源 \(w\)、原方差 \(V\)。两个标记对均用原有序 prior \(\pi(a,b)=w_aw_bG(a,b)/V\)，目标对独立抽取，重合物理标记仍保留。原电流源为 \((a\triangle b,\varnothing)\)，\(\beta\) 是普通完成的 NS 整数记录。原池 \(E_\beta\) 保留全部被查询零边端点及根 \(a\)。

| 法或域 | 本合同实际地位 |
|---|---|
| \(P,\mathcal D\) | 原双 prior、电流、普通 NS 历史；\(\mathcal D=\sigma(a,b,x,y,n_1,n_2,\beta)\) 是完整 pre-color 数据。 |
| \(\overline P\) | 同一原实验加原 current–q–FK–physical-spin kernel，并按需要附加独立原 Gaussian 噪声的完整概率。 |
| \(\mathcal B\) | 原 colored-FK 基准及其物理输出；\(\delta,\upsilon,s,t\) 的基准法。 |
| \(\rho\mathcal B\) | 仅是从未选择原实验隐藏 marks/currents 后的输出边际；不是完整整数流或任意 selected law 的密度恒等式。 |
| \(F_L=j_L\overline P\) | 原实际选择的有限测度；条件期望在 \(F_L/m_L\)，能量积分在未归一的 \(F_L\)。 |

允许任意实际 \(\mathcal D\)-可测 \(0\le j\le B<\infty\)，包括依赖未观察内部整数流的密度，不局限于指定 IRM 或奇偶可测选择器。但它必须先于随后 q 色、物理符号和 Gaussian 噪声，不能据这些未来量改选。P64 没有构造新 \(j\) 或原选择质量正下界。

原目标为 \(U=M_1M_2/V\)、\(M_i=\sum_z w_z\sigma_z^i\)。有限图 \(\lambda>0\) 是保留的比较单位，临界应用使用原 \(\lambda_R\)。令 \(X=W_E/\lambda\)、\(G_L=1_{\{X\le L\}}\)、\(j_L=jG_L\)、\(m_L=E_Pj_L\)，\(0<L<\infty\)。这是同一 \(\beta\) 池的源质量门，不是空间半径或基数门，不重抽 prior、选择器或普通未来。

观察为 \(Y_z^i=\sqrt{\alpha w_z/\lambda}\,\sigma_z^i+Z_z^i\)（\(z\in E,i=1,2\)），\(\mathcal O=\sigma(\beta,Y_E^1,Y_E^2)\)。\(\alpha\ge0\) 是确定有限实数，\(Z\) 为独立标准 Gaussian 并独立于原实验。若 \(m_L>0\)，\(\mathcal E_{j,L}(\alpha)=\int(E_{F_L/m_L}[U\mid\mathcal O])^2dF_L\)；若 \(m_L=0\)，定义能量零而不形成归一概率。\(B=0\) 也是零测度。

## 3. 整个最优非线性预测的已审门内上界

以下仅转述 P64 §1/QPE5–8。对所有完整 augmented components（保留零权分量）设 \(a_C=W_C\)、\(b_C=W_{C\cap E}\)、\(r_C=a_C^2/V\)、\(r_*=\sup_Cr_C\)、\(\rho=\sum_Cr_C\)、\(d=\sum_Cq_Cr_C\)、\(T_4=\sum_Cr_C^2\)。基准矩为
\[
s=E_{\mathcal B}d^2=\upsilon+\delta,\qquad t=E_{\mathcal B}T_4=\tfrac32\upsilon+\delta,\qquad \upsilon=\operatorname{Var}_{\mathcal B}\rho,\qquad 0\le s\le1,\quad s\le t\le\tfrac32s.
\]

\(\delta\) 沿用 P62/QPE6 的原 Binder defect 规范；\(\upsilon\) 是基准法下完整分量平方质量和的方差，不是 \(F_L/m_L\) 或原 prior \(P\) 下任意池质量的方差。只有 \(\delta\to0\) 不等于所需的 \(\delta+\upsilon\to0\)；P64 没有构造该联合塌缩家族。

令 \(f(0)=0\)、\(f(x)=x[1+2\log(96/x)]\)（\(0<x\le3/2\)）。完整最优非线性投影满足
\[
\mathcal E_{j,L}(\alpha)\le B\alpha^2L^2[\sqrt{f(s)}+2\sqrt2\sqrt{f(t)}]^2\le B\alpha^2L^2(1+2\sqrt3)^2f(s).
\]

未归一上界不需要正 \(m_L\)，不局限于有限次多项式或指定试验统计量。给定同一个实际原家族 \(s_R\to0\)，固定有限 \(B,L\) 时，门内能量除以 \(\alpha_R^2\) 的显示上界趋零。QPE8 为结合 P63 写 \(0<\alpha_R\le\alpha_0<\infty\)；QPE7 本身无正强度上限。若 \(B_R,L_R\) 随尺度变动，保留 \(B_RL_R^2f(s_R)\to0\) 的费用；能量若还归一，另除真实 \(m_{L,R}>0\)，不能隐去分母。

## 4. 证明接口和归属：一个有限测度中的两次上扩张

P64 §2/QPE9–17 用原 component 展开 \(U=d+Z\)，先在同一个 \(L^2(F_L)\) 对两项的原观察投影使用三角不等式，再分别以合法较大 sigma-field 上界。两个辅助域不须相互嵌套；不能把二者合并后仍假装保留相同相位费用。原观察者并未获得这些辅助数据。

新步骤 QPE11–15 以含原根 \(a\) 的 \(C_0\) 为锚，仅揭露相对 q 色和相对第一物理符号，保留两个未知全局物理相位。全局 q 翻转保持原同色 eligibility、补边 coins 和 augmented components；剩余两相位在该条件结构下独立公平。这不是说 augmented q 在给定 \(\Omega\) 后逐分量独立。两个副本各有剂量 \(\alpha X\) 的二元通道；旧 SSG 的 \(Q(h)\le\min(1,h)\) 支付对角项 \(\alpha^2X^2\)。每个相位的剂量没有额外因子 2；预先揭露绝对 q 不保留这一费用。

非对角项用旧 P62 的绝对 q 后验恒等式，每分量合并两通道的剂量为 \(2\alpha b_C/\lambda\)，给出 \(\|P_{\mathcal O}Z\|_{F_L}^2\le8\alpha^2E_{\overline P}[j_Lr_*^2X^2]\)。旧 SSG 二元通道、P62 pair posterior 并非本次或 P64 新发明。

P64 §3/QPE18–19 使用已审 Wick／条件 Jensen 矩与旧 source-biased cutoff：\(E_{\mathcal B}\rho^k\le k!\)、\(E_{\mathcal B}[\rho^3e^{\rho/2}]\le96\)；当 \(0\le H\le\rho^2,E_{\mathcal B}H=x\le3/2\)，有 \(E_{\mathcal B}[\rho H]\le f(x)\)。这些属于 P62/WPV 原合同，不是被拒绝的高阶 cumulant 单调层级。

先用真实 \(j_L\le B,X\le L\) 去掉选择与池费用，再在未选择输出边际使用 \(\rho\mathcal B\)，得 \(E_{\overline P}d^2\le f(s)\)、\(E_{\overline P}r_*^2\le f(t)\)。target prior 只在这些未选择矩里积掉，在实际 \(j\) 内的依赖保留。因此这里没有把 \(\rho\mathcal B\) 冒充完整 current law，没有更换 selected probability 或隐去其归一化。这是已审步骤定位，不是本人的独立数学票。

## 5. 同池门保留质量，small-alpha 去门仍有费用

P64 §4/QPE20 使用原临界 full-Gaussian 同法二阶池预算
\[
E_PX^2\le2/p_D^2,\qquad p_D=\tanh^2\beta_c>0,\qquad \epsilon_L=E_P[j1_{\{X>L\}}]\le2B/(p_D^2L^2),\qquad m_L=m-\epsilon_L,\quad m=E_Pj.
\]

归属是 P62 已封装的 WPV/GM/SP/PPD 原池合同，不是新增高阶原池矩。作者账特意区分 PPD 的 raw-component 四阶矩与 \(E_P(W_E/\lambda)^4\)，后者不能由名称代换而来。一般有限图只用自己的精确 \(E_PX^2\)。若已给同一原家族 \(m\ge m_0>0\)，固定 \(L\ge2\sqrt{B/m_0}/p_D\) 保留 \(m_L\ge m_0/2\)；保留正质量不创造正质量或池响应。

因 \(G_L\) 是 \(\mathcal O\)-可测，即使 \(j\) 不对 \(\mathcal O\) 可测，门上比值条件预测仍可消去 \(G_L\)。QPE21 给同一强度的
\[
0\le\mathcal E_j(\alpha)-\mathcal E_{j,L}(\alpha)\le E_{\overline P}[j1_{\{X>L\}}U^2]\le16\epsilon_L[\log^2(2B/\epsilon_L)+2\log(2B/\epsilon_L)+2].
\]

它继承 P62 的原指数矩 \(E_{\overline P}e^{|U|/4}\le2\) 与 layer-cake 界；\(\epsilon_L=0\) 时误差零，\(B=0\) 始终零。此尾界对强度统一，却没有乘上的 \(\alpha^2\)。因此 \(\alpha_R\downarrow0\) 时，原二阶池预算、固定 \(L\) 或门内保质量不能自动支付完整池能量除以 \(\alpha_R^2\) 后的尾项。QPE8 仍是同一质量门内结论；本轮没有形成额外去门率。

## 6. P63 条件后果和临界通行边界

P64 §5/QPE22 假设同一给定原临界家族有固定 \(B\)、\(m_R\ge m_0>0\) 及 \(\delta_R+\upsilon_R\to0\)。先固定 QPE20 的保质量 \(L\)，再固定有限 \(\alpha_0>0\)。旧 P63 SAC14、SAC18–19 在原 homogeneous critical Gaussian 比较下给出 \(k_0>0\)，对 \(0<\alpha_R\le\alpha_0\) 最终全空间 Gaussian 能量至少 \(k_0^2\alpha_R^2/B\)。这不是任意有限图的无条件下界。

全部原 Gaussian 加在同一概率上，\(\mathcal O_{\rm all}=\sigma(\beta,Y_{\mathbb Z^3}^1,Y_{\mathbb Z^3}^2)\) 同时包含原池域与 P63 Gaussian-only 域。两个条件期望用同一 \(F_L/m_L\)，嵌套投影给出
\[
\int|E[U\mid\mathcal O_{\rm all}]-E[U\mid\mathcal O]|^2dF_L\ge\alpha_R^2[k_0^2/B-BL^2(1+2\sqrt3)^2f(s_R)].
\]

括号最终至少 \(k_0^2/(2B)\)。这是同一家族条件下原随机池外 Gaussian 坐标的额外信息，\(\beta\) 一直保留。它没有构造联合塌缩家族，不是 fresh terminal-spin kernel、固定几何外域或 native-versus-fresh 比较。它不把门内上界变成正池响应，也没有支付实际 \(\kappa\)、P60 fee 或 selected boundary 联合正性。

P64 §6 顺序是：固定物理 marks、有限源支撑，外层自由盒及带零边界的完整 current components，完整原 physical kernel，再在固定实 \(R\) 恢复整个可和 Gaussian 源；之后在完成法上定义真实选择器和门，不假定 \(j_L\) 或阈值随有限盒连续。可数相对相位先在有限集合成立再通到生成域，没有新增 allocation graph／无限分量唯一性。固定 \(R\) 的 \(W_R<\infty,V_R>0\)、普通 NS 池几乎处处有限、旧物理矩和有界 \(j\) 支付 \(L^2\) 投影；全站点 Gaussian 尾用 P63 的 \(\ell^2\) 控制。最后才让给定家族实尺度变化，不拼接互不相同的条件家族或子序列。

## 7. 匹配审稿、形成与实际深读边界

完整审稿绑定此处 18322 B 主文和 10834 B 作者账，覆盖主文全部 274 LF、QPE1–22 和未编号证明；其结论为 stated-scope PASS，mandatory、blocking、unresolved、reviewer proof repairs 均为零。这份既有完整票属于 P64 的 /root/peer_audit_c，本次不增票。P64 sole author 的 /root 是来源 unit 作者标识，不表示本 unit 主线程参与其形成。

该审者披露旧 P62 审者和来源整理角色，冻结前知道大主题；并非盲审，但没有形成、建议或修补新 QPE 证明。原作者主文与来源账仍保留 pending；后置 adoption 于 11:11:25.714595 UTC 接受匹配全文审稿，审后主文和作者账变更均零。这是原样保留的先后历史，不需改写冻结源。

本轮没有打开作者账九个更深输入对象，也不继承本人旧读域、来源作者或审者的深读。已审依赖是 CFK/SSG kernel、对称性和二元后验；P62/WPV component 展开、基准矩、source-biased cutoff；P62 封装的 GM/SP/PPD 原池二阶；仅 §5 使用 P63 原全空间 Gaussian 下界及其匹配 review/adoption。原账九对象身份和具体采用段原样保存，自己 ledger 只把它们标作已读来源账内的元数据，没有重新核深层文件五身份。

SSG 的作者个人读域是 §§1–4 及操作性后验／临界段；P64 审者另保留旧完整读域与本轮重读段，二者不混合。审者另外读取的 Lee–Yang 修复、scalar calibration 选段、endpoint provenance、Newman–Wu 选段均只按其个人账归属，本轮未访问。该审者九次独立远端身份核查为固定 ref 的一行请求配合完整本地对象，不是九次整件远端下载；本次四次 GET 才是这里实际发生的整件 UTF-8。

上游历史：作者采用时合并显示曾裁掉审稿 §§8–10 部分，完整显示并读 LF159–223 后才采用。审者的 Newman–Wu combined display 曾裁掉非操作性概览，随后操作性选段完整显示。另存 MP/RL 失败路线不是 QPE 前提，QPE 审者没有读／认证，本轮也没打开。前一阶段本人六报告导航曾有过宽工具元数据注册表输出裁剪，精确发现接口后已恢复；不是本轮 source body 遗漏。

本轮四件来源及两段审稿显示均无检索失败、遗漏或裁剪。另一次本地起草工具提交在 JavaScript 解析时报 Invalid Unicode escape sequence，整个调用未执行；12:05:15 UTC 时钟后目录核对仍只有先前四来源与 binding 五件，未生成草稿。后续以原样字符串承载自写文本命令恢复。这个元数据／文本起草失败与数学、来源读取和上游裁剪史分别保留。

## 8. 交付地位和未付项

这是 source-only 准备，没有新定理、证明修补、独立 PASS 或审票；祖先新票也是零。本人旧 Ising 3.3.4 作者／审者角色按原冻结账保留，此阶段是 RPC 作者接收后的分开来源整理者，未参与 P64 新证明。各 unit 按合同判断，不作全仓／文献优先权断言。

以后如使用 P64，仍须核实际 pre-color \(j\)、双原 prior、完整原 kernel、原 \(\lambda_R\)、同一 \(\beta\) 池质量门、同家族 \(s_R=\delta_R+\upsilon_R\) 与真实选择质量分母。QPE7 支付门内整个最优预测上界；同一实际选择质量下的正池响应、\(\alpha^2\) 归一后大池补偿、native variance comparison、P60 实际 weighted fee、O1–O5 未由本次接入合同支付。这不声称这些输入在全库或数学上不存在。

旧研究件、冻结件与四份源副本原字节不动；新写仅在本目录。所有自写程序只处理 UTF-8、JSON、路径、复制与五身份；数学程序、枚举、模拟、received helper 代码体阅读／执行／import、Git CLI、远端与同行变更均为零。主线程接收、后续采用、出版状态不预记。此版本之后的实际完整自读、冻结时钟和最后身份守卫将另记于 freeze.json 与交付记录。
