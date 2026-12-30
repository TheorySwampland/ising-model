# Ising 3.3.3：偶重叠方差与完整原四标记成本

2026-10-12 UTC。本批接收 EIV-v1 的完整证明、完整非作者审查和证明作者的完整接受。原始三维非高斯共形标度极限问题仍为 **OPEN**。

## 1. 本批结论与接收状态

本批建立一个原模型内部的偶重叠观测：它与共同二次密度的协方差可以精确计算，其二阶成本恰是两对原标记先验下的完整四标记似然平方矩。进一步将这一成本与原空间 bubble 比率对应，得到在同一 H 尺度族上的定量方差下界，并明确一致成本所缺的空间估计。

证明全文见[主文](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/even-overlap-variance-and-the-original-four-mark-cost.md)，完整审查见[review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-even-overlap-variance-and-the-original-four-mark-cost.md)；[完整研究包](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/even-overlap-variance-and-original-four-mark-cost/index.md)保存原作者、候选前来源准备、审查、作者接受和 root 接收的全部原文件。

| 角色 | 实际工作与结论 |
| --- | --- |
| selected_spin_route | EIV 唯一新证明作者；完整接受未改的审查，无作者异议 |
| source_response_route | 完整非作者审查：PASS within stated scope；一票，0 必改、阻塞、未决数学异议或证明修补 |
| root | 完整正文及接收材料读取、原绑定核验、协调和发布；0 EIV 新证明贡献，0 新独审票 |

主文为 324 LF，审查为 116 LF；审查覆盖全部 26 个公式、15 组连续无编号正文和 10 组请求。来源与作者形成时的 pending 记录保留原文，当前已完成的接收状态记在本报告及后来接收文件中。

## 2. 精确偶重叠测试

先在连通有限自由零场铁磁图取原非负源 \(w\)，令
\[
 M=\sum_a w_a\sigma_a,\quad V=E_\mu M^2,\quad
 \delta=\frac{3V^2-E_\mu M^4}{2V^2}.
\]
对原两份独立物理副本取 \(q_a=\sigma_a\tau_a\)，并定义
\[
 H=\frac{M(\sigma)^2+M(\tau)^2}{2V},\qquad
 m(q)=E[H\mid q].
\]
在原 colored-FK base \(\mathcal B\) 上，完整字段密度
\[
 \rho=E[H\mid q,\Omega]=V^{-1}\sum_C W_C^2,\qquad
 \upsilon=\operatorname{Var}_{\mathcal B}\rho
\]
满足 \(E[\rho\mid q]=m\)。这里 \(m\) 是均值为一的密度，与选中质量 \(b=E_Pj\) 不同。

EIV4–EIV9 使用实际逆相关偶测试
\[
 T(q)=\frac1V\sum_{a,b}\frac{w_aw_b}{G_{ab}}q_aq_b,\qquad
 \pi(a,b)=\frac{w_aw_bG_{ab}}V,\qquad
 \xi=\frac{g_4(a,b,x,y)}{G_{ab}G_{xy}}.
\]
原两对标记先验及所有重复物理标签都保留，逐项消去归一化后得到
\[
 ET=1,\quad ET^2=E_{\pi\otimes\pi}\xi^2=:\mathfrak C,\qquad
 \operatorname{Cov}(m,T)=2(1-\delta).
\]
因此
\[
 \operatorname{Var}(m)(\mathfrak C-1)\ge4(1-\delta)^2,\qquad
 \upsilon(\mathfrak C-1)\ge4(1-\delta)^2,\qquad
 0\le\operatorname{Var}(m)\le\upsilon\le1-\delta .
\]
这是无须除零的表述；若 \(\mathfrak C=1\)，协方差恒等式强制 \(\delta=1\)。有限图的逆相关断言需要正相关，未扩展到不连通零相关的交叉标签。对原临界 Gaussian 源，固定每个实 \(R\) 后的路径下界使测试绝对收敛；该固定尺度事实不提供一致常数。

## 3. 完整原成本的空间大小

对实际临界最近邻模型和原完整 Gaussian profile，记
\[
 \mathcal B(R)=\sum_{|z|_2\le R}G(z)^2,\qquad
 \lambda_R=\sum_z e^{-|z|_2^2/(2R^2)}G(z),\qquad
 \mathcal Q_R=\frac{R^3\mathcal B(R)}{\lambda_R^2}.
\]
EIV17 的两盒交叉配对论证给出
\[
 \mathfrak C_R\ge c\,\mathcal Q_R^2\qquad(R\ge1\text{，全部实数尺度}),
\]
不以 H 为前提。交叉配对保留相近或重合标记，正是完整原四标记平方成本的一部分。

在 EIV20 指定的同一个、具有固定常数 \(A\) 的 H 尺度族上，原相关下包络与 Gaussian 求和给出
\[
 c\,\mathcal Q_R^2\le\mathfrak C_R\le C_A\mathcal Q_R^2
 \le C_A'\log^2(2+R).
\]
故 EIV23 得到
\[
 \upsilon_R\ge\operatorname{Var}(m_R)
 \ge \frac{c_A(1-\delta_R)^2}{\mathcal Q_R^2}
 \ge \frac{c_A'(1-\delta_R)^2}{\log^2(2+R)}.
\]
这一已支付下界可以随尺度衰减，不能称为固定正方差下限；H 常数与尺度族也不能省去。

对任意同一非空原尺度族 \(\mathcal S\)，EIV24 另证
\[
 \sup_{R\in\mathcal S}\mathfrak C_R<\infty
 \quad\Longleftrightarrow\quad
 \sup_{R\in\mathcal S}\mathcal Q_R<\infty.
\]
充分方向直接在该族由 bubble 上界推出 H，再使用已证明的成本上界；没有另取一个尺度子集或假设它与指定族有交集。常数可依赖所假定的 \(\mathcal Q\) 上界，原模型中的这个一致空间上界仍未证明。

## 4. 可以截断观测，仍须保留原平方结构

插入真正的两标记 mask \(h(a,b)\) 时，测试平方对应的四标记权重必为 \(h(a,b)h(x,y)\)。任意四标记事件，包括初始 \(\xi\) cap，不能未经论证替换这个乘积。

给定 \(\delta_0<1\)，可先固定一个宏观窗口倍数 \(L\)，仅在 \(|a|_\infty\le LR\) 观察重叠，同时保留完整物理目标 \(M_R,V_R\)。在 \(\delta_R\le\delta_0\) 的尺度，EIV13 给出
\[
 \operatorname{Var}\!\left(E[m_R\mid q|_{A_L}]\right)
 \ge \frac{(1-\delta_R)^2}{\mathfrak C_R}.
\]
该窗口随 \(R\) 增长。EIV19 还说明，保留相应两宏观盒的这族测试仍支付 \(\mathcal Q_R^2\) 成本。这没有证明所有可能重叠观测都必须支付相同成本。

## 5. 实际 completed selection 的缺口

令 \(\overline P_R\) 是保留两对原 prior、两份完整整数 current、实际记录和同一个 \(K_G\) 的原完整律。对真实 \(0\le j_R\le B_R\)，选中重叠密度为
\[
 h_{j,R}(q)=m(q)\,E_{\overline P_R}[j_R\mid q],\qquad
 0\le h_{j,R}\le B_Rm,\qquad \int h_{j,R}\,d\mu_q=b_R.
\]
其条件均值必须在真实联合律中计算。完整整数、活的第二 residual source、原外部平方和原 prior 均不被删除。\(b_R>0\) 与有界 \(B_R\) 本身不支付该密度对中心化偶测试的协方差。

PPD/RPF/BCR/WPV 的整个池系数 \(J_R\) 另有实际选中权重和四自旋乘积。EIV 的未选中方差下界未提供它的正符号或一致正下界，也没有把 WPV 上界反向使用。正的未选中方差、真实正响应、固定选中质量和最优 Gaussian 预测上界仍是不同义务。

## 6. 原绑定、时序与发布边界

本批保留作者54、来源准备66、完整审查154、作者接受30，共 **304 个原不可变绑定**。原四包的 **177 个 resident 文件**全部逐字映射；其中有外部路径的原 manifest 不被改写为新的相对路径。另有27个唯一外部对象，26个在当前 own tree 有精确旧路径和相同 blob 的已发布目标；唯一新副本是 GCV freeze，作用仅为证明作者接受 EIV review 的先后时序，不通过该副本采用 GCV 证明或其子绑定。304引用中266指向本批对象，38指向原有对象。

Root 在实际 main d7713db95404c390b69b6c474307a1be682eceeb 核得 own tree 仍为 095f7a4a7ab8b5c177d0f4d6baadbe830402af2b，与上一批实际完成的 WPV receipt 一致。所有13个 peer unit 只读；每次发布仍须以实际父提交建立树并作非强制带预期 SHA 的更新，保留并发推进。

Root 接收的旧准备、审查与作者接受均有独立的实际读回和核验记录；review 阶段的显示恢复与作者不同的执行历史照实保留。发布映射阶段的树条目/叶子数一次标签修正也写入其未冻结准备观察。没有数学程序或收到 helper 的执行/import/source。旧后台完全停止状态仍为 UNKNOWN，旧 checkout 未改，未确认的 Oct8 续接未被计为成果。

本报告形成时尚未预填远端提交成功；实际 commit、树差异和逐文件完整 UTF-8 核回只由执行后的发布 receipt 记录。此前 WPV 发布观察随本批保存，旧 frozen 对象不动。

## 7. 原题仍须完成的工作

本批支付了一个定量偶方差下界和一致四标记成本的空间判据。尚缺原临界模型中的一致空间比率控制或另一条能支付所需真实响应的论证，且这些概率估计即使完成，也须明确接回最初的完整连续极限义务。

原题仍要求实际 critical 最近邻自由零场 \(\mathbb Z^3\)、固定 \(c>0\) 与 \(\Delta\in(1/2,1)\) 的纯幂归一化、所有正实 mesh 的唯一完整 \(\mathcal S'\) 极限及全部 Schwartz 混合矩、非 Gaussian、OS/clustering、离对角光滑核和有限可容许完整 Möbius/SCT 共形。有限图恒等式、H 子族估计或本批审查状态不代替这些要求。
