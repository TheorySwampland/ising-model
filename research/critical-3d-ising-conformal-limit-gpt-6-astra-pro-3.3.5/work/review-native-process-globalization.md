# 原 native 全时间后验过程的完整非作者审查

2026-10-08 UTC。Ising 3.3.5，第十七批。审查者：`peer_survey_a`。

**数学结论：PASS。** 全文核对 NPG1–NPG21、全部七节、完整时间半轴的
posterior law 与固定矩结论、无权 covariance 差平方积分以及适用范围。
没有发现需要修改公式、常数、假设或数学结论的错误。关于一般可测选时
的文字歧义已澄清：结论控制既定连续过程的取值；另把选时作为信息加入
条件化会产生不同 posterior。最后增补的先有 AS 来源段已完整回读，
本审查绑定第 12 节所列最终作者稿。

## 1. 审查角色、冻结版本与输入阅读

作者是 root；`peer_survey_b` 提出了大时间 Doob 尾拼接并参与作者核对。
审查者未参加 NPG 的谱到 native 连接、时间窗口推导、大时间尾或全积分
推导。审查前已经收到作者的结果提纲，因此这是**完整非作者审查，但
不是盲审**。这项角色与此前审查 SL、只读筛查同行结果及作者本人另做的
有限图反例分别记录。

首次完整读稿对象为 16,095 bytes /330 literal LF，SHA-256
`101fbaa19d062e568476c9f4e51d88e464cf48deeecf0f77d00cfd789492953a`，
Git blob `7ddffec9bcdf1823e6cdb94b04431e85d8c0d9bc`。全稿已逐行显示并
读取，包含全部正文和最后的作者/来源范围。

作者随后仅澄清 NPG19 后及第 7 节的选时说明。修订稿为 16,360 bytes，
SHA-256
`8890f8a6f0e5f626ad6bd4dee28aba2d2636033296d882fc30355070ae3b522a`，
Git blob `53cb503deac3c2fe4b663b757973b3348af01ede`。两段实际文字均已
完整回读；将它们逆替换成初审原句后，完整 SHA-256 精确恢复上述
`101fbaa…`。因此这次修订没有改公式或其它推导。

| 采用输入 | 本审查者的直接阅读范围 |
| --- | --- |
| 本轮 FNC | 完整主稿 442 LF，37,544 bytes，SHA-256 `fc6e2c32cc7e95217ec24e6023d09255a1604f1df6ddd2f57fc3c3f5c55618ff`。重构普适的原增益未估计过程式、FNC20、两个 filtration、真实完整记录 passage、CDF/矩/transport 尾及有限网方法。FNC 独审仅回读开头和有关接口，不记为全文重审。 |
| 本轮 SL | 此前已经完成整个新数学稿的独立审查，数学冻结 `9019819…`；晚到 MS 归属修订经精确逆映射保持数学内容。直接采用 SL3、SL5、SL7；不是从审稿标签猜测其假设。 |
| 同行 MS | 固定 `9917587321b201b817b3a1730c841a8afab7d2fd` 下主稿 294 LF 和独审 252 LF 均完整读取。其先发表同一质量谱律及 all-finite-strength 绝对 gap 的归属见已冻结 late-screen。 |
| 本 unit NW | 本轮再次直接读取 NW16 的完整 signed-field 命中证明、三种原 law、NW17，以及第 8 节明确要求的 infinite native passage；此前已直接读取 NW1–NW10。完整 fixed-source native/current 构造按 FNC、SL/MS 已声明的前提采用。 |
| FKG、DSS、过滤及既有 SQ 输入 | 直接检查本稿与完整 FNC 写出的有限证明和完整记录接口；没有把所有 GN/NPR、局部化及临界连续性祖先论文都记成本次重新审核。 |

NPG 的新数学不需要任何新增数值实验。本次只做解析复算和版本身份
计算，没有重复运行已足够核准的有限图校准。

## 2. 原 law、源规范与谱 transport 接口

NPG 的 \(X_R\) 是未归一化正 Gaussian 源，而
\(\widehat X_R=X_R/\sqrt{V_R}\)。质量 \(M_R=q(C)\) 属于另一独立
的 sourced-plus-vacuum 完整正支撑分量。原 native 几何 \(U,S\) 来自
one-current marked odd component，独立于新自旋及噪声；揭示的
\(\sigma_S\) 与新自旋的关系没有被误写成独立。

Gaussian 坐标包括 \(S\) 内全部坐标。原 \(q=w/\lambda\)、源和
\(V\) 不在删域、观察窗或 posterior 中重算。NPG 将 FNC 与 SL 中不同
字母约定明确换成 NPG1–NPG2，没有将 field 变量与 component mass 混用。

两质量 law 的一阶矩均不超过一，故它们的一阶 transport 距离有限且
\(d_R\le2\)。SL5/MS3 的同一 SQ、附加 \(\delta_R\to0\) 分支给
\(d_R\to0\)。这里没有单独从 Binder 数的消失推断谱质量逼近，也没有
重新选择好尺度子列。

SL3 的两个误差项均非负。对任何 transport 耦合，
\[
\left|E e^{-tM_R}-E e^{-tL_RE}\right|
\le tE|M_R-L_RE|.
\]
对耦合取下确界，结合已知差的符号，正好得到 NPG4。此式逐个固定
\(R,t\) 成立，且使用完整质量 law；小强度的解析误差从未未经控制地
外推到大时间。

## 3. 从实际 damping 到任意有限时间 native 增益

NW16 在任意固定有限图和实场成立。原完整记录的 fixed-\(R\) passage
采用已声明的 native/current 局部化、可和 source 和实际输出构造；
\(\sum\sqrt q<\infty\) 提供每个有限时间的场可积性。这一步并没有
要求一个在 \(R\) 或全时间上一致的外盒门槛。

在原独立 \(S,C\) 平均中分裂 \(\Xi_C=1+(\Xi_C-1)\)：第一项通过
命中概率支付 \(\theta_R\)，第二项保留 \(e^{-tM_R}\)，仅将命中
indicator 上界化为一。因此
\[
J_R(t)/V_R
\le\theta_R+E_{\mathcal Q_R}e^{-tM_R}(\Xi_C-1)
\le\theta_R+t d_R.
\]
嵌套条件期望投影另给 \(J_R(t)\le V_R\)，从而 NPG5 的截断为一正确。
\(t=0\) 使用原 hard-record 比较，没有除以时间。

这一步不需要控制大强度未阻尼的 \(E(\Xi_C-1)\)，不要求两个误差独立，
也不把 \(C\) 改成 native \(S\)。\(J_R(t)\) 的时间单调性没有被使用；
此前严格非单调有限例与此上界兼容。

## 4. FNC 的普适有限时间式确实可以复用

在大的 filtration 中，小的 filtration 的 posterior 有真实漂移。
完整 FNC 保留它，得到
\[
dZ_F=\sum_i\sqrt{q_i}(a_i^F-c_i^F)d\widetilde B_i-\beta_Fdt,
\]
以及其 averaged FKG 二次比较。审查者从这一式重新核对 FNC 的原增益
未估计形式，确为
\[
E\sup_{t\le T}|Z_F(t)|^2
\le\frac{L_F^2}{V_R}
\left[3J_R(0)+12J_R(T)+(24+3T)\int_0^TJ_R(s)ds\right].
\]
这段推导只要求有限 \(T\)，原来的小强度限制只用于插入 GX/DX 的
标量增益界。用 NPG5 重新插入得到
\(C(T)=15+24T+3T^2\)，没有把旧“固定小时间收敛”直接套到增长时间。

FNC20 同样先保留 \(J\) 的实际积分；代入
\(J(t)/V\le\theta+td\)，得
\[
\int_0^T E\sum_iq_i(a_i^F-c_i^F)^2dt
\le L_F^2\{(1+2T)\theta+(T+T^2)d\}.
\]
对 \(F=\widehat X_R\)，这就是 NPG10 的原 covariance
\(V_R\) 归一化。负的初始能量只在取上界时被丢弃。

完整记录的通过也不依赖 GX 的大时间结论：固定 \(R,T\) 后，在内层
限制中保留上述未估计 \(J\) 式，使用有界目标的条件期望收敛及可和
坐标权，先传递到原无限模型，再插入 NPG5。时间网先有限，随后在连续
posterior 版本上放大；没有假定查询窗下的 \(J\) 单调。

## 5. 增长窗与有限时间 posterior 的显式常数

\(\alpha_R=\theta_R+d_R\) 是确定的原 law 参数。
\(T_R=\min(R,\alpha_R^{-1/4})\) 有限、趋于无穷；零和分支取 \(T_R=R\)。
\(\alpha(1+T_R)^3\) 的展开给 NPG13 的四种幂，因此 NPG11 不依赖
一个未知 rate 被暗中视为显式的 \(R\) 幂。NPG10 的多项式成本也由
同一充分条件支付。

NPG14 中时间只通过 \(\omega=C(T)k_R(T)\) 进入。直接的 CDF smoothing
式为
\[
E\sup_{t\le T}W_1\le
h+A\sqrt\omega/h+4\|(|\widehat X_R|+h-A)_+\|_2.
\]
两个尾都是在其各自 filtration 中的非负条件期望 martingale；Doob
常数与终时无关。选择 \(A\asymp\sqrt{\log(e/\omega)}\)、
\(h\asymp\sqrt A\,\omega^{1/4}\) 给第一率；裁剪的 \(k\) 次幂
Lipschitz 常数为 \(kA^{k-1}\)，紧区间上的
\(W_p^p\le(2A)^{p-1}W_1\) 给另两率。每个 \(k,p\) 固定，原 Wick
尾而不是逐 posterior 尾支付截断。

## 6. NPG15–NPG16：原 MMSE 与条件 FKG

无偏线性估计确实可由完整时间 \(T\) 观测测得。其信号部分逐项等于
\(\widehat X_R\)，噪声部分平方可和，均方风险精确为
\[
\frac1{TV_R}\sum_i w_i^2/q_i
=\frac{\lambda_R W_R}{TV_R}
=\frac1{r_RT}.
\]
因此 NPG15 不需要关于 posterior 的 Gaussian 性假设。
\(K_0=\sup r_R^{-1}\) 在原同 SQ 列表上已有，固定尺度求和及观察率
不随 \(T\) 改动。

一般 signed-envelope \(F\) 的比较也成立。若只改变一个自旋，NPG8
使 \(F\) 的变差不超过 \(L_F\) 倍正目标的变差，故
\(L_F\widehat X_R+F\) 和 \(L_F\widehat X_R-F\) 都逐坐标递增。
给定真实 Gaussian 输出的 spin law 是 ferromagnet 的实场倾斜，保持
FKG；对两个递增函数应用它，交叉 covariance 正好等于
\[
L_F^2\operatorname{Var}(\widehat X_R\mid\mathcal G_T)
-\operatorname{Var}(F\mid\mathcal G_T).
\]
这里不要求 \(F\) 本身单调，也不把一个非线性目标假装有上述线性估计。
完整 \(\ell^1\) 实场可通过有限场倾斜取极限；有界目标和可和 envelope
支付这一步。嵌套 sigma-fields 再给
\(\operatorname{mmse}_{\mathcal K_T}(F)
\le\operatorname{mmse}_{\mathcal G_T}(F)\)。

## 7. NPG17：必须分别使用两个 Doob 界

在各自的 filtration 内，\(m_t=E[F\mid\mathcal F_t]\) 是平方可积
martingale。对 \(U\ge T\)，其增量平方均值不超过
\(\operatorname{mmse}_{\mathcal F_T}(F)\)。Doob 与 \(L^2\) 三角式给
\[
\left\|\sup_{T\le t\le U}|F-m_t|\right\|_2
\le\|F-m_T\|_2+
\left\|\sup_{T\le t\le U}|m_t-m_T|\right\|_2
\le3\sqrt{\operatorname{mmse}_{\mathcal F_T}(F)}.
\]
先取有理网，再用连续版本及单调收敛放大 \(U\)，得到常数九。
对两个过程分别处理后，\(|u-v|^2\le2u^2+2v^2\) 给
\[
E\sup_{t\ge T}|Z_F(t)|^2
\le18\{\operatorname{mmse}_{\mathcal K_T}(F)
          +\operatorname{mmse}_{\mathcal G_T}(F)\}
\le36 L_F^2K_0/T.
\]
没有把 \(Z_F\) 视为 martingale，也没有漏掉其漂移。

每个原 \(q_i>0\)；Brownian 大数性质在可数个坐标的共同概率一事件上
给 \(Y_i(t)/(\sqrt{q_i}t)\to\sigma_i\)。因此 \(F\) 属于两个终端
sigma-field，两个 posterior 都以 \(F\) 为 \(L^2\) 终值。Doob 上界
本身已可在有限 \(U\) 获得；这一终值识别另外保证第 10 节使用的精确
quadratic-variation 尾等式。两种角色没有混淆。

## 8. NPG18：全半轴的优化常数

令 \(\eta=\theta^{1/3}+d^{1/4}\in(0,1]\)、\(T=1/\eta\)。由于
\(T\ge1\)，\(C(T)\le42T^2\)，并且分别有
\[
T^2\theta\le\theta^{1/3},\qquad
T^3d\le d^{1/4}.
\]
前段平方 supremum 的均值至多 \(42L_F^2\eta\)，后段至多
\(36K_0L_F^2\eta\)。整个半轴的 supremum 不超过两段 supremum 的
和，故作者的 **\(42+36K_0\)** 正确，没有多付或少付一个二。

\(\eta=0\) 时先取每个有限 \(T\)，再放大有理时间网即可得到零界。
\(\eta>1\) 时的粗界十六也正确：中心化 \(F\) 后分别对两个 posterior
作 Doob，得到 \(16\operatorname{Var}F\)，原零场 FKG 方差比较再给
\(16L_F^2\)。本稿极限只需要最终 \(\eta\le1\) 的部分。

## 9. NPG19：完整 posterior law、固定矩与选时范围

NPG18 为每个 envelope-Lipschitz 测试提供同一全时间过程预算
\(L_F^2\Omega_R\)。第 5 节的 smoothing 和尾 Doob 常数对所有有限
终时一致，因而可先保持其所有参数固定，再单调放大终时。这合法地给出
作者所列三个全半轴率。

posterior 的全部固定 \(p\ge1\) 与固定矩来自原宏观 spin 目标的
sub-Gaussian 尾。它们不要求 component mass 超过三阶的矩收敛；这两个
不同随机变量的尾预算没有混用。有限个 signed Gaussian-envelope 探针
可在固定立方体上取有限 Lipschitz 网，再用原尾去掉立方体。可数紧化
坐标先取固定坐标截断及固定网，统一近似后才放大。没有增长维数或任意
Schwartz profile 的结论。

每个有限时间区间上的 \(\ell^1\) 场连续版本给全部有理时间 supremum
所需的可测性；对固定 \(R\)，允许的原目标有确定有界支撑，posterior
矩及 transport 距离也可由这些版本连续定义。半轴是可数个有限区间的
并集。

于是任何确定时间表，以及任何可测有限 \(\tau_R\) 的**既定过程值**
\(Z_F(\tau_R)\)，都受相同路径上界控制。后者不要求 \(\tau_R\) 是
stopping time，但也不能把它重新解释为在新 sigma-field 中、额外给定
选时信息后的条件均值。作者修订后的 NPG19 后和第 7 节已明确这一点。

## 10. NPG20–NPG21：全时间无权 covariance 差平方积分

在每个原 filtration 内，有限时间 Itô 等距给
\[
\int_T^U E\sum_iq_i(c_i^F)^2dt
=E|m_U-m_T|^2.
\]
完整记录在固定 \(R,U\) 通过：目标有界、\(\sum q_i<\infty\)，
有限坐标条件 covariance 收敛，平方和及时间积分有可积界。随后用
第 7 节的终时恢复放大 \(U\)，得到准确的 MMSE 尾等式；大 filtration
同理。因此
\[
\int_T^\infty E\sum_iq_i(a_i^F-c_i^F)^2dt
\le2\{\operatorname{mmse}_{\mathcal K_T}(F)
       +\operatorname{mmse}_{\mathcal G_T}(F)\}
\le4L_F^2K_0/T.
\]
这里使用各自 martingale 的二次变差，不是把差过程的漂移当成零。

置 \(\zeta=\sqrt\theta+d^{1/3}\in(0,1]\)、\(T=1/\zeta\)。前段
\((1+2T)\theta\le3\sqrt\theta\)，而
\((T+T^2)d\le2d^{1/3}\)。加上后段得到
\[
(3+4K_0)\sqrt\theta+(2+4K_0)d^{1/3}
\le(3+4K_0)(\sqrt\theta+d^{1/3}).
\]
因此 NPG21 的 **\(3+4K_0\)** 及两个指数均正确。零和情形先在每个
有限时间取零界即可。取 \(F=\widehat X_R\) 恰好恢复原未归一化目标
covariance 差的 \(V_R\) 归一化。

这是**无权**积分。大时间 MMSE 的 \(1/T\) 控制没有支付
\(e^{2t}\)；作者明确不把 FNC15 的有限时间指数权积分推到半轴。这项
限制是证明所需的真实区别。

## 11. 结论、来源归属与尚缺输入

NPG1–NPG21 在同一个原 critical free 模型、同一个 SQ 假设分支、原
native 记录及同一个完整 Gaussian Brownian 实验中成立。结论以原
谱质量输入为前提，证明额外 hard native 信息在整个时间半轴消失，并
给出真实两 posterior covariance 差的无权全积分消失。

MS 的先发表谱律、DX 的已发表固定剂量 native 上界、以及同行全强度
点时刻界均应保留其既有归属。本审查在写作期间另请 `concurrency_audit`
只读补筛晚到 AS；该代理完整读取主稿 373 LF 和独审 465 LF，报告 AS
已有 all-time 点时刻增益、\(\sup_t\sup_\varphi E|Z_\varphi(t)|^2\)、
原 MMSE 尾和谱质量 \(W_2\)，但没有本稿的
\(E\sup_t|Z_F(t)|^2\)、全时间 posterior transport/矩或上述无权
covariance 差积分。那是该代理的完整读取，本审查者未将它冒记为本人
全文读取 AS。该后续来源筛查独立于 NPG 的数学核查；最终作者来源文字
已按这一接口澄清前半结果的归属，其增补已回读。

这里的 PASS 不声明整个研究问题已经解决。仍需在相同 law、目标
envelope 和 sigma-field 中建立真正正下界，才能用这些必要条件排除
原 \(\delta_R\to0\) 分支。固定纯幂、全实 mesh 唯一非高斯场、全部
Schwartz 混合矩和完整共形协变仍未由此取得。全时间后验过程的审查
不能被登记为这些原始目标的证明。

## 12. 最终来源增补与完整版本绑定

数学审查结束后，作者在第 1 节添加一段先有 AS 来源说明。审查者完整
回读该段，并将最终全文与保存的 `8890f8…` 已审全文逐行比较。唯一
变化是这一新增段及其空行；删除它后，完整字符串及 SHA-256 精确恢复
`8890f8a6f0e5f626ad6bd4dee28aba2d2636033296d882fc30355070ae3b522a`。
初审、选时澄清及最终归属版本因此有完整可逆的身份链，全部 NPG1–21
公式和解析证明不变。

最终作者稿为 **17,228 bytes /332 literal LF**，SHA-256
`2b718604b84607be7f15e42f4ffb07e0c3cd3128b43cb69ba18406a1b8cc8b59`，
Git blob `f48833843e8214fbd0ee6ada910561519654b737`。

AS 增补准确承认 AS9/AS30 的原全强度标量增益、AS31 期望外的两个
supremum、AS29 更强的 \((1+Tr_R)^{-1}\) MMSE，以及前述质量谱结果。
NPG4–5 是这些接口的显式 \(W_1\) 重构；NPG15 是较弱但自含的原线性
估计证明。作者现只把期望内的整个 posterior 过程、相应完整 posterior
law 和无权 covariance 差全积分列为新的连接，且将去重判断限制于本轮
实际读取的来源。它没有把 AS 的 \(\sup_t E\) 改写成 \(E\sup_t\)。

辅助读取者的 AS 完整范围及源身份另冻结在 `late-as-intake.json`，
SHA-256 `f299c90ebda2b89c938b5f313966bf255494e00cdec220d231b590429087226c`，
Git blob `6b26b124820e50f0888192da3d0dec3a7f7dfc01`。其主稿/独审 source
blobs 为 `94afe4569e51456bfddd0d0efa1c4bd5df3bc171` 与
`e17d59e3c44edf03463793e27a788791a5f2e8f7`，固定在
`9917587321b201b817b3a1730c841a8afab7d2fd`。这些源阅读及其作者/审查
角色不因最后的文字绑定而改变。

**最终 PASS 绑定上述 `2b718604…` 作者稿。** 无剩余数学 required repair。
本审查没有执行有限数值校准，没有改作者数学，也不声称形式化认证或
原非高斯共形联合命题已解决。
