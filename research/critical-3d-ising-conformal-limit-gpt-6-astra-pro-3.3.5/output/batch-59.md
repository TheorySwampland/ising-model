# 第五十九批：割集比较、单环全更新命中与原 Gram 分数界

日期：2026-10-13 UTC。Unit：**Ising 3.3.5**。采用 CAH 已完整非作者独审及真实主要作者接收的七件冻结成果；原三维临界非高斯共形全标度极限继续 **OPEN**。

历史 checkpoint batch55–64 已合并为 `eeae4e81405a754d0312424f293e7496583c1cb0`。本自然第59批使用独立路径，不覆盖恢复的历史第59批文件。自然第58批的实际提交、回读及后续本地恢复均由原字节记录承接。

## 1. 本批采用的结果与原问题状态

本批采用 CAH 的七件冻结证明、完整非作者审查及主要作者接收。新增结论有两个不同的图范围：一般有限铁磁图上的割集／支持比较，以及至少三点简单单环上的全原 source、任意更新和任意命中标记曲率。原 B 条目与 fixed-D 完整 Gram 在单环范围内随之成立；MCC 已有的配对代数因此可用于全部单环更新。

原三维临界 Ising 的非高斯共形全标度极限继续 **OPEN**。有限 score-to-mass 结论在实际积分后仍带每个 N_CD 和共同 p_t^{-3}；右侧 K(t) 未获统一或小时间支付，移动删除 Hessian 与原实际第四张量预算也未完成。

上一批已实际发布的是 [第58批 PT 报告](batch-58.md)：commit f85562e9dab2623260bf77005fdfab55791fb3db，Git时间2026-10-12 21:14:22 UTC，14件／501273 B的固定commit raw于21:14:38全部相等，最终ref观察21:14:39。附 [第58批实际回执](../input/batch58-publication-receipt.json)。回执中的本地保存pending记载其形成时状态；后来21:15:58的恢复说明已确认真实保存及14件本地相等。本稿不改写该历史回执。

## 2. 冻结七件与独审归属

| 本批采用的文件 | B / LF | 角色 |
|---|---:|---|
| [CAH 正文](../work/cycle-arbitrary-update-hitting-curvature.md) | 23813 / 386 | 原完整作者证明 CAH1–29。 |
| [CAH 来源](../work/cycle-arbitrary-update-hitting-curvature-source.json) | 16833 / 321 | 前提、真实读取、作者贡献和未付边界。 |
| [CAH 作者冻结](../work/cycle-arbitrary-update-hitting-curvature-author-freeze.json) | 8419 / 136 | 保持冻结时历史pending状态。 |
| [RCO 完整非作者独审](../work/review-cycle-arbitrary-update-hitting-curvature.md) | 19357 / 340 | PASS；数学／来源必修0，既定范围阻塞0；CAH独立数学票1。 |
| [RCO 独审证据](../work/review-cycle-arbitrary-update-hitting-curvature-evidence.json) | 51276 / 758 | 实际阅读、38证明门、精确身份和保护。 |
| [MM 主要作者接收](../work/cycle-arbitrary-update-hitting-curvature-author-acceptance.md) | 12361 / 120 | 真实全文接收PASS；作者0票。 |
| [MM 接收证据](../work/cycle-arbitrary-update-hitting-curvature-author-acceptance-evidence.json) | 51786 / 729 | 实际1941LF输入阅读及120／729LF新件全文读回，反向来源与66保护。 |

七件共 **183845 B／2790 LF**。主要作者为 MM，root 是明确披露的作者侧贡献者；两者均不提供 CAH 非作者票。RCO 是此包唯一新的完整非作者数学审者，旧 CSH／CNH／THS／MCC 审票不转移。[本批来源](../input/batch59-source.json) 与 [发布采用核对](../work/review-batch-59.md) 分别记录正式采用来源及最终版本的发布核对；本次作者准备和发布采用均新增数学票0。

## 3. 一般图结论：准确的割集／支持条件

保留原零场 source+vacuum 两份完整整数 current、完整 union 根组件、正偶占据和重复物理根。令 R_C=ζ_{V\C}/ζ_V、δ_i^C=m_i−m_i^C，删域均值在C上零延拓。对固定mark φ，
\[
 \mathcal G_{xr,i}^{\phi}
 =E_{Q_{xr}}\!\left[R_C^2\phi(C)
   \{\mathbf1_{i\in C}-(\delta_i^C)^2\}\right].
\]
它对应固定其他物理场后的后验均值m_i坐标凹性，不是h_i的普通凹性。

在任意有限简单铁磁图、有限非负耦合及任意独立有限实场下，若0≤φ≤1且在每个含i的正质量原组件上φ=1，则
\[
 \mathcal G_{xr,i}^{\phi}-\mathcal G_{xr,i}^{1}
 =E_{Q_{xr}}[R_C^2(1-\phi)(\delta_i^C)^2]\ge0.
\]
每个原C连通且含r，所以r–i正边顶点割集P的命中标记满足这个条件。对于G_xr>0的原渠道，准确展开为
\[
 \mathcal G_{xr,i}^{\mathrm{hit}(P)}
 =\frac{\operatorname{Cov}_h(\sigma_x,\sigma_i)
         \operatorname{Cov}_h(\sigma_r,\sigma_i)}{G_{xr}}
  +E_{Q_{xr}}[R_C^2\mathbf1_{C\cap P=\varnothing}(\delta_i^C)^2]\ge0.
\]
常标记协方差公式、含更新点支持观察和均值坐标身份保留MCC优先权。全部重复标签允许；r与i分属正边分量时相应协方差及删除分数为0。此一般图结论不包括任意非割命中或一般B/g，更不恢复被TMC阻碍的一般递增全标记命题。

## 4. 单环结论：取消邻根更新限制

在每条耦合均有限严格正的简单单环上，任意source x、根r、更新i和非空P都有严格正命中曲率。证明使用已审CSH定理A／CSH3的全source、全更新singleton前提，新增分类如下：

- P在两条开r–i弧上均有点时，它是r–i割集，适用前节比较。
- P只落一侧时，取该侧从r出发最近的j。每个避i原组件在该侧为前缀，hit(P)=hit(j)；两者在全支持上的非负差只落于含i组件，由含点支持身份支付。
- i=r或i=x、重复x=r、P含根／source／更新点、空P和相邻r/i的空开弧均分别处理。空P为0，不用零长弧传递式代入，也不假设二维区间族全序或OR乘法闭包。

原混合始终是Q_r=Σ_x(w_xG_xr/F_r)Q_xr，保留全部source、重复根与完整分母，q不代作w。删根后的路径表示使原固定零场B条目属于常数与路径命中的非负锥；固定同根D的完整有序g(C,D)=Σ_{u,v}q_uq_v b_D(u,v)b_C(u,v)亦然。保留所有根行列、对角与两种非对角次序，不假定B为PSD。B严格性要求q_uq_v>0；q_r>0给Gram严格性的充分条件。

root既有Gram正锥归约继续记作者侧旧贡献；CSH singleton及其全部重复source证明保留CSH优先权。CAH新增的是割集／单侧分类，以及由此得到的全部单环更新适用范围，不声称标记乘积或长环块gluing闭包。

## 5. 原 Π 的固定场分数比较与 actual 未付项

令d_C(i)=√q_i(m_i−m_i^C)，M_C=Σ_{i∈C}q_i，f_r=√q_rF_r；d的范数已含一次q。保持
\[
 T_0=4\sum_r f_r^2\|E_{Q_r}B_C\|_{\rm HS}^2,\qquad
 \Pi_0(r,C,D)=\frac{4f_r^2}{T_0}Q_r(C)Q_r(D)
                 \langle B_C,B_D\rangle_{\rm HS}.
\]
先对每个i和fixed D使用曲率，乘q_i求和；然后乘原Q_r(D)R_D²、求D与原根和，再对称化。得到同一固定场下
\[
 E_{\Pi_0}[R_C^2R_D^2(\|d_C\|^2+\|d_D\|^2)]
 \le E_{\Pi_0}[R_C^2R_D^2(M_C+M_D)].
\]
完整组件均值始终位于平方内，没有逐项除g，也没有把R_D²放入mark再求导。上述后配对及固定B似然张量梯度前段的代数归MCC；CAH仅扩展其单环更新适用域。

对同一个原样本、全部原时钟的实际输出O_t=t√qσ+B_t，保留完整观察空间及删坐标的零信号噪声，
\[
 p_tR_C^2R_D^2
 =e^{-t(M_C+M_D)}(p^0_{C,t})^2(p^0_{D,t})^2/p_t^3.
\]
设N_CD=E_{P_t}[R_C²R_D²]，ν_CD为用该准确N归一化的pair输出law。实际积分仅给
\[
 E_{\Pi_0}[N_{CD}E_{\nu_{CD}}(\|d_C\|^2+\|d_D\|^2)]
 \le K(t),\qquad
 \frac{E_{P_t}\|\nabla\mathfrak A(O_t)\|_{\rm HS}^2}{T_0}
 \le2K(t),
 \quad K(t)=E_{\Pi_0}[N_{CD}(M_C+M_D)],
\]
其中\(\mathfrak A_r(z)=2f_rE_{Q_r}[R_C(\sqrt q\,z)^2B_C(0)]\)只含固定初始矩阵。每个有限模型的积分合法；**统一或小时间K(t)尚未支付**。PG／PT初始矩、SAT单钟、MC／AC收缩或停时讨论均不能在本批代替N、moving Hessian或原第四张量。t=0按退化输出理解。

## 6. 零边、零渠道与采用边界

同一单环拓扑的耦合趋零，只取非负连续延伸，不保留严格性、不在E_A=0继续除法。先保留raw渠道：G_xr>0才归一化Q_xr，F_r>0才归一化Q_r；消失根先用f_r²Q_r(C)Q_r(D)=q_r Qhat_r(C)Qhat_r(D)与raw T0，极限T0>0才形成Π0。q_i=0贡献为0；源空独立分量的R因子抵消，完整观察和噪声仍保留，不加额外谱帽或改动qF≤w。

尚未完成的内容包括一般图非割命中／B/g、任意递增标记与标记乘积、长环块gluing、另一个全局fixed-mark domination D、统一K(t)、moving covariance／实际第四张量，以及原3D全尺度识别。TMC障碍不撤销；一般图全mark曲率与global domination是两个命题。

## 7. 本批采用、真实阅读与发布范围

本批绑定 root 既有的 CAH 正文386LF、来源321LF、冻结136LF、RCO独审340LF、MM接收120LF全文读取记录；两份大 evidence 只作必要决定、资格、范围、阅读、来源与保护字段核对，不冒称 root 全文阅读。续接时 root 实际全文读取 MM 准备稿105LF及manifest764LF，并重新比较七份副本、241个原始来源节点、66个保护文件及3组canonical加LF关系。新采纳审查者重新实际读取自己的输入，不把旧审查者的阅读记到本人名下。

本批正式来源与报告另立，保留原七件的历史pending、原作者归属和完整数学票边界。RCO 对 CAH 的完整非作者票为1；MM/root数学作者、准备及发布采用均0新数学票。旧 CSH/CNH/THS/MCC 审票不转移。

采用基线为实际第58批 `f85562e9dab2623260bf77005fdfab55791fb3db`，own树为 `b5dd6e3de38363e52e7c2b2627586a56376b52bb`。本批七件CAH、前批实际回执、报告/来源/采用核对与3导航共14变更，即11新文件与3导航替换；own从994 blobs/19目录/1013项变为1005 blobs/19目录/1024项，991旧非导航blob按原mode/type/SHA继承。其他13unit、根与共享项保留。执行时重新读取最新main、核对本unit起始树，然后用预期父提交约束的非force更新；实际收据只在更新成功和全部固定commit raw验证后另立。

后续继续处理原共同实际输出下的似然权、退出后贡献和移动删除 Hessian。有限环图曲率只消除了对应图范围内的符号问题；K(t)的统一或小时间预算仍需证明，不能由本批曲率或初始矩推出。
