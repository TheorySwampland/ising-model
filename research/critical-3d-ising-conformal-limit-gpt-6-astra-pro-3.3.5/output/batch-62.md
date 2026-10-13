# 第六十二批：重复槽删除协方差与两个正观测率的固定根三阶界

日期：2026-10-13 UTC。Unit：**Ising 3.3.5**。原三维临界 Ising 非高斯共形全标度极限仍 **OPEN**。

## 1. 本批推进

保留避开两个标记点的原 raw 平方项，得到重复槽协方差的非负分解与精确条件协方差表示；在任意有限物理图上，对至多两个正观测率和原 qF≤w，支付每个 F_k>0 固定根的保留费用三阶上界6。

与CDF一般图的双源平均界和森林固定根界相比，本批放宽物理图为任意有限图，同时限制正观测率支持至多两个点。重复槽恒等式本身先于该观测支持限制、也先于适配成立。完整物理图、源与零率潜变量均保留，允许 q_k=0；一般三个互异槽、原高秩观测、Pi0 的实际 p⁻³/moving H、受限类常数6尖锐性及原三维全题仍 OPEN。

本批已取得 /root/resume_slp_reception 的1张新完整非作者 RSC2 数学票，并由真实数学共同作者 **/root/resume_cdf_reception** 实际接受。共同作者root、接收者和本批报告/采用核对均新增0张独立数学票；旧CDF票不转移。本次整理人 /root/batch59_adoption_resume 是发布编排与范围核对者，未补设第二轮数学独审。

## 2. 冻结七件与当前实际接收

七件 **232379 B / 2420 LF** 精确复制至work，旧稿的字节和历史pending均保留。[本批来源](../input/batch62-source.json)绑定全部身份、真实接收与审者外门、来源映射及发布集合；[采用核对](../work/review-batch-62.md)记录本次0票发布范围核验。

| 文件 | Bytes | LF |
|---|---:|---:|
| [repeated-slot-deletion-covariance-cubic-six.md](../work/repeated-slot-deletion-covariance-cubic-six.md) | 18096 | 437 |
| [repeated-slot-deletion-covariance-cubic-six-source.json](../work/repeated-slot-deletion-covariance-cubic-six-source.json) | 46488 | 371 |
| [repeated-slot-deletion-covariance-cubic-six-author-freeze.json](../work/repeated-slot-deletion-covariance-cubic-six-author-freeze.json) | 10305 | 201 |
| [review-repeated-slot-deletion-covariance-cubic-six.md](../work/review-repeated-slot-deletion-covariance-cubic-six.md) | 18375 | 383 |
| [review-repeated-slot-deletion-covariance-cubic-six-evidence.json](../work/review-repeated-slot-deletion-covariance-cubic-six-evidence.json) | 103168 | 492 |
| [repeated-slot-deletion-covariance-cubic-six-author-acceptance.md](../work/repeated-slot-deletion-covariance-cubic-six-author-acceptance.md) | 8209 | 141 |
| [repeated-slot-deletion-covariance-cubic-six-author-acceptance-evidence.json](../work/repeated-slot-deletion-covariance-cubic-six-author-acceptance-evidence.json) | 27738 | 395 |

独审正文383 LF、证据492 LF的实际最终全文读回由审者真实外门记录；接收正文141 LF、接收证据395 LF的实际最终全文读回由接收者真实外门记录。作者外门于2026-10-13 02:09:23.607995 UTC形成，接受者是resume_cdf_reception，不能误写为root代签。新来源嵌入这些外门的必要原字段及完整原文件身份，远端读者可以核对相邻七件与后续状态关系，不必访问scratch路径。

## 3. 接受的有限数学结论

模型为任意有限无自环图上的零场、自由边界、有限非负耦合 Ising 模型。
保留原整数 current 组件律、完整物理图、完整非负源 \(w\)，以及
全部零观测率潜变量。令 \(F=Gw\)，观测率 \(q\ge0\) 有限。
下面前两个恒等式先于适配成立；根界最后才假设原来的 \(qF\le w\)。
对删除组件 \(C\)，\(T^C\) 是删图两点相关在完整原顶点集上的零延拓，
\(\beta^C=G-T^C\)。记 \(D_q=\operatorname{diag}(q)\)、
\(A=D_q^{1/2}GD_q^{1/2}\)、\(B_C=D_q^{1/2}\beta^CD_q^{1/2}\)，
以及 \(M=\operatorname{tr}B_C\)、\(\tau=\operatorname{tr}B_C^2\)。

对不同 \(i,j\)，记 \(r=G_{ij}<1\)，\(D\sim Q_{ii}\)，
\(\mu_k=G_{kj}-rG_{ki}\)，\(\nu_k=G_{ki}-rG_{kj}\)，并定义
\[
L_{ij}(k,x)=\widehat{\mathbb E}_{kx}
\big[(\beta^C_{ij})^2\mathbf1_{\{i,j\notin C\}}\big].
\]
接受的重复槽和条件协方差恒等式为
\[
(1-r^2)\operatorname{Cov}_{Q_{ii}}(T^D_{kj},T^D_{xj})
=r^2\mu_k\mu_x+L_{ij}(k,x)\ge0,
\qquad
L_{ij}=(1-r^2)^2\operatorname{Cov}_{Q_{ii}}
\big((T^D_{kj})_k\mid j\notin D\big).
\]
\(L_{ij}=L_{ji}\) 逐项非负且半正定。有限全支持只给每份模型 \(r<1\)，
不提供随图或参数一致的 \(1-r^2\) 下界。

若正观测率支持至多含两个点 \(i,j\)，则原 CDF 三阶修正矩阵恰为
\[
\mathcal K(q)=\frac{q_iq_j}{1-r^2}
\left\{r^2[q_i\mu\mu^{\mathsf T}+q_j\nu\nu^{\mathsf T}]
+(q_i+q_j)L_{ij}\right\}.
\]
因此它逐项非负，完整原源满足 \((\mathcal K(q)w)_k\ge0\)。
将此送入 CDF 适配前的精确保留式，再用
\(GD_qF=G(qF)\le Gw=F\)，得到对每个 \(F_k>0\) 的原根
\[
\mathbb E_{Q_k}\left[M^3+3M\tau+2\operatorname{tr}(AB_C^2)\right]
\le6,
\qquad \mathbb E_{Q_k}M^3\le6.
\]
这里允许 \(q_k=0\)，未观测的根和其他潜变量仍属于完整原图。
\(F_k=0\) 时只保留 raw 关系，不定义归一化根界。
同点标记 \(i=j\)、\(r=0\)、零相关通道、重复根端点，以及缺少一个或
全部正率的情形，均按原零延拓或 raw 零项处理，不使用非法分母。

## 4. 为什么仍有缺口

重复源对的避开平方项使同一删除相关列的协方差逐项非负；条件协方差系数是(1−r²)²。逐项非负来自raw平方表示，PSD来自协方差矩阵，两者不能互相替代。两率有序三槽中只有(i,i,j)和(j,j,i)留下，不多乘3；完整源收缩后才使用qF≤w。

三个互异观测槽仍未由上述消元支付，不能把原高秩Gaussian观察投影成两个坐标，也不能删除零观测率潜变量。一般固定根总收缩符号、原Pi0完整Gram权、共同实际输出p_C²p_D²/p³、移动Hessian/score、正时间相对四阶预算和极限步骤仍未闭合。CDF的K₂,₃负单项不等于总收缩反例；旧WPT增长观测数路径族不证明本受限两率类的裸三阶常数6尖锐。

原律及命中恒等式归RP，保留三阶恒等式保留DE/OC3优先权；CDF的CF14/18与CF19–21提供本次明确前提。一般图双源平均、森林固定根及WPT下界不重新署为RSC2成果。原问题关于唯一全实网格分布极限、全部Schwartz联合矩、非高斯、OS/RP/clustering、分离点光滑性及含特殊共形变换的完整协变要求均保留。

## 5. 冻结相对链接的精确发布映射

独审形成目录是occupation_research/repeated_slot_followup；复制到work后，其中5处祖先/控制路径不能直接沿用。原冻结href一字不改，也不声称它们在远端自动有效；请使用下面的发布入口。前三个同目录RSC2链接继续有效。

| 冻结独审原href | 本unit中的实际发布入口 |
|---|---|
| repeated-slot-deletion-covariance-cubic-six.md | [work/repeated-slot-deletion-covariance-cubic-six.md](../work/repeated-slot-deletion-covariance-cubic-six.md) |
| repeated-slot-deletion-covariance-cubic-six-source.json | [work/repeated-slot-deletion-covariance-cubic-six-source.json](../work/repeated-slot-deletion-covariance-cubic-six-source.json) |
| repeated-slot-deletion-covariance-cubic-six-author-freeze.json | [work/repeated-slot-deletion-covariance-cubic-six-author-freeze.json](../work/repeated-slot-deletion-covariance-cubic-six-author-freeze.json) |
| ../cubic_forest_followup/original-current-cubic-deletion-and-forest.md | [work/original-current-cubic-deletion-and-forest.md](../work/original-current-cubic-deletion-and-forest.md) |
| ../../batch61/author-acceptance-final-gate.json | [input/batch62-source.json](../input/batch62-source.json) 中 $.external_gates.CDF_author.selected_record |
| ../original-current-occupation-third.md | [work/original-current-occupation-third.md](../work/original-current-occupation-third.md) |
| ../../ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/root-pair-posterior-budget.md | [work/root-pair-posterior-budget.md](../work/root-pair-posterior-budget.md) |
| ../../ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/problem.md | [input/problem.md](../input/problem.md) |

CDF外门以新来源中的明确JSON位置供读者核对，不额外创建一个假历史路径。表内CDF、OC3与RSC2目标逐字节绑定；RP与problem的形成缓存比已发表canonical恰多一个末尾LF，保留缓存和冻结身份，远端入口使用基线原Git blob：RP **016dbf0d0bddadbda6910aa0f24852657732f497**、problem **a7f72f81c2525372171d0ae3b6470d77a32bf8c6**。完整字节/LF/SHA关系见来源，未修改旧文件来消除差异。

## 6. 自然批次与实际发布约束

本批承接[第61批实际回执](../input/batch61-publication-receipt.json)：提交 **8b3393b0c5aee707284321ca54bbf097ebcb52c8**，own树 **d45e93496622504d6e159012432e55eb19d0ebf2**，14件519792 B于2026-10-13 02:21:02 UTC固定raw全部相等。旧checkpoint批次已经在 **eeae4e81405a754d0312424f293e7496583c1cb0** 合并；这里按现有自然批次接续，不覆盖历史恢复文件。

最终14路径=七件+61回执+报告/source/采用核对+三导航，即11新文件+3导航替换。own从1027 blobs/19目录/1046项变为1038 blobs/19目录/1057项；1024个旧非导航blob的mode/type/SHA保持。其他13个unit与根/共享项全部继承。实际发布前root刷新最新main、核own起始树未偏离基线，再按最新父提交非force更新；提交和固定raw成功只在真实发生后另记回执。

本批0票采用核对只确认既有有限结论、身份和发布范围。原三维临界非高斯共形全标度极限仍 **OPEN**。
