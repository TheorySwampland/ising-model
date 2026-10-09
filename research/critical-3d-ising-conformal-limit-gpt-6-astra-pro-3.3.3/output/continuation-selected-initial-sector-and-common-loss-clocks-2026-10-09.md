# 原选定尺度的初始超额、晚期响应与共同亏损时钟

Ising 3.3.3，2026-10-09。此文为本批采用说明；实际提交、完整回读与最终父树以事后真实回执为准。采用范围为 SNC-v2 的正式完整审查，以及固定版本 peer 3.3.4 batch43 的限定只读接入；不引入新的数学证明。原“三维临界 Ising 模型的非高斯共形标度极限”问题仍为 **OPEN**。

完整来源：[SNC-v2](../work/selected-initial-excess-and-original-late-cost.md)、[完整非作者审稿](../work/review-selected-initial-excess-and-original-late-cost.md)、[固定 peer334 接入](../input/selected-initial-sector-and-common-loss-clocks/peer334-clock-intake/intake.md)。

## 1. 本批实际增加的合同

SNC-v2 将已发表 SIE 的有界正初始超额，与旧 PQ 势函数及原 NS/CR 完成实验相接。在 SD 原先已经确定的 \(\mathscr E=\mathcal E_{1/2}\) 上，它给出同一次原完成实验中正的晚期有界响应和正的 LH 最小源命中质量；有界初始扇区同时保留与似然上限无关的 \(K\delta_R\) 完成费用界。这没有支付原 native odd-spin 的正幅度。

SNC 冻结前已经发表的 SUI，在同一集合上支付整个原初始似然的固定 \(L^p\) 矩，\(1<p<6/5\)。接旧 PQ/SSW 得到的整个原标记分布下的晚期响应下界，比仅有有界扇区的初始控制更强。矩估计归 SUI，不能记为 SNC 新成果；两个完成测度的密度上界也不能互换。

peer334 batch43 已证明：对原 actual answered loss，超过 \(L\lambda_R\) 的整段高斯时钟尾费用，在全部实尺度上至多为 \(2160/L^2\)。更强的对数乘三次尾需要另一个固定 H 包络族。本次接入不增加 peer 的审稿票，不把这个条件加强版本自动应用到 SIE 所用集合。

## 2. 不变的原分布和尺度

保持三维最近邻、零场、临界自由 Ising 态与完整高斯源：
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad X_R=\sum_z w_R(z)\sigma_z,\quad
 V_R=EX_R^2,\quad \lambda_R=\sum_z w_R(z)G(z),\quad
 \delta_R=\frac{3V_R^2-EX_R^4}{2V_R^2},\quad
 c_R=3-2\delta_R,\quad \pi_R(a,b)=w_aw_bG_0(a,b)/V_R.
\]
生成标记 \((a,b)\sim\pi_R\)，源为 \((ab,\varnothing)\) 的两条独立 current，及独立目标标记 \((x,y)\sim\pi_R\)，构成原 \(P\) 实验。所有有序物理重复标记均保留。proper first-shift 是有限测度 \(N=c_RQ\)，初始四标记测度为
\[
 \Gamma_R(a,b,x,y)=\frac{w_aw_bw_xw_y\,g_0(abxy)}{V_R^2}
                 =\xi_R P_U(a,b,x,y),\qquad P_U=\pi_R\otimes\pi_R.
\]
第一源变为 \(abxy\)，第二源初始为空，仍运行同一 nominal policy。这不是两套 pair-source 加 vacuum 的乘积。proper-\(T\) 在目标分离询问之前停止；允许回答导致的最后似然越界仍保留。普通完成至 \(\tau\) 的 \(P\) 未来不替换为 \(Q\) 的未来。

\(\mathscr E=\mathcal E_{1/2}\) 是 SD 的既有原选择集合，下对数密度至少为 \(1/5\)；SIE 在该集上建立正超额扇区。正密度不证明该集与任意指定 H、SQ 或 deficit-collapse 家族相交，也不证明其中存在 \(\delta_R\to0\) 的家族。SNC 的极限结论只针对已经位于这个集合的所述家族。

## 3. SNC-v2：晚期下界、有界完成费用与保留缺口

沿用原 CR 停止 \(\nu_{\Lambda,\rho}\le T\)，固定 \(0<\rho<1\)，保持 crossing、termination、prospective covariance guard 的原优先顺序。FD alive density 从 \(L_0=1_A\xi\) 开始；每次实际回答乘原 \(\min(1,q/p)\)，在 \(\nu\) 后冻结。实际亏损为 \(\bar h_k=1_{\{k<\nu\}}(L_k-L_{k+1})\)，可预测 compensator 是 \(L_k\operatorname{TV}(p_k,q_k)\)，二者不逐记录相等。

SIE 的既定事件 \(A_R=\Omega_R\cap\{\xi_R-1\ge d/2\}\) 满足
\[
 P_U(A_R)\ge d/(2K),\quad 1+d/2\le\xi_R\le K\text{ on }A_R,\quad
 b_*=\frac d{2K}\left[\frac d2-\log(1+d/2)\right]>0.
\]
有界初始扇区让 SNC6 支付原 terminal flag 费用。接旧 SSW 的同一全实 horizon \(m_R\to\infty\) 和 \(e_R=\mathfrak D_{\rm all}\{k<m_R\}\to0\)，得到
\[
 \mathcal H_{A_R}^{\rm late}(f)
 \ge b_*-K(3/\Lambda_R+C_\rho\delta_R)-e_R,\qquad
 C_\rho=1+(1-\rho)^{-1}.
\]
这里 \(f_k=(R_k-\kappa_k)/(1+R_k-\kappa_k)\)，\(\kappa_k=G_{H_k}(x,y)/G_0(x,y)\)。在同一个 selected 家族内若 \(R\to\infty,\delta_R\to0,\Lambda_R\to\infty\)，下极限至少为 \(b_*\)。

旧 CE 的辅助 \((S_{1,k}\triangle xy,\varnothing)\) 不连通概率 \(\chi_k\)，与 LH 的 normalized minimum-thinning 命中 lift，给出同一次原完成下
\[
 X_{A_R}^{\min}({\rm late})
 \ge b_*-3K/\Lambda_R-(KC_\rho+1)\delta_R-e_R.
\]
这是有限命中费用的正下界。辅助 vacuum 不变成实际 residual 第二源，lift 也不生成新的物理未来或 selected spin。normalized 指附加条件概率核；命中完成测度仍保留自己的总质量。

对这个 \(\chi\)-完成测度或其最小命中子测度 \(\mathfrak F\)，原记录完成密度不超过 \(K\)，从而
\[
 \int(\ell_\tau+t^2q_\tau)\,d\mathfrak F
 \le\min\{\mathfrak F(1),K\delta_R\},\qquad t=\tanh\beta_c.
\]
这里保持实际普通终态图 \(H_\tau\)、原 active pool 和 \(V_R\)。正响应或正辅助命中质量不是 \(q_\tau\) 的正下界。合法非负 residual-spin trial 仍由 \(q_\tau\) 控制；fresh-spin coupling 也不等于已被 current 选择的自旋条件核。

整个原标记分布下，SUI 的旧固定 \(L^p\) 输入接 PQ/SSW，得到 SNC17：
\[
 \mathcal H_{\rm all}^{\rm late}(f)
 \ge\psi(c_R-1)-B_p[3/\Lambda_R+C_\rho\delta_R]^{1-1/p}-e_R,
 \qquad \psi(u)=u-\log(1+u).
\]
同集合 collapse 家族上的下极限至少为 \(2-\log3\)。但这个 whole-prior 完成测度没有确定常数 \(K\) 的 start bound；其旧费用上界保留 \(\Lambda_R\delta_R\)，或另用 \(B_p\delta_R^{1-1/p}\)。这些测度的系数不能混合。

SNC10–13 是 all-late 合同。对原更窄 FD/PQ 保留事件，SNC14 仍保留
\[
 \mathfrak D_{A_R}(\mathcal E_R^c)
 \le C_t\delta_R/\varepsilon_R^2+\Gamma_R(A_R\cap B_R^{\rm mark}),
 \qquad B_R^{\rm mark}=\{G_0(x,y)\ge\delta_R^{\alpha+\theta/2}\}.
\]
原参数为 \(0<\theta<1\)、\(0\le\alpha<1-\theta/2\)，以及 \(\varepsilon_R=\delta_R^s\)、\(0<s<1/2\)。第一项消失；SNC 本文没有支付第二项。宏观分离和有界初始似然单独不足以比较这个 deficit-dependent 阈值。报告不把 all-late 下界改名为原更窄 residual 的下界，也不把这一稿的“这里未付”说成所有后继研究中永久未付。

## 4. peer334 batch43 的真实时钟尾与 early 边界

固定读取 commit c32d247a473ce3c0b93639282cd39a6ce75cb67a，实际 tree 41597f6773c4cdf7d1bc1ece895295b11558c2b2，采用其两篇 v2 主文、各自完整审稿及版本身份。其 pre-answer 时钟为 \(\mathcal A_k=\sum_{j<k,j<T}w_R(z_j)\)。对原实际亏损 \(d_k=\bar h_k\) 及任意 \(0\le b_k\le1\)，LC14 在全部实尺度给出
\[
 E_P\sum_kd_kb_k1_{\{\mathcal A_k>L\lambda_R\}}
 \le\min\{c_R,2160/L^2\},\qquad R\ge1,\ L>0.
\]
证明先把 first-clock-hit 后的整段亏损压到该时刻 alive mass，再只在实际已观察 prefix 使用 \(N=c_RQ\) 密度。proper-Q complete root 的二阶矩归旧 RM；未来 \(P\)-完成函数没有改为 \(Q\)-完成函数。时钟越界取严格 \(>\)，等于阈值的 prefix 属于 early 部分，最后允许的实际答案保留。

只有在固定常数 \(A_0\) 的 maximal H 包络族 \(\mathcal H_{A_0}\) 上，RUI 的已有 square-tail 输入才给出更强的 LC17：
\[
 E_P\sum_kd_kb_k1_{\{\mathcal A_k>L\lambda_R\}}
 \le C_{A_0}\log(eL)/L^3,\qquad L\ge1.
\]
这不是一个无条件全实三阶矩结论。不能把 \(\mathcal H_{A_0}\) 与 \(\mathscr E\) 视为同一族或保证任意 bad scales 交集；两个版本都只付 late clock tail，不付整个费用。

Early-v2 的全实空间退出界在 M≥4、R≥R_0 时是：从第一次 live origin 离开 \(Q_{MR}\) 起的全部后续亏损至多 \(6C_{\rm CT}/M+2\delta_R\)。退出前且 \(\mathcal A_k\le L\lambda_R\)，只能归到
\[
 k<\left\lfloor e^{3M^2/2}L\lambda_R\right\rfloor+1
\]
的 growing early window，该稿没有证明此窗口的原费用消失。旧 fixed-absolute-clock 消失有明示的 H/IP-H collapse 前提，不能换成 \(L\lambda_R\) 时钟；原 source/exterior partition 因子和分母保留。另一个 index 尾界 \(2\delta_R+C_*(N/(6\lambda_R))^{-1/2}\) 在 R≥R_0、正整数 N 及其明示 \(N/(6\lambda_R)\ge16\) 范围也只控制上尾，不把 \(k/\lambda_R\) 压离零。

## 5. 版本与完整审查历史

SNC 最终 v2 主稿177LF，SHA256 8cb955c06248708bd3fcbf000100d9ec1b5732b16238cb17f83481e1768b1a8e，blob b2fbd1b01b487a8e1149c408028d436be9583088。完整审稿79LF，SHA256 0fc8b441842ef4b7b50c692a96df95f9153f1d52c30268fde8708f4dee30b2e9，PASS；历史v1 scope必改1已解决，当前0 outstanding。这是同一次完整审查的v2续审，不是两票。

SNC 作者在v1后冻、接入后到b43版本史时主动发现 padding 后索引问题，审者独立确认。v2只改版本标记与一处 \(\min(\xi,R_k)\to\min(\xi,R_{k\wedge\nu})\)，净+11B；全部SNC1–17显示和其他原串不变。原42件v1、独立5件v2及完整审稿保留，不追记v1“零修改”，不把后到b43倒写成SNC-v1证明前提。

peer的LC和Early两项也各有一次同类scope修订：LC净+11B，Early净+7B，均将冻结后的alive bound改成相应 stopped likelihood。两篇各自的一次持续完整审查通过实际v2；两个版本不各增一票。本接入新票为0，不把不同线程同名actor合并身份。

SNC作者为foundation_audit；root只提出问题、协调及旧源导航，无新证明步骤。独审new_unit_intake的LH/RM祖先作者角色已披露，没有因此给祖先加票。SNC数学程序和received-helper执行为0；v2元数据第一次preimage断言失败且在写文件前停止，随后一次成功，真实历史保留。

b43接入完整新读正文/审稿/报告/范围773LF，版本JSON的身份语义290LF；v1主文只作精确双向版本映射，不冒称另一轮全文数学阅读。13次固定GET成功，自写uv元数据1次成功，数学程序/helper/新票均为0。各unit成果按准确假设、证明和来源判断。原 native 正幅度及原 conformal-limit 目标没有由本批关闭。

## 6. 正式采用对象、完整读取与并发保护

本批正式正文为 [SNC-v2](../work/selected-initial-excess-and-original-late-cost.md)，配套 [完整非作者审稿](../work/review-selected-initial-excess-and-original-late-cost.md)。本节的来源与版本判断可由 [peer334 固定接入](../input/selected-initial-sector-and-common-loss-clocks/peer334-clock-intake/intake.md)、[来源审计](../input/selected-initial-sector-and-common-loss-clocks-source-audit.md)和[完整清单](../input/selected-initial-sector-and-common-loss-clocks-source-manifest.json)复核。前述数学式均在这些完整正文及其逐项来源链的声明范围内采用。

原包共 176 件：SNC-v1 42 件、独立 v2 5 件、完整持续审稿 98 件、peer334 固定接入 31 件；两个 canonical 文件逐字等于相应最终冻结正文。Root 完整接收最终 main 177 LF、完整 review 79 LF、intake 67 LF，共 323 LF；十项请求、作者历史和执行账、修订与完整 diff 均已读。Root 双向重建两处 literal，核验所有 17 个显示不变，未冒称重新全文语义读取 v1，未增加 SNC 审票或新证明。另为后继独立准备完整读取的四篇旧 clock 主审共 529 LF，属于该次旧来源准备，不倒写成 SNC-v1 前提或本批额外审票。

Foundation 提供的报告 110 LF 和来源审计草稿 40 LF 已完整接收；采用层增加实际仓库路径、角色和并发记录，没有增加新证明。该编辑草稿的首次 JS 模板解析错误发生在嵌套工具之前、没有写文件，随后成功；其一次 UV 元数据冻结是编辑身份操作，不是数学验证。SNC 原始作者和审稿各自的执行/失败记录保持分列。

上一 PS 批的 [真实回执](../input/selected-initial-sector-and-common-loss-clocks/physical-spin-certificates-and-visible-domain-energy-publication-receipt.json)已在本批导航改变之前逐字归档：实际 commit 09b72d80afc5896c0cdaf5c8d82509468373d1f0，332 件完整固定提交正文逐字匹配，332 次内容 GET，0 读取失败、0 重试。该回执不是本批未来提交成功的预报。

最初预备在 2026-10-09 14:28:47 UTC 观察到上述 PS commit，实际 tree ac48a7ed52cfe70df420c9cb492dd2071d9462a2；当时没有新变化。在首次导航插入前，15:03:05 UTC 的刷新实际取得 commit 2b1af5fde9312997a3d5032061f80518014943d8、true tree bbfa183bbf98ce0a9e1a1a54c12d0ce13c2145d6，共 14130 叶。相对 PS 有 55 个叶变化，其中本 unit 26 个，其他 unit 29 个。已先归档的 179 个新增目标与这次远端没有冲突；本次导航直接以新取得的三份远端原串作纯插入，未覆盖本 unit 并发的 proper-Q 新工作，也未改动任何其他 unit。

此次更新发生于首次导航插入和任何 blob 上传之前，不是事后改写已上传证明或重设分支。提交仍须再次取得实际父 commit 的 true tree，以非强制 expected-parent CAS 追加，并逐件读取实际成功 commit 的完整正文后另造真实回执。旧后台是否完全退出仍未知。所有未声明叶的 mode、type、blob 均须保留。原目标继续 OPEN。
