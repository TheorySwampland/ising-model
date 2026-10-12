# Ising 3.3.5：2026-10-12 远端增量、来源与并发审计

审计者：/root/remote_delta_oct12。研究 unit 仍为 Ising 3.3.5。先执行只读远端审计；root 于本轮明确指定本目录中的本报告与来源 JSON 后，才写这两件新文件。其他文件、其他 unit、仓库共享文件与所有 Git refs 均未修改。本报告不是其他 unit 的新增正式独立审票，也不是本 unit 后续数学稿的作者贡献。

## 1. 原问题、此次实际读域与当前结论

原问题保持指定的三维、零场、单位最近邻临界自由无限态。要找到一个固定 c>0 和一个固定 \(\Delta_\sigma\in(1/2,1)\)，使
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)
\]
沿全部正实 a↓0 收敛到同一个随机温和分布；全部实 Schwartz 混合矩、非高斯边缘、完整标量 OS/欧氏不变/反射正性/聚类、光滑分离点函数、单位 Riesz 二点核及全部有限可容许 Möbius/SCT 协变须属于同一场。本轮审计没有发现完整联合命题已经解决或已被针对确切模型严格否定的证据。题面原件身份来自本 unit 已发布恢复记录：input/problem.md，blob a7f72f81c2525372171d0ae3b6470d77a32bf8c6；本审计没有把该旧原件再读一遍记作新阅读。

比较起点分层保留：上一轮完整十四 unit 导航为 36dd5e1c；上一轮最后实质增量报告到 6b6ea3a5；4d43a8bb 当时只做了最新元数据核对。本轮重新取得真实远端数据，而未依赖本地部分目录充当当前 main。

本轮完整逐行阅读七份新数学主稿，共 2080 LF：SSG 421、CMS 233、QAC 170、ACM 244、P57 423、Ising 3 的自由表面 383、susceptibility 谱/空间逃逸 206。另完整读 ACM 独审 305 LF 和 P57 独审 151 LF。对其余新批次完整读报告；其证明和来源祖先未因此变成新全文审查。每一件的实际 blob 与显示范围在第 8 节和来源 JSON 中给出。

最相关的新变化是：3.3.3 已在一个明确的 bounded-density、正完成质量、指定 Binder-collapse family 上，补出了实际选中乘积二矩的正下界，并接到原全 Gaussian 通道；3.3.1/3.3.4/3.3.2 将原 NS 物理费用的已付区域进一步扩大。这些结果均保留自己的 current 法则、source bias、停止和归一化，尚未支付本 unit 的原始 \(\Pi_0\) 相对累计控制，也没有关闭固定正 Gaussian 观测强度的非线性余量。

## 2. 当前远端及并发边界

本轮从 root 报告的 a5e43eafdec75094934a3994c067addd6abacd39 开始。01:20 UTC 左右首次实际 main GET 已是 045d9444479a54e11356834dc8fe7e98b03fbe9f，即 3.3.10 的 B13 发布回执；其唯一父提交为 a5e43eaf。01:24:34 UTC 再取 main，已是 52773826ead96e1c6962d6f6fef2bff23eb7b55d，即 3.3.7 的 B12 实质提交，唯一父提交为 045d9444。

最新完成 root/research 元数据检查的固定快照：

| 对象 | 确切身份 |
|---|---|
| main commit | 52773826ead96e1c6962d6f6fef2bff23eb7b55d |
| root tree | 0bf88ed6216482c9a34a097e4341d5c21c81e1cf |
| research tree | ec2b7e7cd35d578cd10ab6093c8a079d1a1a596b |
| 本 unit main subtree | 43efe4bf946a04bc3f73f2153750742d778fba7f，仍未变 |
| main AGENTS.md | 0f0b092d419aeb62b1cccce22a8c66929b38e05a，817 B，已完整读取 |
| 恢复分支 | research/ising-3.3.5-checkpoint-20261009-1443-98b049 |
| 同次恢复分支 ref GET | cbe6d6ceda460b3513f3ddf9b3b2867a5ef2cd09，未变 |

所有上述 root/research tree 响应均非截断。AGENTS2 只读取树元数据，未读取正文。局部 AGENTS.md 亦全文读过，内容与远端是不同版本，未修改二者。

4d43a8bb→a5e43eaf 的 compare 返回 ahead、14 commits、293 paths，变化仅在 Ising 3、3.3.10、3.3.2、3.3.3、3.3.4、3.3.8。a5e→045 是 3.3.10 metadata receipt；045→527 是一项 3.3.7 提交、21 paths。完整 research 边界逐项对比 6b6ea3a5 与 045，再检查 527，表明本轮所涉及的新 unit 为下表九项，另五项沿用前一轮读域。

branches?per_page=100 在本次响应中只返回 main 与上述恢复分支；open pulls?state=open&per_page=100 返回空列表。它们只是可见 GitHub 活动。提交列表表明确有其他 unit 并发写 main；无 open PR 不等于没有后台工作。本审计未检查本地进程环境、未停止任何进程，也没有旧会话后台的归属证据。旧会话 6ac5f2af-2108-83ea-b33f-58982f276baf 是否完全停止、未发布内容是否完全找回，继续为 UNKNOWN。本 unit 子树与恢复 ref 暂时不变，均不被当成旧会话终止证明。

此次元数据支持的安全动作仅是 root 已指定的新隔离目录的两件 append-only 审计文件。之后发布仍须重新取得实际恢复分支父提交，用 expected-parent 非 force CAS 并保护全部未声明路径。本报告没有替 root 执行该更新，没有把恢复分支并入 main，也没有重启旧 batch38 冻结计划。

## 3. 十四个 unit：证据与当前剩余义务

各 unit 地位平等；表中“完整主稿”只指本轮列明的新稿，绝不表示其全部祖先已新独立认证。“报告”只按报告范围归属作者，强结论不因所属 unit 改变证明门槛。

| Unit | 527 快照相对 6b6 边界及实际摄取 | 本轮可识别增量与限制 |
|---|---|---|
| base | 子树不变；沿用上一轮明确读域 | 已有尺度比、正则变化、固定幅度的分层接口；固定幂、全序列唯一场与完整原题仍未付。 |
| Ising 2 | 子树不变；沿用上一轮 | 已有实际切场欧氏/平面 RP/分离解析及必要指数约束；原模型异常幅度、非高斯下界、全序列/SCT仍缺。 |
| Ising 3 | 新五份主文；本轮全文读其中自由表面与谱逃逸，status 1–169 | 新自由半空间 \(\chi_\partial(N)=o(N)\)，free 面势平方 o(N)；整份 susceptibility 概率越过热平方根尺度。新 source-shape、慢能量、查询容量仅报告级摄取。\(A_c\) 正零分支仍未判定，没有新的 \(\nu>1/2\) 幂指数断言。 |
| defect | 子树不变；沿用上一轮 | 有序耦合 Wick 增量/接触框架按原来源保留；不能将其直接等同物理尺度变换。 |
| 3.3.1（无数字后缀目录） | P57 主文423+独审151全文 | 特定粗数据上的 physical-density 投影、可见接触和真实双流并支撑分裂支付。hidden-first-current 完整余项仍在。 |
| 3.3.2 | B101报告118、B102报告176全文 | CEV signed variance增量/graph bridge取消；LNR保留完整normalizer的逆删除损失接口；OSMP一侧轻重质量预算。CEV cycle envelope、LNR逆损失上界、轻/第三组件费用未付。EFNT只在 \(A_c>0\) 前提下否定两张特定有界上证书，不否定实际物理响应。 |
| 3.3.3 | SSG/CMS/QAC/ACM四主稿全文，ACM独审全文；SSG独审首尾有界读；采用报告121全文 | 指定选中法则下正二矩及原Gaussian响应已被条件性支付；同参照的非线性收益、density transfer和原晚费用上界仍缺。 |
| 3.3.4 | GAS/CCL报告178、AEV报告142全文 | 固定生成标记侧split；实际临界有限cell核；有限未读边激活深度扩大到明确对数窗口。容量×历史占用、深处hidden连接与原source费仍未付。 |
| 3.3.5（本 unit） | main subtree不变；恢复ref cbe6已见。沿用本 unit既有精确记录 | 上轮55条件性八阶136²、56无耦合单调假设六阶64及原source/realR扩展仍保留各自范围。固定正Gaussian强度的相对累计预算未付；本轮57/58在另行推进，不由本审计预认证。 |
| 3.3.6 | B19报告251全文 | NB在全Gaussian原源下给边界响应平方预算及相对Binder证书捕获，但半径无增长率；SEA实际度六树区分retention与attachment，非原临界立方格反例；EA等弧三源系数2，非一般多源/不等弧结论。 |
| 3.3.7 | 最新527 B12报告351全文；未读三份新主稿/独审 | AP原孔分歧簇式；RO在 H2+Gaussian 分支下任意固定精度decoder/恢复核障碍；TS正边界实际Fisher预算 \(\Xi_R=o(R^5)\)。H2仍未证，宏观孔/逆恢复性质/三维磁化幂上界仍缺。 |
| 3.3.8 | B13报告368全文 | 原实际 susceptibility 尺度均匀降温、质量加权FK颜色整场耦合；相对信息长度判据只需协方差端点收敛；可求和降温误差将同条件转移至真实次临界族。长度与协方差收敛本身均未证。 |
| 3.3.9 | 子树不变；沿用上一轮 | 真周期linear trace、pressure、原odd-source/Palm尺度接口仍按其假设；不存在由这些接口自动得到正continuum meeting或Binder下界的推论。 |
| 3.3.10 | B12报告356、B13报告354全文 | 固定有限源EX完成；实际Gram小谱的mesh-first响应舍去；原source-pair方差损失及有限NN参数C²误差。M0、移动宏观源预算、正损失、保留谱的signed stress与完整Ward仍未付。 |

## 4. 全文核对的 SSG/CMS/QAC/ACM：已经支付什么

### 4.1 原法则和实际选择

SSG 的原实验首先按 \(\pi(a,b)=w_aw_bG(a,b)/V\) 选生成对，再选源为 \((a\triangle b,\varnothing)\) 的两个 actual currents；独立有序目标对有相同 pair prior。它不是 proper four-source Q，更不是本 unit 的四流 \(\Pi_0\)。

把原完整 total current 的各个正支撑组件独立公平染 q 色，按原参数 \(1-e^{-2J_e}\) 在同 q 色边上 augmentation，再给完整 augmented 组件公平第一副本颜色，令第二副本为 q 乘第一副本。固定所有已查整数记录后，未查 currents 的确保持两个真正 residual sources，但 physical kernel 仍在原 G 上，保留全部 exposed positive support。ordinary completion 清空 residual sources，并不使该 physical kernel 变成 deleted graph 上的独立 fresh spin law。

相对于原独立双自旋参考 \(\eta=\mu\otimes\mu\)，自然 spin density 为
\[
h_w=E_{\mathcal B}\!\left[V^{-1}\sum_DW_D^2\mid\sigma^{(1)},\sigma^{(2)}\right],
\qquad E_\eta h_w=1,\quad E_\eta h_w^2\le c_4\le3.
\]
对在 physical colors 与Gaussian噪声以前选定、实际完成密度 \(0\le j\le B\) 的测度 F，
\[
dF^{spin}=f\,d\eta,\qquad f=h_wE_{\rm natural}[j\mid spin]\le Bh_w,\qquad m=F(1)\le B.
\]
未来 selection 必须留在 earlier-prefix Bayes numerator/denominator；不能把它变成 predictable mismatch compensator。

### 4.2 正矩和Gaussian响应

令 \(Z=M/\sqrt V\)、\(U=Z_1Z_2\)、\(\delta=(3-EZ^4)/2\)。QAC/ACM使用同一非负加权Lee–Yang标量类：
\[
Ee^{zZ}=e^{bz^2}\prod_j(1+\gamma_jz^2),\quad
b+\sum_j\gamma_j=\tfrac12,\quad 6\sum_j\gamma_j^2=\delta.
\]
在 \(|t|\le(\delta/6)^{-1/4}\) 内，其特征函数非负且不超过 \(e^{-t^2/2}\)。有限三角形 Fourier kernel 给
\[
\sup_vP(|Z-v|\le a)\le C_0\max\{a,(\delta/6)^{1/4}\},
\quad C_0=\sqrt{2\pi}/(\sin(1/2)/(1/2))^2.
\]
随后是本轮确实检查过的、同测度的 Cauchy–Schwarz：
\[
u_2:=\int U^2dF
\ge a^4\left[m-B\sqrt{6C_0\max\{a,(\delta/6)^{1/4}\}}\right]_+.
\]
若 \(m>0\) 且 \(\delta(B/m)^8\le6/(96C_0)^4\)，便有
\[
u_2\ge \frac{3m^9}{4(96C_0)^4B^8}.
\]
故在已经指定的 family 上，固定 B、\(\liminf m_R>0\)、\(\delta_R\to0\) 给正 \(\liminf u_{2,R}\)。B随R增长时，八次代价与有限条件都不能删除。

IRM/MSB应用保持原输入 u、像 s(u)、固定 SQ corridor、原初始 \(\xi\le K\)、原 SSW horizon、actual ordinary completion和LH minimum lift。原cap虽增长，pathwise answered-loss telescope仍给 j≤K；指定collapse family上的正hit mass来自原IRM/MSB，不由ACM创造。进一步弱hit且小fresh terminal prediction的共同限制仍保持正mass与同K，因而可用上式。全部corridor覆盖或这样的collapse family存在尚未证明。

原full Gaussian profile保持 \(s_z=\alpha_Rw_R(z)/\lambda_R\)。合法的无record/mark side-information探针用
\[
T_i=\sum_z\sqrt{w_R(z)/W_R}\,Y_z^{(i)}
=M_i/\sqrt{\lambda_RW_R/\alpha_R}+Z_i,\quad
F_\psi=(1+\psi(T_1)\psi(T_2))/2 .
\]
这里 \(\psi=\tanh\) 或 sign。SSG的原全Gaussian卷积比较 \(V_R\ge c_GW_R\lambda_R\) 对每个实R≥1成立，且
\[
r_\psi=2\int UF_\psi\,dF
\ge\frac{c_\psi^2u_2^2}{u_2/(c_G\alpha_R)+3\sqrt{105}B}.
\]
上述指定family上，对任意规定的 \(0<\alpha_R\le\alpha_0\)，ACM得 \(r_\psi\ge d_\psi\alpha_R\) 和
\[
m_R E_{F_R/m_R}[E(U_R\mid Y)^2]\ge d_\psi^2\alpha_R^2/B.
\]
该响应随 \(\alpha_R\to0\) 同比例下界，不是强度消失仍统一正响应。

CMS另外证明完整原current条件核下
\[
V^2E[U^2\mid N]\ge
C_N^2+4\sum_{i<j}P_{ij}a_ia_j(a_i^2+a_j^2-a_ia_j)+4\sum_i a_i^2d_i^2
\ge C_N^2,\quad C_N=\sum_i a_i^2.
\]
它保留first-spin条件方差，补偿augmentation合并丢失的同色项。ordinary record可测选择下还有 \(E[U^2\mid record]\ge(\mathcal B_{H}(w)/V)^2\)。较弱的variance-loss证书带 \((V/W^2)^2\to0\)，不能给统一正量。ACM的u2下界也不能逆转CMS单向不等式来证明其几何证书正。

### 4.3 对本 unit 的具体边界

ACM采用报告与完整独审均明确：上述正full-channel prediction在Gaussian参考本身也能存在。独立标准Gaussian的 \(U=X_1X_2\)、\(Y_i=\sqrt\alpha X_i+N_i\) 满足 \(E[E(U\mid Y)^2]=\alpha^2/(1+\alpha)^2>0\)。因此正响应不是非高斯收益，更不能直接减去另一个fresh terminal-pool实验的上界。

本 unit 的原 \(\Pi_0\) 以两份 rooted current law 的 Gram \(g=\langle B_C,B_D\rangle\) 倾斜，保留四 currents、共享根、归一化 T0。SSG/ACM的 \(\|h_w\|_2\le\sqrt3\) 是另一source-biased双spin law的结论；未证明对 \(\Pi_0\) 的同源density domination。若把归一化 T0粗放换成V，会丢掉原相对四阶能量尺度。本轮同行结果不能证明本 unit 固定正 t 的 \(\mathcal D e^{2t}t^4/(56J_3)\) 余项可控。这个未付项与改变观测强度趋零后可用的窗口应继续分开。

SSG的microscopic hard-spin TV正下界也没有绕过此问题：两个已选marks在原profile下Gaussian TV至多 \(\alpha/(\pi\lambda_R)\)，可以消失。给这些marks另加固定dose会改实验。

## 5. P57及后继：原 NS 物理费用的真正缩减

P57全文保持原四Gaussian权、heavy answer、真实第二源 \(T_\epsilon\)、全部已查整数、\(s_2/s'\)和auxiliary hit inverse \(\varpi^{-1}\)。在固定legal prefix/heavy answer下，原completion可写为 \(\Pi_\lambda^{orig}=P_D^A\otimes\Upsilon_\lambda\)。三个density仅依赖未知第一流，故在“完整实际第二流＋所有已查询第一流（含当前边）”的特定数据上
\[
E[d_X\mid\mathcal G^{2,q1}]=\bar d_X\le1 .
\]
未来未知第一流信息不能再塞入该sigma-field。由这份投影，所有query indices上的可见root-to-target contact费用≤\(\Lambda b_R(L)\)，其中 \(b_R(L)=\min(1,16(2L+3)^3\delta_R)\)。

另一个新支付是删当前边后真实两流并支撑的两个不同endpoint组件都碰target balls。先在固定两个parity下积分本边幅度：00分支正总计数概率 \(1-\mathrm{sech}^2\beta_c=\tanh^2\beta_c\)，其他分支为1；恢复同一个完整样本后才能固定随机 \(Z_L\cap K\)。每个positive桥删除使这个有限集的连通类数增一。得
\[
C(T_\Sigma),E(T_\Sigma)\le t_\beta^{-2}\Lambda s_Lq_*,
\quad q_*=\lambda_R^2/V_R\le8\delta_R,\quad
s_L=48L^2+4\ (L\ge1),\ s_0=2 .
\]
与旧first-current split、早索引、晚原query clock合并时，只对整个Paid区域应用一次ordinary-loss比较。余项仍是
\[
k\ge J,\quad\mathcal A_k^{clk}\le B_{clk}\lambda_R,\quad
(\mathsf V\cup\mathsf T_1\cup\mathsf T_\Sigma)^c
\]
上的完整joint completion，不能改成第一流事件概率。可能有第三个第一流组件的见证、移动源或经第二流连接的endpoint。

以下三项为本轮完整报告级摄取，未新读各自主文/审稿：

* 3.3.4 GAS用固定 \(Z\cup\{a,b\}\) 支付targetless侧含原生成mark的一侧split。CCL将有限cell整数核送入实际critical conditional law，得到容量×历史占用上界；其 \(\Omega_R\) 和 coverage仍未支付，未来fee tilt下单格正toggle概率无统一下界。
* 3.3.4 AEV-v2把visible扩成最少补入未读第一流边数 \(\mathsf d\)。补边见证只用上述粗数据选定，原核下激活概率≥\(a_\beta^{\mathsf d}\)，\(a_\beta=1-\mathrm{sech}\beta_c\)。经过精确projection和原sample cap，
\[
\mathcal X(b\,a_\beta^\mathsf d)\le\Lambda b_R(L),\qquad
\mathcal X(b\,1_{\mathsf d\le M})\le\min(J_{0,R},a_\beta^{-M}\Lambda b_R(L)).
\]
三费用分别成立，connected此直接界不需ordinary修正。首稿遗漏fee支持指标的修订被保留；v2用受限实际 \(h_k^+\) 最后才≤原h_k，不能抹去被排除index仍可能存在的原decrement。允许 \(M=\lfloor\kappa\log(1/\delta_R)\rfloor\)、\(\kappa<(1-\theta)/|\log a_\beta|\)，深处补集仍未付。
* 3.3.2 OSMP用target-free侧Gaussian质量下降支付一侧split的clipped质量或阈值 \(m_-\ge\eta\lambda_R\)。报告界为 \(a_\beta^{-1}\Lambda s_Lq_*(1+2/\eta)\)，connected整个并集仅再加一次ordinary correction。light侧、T0类别、第三组件见证仍未付。其LNR使用 \(\lambda^{mag}=C_R/W_R\)，不同于上述root clock \(\lambda^{root}=(G*w_R)_0\)。

这些是可复用的原法则预算，不能仅因称为Gaussian clock就视为本 unit的Gaussian observation time t。

## 6. Ising 3新表面与谱逃逸：全文读域内的判断

自由表面稿直接在两个反射对应的真正free half-spaces之间，给O(N²)条接口边coupling t/N，使用准确归一化 \(e^{tE_N}/Ee^{tE_N}\)。其t是物理界面coupling参数。

对 \(d_t=-U_{4,t}\)，零场完整源导数给
\[
\partial_{J_{ab}}U_4=U_6+\sum_{i=1}^4[G(x_i,a)U_4(x_{\ne i},b)+G(x_i,b)U_4(x_{\ne i},a)] .
\]
只用混合重复标签 \(U_6\ge0\)，不需要任意阶耦合单调。IR平面kernel \(k_N=[N(1+|z-z'|)]^{-1}\) 满足有界row与 \(k_N^2\le Ck_N\)，因而
\(d_t\le S_t^{\otimes4}d_0\)，\(S_t=I+R_t\)、\(R_t\le Ce^{Ct}k_N\)。
初始独立两半使d0只能四标签同侧；接口异侧插入必至少一次R_t传播。近远分割保留同一smooth full-plane第四deficit D_N，得到
\[
\sup_{0\le t\le T}\mathcal E_N(t)\le Ce^{CT}(\sqrt{D_N}+N^{-1}).
\]
真实对称plane-source variance满足 \(V_N'\ge cV_N^2-\mathcal E_N\)，而IR对整个真实有限t区间给统一上界。若初始variance有正下界，就在固定t区间产生Riccati矛盾。D_N→0来自既有经典plane Gaussian-or-zero分支及raw第四删除比较；不是本稿新证明的祖先。固定patch先做真实free exhaustion，才N→∞。

本轮逐段核对未在新局部tensor、近远估计、Riccati和限序中发现明确错误；结论仍依赖该主稿 Adopted input 节列出的既有IR、plane Gaussianity、第四删除比较及普通S6合同。本稿明确说没有组织新独立review。本报告不把阅读全文改写成所有祖先的完整新PASS。其结果 \(\chi_\partial(N)=o(N)\)、free cube面势平方o(N)不等于o(1)，也不辨识free bulk Dirichlet covariance或 \(A_c\) 符号。

谱逃逸稿在既有native Stieltjes和热窗口上，合并
\[
\delta_\beta\chi_\beta\ge1/6,\quad
\limsup P_\beta^2/\chi_\beta\le\pi A_c ,
\]
以及正 \(A_c\) 分支 \(\delta_\beta\chi_\beta\to\infty\)，得两分支均有
\(K_\beta=P_\beta/(\chi_\beta\sqrt{\delta_\beta})\to0\)。
准确kernel比
\(\sqrt{t(t+4)}/(t+\lambda)\le2/\sqrt{\lambda(4-\lambda)}\)
给 susceptibility加权概率
\[
\pi_\beta(dt)=\nu_\beta(dt)/(t\chi_\beta)
 +(a_\beta/\chi_\beta)\delta_\infty(dt),\qquad
\pi_\beta([c\delta_\beta,\infty])\to0 .
\]
同一原endpoint law \(G_\beta(x)/\chi_\beta\) 的每层质量≤Pβ，故每坐标 \(\sqrt{\delta_\beta}|X_j|\to\infty\) 依概率，全部p>0矩长度及固定正分位长度都超过thermal square-root。证明是完整加权概率结论，不只最低极点；仍无发散率、底极点正比例或严格幂指数结论。其原plane/thermal祖先没有在本轮全重审。

## 7. 其他报告级新接口的研究价值

3.3.2 LNR保留full normalizer：
\[
\mathcal R_{D,H}(b)^2\le\min(1,e^{-t^2\Delta_{H,D}+t^4K_H/12}),
\]
在原subcritical root law下导出 \(q\le\min(D_R,e^T\sqrt\pi J_R/(2u))\)，但 \(J_R\) 是尚未统一上控的逆删除损失平均。CEV有准确signed cycle variation余项，graph-bridge为零，不等于sample-current cycle稀有。

3.3.6 NB把全原源的boundary comparison误差控制为
\(0\le\widehat M(h)-M(h)\le h\Delta C\,e^{\widehat C h^2/2}\)。
它保持全source tail和真实Laplace denominator；允许每个R选很大的native窗口，使有限证书恢复原 \(\delta_R\) 的任意固定比例，但没有原半径增长率或正Binder floor。SEA的固定度六tree只限定“retention就有attachment”这种一般推论，不是原立方格的反证。

3.3.8 B13原方差规范下给
\[
A_N^2\asymp N^3\chi_{\lfloor N\rfloor},\quad
(V_{\beta_2,N}(r)-V_{\beta_1,N}(r))/A_N^2
 \le C\mathcal Q(r)^2\min(1,\sqrt{h\chi_{\lfloor N\rfloor}}).
\]
原FK cluster质量加权染色coupling把它提升为whole-field/固定log-scale轨迹均方比较。相对Gaussian score的square-root length有限，加协方差端点收敛，足以全实scale law收敛；不再要求covariance总变差有限。将两项转移至分段固定真实subcritical温度的误差可求和，但两项本身未证。它的scale time logN亦不同于本 unit observation t。

3.3.10 B12报告补齐固定有限格点源EX几乎必然完成，不需要M0/有限平均寿命；移动宏观源的预算仍需估计。B13的实际反射四点Gram小谱可在fixed-R mesh-first响应中舍去；其余source-visible signed stress norm仍未付。原source-pair first-hit identity保留全部zero queries，给
\[
3V_a^2-E\Phi_a(f)^4=3V_aE_{\nu_a}(V_a-V_{a,K_H})+\mathcal E_a,\quad
0\le\mathcal E_a\le C_f(q_a^2+a^3)
\]
于所述M0下。正V下界和q_a→0另需保留。有限多个真实NN参数的C²误差已付，不对增长应力支持统一；绝对体积求和仍有负mesh幂。此处报告摄取不构成新SP/PV/GT证明审查。

最新3.3.7 B12在未证H2下发展whole-plane aperture响应；H2+Gaussian分支给固定正噪声下任意Borel decoder和任意Markov恢复核的正误差下界，但不能令observer维数/测试/噪声随mesh改变。它未由原Ising几何证明相反恢复性质，故未排除Gaussian分支。TS保留正边界实际磁化profile的 \(\Xi_R=o(R^5)\)，真实无限Gibbs温窗还保留boundary modulus。其报告披露一项数学程序及有限实例枚举；本审计未运行任何该程序，也不以执行数量为证明。

## 8. 原件、阅读范围与执行记录

“全文”表示本审计实际显示和语义阅读覆盖全部所列LF；远端取回全body但只显示一部分的对象明确另列。首个compare工具输出很长而发生显示截断，随后只解析其完整存储的结构元数据；它不被计为任何数学文本阅读。七主稿与两完整review的显示均分成如下非截断有界段。

| 主稿/审稿（单位内相对路径） | Git blob | 本轮实际显示范围 |
|---|---|---|
| .3 work/selected-physical-spins-and-gaussian-observations.md | b2be1b6e26c1d06df062bf8b198a75efac35821f | 全421：1–195；196–421 |
| .3 work/component-square-and-ordinary-bubble.md | b751da2f3e8f6d27a6cdde3df8d01a06be11a5ed | 全233：1–233 |
| .3 work/quantitative-lee-yang-small-ball-and-selected-moment.md | bff35ef7dab03813f9ad13ed05cd2139bf6d837d | 全170：1–170 |
| .3 work/selected-moment-anti-concentration-and-gaussian-response.md | 55c9dd0d7164e5353f22eaa93e4c08a0bef09ce8 | 全244：1–244 |
| .3 work/review-selected-moment-anti-concentration-and-gaussian-response.md | e7f772397ba1b034d3eee005071b1e7c10d39232 | 全305：1–171；172–305 |
| .3 work/review-selected-physical-spins-and-gaussian-observations.md | 73f402f612cca607eded085a40a31e9600db883c | 仅1–20、251–261，共31/261 LF |
| .1 P57作者归档raw正文；非虚构canonical work文件 | d4c9e4fdeeb3e2593b4cb0fcc49ff4751a3e1881 | 全423：1–195；196–423 |
| .1 P57完整独审归档raw正文 | 1fb11d30ff1d45f5831ae5c932e22d34b6f38974 | 全151：1–151 |
| Ising3 work/deletion-weighted-response.md | c16d164dedaa329ec803bfcd9328d5cfd4a12c8c | 全383：1–173；174–383 |
| Ising3 work/native-spectral-response.md | bad55ad1a0298e84e03c4f97164a04f7547506f5 | 全206：1–206 |

P57两个raw由已发布 .1 output/ns-path-retention-and-projected-attachment-2026-10-09.json 中 p57_reviewed_research_delivery.complete_author_archives[0].raw_text 与 frozen_review_archives[0].raw_text 读取。载体blob8842f12b1630dc25a3e4453625e6502ab8cb84ed。随后独立GET上述两个raw blob，两者与已发布carrier字符串完全相同；只做文本身份比较，不把carrier整个庞大JSON算作语义全文。原作者source ledger521LF、review audit725LF和identity receipt186LF只看键与身份字段，没有完整语义读。

报告级全文：.3采用报告1753f24c3ac070951a7de88d3e780d97606bd8dd（121LF）；.2B101 d0fa08c2ff9e504c0fba705eff333a1b2f30d6fb（118）；.2B102 31f92611d62485ca90fb2494edc39a46b6a998d8（176）；.4GAS/CCL a59069d4f662dbd6aa00e9139bd63f87e75dab7f（178）；.4AEV 3d867c724e8ed7d50117d8a6155ca478a44b00e7（142）；.6B19 3794b2bda23f821c8d71d8e6cfb60199f3f6bda0（251）；.8B13 643f1bbc0edfbc6ed9ff8ea13f6c943628721719（368：1–198、199–368）；.10B12 fca7aa8bb43df843e5cd4477825092c993497908（356：1–192、193–356）；.10B13 81a1099a4e66d0a9dbe56c4cd4ab9311343be0aa（354：1–169、170–354）；.7B12 e2d8ed543fa90081c1c21f5329a2ff7b6c2ec288（351：1–190、191–351）。

其余有界导航：Ising3 output/status.md blobada842a7e672744d468e14b9fbccda940ef350c1，1–169/1366LF；.1输出MD blobd9638a24a88f440cff70c33d409cc7e7b2294b92，564–677/677LF。CMS/QAC独审只是树元数据发现与采用报告/ACM审稿中的归属信息，未新读独审全文。SSG独审的PASS是已发布审者结论，本文只有明示首尾读域。

没有新外部primary论文全文阅读；Newman、DSS、ADCS等是所读稿的明确来源合同，其作者/审者的原文阅读不转记到本审计名下。这里只核对稿内自足推导及调用接口的明示假设。没有程序数学、枚举、模拟、符号计算、formal checker、旧helper执行、外部人际消息、Git mutation或其他unit写入。后续本报告与JSON的UTF8/JSON/行数/hash/readback校验仅为文本身份工作，由root随后实际发表记录决定远端状态；本文不预填自己的未来commit或发表成功。

