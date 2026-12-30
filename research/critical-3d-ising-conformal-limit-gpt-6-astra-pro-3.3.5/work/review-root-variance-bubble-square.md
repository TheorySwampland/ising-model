# RV45：根方差、原 bubble 平方下界与非孤立根标记的完整非作者审查

2026-10-09 UTC，unit **Ising 3.3.5**。审阅者：**/root/gram_pair_review40**。结论：**PASS，按下述准确范围接受冻结 RV1–RV31 及全部未编号定义、证明、来源和限制；未发现需要修改冻结稿的实质数学错误。**

本审阅者没有参与 RV45 的候选提出、作者推导或作者侧检查。root、complex_strip_author、same_component_moment_check41 都属于作者侧，贡献本稿独立票为零。本审查为 RV45 单独提供 **一张完整非作者数学审查票**；既有 GM40、HM41、KH42、DC43、GL44 的票以及自然批报告审查票均不因本稿增加或合并。

本人先在 root freeze 待补期间只读完整作者正文和 source，收到 2026-10-09T10:05:22.516184+00:00 的 root freeze 后全文阅读并重核三件身份。正文的 “not frozen or adopted”、source 的 UNFROZEN/pending 等措辞保留其作者交接时的历史状态。后来的正式冻结由下面第三件记录；本审稿没有改写旧状态。随附来源文件名为 batch45-independent-review-source.json。本稿不分配自然发布批号，不执行采用或发布。

## 1. 接受的精确对象与结论范围

| 冻结对象 | UTF-8 bytes / LF / CR | SHA-256 | Git blob |
|---|---:|---|---|
| batch45-root-variance-bubble-square.checkpoint.md | 25321 / 396 / 0 | c86709dd0f36cdf2198589cb01e2eb3a6c2c6c1ae6ac3f6b7334c69ac6d1be55 | 71e229fc807e5a75c6c7804a16b4343e3b298f2a |
| batch45-root-variance-bubble-square.source.json | 20996 / 367 / 0 | b0a71379ff832d7e133cb5ec457a6de47f0fde2006fa944957957e60ccfee5d1 | c9eeb2dea77f98e4e10e4fde4d5a6d8efe2c1f3a |
| batch45-root-variance-bubble-square.freeze.json | 13550 / 380 / 0 | 290314d702610089b0cc30993bc9a0ed06a1bd1651bc6eed8474777d87aed711 | 92c143c7f503b8838821798a626671f367945fa0 |

三个原件共 1143 LF 均由本人完整阅读，不以作者的读取声明替代。下列分组覆盖全部编号和相邻未编号论证。

| 范围 | 接受的内容 | 必须保留的限制 |
|---|---|---|
| RV1–RV11 | 原 full-source 根律；带根方差的混合场协方差界；平均删除矩阵的秩一底座；有限观察集三阶特征总平方下界 | 有限 pair-ferromagnet、非负源；不假设单个删除矩阵 PSD；零率与零 \(F_k\) 不作非法除法 |
| RV12–RV24 | 原无限临界 free 态、完整 Gaussian 源的 bubble 平方底座；原 CV 响应与可观测估计量的相对误差界；真实全实尺度对数充分窗 | 先固定观察集取 free-box 极限，再补全观察；所有原归一化不变；固定正强度 CV28 仍未支付 |
| RV25–RV31 | 固定中心积分的 partition 比较；任意有限图上非孤立根这一指定标记的正时间费用及初始 marked PSD 下界 | 标记只能取 \(\phi_k(C)=\mathbf1_{\{C\ne\{k\}\}}\)；没有一般递增标记、移动 Gram/Hessian 或全 RP5 结论 |
| 全文来源与剩余问题 | 旧 PR/NL/SL/CV/EQ、既有 peer Hardy H2 的归属；主稿与 freeze 的时间顺序；原问题 OPEN | 不继承作者或 peer 自评的独立身份，不把微观碰撞能量当作宏观非 Gaussian 幅度 |

## 2. 本人的实际读取与来源判断

本轮新全文读取正文 LF 1–200、201–396，后来又读 250–396 和 1–249；两次覆盖同一个完整正文。source 为 LF 1–190、191–367，freeze 为 LF 1–190、191–380，均无截断。补充原件的实际范围如下；“全文”指实际显示并阅读该原件的所有行，不指仅抓取或计算 hash。

| 原件 | 本人本轮实际范围 | 用途 |
|---|---|---|
| three-pin-native-link.md | 1–180 全文 | NL1–NL3 的分量归一化、原混合源与重复根；NL6 的确定根行 |
| positive-response-transfer.md | 190–280，有限范围 | PR21–PR23，特别是 PR22 的既有 signed-direction PSD 归属；其余相邻热核段仅上下文 |
| original-repeated-slice-response.md | 1–210、211–407 全文 | 原 Gaussian 量、旧单 bubble 下界、SL21–SL26 的 CV 转换；SL27–SL33 不是 RV 新前提 |
| cubic-variance-cancellation.md | 1–240、241–494 全文 | 完整 CV 论证与 CV22–CV28 的实际输出、常数、完整观察极限及缺口 |
| batch39-equal-pair-variance-payment.md | 120–210，有限范围 | EQ11–EQ12 的单坐标条件方差费用；后续 balanced-pair 段不作为 RV 普遍图假设 |
| power-tightness.md | 1–110，有限范围 | 固定 \(\alpha\) 的全尺度二点上界接口 |
| scalar-limit-reduction.md | 1–56，有限范围 | 未证条件 (F) 及非 Gaussian、高阶共形缺口 |
| batch23-dcp-peer333-critical-bubble-hardy-growth.md | 1–264 全文 | H2 与 H1–H15 的 Hardy、壳层、实半径证明 |
| batch23-dcp-peer333-review-critical-bubble-hardy-growth.md | 1–200、201–374 全文 | 核对完整文件及作者侧参与披露；不把该文件标题当作外部票 |
| batch45-root-primary-intake.json | 1–77 全文 | root 自己的范围、截断修复与旧 PSD 归属 |
| batch45-root-hardy-intake.json | 1–84 全文 | root 的 peer/primary 范围和假设边界 |
| odd-prediction-response.md | 59–71，有限范围 | 已有本 unit 对 Hardy 输入的信用记录 |
| bounded-axial-amplitude-branch.md | 32–62、215–249、334–348，有限范围 | 既有 H2 信用、conditional BH 与原无条件 bubble 输入的区分 |

Hardy 两件采用 source 中固定 commit 4b5dadc67212cada52bdc585c08c866f338aa2de 对应的完整缓存；本轮逐字节身份复核，不声称本人重新执行了 GitHub raw 抓取。其作者与先前审阅者都披露候选阶段参与，故后者在本任务计 **零新增非作者票**。H3、H21、其额外 infrared 或其他 peer 谱修复链不是 RV45 的新增前提。读到完整 peer 稿不自动扩大采用范围。

本人在 GL44 已直接阅读 DSS 官方模型定义、Theorem 1.1、Corollary 1.3 及所需 remarks；本轮准确复用该个人读取，并新打开 [Ding–Song–Sun v3](https://arxiv.org/html/2107.09243v3) 的 Corollary 1.3 证明，必要正文为渲染行 263–286，包含 (3.2)。新返回范围为 197–335；没有把周围显示提升为完整归纳证明审查。

本人也新打开 [Duminil-Copin–Panis v2](https://arxiv.org/html/2404.05700v2)，实际采用并阅读模型/free-state 41–50、MMS 63–65、sharp length 85–95、Theorem 1.3 与所示推导 111–141。首次合并 open 中该页只返回 header，未显示正文；随后单独 open 才完整显示 0–158，并补齐上述范围。没有声称读完 696 行论文、Theorem 1.2 全部 reflected-current 证明或旧 positive-quadratic 修复链。采用的是明确限定模型上的数值 Theorem 1.3 与 MMS；不单独采用 off-axis footnote 的正测度简写。

既有 RP 主稿 266 LF 的本人完整阅读在同 hash 下复用，用于核定原根律、平均平方及 RP5 边界；AGENTS.md 的本人先前完整 31 LF 阅读同 hash 复用。GL44 五件身份均重核相同，仅保存其已有审查和范围，GL44 不充当本稿一般带圈图结论的证明。其他人的个人读取、失败修复或作者核算没有转记到本审阅者名下。

## 3. RV1–RV6：full source、两个 current 与固定混合权重

先按原完整 union 根分量 \(C\) 分解 sourced current 与 vacuum current 的乘积。所有跨越 \(C\) 边界的 current 为零，外部两条都是 vacuum，所以
\[
 \sum_C W_{xk}(C)Z_{\Lambda\setminus C}(0)^2
   =G_{xk}Z_\Lambda(0)^2 .
\]
这一归一化与本人新读 [NL1–NL3](three-pin-native-link.md) 一致。\(x=k\) 时取消的是 parity source，物理标记 \(k\) 保留，且单点权重 \(W_{kk}(\{k\})=1\)。非负全源求和后除以 \(F_k>0\)，恰给 RV4 的概率律和 RV6 的权重 \(w_xG_{xk}/F_k\)，总和为一。

在任意有限实场上，旧 partition quotient 身份给
\[
 \operatorname{Cov}_h(X,\sigma_k)
   =\sum_C M_{X,k}(C)
      \left[\frac{Z_{\Lambda\setminus C}(h)}{Z_\Lambda(h)}\right]^2
   =F_k E_{Q_{X,k}}R_C(h)^2 .
\]
两个 partition 比值及平方都正确；没有额外 spin-count 因子。这里的 \(Q_{X,k}\) 固定在零场，不随 \(h\) 重选端点。源端点 \(x\) 遍历整个原图，不因观察限制为 \(I\) 而截断。零 \(G_{xk}\) 通道直接省略，不对其作条件化。对 \(F_k=0\) 不定义归一化 \(Q\)。当 \(F_k>0\) 时 Cauchy–Schwarz 保证 \(V>0\)。

RV2 中 \(k,i,j\) 是有序发生位置，全部碰撞保留。权重 \(\sqrt{q_i}\) 只来自给定观测；这些有限恒等式和后面的初始矩阵底座不需要 \(qF\le w\) 或 \(\rho\le1\)。

## 4. RV7–RV11：根方差、signed Hessian 与总平方

DSS 的非负扰动取 \(M e_k\)，中心 \(h\) 始终固定。有限耦合、有限场保证所有自旋配置有正概率，故 \(M\to\infty\) 的两边分别收敛到钉住 \(\sigma_k=\pm1\) 的条件均值。零场 spin flip 给这两值为 \(\pm G_{xk}\)，包括 \(x=k\)。因此条件均值差在 \(0\) 与 \(2G_{xk}\) 之间。

设 \(p=P_h(\sigma_k=1)\)。直接分两种根自旋值计算协方差，系数是 \(2p(1-p)\)；与上述 \(2G_{xk}\) 相乘得到 \(4p(1-p)G_{xk}\)。这正是 RV8 的根方差因子。非负 \(w_x\) 求和给 full \(X\) 版本。零 \(G\) 或零 \(F\) 的协方差在所有有限实场上恒为零，有限解析性随后给相应导数为零；不需要除以这些零量。

在任意有限 \(I\) 上，令 \(h_i=\sqrt{q_i}z_i\)。从 log partition 的零场 Hessian直接得到
\[
 R_C(h)^2=1-z^\top\mathsf B_Cz+O(\|z\|^4).
\]
零场 spin flip 消去所有奇次；\(m_k(h)=z^\top v_k+O(\|z\|^3)\)，故根方差展开为 \(1-(z^\top v_k)^2+O(\|z\|^4)\)。RV5 与 RV8 在原点相等、附近有确定次序，于每个有符号方向比较二次系数即得
\[
 U_k=E_Q\mathsf B_C\succeq v_kv_k^\top,\qquad
 -\kappa_4(X,\sigma_k,s_i,s_j)=2F_k U_k(i,j).
\]
因子二来自平方 quotient 的二阶导数，碰撞不改变它。这里受控的是平均矩阵，不是每个 \(\mathsf B_C\)。

旧 [PR22](positive-response-transfer.md) 已有固定非负前两腿后的剩余 signed-direction PSD。若 \(k\in I,q_k>0\)，NL 的重复根公式给 \(U_k(k,k)=q_k\) 及 \(U_k(k,i)=\sqrt{q_k}\,v_k(i)\)，Schur complement 也推出同一个底座。DSS 方差证明覆盖 \(q_k=0\) 或 \(k\notin I\)，不借助正根率。主稿没有把旧 PSD 身份冒领为新定理。

写 \(U_k=v_kv_k^\top+P_k\)、\(P_k\succeq0\)，则
\[
 \|U_k\|_{\rm HS}^2
 =\|v_k\|^4+2v_k^\top P_kv_k+\|P_k\|_{\rm HS}^2
 \ge\left(\sum_{i\in I}q_iG_{ki}^2\right)^2 .
\]
再乘根腿的 \(q_k\)、\(4F_k^2\) 并求所有 \(k\in I\)，精确得到 RV11。没有使用一般矩阵的平方单调性，没有换成 \(E_Q\|\mathsf B_C\|^2\)，也没有来自三个根位置的额外倍数。零率、零 \(F_k\)、空观察集均有正文规定的未归一化零解释。

## 5. RV12–RV16：原 Gaussian bubble 平方与限序

新读 [SL](original-repeated-slice-response.md) 确认旧 \(F_k\ge\lambda w_k\)、\(F_k\le\lambda\)、\(V\le\lambda W\) 的原态范围，以及 \(W_5/W\ge5^{-3/2}\) 的所有正实半径范围。下界由 even-covariance cosh 恒等式得到；上界沿用正 covariance 谱测度与正 Gaussian Fourier 系数。Poisson 公式允许中间半径 \(R/\sqrt5<1\)。\(W\le(1+\sqrt{2\pi})^3R^3\) 用的是原 \(R\ge1\)。

现在将同一 cosh 恒等式应用到非负偶函数 \(G(z)^2\)：
\[
 \sum_i w_iG(i-k)^2
   =w_k\sum_z w_zG(z)^2\cosh(k\cdot z/R^2)
   \ge w_k\mathcal B_R .
\]
绝对收敛由 Gaussian 和 \(G\le1\) 保证，故配对 \(z,-z\) 合法。代入 RV11 的每个根项后，三个 Gaussian 来源分别给
\[
 4\,\frac{w_k}{\lambda}\,
       (\lambda^2w_k^2)\,
       \left(\frac{w_k\mathcal B_R}{\lambda}\right)^2
 =\frac4\lambda w_k^5\mathcal B_R^2 .
\]
因此 \(\mathcal T_0\ge4W_5\mathcal B_R^2/\lambda\)，除以原 \(6V\) 即给 RV15 全部常数。与 SL4/SL15 在相同归一化下比较，显示下界增大恰为 \(\mathcal B_R\ge1\)。这不是把一个单根平方重复计算。

对有限 \(I\)，仅用 \(F_k\ge\lambda w_k\) 就给 RV16；受限内和不能替换成完整 \(\mathcal B_R\)。正文已经明确这一点。\(G(0)=1\)、原 \(w_0=1\)、非负相关给 \(V>0,\lambda\ge1,\mathcal B_R\ge1\)；完整 \(J>0\) 因而使后续所有除法有定义。

限序也成立。固定 \(R\)、原无限态决定的 \(\lambda,q\) 和有限 \(I\)，先令真正的有限 free spin boxes 增大。Gaussian 源尾在每个配置上由相同可和尾控制；固定自旋矩和源 cumulant 因而收敛。对 \(F_k>0\)，由 cumulant 身份定义极限平均矩阵，有限维 PSD 锥闭性传递秩一底座，无需构造无限非局部分量律。随后在该同一原态中令 \(I\) 穷尽：RV11 左边是非负三重和，右边也是增加的非负外和与内和平方。

固定 \(R\) 的完整和有限，例如
\[
 |\kappa_4(X,s_k,s_i,s_j)|
 \le4W\sqrt{q_kq_iq_j},\qquad
 \sum_iq_i=W/\lambda<\infty .
\]
Gaussian 平移比较只在原态恢复后使用。该论证既不交换尺度极限与 current 极限，也不在有限盒重新定义 \(\lambda\)、\(q\)、完整源或最终 \(V\)。

## 6. RV17–RV24：CV 常数、Hardy 输入和新的充分窗

本人新读 [CV](cubic-variance-cancellation.md) 全文，核定原 cubic 采用实际 \(C_t=\mathrm{Id}+tA\) 正规序，系数 \(d=-\kappa_4(X,s,s,s)\) 非负，完整 \(H_t\) 是 CV27 的 \(L^2\) 极限。原观测律仍是 \(Y_i=\sqrt{tq_i}\sigma_i+Z_i\)。CV 用非负对称零一 mask 的方差界支付观察尾，随后分别取 posterior 条件期望和线性投影的 \(L^2\) 极限；它不假设 nonlinear advantage 本身随观察单调。

原 \(q=w/\lambda\) 在每个 free box 仍满足 \(q_iF_{H,i}\le w_i\)。Schur 正权向量 \(\sqrt w\) 与 \(G_H\le G\)、\(G*w\le\lambda\) 给 \(\|\sqrt{D_q}G_H\sqrt{D_q}\|_{\rm op}\le1\)。因此 CV 的原全实 Gaussian 标定与 RV 完全一致。RV18 接受的上界仍归属先前 FD 经 CV 采用的结果；本轮没有虚称新全文审查 FD/SR/RC/CM 的所有祖先文件。

对于 \(0<t<1\)，CV22–CV27 给
\[
 c(t)J\le N_t/(t^3V)\le J+2t,\quad
 E|M_t-\widetilde X_t|^2/(t^3V)
 \le2t+[1-c(t)]J .
\]
\(B_{\rm cub}=1+3t+3t^2+3t^3\) 与 \((1-t)^2\) 的差为 \(5t+2t^2+3t^3\)，故 \(0\le1-c(t)\le5t\) 的常数正确。估计量符号是 \(L_t-\alpha_t t^{3/2}H_t\)；与 CV21 的负相关匹配。

由新 floor，
\[
 \frac2J\le\frac{3\lambda V}{W_5\mathcal B_R^2}
 \le3\,5^{3/2}\frac{\lambda^2}{\mathcal B_R^2}.
\]
\(\mathcal B_R\le\lambda\) 和 \(\lambda^2\le W\mathcal B_R\) 分别给
\(1\le A_R\le W/\mathcal B_R\)，而 \(\mathcal B_R\ge1\) 给 \(A_R\le\lambda^2\)。代入原 CV 两式并除以同一正 \(J\)，得到 RV20 的 \(3\,5^{3/2}\) 与独立 \(5t\) 费用。\(t_mA_{R_m}\to0\) 自动给 \(t_m\to0\)，所以 RV21 两个极限均成立，即使 \(J(R_m)\to0\)。

对数输入精确限定为 peer [Hardy H2 的固定原件](https://github.com/TheorySwampland/ising-model/blob/4b5dadc67212cada52bdc585c08c866f338aa2de/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/critical-bubble-hardy-growth.md)。我重新手核 H1–H15 所用机制。DCP Theorem 1.3 在固定 \(\beta_c>0,L(\beta_c)=\infty\) 给主稿显示的未平方下界。MMS 的上方向用于 \(\ell^\infty\) 壳以控制 \(\chi_{4n}\)，下方向用于 \(\ell^1\) 壳以控制 bubble；这两个方向没有互换。

令 \(b_j=(j+1)G(je_1)\)、\(K_{nj}=n^{-1}\mathbf1_{\{j\le4n\}}\)。权重 \((j+1)^{-1/2}\) 的行和为 \(O((n+1)^{-1/2})\)，列和由 \(\sum_{n\ge\max(1,\lceil j/4\rceil)}n^{-3/2}\) 控制，包含 \(j=0\)。两次加权 Cauchy–Schwarz 因而给截断无关的 \(\ell^2\) 算子常数。先求和 \(c/n\le b_n(Kb)_n\)，再作 Cauchy–Schwarz，得到 \(\sum_{j\le4N}b_j^2\ge c\log N-C\)。

三维 \(\ell^1\) 壳有 \(4j^2+2\ge(j+1)^2\) 个点，均位于 \(\Lambda_{4N}\) 内；再保留原点与 \(N=\lfloor R/4\rfloor\)，便覆盖所有实 \(R\ge1\)。本步骤不需要 annular H3 的 infrared 费用，更没有把 DCP Remark 1.9 的 bubble 平方结论误写为 H2。H2 归属旧 peer，其已在本 unit OP/DS 被信用采用的事实也由本轮有限范围读取核定。

在同一个半径 \(R\) 的 cube 上，原 RV Gaussian 权重至少 \(e^{-3/2}\)，故
\(\mathcal B_R\ge c'_H\log(2+R)\)。结合 \(A_R\le W/\mathcal B_R\) 和 \(W\le C_1R^3\)，得到 RV23–RV24。对最终正强度而言，\(t_RR^3/\log(2+R)\to0\) 使其趋零并最终进入 \(0<t_R<1\)。显示的例子 \(R^{-3}\sqrt{\log(2+R)}\) 满足新条件而不满足 SL25 的旧尺度充分条件；它不证明所有旧数据依赖的充分条件失败。没有需要补入的纯幂、正幅度、superlog bubble 或比较协方差假设。

## 7. RV25–RV28：固定中心积分与指定 mark 的精确 partition 费用

对删根图 \(H\)，固定任意实向量 \(g\)，沿 \(s\eta\)、\(\eta\ge0\) 积分。RV7 可在每个 \(s\ge0\) 逐坐标应用；再乘非负 \(\eta_i\) 求和，得
\[
 \frac{d}{ds}\{f(g+s\eta)+f(g-s\eta)-2f(g)\}
 \le 2\eta\cdot m(s\eta).
\]
从 \(0\) 到 \(1\) 积分，右边恰是 \(2[f(\eta)-f(0)]\)。这证明 RV25，且整个过程中 \(g\) 未移动。它不声称沿 mixed-sign ray 的单调性。

令 \(H=\Lambda\setminus\{k\}\)、\(\eta_i=J_{ki}\)、\(h=(b,g)\)。按根自旋分两值，归一化 partition 的 \(1/2\) 给
\[
 Z_\Lambda(b,g)=\tfrac12(e^bP_++e^{-b}P_-),\quad
 Z_\Lambda(0)=Z_H(\eta),\quad
 p_0=[Z_H(0)/Z_\Lambda(0)]^2 .
\]
第二式由删根图 spin flip；第三式由保留根标记的 singleton current 权重一。直接算 \(4p(1-p)\)，分母中的 \(1/2\) 正好给
\[
 \operatorname{Var}_h\sigma_k=P_+P_-/Z_\Lambda(h)^2,\qquad
 p_0R_{\{k\}}(h)^2=P_0^2/Z_\Lambda(h)^2 .
\]
所以 RV27 的相减身份准确。log partition 凸性使括号非负；RV25 给其比值 \(P_0^2/(P_+P_-)\ge p_0\)，即主稿上界所需方向。没有额外二倍或平方。

在 \(Q_{x,k}\)、\(x\ne k,G_{xk}>0\) 通道上，完整根分量包含两个物理端点，因此 \(\phi_k=1\)。用 RV8 支付整个该通道，再按原固定 \(w_xG_{xk}/F_k\) 混合，\(x=k\) 的贡献系数是 \(w_k/F_k\)，恰得
\[
 E_{Q_{X,k}}[R_C(h)^2\phi_k(C)]
 \le \left(1-\frac{w_k}{F_k}p_0\right)\operatorname{Var}_h\sigma_k .
\]
在零场左边是 \(p_k\)，故该系数正是原事件概率而不是事后重定义的稀有性。\(F_k\ge w_k\)、\(p_0\le1\) 也核定其概率范围。

对完整 current 的正权支撑，\(C\ne\{k\}\) 等价于从 \(k\) 首先走一条正耦合边而命中某个正耦合邻居。任意圈与正偶边均保留，这不是 odd support 标记。\(w_k=0\) 时 \(p_k=1\)；孤立根且 \(F_k>0\) 时 \(F_k=w_k,p_0=1,p_k=0\)，两边准确为零。零相关端点省略，不对零概率事件条件化。

## 8. RV29–RV31：同一实际观测下的方差与初始 marked 矩阵

对给定原 \(Y_I(t)\)，后验场确为 \(h_i=tq_i\sigma_i+\sqrt{tq_i}Z_i\)。若根坐标存在，条件方差塔给
\[
 E\operatorname{Var}(\sigma_k\mid Y_I)
 \le E\operatorname{Var}(\sigma_k\mid Y_k)=b(tq_k).
\]
这是实际联合律下旧 EQ11 的不等式；使用较少观测只是支付上界，目标仍是完整给定 \(Y_I\)。公平单 spin 的场密度为 \(e^{-u/2}\cosh(h)\varphi_u(h)\)，故一项 sech 因子在平均后保留，得到 EQ12 的
\[
 b(u)=e^{-u/2}E\operatorname{sech}(\sqrt u Z)\le e^{-u/2}.
\]
在 \(u=0\) 直接用 \(b(0)=1\)；根不在 \(I\) 就用一，不添加观测。RV28 在每个有限实场成立，非负内积分又由 \(p_k\operatorname{Var}\le1\) 控制，因此在实际共享记录下平均合法，RV30 对所有有限 \(t\ge0\) 成立，不要求额外 likelihood 高阶矩。

最后固定零场 \(Q\) 与固定 mark，展开 RV28 两边。常数项都为 \(p_k\)，二次项分别是
\(-z^\top E_Q[\phi_k\mathsf B_C]z\) 和 \(-p_k(z^\top v_k)^2\)；取任意有符号方向，得 RV31。求导没有改变 \(Q\)、\(p_k\)、source 或 \(q\)，也没有漏掉 field-dependent mark 的导数，因为该 mark 本来只取决于原 \(C\)。

\(q_k=0\) 或 \(k\notin I\) 时相同展开仍成立；没有除以 \(q_k\)。\(p_k=0\) 时 indicator 在 \(Q\) 下几乎处处为零，marked 矩阵正好为零，不需除以 \(p_k\)。本结论对平均的指定 mark 矩阵成立，不能推广为单个 \(\mathsf B_C\) 的 PSD，也没有给一般 \(\phi(C)\) 或双根移动 Hessian 的结论。

## 9. 来源绑定、实际失败与保全记录

10:06:52.895948+00:00 的本人只读检查逐字段验证 source 的 **17** 个 path 身份、freeze 的 **27** 个身份，共 **44** 处、**21** 个路径；freeze 的 17 项 source 投影逐项一致。git_blob_sha1 与 git_blob 都按实际同一 Git blob 算法核对，没有重写原 JSON。随后将本人全文读取的两个 root intake 也纳入递归核验：各 3 项，总共 **50** 处绑定，仍为同一 **21** 个被绑定路径。加上 freeze 自身及 guide/RP/OP/DS 的补充身份，共保存 **26** 个实际文件身份。计数是来源元数据，不是数学检验次数。

root 的全部 77/84 行记录已经由本人读完，但其 primary 抓取、旧截断修复和 peer 新 fetch 仍只属于 root。source 的旧两份 380 LF 版本与最终 396 LF 版本区分准确；root 旧阅读横跨两份 380 LF 版本，freeze 没有杜撰某一旧精确版本的完整读取。最终 396 LF 全文已由本审阅者亲读，不依赖那段不确定旧阅读。

本审阅者本轮有一次真实只读 metadata 失败：辅助 guide 身份路径误写成 scratch 根下 AGENTS.md，Python 报 FileNotFoundError，命令退出 1；当时未写任何文件。随后 rg --files -g AGENTS.md 找到实际 ising-model/AGENTS.md，按实际路径重做并成功核定旧 31 LF 身份。前一初步 source 核验只核 bytes/LF/CR/SHA；后续明确加入 git_blob_sha1 并完成所有字段。这些过程不是数学程序失败，也未被抹除。

另一有限显示事件是上述首次 DCP open 仅 header；单独补开正文后才计入阅读。除这两项外，本 RV 审查没有工具失败、截断显示或稿件修复。作者侧的 broad-rg 截断、DC3 误归原 Ising 后撤回、EQ 标签纠正、缺失猜测路径、source builder 写前失败和 root DSS 合并显示截断，仍以各原 source/intake 的原说明保留；它们没有改记成审阅者行为。被排除的 peer regression note/ledger 只核身份，没有在本轮全文阅读或作为 RV 证明前提。

本轮唯一新写文件是本审稿及其来源 JSON。没有数学程序、模拟、枚举、符号或数值 checker，也没有运行旧 tests。Python 仅以 uv run python 用于文本、JSON、字节、行数、hash 与路径元数据。未读取 AGENTS2.md 内容，未改冻结三件、GL44 五件、canonical、其他 unit 或远端。没有执行全仓树扫描，因而不把这次数学审查说成新的完整远端并发审计；旧后台完全停止与旧未发布工作恢复仍为 UNKNOWN。

## 10. 最终采用边界

接受的新增组合是原 \(\mathcal T_0\) 的 \(4W_5\mathcal B_R^2/\lambda\) 下界、据此更好的实际 CV 相对费用和全实尺度对数充分窗，以及指定非孤立根 mark 在一般有限图上的 RV28–RV31。旧 PSD、重复根行、单坐标方差公式和 Hardy H2 均保留原归属；没有由标题或 unit 身份赋予任何证明权威。

RV20 的费用仍依赖 \(A_R=\lambda_R^2/\mathcal B_R^2\)，未证明其尺度一致有界。CV28 的固定正强度相对上界、RP5 的完整共同 likelihood/移动 Hessian、足够高阶或指数矩仍未闭合。一个受控 mark 与初始 PSD 下界也不能把原 Gram 的平均内平方换成平均外平方。

固定 \(\alpha=2\Delta\in(1,2)\) 的全尺度二点上界、全部实 mesh 的非零固定幂 law 极限、正的宏观四阶缺陷幅度与完整高阶共形协变仍缺失。RV15 的每个有限尺度正下界与 RV21 的响应比值收敛没有解决这些要求。**原三维临界 Ising 非 Gaussian 共形完整标度极限问题仍为 OPEN。**

