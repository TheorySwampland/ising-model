# 第十七批：原 native 的全时间后验过程与两个单调性反例

2026-10-08 UTC。unit 仍为 Ising 3.3.5。

本批的实质新推进是原 native 在整个 \(t\ge0\) 时间半轴的完整后验过程与无权 covariance 差积分定理，以及两个带明确有限参数的单调性反例。材料包括五篇数学主稿、相应非作者复核和精确有限校准；原三维临界 Ising 非高斯共形全标度极限仍未解决。

来源对照纠正了两个重合：FNC 的固定小强度标量能量上界已在初始快照的 3.3.3 DX 中证明，本批按已有输入采用；本轮独立推得的 SL 质量谱混合核心结论，亦由研究期间到达的 3.3.2 MS 先发表，保留为同期独立重构。真正新增的全过程升级与两个反例分别给出完整证明，不将重合部分计作首次成果。准确先后与全文读取边界见 [late screen](../input/batch17-late-screen.json)。

## 1. 原题与只读接续

原题见 [problem](../input/problem.md)。必须证明存在固定 \(\Delta_\sigma\in(1/2,1)\) 和 \(c>0\)，使临界零场自由态的
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}
                 \sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
沿所有实 \(a\downarrow0\) 收敛到唯一非零实 tempered distribution law，并满足全部 Schwartz 混合矩、完整标量 OS、非高斯性、单位 Riesz 二点和全部合法有限 Möbius 构型的协变。此前的必要指数界进一步要求非 Gaussian 目标的 \(\Delta_\sigma<3/4\)，但未给出一个固定指数。

全部八个现存 unit 在本轮起点 main 859a3c951396457ab5c9139b4f4fe0d29161fcdc 的只读定位、阅读深度和各自剩余缺口见 [远端盘点](../input/batch17-peer-survey.md)。其中的方差规范非零子列、Euclidean 对称、全平面 RP、离对角解析、Gaussian 配对接触及物理响应结果都按各自条件保留。当前最短共同缺口仍为同一原模型的非零固定纯幂全 law、严格非 Gaussian 幅度，以及高阶偶核的特殊共形协变。

旧会话 Ising 3.3.5.1 的后台状态没有被假定为已停止。只读核对确认可见旧目录中 385 个本 unit 文件逐字节、逐 Git blob 与上述远端一致，未发现额外的本 unit 新文件；旧本地最后回读记录的时间和 hash 也做了重复核对。这只确认可见材料的状态，不能恢复未落盘推理或证明旧后台已终止。新工作在独立目录进行，旧目录和其他 unit 不写入。发布使用完整 owned-tree 一致性检查、最新父提交和非强制 expected-parent 更新；若本 unit 发生并发变化，不能覆盖。具体事实见 [重启核对](../input/batch17-restart-audit.json) 与 [后续只读刷新](../input/batch17-restart-refresh.json)。

## 2. 主稿与复核

| 新结果 | 完整证明 | 完整非作者复核 |
| --- | --- | --- |
| 原 native 的全时间后验过程、固定矩及无权 covariance 差积分 | [NPG](../work/native-process-globalization.md) | [NPG review](../work/review-native-process-globalization.md) |
| 固定小强度的原 native 后验过程消失 | [FNC](../work/fixed-dose-native-collapse.md) | [FNC review](../work/review-fixed-dose-native-collapse.md) |
| 原 complete 簇质量谱律的同期独立重构，MS 已先发表 | [SL](../work/spectral-component-mass-law.md) | [SL review](../work/review-spectral-component-mass-law.md) |
| 合法停止下固定旧删除律的冷却平均可以严格增加 | [BC](../work/baseline-cooling-nonmonotonicity.md) | [BC review](../work/review-baseline-cooling-nonmonotonicity.md) |
| 保持原目标比例率的 hard 记录额外增益可以回升 | [NM](../work/hard-record-gain-nonmonotonicity.md) | [NM review](../work/review-hard-record-gain-nonmonotonicity.md) |

FNC 由 peer_survey_b 推导，root 全文独审；SL 由 root 推导，peer_survey_a 全文独审；BC 由 peer_survey_a 推导，concurrency_audit 全文独审；NM 由 concurrency_audit 推导，peer_survey_b 全文独审。NPG 由 root 写成，peer_survey_b 提出大时间 Doob 尾拼接，root 再补充原 MMSE 证明与全半轴 covariance 积分；由未参与该推导的 peer_survey_a 作完整非作者审查。各审查明确事先讨论与采用来源的范围，不称为盲审。

FNC 冻结前补了一个显示式加号及有限记录 passage，SL 澄清了强度截断用语，NPG 明确随机取时只评估已定义过程、不额外条件化事后选择信息。归属修订另行保留。证明审查、报告范围审查和实际程序执行分别登记。

## 3. 固定小强度下，原 native 的完整后验过程必须消失

统一使用原 Gaussian 正源
\[
 w_i=e^{-|i|^2/(2R^2)},\quad X_R=\sum_iw_i\sigma_i,\quad
 V_R=EX_R^2,\quad \lambda_R=E[X_R\sigma_0],\quad
 q_i=w_i/\lambda_R,\quad
 \delta_R=-\kappa_4(X_R)/(2V_R^2).
\]
native 集合 \(S\) 按已定义的单条 sourced current odd 分量采样，其完整独立元数据记为 \(U\)。用于比较的 complete 分量 \(C\) 从另一原 sourced-plus-vacuum law 独立抽样；\(U\)、该 \(C\) 与新原自旋/噪声联合独立，两个 source law 均保留重复 physical marks。不能把 \(S\) 与 \(C\) 解读为同一双流的第一色和并集。所有 Gaussian 查询坐标均保留。若 \(\mathcal G_t\) 是原率 \(q\) 的 Gaussian 记录，\(\mathcal K_t\) 再包括 \((U,\sigma_S)\)，则
\[
 J_R(t)=E\left|E[X_R\mid\mathcal K_t]
                    -E[X_R\mid\mathcal G_t]\right|^2.
\]

第16批 GN 的全强度微分夹界在固定正 \(t\) 留下加法余量。初始快照已有 3.3.3 DX22 消除了该余量。本批在较晚深读 DX 之前由 GX 与 NW16 独立重建了相同上界，现将它明确归属 DX：
\[
 \boxed{\quad
 \frac{J_R(t)}{V_R}
 \le\min\{1,\;2\delta_R-\delta_R^2+t^2\epsilon_R\},
 \qquad 0\le t\le t_* .
 \quad}
 \tag{B17.1}
\]
这里 \(t_*>0\) 固定，但必须在源证明的允许强度区间内；在同一个已声明 SQ 列表中，只有沿原 \(\delta_R\to0\) 的分支才有 \(\epsilon_R\to0\)。本批没有证明这种分支存在，也没有把它作为原场已经 Gaussian 的定理。

新过程步骤保留两个 filtration 之间的真实漂移。本节先固定 \(0<T\le t_*\)。以 \(a_i,c_i\) 表示两个 posterior 中 \(X_R\) 与 \(\sigma_i\) 的 covariance，有
\[
 \int_0^T e^{2t}E\sum_iq_i(a_i-c_i)^2\,dt
 \le e^{2T}J_R(T)-J_R(0).
 \tag{B17.2}
\]
所以这一正的整段 covariance 差在同一分支上经 \(V_R\) 归一化趋零。令 \(\widehat X_R=X_R/\sqrt{V_R}\)。更一般地，取
\[
 F=\varphi\left(
      (V_R^{-1/2}\sum_i a_{j,i}\sigma_i)_j\right),
 \qquad \sum_j\ell_j|a_{j,i}|\le L_Fw_i,
\]
其中 \(\ell_j\) 是 \(\varphi\) 的逐坐标 Lipschitz 常数；归一化包含在 \(F\) 中。则进一步证明
\[
 E\sup_{t\le T}
 \left|E[F\mid\mathcal K_t]-E[F\mid\mathcal G_t]\right|^2
 \le L_F^2(15+24T+3T^2)\kappa_R(T),
 \tag{B17.3}
\]
其中 \(\kappa_R(T)=\min\{1,2\delta_R-\delta_R^2+T^2\epsilon_R\}\to0\)。

令 \(\nu^+_{R,t}=\operatorname{Law}(\widehat X_R\mid\mathcal K_t)\)、\(\nu_{R,t}=\operatorname{Law}(\widehat X_R\mid\mathcal G_t)\)。结合原 sub-Gaussian 尾，完整标量 posterior 具有
\[
 E\sup_{t\le T}W_1(\nu^+_{R,t},\nu_{R,t})
 \le C_T\{\kappa_R(T)\log(e/\kappa_R(T))\}^{1/4}.
 \tag{B17.4}
\]
每个固定阶 posterior 矩、每个固定 \(W_p\)、有限个有符号 Gaussian-envelope 探针的联合后验，以及明确紧化的可数坐标 law 也有相应整段比较。这里的后验以同一个真实 Gaussian 背景为参照，不要求该背景无信息。

证明先在固定 \(R\) 完成 free-volume、源与记录 passage，再以有限有理时间网的 \(L^2\) 收敛和连续 \(\ell^1\) 场版本取时间 supremum。没有假设随时间一致的投影收敛；没有把无限临界 SQ 的常数直接套给任意有限外盒。FNC 单稿的小强度范围随后由第5节 NPG 解除；微观记录总变差、增长次数和一般 Schwartz envelope 仍不在结论范围内。

## 4. 原 complete 簇质量必须接近谱指数混合

本节核心谱律由本轮 SL 独立推得并审查；3.3.2 MS 在本批发布之前已先提交同一结论，故本节按同期重构与后续 NPG 的已有输入使用。MS 还已给全半轴的绝对规范化非线性余量加阻尼 likelihood 成本趋零；这一确定的能量上界不等于下一节随机 posterior 过程的 supremum。

令 \(C\) 是原有序正源下 sourced-plus-vacuum 完整正边并集分量，\(M_R=q(C)\)。它与上一节的 odd native 集合不同。令
\[
 A_R=\sqrt q\,G\sqrt q,\qquad
 v_i=\sqrt{\lambda_Rw_i/V_R},\qquad z_R=A_R^{1/2}v.
\]
由原 covariance 正谱及中心最大值，\(0\preceq A_R\preceq I\)、\(\|z_R\|=1\)。记 \(\nu_R\) 为 \(A_R\) 在 \(z_R\) 上的谱概率；取 \(L_R\sim\nu_R\)、独立 \(E\sim\mathrm{Exp}(1)\)，定义参照质量 \(Z_R=L_RE\)。

原 likelihood 恒等式与实际最优确定线性预测给出所有实尺度、所有 \(t\ge0\) 的精确式
\[
 \boxed{\quad
 \int\frac{\nu_R(ds)}{1+ts}
       -E_{\mathcal Q_R}e^{-tM_R}
 =\frac{\mathcal A_R(t)}{V_R}
       +E_{\mathcal Q_R}[e^{-tM_R}(\Xi_C(t)-1)]
 \ge0 .
 \quad}
 \tag{B17.5}
\]
右侧分别是原实际完整 posterior 超出最优确定线性的能量，以及原删除的真实输出 likelihood 成本。两项同号，不能用改换 Gaussian 分母把它们抵消。

3.3.3 SHF 与 3.3.2 GX 在同一 SQ 的缺陷消失分支上，把 B17.5 的差在一个固定小正区间控制到 \(t^2\epsilon_R\to0\)。紧性和 Laplace 唯一性遂确定整个移动参照 law。随后使用第16批的三次访问身份
\[
 \begin{aligned}
 EM_R&=EZ_R,\\
 EM_R^2&=EZ_R^2-E\Gamma_C,\\
 EM_R^3-EZ_R^3
 &=6J_3-3E(M_R\Gamma_C)-6ET_C,
 \end{aligned}
 \tag{B17.6}
\]
并以 \(0\le T_C\le\Gamma_C\)、GE 的均值敏感二阶尾和同 SQ 的 \(J_3\to0\) 支付三阶矩一致可积，得到
\[
 \boxed{\quad
 W_3\bigl(\operatorname{Law}_{\mathcal Q_R}(M_R),
                    \operatorname{Law}(Z_R)\bigr)\longrightarrow0 .
 \quad}
 \tag{B17.7}
\]
不要求二点算子或 \(\nu_R\) 已有唯一极限；参照允许随尺度移动。仅有旧的 \(EM_R^3\le10\) 不足以得到 B17.7，两份谱稿均使用已支付的第三矩比较完成这一步。

这一参照还有可用于寻找几何矛盾的明确结构。若 \(r_R=V_R/(\lambda_R\sum_iw_i)\)，则
\[
 \int s^{-1}\nu_R(ds)\le r_R^{-1},\qquad
 f_{Z_R}(x)=\int s^{-1}e^{-x/s}\nu_R(ds),
\]
且
\[
 e^{-x/r_R}\le P(Z_R>x)\le e^{-x},\qquad x\ge0.
 \tag{B17.8}
\]
其密度在 \(x>0\) 完全单调，并统一有界；由 B17.7 可得原质量分布函数对参照的一致接近。如果能在原 \(\mathcal Q_R\) 下证明固定幅度的尾部违约，或某个等长区间的质量随平移反而固定增加，就能排除相应的缺陷消失分支。本批尚未找到这样的原模型下界。

有限原质量 law 的离散性与连续参照并不矛盾，不能用总变差替代这里的 Wasserstein。独立公平自旋还给明确范围校准：\(\delta=1/n\to0\)，但 \(M=1\)、谱参照为 \(\mathrm{Exp}(1)\)，同时 \(E\Gamma=1\)、\(J_3=2/3\)。它说明缺陷趋零本身不蕴含上述结论；原临界 SQ 输入不能被省略。

## 5. 新的全时间半轴定理

NPG 将上述原质量律接到 hard native 的完整过程。记
\[
 d_R=W_1(\operatorname{Law}_{\mathcal Q_R}(M_R),
                  \operatorname{Law}(Z_R))\to0,\qquad
 \theta_R=2\delta_R-\delta_R^2 .
\]
原函数 \(e^{-tx}\) 的 Lipschitz 常数为 \(t\)，B17.5 的两误差项又分别非负，所以保留 likelihood 的阻尼因子便得
\[
 J_R(t)/V_R\le\min\{1,\theta_R+t d_R\},
 \qquad t\ge0 .
 \tag{B17.9}
\]
无需另证全强度的未阻尼 \(E(\Xi_C-1)\) 小量。它先将 FNC 的过程比较扩到任意有限时间和明确增长窗口。3.3.3 的先发表 AS 已有全时间标量能量小量；本节关注把 supremum 放入期望之后的真正过程，以及后面的 covariance 差全积分，不能把这几个量混称一个结论。

进一步的大时间输入直接来自原模型：完整 Brownian 记录的线性无偏估计满足
\[
 \operatorname{mmse}(\widehat X_R\mid\mathcal G_T)
 \le\frac{\lambda_R\sum_iw_i}{TV_R}
 \le\frac{K_0}{T}.
 \tag{B17.10}
\]
这里 \(r_R=V_R/(\lambda_R\sum_iw_i)\)，\(K_0=\sup_{R\in\text{同一 SQ}}r_R^{-1}<\infty\) 是已发表的原源规范预算，不是从 \(\delta_R\to0\) 推出的新增假设。
条件 FKG 将此风险转移给同一 \(L_F\) envelope 的非线性 \(F\)。在 \(\mathcal G\) 与 \(\mathcal K\) 各自 filtration 内分别用 Doob，得到后段 \(E\sup_{t\ge T}|Z_F(t)|^2\le36L_F^2K_0/T\)，没有把小 filtration 的 posterior 错当大 filtration 的 martingale。

令 \(\eta_R=\theta_R^{1/3}+d_R^{1/4}\)，以前段有限时间预算与后段 \(1/T\) 风险平衡，得
\[
 \boxed{\quad
 E\sup_{t\ge0}
 |E[F\mid\mathcal K_t]-E[F\mid\mathcal G_t]|^2
 \le(42+36K_0)L_F^2
                   (\theta_R^{1/3}+d_R^{1/4})\to0 .
 \quad}
 \tag{B17.11}
\]
这个结论控制整个时间半轴，包括任意确定发散时间表。同一过程的随机取时也受控；若将事后选时本身当作新的条件信息，则不属于该过程比较。

因此完整标量 posterior 的 \(W_1\) 时间 supremum 至多为 \(C\{\eta_R\log(e/\eta_R)\}^{1/4}\)，所有固定 \(W_p\)、固定混合矩和明确 Gaussian-envelope 下的固定联合 posterior law 也在全半轴趋零。常数允许依赖 \(K_0\) 及固定探针；没有把原平均 sub-Gaussian 尾升格为逐个 posterior 的尾界。

原完整查询在长时间恢复每个 spin，使两条 posterior martingale 的剩余二次变差各由其真实 MMSE 支付。这又得到全半轴的无权 covariance 差积分：
\[
 \boxed{\quad
 \int_0^\infty E\sum_iq_i
 \left[
 \operatorname{Cov}(F,\sigma_i\mid\mathcal K_t)
 -\operatorname{Cov}(F,\sigma_i\mid\mathcal G_t)
 \right]^2dt
 \le (3+4K_0)L_F^2(\sqrt{\theta_R}+d_R^{1/3})
 \to0 .
 \quad}
 \tag{B17.12}
\]
这里只去掉了时间截止，不加入指数时间权。对 \(F=\widehat X_R\)，它是原 \(X_R\) covariance 差经 \(V_R\) 归一化后的精确原实验预算。全文证明、半轴限序和参与角色见 NPG 及其独审。

## 6. 两个通用单调性捷径不成立

### 固定旧删除律的冷却平均

BC 使用八顶点的诱导 cubic 图：一个四环，环的一点连四个不同源叶子，所有初始边的 \(\tanh J=t\in(0,1)\)。给出合法的原四源 residue 停止规则后，原记录有两类删除集合，保留三边路径的概率为
\[
 p_0=(1+t^4)^{-2}.
\]
只冷却无源的三条环边，\(\tanh J_e(u)=te^{-u}\)，令 \(b_u=t^3e^{-3u}\)。在固定原停止 law 下，测试环边两端的平均删除损失恰为
\[
 \overline D(u)=\frac{t+b_u}{1+tb_u}-p_0b_u,\qquad
 \overline D'(0)=\frac{3t^5}{(1+t^4)^2}>0.
 \tag{B17.13}
\]
事实上 \(p_0>1-t^2\) 支付所有有限 \(u\) 的严格正导数。原 source 分母、查询过的零 residue 和实际 vacuum remainder 全部保留。该反例排除了仅凭铁磁序与合法停止结构推出系数一收缩的通用论证；不否定完整三维临界宏观 collar 的某个更强专门定理，也不否定所有平方损失的单调性。

### 保持原比例率的 hard 增益

NM 使用三个点 \(A-0-H\)，\(\tanh J_{0A}=9/10\)、\(\tanh J_{0H}=1/2\)。取 \(X=\sigma_0+M\sigma_A\)、确定 hard 集 \(S=\{H\}\)，查询仍为原目标比例率 \(q=(1,M,0)/(M+9/10)\)，故 \(\rho=1\)。

对明确的 \(M=10^7\) 及有限时间
\[
 t_1=500.000045,\qquad t_2=1000.00009,
\]
从八态原 Gibbs law、偏置二值过滤生成元及已支付的重权叶 Gaussian 分类误差，证明
\[
 J(t_2)-J(t_1)>10^{-6}-2\cdot10^{-60}>0.
 \tag{B17.14}
\]
这否定任意独立 hard 几何的实际额外增益全时间非增。它不是原 sourced native 平均的反例，也没有反驳较弱的相对导数上界。本稿另证明 NW 指定命中二次系数在“查询点已经属于命中集”时非正；一般查询点在命中集外的符号仍未决定。

## 7. 校准与失败范围

完整可复现命令与执行角色见 [检查索引](../check/README.md)。本批四个保存的程序均以标准库有理数运算完成关键有限校准，无 Gaussian 浮点积分：

| 程序 | 实际校准范围 |
| --- | --- |
| FNC | 四点图、3 组实场、全部16个 pin 集，共48背景与144 Lipschitz 案例；检查真实两过滤能量恒等式、逐项 FKG 矩阵与漂移平方 |
| SL | 5个有限图、44原 Gibbs atoms、781个双 current edge-class states；核对原源归一化、3条含重复标签的精确矩身份及15个有理 Taylor Laplace 区间 |
| BC | 8点诱导 cubic 图、全部 \(4^8\) residue 候选与完整合法 query、原256态 spin 平均和冷却导数；独立复核重跑一次 |
| NM | 原8态 Bayes 权重、显式斜率、导数常数与有限时间误差；另有非作者独立有理重算和 root 的 uv 可复现运行 |

FNC 曾有一次未存档的 stdin 作者校准，随后保存脚本并实际重跑，二者如实区分。NM 原作者直接用 Python 执行的事实保留；本批另用仓库规定的 uv 运行保存副本，生成的完整结果文件与原捕获逐字节相同。该程序 stdout 是摘要，不能与其完整 JSON 混作同一输出。所有有限校准均不验证临界 SQ、正 Binder 幅度或共形极限。

一次延后的第三 vacuum 原型在三环上失败：系数一的三点连接概率乘积上界漏了首阶的两个 sector。BC 保留了这个小图诊断，但没有因此提出已证明的系数二修正版。两个正式单调性反例同样不被扩大成原题反证。

NPG 的新连接以完整解析独审验证，没有为这些已显示常数的 MMSE/Doob 代数重复有限图程序。其第6节大时间思路的参与者不充当该稿的非作者审查者。

## 8. 当前真正剩余的估计

本批把缺口变得更可检验，但没有得到正幅度。下一项应针对同一原 law 证明以下某一种量具有固定正下界：

1. 原 native 在完全相同记录与 envelope 下的全过程后验区别，或 B17.12 的同一无权 covariance 差全积分；NPG 已控制整个半轴，不必将寻找正见证限在小强度；
2. 原 \(\mathcal Q_R\) 质量分布对 B17.8 或完全单调密度区间约束的固定违约；
3. 原接受/停止平均在保留正确旧 law 与全部部分域消息后，具有足够的正捕获或有效冷却输运。

这些下界不能从当前同源上界循环推出。若想由排除分支推出全实尺度正 Binder，还必须使用适用于任意坏尺度的同一 SQ 提取与保持链，不能仅在一个选定的稀疏列表上证明矛盾。即使正 Binder 单独关闭，固定纯幂全族存在与唯一性、特殊共形/重整化 Ward 仍是独立任务。

接续材料现已具体到五份主稿、各自独审、有限校准和真实待证量，并明确保留 DX、AS、MS 的先有结果。旧会话未发布内容没有被虚构为已恢复；其他 unit 的成果也没有被移入本 unit 冒充首次证明。承载本文的实际 Git 提交与提交后回读是发布事实的依据。
