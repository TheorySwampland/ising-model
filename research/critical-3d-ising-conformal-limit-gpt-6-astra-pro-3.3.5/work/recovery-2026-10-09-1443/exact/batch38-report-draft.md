# 第38批：六阶初值能量、Gaussian 分块余项与三阶流控制

2026-10-09 UTC。研究 unit：**Ising 3.3.5**。本报告由 root 编写。数学作者、完整非作者审查及报告采纳分别记账，作者之间的核算不计作独立审查票。

状态：SE、BU、TF 各有完整非作者数学 PASS，root 已亲读最终审稿与来源并采纳。本报告正在冻结供完整采纳审查；尚未发布。

## 1. 原始目标和本批新增内容

[原始题面](../input/problem.md)要求三维最近邻、零场、自由边界临界 Ising 态的完整非高斯共形标度极限：存在固定 \(\Delta_\sigma\in(1/2,1)\) 与 \(c>0\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
在全部 \(a\downarrow0\) 上、不抽子列地依分布收敛于 \(\mathcal S'(\mathbb R^3)\) 中的实随机分布；所有有限组实 Schwartz 测试函数的全部联合矩收敛。极限须非高斯，满足题面全部标量 Osterwalder–Schrader 公理；非重合点的光滑相关函数须满足标准二点归一化和完整 Möbius 共形协变，包括有明确有限定义域的特殊共形变换。

本批采用三份完整证明及其独立审稿。它们推进原四阶相对预算的三个不同环节，尚未闭合正时间预算。

| 数学包 | 本批确立的结论 | 精确限制 |
| --- | --- | --- |
| SE1–30 | 零场六阶平方能量不超过 \(64\alpha^2T_0\)；实际四阶能量的初始二阶导数不超过 \(148\alpha^2T_0\) | 第一项可按原固定实尺度传递；导数控制仅在时间零，不给统一正时间 Taylor 余项 |
| BU1–29 | 同一原 Gaussian 观察中，三块、四块项的总余项相对于 \(\sqrt{T_0}\) 可控；细分观察区间后趋零 | 一块项、两块项的部分漂移及其组合仍须控制；不是完整四阶能量界 |
| TF1–11 | 有限实际扩散的全有限时间 Poincaré 常数，以及同一时刻三阶交叉项对当前四阶能量的支付 | 第五阶能量、源腿收缩及其原 \(T_0\) 相对积分仍留在精确方程中 |

正文和独审分别见 [SE](../work/sixth-cumulant-relative-energy.md)／[审稿](../work/review-sixth-cumulant-relative-energy.md)、[BU](../work/binary-gaussian-relative-remainder.md)／[审稿](../work/review-binary-gaussian-relative-remainder.md)、[TF](../work/triple-cumulant-flow-payment.md)／[审稿](../work/review-triple-cumulant-flow-payment.md)。本报告中的压缩展示不改变原文全部假设、重复指标约定或来源范围。

## 2. 固定原模型、原速率和实际观察

在固定有限零场成对铁磁 Ising 模型中，取完整非负源
\[
 X=\sum_{x\in\Lambda}w_x\sigma_x,\qquad
 F_i=E_0X\sigma_i,\quad V=E_0X^2,\qquad q_iF_i\le\alpha w_i .
\]
只在观察点允许 \(q_i>0\)，未观察点仍留在 \(X\) 中。源活跃观察集为 \(I_*=\{i:q_i>0,F_i>0\}\)。令
\[
 s_i=\sqrt{q_i}\sigma_i,\quad A=\operatorname{Cov}_0(s),\quad
 f_i=\operatorname{Cov}_0(X,s_i),\quad
 \rho=\|A\|_{\rm op}\le\alpha,\quad c_*=2+\sqrt{2/e}<3 .
\]
原适配给 \(Af\le\alpha f\)。任意有限实后验场满足
\[
 0\preceq C_h:=\operatorname{Cov}_h(s)\preceq\rho I .
\]
这由既有 DSS 逐项协方差控制、FKG 和绝对向量估计得到，不使用 \(C_h\preceq A\) 的 Loewner 比较。零速率槽为零；源自由连通分量与全源分量独立，其原物理观察仍保留。所有张量取完整有序指标和，允许物理位置重复。

观察始终来自同一原自旋及独立 Brownian 噪声：
\[
 z_t=ts+B_t,\qquad h_i(t)=\sqrt{q_i}\,z_i(t).
\]
对实际输出取期望，记
\[
 U_h=\kappa_{4,h}(X,s^{\otimes3}),\quad
 \mathcal E_4(t)=E_{\rm actual}\|U_{h(t)}\|_{\rm HS}^2,\quad
 \mathcal E_5(t)=E_{\rm actual}\|\kappa_{5,h(t)}(X,s^{\otimes4})\|_{\rm HS}^2,\quad
 T_0=\|U_0\|_{\rm HS}^2 .
\]
在原归一化下 \(T_0=6VJ_I\)，完整原尺度对应 \(6V_RJ_3(R)\)。以下估计不重新选择源、速率或归一化。

## 3. SE：零场六阶相对能量和初始曲率

设
\[
 a=-\kappa_{4,0}(X,s^{\otimes3})\ge0,\quad
 P=-\kappa_{4,0}(s^{\otimes4})\ge0,\quad
 H=\kappa_{6,0}(X,s^{\otimes5}),\quad b=P(f).
\]
这里的非负性是零场逐项结论。原适配给 \(0\le b\le\alpha a\) 及 \(P(Af)\le\alpha b\)。新的六阶平方估计为
\[
 \boxed{\ \|H\|_{\rm HS}^2
 \le8\|b\|^2+20\langle a,P(Af)\rangle
             +36\langle a,A_1^2a\rangle
 \le(28\alpha^2+36\rho^2)T_0
 \le64\alpha^2T_0.\ }                                      \tag{38.1}
\]
\(A_1\) 表示 \(A\) 作用于三阶张量的一个观察槽。

证明使用已有 CJN 的零场四阶随边耦合的单调性，即其 \(k=2\) 输入；不是假设一个未证的更高阶单调性。微分四阶给六阶与两点、四点乘积的精确恒等式，再结合已有根分量展开取得 \(H\ge0\)。每次平方收缩继续沿相同标记槽截取，避免将行收缩换成带观察维数的迹。源槽展开保留完整物理源。缺失边使用右导数；两物理端点相同时使用 \(\sigma_i^2=1\) 的恒等式，不把它当成自环耦合。

原双分量配对法也得到均值后平方的四阶分量支付：
\[
 E_{\Pi}\frac{\langle D_4^C,D_4^D\rangle}{g(C,D)}
 \le28\alpha^2+36\rho^2,\qquad g(C,D)\ge q_k^2 .
\]
此式保留原配对权和分母；没有宣称逐分量的删除协方差矩阵半正定。

### 3.1 固定原尺度的传递

对原 Gaussian 全源和每个固定真实 \(R\ge1\)，自由盒仍保留原无限态的 \(\lambda_R,q_R,V_R\)。用源可和性识别完整源的四阶张量，再对六阶平方用 Fatou，得到
\[
 \boxed{\ T_{6,R}\le64T_{4,R}=384V_RJ_3(R).\ }                \tag{38.2}
\]
这仅是普通零场张量的固定尺度结论，不经过新的可数维后验 SDE，也不交换正时间极限或声称一致尺度速度。

### 3.2 原实际法的两个初始导数

固定有限模型中，奇数阶张量在零场消失，且 \(\nabla\kappa_5=\kappa_6\)。完整生成元计算给
\[
 \mathcal E_5'(0)=\|H\|^2,\qquad
 \lim_{t\downarrow0}t^{-2}E_{\rm actual}\int_0^t
        \|\kappa_{5,h(u)}(X,s^{\otimes4})\|^2du
 =\tfrac12\|H\|^2\le32\alpha^2T_0,                           \tag{38.3}
\]
\[
 \boxed{\ 0\le\mathcal E_4''(0)
 \le(34\alpha^2+24\alpha\rho+90\rho^2)T_0
 \le148\alpha^2T_0.\ }                                      \tag{38.4}
\]
四阶曲率的完整公式含六阶平方、初始漂移平方和二次漂移内积；不能仅保留其中的六阶项。常数 \(64,148\) 在单自旋原适配例中可取等号。没有采用八阶符号，也没有从这些初始导数推出共同正时间区间上的余项控制。

## 4. BU：保持实际法的逐点 Gaussian 分块

BU 对每次新观察保持完整原记录。根 \(i\) 的小段强度 \(a_i=tq_i\)，其终端场为 \(H_i=a_i\sigma_i+\sqrt{a_i}Z\)。令 \(U_i=|H_i|\)、\(\theta_i=\tanh U_i\)。大小的分布不依赖自旋或过去；给定大小和自旋，符号 \(\eta_i\) 满足
\[
 P(\eta_i\mid U_i,\sigma_i)=\tfrac12(1+\eta_i\theta_i\sigma_i).
\]
因此正确的揭示顺序为过去、大小、符号。符号创新在给定大小后中心化；大小的矩界则先对大小平均。由公平标量 Gaussian 通道的后验均值鞅，
\[
 E\theta_i^{2n}\le(2n-1)!!(tq_i)^n .
\]
没有条件于全部未来大小，也没有另换独立后验。

在根观察前场下，令 \(m_i=E_h\sigma_i,\ v_i=1-m_i^2\)，
\[
 \delta_i=\frac{\eta_i\theta_iv_i}{1+\eta_i\theta_im_i}.
\]
对四个带标签的变量 \(X,s_a,s_b,s_c\)，将它们分成 \(r\) 个非空块，并把每块与根的归一化累积量相乘，定义 \(Q_{r,i}\)。精确更新为
\[
 \boxed{\ U_{\rm after}=U_{\rm before}
 +\delta_iQ_{1,i}-\delta_i^2Q_{2,i}
 +2\delta_i^3Q_{3,i}-6\delta_i^4Q_{4,i}.\ }                  \tag{38.5}
\]
重复位置仍按出现次数分块。\(Q_1\) 含第五阶累积量；\(Q_2\) 含 \(1+3\) 和 \(2+2\) 两种类型。

### 4.1 避免观察维数损失的矩阵界

以 \(r_i^0=(\sqrt{q_a}G_{ia})_a,\ R_i=\|r_i^0\|^2\)，既有零场根配对下界给
\[
 q_i\le R_i\le\rho,\qquad
 \sum_iq_iF_i^2R_i^2\le T_0/4 .
\]
归一化单根协方差的正表示及对数 Hessian 下界，给归一化三阶矩阵
\[
 M_i(a,b)=\kappa_{3,h}(\sigma_i,s_a,s_b)/v_i
\]
的行控制
\[
 \|M_i(a,\cdot)\|\le c_*\sqrt\rho\,r_i^0(a).
\]
将任意测试矩阵的各行范数先组成向量，平方后再对根求和，得到列为 \(\sqrt{q_i}M_i\) 的算子界 \(c_*\rho^{3/2}\)。乘积向量也有相应界。各根可处于不同实际过去的场，界逐路径成立；不需要不同根独立、三阶矩阵有符号或删除矩阵半正定。

### 4.2 高分块总余项及细分极限

令 \(\mathscr R_{34}\) 为 (38.5) 中三块、四块项跨全部根的完整总和，包括其漂移和创新。定义
\[
 P_*(x)=c_*\sqrt{8640}\,x^{3/2}
       +(6c_*+2)\sqrt{420}\,x^2
       +\sqrt{136080}\,x^{5/2}.
\]
则在同一原模型、源和实际观察下，
\[
 \boxed{\ \|\mathscr R_{34}\|_{L^2({\rm actual};{\rm HS})}
       \le P_*(\rho t)\sqrt{T_0}.\ }                         \tag{38.6}
\]
若把总观察时间分成 \(L\) 个相等区间，依次揭示每段各根的真实 Brownian 增量，同一实际实验中
\[
 U_t-U_0=\sum_{\ell,i}(\delta_{\ell i}Q_{1,\ell i}
              -\delta_{\ell i}^2Q_{2,\ell i})+\mathscr R_{34,L},
\]
\[
 \frac{\|\mathscr R_{34,L}\|_{L^2}}{\sqrt{T_0}}
 \le\frac{c_*\sqrt{8640}\rho^{3/2}t^{3/2}
           +(6c_*+2)\sqrt{420}\rho^2t^2}{L}
     +\frac{\sqrt{136080}\rho^{5/2}t^{5/2}}{L^2}.             \tag{38.7}
\]
零 \(T_0\) 时使用未除法形式。不同步骤的中心化创新由实际过滤正交；漂移使用上述算子界而非错误的独立性。BU29 还单独支付两块 \(2+2\) 创新，其未细分平方界为
\((135c_*^4/4)\rho^3t^3T_0\)，细分后除以 \(L^2\)。

这些结果保住原 \(T_0\) 因子，但不能删去 (38.5) 的低分块项。特别是 BU28 的 \(2+2\) 漂移还留下不同实际过去的三阶源张量平方和；它不等于下一节的同场张量。完整能量的交叉项也未自动支付。

## 5. TF：同一时刻的三阶交叉控制

设
\[
 \Theta_{ab}=\kappa_{3,h}(X,s_a,s_b),\quad
 T_{i,bc}=\kappa_{3,h}(s_i,s_b,s_c),\quad
 S_{abc}=\sum_i\Theta_{ai}T_{i,bc}.
\]
BU 的矩阵界在同一场给
\[
 \|S_h\|_{\rm HS}\le c_*\rho^{3/2}\|\Theta_h\|_{\rm HS}.        \tag{38.8}
\]

因为 \(|s|^2=\sum_iq_i\) 为常数，原实际输出在自身过滤下是时间齐次扩散：
\[
 dz_t=m(z_t)\,dt+dW_t,\qquad m(z)=E_{\sqrt q\,z}s,\qquad
 Dm=C_z,\quad z_0=0 .
\]
固定有限系统中漂移光滑、全局 Lipschitz。其流导数 \(J\) 满足 \(J'=C_zJ\)，从而 \(\|J_u\|_{\rm op}\le e^{\rho u}\)，无需不同时刻协方差矩阵交换。对光滑且相应积分存在的 \(f\)，梯度估计和后向半群鞅给所有有限 \(t\) 的实际法方差界
\[
 \operatorname{Var}_{\rm actual}f(z_t)
 \le K_\rho(t)E_{\rm actual}|\nabla f(z_t)|^2,\qquad
 K_\rho(t)=\frac{e^{2\rho t}-1}{2\rho},\quad K_0(t)=t .        \tag{38.9}
\]
系数为 \(1\)，不是 \(2\)。这是一份针对本有限扩散的完整标准证明；没有借用另一不变分布下的方差恒等式。

实际输出的整体翻转对称性使 \(\Theta\) 为均值零的奇函数，而 \(\nabla\Theta=U\)。于是
\[
 E_{\rm actual}\|\Theta\|^2\le K_\rho(t)\mathcal E_4(t),\qquad
 \boxed{\ 6E_{\rm actual}|\langle U,S\rangle|
 \le b_\rho(t)\mathcal E_4(t),\quad
 b_\rho(t)=6c_*\rho^{3/2}\sqrt{K_\rho(t)}.\ }                 \tag{38.10}
\]

### 5.1 精确残差和积分因子

原四阶能量方程仍须保留
\[
 \mathscr R(t)=\mathcal E_5(t)
 -6E\langle U,C_1U\rangle
 -2E\langle U,\kappa_{4,h}(Y_h,s^{\otimes3})\rangle,\qquad
 Y_h=\sum_iq_i\operatorname{Cov}_h(X,\sigma_i)\sigma_i .
\]
在每个已实现的场下，\(Y_h\) 的系数只在该累积量内保持固定。虽然
\(0\le q_i\operatorname{Cov}_h(X,\sigma_i)\le\alpha w_i\)，这并不给源腿内积定号。精确恒等式和 TF 的支付为
\[
 \mathcal E_4'=\mathscr R-6E\langle U,S\rangle,\qquad
 |\mathcal E_4'-\mathscr R|\le b_\rho\mathcal E_4 .             \tag{38.11}
\]
令 \(v=\sqrt{e^{2\rho t}-1}\)，则
\[
 \Psi_\rho(t)=\int_0^t b_\rho(u)du
 =3\sqrt2\,c_*(v-\arctan v),\qquad
 \Psi_\rho(t)\sim4c_*(\rho t)^{3/2}.
\]
从而
\[
 \boxed{\ \mathcal E_4(t)\le e^{\Psi_\rho(t)}
 \left[T_0+\int_0^t e^{-\Psi_\rho(u)}\mathscr R(u)\,du\right].\ } \tag{38.12}
\]
在 \(\rho t<1\) 时，可比较 \(K_\rho(t)\le t/(1-\rho t)\)；对应累计上界为
\(6c_*[\arcsin\sqrt{\rho t}-\sqrt{\rho t(1-\rho t)}]\)，在端点连续延伸为 \(3\pi c_*\)。旧点态比较只在严格域内有效；新的 \(K_\rho\) 本身在每个有限时间都有限。零活跃集按原未除法定义处理。

## 6. 合并后的缺口和下一步

SE 的 (38.3) 支付 \(\mathcal E_5\) 在时间零的第一阶增长；它没有给出 (38.12) 中整个正时间残差积分。BU 控制高分块总余项及一个两块创新；剩余一块、两块漂移仍保留。TF 将同场三阶交叉项归入当前 \(\mathcal E_4\)，并未支付第五阶能量和源腿。三个结论不能拼接成 \(\mathcal E_4(t)\le C(t)T_0\)，也不能删去残差积分。

接续要在同一原适配、全源和实际观察下，取得尺度与观察维数一致的 \(T_0\) 相对正时间控制，再完成指定 PM 移动源和固定尺度的完整观察极限。第37批的真实源序反例禁止无条件全时间系数单调推理，但并不否定一个带精确假设的小时间定理。后续发展53的纯四阶矩阵及源系数包络工作不在本批采用范围，也不是 SE、BU、TF 的前提。

即使这一相对预算完成，原问题中的正非高斯幅度、固定纯幂指数、不抽子列的全网格及全部矩极限、OS 公理和特殊共形协变仍须分别证明。当前原问题仍为 OPEN。

## 7. 来源、审查和写入范围

SE 的正文、作者 source、freeze、完整审稿、审稿来源为 \(421,252,226,189,683\) LF；BU 为 \(374,371,290,215,305\) LF；TF 为 \(155,266,202,176,284\) LF。每包均只有 gram_pair_review40 的一票完整非作者数学审查。root、complex_strip_author 及其子代理 same_component_moment_check41 的数学贡献均属作者侧。root 已按最终身份亲读全部五件并分别接收；所有当前路径及来源指针重新核定。作者 source 中的早稿、pending 状态、个别有界读取和历史失败保持原字节，后来的接收记录陈述新状态。

SE 对 CJN 的采用限于已经核读的原 \(k=2\) 输入；BU、TF 复用既有 DSS 及本 unit 的完整有限证明，并各自记录原法、钉住及读取范围。标准扩散方法由 TF 自行证明，未宣称一般方法的新颖性。其他 unit 平等、只读；本批初始核对记录其目录哈希，没有把目录清点写成新的证明正文阅读。

基线为已实际发布的第37批，提交 1c3a6cbe255be6c3823fcbd6295b958ee398ffc3，自有树 43efe4bf946a04bc3f73f2153750742d778fba7f，共 \(585\) blobs、\(6\) 个子目录、\(591\) 条完整树项。root 已完整读取其 \(370\) LF 最终回读；全部改变的 \(13\) 件 raw 字节与候选一致。该批最终收据首次因 observed_utc 键缺失而在写收据前失败，原输入已逐字归档，后来将已有的真实 readback_completed_utc 作为同值别名修复并成功写收据；没有创造新的观察时刻或再次写远端。更早的读路径、JSON 解析及来源键失败继续保留。

本批 14:02:06 UTC 的只读快照中，main 仍为该第37批提交，全部 \(591\) 条自有树项一致，并记录 \(19\) 个 PID／进程名；14:09:46 UTC 又核对全部 \(585\) 个本地 blob，无增删或字节差异。这些是各自时刻的元数据证据。旧会话后台是否完全停止、旧未发布工作是否恢复仍为 UNKNOWN，不假定内容已经恢复。本批一次旧导航文件名猜测读取返回不存在，随后通过文件清单定位真实文件并完整读取；没有由该失败读写任何正文。

计划只在本 unit 新增六份冻结正文／审稿的逐字复制、本报告、报告审查、合并来源及来源绑定审计，并修改五份导航：共 \(10\) 个新增文件、\(5\) 个既有导航文件、\(15\) 条改变路径。预期自有树 \(595\) blobs、\(6\) 个子目录、\(601\) 条树项；其余 \(580\) 个既有非导航 blob 不变。实际写入前再次核对完整自有树，按最新父提交构造只含本 unit 路径的覆盖，采用 expected parent 的非强制更新；发布后重新核对全部树和所有改变的 raw 字节。根级指南、人工状态及其他 unit 的并发内容按实际最新父树保留。

最终状态：原问题 OPEN；SE、BU、TF 完整数学审查已完成，本报告完整采纳审查及第38批实际发布尚待完成。
