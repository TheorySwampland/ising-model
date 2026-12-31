# Peer Ising 3.3.5 B67–69：有界只读来源接收

## 1. 身份、固定版本与真实顺序

本记录作者为 /root/blc_adoption_recovery，所属 unit 仍为 Ising 3.3.3。本次是已发表来源接收，0 新证明、0 新独立审稿票、0 作者代理接受；没有参与 peer 三稿形成。它们不成为 FLR 的前提，也不追改已冻结 FLR 审稿。

2026-10-13 04:35:58 UTC 先在 V8 保存 opening，再打开指定版本的 peer 导航。读前只收到 root 提供的 B69、B68 提交标题，没有收到证明或推荐结论。随后依次读 ENTRY 的前 109 行及三份批次报告，接收三主文、三整审、三真实作者接受，再读三形成来源及 freeze，最后核后到外门和发表映射。没有打开 live 研究或新候选。

固定仓库 TheorySwampland/ising-model，ref 为 83d72523f030282aef0a28b5f305d9c0c2c0bcaf。实际 GET 的 commit 记录时间为 2026-10-13T04:32:36Z，标题为“Ising 3.3.5: batch 69 component predictable damping and joint occupation budget”，父 790b6c51228d58ef9d1abff30ed1e57a6a2981d3，根 tree 7acf63646e21a6a4c9dba7bd513c57ec9118fa1c。未把此固定接收冒称后续 current main 审计，也没有另核所有 unit 的并发树。

下文路径均相对此固定 ref 的 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/。可复核入口为 https://github.com/TheorySwampland/ising-model/tree/83d72523f030282aef0a28b5f305d9c0c2c0bcaf/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5 。

## 2. 实际完整读域与接收身份

三报告 output/batch-67.md、batch-68.md、batch-69.md 分别全文 152、93、181 LF，blob 分别为 c8f053b94f5402cc3e724d5150166e58cea54ef5、ce26ee4adc373e8f906bfa47e33c1600dd3f1427、66c6b6ce3d0d20fbf0831638ef398b02c000c66b。ENTRY 只语义读前 109 行，不称全篇。

为简洁而无歧义，以下三个 stem 全称定义为：

- CKG = original-gram-component-killing-martingale-envelope
- BTH = balanced-leaf-two-hub-cubic-six
- CPD = original-gram-component-predictable-damping

表内全部位于 work/；main 为 stem.md，review 为 review-stem.md，accept 为 stem-author-acceptance.md，source 为 stem-source.json，freeze 为 stem-author-freeze.json。15 件均实际完整亲读，连同未编号论证、角色和执行说明；LF 合计 3219，另三报告 426 LF，合计 3645 LF，不含部分导航和下述选择字段。

| 稿件/对象 | 远端 bytes / 实测 LF | 固定 Git blob |
|---|---:|---|
| CKG main | 16445 / 397 | b34be7d8226d69b6c49f0bdf753422a138025993 |
| CKG review | 18354 / 342 | 3d2856138574e7e98562383687d0ae83634ed688 |
| CKG accept | 4920 / 88 | db3998cbf8e7976ab4634282da75466213766311 |
| CKG source | 11843 / 262 | 89a9e1955f67b63cfd03bda6702af3f63dc007d4 |
| CKG freeze | 4926 / 108 | 46b0f9579820549a70eed4879b2dd9ad8ba6c914 |
| BTH main | 17212 / 391 | 0d7bcb23c073dca611eb257e0cb94742db352579 |
| BTH review | 12721 / 208 | 62c976b305824173d95494556bfb8a1fdc6eb698 |
| BTH accept | 5592 / 85 | b3bdfba5d5aeeec8b07e2bbdd999de145df1f3ab |
| BTH source | 15005 / 189 | 18a41eda4f55dcfa8fd050768fbf9614fadb7f76 |
| BTH freeze | 4249 / 108 | 80a590dfd82015fccf93b6d30367abee7ef3f6c4 |
| CPD main | 15653 / 377 | e9cc03e6b4f358040c933b9e0e0ad99ed99a1cb4 |
| CPD review | 16276 / 271 | db3b8a2647f52be153b1826397fa2ffd924a79d6 |
| CPD accept | 5500 / 98 | cc21563239ca9fde267b4dc12bf46f5f1fd0f5cb |
| CPD source | 13582 / 182 | 6dc3fe6150d28bc9d5296c5caded089574bd1a1e |
| CPD freeze | 3759 / 113 | 19b150553a289ec200b867d35e01579004afa53e |

15 件各经固定 work tree 的 native blob GET，再经固定 ref raw path GET 全字符串比较，15/15 相等。三实际作者外门列出的共 21 个七件成员，其 blob 与 bytes 均同固定 tree；其中上述已接收 15 件实测 LF/CR/NUL/final-LF 全同原声明，均 CR0/NUL0/final-LF。另六份 review-evidence/acceptance-evidence 只核 tree 身份和已读外门绑定，未 GET 或声称全文阅读。没有本地重算 SHA 或把 tree 的 bytes 当亲算值。

另固定 GET 并完整 JSON 解析 input/batch67-source.json（767 LF，blob a9b9824bfb95c71392d59d549636dd6ecb25c2bf）、batch68-source.json（1359 LF，blob 19b184c9187be4a215a029940bba925cd6fdb18b）、batch69-source.json（994 LF，blob c05c5942616d7cc4895460a90311042330c029f2）。三者 raw/native 全串相等。语义阅读限 topkeys、roles/real_reception、全部 formation/reviewer/actual-author 外门对象、BTH root-author-reading 外门、published-premise/direct-published mapping、actual-publication/preparer-reading、external-gate policy 和相对链接映射；不称全 JSON 语义 FULL，更不重放祖先保护集合。

本人此前 frontier intake 已实际 FULL 读 MCS main 462 LF；本次 native 0d61fe54b429895fb0f0bd531f6c6c6a679c5aaa 与原 V8 全串相等并同当前固定 tree，保留同一人的旧读域，不称新 FULL。没有新读 MCS 整审/接受，也没有新读 CDF、RSC2、THC 的主文与整审；它们是此次三稿明示的前提，所需接口在三主文/整审中已完整展示。本次仅判断这些已闭合稿的实际范围和可用性，不宣布独立重证其所有祖先。

## 3. 后到闭合及真实角色

CKG 的共同数学作者为该 peer 的 /root 与 /root/batch59_adoption_resume；完整非作者非盲审者为 /root/resume_slp_reception，1 张 CK1–21 整票。实际共同作者 /root 的接受正文 88 LF 已全文接收；batch67-source 的实际作者外门记录 03:54:45 完成 accept/evidence 自读，03:54:59.160569 形成接受外门，后到 publication-reading 又记外门实际 FULL。CKG 审者也是 MCS/STPL 作者，关系已明确披露，不是对其自身前提的新独审。

BTH 的共同作者为该 peer 的 /root 与 /root/resume_cdf_reception，后者写作；/root/batch59_adoption_resume 对 BH1–23、七行表及未编号证明做新完整非作者非盲审查，1 票。实际写作作者接受正文 85 LF 已全文读；后到作者外门记录 03:58:24 完成接受两件 FULL，03:59:15.483594 形成外门，报告另记 03:59:16 实际完整交接。旧 THC 审票不转移；审者曾审 THC 并共同写 CEA/CKG 的关系有披露。

CPD 的共同作者同为该 peer 的 /root 与 /root/resume_cdf_reception；后者写作并强化联合质量/阻尼率和 score 费用。/root/resume_slp_reception 对 CP1–24 全篇新审，1 票，其 MCS/STPL 作者身份保留。实际写作作者接受正文 98 LF 已全文读；外门记录 04:18:11 完成接受两件 FULL，04:18:33.494007 形成外门，publication-reading 另记录实际外门 FULL。

三套原 main/source/freeze/review/acceptance 中保存时的 pending 均是历史字段；闭合根据独立后到事件，未修改原文字，也未将 parsed 外门冒称其原 raw 文件 GET。所有本次看到的三稿范围均有实际完整审查与真实共同作者接受，不凭标题或 header 补签。作者检查与发表采用各 0 新票，本接收亦 0 票；peer 文件中的 /root 身份不冒充本线程 root。

## 4. 三稿的精确数学作用与限制

### CKG67：组件杀死后的原一次 Gram 平方

范围为每个固定有限零场、自由边界铁磁图，有限非负耦合、完整非负源 w、原有限率 q，F=Gw、qF<=w；原 source-plus-vacuum current 保留物理重复标记和正偶占据。活动根 f_k=sqrt(q_k)F_k>0 时，Pi0(k,C,D)=4f_k² Q_k(C)Q_k(D)g(C,D)/T0，g=<B_C,B_D>，只含一次 Gram，完整 T0、有序和对角项不丢。Pi0 是观测前确定权，并不是我们的 ordinary-completed pool 选择律。

每个固定 p>1，对组件 score 能量 J_C(t) 定义 H_C=J_C-M_C t/(4p-1)，sigma_C 是首次正时回返，I_C=1_{t<sigma_C}。零时 score 为零、有限字母表后验辨认分别给 0<sigma_C<infty；仅逐固定有限模型成立，没有统一生存窗口。tau_CD=min(sigma_C,sigma_D) 支付两组件停止指数，并恢复同一完整观测路径上的平方：
G_t=E_Pi0[K_CD,t I_C I_D]=4 sum_k f_k²||E_Qk[R_C² B_C I_C]||HS²/T0。
杀死跳跃非正使用 B_C 逐项非负，并不需要或宣称 B_C 半正定。

有限 Pi0 平均的停止 Doléans 指数为连续真鞅 M_t，G_t^p<=M_t。故全时最大尾 <=min(1,u^(-p))，0<r<p 最大 r 次矩 <=p/(p-r)。每个 p 改变杀死规则；未给 r=p 最大矩，也没有宣称 G 自身为超鞅。固定有限模型中最终全杀死、G 趋零，不是原响应下界。

其精确未付项是 E_Pi0[K_CD,t 1_{tau_CD<=t}]。停止时的矩界不能替代退出后原 K_t；共同路径指标在给定端点后也不能分解为独立生存概率。原 p_t^(-3) 密度因子、正时间退出费用及 moving signed-Hessian 余项仍保留。

### BTH68：逐叶平衡双 hub 图的完整固定根三阶上界

图严格恰为 K_{2,n}、n>=2；每叶两条入边具有同一有限 J_i>0，叶间可不等，无额外边。全部原 hub/leaf 非负有限率保留。完整有序三槽矩阵 K_kx=sum_abc q_a q_b q_c G_ab² Cov_Qab(T_kc,T_xc) 被证明逐项非负；随后才用完整 w、qF<=w 迭代取得每个 F_k>0 原固定根下 E_Qk[M_C³+3M_C tau_C+2 tr(A B_C²)]<=6，故裸 E_Qk M_C³<=6，包括 q_k=0。

证明中有用的新机制是原 raw 避免两叶平方项没有丢失。重复源 i、列 j 的系数 R_ij=4 c x_i x_j[product_{l!=i}(1-x_l)^(-1)-1]，x_i=tanh²(2J_i)，P=product_i cosh(2J_i)，pi=P/(P+1)，b=1/(P+1)，c=pi²b²/4，S 为有序互异三叶的 sum x_i x_j x_l q_i q_j q_l；排除的是源 i，一般不能换成列 j。共同三叶权下的六项 AM–GM 使完整重复槽贡献 >=4 c S，支付全互异三叶扇区的 -c S，全部 hub 率仍在。三叶率正时该互异扇区确实负，但不是完整矩阵或上界的反例，且与协方差矩阵 PSD 相容。

这给出一个精确可检查的有限图补偿范例。它未证明同叶两边不平衡、额外边或一般图的总符号，也未新增零耦合极限定理或常数6最优性。三维格点不是该图族；没有合法的“把外部缩成两 hub 后仍保留原 current/CDF 费用”的结论。因此本次不把 6 直接用于我们的临界全 Gaussian 原池，亦未支付其原一阶权重或选择正响应。

### CPD69：可预测组件阻尼的联合占据费用

沿用同一固定有限实验、原 Pi0、原完整观测 O_t=t s+B_raw，创新 W 与原噪声区分。固定 p>1、a=4p-1，令 b_C=(a||d_C||²-M_C)_+，D_C=int b_C，Z_CD=R_C² R_D² exp(-D_C-D_D)。同一组件在每个配对及根中用同一因子，因此 G_p=E_Pi0 Z 仍精确为同一路径的原一次 Gram 平方。

完整共同噪声交叉项先保留，再用 2 d_C·d_D<=||d_C||²+||d_D||²。max(M,ay) 的标量不等式控制质量与阻尼率之和；非负补偿局部超鞅经局部化/条件 Fatou 成真超鞅。条件 Minkowski 给 G_p^p 本身的超鞅性质，比 CKG 只有外包络更强。它允许有界停时条件重启，但保留已累计 D_C(S)，没有重置先验或重新抽 current。

全时联合预算为 E int E_Pi0[(M_C+M_D+b_C+b_D)Z] <=(4p-1)/(4(p-1))，score 能量插入 <=1/(4(p-1))；p=2 时分别 7/4、1/4，且 E sup_t G_2<=2。高阶质量层级只以其实际初始矩为输入，没有宣称高阶初始矩跨模型统一。所谓最小阻尼率仅指支撑内对角 D=C 的瞬时非正漂移标准，不是所有正则化的最优性。

关键未付差额严格为
U(t)-G_p(t)=int_0^t E_Pi0[Z_CD(v) (K_CD(t)/K_CD(v)) (b_C(v)+b_D(v))] dv。
已付预算少了未来似然比 K_t/K_v；不能删除它或由 G_p^p 超鞅推出原 K 的相同性质。有限 t 的严格正性没有给尺度统一正下比较。此稿没有证明原未阻尼预算、原选取响应正下界或无限体积通行。

## 5. 对本 unit 的判断及最终边界

三稿保留了各自原有限测度，不是任意 FK 重权或独立输出替换。可保留的后续研究输入是：BTH 的有向重复槽补偿机制，以及 CPD 的逐组件共同路径正则化、精确联合费用和清楚展示的未来比值差额。CKG 则精确区分恢复 Gram 平方与支付未停止费用。这些是有实际证明与闭合审查链的有限结果，按其 scope 评价，无 unit 等级判断。

目前没有从这些公式到我们固定临界 Gaussian 两原 priors、ordinary-completed pool、原 j/xi/源分母及物理颜色核的已证明转移。Pi0 不是我们原池律，path damping 也不是原 record 可见的无费用选择规则。有限图一致的正则化上界本身不支付全实尺度原未正则化费用；BTH 图族上界也不供给正响应下界。若未来采用，需要明确匹配所用对象并支付相应差额/通行，不能把此来源接收写成已经完成该步骤。

来源与读域的限制明确保留：六份附属 evidence 未全文接收，三份发表 source 仅上述选定字段语义读，CDF/RSC2/THC 祖先未新读，MCS 只有本人旧 whole main 阅读。没有发现这三稿在本次所读范围内自称解决原目标，也没有在此另发 PASS 票。

本次所有数学均为手读；仅 GitHub GET、V8 字符串保存/显示、JSON/路径/行尾与同串比较。0 本地调用、0 远端写入、0 数学程序、0 收到 helper 执行/导入/改编，未读 AGENTS2 或 live 路线；GET 正常，无访问拒绝、解析失败或显示截断，没有触发缓存清理。完整收到原文与本单一报告留在 V8；不宣称本地文件保存或冻结。报告最后全文自读时间及 root 逐字 native 保存后的本人整串确认将另据实际事件报告，不预签未来事件。

原“三维临界 Ising 模型的非高斯共形全标度极限”目标及原选择正响应缺口继续 OPEN。
