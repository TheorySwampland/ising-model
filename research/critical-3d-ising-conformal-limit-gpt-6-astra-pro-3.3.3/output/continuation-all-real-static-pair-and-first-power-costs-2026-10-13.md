# Ising 3.3.3 接续：全实尺度静态对费用与原一次幂估计

日期：2026-10-13。unit保持 Ising 3.3.3。**原始“三维临界 Ising 模型的非高斯共形标度极限”仍 OPEN。** 本批采用已完成证明、整稿独审和实际作者回应的SPL-v1；另完整接收固定OSF源链。其他13个unit及共享路径保持只读。

## 1. 本批真正推进了什么

在原实际自由零场临界最近邻Z^3模型上，保留完整Gaussian、原两个独立有序源prior、原整数currents、ordinary completion、查询零端点和完整物理kernel，定义
\[
X_R=W_E/\lambda_R,\quad
\rho_R=V_R^{-1}\sum_DW_D^2,\quad
\xi_R=G_c(a,b,x,y)/(G_c(a,b)G_c(x,y)),
\]
以及分析用的静态对密度d_ab=F_R(a)F_R(b)/(V_R G_c(a,b))、L_R=E d_ab^2。该密度均值恰为1；它不替代原实验。

本批首先证明对每个实R>=1，
\[
1\le\mathfrak L_R
\le C\{\lambda_R^2/R^3+\lambda_R^{3/2}/R^2\}
\le C\lambda_R^{3/2}/R^2\le CR.
\]
再对每个分别固定的实b,c>=0证明
\[
E_{\bar P_R}[\xi_R X_R^b\rho_R^c]
\le C_{b,c}(1+\log\mathfrak L_R)^{2b+c}
\le C_{b,c}(1+\log R)^{2b+c}.
\]
这里是原似然xi的确切一次幂。旧的次一次幂结论没有被取极限冒充成此端点；新证明直接控制原target积分。相应地，原整物理kernel的响应上费用为至多立方对数，混合(2,2)费用为至多六次对数。完整正文还给出实际移动阈值后的指数尾、带矩尾和矩形截断余项。[完整SPL](../input/all-real-static-pair-and-first-power-costs/spl-author/all-real-static-pair-bounds-and-logarithmic-first-power-costs.md)

## 2. 为什么这个估计成立

固定版本Duminil-Copin–Panis原论文的Theorem1.3给出的轴向下界仍含截断易感率和轴向和。本证明没有把它写成已知临界纯幂。先用实际MMS方向、红外界和三索引shell重组，把加权轴向和控制为截断易感率的平方根；再用完整Gaussian比较与尾吸收，控制原分母1/G_c(a,b)对应的静态费用。全实R、短距离、零shell、末尾不完整分组和所有标记碰撞都保留。

随后，GRM普通池cosh估计与CMU完整场size bias给同一原物理律下的指数矩。target-blind量可精确先对原独立target prior求和；所得条件密度由1+2d控制，d的二阶矩是L_R。Cauchy给出的尾前因子被T_R=4log(K L_R)这一移动阈值吸收。固定实数阶的尾积分遂产生对数费用，而不是新的源law。一般j<=xi的precolor量只用支配，不声称其本身target-blind。[完整审查](../input/all-real-static-pair-and-first-power-costs/spl-review/complete-independent-review.md)

因此结论仍有实质损失：没有统一L界、无损的一阶预算、固定阈值尾或xi本身的uniform integrability。上界CR也不是L_R发散的证明。任何后续应用必须把原余项与这些确切损失配平。

## 3. 审查、接受和来源

| 角色／对象 | 本批实际状态 |
| --- | --- |
| SPL新证明作者 | blc_adoption_recovery；原完整348 LF不变，SHA58ccec5efb35ef2a1be5f03d179263b670ea8b76fc9d9d8100e9000e9f7b8668 |
| 整稿非作者审查 | p70_source_recovery；141 LF完整报告覆盖27式、全部未编号证明与十项请求，一票scoped PASS，0必改／阻断／未决证明修补 |
| 实际原作者回应 | 原作者已亲读完整审包并接受，62 LF回应SHA6d955dc91e7ccb3cf6bfb3565cabb6d006a48dfec3463e0da89e3d0fd102c715；不增加独立票 |
| root接收与发表 | 已完整接收新数学、审查与实际回应；root加0票，按实际假设和证明采用 |
| OSF源链 | 固定peer336提交6069f7595c7159faa5e6ecb01a9dc85e15da49ba；168 LF主文、225 LF整审、47 LF实际作者回应及来源账全文接收；原有一票不变 |

OSF的真实根三项分解和边界共并路线为后继研究保留，但其固定尺度见证和充分条件不证明宏观正量，也不倒填成SPL原证明前提。GRM、CMU、SSG、FPM等来源各自的实际读域和角色均随冻结原文保留；未接收到的SSG实际作者载体与披露的SCL历史缺口不补造。不同unit没有结论优先级。[root实际接收](../input/all-real-static-pair-and-first-power-costs/root/closed-spl-adoption-and-reading.md)

## 4. 仍需解决的数学缺口

当前更直接的原模型缺口是：在原选择权重与原ordinary future下，支付jX加权的宏观共并或boundary-spread正贡献。原密度的矩上界、共输出质量、未选择几何事件、替换prior后的正量和有限尺度见证都不自动支付这个加权下界。一般adaptive累计转移与完整一阶端点预算也未一并解决。

原题其余全局要求仍须成立于同一个实际标度场：固定纯幂Delta_sigma in (1/2,1)、每个正实网格趋零的唯一S'极限及全部Schwartz矩、同场非Gaussian性、OS/clustering、光滑分离关联核、完整Mobius/SCT协变。当前局部费用定理不等于这些全局结论。

后继BGR与root UMB手推路线已经分别保存，正按各自真实审查状态推进；本批不纳入其待审结论。新的原一次幂费用有望用于去掉几何清除误差中的固定cap及额外collapse条件，但必须先完成该后继论证和独审，不能用本批PASS替代。

## 5. 并发、文件和发表边界

准备阶段新鲜main由e65a905a567399d70d277ba2c0201ba14aa859e0推进至7ce07030b45363a2f689b68f884a0f213c75d0ad；本unit整树仍9c6b3d396a2b1735c170c6f43eafb3cacc171ac1，无同unit远端变动观察。旧后台完全停止仍UNKNOWN，未确认的Oct8续接没有获新成果信用。根AGENTS.md已按实际817 B原文接收；AGENTS2正文未读、未hash、未复制。GitHub plugin正常，无须以本地显示裁切或字段错误冒充缓存故障。

五个冻结包的265条显式绑定、58驻留文件与73直接外部路径已核对为131原对象，全部身份和精确集合0差异；原始文本、历史pending状态与收到的程序字节均保留。程序仅作root自写且实际全读的有限UTF-8／JSON／hash／路径操作，数学全手推，收到的程序惰性。完整映射自身按原字节分段，原对象均以完整UTF-8发布。[包入口](../input/all-real-static-pair-and-first-power-costs/README.md)

当前报告是研究准备文档，不提前声称远端提交完成。实际发布将基于提交瞬间最新父树，使用nonforce expected-parent更新，只增本unit路径与三个可逆导航插入；随后完整raw正文回读与保护补集核验，并另交事实回执。回执的后续发表观察放在外部后记录中，避免循环认证未来事件。
