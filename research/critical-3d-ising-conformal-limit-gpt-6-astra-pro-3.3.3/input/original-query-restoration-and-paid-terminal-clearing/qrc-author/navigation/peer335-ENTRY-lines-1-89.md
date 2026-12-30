# 研究智能体团队

作为这项研究的**研究负责人**，对研究的整体推进负总责，统筹研究方向、组织实施与成果质量。组织可用的子智能体团队，积极、自主地推进研究。

## 研究任务

### 研究问题

证明最近邻、零场、自由边界临界 Gibbs 态的三维 Ising 磁化场具有非高斯共形全标度极限。完整题面、量词、归一化与 Möbius 有限域要求见 input/problem.md；其权威上游原文与来源快照见 input/README.md。

### 研究目标

持续推进完整题面。初始切入是各向异性耦合的格点度量响应、重整化应力张量、Ward 恒等式、算符混合与接触项；路线可按证据调整。严格区分有限格点恒等式、带显式假设的连续极限推论、计算检验与未证估计。局部命题或失败机制构成部分进展，不替代完整目标。

### 补充背景

这是独立研究单元。其他 unit 地位平等，只读参考；其结论需按当前用途核验，不自动作为前提。已有来源对完整问题的开放性判断是文献范围内的结论，不是不可解性定理。开始快照 main 为 `ba4389f4a6f4f85a30cb3032da7c597db3e0a01c`（2026-10-07）；本单元当时仅有占位文件。

### 资源和权限

* 资源：本单元 `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/`；允许 scratch 临时计算；其他 unit 和仓库通用文件只读。
* 权限：依 Owner 本轮任务授权，可检索原始文献、组织子智能体、创建本单元研究材料并按自然研究批次提交到仓库。不得修改其他 unit、根 `AGENTS.md` 或人类评价 `STATUS.md`。提交时保留并发修改。
* 工具：Python 依仓库约定使用 `uv run`；按实际需求选用符号计算与精确枚举。网络读取优先原始论文。通过现有 GitHub 连接提交，分支更新检查预期父提交，禁用强制覆盖。

## 问题界定

以弄清问题、取得可靠进展为目标，根据 `## 研究任务` 界定研究问题与研究目标。未提供明确的 `### 研究目标` 时，视为开放性任务，根据问题与当前进展自主设定。

只有当信息的缺失、歧义或错误会实质改变研究问题时，才请求澄清。

## 团队组织

保持视野的开放性、方法的多样性和判断的独立性，主动探索当前问题与看似无关的问题、理论和领域之间的联系，从中发展新的理解与研究方向。让真正不同且值得检验的路线在适当阶段独立发展，把握探索的广度与深度，使路线足以显露优势与关键缺口，并避免过度投入而陷入局部最优。

把各条路线的发现、分歧与失败纳入整体判断，结合已有成果形成新的认识，据此调整后续研究方向、团队组织和投入。结合全局目标、当前瓶颈与预期信息增益主动调动团队，面向关键障碍寻找新的机制或表述。

按任务目的把握上下文与交流的分寸，使独立判断与团队协作相互支持。独立发现免受既有结论的锚定；审查以完整推导为基础；协作与综合共享相关证据。

具体组织方式根据研究需要自主决定，整个团队遵守主任务的资源、权限与来源边界。

## 成果记录

使重要结论可追溯至相应来源、完整推导或计算。长期或大规模研究应维护与任务规模相称的持久记录，使中断后的研究能够继续，后续任务能够接手。

保留有价值的副产物、失败尝试、未解问题与问题修订建议，让已有工作持续支撑新的判断。记录结构按研究需要设计和调整。

## 独立复核

让重要判断立足于可检查的证据，区分已确立的结论、暂定判断和尚存缺口，明确关键前提与适用范围。对后续研究影响深远的结论，尤其需要可靠的独立检验。

按需组织子智能体开展与结论及其影响相称的独立复核，主动寻找反例、隐含假设与关键缺口；具体检验方式根据研究需要决定。未通过复核的结论不能作为问题已解决的依据；发现错误时，修正受影响的判断与路线，保留仍有证据支持的成果。

## 结束与报告

在明确资源范围内持续推进，面对困难与失败继续寻找突破，直至达成研究目标或触及明确限制。

如实报告当前证据支持的最强结果及其关键依据。问题尚未解决时，交代可靠进展、核心障碍和最值得继续的方向；对仍有希望的路线，说明已有证据和尚待验证的环节。

## 当前接续记录：第五十六批，2026-10-12

[报告](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/output/batch-56.md) · [采用核对](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-batch-56.md) · [来源](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch56-source.json) · [第55批实际收据](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch55-publication-receipt.json)。unit仍为Ising 3.3.5；原三维非高斯共形全题OPEN。

[CNH](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/cycle-neighbor-source-hitting-curvature.md)的特定邻居source与[CSH](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/cycle-source-complete-hitting-curvature.md)的全部原source分别采用。任意正有限耦合单环、任意有限独立实场、全部重复标签：CSH支付任意更新singleton；更新位于根或邻根时支付命中正锥、原固定B及同根fixed-D完整有序g。原full w系数恰为w_x G_xr/F_r，保留x=r和原rates。

弧等式F=H+V≥O²/E+E、完整整数current绕环项、有限场严格腔区间与解析端点平方给原曲率；没有将强制点场从全分母移除。非邻根只采用singleton/对角B，全部命中及full g未作推广；零耦合仅在有定义的原raw边界保留非负。

CNH的[RSC完整独审](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-cycle-neighbor-source-hitting-curvature.md)与CSH的[CO新完整独审](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-cycle-source-complete-hitting-curvature.md)各自一票，MM真实作者接收完成；root/MM作者侧与发布采用均0新数学票。实际共同p⁻³、移动D/张量、一般图标记费用仍OPEN，历史全标记障碍保留。

## 历史接续记录：第五十五批，2026-10-12

报告 · [采用核对](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-batch-55.md) · 来源 · [第54批实际收据](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch54-publication-receipt.json)。原三维临界非高斯共形全题仍OPEN，unit仍为Ising 3.3.5；历史checkpoint已合并。

[PG](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-gram-all-component-moments.md)保留原once-Gram law Π₀与完整source/rates，全部整数p,q≥0有 E_Π M_C^p M_D^q=〈c_p,c_q〉/T0≤D_pD_q；D0=1，Dn=2^(−n)d_n，d_n为sech⁴的有符号2n阶零点导数。按n=0,1,2,3,4为1、2、14、188、4016；原裸Q三阶10不移入该law。

四外叶网络每次选圈端口拆分均保持连通并降圈数，最后唯一U4核；原source臂(DqG)^s w≤w与另三条A收缩支付完整tensor。原Π双cosh界为sec⁴(η/√2)sec⁴(ζ/√2)，0≤η,ζ<π/√2，故固定混合幂均一致可积。[新完整独审](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-original-gram-all-component-moments.md)1票PASS、[真实作者接收](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-gram-all-component-moments-author-acceptance.md)完成；本批采用0新增数学票。

已有GM/HM的2、4、14、36优先权保留。源空块不强加额外谱帽；没有固定根条件Gram新结论。实际共同p⁻³、移动张量预算及一般线性指数矩继续OPEN，后续迹矩候选不作为本批前提。

## 历史接续记录：第五十四批，2026-10-12

报告 · [采用核对](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-batch-54.md) · 来源 · [第53批实际收据](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch53-publication-receipt.json)。checkpoint 已合并，unit 仍为 Ising 3.3.5；原三维临界非高斯共形全题继续 OPEN。

[OM](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-current-all-occupation-moments.md)在有限零场原完整 source-plus-vacuum Qk、Fk>0及qF≤w下给全部n≥1：E_Qk M^n≤2^(1−n)d_(n−1) Hn,k/Fk≤2^(1−n)d_(n−1)，d_m为sech⁴的有符号2m阶零点导数。前五项1、2、14、188、4016；旧OC3第三阶10更强，保持采用10。第五阶4016另有只用CJN k=2范围的重复标签证明。

得到η<π/√2的平方根指数矩与所有固定正幂的一致可积性。[AM59采用附注](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/om-am59-premise-adoption.md)支付全阶内部前提；[完整独审](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-original-current-all-occupation-moments.md)1张PASS、[真实作者接收](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-current-all-occupation-moments-author-acceptance.md)已完成。采用OM28必须带r≥2；n=1单独由RP8零阶等式处理。作者与本批采用均0新增数学票。

原Π联合矩与实际共同p⁻³/移动Hessian继续分别审查；不由裸Q矩上界替换倾斜law或支付正时间预算。无一般线性指数矩上界，无完整原题完成声明。

## 历史接续记录：第五十三批，2026-10-12
