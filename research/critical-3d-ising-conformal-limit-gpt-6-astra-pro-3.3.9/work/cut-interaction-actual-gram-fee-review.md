# CIG-author-v1 的完整非作者、非盲数学审查

Ising 3.3.9；审者 **Lacia /root**；2026-10-12 UTC。实际数学作者为 **/root/repeated_sector_bounds**。

**结论：PASS。** 本票完整审查最终冻结主稿的 CIG1–25、全部未编号推导、来源、原法与极限边界。声明范围内必改数学 0、未解决 blocker 0、作者冻结后候选数学修补 0。这是一张新的指定完整非作者、非盲审票；不是原三维共形极限的证明，也不为任何祖先增加审票。实际作者接收须在作者亲自全文读完本票之后另行记录，本文不预填该动作。

## 1. 精确审查对象、角色与实际读取

| 对象 | Bytes / LF / CR | SHA256 | Git blob |
| --- | --- | --- | --- |
| cut-interaction-actual-gram-fee.md | 24653 / 352 / 0 | 666c594bc096d973c6f83af43ac0dae994d2dae8851c81569575ec2306e27622 | 9f57c0dc0a3f013a4c87699d4c864150f3fd37ad |
| cut-interaction-actual-gram-fee-author-freeze.json | 19297 / 274 / 0 | 998f1ccb60389090870c6917981a512db5f4ebad726602c64168ebfee4d43ff2 | 5e0c39f35e76f8a6e79ad7df02a1b63997ba1f41 |

本人实际全文读完主稿 **1–180、181–352**，freeze **1–145、146–274**；四个返回均完整。随后独立重建以下证明。15:42:01 UTC 的行政核验逐字段核同 freeze 内15个不同路径对象（主稿、旧 checkpoint、13项来源／闭合链记录），再核 freeze 本身，共16件。身份核验不是语义阅读；旧 checkpoint 只核身份，本票不审它、不给它一票。各文件保持原样。

Root 在冻结前只给后继目标与范围，并接收限定结果摘要；没有打开形成中的 checkpoint，没有向作者提供切口公式、推导或修补。作者独立形成主稿。Root 先前是 CBG 的指定审者，与作者有已披露团队历史，因此本票是非盲审查。source_split_review 对作者提供的只是旧来源读深／定位；它没有形成或审查 CIG。后续未冻结研究也不进入本票。

本票的“完整”覆盖当前352 LF作者主稿。它不表示全文重审所有引用祖先或外部文献。

## 2. 精确原实验：CIG5–9

保留有限自由零场、所有有限 \(J_e\ge0\)、完整 \(w\ge0\) 与所有原率 \(q_i\ge0\)。\(G_0\) 是原完整图的零场相关矩阵，\(F=G_0w\)，\(f_k=\sqrt{q_k}F_k\)，\(A=\sqrt QG_0\sqrt Q\)，\(\rho=\|A\|_{\rm op}\)。

原观察为 \(z(t)=t\sqrt Q\,\sigma+W(t)\)。每个输出坐标使用同一个原自旋样本，\(q_i=0\) 时仍有该坐标的纯噪声。实际字段 \(h_i=\sqrt{q_i}z_i\) 与主稿的 \(tq_i\sigma_i+\sqrt{tq_i}Z_i\) 一致。所有辅助量只服务于估计这个原输出下的期望。

CIG7 的两电流组件分解正确：原零源 current partition 是主稿归一为 \(2^{-|U|}\) 的 spin partition。根组件内部权 \(W_{xk}(C)\) 与两份完整补域零源 current partition 相乘，再除 \(Z_V(0)^2\)。因此
\[
 \widehat Q_{xk}(C)=W_{xk}(C)
      [Z_{V\setminus C}(0)/Z_V(0)]^2,\qquad
 \sum_C\widehat Q_{xk}(C)=G_0(x,k).
\]
再按原 \(w_x\) 求和并除 \(F_k\)，得到确切原 \(Q_k\)。这与先取原 \(w_xG_0(x,k)/F_k\) source mixture 再抽 sourced-plus-vacuum 一致。\(x=k\) 的奇源虽相消，物理根仍保留；它将在 CIG23 的正原子中实际使用。

零场 domain monotonicity 只给逐项 \(0\le B_C\le A\)。这足够比较 Hilbert–Schmidt 元素平方，不需要 \(B_C\succeq0\) 或任意外场下的删域 Loewner 单调性。原
\[
 T_0=4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,\quad
 \Pi_0(k,C,D)=4f_k^2Q_k(C)Q_k(D)
                 \langle B_C,B_D\rangle_{\rm HS}/T_0
\]
保留了均值在平方内、一次 Gram 权及全部有序观察标签。在主动根 \(f_k>0\) 上，\(q_k>0\)，两组件均含 \(k\)，故 Gram 内积至少含 \(B_C(k,k)B_D(k,k)=q_k^2\)。这保证主动通道的原 \(T_0>0\)。不存在主动根时不构造 \(\Pi_0\)，原 raw 通道为零。

CIG9 可直接从两 Gaussian 混合密度推回：
\[
 p^0_{C,t}/p_t=e^{tM_C/2}R_C,\quad
 E_{P_t}R_C^2R_D^2
 =e^{-t(M_C+M_D)}
   \int (p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}.
\]
共同输出、交集的两次质量和、第三逆密度全部保留。后文没有在这里换法或除掉 normalizer。CIG5–9 为已付 RP/CBG 接口的准确复用。

## 3. 切口 comparator 与均值差：CIG1、10–14

### 3.1 保留所有信号坐标的辅助 prior

固定任意 \(C\subset V\)，把恰好跨越 \(\delta C\) 的耦合归零。这样得到在全部 \(V\) 上的有限概率
\(\mu^{\rm cut,C}=\mu_{C,0}\otimes\mu_{V\setminus C,0}\)；不是把 \(C\) 的观察率删去。两种 prior 的信号范数都是同一确定数 \(M_V=\sum_iq_i\)，因此实际密度比中 \(e^{-tM_V/2}\) 完全相消：
\[
 \ell_C=p^{\rm cut,C}_t/p_t
       =\zeta_C\zeta_{V\setminus C}/\zeta_V
       =\zeta_CR_C.
\]
零场自由 \(\mu_{C,0}\) 的自旋均值为零。对任意混合符号的实 \(z_C\)，
\(\zeta_C=E e^{s_C\cdot z_C}\ge e^{E(s_C\cdot z_C)}=1\)。
所以 \(0<R_C\le\ell_C\)。这里不需要字段正性，也不需要 \(C\) 连通；空、全 \(C\) 同样包含。

### 3.2 对切口强度插值的有限 FKG 计算

只把切口边乘以 \(\theta\in[0,1]\)，其余原耦合不动。在固定任意实外场 \(h\) 下，函数
\[
 U_{uv}^{\pm}=\sigma_u+\sigma_v\pm\sigma_u\sigma_v
\]
确为逐坐标递增：翻转端点 \(u\) 的增量为 \(2(1\pm\sigma_v)\ge0\)，对 \(v\) 同理。FKG 因而给
\[
 0\le\operatorname{Cov}(\sigma_i,U_{uv}^{\pm})
 \quad\Longrightarrow\quad
 |\operatorname{Cov}(\sigma_i,\sigma_u\sigma_v)|
 \le\operatorname{Cov}(\sigma_i,\sigma_u)
   +\operatorname{Cov}(\sigma_i,\sigma_v).
\]
此式没有额外因子2，对 \(i=u\) 或 \(i=v\) 也合法。随后 DSS Corollary 1.3 在当前有限 \(\theta\)-图的任意实场下逐项控制两 covariance；零场 GKS 再将 \(\theta\)-图的相关上界提高到原完整图 \(G_0\)。因此 CIG12 的常数与方向正确。DSS 没有被用来声称任意场随场强单调。

有限 spin sums 可直接微分：
\[
 \partial_\theta E_{\theta,h}\sigma_i
 =\sum_{uv\in\delta C}J_{uv}
              \operatorname{Cov}_{\theta,h}(\sigma_i,\sigma_u\sigma_v).
\]
从0积分到1后，两端点各收到 \(J_{uv}\) 的一次收费，恰好是
\(b_C(v)=\sum_{e\in\delta C,\ v\in e}J_e\)。乘回原 \(\sqrt{q_i}\) 再平方求和，得到
\[
 |\Delta_i(z)|\le\sqrt{q_i}(G_0b_C)_i,\qquad
 \|\Delta(z)\|^2\le K_C=b_C^{\mathsf T}G_0QG_0b_C .
\]
原图的 \(G_0,Q\) 不随辅助 prior 改算；估计对每个字段成立，故也是每个实际时间的统一 score 界。零率处的坐标就是零，无逆率步骤。

### 3.3 确定性矩阵费用

令 \(H=G_0^{1/2}QG_0^{1/2}\)。它与 \(A\) 有相同非零谱，且两者 PSD，所以 \(H\preceq\rho I\)。夹乘 \(G_0^{1/2}\) 给真正的零场矩阵不等式
\(G_0QG_0\preceq\rho G_0\)。再用 \(b_C\ge0\)、\(G_0(i,j)\le1\)：
\[
 K_C\le\rho\,b_C^{\mathsf T}G_0b_C
       \le\rho(\textstyle\sum_vb_C(v))^2
       =4\rho(\textstyle\sum_{e\in\delta C}J_e)^2.
\]
因此 CIG14 不是错误的 posterior 删域 PSD 比较。固定有限图和原率、让切口 \(J_e\) 趋零时，\(G_0\) 与 \(\rho\) 有有限一致界，故 \(K_C\to0\)。这只是有限模型的连续性方向，没有任何扩大到 growing-volume 的暗含常数。

## 4. 原实际输出中的 likelihood 矩：CIG2–3、15–18

对任意有限信号 prior，
\[
 L_\mu(t,z)=E_\mu e^{s\cdot z-t\|s\|^2/2}
\]
满足 \((\partial_t+\tfrac12\Delta_z)L_\mu=0\)；
\(m_\mu=\nabla\log L_\mu\) 是该 prior 在实际 Gaussian observation 下的 posterior mean。沿任何本实验的连续输出、其二次变差为单位矩阵，Itô 给
\[
 d\log L_\mu=m_\mu\cdot dz-\tfrac12\|m_\mu\|^2dt .
\]
原 full prior 下，有限 Bayes/Girsanov 公式使 \(z_s\) 是常信号观察到时间 \(s\) 的充分统计量，故
\(m_{\rm full}(s,z_s)=E[s\mid\mathcal F_s^z]\)。
于是 \(W^{\rm full}=z-\int m_{\rm full}ds\) 为连续观察滤过中的 martingale，二次变差为 \(tI\)，从而是 Brownian motion。这里用的不是把 planted noise 未经处理当作观察滤过中的 Brownian motion。

对两种 normalized full-signal priors 相减可精确得到
\[
 d\log\ell_C
  =\Delta\cdot dW^{\rm full}-\tfrac12\|\Delta\|^2dt,\qquad
 \ell_C(0)=1.
\]
利用刚证 \(\|\Delta\|^2\le K_C\)，对任何 \(p\ge1\)：
\[
 \ell_C(t)^p
 =\mathcal E(p\!\int_0^t\Delta\,dW^{\rm full})
   \exp\!\left[\frac{p(p-1)}2
                       \int_0^t\|\Delta\|^2ds\right].
\]
有限固定模型中 integrand 有确定上界，Novikov 在每个有限时间区间成立，前因子的期望为1。后因子被确定的 \(e^{p(p-1)tK_C/2}\) 控制，因此无需两个因子独立，仍有
\[
 E_{P_t}R_C^p\le E_{P_t}\ell_C^p
              \le e^{p(p-1)tK_C/2}.
\]
\(t=0\) 由初值直接成立；\(p=1\) 给 \(ER_C\le1\)，与原精确 \(ER_C=e^{-tM_C/2}\) 相容。固定集结论无需适配或 \(\rho\le1\)。

再在同一 \(P_t\) 下取 Cauchy–Schwarz，\(p=4\) 的系数为6，再各开一次平方根：
\[
 N_{CD}\le e^{3t(K_C+K_D)},\qquad
 \mathcal L(t)\le E_{\Pi_0}e^{3t(K_C+K_D)}.
\]
这验证 CIG2–3、17 的所有常数；\(C,D\) 没有变为独立输出。最后一步是对原 \(\Pi_0\) 求和，未使用 cut model 的 current、Gram 或 \(T_0\)。

若原率为 \(q_i=w_R(i)/\lambda_R\)，代入 \(K_C\) 即得 CIG18。均匀三维最近邻时 \(b_C(v)=Jd_{\delta C}(v)\)、\(d_{\delta C}\le6\)。这两项只是明确的原费用表达式；主稿准确保留了其一般指数矩、原无限体积极限及 normalized Gram passage 的未付状态。

## 5. 三维有限原家族：CIG4、19–25

### 5.1 率、Schur 上界和实际谱下界

偶数 \(L\ge4\)、\(n=L^3\) 的自由立方盒保持全部最近邻边，固定 \(0<J<\infty\)，原有限 source 为 \(w_x=e^{-|x|^2/(2L^2)}\)。取 \(c=e^{-3/2}\) 是合法的粗下界；盒中真实最小权更大，不影响证明。定义此有限实验自己的
\(\lambda_L=\max_i F_i\)、\(q_i=w_i/\lambda_L\)。由 \(G_0(i,i)=1\) 与 \(0\le G_0\le1\) 可得
\[
 c\le F_i\le n,\quad c\le\lambda_L\le n,\quad
 c/n\le q_i\le1/c,\quad q_iF_i\le w_i.
\]
取正向量 \(u_i=w_i/\sqrt{q_i}\)，则
\((Au)_i=\sqrt{q_i}F_i\le u_i\)；
非负矩阵的 weighted Schur/Perron 界给 \(\rho\le1\)。

设 \(\chi_{\max}=\max_i\sum_jG_0(i,j)\)。有
\(A\ge(c/\lambda_L)G_0\) 逐项，故 Perron 单调性给
\(\rho\ge(c/\lambda_L)\|G_0\|\)。
最大行的 Euclidean 范数至少是其行和除 \(\sqrt n\)，又至多 \(\|G_0\|\)，而 \(\lambda_L\le\chi_{\max}\)。因此
\[
 \rho\ge c/\sqrt n .
\]
这个弱而足够的下界没有使用任何临界指数、无限 susceptibility 或 box-to-infinite 识别。

### 5.2 完整几何和真实 current 原子

CIG21 的 \(C_L\) 由每个偶 \(x\) 平面去掉 \((y,z)=(1,0)\)，再加上奇 \(x\) 平面的 \((0,0)\) spine 点组成。每个平面剩余方格连通，spine 连通所有平面。计数为
\((L/2)(L^2-1)+L/2=n/2\)。

对补集中普通奇平面点，相邻偶平面的对应点在 \(C_L\)；自由 \(x\)-边界也至少有一个这样的相邻平面。例外 \((1,0)\) 点通过本平面 \((0,0)\) spine 相邻。偶平面被删的点也由同一相邻 spine 支付。因此每个补集顶点都是真正外邻接点：
\[
 r(C_L)=n/2.
\]
主稿记录的内部顶点也全有补集邻点正确，但不是概率下界前提。

在原 source mixture 中保留重复端点 \(x=k\in C_L\)。第一 current 在 \(C_L\) 任意 spanning tree 每条边占据2，第二 current 全零，其他边也置零。每个 vertex 奇度为零，两个 source 均为空；marked root 仍在，positive union 恰是完整连通 \(C_L\)。所以它是 CIG7 的一个真实正权项。记
\(\eta_J=\min(1,J^2/2)\)，\(a_J=|\log\eta_J|\)，则其内部权至少 \(e^{-a_Jn}\)。

无外场归一 partition 满足
\(Z_V(0)\le e^{3Jn}\)、\(Z_{V\setminus C}(0)\ge1\)。后一个由独立 fair spins 的 Jensen 直接成立。原 source 权 \(w_k/F_k\ge c/n\) 与两份 partition 比因此给
\[
 Q_k(C_L)\ge(c/n)e^{-(a_J+6J)n}.
\]
这不是把一个未归一或新 auxiliary current 的原子移到原 \(Q_k\)。

### 5.3 原 Gram 分母与发散的确切对象

记 \(h_J=a_J+6J\)。主动根有
\(f_k^2\ge c^3/n\)、\(g_k(C_L,C_L)\ge c^2/n^2\)。
适配给 \(\sum_k f_k^2\le\sum_k w_kF_k\le n^2\)。
又由逐项 \(0\le E B_C\le A\) 和 \(A\succeq0\)：
\[
 \|E B_C\|_{\rm HS}^2\le\|A\|_{\rm HS}^2
 \le\rho\,\operatorname{tr}A\le n/c,\qquad
 0<T_0\le4n^3/c .
\]
代入一次 Gram 权的原 \(\Pi_0\)，所有幂次为
\[
 \frac{4(c^3/n)(c^2/n^2)e^{-2h_Jn}(c^2/n^2)}
             {4n^3/c}
 =c^8n^{-8}e^{-2h_Jn}.
\]
这里两份 \(Q_k\) 原子、一次 \(g\)、原 \(T_0\) 都不能少；作者均已保留。

最后 \(r(C_L)^2+r(C_L)^2=n^2/2\)，
\(26\rho t\ge26ct/\sqrt n\)。在该单一原 Gram 原子上得到旧 CBG 充分费用的下界
\[
 c^8n^{-8}\exp(13ct\,n^{3/2}-2h_Jn)\longrightarrow\infty
 \quad(t>0).
\]
所丢掉的 \(t^2\) 项非负，主导 \(n^{3/2}\) 的正项压过线性与对数项。CIG4、25 的全称时间量词和有限立方盒序列因而正确。

这一结论严格指向旧 \(r^2\) 指数**充分费用**。一个上界的右端发散不能推出实际 \(N_{CD}\) 或 \(\mathcal L\) 发散。允许选择原临界正 \(J\) 也不改变有限 \(\lambda_L=\max F\) 的定义；它没有变为固定完整无限 Gaussian 的 \(\lambda_R\)。主稿没有作这些错误升级，也没有宣称新 \(K_C\) 费用在同族必然可付或不可付。

## 6. 完整覆盖结论和原目标边界

| 主稿条目 | 核查内容 | 结论 |
| --- | --- | --- |
| CIG1–4 | 原切口费用、实际矩、原 Gram 平均与精确旧费用反例对象 | PASS，按有限声明域 |
| CIG5–9 | 完整原 source/rate/current、一次 Gram、\(T_0\)、共同输出与第三逆密度 | PASS，旧接口准确复用 |
| CIG10–11 | same-norm full-signal cut likelihood，任意实场 Jensen | PASS |
| CIG12–14 | 有重合指标的 FKG、DSS、耦合插值、端点收费、零场 PSD 夹乘 | PASS |
| CIG15–17 | actual innovation、Novikov、原 \(p\) 矩及两个4矩平方根 | PASS |
| CIG18 | 原 proportional rate 的精确表达式与3D degree | PASS，额外指数费用未付 |
| CIG19–20 | 全正有限适配、\(\rho\le1\) 与 \(\rho\ge c/\sqrt n\) | PASS |
| CIG21–22 | 任意偶 \(L\ge4\) 的连通性、精确半体积和全部外邻点 | PASS |
| CIG23–24 | 重复 root 真 current 原子、partition 比、真实 Gram 分母与 \(c^8n^{-8}\) | PASS |
| CIG25 | 每个固定正 \(t\) 的旧费用发散；有限／无限归一化区分 | PASS |

全部未编号文字也已审查：auxiliary prior 只作为 likelihood comparator；不把 coupled observations 拆成两份；非主动根与零率不造成零除；CIG14 不假设删域 Loewner；新费用不普遍小于旧费用；无 moving \(H\) 张量预算；无原三维完整 Gram 过限或原固定正第四振幅。

原题固定 \(c>0,\Delta\in(1/2,1)\)、全部正实 mesh 的唯一同一非 Gaussian 场、全部实 Schwartz 混合矩、完整 scalar OS／聚类、光滑分离核和 Möbius／SCT 协变均仍 OPEN。本票闭合的是当前有限结果的数学审查，不缩减该联合目标。

## 7. 本审者的实际来源范围与先行归属

- **CBG 四件闭合链**：主稿426 LF、freeze433 LF、本人写作并全文自读的审票286 LF、实际作者接收91 LF，均为上一批本人的真实完整读取，身份本轮复核。CIG 完全保留其原公式和已付有限环结果。本票没有成为 CBG 的第二审票。
- **RP 主稿／review**：266／217 LF 的既有本人全文读深从 TCP／CBG 采用链复用；本轮核同 016dbf0d0bddadbda6910aa0f24852657732f497／d8ba732cb9a75395b695a3120ae7a3bfea6b6e9e。CIG7–9 的 current／tensor／actual quotient 为其先行内容。GL 的既有森林结果与原有完整阅读、闭合身份保持，不因新 cut comparator 改写。
- **DSS 原论文的确切输入**：本人本轮再次直接打开 [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)，完整核读可见48–81行的有限模型、吸收 \(\beta\) 的 convention、pins、Theorem 1.1、Corollary 1.3 和两个反单调性提醒。只采用任意实场 finite covariance cap，不宣称完成全论文证明审计。工具额外返回的后文不增加 adopted proof scope。
- **APM v3**：本轮直接读主稿115–178，覆盖 APM9–11 的共同删除、原 actual 密度比较和 no-Gram-transport 限制。主稿 exact blob a58ef5bc76e30d552bd4012a3f9f957e4f5a2368。这里的旧 \(e^{\pm6H}\) 固定 pair 费用与 CIG 的时间乘 score-square 上界各有自己的域；不声称一般密度比较思想新颖。
- **KH**：本轮直接读主稿175–283／319 LF，核旧 star、weak-link、重合 root 的正支持和尚不能否定 summed average 的界限；blob 1ef076b7b482cf292b887e88fffdd1e751031a5e。只作这些段落的先行比较，不把本轮 hash 核验或作者全读范围写成本人新全读。
- freeze 中其余 comparison review／acceptance 的精确身份全部核同；这不自动增加本轮正文阅读。作者的 bounded rg 去重搜索及 source_split_review 的源范围回执不当作全库无先例的证明。

这张票的新增分析是对已经冻结的作者证明进行完整重建；没有向形成中的主稿贡献步骤。数学程序、数值积分、模拟、枚举、CAS 均未运行；Python 仅经 uv 用于行政 text／JSON／五身份核对。旧文件、其他 unit、共享目录和远端未因本票写作而修改。最终审票全文自读和其五身份在交付时另行绑定，实际作者接收待其真实发生。

