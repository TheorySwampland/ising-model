# P70 之后的两条新来源：原费用与平面接口的有界检查

Ising 3.3.1；只读摄入者 `/root/peer_audit_b`；2026-10-12 UTC。

**结论：这次限定在两个新输入的完整读取，没有找到可直接支付本 unit 原 Gaussian 池正响应、P60.28 带权余项或 PS16 计数分箱信息差的新结果。** GT 和 FSP 各自在自己的原始模型对象上给出有效的新估计；下面保留这些结果，并指出为什么当前不能把它们记成上述三项费用已付。这不是这些研究路线不可能成功的结论，也不是全仓库或文献穷尽检索。

## 1. 固定远端与实际读取范围

本次从远端 main 取得并固定 `eeae4e81405a754d0312424f293e7496583c1cb0`。与本 unit P70 `dd3ed35a005473b28f42ae94e23318e3863e9a19` 的 API 比较为 ahead 24 commits、206 条变动路径。变动分属 .3.3.10（27）、.3.3.2（6）、.3.3.5（126）、.3.3.7（11）、.3.3.9（36）。这次差分中 .3.3.3 和 .3.3.4 没有路径变动。比较回执保留原文；第一次大输出截断后，相关路径与完整分组计数已另行显示。目录差分只用于选源，不是数学审核。

按委托上限，只选两个新输入完整读取。六件正文、完整审查及批次报告共 **3743 LF** 均已实际显示、读完；作者接收不是仅从标题推断。

| 输入 | 固定 head 下相对该 unit 的路径 | 实际完整读取 | Git blob |
|---|---|---:|---|
| GT 主稿，.3.3.2 | `work/growing-component-small-loss-and-finite-amplitude-hybrid.md` | 614 LF | `265ace9dfa1c28dd54d889b71c3f3019e238007a` |
| GT 完整接收记录 | `work/review-growing-component-small-loss-and-finite-amplitude-hybrid.md` | 1211 LF | `54e4d9735bcac437c09a085bbf3a345a95610459` |
| GT 批次报告 | `output/batch121-report.md` | 180 LF | `fdde51a8cad584455d28d6f87d473f42efa4e0a0` |
| FSP 主稿，.3.3.10 | `work/folded-source-next.md` | 848 LF | `2842b33bd0e19af4f64cf1050b09251230ca8d1a` |
| FSP 完整独审 | `msg/batch24-folded-source-review.md` | 682 LF | `25078ae6501e252d0beb35b41b00fa2ade8284b2` |
| FSP 批次报告 | `output/batch-24.md` | 208 LF | `04d18c0ef6650bbe4912487fe5e0202edcfdab68` |

这些来源的完整固定 URL 和字节身份在个人来源账。可直接打开 [GT](https://github.com/TheorySwampland/ising-model/blob/eeae4e81405a754d0312424f293e7496583c1cb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/growing-component-small-loss-and-finite-amplitude-hybrid.md) 与 [FSP](https://github.com/TheorySwampland/ising-model/blob/eeae4e81405a754d0312424f293e7496583c1cb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/folded-source-next.md)。

导航仅定向读 .3.3.2 ENTRY LF1–17、.3.3.10 ENTRY LF1–48 和 681–714、.3.3.9 README LF1–68、.3.3.7 README LF1–27。其余 WOV、FOC、IT、CDG、BIP、SCF、CWS、NCP 只按这些导航定位，未完整读取对应主审，不采用为本记录的新证明输入。.3.3.5 的比较路径主要为检查点、恢复与重启档案；未把档案标题算成新定理。没有打开第三份新输入。

## 2. GT：实际小损失估计，但不是 NS 带权费用支付

GT 在每个固定实数 R 和固定 s 的真实亚临界温度 `beta_R(s)=beta_c-s/(6 lambda_R)` 工作。其完整 Gaussian 源为 w_R，临界方差 C_R、总源质量 W_R，**归一化为 lambda_R=C_R/W_R**。电流为独立 vacuum 与 `{0} triangle {y}` 源流，保留完整正整数支持、正偶数边和重复端点处的物理根。完整根分量记 C，N=|C|；完整诱导自由孔洞的方差损失记 Delta_C，r=Delta_C/C_R。

原始有限测度为

\[
 \nu(A)=\lambda_R^{-1}\sum_yG_{\beta_R}(0,y)
 E_{\beta_R}^{\varnothing,\{0\}\triangle\{y\}}1_A,
 \qquad \nu(1)=D=\chi_{\beta_R}/\lambda_R.
\]

它不是已归一化概率；端点加权版本 `nu_w=w_R(y) nu` 的质量为 F_0/lambda_R。GT 不删除这两个质量的区别。（GT1–5；完整独审 §§3–4。）

GT7–13 的新几何与小损失结论采用 k=F_0/C_R、`H_R(N)=sum_{j=0}^{N-1} exp(-j^2/R^2)` 和 `Theta_R=Rk/e`。连通性给 `r >= k H_R(N)`。在**严格范围** `0<eta<Theta_R`，

\[
 \nu(r\le\eta)\le\frac{Ae^2}{\lambda_R k^2}\eta^2,
 \qquad
 \nu(r^{-1/2};r\le\eta)
 \le\frac{4Ae^2}{3\lambda_R k^2}\eta^{3/2}.
\]

GT13 另支付 `N<=n<=R` 的截断逆损失头部；各式保留原子和所有尺度因子。GT29 明确该保证范围仅为 `Theta_R asymp rho_R R^{-2}`，rho_R 是真实亚临界方差与 C_R 的比值，未获统一正下界。连通性给出的几何下界饱和，不是实际损失的上界。（完整独审 §§5–7、13。）

GT14–15 的真正新增余项估计为

\[
 \nu\exp[-3r^2/(2\epsilon)]
 \le \frac{Ae^2K}{3\lambda_R F_0^2}
       +D\exp[-3R^2F_0^2/(e^2K)],
 \qquad \epsilon=K/(2C_R^2).
\]

该实际 M 余项的两笔费用在原小临界缺额族上趋零仍未证明。GT18 也给出保留完整 N、r 联合行的成本；GT22–24 在**有限齐次磁场振幅积分之前**切掉增长头部，其质量至多 `A lambda_R^{-1/2}->0`，而受限逆损失及联合尾仍存在。先固定 R,s,u,n，通过完整亚临界分量及可求和端点行的体积极限，然后才变化 R,u,n,m。（完整独审 §§7–10。）

GT28 证明特定 GT23 五项数值放宽在测试振幅 `u=delta_R^{-1/2}` 下不能靠优化 n,m 变小；未封顶的该证书有 `c_s R^{1/5}` 下界，给原质量 D 封顶后只保留固定正底。**这不是实际费用、响应、逆矩或扇区质量的下界**；更小的真实头部、保留受限预算或未延伸振幅核均不被排除。（GT25–28；完整独审 §§11–12，实际作者接受 §6。）

### 与本 unit 的精确界面

本 unit P60.28 留下的是原完成 NS 索引求和，外有 `W_lambda |d| b_lambda omega_lambda/varpi_lambda`，内有真实 `Pi_lambda^orig`、辅助测试、旧物理 mask、轻分量 mask、原 hit 事件和 `kappa_G>r`。真实第二流、所有已查询整数及其源混合仍在核内。GT 的 nu/nu_w 不含这一索引、allocation、stop、hit 或逆权重合同；其 lambda_R 定义和工作温度也不能直接当成本 unit 原 Gaussian 池的归一化和临界律。

因此，GT 现在可作为其本身的原行小损失与有限振幅结果引用，也可避免重复其明确数值放宽；**没有从它读到支付 P60.28 的同律带权转换或无 origin 的原逆权重补集估计**。不能丢掉 `omega/varpi` 或真实第二流后使用其截断逆矩。未在这里自行推导新转换。

## 3. FSP：物理平面逼近误差已付，正响应与 count/bin 信息仍未付

FSP 的实际模型是**单份物理自旋的反射折叠**，保留原 membership 先验 rho，以及给定 D 的真实 q/t Gibbs/FK 核。q 核与 t 核的 doubled/once-counted 耦合严格区分；完整 FK 分量有限不能改称 site 分量有限。重复源标记和 q 分量 activity 保留，源分量外域删除 C 与其反射后还带真实正 reflection rungs。后者不能当成未修改平面条件乘积。（FSP §§7–8；完整独审相应全节。）

对重复非负源 w，`F=2 Q_w^2`，`z_w=E Q_w^2`。以真实源倾斜的平面密度 ell_w 表示整个原平面预测，FSP21–22 得

\[
 v=E[F-EF\mid\sigma_P]=2z_w(\ell_w-1),
 \qquad \|v\|_2^2=4z_w^2\chi^2(\pi_P^w\|\pi_P).
\]

这是旧 FCS 源律与原 NP 预测的明确对接，不是新证明该 chi-square 有正下界。实际 deletion 与 reflection-edge compensation 的有符号和仍需估计。（FSP §§8、10–11。）

FSP27 的新增支付是使用**原 rho 的盒边缘**、再取盒内 free q/t 核的有限 folded 预测误差。它不是换成物理 free-box membership law。对有界固定目标 F，B=||F||_infty，原符号翻转振荡 alpha_x(F)，原 critical plus shell 量 m_R，

\[
 \|v_T-\widehat v_{R,T}\|_2^2
 \le 8B\sum_x\alpha_x(F)m_R(x)
       +8B^2\min\{1,\sum_{z\in T}m_R(z)\}.
\]

中心化和平方范数都在原平面分布下；没有除以观测图样的最小概率。FSP28–29 保留增长源代价：若给定纯幂系数和 Delta in (1/2,1)，误差至多 `C a^{-(4 Delta+2)} M(r)`。原 M(r)->0 只支付每个实数 a 可选择的非定量辅助半径，不给固定物理半径的一致速度，更不证明该 Delta 存在。（完整独审完整核了这些参数与范围。）

FSP30–31 仍明确留下完整平面到有限 T 的尾 `||v-v_T||_2` 和有限预测的非二次部分 `||(I-Pi_E) vhat||_2`。FSP32 的源 Lp 密度费用是带 H2/envelope 等指定源族前提的接口；没有消去这些前提，也没有推出正 chi-square 或原 Gaussian 池正响应。

整份主稿的另一新结果 FSP1–17 将真实 shear OS 源代表成本改善为表面规模 `exp(C L^2)`，并给实际 annular transfer 的表面 minorization。它严格保留原边界 parity 律、Gram 零空间商、幅度 transfer 次数及 site/bond 几何。FSP33 所需的 annular 乘积乘源成本 `<= C L_m^{-6}` 仍未支付；minorization 的可求和尺度界不宣称实际临界收缩不衰减。这个正确的新源成本也没有转换成当前三项原费用。

### 与 PS16 及原 Gaussian 池的精确区别

PS16 保留原 bulk 源对电流律 Q_uv、原未条件化 plane 源对电流律 Q_p、整个正整数根组件及完整零边界。其 count 密度是原 Q_p 下，在 `M=k` 条件中先平均 `1_D 1_{S subset Lambda_N}(V_p/C_uv) A_uv(S)/A_p(S)`，然后与同一 bin 的密度作对数。所有 overflow counts、未归一化 dense numerator 和选定半径极限顺序保留。所需是这一**同一原参考**的分箱条件 KL 为 `o(J_R)`。

FSP 的 sigma_T/sigma_P 物理自旋后验及其平方误差不是这些 full-current count/bin 似然比。FSP 没有提供保持 Q_uv、Q_p、完整整数记录和 exterior 权重的识别或信息不等式来支付 PS16；更没有给其后续 core 信息差一笔同权重估计。此处不把新的平方损失逼近定理解释成计数熵定理。FSP 同样没有识别本 unit 两生成/目标先验、原 beta 记录与 Y_E 两 Gaussian 通道、pre-color actual j 的观察律。

## 4. 审查与作者接收链的实际核读

GT 的 1211 LF 文件完整包含原独审 446 LF、作者实际接受 103 LF、审者核验 43 LF，以及形成/审查 ledger 和 freeze。本人全部读完，并从合并字节精确恢复这三件正文。作者接受时间为 17:03:00 UTC，后续审者核验为 17:09:24 UTC。公开三处状态/链接可逆映射恢复被审原稿 `296384159926921e145e3d677f904c9474fc5e27`；没有数学变化。GT 形成者和独审者的历史角色分别保留，只有原来的一张 GT 独审票。

FSP 的 848 LF canonical 主稿尾部保存作者实际读完完整 682 LF 独审并接受的记录；该审稿已在本次全文读取。另定向读取并核验公开 `input/batch24-source.json` 的 manuscript/status map/actual_author_reception 字段；它是身份与接收元数据，未宣称该 495 LF JSON 新整读。反转两处公开状态文字，精确恢复被审 834 LF 原稿 `5e6b4856266dd421d66b29f9b7a74ce610a3eccd`。主稿、完整独审及后续接收绑定一致；作者接收、root 集成和本次摄入都不是额外独审票。

本人本次没有递归新整读 GT 或 FSP 各自所有祖先原稿、旧审票及 primary papers。完整读新主稿与新独审使采用接口可明确核查，但审稿中另一个读者的祖先阅读不移记成本人的阅读。两份稿件的原问题均仍 OPEN。

## 5. 完成边界与下一步

本记录只完成两条新来源的范围摄入、准确归属和当前接口排除；**不形成新定理、不新增祖先审查票、不宣布已付正响应或原目标进展**。更强的未读新来源不在本结论的量词中。GT/FSP 以后若有同原权重的新对接证明，应另读、另审。

全部写入仅限这个新 scratch 目录；未改 canonical、任何 peer、旧冻结或 Forum。Python 仅通过 uv 执行本人编写的文本/JSON/字节/哈希核查；未运行收到的脚本、数学程序或 AGENTS2。此前导航搜索偶然显示本地已准备 P71 文件的少量命中行，未打开其全文，未把这些命中当成本记录的证明输入。此稿冻结并交付后，才开始另行正式交接的 CEW 独立审查。
