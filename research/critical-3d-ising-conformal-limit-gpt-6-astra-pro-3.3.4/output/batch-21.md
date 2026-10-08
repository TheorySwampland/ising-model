# 第二十一批：原响应四标记局部化、实际重叠尺度与查询收支

2026-10-08 UTC（北京时间 2026-10-09）。Unit **Ising 3.3.4**。接续 main dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef；开始时本 unit 上批已发布的 391 个旧叶均未改变，其他 unit 的新工作只读吸收。**原三维临界 Ising 非高斯共形标度极限仍未解决，也没有针对原联合命题的严格否定。**

本批新增三份完整证明。它们分别把剩余问题限制到原响应的晚期历史、完成实际线性观察类的无限体积定义和截断控制，并明确恢复信息与原四阶亏损之间的额外项。原 source law、实际 covariance、物理标记与各自尺度量词均保持不变。

## 1. 新证据的入口

| 简称 | 主稿 | 非作者审查 | 最强范围 |
| --- | --- | --- | --- |
| SL | [四标记响应局部化](../work/source-prior-localization-batch21.md) | [root 完整审查](../work/review-source-prior-localization-batch21.md) | 同一 H-envelope 尺度族；真正原 NS response measure |
| LL | [实际线性重叠的尺度与完整空间](../work/linear-overlap-scale-completion-batch21.md) | [native 完整审查](../work/review-linear-overlap-scale-completion-batch21.md) | 每个固定完整 Gaussian 源的无限观察；cube 估计适用于所有实 \(R\ge2\) |
| AR | [allocation 查询与恢复残余](../work/allocation-reveal-recovery-batch21.md) | [scale 完整审查](../work/review-allocation-reveal-recovery-batch21.md) | 原 finite/countable reveal 恒等式；精确有限 Ising 点态反例；另列非物理比较 |

三份作者冻结稿中的“待审”描述保留其形成时间，最终审查状态由上表所链独立文件承担。每稿只有一份完整非作者数学审查；作者的自核、他稿的历史审查及导航核对不累计为额外独立票。原作者与共同作者在各稿开头已披露。

[只读接续审计](../input/remote-main-intake-batch21.md)列出全部 13 个现有 unit 的差分；[源索引](../input/batch21-source.json)绑定 24 个精确远端文件及各贡献者真实读取范围；[批次 manifest](../check/batch21-manifest.json)绑定本批实际文件。上批报告和回执均保持原位。

## 2. SL：把原响应的大部分质量放在宏观分离的四标记上

记完整 Gaussian 源 \(w_R(x)=e^{-|x|^2/(2R^2)}\)，\(F=Gw_R\)，\(V=E M_{w_R}^2\)，\(\delta=-\kappa_4(M_{w_R})/(2V^2)\)。原 pair prior 是
\[
 \pi(a,b)=w_aw_bG_{ab}/V,\qquad \rho(a)=w_aF_a/V.
\]
同行 P25、PR 已支付同 H 尺度上的初始先验矩；它们没有支付探索后的源比。本批保留这一精确界限。

四个 ordered 物理标记的初始有限测度为
\[
 \chi_4(a,b,x,y)=
 \frac{w_aw_bw_xw_y\,E(\sigma_a\sigma_b\sigma_x\sigma_y)}{V^2},
 \qquad \chi_4(1)=3-2\delta.
\]
在参考先验 \(\nu_4=\rho^{\otimes4}\) 下，GKS/Lebowitz 把其密度夹在一个 pair-density 乘积与三个配对乘积之和之间。由 PR 得
\[
 \|d\chi_4/d\nu_4\|_{L^q(\nu_4)}\le C_q,
 \qquad 1<q<2.
 \tag{B21.1}
\]
正规化后的 reciprocal density 还有所有固定 \(p>1\) 阶矩。这里的独立性只属于参考 prior；未把原 current 记录改成独立标记实验。

真正的新原律连接是
\[
 \boxed{\mathcal K_{\rm marks}(\mathbf u)
       =\chi_4(\mathbf u)K_{\rm kill}(\mathbf u)
       \le\chi_4(\mathbf u).}
 \tag{B21.2}
\]
\(\mathcal K\) 是上批 SRB 的原首次分离 response measure，其总质量
\(m_{\rm resp}=2-2\delta+l\)，\(0\le l\le\delta\)。
B21.2 来自 HR/KS 在可行查询前缀的逐目标 first-kill cancellation：原 source 分母被准确约掉，保留原四标记权和每个首次 killing 的概率。它不替换原完成记录的 terminal graph，也不使用原法则中不可能发生的 post-kill answer。

令 \(\Omega_{M,\epsilon,R}\) 表示四标记都在 \(Q_{MR}\) 内且两两距离至少 \(\epsilon R\)。B21.1–2 给
\[
 \widehat{\mathcal K}(\Omega_{M,\epsilon,R}^{\,c})
 \le \frac{C_q}{m_{\rm resp}}
       \big[e^{-cM^2}+(\epsilon+R^{-1})^3\big]^{1-1/q}.
 \tag{B21.3}
\]
重复标记没有从源律中删除；它们在右侧小距离事件内得到控制。

在该宏观 sector 上，所有六个初始 pair likelihood ratios 及四源初始密度都有统一正上下界。和 SRB20 合并后，若同一个 H 族内假定 \(\delta_R\to0\)，任意接近全部的原 response 仍可保留在这个 sector，同时其晚期
\[
 r_s^{xy}/G_G(x,y)
\]
发散。因而不能再把那部分质量归因于初始标记逃到远处、贴合在微观距离，或初始换权已经失控。尚缺的是后续真实历史的放大支付。没有证明这个小亏损分支存在，更没有用另选的 H 尺度与它非法取交。

### 同一先验仍不能许可更换配对 kernel

附节给固定四标记、不同 sourced-current pairing 的 total-current kernel 一个精确公式。设三个二点乘积为 \(p_i\)，\(d=-\kappa_4(\sigma_a,\sigma_b,\sigma_x,\sigma_y)/2\)，则
\[
 1-d_{\rm TV}(K_i,K_j)=\frac{d}{\max(p_i,p_j)},\qquad
 \operatorname{Aff}(K_i,K_j)=\frac{d}{\sqrt{p_ip_j}}.
 \tag{B21.4}
\]
统一到同一个 \(\nu_4\) 初始先验后，PR 与 Hölder 仍给
\[
 1-d_{\rm TV}(\widetilde P_i,\widetilde P_j)
 \le C_p\delta^{1-1/p},\qquad p>1.
 \tag{B21.5}
\]
这是实际模型的条件结论：若亏损趋零，改变 pairing 的两种完整 marked-total-current 法则仍接近互相奇异。所揭示的记录包含 marks 和总整数流；它不是 AR/LO 的 q-only 观察，不能据此推出隐藏符号恢复下界。

## 3. LL：完整实际线性观察与可控制的残差

在原 marked-sign 实验中，\(q_x=\sigma_x\tau_x\)，隐藏 sign 为 \(S\)。对确定实系数的有限线性统计量 \(T_a=\sum a_xq_x\)，真正的信号与矩阵是
\[
 k_x=E(Sq_x)=F_x^2/V,\qquad
 \mathsf B_{xy}=
 \frac{G(x-y)E[M_{w_R}^2\sigma_x\sigma_y]}V.
 \tag{B21.6}
\]
矩阵保留源诱导的第四矩，没有改用两个 vacuum 的 \(G(x-y)^2\)。

首先在三维二部格点上分别条件化两个子格，有限能量给原 spin Gram 矩阵
\(G_K\succeq\kappa_\beta I\)，其中
\[
 \kappa_\beta=\tfrac12\operatorname{sech}^2(6\beta_c)>0.
\]
源平方 Gram 矩阵的对角是 1，Schur 乘积遂给
\[
 \boxed{\mathsf B_K\succeq\kappa_\beta I.}
 \tag{B21.7}
\]
该常数对源宽度、有限观察集合和 signed 系数统一。

每个固定 \(R\) 下，\(k\in\ell^2\) 且 \(\mathsf B\) 每列在 \(\ell^2\)。由有限观察映射 \(a\mapsto T_a\) 的 closability 构造 Friedrichs 算子 \(\mathsf B_F\)，不假设无限矩阵有界。完整确定线性观察的最优恢复量为
\[
 \boxed{\Theta_\infty^{\rm lin}
   =\langle k,\mathsf B_F^{-1}k\rangle
   =\lim_{K\uparrow\mathbb Z^3}k_K^{\mathsf T}\mathsf B_K^{-1}k_K.}
 \tag{B21.8}
\]
有限集合的最优值单调上升，闭包正好是有限 overlap 统计量的闭线性张成；不是任意 \(\ell^2\) 系数都被声称有逐盒可和性。

对有限候选 \(a\)，定义
\[
 J(a)=2k\cdot a-a^{\mathsf T}\mathsf B a.
\]
本批给出精确误差及可用上界：
\[
 \Theta_\infty^{\rm lin}-J(a)
 =\langle k-\mathsf Ba,\mathsf B_F^{-1}(k-\mathsf Ba)\rangle
 \le\kappa_\beta^{-1}\|k-\mathsf Ba\|_2^2.
 \tag{B21.9}
\]
有限窗最优系数 \(a_K=\mathsf B_K^{-1}k_K\) 在窗内残差为零，因此遗漏增益由窗外的完整残差控制。这里的减项保留了窗外变量帮助抵消窗内噪声的作用；只估窗外 signal 的小量是不够的。

若 \(a\) 支持于 \(Q_m\)，对 \(L\ge2\max(R,m,1)\)，
\[
 \sum_{\|x\|_\infty>L}|k_x-(\mathsf Ba)_x|^2
 \le \frac{C}{L}
       \left(\frac{\chi_R}{R}+\|a\|_1\right)^2.
 \tag{B21.10}
\]
因此完整残差可以拆为有限内区的真实矩计算加明确尾界。实际临界矩本身仍需要严格输入；本稿不提供可任意调用的临界数值 oracle 或有限体积收敛速率。

## 4. 同尺度立方 observer 的真实大小

令
\[
 \chi_R=\sum_{\|z\|_\infty\le R}G(z),\qquad
 b_R=\sum_{\|z\|_\infty\le R}G(z)^2,
 \qquad a=1_{Q_R}.
\]
LL 对**全部实 \(R\ge2\)** 证明
\[
 \boxed{\Theta_{\rm cube}(R)\asymp
        \frac{\chi_R^2}{R^3b_R}.}
 \tag{B21.11}
\]
证明使用实际 \(F_x\asymp\chi_R\)、\(V\asymp R^3\chi_R\) 及 GKS/Lebowitz 对真正 \(\mathsf B\) 的夹界；非负 cube 系数使这里的逐项比较合法。它不将 entrywise order 用作 signed 矩阵的 Loewner order。

红外与 MMS 的插值给 \(b_R\le C\sqrt{\chi_R}\)。采用 plain unit 已完整证明的严格增长
\(\chi_R/R^{4/3}\to\infty\)，得到
\[
 \Theta_{\rm cube}(R)\ge c\frac{\chi_R^{3/2}}{R^3},
 \qquad R\Theta_{\rm cube}(R)\longrightarrow\infty.
 \tag{B21.12}
\]
这给出真实全尺度的定量下界，仍允许 \(\Theta_{\rm cube}\to0\)。cube 的统一正恢复比例等价于其 normalized bubble cost
\(R^3b_R/\chi_R^2\) 有界；这里没有证明该成本有界，也不把该等价推广到全部 signed 最优观察类。

上批 LO 的充分判据在完整线性空间中仍有效：
\[
 \delta_R\ge
 \left[\frac{3\Theta_\infty^{\rm lin}-1}
              {1+\Theta_\infty^{\rm lin}}\right]_+.
 \tag{B21.13}
\]
因此真正需要的是至少 \(1/3+\eta\) 的统一恢复比例，届时有
\(\delta_R\ge9\eta/(4+3\eta)\)。本批没有取得这一 gap。仅从两点部分给出的证书 \(H_a^2/(E_a+2J_a)\) 本身至多 \(1/3\)，因为原 Gram 分解给 \(E_a+2J_a\ge3H_a^2\)。继续优化一个已删除第四响应的证书不能自动越过该阈值。

## 5. AR：恢复信息多出一个真正需要支付的正项

令 \(\mu\) 为原无权 allocation law，\(f,g\) 为两个 sign source 的原密度；\(m=(f+g)/2\)、\(d=(f-g)/2\)、\(r=d/m\)。本节的 \(m\) 是 coloring density，与 SL 的 \(m_{\rm resp}\) 无关。查询历史上的条件量均先在同一个 \(\mu\) 下定义。

peer 已有的第四亏损增量为
\[
 c_t=-p_t(1-p_t)\Delta f\,\Delta g\ge0,\qquad
 E_\mu\sum c_t=\delta_K\le\delta.
\]
实际 sign-law 的解释方差增量乘回历史密度 \(m_t\)，记为 \(i_t\)。新精确分解是
\[
 \boxed{
 i_t=
 \frac{m_t(1-r_t^2)}{m_t^+m_t^-}\,c_t
 +\frac{p_t(1-p_t)m_t}{m_t^+m_t^-}
      (r_t\Delta d-\Delta m)^2.}
 \tag{B21.14}
\]
两项都非负，\(E_\mu\sum i_t=\Theta_K^{\rm all}\)。这里是所有 q-only 函数的最优恢复，不能与 LL 的线性量混同。第二项是 posterior normalization 的残余，不等于 \(\operatorname{Var}(m)\) 的增量。

这不仅是一个形式上的遗漏警告。真实有限 Ising 图 \(a-v-b\) 加独立点 \(c\)，两边 \(\tanh J=1/3\)，源 \((w_a,w_v,w_b,w_c)=(1,0,1,1)\)，在历史 \(q_a=q_b=+,q_c=-\) 后查询 \(v\)，有
\[
 c_t=0,\qquad
 i_t=\frac{6912}{1732373}>0.
 \tag{B21.15}
\]
此值由真实 \(2J\) agreement-domain susceptibility 和直接 replica 枚举分别得到。把 \(w_v\) 改成 \(\epsilon>0\) 后，\(c_t=O(\epsilon^2)\) 而 \(i_t\) 保留正极限。因此不存在只依该固定图、耦合而对全部严格正源成立的点态 \(i_t\le Cc_t\)。这排除一个具体支付步骤，不否定原 critical Gaussian source 的平均预算。

非物理 diluted block-event 比较进一步说明：即便有条件 FKG、统一 finite energy 和这里列出的密度阶乘矩预算，亏损趋零仍可伴随恢复比例趋向 \(\alpha^2/2>0\)。该比较没有实际 Ising \(X=w\cdot\sigma\) 或 \(2J\) 域 susceptibility 来源，只用于判定这些抽象假设不足。

另一项实际有限校准由 root 提供、AR 独立重建：四个独立 dimer 在 \(t=1/3\)、各点等权下，
\[
 \Theta_{\rm opt}=4/21>3/16=\delta,\qquad
 \Theta_{\rm opt}-\delta=1/336.
 \tag{B21.16}
\]
故普遍的 \(\Theta_{\rm opt}\le\delta\) 猜测已失败。它不否定更大常数的比较、趋零模量、LO 已证明的上界或临界平均估计。

## 6. 组合后最具体的下一项缺口

native 在 SL 冻结后提出，将 SL18 保留区域再与既有 HR22 的累计 Gaussian query clock 相交。root 写出以下组合，另由 response 核对其法则和量词。它不算对 SL/LL 再增加完整独审票。

若额外要求首分离查询前、含当前 origin 的 clock 不超过 \(s\lambda_R\)，丢失的 normalized response 质量至多
\[
 \frac{l+\min\{24/s,576/s^2\}}{m_{\rm resp}}.
 \tag{B21.17}
\]
这是可预测的查询前分数。因而在假定的小亏损 H 分支上，可同时保留：四标记宏观分离、所有初始密度上下有界、clock 为 \(O(\lambda_R)\)，且晚期源比放大很大。不存在 post-kill terminal graph 替换。

把原 full-\(G\) first-separation cut account 明确写成有限测度
\[
 \mathcal L(f)=\frac1V E_\mu
    \sum_{x,y:s<\infty}w_xw_y\,G_G(x,y)\,f,
 \qquad \mathcal L(1)\le l\le\delta.
\]
在同一原记录／目标空间上令 \(a_s=r_s^{xy}/G_G(x,y)>0\)，则
\[
 \mathcal K=a_s\mathcal L.
\]
对任何保留事件 \(E\)、\(p>1\)、\(\delta>0\)，Hölder 给
\[
 \boxed{\int_E a_s^p\,d\mathcal L
 \ge \frac{\mathcal K(E)^p}{\mathcal L(E)^{p-1}}
 \ge \mathcal K(E)^p\,\delta^{1-p}.}
 \tag{B21.18}
\]
当 \(\mathcal K(E)>0\) 时 \(\mathcal L(E)>0\)；若前者为零则只保留平凡非负界。若 \(\delta=0\)，应先由 \(\mathcal L=0\)、\(\mathcal K=a_s\mathcal L\) 处理，不使用负幂表达式。

这指出下次需要控制的确切对象：同一原后期历史上的源放大，与原 cut energy／几何的联合平均。对保留质量有固定正下界的 \(E\)，其 \(p\)-矩在一个假定 \(\delta\to0\) 分支上被迫发散；若能在实际三维模型中证明相应统一上界，就能排除该分支。目前没有这个上界。初始 prior 的 Hölder 不能再次充当这一新估计，因为在该 sector 上初始密度已经上下有界。

并行的 overlap 路线已有完整变分与截断接口，下一项需真实第四响应或充分强的恢复 observable；AR 又要求这种论证保留 B21.14 的残余项及实际历史权。三种界面互相约束，却没有自动补出统一正幅度。

即使先取得某个 H/SQ 族的正幅度，仍必须另补原题的全实尺度和固定纯幂／全场唯一性。已付的方差规范子序列 OS、聚类与解析性继续保留；全 Möbius 协变仍需原生 Ward／几何误差闭合，不能从本批信息恒等式直接推出。

## 7. 计算、修订与发表边界

SL、LL 及其完整审查采用解析证明，没有运行新的数学 checker，也没有重跑旧批次的全套程序。文件 hashes、来源复制、树差分和链接核验不算数学测试。

AR 的唯一新 [checker](../check/allocation_reveal_recovery_batch21.py) 及 [最终作者结果](../check/allocation_reveal_recovery_batch21_result.json) 使用精确有理数，覆盖 6,776 个 physical replica atoms、64 个完整 reveal orders、988 个 reveal nodes、3 个实际局部 history、独立 dimer 的 256 个 spin atoms，并另外明确列出非物理比较的阶乘矩与 finite-energy 检查。64 个 orders 和 228 个零费用／正信息节点包含比较实验，不能宣称全是临界或物理例。

作者起草期共四次执行：初始 reveal-only 版本通过，两个中间版本在错误硬编码校准分数上失败，最终代码的唯一一次执行通过。没有虚构未保存的中间版本身份。完整非作者审查对最终新代码作一次临时副本复跑，绑定和结果一致性见对应 review；不会执行被导入的 RL 旧 checker main。

发布只新增本 unit 文件并更新本 unit 六个导航文件；三个主稿、独审及其他既有研究文件保持冻结。实际发表前重新核对 main 与全部旧叶，以最新 actual commit/tree 为 parent/base tree，使用 expected_sha 和 force=false。只有远端操作成功且实际读回后，才在单独 publication receipt 记录 commit、树与完整 payload；本文不预填成功提交号。

