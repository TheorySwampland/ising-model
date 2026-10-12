# FQE021 完整非贡献者审查：folded quadratic / energy interface

**审查结论：PASS；必须修改项：无。** 本结论限于下面绑定的 FQE 作者稿及审前 handoff，确认其必要条件、远区等价式和条件能量推论。它不证明原临界能量 susceptibility 有界或发散，不证明或否证所有有限常数的原有限距离折叠支配，也不改变原 3D critical nearest-neighbor Ising 非 Gaussian 完整共形 scaling-limit 目标的 **OPEN** 状态。

审查者：peer032。作者/贡献者：audit_response、root/Lacia。审查日期：2026-10-12 UTC。本稿是本轮首次针对 FQE 的完整非贡献者审查；不是旧角色或旧审票的延伸。作者须实际全文读取本审稿后，在其 handoff 中追加作者接受或具体异议；该接受尚不是本文件声称已经发生的动作。

## 1. 绑定对象、独立性及实际读取域

本次完整读取的作者稿为 work/folded-quadratic-energy-interface.md，**28,985 bytes / 389 LF**，git blob **fe2b452b22fb0021a2004a1072827e9e00377ae7**，SHA256 **1110c49f8c880b9f4d34d35cadb10df50d60ebe681788d66273e396393a0ca45**。实际分段全文读取 **1–140、141–275、276–389**，包括九节、FQE1–37、所有证明、限制与来源记录。

审前 handoff 为 msg/folded-quadratic-energy-interface.md，**8,049 bytes / 58 LF**，git blob **0b4d2709fe69a291d707c5992e60c11263673f3b**，SHA256 **89ee75748e51f7de79e0da6d2580127264cf0d97a9f6e4a7489c823a1c08f0a9**。实际完整读取 **1–58**。2026-10-12 **16:04:51 UTC** 的检查再次确认这两个对象身份未变；均为 CR=0、其他 C0=0、末尾 LF 存在。

本人此前参与 own DBM020 与 CWR021 的形成，并完成过有界 peer intake；这些不是 FQE 的贡献，也不是 FQE 的独立审票。按 root 指令，先完成 CWR 作者稿与 handoff 的全文自读、正式冻结和身份报告，之后才首次打开 FQE 两个候选。本人没有参加 FQE 的形成，未以审查名义修改作者证明。知晓 root 给出的审查问题，故不宣称盲审。CWR 不是 FQE 前提，FQE 也不是 CWR 前提；DBM 的新统一 membership 接口不被用作本次 FQE 的前提。

本次只新建本审稿，不改 FQE 作者稿、审前 handoff、冻结的 CWR/DBM/019、其他 research unit、规则或共享路径。已读根 AGENTS.md，未读 AGENTS2.md。没有运行数学程序；uv run Python 仅用于文件字节、行数、内容读回和身份校验。

## 2. 来源账本与实际採用范围

以下路径均相对 own unit research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/。读取一个前件在这里所需的段落，不等于重新给其整份当前主稿一张审票；本审稿只审查 FQE 的用途与本稿明确核验的推导。

| 来源 | 本轮实际读取 | 身份及本稿採用范围 |
| --- | --- | --- |
| work/folded-product-domination-obstruction.md（FPO） | 全部 241 LF，1–125、126–241 | 17,466 B；blob 8ec41c4143ed843ff67edec48c243e3d3f9c810a；SHA256 2f175b762e4b5f1dca744be744180b64f51037dbf2267cf86afbc8c8c48571c7。核原折叠定义、单位常数障碍和 diagonal loading；FQE 所需有限能量、远区计算在本审稿另行核算。 |
| work/folded-boundary-exhaustion.md（FE） | 本轮 1–45，含 FE4；此前 DBM 形成时完整读过 381 LF | 29,642 B；blob 472d046e9bea742c81ca75decdf775766e6328f4；SHA256 458cc6fae23cef8abe55f2e8b5390586b4c4e6ea866f09ae365980610d8f1d88。这里只採用原参数下 fixed-site plus magnetization 趋零及其唯一性用途。 |
| work/conditional-cumulant.md（CC） | 本轮 275–325，含 CC27–30 | 32,822 B / 475 LF；blob 0f31bc91afb452a16bf23c863f7caef3dbb7d0ac；SHA256 f15e3df6d24a65f4d1de1518dfb9f7153486c3bc19f7d40345af33b695c2b838。核四点 cumulant、pair-product covariance 与符号界，不宣称本轮读完整份 CC。 |
| Aizenman–Duminil-Copin, arXiv:1912.07973v4 | 可读 HTML 的适用模型说明 641–648，§5.2 全部核心 680–749；另有检索返回的相同式子复核 | 题名 Marginal triviality of the scaling limits of critical 4D Ising and \(\phi_4^4\) models。只採用其中一般 NN 模型的有限 torus 红外公式与临界局部极限限定；不採用其 4D triviality 主定理。 |

外部原始研究来源 URL：<https://arxiv.org/html/1912.07973v4>；固定版本 PDF 入口：<https://arxiv.org/pdf/1912.07973v4>。本轮直接可读证据来自 **HTML 公式文本**。最后一次 open 返回可见 604–843，实际用于本审查的精确域是上表所列 641–648、680–749；其他顺带返回内容不扩为新前提。先前一次目录 click 返回首部且有合并裁剪，未把该失败定位当作 §5.2 读取，随后 find/open 已给出完整必要文本。

关键来源事实是：其 (5.5)、(5.7)–(5.10) 明示 torus Fourier 归一化和非零频红外界；Proposition 5.2 及紧接限定把局部相关极限与完整 Fourier 极限区别开，前两项可延至临界，第三项不可据该段延至临界。未申请或声称任何本轮截图视觉读取；没有把“ImageDisplayed”文字占位当成看见了公式图像。旧 CWR 的 AF/Ott 读取不承担本稿红外输入。

FE 背后的临界连续性来源沿用 FE 已绑定的定理，不虚称本轮完整重读其原论文。未新读或使用 LS、Sokal 作为证明前件，也未扩读 peer 目录。FPO 中其他 folded correlation 结论的完整上游谱系不是本次 FQE 推导的新增前提。

## 3. 原状态、统一量词与固定块远区极限：FQE1–8

FQE 使用原 \(\mathbb Z^3\) 最近邻、单位边耦合、零场、\(\beta_c\) 的物理 Ising 态 \(\mu\)。同一配置上
\[
q_i=\frac{\sigma_{x_i}-\sigma_{\theta x_i}}2,\qquad
r_i=\frac{\sigma_{x_i}+\sigma_{\theta x_i}}2,\qquad
\theta(x_1,x_2,x_3)=(-x_1,x_2,x_3).
\]
因此 \(q_ir_i=0\) 是逐配置恒等式。反射使 \(q\) 奇、\(r\) 偶，所以 \(\mu(q_ir_j)=0\)；零场 spin flip 又给各自中心化。比较分母 \(\operatorname{tr}(H^TK^qHK^r)\) 是具有相同两种 covariance 的独立中心化参考向量所给的二阶量。它没有把原 \(q,r\) 的真实相关性改成独立。

假设 \(\mathcal U(C)\) 要求一个同样的有限 \(C\) 对所有有限 upper-half 支撑及所有实矩阵 \(H\) 有效。FQE 后面固定块取远区极限，合法地保留这个同一 \(C\)；绝不能先让 \(C\) 随块或距离变化，再称得到统一必要条件。不同 \(q/r\) 支撑可先在共同有限列表补零，实 \(H\) 包括所有带符号矩阵；后面的 weighted Laplacian 没有超出量词。

FE4 的原 plus magnetization 消失给 plus/minus 一致：单点单调 coupling 的不一致概率等于该点 plus 磁化，有限点并集后趋零，再由 DLR 的 plus/minus 夹逼得到原物理 Gibbs 态唯一。平移、反射、坐标置换和 spin flip 后仍是同一原模型的 Gibbs 态，故唯一性给本稿使用的对称性。这里没有使用诱导域 \(2\beta_c\) 态的唯一性，也没有调用新的 membership 规范唯一性。

固定有限物理 cylinder \(F\)，\(\delta_iF\) 是翻一次第 \(i\) 个物理自旋的全振幅。对盒 \(V\) 内任意两种外自旋边界，grand monotone coupling 夹在同一 plus/minus coupling 内，其 \(i\) 点分歧概率不超过 \(m_V^+(i)\)。逐点改自旋的 telescoping 因而给所有边界下条件均值集合的直径
\[
\operatorname{diam}\{\gamma_VF(\omega):\omega\}\le
\sum_i\delta_iF\,m_V^+(i).
\]
\(\mu F\) 是这个集合的混合，故距任一条件均值也受同一右端控制；若 \(J\) 完全在 \(V\) 外，
\[
|\operatorname{Cov}_\mu(F,J)|
\le\|J\|_\infty\sum_i\delta_iF\,m_V^+(i).
\]
这条使用全振幅的系数是 **1**，无需误增或漏除 2。它不要求 \(F,J\) 单调。

令原有限块为 \(\Lambda=(z_1,\ldots,z_m)\)，上块 \(x_i^{(R)}=Re_1+z_i\)，下块为其反射。对固定 \(\Lambda,F,J\)，以 \(Re_1\) 为中心、半径 \(\lfloor R/2\rfloor\) 的盒最终包含上块并排除下块。上述界及 FE4 给两个块的所有固定 cylinder covariance 趋零；每一边缘分布由对称性恰是原 \(\mu_\Lambda\)。有限自旋空间遂给
\[
(s^{(R)},t^{(R)})\Longrightarrow(s,t),\qquad
s,t\ \hbox{独立且各服从 }\mu_\Lambda.
\]
这是先固定块再 \(R\to\infty\)，没有 fixed macroscopic buffer 或 growing support 速率结论。

原块二点矩阵 \(G\) 严格正定也付清了支撑一致的下界。把任意线性组合分别按原格的两种 parity 分开；条件在其余自旋后，同 parity 有限点没有直接相互作用，各条件场绝对值不超过 \(6\beta_c\)，各条件方差至少 \(v=\operatorname{sech}^2(6\beta_c)\)。全方差公式分别给 \(v\|u_{\rm even}\|_2^2\) 与 \(v\|u_{\rm odd}\|_2^2\)，取较大者得到
\[
G\succeq c_0I,\qquad c_0=\tfrac12\operatorname{sech}^2(6\beta_c)>0.
\]
无需构造无限 parity 的重采样。有限距离跨块矩阵 \(X_R\) 由反射对称而对称，逐项趋零，且 \(K_R^q=(G-X_R)/2\)、\(K_R^r=(G+X_R)/2\) 的系数正确。

## 4. 对称/反对称拆分及四阶常数：FQE9–17

任意实 \(H=P+A\)，其中 \(P=P^T\)、\(A=-A^T\)。独立块极限逐项展开为
\[
Z_\infty=\frac{s^TPs-t^TPt}{4}+\frac{s^TAt}{2}.
\]
第一项由同分布而中心化，第二项由独立与各自零均值而中心化。二者乘积的每个期望都含一个独立向量的一次因子，故交叉项为零。因此
\[
\operatorname{Var}(Z_\infty)
=\tfrac18\operatorname{Var}_\mu(\sigma^TP\sigma)
+\tfrac14\operatorname{tr}(A^TGAG).
\]
这里的 **\(1/8\)** 和 **\(1/4\)** 已独立核算；正交性只用于已经证明的独立块极限，未被偷偷放回有限距离真实折叠。

定义 \(\|H\|_G^2=\operatorname{tr}(H^TGHG)\)。因 \(GPG\) 对称而 \(A\) 反对称，混合 trace 为零；参考量极限恰为
\[
\tfrac14\{\|P\|_G^2+\|A\|_G^2\}.
\]
写原四阶 cumulant
\(\kappa_{ijkl}=\mu(\sigma_i\sigma_j\sigma_k\sigma_l)-G_{ij}G_{kl}-G_{ik}G_{jl}-G_{il}G_{jk}\)，并把 repeated labels 按原自旋恒等式保留，则
\[
\operatorname{Var}(\sigma^TP\sigma)=2\|P\|_G^2+\kappa[P,P].
\]
故真实量减参考量在远区为 \(\kappa[P,P]/8\)，没有做 Gaussian 替代。

\(\mathcal U(C)\) 对每个固定有限块和 \(P\) 先取 \(R\to\infty\)，得到
\[
\operatorname{Var}(\sigma^TP\sigma)\le2C\|P\|_G^2,
\quad\hbox{即}\quad
\kappa[P,P]\le2(C-1)\|P\|_G^2.
\]
对非零反对称矩阵（两点已足够）严格正定性给 \(C\ge1\)。反过来，这两个条件只充分推出所有**独立块极限**的比较，不能据此推出所有原有限距离比较。于是
\[
C_{\rm far}=\max\left\{1,\ \sup_{\Lambda,\;P=P^T\ne0}
\frac{\operatorname{Var}(\sigma^TP\sigma)}{2\|P\|_G^2}\right\}
\]
作为远区问题的精确最优值成立，允许等于 \(+\infty\)。任何原 \(\mathcal U(C)\) 的常数必须至少为 \(C_{\rm far}\)；作者没有把这一必要方向写反，也没有宣称两个问题的最优常数相等。

## 5. Diagonal loading 与两点障碍：FQE18–21

对角矩阵 \(D\) 的加入逐配置不改 \(q^THr\)，因为 \(q_ir_i=0\)；它只给 \(\sigma^TP\sigma\) 加上确定常数 \(\operatorname{tr}D\)，故不改该方差。参考范数却有
\[
\|P+D\|_G^2
=\|P\|_G^2+2\sum_i d_i(GPG)_{ii}
+\sum_{i,j}d_id_jG_{ij}^2.
\]
这说明 signed diagonal 的用途，并非人为改变物理 law。

对相邻两点令 \(g=\mu(\sigma_1\sigma_2)\)。GKS 与保留单边模型比较给 \(g\ge\tanh\beta_c>0\)。原一站条件场界给与给定邻居反号的概率至少 \((1+\exp(12\beta_c))^{-1}\)，从而
\[
g\le1-\frac2{1+\exp(12\beta_c)}<1.
\]
以 \(P_d=\begin{pmatrix}d&1\\1&d\end{pmatrix}\)，真实远区方差为 \((1-g^2)/2\)，参考量为
\[
\frac{(d+g)^2+(1+dg)^2}{2}
=\frac{1+g^2}{2}
\left(d+\frac{2g}{1+g^2}\right)^2
+\frac{(1-g^2)^2}{2(1+g^2)}.
\]
最优 \(d=-2g/(1+g^2)\)，比值 \((1+g^2)/(1-g^2)>1\)；分母严格为正。对任何严格小于此值的固定 \(C\)，极限差有正余量，因而足够大的每个有限整数 \(R\) 都违背该 \(C\) 的支配。这里获得的是明确有限阈值障碍，既没有数值化距离，也没有把 \(C=1\) 失败提升成一切有限 \(C\) 失败。

## 6. 原有限 torus 红外输入、零频及临界局部极限：FQE22–25

原模型取边长 \(2N\) 的偶周期 torus，零场、原 \(\beta_c\)，记有限相关矩阵 \(G_N\)。偶周期格满足所需反射对称；不存在 \(2\beta_c\)、诱导自由域或改耦合。FQE 用未归一化函数 Fourier transform 与 \(1/|T_N|\) 的 Parseval，选择
\[
\mathcal E(p)=\sum_{j=1}^3|1-e^{-ip_j}|^2
=2\sum_{j=1}^3(1-\cos p_j).
\]
ADC 可读 (5.5)、(5.7)、(5.8) 与此相符；(5.9) 给 \(\mathcal E(p)\widehat G_N(p)\) 的体积一致有限上界。源文常数写成 \(1/(2|J|\beta)\)，并于 646 行定义 \(|J|=\sum_yJ_{0y}\)。作者把固定原耦合与 Fourier 约定吸收入 \(K_{\rm IR}<\infty\)，没有未经核对把它替成一个特定数值常数，足以用于全部后续界。这里使用的是一般最近邻反射正性的定理，论文题名中的 4D 主定理不是维度前提。

对任意固定有限集合的不同正坐标方向边 \(e=(x,x+e_j)\)，\(B\) 的第 \(e\) 列取 \(\delta_x-\delta_{x+e_j}\)。把边系数延为 torus 上三个方向的函数 \(a_j(x)\)，则
\[
\widehat{Ba}(p)=\sum_j(1-e^{-ip_j})\widehat a_j(p),\qquad
\widehat{Ba}(0)=0.
\]
逐频 Cauchy–Schwarz 给
\[
|\widehat{Ba}(p)|^2\le\mathcal E(p)\sum_j|\widehat a_j(p)|^2.
\]
因此对每个足够容纳这些边及端点、无 wrap identification 的 torus，
\[
a^TB^TG_NBa
=\frac1{|T_N|}\sum_p\widehat G_N(p)|\widehat{Ba}(p)|^2
\le K_{\rm IR}\sum_ea_e^2.
\]
零频项在**每个有限 torus** 就严格等于零，先于无限体积极限消失；没有给 critical \(\widehat G(0)\) 指派有限值，没有把 \(0\cdot\infty\) 当作等式，也没有假设原 \(G\) 可求和。

保持这组边与端点有限，torus law 的局部极限可由紧致性取子列。对固定有限 DLR test，足够大 torus 的附近耦合与原 \(\mathbb Z^3\) 最近邻耦合相同；把有限 DLR 恒等式对有限 exterior cylinders 取局部极限，再以 monotone-class 延拓，极限就是原物理 Gibbs 态。FE 给的唯一性把每个子列极限识别为 \(\mu\)，故无需选取特殊子列即可逐项收敛。由此
\[
0\preceq M_E:=B^TGB\preceq K_{\rm IR}I.
\]
这也是 ADC Proposition 5.2 前两项在临界适用范围内的用法。其第 3 项关于 Fourier transforms 的全量极限仅在 \(\beta<\beta_c\) 给出；作者另行使用有限维局部极限，所以未把该第 3 项误用到临界。

此梯度 covariance 界是原模型无条件的；它本身既不是原能量 covariance 界，也不是原四阶支配。后者仍须假设 \(\mathcal U(C)\) 或已经得到的对称远区条件。

## 7. Laplacian 二次型与 weighted Schur 界：FQE26–30

令 \(P_E=BB^T\)；这是选择一个观测矩阵，不是删边、改耦合或替换 Hamiltonian。原 \(\sigma_i^2=1\) 给
\[
Q_{P_E}=\sigma^TP_E\sigma
=\sum_{e=\{x,y\}\in E}(\sigma_x-\sigma_y)^2
=2|E|-2U_E,\qquad
U_E=\sum_{e=\{x,y\}\in E}\sigma_x\sigma_y.
\]
所有端点都在支撑内，所以没有省略 crossing-edge correction。由 \(M_E\preceq K_{\rm IR}I\) 和每条原 NN 边的 \(M_{ee}=2(1-g)\)，
\[
\operatorname{tr}(P_EGP_EG)=\operatorname{tr}(M_E^2)
\le K_{\rm IR}\operatorname{tr}M_E
=2K_{\rm IR}(1-g)|E|.
\]
结合 FQE16 的 \(\operatorname{Var}Q\le2C\operatorname{tr}(PGPG)\)，得到
\[
\operatorname{Var}(U_E)\le C K_{\rm IR}(1-g)|E|.
\]
从 \(Q=2|E|-2U\) 转方差产生的 4，和 FQE16 的 2，均已正确计入。

更强的任意实边权版本令 \(P_a=B\operatorname{diag}(a)B^T\)。它可能不正定，但对称远区条件对所有实对称 \(P\) 适用，故允许这种选择。记 \(M=M_E\)，则
\[
\operatorname{tr}(P_aGP_aG)
=\sum_{e,f}a_ea_f M_{ef}^2
=a^T(M\circ M)a.
\]
对所有实 \(a\) 的二次型比较给
\[
\operatorname{Cov}_\mu((\sigma_x\sigma_y)_{e\in E})
\preceq \frac C2(M\circ M).
\]
Schur product theorem 应用于两个 PSD 矩阵 \(K_{\rm IR}I-M\) 和 \(M\)，得到
\[
M\circ M\preceq K_{\rm IR}\operatorname{diag}(M)
=2K_{\rm IR}(1-g)I.
\]
这个论证只用 PSD，**不要求 \(M\) 的每个条目非负**。于是
\[
\operatorname{Cov}_\mu((\sigma_x\sigma_y)_{e\in E})
\preceq C K_{\rm IR}(1-g)I,\qquad
\operatorname{Var}(U_a)\le C K_{\rm IR}(1-g)\sum_ea_e^2.
\]
因此加权结论比只对无权和检验更强，但它仍是带着同一 \(\mathcal U(C)\) 前提的必要推论。

## 8. 三个方向、九个方向对与 Følner 次序：FQE31–34

定义 \(e_j(x)=\sigma_x\sigma_{x+e_j}\)、\(\varepsilon_x=\sum_{j=1}^3e_j(x)\)，则
\[
c_{jk}(z)=\operatorname{Cov}_\mu(e_j(0),e_k(z))\ge0,\qquad
c(z)=\sum_{j,k=1}^3c_{jk}(z)
=\operatorname{Cov}_\mu(\varepsilon_0,\varepsilon_z).
\]
非负性来自 GKS 对自旋乘积的第二不等式，不能用“边能量是 increasing observable”来替代；边能量一般不是逐自旋单调。重叠边与 repeated labels 仍是 GKS 适用的有限乘积，未漏掉。

取 \(V_L=[-L,L]^3\cap\mathbb Z^3\)，令 \(E_L\) 包含每个 \(x\in V_L\) 发出的全部三条正坐标方向边；边端点允许落在 \(V_L\) 的一层外。于是边数恰是 \(3|V_L|\)，而
\[
U_{E_L}=\sum_{x\in V_L}\varepsilon_x,\qquad
\frac{\operatorname{Var}(U_{E_L})}{|V_L|}
=\sum_{z\in\mathbb Z^3}w_L(z)c(z),\quad
w_L(z)=\frac{|V_L\cap(V_L-z)|}{|V_L|}.
\]
这里 \(0\le w_L(z)\le1\)，每个固定 \(z\) 有 \(w_L(z)\to1\)，每个有限 \(L\) 的实际和有限。在 \(\mathcal U(C)\) 下上节给右端统一不超过 \(3C K_{\rm IR}(1-g)\)。

先固定任意有限位移集 \(F\)，利用每个 \(c(z)\ge0\) 丢掉 \(F\) 外项，再让 \(L\to\infty\)，得到 \(\sum_{z\in F}c(z)\le3C K_{\rm IR}(1-g)\)。最后扩大 \(F\) 才得到
\[
\chi_\varepsilon
:=\sum_{z\in\mathbb Z^3}\sum_{j,k=1}^3
\operatorname{Cov}_\mu(e_j(0),e_k(z))
\le3C K_{\rm IR}(1-g)<\infty.
\]
左端确实包括 **九个方向对**；右端的 3 来自每个 anchor 的三条边与 \(\sum_e1^2=3|V_L|\)，没有遗漏额外乘 9 的归一化。只有在这一步已经证明该级数可求和之后，才可再用 dominated convergence 识别方差密度极限为 \(\chi_\varepsilon\)。

这是一串有序的有限对象极限：固定原块再 \(R\to\infty\)；固定边集合再 \(N\to\infty\)；固定有限位移截断再 \(L\to\infty\)，最后增大截断。没有把远区 mixing 速率与增长的能量块绑成一个未付的 joint limit。作者也未擅自把此状态内能量 covariance 和某种有限边界温度导数的极限等同。

## 9. Lebowitz 的带符号障碍及支撑成本：FQE35–37

CC 中使用的原零场 ferromagnetic 四点估计逐指标给
\[
0\le\operatorname{Cov}(\sigma_i\sigma_j,\sigma_k\sigma_l)
\le G_{ik}G_{jl}+G_{il}G_{jk}.
\]
该条目界包括重复标签；重复时直接用 \(\sigma_i^2=1\) 可核。若 \(P\) 有符号，展开方差后 \(P_{ij}P_{kl}\) 可能为负，因此不能不顾符号把右端直接总和成 \(2\operatorname{tr}(PGPG)\)。先用 covariance 非负取系数绝对值，才合法得到
\[
\operatorname{Var}(\sigma^TP\sigma)
\le2\operatorname{tr}(|P|G|P|G).
\]
\(|P|\) 在这里是逐条目绝对值，不是矩阵的谱绝对值。下述比较又使用 Frobenius norm 的有限维矩阵估计及 §3 的 \(c_0\)：
\[
\operatorname{tr}(|P|G|P|G)
\le\|G\|_{\rm op}^2\|P\|_F^2
\le\left(\frac{\|G\|_{\rm op}}{c_0}\right)^2\|P\|_G^2.
\]
因 \(\operatorname{tr}G=m\)，每个固定 \(m\) 点支撑可得有限常数，但该上界会带支撑成本；没有证明 \(\|G\|_{\rm op}\) 在任意增长支撑上一致有界。Laplacian 的 signed cancellation 在 \(|P|\) 中丢失，故这段已读式子没有支付 FQE 所要求的统一有限 \(C\)。这是对现有推导所付成本的精确判断，不是声称任何未来四点方法都不可能给更强结果。

## 10. 结论边界与非结论

本次通过的实质性接口是：原有限距离的统一 \(\mathcal U(C)\) 必须支付所有原有限块的带符号二次型方差界；原梯度 covariance 的无条件红外界再把这项代价转成同一个原临界态的有限能量 susceptibility。其对称/反对称拆分、常数、PSD、零频、临界局部极限、实边权与九方向对求和都已逐项核验。两点 diagonal loading 给可检验的有限常数下限；它没有结清任意有限 \(C\) 的问题。

下列事项均仍未由 FQE 证明：\(\mathcal U(C)\) 对某个有限 \(C\) 成立；\(C_{\rm far}\) 有限或无穷；原 \(\chi_\varepsilon\) 有界或发散；能量有界能反推出一般 signed-quadratic 界或原有限距离折叠界；任何临界幂律、统一宏观 buffer、严格正的规范化响应 floor、Gaussian 排除或完整共形 scaling limit。它没有引入 CWR 的 \(E_\Delta\)、磁化 rate 或任何新的原能量假设。若未来独立证明原 \(\chi_\varepsilon=\infty\)，才可与这里的必要条件结合排除所有有限 \(\mathcal U(C)\)；本审稿不预支那个前件。

**最终处置：PASS，无必须修改项。** 作者稿可保留冻结身份进入作者实际读取本审稿后的接受步骤。本审查对象与来源范围如 §§1–2，未把 root 的形成者自读、FPO 的既有票、本人 DBM/CWR 的角色或其他旧票计作本轮 FQE 独立审查。原研究目标保持 **OPEN**。

## 11. 冻结与交接规则

本审稿的正式冻结以写成后实际全文读回和文件外报告的 bytes/LF/git blob/SHA256 为准，避免自包含 hash。读回时还需再次核作者 main 与审前 handoff 的身份仍是 §1 的两个对象。若作者接受，只在作者 handoff 追加准确接受；本审稿和冻结作者 main 不因该接受而改写。

本审稿没有声称已发生作者接受、publication、Forum 操作或 human-directed message。root 已发布旧 020 的消息仅作为当前协作通知获知，不倒记为本人的远程原文读取，也不改变本轮 FQE 的独立来源记录。
