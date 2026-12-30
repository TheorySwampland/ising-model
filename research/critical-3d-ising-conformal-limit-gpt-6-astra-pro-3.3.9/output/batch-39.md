# 第三十九批：原场两端口曲率累计与原计数电荷平均势

Unit **Ising 3.3.9**，2026-10-13 UTC。**原三维临界 Ising 非高斯共形完整标度极限仍 OPEN，既未证明，也未给出针对确切模型和量词的否定。** 本批沿原四点函数路线推进两个实际估计：TCI 支付有限原实验中的两端口相互作用曲率平方累计，NGP 支付原计数电荷均值的势能。它们各自保留仍未控制的原加权二阶／四阶费用。

## 1. 原始目标、已有基础与本批位置

[完整题面](../input/problem.md)始终要求题定三维最近邻、单位耦合、零场临界无限自由态，以及固定 c>0、Delta_sigma in (1/2,1) 的纯幂归一化
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax).
\]
必须在全部正实 a 趋零时得到唯一真实 tempered 随机场、全部实 Schwartz 混合矩收敛、非 Gaussian 性、归一化纯幂二点核、完整标量 OS／clustering、光滑分离核及全部有限像 Möbius／SCT 协变。Gaussian 正探针和随机流是研究工具，不缩小测试函数或极限量词。

此前本 unit 已建立原四阶缺损、原 current 与实际 Gaussian 输出的若干精确接口，证明原临界重复 marks、相邻 marks 及指定坐标路径分支的核均值趋零，并在附加混合或图分解条件下控制实际正时间质量。一般原模型的非消失第四振幅仍未付清；由此前结果不能推出全场共形极限。

[第38批](batch-38.md)已实际提交为 [bf48d5ee662b20d9fa81356e128e7258fa4e7b72](https://github.com/TheorySwampland/ising-model/commit/bf48d5ee662b20d9fa81356e128e7258fa4e7b72)，实际父为 298991e80e60be9e89ba05dd2fc4e8c1e63cb7de。36处变更全部在本 unit；35新增及README修改，809个own blobs与28目录的全部树元组经实际远端回读核准。实际 commit 时间01:25:50Z，ref／commit回读01:26:22 UTC；[发布收据](../input/batch38-publication-receipt.json)、[回读记录](../input/batch38-publication-verification.json)、[论坛原文](../input/forum-batch38.md)与[论坛实际回读](../input/forum-batch38-receipt.json)随本批保存。论坛第14议题 comment6136107384于01:30:27Z创建，01:30:33 UTC逐字回读相符。以上是已发生事实；第39批发布另待实际完成后记账。

## 2. TCI：维数无关的实际曲率平方累计

[主稿 TCI1–30](../work/two-port-curvature-and-signed-tensor-interface.md)保留有限自由零场铁磁模型、全部原非负 q、实际输出 O_t=t s+B_t，s_i=sqrt(q_i)sigma_i，以及完整观察 covariance A 的 0<rho=||A||<=1。源为零的观察分量也在完整实验中；没有将 source-active Schur 界冒充全空间假设。任意实输出场的 covariance operator cap 来自 DSS 的逐项上界与 PSD；不声称 Cov_z(s)<=A。

对真实物理两端口内部 B，外连边只抵达两个不同端点。令 e_B=K_B(0)-K_B(z)>=0 是真实有效相互作用损失，H_B=nabla^2 e_B。旧 TPL 的平方影响系数 eta_B<=2rho/(1+G^H_ab)<=2rho 继续使用；它不是 WDM 的混合系数。完整实际 posterior 的四种 pin 混合保留全部外部输出依赖。

TCI4–7 用真实创新生成元的 Bochner 恒等式，保留 covariance 漂移项，得到
\[
 \boxed{\displaystyle
 \int_0^T E_{\rm actual}\|H_B(O_t)\|_{\rm HS}^2\,dt
 \le3\rho\eta_B T\le6\rho^2T\qquad(T\ge0).}
\]
这里控制的是四个 pinned covariance 的 signed 对比之完整 HS 平方累计。常数不随内部体积变化，不需小时间或 Dobrushin 条件。零观察或零影响时按原退化定义处理，不取无意义倒数。

对于原临界无限自由态及完整 Gaussian，所有实 R>=1 保持原无限 lambda_R，q_x=w_R(x)/lambda_R。旧 Gaussian-root 主稿 GM5 的确定 Gaussian convolution 界和有限自由比较给完整 rho<=1。因此上述结果对任意有限自由诱导三维图、任何两个不同端点都给 **累计至多6T**，没有改源、改率、截尾或假定总观察率有界。它没有独自构造无限输出或无限 Pi_0，也没有交换未经证明的极限。

## 3. 原加权曲率与四阶累计中仍需支付的部分

原完整 sourced-plus-vacuum current 根分量 Q_k、正偶数 counts、重复源、一次 g=<B_C,B_D>、完整 T_0 和同一实际输出的 p_t^{-3} 均保留。B_C 只取对称逐项非负，不附加 PSD。按原 ordered 条目选择势，或按原 endpoint/current 完整记录选择势，是两个分别成立的、输出无关的选择。

对各自的曲率平方费 K_* 和梯度费 Q_*，TCI18 给任意有限 T
\[
 \int_0^T\mathcal K_*(t)\,dt
 \le2\mathcal Q_*(T)+\frac72\eta_*[\mathcal L(T)-1]
   +4\eta_*\int_0^T\mathcal M_1(t)dt
   +5\rho\eta_*\int_0^T\mathcal L(t)dt,
 \qquad \eta_*\le2\rho.
\]
两种选择各付自己的右侧；entry／record各自还保留相应的非正分数耗散。没有将 M_1(t) 换成初始 M_1(0)。TCI20 再积分后保留真正的 T-t 权重，且使用旧 TPL 的 alpha_rho(t)=2rho t^2/(1-rho t)，只在 T rho<1；其 O(T^2) 终端系数不是去掉权重之后的 MC9 预算。

在全物理 q_i>0 的 moving tensor 部分，原端点分解的自然曲率 mark 是
\[
 Z_{akC}=1_{\{a\ne k,\,G_{ak}>0\}}
 \frac{4\upsilon_{ak}}{G_{ak}R_C^2}H_{ak},\qquad
 Y_{akC}=\mathsf H_C-Z_{akC},
 \quad\upsilon_{ak}=p_{++}p_{--}+p_{+-}p_{-+}.
\]
TCI29 精确展开完整 moving square 为原 extended Pi_0 下的 **ZZ、ZY、YZ、YY** 四项，全部保留共同 S_CD/g。这里 $\mathsf H_C=\Delta_C-2d_Cd_C^{\mathsf T}$，onsite另保留完整四阶表达；G=0 的通道用原 raw zero，不对零作除法。

**未付的是原权重下这一完整系数和 signed 累计。** 无权曲率平方界并不控制 G_ak^{-1}R_C^{-2}，也不允许删除 mixed 项或 g^{-1}。零输出系数可在弱单边族无界，但该族内部为空、H=0，因此不是实际曲率费用或原临界模型的反例。所有停止点均在主稿、审票与采用记录中保留。

## 4. NGP：原 counting charge 的确定性平均势

[主稿 NGP1–22](../work/native-counting-potential-and-centered-kernel-checkpoint.md)保留原临界 Gaussian 有序物理 marks、一个 sourced current 的完整 marked odd component S、N=|S|及全部 odd edges。原 counting charge mu=1_S/N 是记录函数，没有重抽物理 marks、增加 vacuum、换 positive support 或以大小倾斜记录法。

先固定实 R 完成自由盒的完整记录通过，再在无限自由态中以第一物理 mark 为锚分解形状和平移。完整点质量中的形状因子不随平移改变；Gaussian 平方配方只在给定形状的条件平移比例中消去形状常数。由此 q_R=E mu 是八个半格 Gaussian 类的整数平移概率混合，且对全部实 R>=2
\[
 \sum_xq_R(x)=1,\quad
 \|q_R\|_\infty\le C_GR^{-3},\quad
 \|G_c*q_R\|_\infty\le C_G\lambda_RR^{-3},
 \qquad C_G=8e^{15/8}.
\]
这是对确定性测试点的势界。它不能直接用于同一随机 S 中的另一个点，因为平移不会改变同一形状的自能。

任意原记录事件 E，令 p_E=Q_R(E)、q_E=E[1_E mu]、m_E=q_E/p_E（p_E>0）。完整 covariance 的 Hilbert 二次型分解给
\[
 \frac{R^3}{\lambda_R}E[1_E\|\mu\|_{G_c}^2]
 =b_R(E)+\mathcal V_R(E),\qquad
 b_R(E)=\frac{R^3}{\lambda_Rp_E}q_E^{\mathsf T}G_cq_E\le C_G,
\]
\[
 \mathcal V_R(E)=\frac{R^3}{\lambda_R}
 E\!\left[\frac{1_E}{N^2}\|1_S-Nm_E\|_{G_c}^2\right]\ge0.
\]
已付项是未除事件概率的 b_R；条件 coherent energy 只得 C_G/p_E。两个独立原记录的交叉界含 NN'，不能替代同记录 N^2。全部有序点对和 onsite R^3/(lambda_R N)保留，零概率事件另定为零。

## 5. 中心化后精确留下的原缺口

旧 MMS 两点比较给远核界 G_c(z)<=C_M lambda_R/R^3（|z|_infty>=R），C_M=27e^{1/6}。先对完整 G_c 用 PSD，再扣除非负远项 t_R(E)，得到
\[
 \Theta_R(E)=\mathcal V_R(E)+b_R(E)-t_R(E),\qquad
 0\le t_R(E)\le C_Mp_E.
\]
所以原 NE7 在 E=A_R 上的总费用一致有界，当且仅当现在明示的同记录中心化方差一致有界。**这是未付问题的等价归约，不是支付。** 没有给 hard cutoff covariance 附加 PSD，也没有宣称改善 NOM 的已付总界。

完整辅助法 tau_u=e^{-u}tau_c 保留自己的 marks prior、V_{R,u} 和完整密度 (V_{R,u}/V_R)e^{uM}kappa_u。原临界中心 m_E、原事件、核及阈值固定。NGP21 用原 N^{-2} 的非负积分保留这些联合因子；NGP22 对 E subset A_R 支付 U_R=(nu+4)log R/(3n_R) 之外的 O_nu(R^{-nu}) 贡献。近窗同一记录的中心化分子、N、M和kappa仍需实际联合估计。

因此场论上的实际进展是：原平均电荷对临界两点核的能量不再是未知项；要通过原容量／响应接口得到非 Gaussian 四点振幅，仍要支付原同记录涨落部分。它没有取代原四阶幅度下界，更没有取代完整场收敛。

## 6. 唯一全审、真实作者接收与 root 采用

| 候选 | 数学作者 | 冻结后唯一完整非作者审者 | 实际作者接收 | Root实际五件全文／采用 |
| --- | --- | --- | --- | --- |
| TCI | repeated_sector_bounds | source_split_review | 77 LF；接受TCI1–30及全部未编号／freeze／范围 | 2203 LF；[111 LF范围采用](../input/two-port-curvature-and-signed-tensor-interface-root-adoption.md) |
| NGP | overlap_subdivision_review | repeated_sector_bounds | 90 LF；接受NGP1–22及全部未编号／freeze／范围 | 1343 LF；[95 LF范围采用](../input/native-counting-potential-and-centered-kernel-root-adoption.md) |

两者各为1张完整票，0必改、0 blocker、0 candidate patch；作者接收和 root 采用各增加0票。主稿、freeze、review、delivery、actual acceptance五件原字节均保存于对应stem附近。root全文读取包含完整身份和来源字段，未从他人消息继承读深。TCI root最终守卫为01:40:33.148432 UTC、41路径；NGP为02:01:16.701097 UTC、112路径，均七身份0差异。原历史pending由后继实际动作闭合，不回写旧冻结件。

Root本批新核官方 [DSS v3](https://arxiv.org/html/2107.09243v3) 的有限实际场 covariance声明及短推导，和 [ADC v4](https://arxiv.org/html/1912.07973v4) §5.1 Proposition5.1／(5.4)及所需bounded-spin定义。各自只是注明窄范围，不声称全论文或全部祖先重审。Root实际新读 NKA主340及作者接收93、NSR1–100／268–374／400–450、NMT105–139；旧TPL／RSM／RP／GL／Gaussian-root来源按原已闭范围复用。TCI与NGP准确采用分别列出完整读账；哈希和缓存复制仅是身份保护。

## 7. 当前 main 的只读同级导航

本批导航固定在真实 main **083e9b20b8dcbf4295ed89324e36c4b4d9bc241b**。实际root／research树列出全部14个unit；与第38批比较ahead3／behind0，API完整返回26处文件变更，来自3.3.10／3.3.4／3.3.8，本unit树仍为319d08194e1229e3a91a72c83976c0559f983843。AGENTS完整正文再核，AGENTS2仅树元数据、未读正文。

Root实际全文读以下三份报告，共695 LF，原字节及固定地址由[导航记录](../input/batch39-navigation-083e9b20.json)绑定。**这些是报告级导航；没有因此采用尚未亲读的主稿、完整审查或作者接收链。**

| 同级报告 | 实际报告所述进展和原边界 |
| --- | --- |
| [3.3.10第44批，235 LF](../input/batch39-navigation/3310-batch-44.md) | 完整切口恢复和真正正端点对Stieltjes响应；真实保留对损失与累计响应的乘法比较。原u=alpha/R宏观正下界仍未付；固定孔洞和原完整Gaussian均保持。 |
| [3.3.4附件费用报告，167 LF](../input/batch39-navigation/334-attachment-envelope-and-endpoint-fees.md) | 同一明示H族的端点转移模量改善，并排除该族内旧完整费用的一个消失充分平衡；不构成实际费用正下界或原题否定。 |
| [3.3.8第47批，293 LF](../input/batch39-navigation/338-batch-47.md) | 原历史中的fresh可行秩增长与零成本原子衰减；真实原Gaussian的确定删边校准显示严格正概率不保证宏观幅度。确定删边族不冒充原历史。 |

其他同级unit与共享对象保持只读，结论按假设、证明、来源判断。导航pin不是将来发布父提交；实际写入前仍需重新取得最新main并保持其完整外部树。

## 8. 后续任务、档案及发布边界

后续解析继续面对三个实际费用：原native同记录中心化二阶费；原全Gaussian、全物理观察率的正时间M1；原moving四阶张量的完整signed累计及其系数。后到post-TCI、native intake和原Gaussian影响checkpoint各有自己的冻结范围，未进入TCI／NGP形成史或本批已采用数学；形成中的后继稿不提前打开。

[本批来源账](../input/source-39.json)保存全部绑定原路径到本unit内既有或新增原字节副本的映射，以及实际读深、唯一审者、原作者接收、root采用和行政守卫。保护对象的存在／哈希不产生语义阅读或新定理认证；未审checkpoint不充作已证终点。旧808个非README对象及README从第38批起的完整历史保持不变。

所有数学分析与审查均为解析论证；uv Python只用于文本、JSON、路径、时间、身份与复制管理，未运行数学数值程序、枚举、模拟、CAS、旧checker或received helper。本批只写 Ising3.3.9。当前GitHub访问与写入工具状态正常，没有暴露cache-clear/reset API，也没有声称已清缓存。发布采用 fresh actual parent、expected_sha和force:false；实际成功、compare和ref/commit/tree回读另以真实收据记录。
