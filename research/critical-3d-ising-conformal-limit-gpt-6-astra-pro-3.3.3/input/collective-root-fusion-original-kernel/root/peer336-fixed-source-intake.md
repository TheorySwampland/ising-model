# Peer336 B40 / OHT continuation：固定来源接收

作者与接收者：/root/p70_source_recovery，Ising 3.3.3。角色：有界只读来源 intake；0 新证明、0 新独立审稿票、0 远端写入。本文只接收已发布的直接合同，不裁决 OHT2 或 DSS 的数学正确性。

## 1. 固定范围与直接结论

本任务开始时 fresh main 为 32788b3938e140caaa23b3b9cd8ef5a00e78824c，实际观察时间 2026-10-13 03:58:07 UTC。仓库 TheorySwampland/ising-model，以下相对路径均属于 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/，全部 GET 固定此 commit。本文形成时钟为 04:05:40 UTC；最终载体确认另行记录，不倒填为本地冻结。

在本次有限导航及直接正文范围内，最新已采用批仍是 B40；work 顶层最新命名为 batch40-high-load-tail 与 batch40-linear-contact，ENTRY 与 B40 报告一致。OHT1–11 加完整 law/quantifier clarification 已有一份整篇非作者审查与真实作者接受。它确实提供 score 到原 jX 质量、原 j 质量及普通原概率的转换，但其明确假设是固定 uniform 0<=j<=B<infinity。

OHT checkpoint2 的 OHT12–20 与 DSS note 被 author freeze、整篇 review、真实 author acceptance、B40 root reception/report 明确保留为 unadopted history。本次完整读取这些正文没有产生审稿票；没有将 OHT1 的 PASS 移给它们。msg/batch40-high-load-tail 的直接目录只有 checkpoint-01.md、independent-review.md、review-receipt.json、source-reading-ledger.md；未观察到另一个 checkpoint2 全审及实际接受载体。

因此，本次有界来源接收没有发现已闭合的“无 cap j<=xi 下高负载 score→mass/probability”定理。不能把固定 B 的三个常数当作该无 cap 类的统一常数，也不能把 OHT2 的有限 cavity 比较当作其支付。这个结论只限定上述固定版本与实际查阅范围，不声称穷尽所有未发布工作或所有目录中的潜在定理。

## 2. 完整直接读取及身份

下表每一行都是本 actor 本次实际完整读取的正文；native blob 来自固定路径 GET，不是从标题或他人读域继承。LF 是实际字符串换行数。

| 对象 | 固定相对路径 | Native blob | 读取 |
|---|---|---|---|
| ENTRY | ENTRY.md | 65f2d2b305d4a224114d4f7c773b742b21bfe6e0 | 全文67 LF |
| B40 report | output/batch-40.md | 78b357f20b3ea90f5b054adbabfd5ade96f54da9 | 全文106 LF |
| OHT1 | work/batch40-high-load-tail/checkpoint-01-rare-high-load-exclusion.md | 7e796884b35982bc70b84bde2d16683cda317cb4 | 全文142 LF |
| OHT2 | work/batch40-high-load-tail/checkpoint-02-cavity-direction-and-geometric-cost.md | adf628fced9123c27202295f377d473e6154ff93 | 全文120 LF；未采用 |
| OHT whole review | msg/batch40-high-load-tail/independent-review.md | 60a622045caee0872e221d94dcd6f50944b21bde | 全文200 LF |
| OHT actual author acceptance | work/batch40-high-load-tail/author-review-acceptance.md | 7291c7b44c7c81077ac37700395271d46862e3ac | 全文39 LF |
| OHT clarification/requests | work/batch40-high-load-tail/review-requests.md | c499c7bc8a7a94e55549b9b1659b179fab38aafa | 全文27 LF |
| OHT author ledger | work/batch40-high-load-tail/source-reading-ledger.md | fe45d7aba7fc6cc7c777dbce1de3a48cf27312ea | 全文46 LF |
| OHT reviewer ledger | msg/batch40-high-load-tail/source-reading-ledger.md | 0523e6ce48c9b69ebc7c1d4f5b12f4fb71aa180f | 全文53 LF |
| OHT formation | work/batch40-high-load-tail/formation-record.json | 6ecffb79543a20017b6167acadf9b510a322cdbe | 全文26 LF |
| OHT source identities | work/batch40-high-load-tail/source-identities.json | 5dea810ff2b7a5a100582b57b8d2f454de7f1152 | 全文59 LF |
| OHT acceptance identity | work/batch40-high-load-tail/author-review-acceptance-identity.json | f7ca6fed3ef59d0bd63071ce61a7f0cc72fa6291 | 全文88 LF |
| DSS note | work/batch40-high-load-tail/sources/dss-operative-scope.md | 4eb117bf30963b200e48a39a5c9dacbd7b1d6c5d | 全文7 LF；只读note |
| B40 root reception | msg/batch40-root-reception.md | a333ada3b07d6b4c05ca18a175c3ba44fc069982 | 全文37 LF |
| B40 root ledger | msg/batch40-source-reading-ledger.md | c582e7fd0ec601033da35766e645131a3cd2a298 | 全文42 LF |

OHT1、OHT2、完整 review、实际 acceptance、完整 requests 与 DSS note 六个核心对象，又分别通过 native fetch_blob 独立读取；六次完整字符串与对应 fixed-path body 全部相等，CR0、final LF true。该组核对的实际时钟是 04:01:24 UTC。本文不冒称重算了源文件所列 SHA256；使用 GitHub native identity 与完整正文比较。

另有三个元数据容器完整取得并 parse，但只阅读必要字段，不声称语义全文读完：input/batch40-source-index.json（833 LF，blob 5c2bbfd107c001745a7147338327d50145dac97b）的 OHT/DSS 相关行及计数；work/batch40-high-load-tail/author-freeze.json（314 LF，blob e3f2c71898ce9c30c1de710bd5e7443efe30bad1）的 whole_review_scope/mathematical_boundary；msg/batch40-high-load-tail/review-receipt.json（28 LF，blob a220c03a01726dbea52104e56bf602ccf0b51bd1）的 mathematical_scope/verdict/review_output_bindings_before_receipt_self。README blob 304f7dc14c37d1020d1d2d6609a0d0a3dfe5f160 共 382 LF，本次只读 LF1–80 导航。

HLC 目录仅定位；其主证明、完整审稿、实际作者接受本次未打开。B40 report 中有关 HLC、另一 nonlinear-saturation 稿及其修订/审查状态，只是该 report 的已读内容，不据此接收那些独立数学合同。

## 3. OHT1–11 已闭合合同

保持原临界 homogeneous nearest-neighbor free Z3、每个 real R>=1、full Gaussian 源、两个原 ordered source priors、原有源第一整数流与真空第二整数流，以及原 ordinary completed pool E（包括查询零边端点）。K 是完整 raw-root record 的根，记录含四个 marks、两个内部完整整数数组与完整零 cut。保留原 RPF density j、实际允许的旧 parity mask，以及固定 uniform j<=B；没有新 retained selector 或重归一化 selected law。

记 p=tanh²(beta_c)、eta=1-exp(-2 beta_c)、X=W_E/lambda、kappa²=lambda²/V、a=a_R(K) 为原 OCP true source-weighted cut-edge load。对 complete-record measurable 的分析事件 A，四个量为
\[
 \mu_R(A)=E_P[jX1_A],\qquad \nu_R(A)=E_P[j1_A],
 \quad \mathcal C_R(A)=\frac2V E_{\bar P}[jX\mathfrak M_K1_A],
 \quad \mathcal S_R(A)=E_P[jX\Psi_R(K)1_A].
\]
这些是未归一化原积分；bar P 是附加实际物理颜色、硬币和 first-spin signs 的原 kernel extension。j、X、A 的 base marginal 没变。A 只分割原积分，不成为已支付保留质量的新筛选。

旧 OCP 的低负载界仍为 C_R(a<=L)<=eta² B kappa² L²/(4p) 与 S_R(a<=L)<=B kappa² L²/p。沿已假设的原 collapse family 才使用 kappa²<=C_amp delta；该批不建立 family 存在。

真正新增的 OHT 转换保留同一原耦合：原外部 raw currents/colors/coins 构成的 hole graph 在允许经过 K 的路径前，是 full augmented graph 的对应限制。通过 K 连接的 exterior fragments 全在一个 full augmented component 中，故 2 mathfrak M_K/V<=rho，其中 rho=V^{-1} sum_D W_D² 是 full field 量。

GRM/CMU 的已有 marginal 用在未选择的完整物理场：E_barP rho⁴=E_vac rho⁵<=120；另有 E_P X²<=2/p²、E_P X⁴<=188/p⁴。它不是给定 K 的 moment，不是 hole-only rho，也不是 hidden-current density。jX 在该场边缘转移后，才进入仍保留所有依赖的原联合期望。

OHT5–6 的实际结论是
\[
 \mathcal C_R(A)^2\le \frac{B\sqrt{240}}p\,\mu_R(A),\qquad
 \mathcal C_R(A)^2\le \frac{B\sqrt{22560}}{p^2}\,\nu_R(A)
 \le \frac{B^2\sqrt{22560}}{p^2}\,P_R(A).
\]
其中 22560=188 times 120。本文只转述已审合同，不另立新证明。固定 uniform B 正在这些代价中出现；B=0 时所选量为零，后续除 B 仅限 B>0。

设 d=[C_R(whole)-eta² B kappa² L²/(4p)]_+。OHT7 给出 mu_R(a>L)>=p d²/(B sqrt240)、nu_R(a>L)>=p² d²/(B sqrt22560)、P_R(a>L)>=p² d²/(B² sqrt22560)。若假设 liminf C_R>=c_*>0，且 delta_R L_R²→0，则三个 liminf 下界用 c_*² 代替 d²。先固定原 family、B、模型常数，再取任意这样的 deterministic cutoff；没有建立正 floor。

旧 OWC/OCP 的单向 S_R(A)<=4 C_R(A)/eta² 允许把假设的 spread floor 转为相应 coalescence floor；没有反向等价。OHT10 则在 kappa²→0 及 mu、nu 或 P 任一种原 load tightness 假设下推出 C_R,S_R→0，顺序为先固定 L、再 R→∞、最后 L→∞。tightness 仍未支付；这里没有 full J 的上界。

OHT11 使用真正 free hole H 上的 T_K=sum_{e in cut K} sigma_{u_e} 与 Q_H=E_H T_K²，保留相同 exterior endpoint 的 cut-edge multiplicity。E_H[M_H T_K]=lambda a，因而 kappa² a²<= (E_H M_H²/V)Q_H<=Q_H。把它代进旧 load-square 上界，会留下未控 E[jX Q_H] 并失去显式小 kappa²；已有 Gaussian 加权 root/pool moments 不自动是该 unit-cut energy 的 tail estimate。该来源未构造真实 Z3 反例。

## 4. OHT2 / DSS 的真实内容与未闭合边界

OHT2 全120 LF、全部 OHT12–20 已实际读完，只作为未采用来源。固定真正有限 complete K 与 H，定义 Z_K(t)=E_H exp(t beta T_K)、m_K(t)=E_H[M_H exp(t beta T_K)]/Z_K(t)。t=1 是固定自旋 pin K plus 的 cavity 比较；正文明确该 spin conditioning 不等于完整整数流记录的条件律，m_K 不是原物理响应或新 observer。

该未审稿使用 DSS covariance contraction 加 FKG 得到 0<=m'_K(t)<=beta lambda a；因此 m_K(t)<=t beta lambda a 的方向不能靠 m 上界变成 a 上界。其另一个比较保留 (log Z)''<=beta² Q_H、Z<=exp(t² beta² Q_H/2)，再结合零场非负 GKS 系数，写出
\[
 t\beta\lambda a\,e^{-t^2\beta^2Q_H/2}\le m_K(t)\le t\beta\lambda a,
 \qquad
 \frac{m_K(1)}{\beta\lambda}\le a\le
 \sqrt e\,\frac{m_K(1)}{\lambda}\max\{\beta^{-1},\sqrt{Q_H}\}.
\]
以上是该作者未审正文的实际声明，不是本文给它的通过票。空 cut 直接全零，不使用 Q_H 倒数。

OHT19 把 mu(a>L) 限于 mu(Q_H>q) 加一个 m_K(1)/lambda 的尾；两项都未支付。OHT20 是固定 R,K 的 mixed-hole cumulant 小场展开；正文明确不能以原 global Gaussian Binder deficit 免费控制增长随机根下的 mixed cumulant 或余项。degree bound 只给 a<=|cut K|<=6|K|，不能把 W_K/lambda 当成无权 |K|；固定根 pinning 的有限能量概率下界依赖 |K|，也不是 uniform 代价。

DSS note 的源是 Ding–Song–Sun, A New Correlation Inequality for Ising models with external fields, arXiv:2107.09243v3，https://arxiv.org/html/2107.09243v3 。note 声明原作者读取 model(1.1)、Theorem1.1 statement、Corollary1.3 equation(1.4)及 Section3 的两条 corollary derivation、Remark1.4；不宣称全论文或 Theorem1.1 全证明读域。本文只完整读了这7 LF note，没有打开原论文；不继承作者的 web 读域。严格次临界 mixing 结论没有被移用至 beta_c。

所以即便考虑 OHT2 的正文声明，它暴露的是 Q_H 与 pinned-spin 尾及真实 conditioning 比较的费用；它没有给一个已闭合的无 cap score→mass/probability 合同。其所写 mu 仍沿用 checkpoint1 的原有限 measure，未把固定 B 类正式扩展为统一 j<=xi 类。

## 5. 形成、角色、来源沿用与执行边界

OHT 新证明作者是 /root/two_terminal_review；整篇 reviewer 是 /root/noncollision_response_review，后者也是 OCP 源作者及另一 HLC investigator。报告明确非主题盲审，但未贡献待审 OHT 新推导或修补。review 对完整 OHT1–11、全部未编号内容和27 LF clarification 的九组请求给一次 whole scoped PASS，0 必改、阻塞、补证明；实际作者于 2026-10-13T02:03:39.751530+00:00 接受，saved closure 02:04:06.409668。作者接受与 root 接收均增加0票，本文也增加0票。

OHT1 形成账保留交审前一处 +5 bytes/0 LF 的乘号显示澄清，成为最终11500 B/142 LF body；review 后续自身43 bytes措辞及 ledger LF 计数校正也被真实接受披露。这些是来源记录的历史，不是本 actor 重新执行了逆向恢复；没有将来源曾运行的 metadata helper 作为自己的执行。所有 source 声明的哈希与检查数仅按其作者归属保留。

OHT 的四个直接旧源为 OCP main192 / review180，GRM main178 / review305。其 native identities 分别是 9ca76e2232f1c135177c2d672908a1c279157425、ae157de99c3db004f94adfa98c7a0480909110a2、54a50b7418bf472d3efdad2e2c4301f8568031ea、8873053ebe15882f6c3db3462b84375885522f10。对应本人已有完整同身份读域保留；OCP 最近的完整固定来源确认在纯准备 blob ad69bc42eacaea82432b18bec693c75b4ad456ed，GRM 则属于本人此前 all-real preparation / SPL 审查实际读域。本次不把 OHT 作者或 reviewer 的源读取改写为自己的 fresh rereading，不递归展开 CMU/OM/AM59/RPF 的所有祖先。

本次实际 source bodies 和 GET 结果保留在 V8。一次组合正文显示被外层截断后，只将实际完整显示的部分计入；requests、formation、root reception 随后分别无截断完整读回，闭合表列读域。后续一次过大的 work 目录元数据重显示也被截断；它不计为数学读取，随后只输出已取目录的必要 name/sha/type 行。没有由目录名称推定新 theorem。

只有 GitHub readonly GET、V8 自写的字符串比较/换行计数/有限 JSON 解析与展示、clock 读取；零本地命令、零数学程序、零 received helper 执行/导入/改编、零远端写入。没有读取 AGENTS2 或被禁止的 live 数学目录。本篇是单份有限来源报告，V8 完整保存并回读后交 root；尚无本地文件冻结或本 agent 原生 blob 写入，后续由 root 原样保存才可另记载体身份。

本次已闭合的是固定 B 的 OHT 来源接收。未支付的无 cap 转换、真实 high-load tightness、正原 J/family 存在、自适应累计费用和完整三维非高斯共形极限，均不在该接收中被宣布完成。
