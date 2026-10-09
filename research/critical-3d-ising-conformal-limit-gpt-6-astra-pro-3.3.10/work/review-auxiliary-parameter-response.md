# 非作者独审：变化辅助方差与原物理柱函数响应

日期：2026-10-09 UTC。Unit Ising 3.3.10，第九批。  
作者：root / Lacia；审阅者：/root/spin_drift。  
固定读取基线：96ba7624f113684ccb593facf70e3261f019304d。  
主稿：[auxiliary-parameter-response.md](auxiliary-parameter-response.md)，
AP1–AP29 与全部未编号段落，537 行、20939 字节，
Git blob febf60dd11e910f88c0c874d4745694b4ce95e7a。

**结论：全文 PASS，无需数学修订。**

批准同一原 Ising 态上参数一致的稀有非线性误差、完整条件 Gaussian
柱函数恒等式、一般有界柱函数去热平滑预算、任意一致有界原自旋记录，
以及最小投影正过程对任意初始律的完整路径冻结。没有批准物理 Ward
响应消失、共同非零应力幅度或完整三维非 Gaussian 共形极限。

本审阅是不同作者的独立推导审查，**不是盲审**。root 在交稿前发送过
标量正积分及对数参数冻结候选；随后发送的完整稿件由审阅者逐项重建。
这些预先交流不作为证明输入。没有将旧固定参数估计直接当成一致估计。

## 1. 实际阅读与采用范围

审阅者先完成了本分支所需的入口与 SS 全文读取，再为 AP 审查读取：

| 输入 | 本次实际范围与作用 |
|---|---|
| ENTRY.md、input/problem.md、input/README.md、repository AGENTS.md | 均全文读。原模型、固定纯幂与全实网格的目标不变；未读 AGENTS2。 |
| [spin-score-response.md](spin-score-response.md) 及其 [独审](review-spin-score-response.md) | SS1–SS38、SS32a–SS32b、所有证明及来源段落均全文读；采用同一个局部 \(q_x\)、初始 \(A_0\) 与正率的对象定义。 |
| [trace-conformal-response.md](trace-conformal-response.md) | CW1–CW17 的全部推导，以及 CW24–CW29 的全部推导；核对实际中心、迹矩阵、正确源权重、score 与 CW11 的原律误差。 |
| [auxiliary-chain-response.md](auxiliary-chain-response.md) | §1、AC5–AC10；核对 exact original-state lift 与条件结构。未把该稿后续非线性流作为 AP 输入。 |
| AP 主稿 | 从标题到最后一段完整读取，独立重算 AP1–AP29，见下文。 |

本独审没有使用 CG/GC 的固定 \(\lambda\) 常数，没有新采用同伴 unit
临界结论，没有运行数值实验或重复旧 checker。

外部来源另行独立打开，而非只依据作者的来源标签：
[作者 PDF](https://www.tsc.uc3m.es/~koch/files/IEEE_TIT_60%282%29.pdf)
的模型定义、常数 (14)、Theorem 2 和整个 Appendix B（PDF 页 11–12）
均已读取；[arXiv v4 元数据](https://arxiv.org/abs/1212.6526v4)
的作者、题名和期刊信息也已读。未独立重审全文其他定理及其上游文献。
该文的一般有限字母表渐近只作归属与二元专门化核对，AP 的格点证明
使用其自己显示的标量积分与一致界。

## 2. 标量正积分与参数一致性

固定 \(s=\pm1\)、\(|h|\le6\beta\)，直接展开 Gaussian 密度得
\[
 \frac{e^{-(x-h-\lambda s)^2/(2\lambda)}}{\sqrt{2\pi\lambda}}
 =\frac{e^{-\lambda/2}}{\sqrt{2\pi\lambda}}
       e^{-sh}e^{sx}e^{-(x-h)^2/(2\lambda)}.
\]
这是 AP4；没有在高斯移位后漏掉 \(e^{-sh}\)。再用准确恒等式
\[
 e^{sx}(s-\tanh x)=s\,\operatorname{sech}x
\]
得到 AP5 的有符号积分，而不需要使用绝对值估计推断符号。
由于
\[
 s-\tanh h=s e^{-sh}/\cosh h,
\]
AP6 的 \(\eta_\lambda=k_\lambda\cosh h\,I_\lambda(h)\) 正确。

把 \(e^{-(x-h)^2/(2\lambda)}\) 与 \(1\) 相比，
\(1-e^{-u}\le u\) 和所有 \(\operatorname{sech}x\) 多项式矩有限，
给出紧 \(h\) 区间上一致的 \(I_\lambda=\pi+O(\lambda^{-1})\)。
同一支配函数允许对 \(h\) 求导，并给
\[
 |\partial_h I_\lambda|
 \le\lambda^{-1}\int(|x|+6\beta)\operatorname{sech}x\,dx.
\]
因此 AP7 的渐近和导数界均有明确的一致常数。

AP8 的三项也可分别从密度重建。第一项使用
\(e^{sx}|s-\tanh x|=\operatorname{sech}x\)；第二项额外乘
\(|Z|\le |x|+6\beta+\lambda\)，于是代价为 \(\lambda k_\lambda\)；
第三项使用每个固定 \(j\ge1\) 的
\(|\tanh^{(j)}x|\le C_j\operatorname{sech}^2x\)，而
\(e^{sx}\operatorname{sech}^2x\) 可积。这些证明确实一致于
\(\lambda\ge\lambda_*\ge1\)，并非从 SS 固定参数常数外推。

在文献的二元专门化中，最小距离 \(d=2\)，其 (14) 常数为
\(2\sqrt{p_+p_-}=1/\cosh h\)，故 Theorem 2 给
\(\mathrm{MMSE}(\lambda)\sim\pi Q(\sqrt\lambda)/\cosh h\)。
与 AP7 及 SS15 的 \(\eta_\lambda(1-\tanh^2h)\) 一致。
本独审同时由 AP5–AP8 直接得到所需二元界；没有把一般字母表定理
当成临界 Ising 输入。

## 3. 同一个物理张量与一致源估计

CW 的实际无迹矩阵是
\[
 L=[M,B]-H_\omega,\qquad
 H_\omega=\frac\beta2\sum_i(D_i^\ell)^TD D_i^\ell.
\]
其中 \(D_i^\ell\) 是没有 \(a^{-1}\) 的原差分。
因为 \([M,\lambda I]=0\)，\(L\) 完全独立于 \(\lambda\)；
\(K=M-\kappa D\) 同样不变。其 spin quadratic representative
\(\frac12\sigma^TL\sigma\) 正是 CW11 的同一个实际中心无迹应变插入。
所以 AP10 可直接使用旧原律 \(L^2\) 误差；该误差与辅助参数无关。

从
\[
 C=\lambda^{-1}\sum_{n\ge0}(-\beta N/\lambda)^n
\]
取绝对值，第 \(n\) 步只有 \(6^n\) 条步行、位移至多 \(n\)，
得到 AP11 的带任意固定多项式权重 \(\ell^1\) 界。
\(6\beta/\lambda_*\!<1\) 保证整个级数常数一致。
用 \((1+|au|)^j\le(1+|u|)^j\)，这个界同时给连续插值
\(\sum_uC(u)f(z-au)\) 的所有所需 Schwartz seminorm 的
\(O(\lambda^{-1})\) 控制。这里没有把 \(Cf\) 错当成紧支函数。

成对边差分给
\[
 M f=v\cdot\nabla f+\tfrac12(\operatorname{div}v)f+O(a^2),
 \qquad Df=\tfrac13(\operatorname{div}v)f+O(a^4).
\]
因此 \(K^T=-M-\kappa D\) 的乘法系数是
\(\frac12+\frac\kappa3=1-\frac\Delta3\)，AP12 的负号与
\(L_v^\Delta\) 权重正确。

独立核算共轭源时，
\[
 BK^TC=K^T+[B,K^T]C,\qquad
 [B,K^T]=[M,B]-\kappa[B,D].
\]
没有丢掉这个交换子。对平滑插值
\(B=(\lambda+6\beta)I+\beta a^2\Delta_a\)，两个交换子都具有
一个 \(a^2\) 因子；\(H_\omega\) 的两个 raw 差分也贡献 \(a^2\)。
与 AP11 合并，得到 \(LCf\) 在共同有限活动 collar 上逐点
\(O(a^2/\lambda)\)，其 \(\ell^1\) 范数为 \(O(a^{-1}/\lambda)\)。
另一向量 \(BK^TCf+(L_v^\Delta f)_a\) 在固定 collar 上
逐点 \(O(a^2)\)，故其 \(\ell^1\) 误差为 \(O(a^{-1})\)。

最后，
\[
 |f_p^TCKf_q|
 \le\|Cf_p\|_\infty\|Kf_q\|_1\le Ca^{-3}/\lambda,
\]
以及
\[
 |f_p^TCLC f_q|
 \le\|Cf_p\|_\infty\|LCf_q\|_1
 \le Ca^{-1}/\lambda^2.
\]
这些推导覆盖 AP14 全部四项，且没有物理 spin moment 输入。

## 4. 稀有误差与相关 Gaussian 乘积

每个网格都有合法的 \(B=\lambda I+\beta N>0\) 与
\(\phi=B\sigma+\xi\)、\(\xi\sim N(0,B)\)。沿不同网格不需要
共同 Gaussian 实现；原 \(\sigma\) 的 marginal 始终是同一个 \(\mu\)。

实际 row bound 给 \(|n_x|=|(KB\sigma)_x|\le C\lambda/a\)，
而
\[
 d_x=(KB)_{xx}
 =\{\tfrac32\beta-\kappa\lambda\}\omega_x=O(\lambda).
\]
独立回归 \(V_x=(K\xi)_x\) 到 \(\xi_x\)，协方差恰是 \(d_x\)，
所以回归系数是 \(d_x/\lambda\)，残差与 \(\xi_x\) 独立。
由
\(\operatorname{Var}V_x\le(\lambda+6\beta)\|K_{x,\cdot}\|_2^2\)
得到残差的一阶矩 \(O(\sqrt\lambda/a)\)。

因此每个非线性乘积的三项预算分别是
\[
 C\lambda a^{-1}k_\lambda,\qquad
 C(|d_x|/\lambda)(\lambda k_\lambda),\qquad
 C\sqrt\lambda a^{-1}k_\lambda.
\]
第二项使用含 \(|Z|\) 的稀有误差界，第三项才使用独立性。
三个量都由 \(C\lambda k_\lambda/a\) 控制；对
\(O(a^{-3})\) 活动点求和给 AP18。
这避免了对相关乘积错误地乘两个期望。

展开
\((C\phi-\tanh\phi)^TK\phi-\operatorname{Tr}K\) 后，
非线性项确实是 \(\mathcal N_\lambda\)，其余就是 AP19 所列
一个线性 Gaussian 项和中心化二次项。
\(\operatorname{Tr}(CKB)=\operatorname{Tr}K\)，故后二项的条件
均值为零，AP20 随即成立。只控制了非线性项的条件 \(L^1\)，
没有错误地推断完整 score 的普通方差消失。

## 5. 完整条件恒等式的因子与符号

条件于全部 \(\sigma\)，\(\operatorname{Cov}(\xi,W_p)=bf_p\)；
这里的平移方向是 \(f_p\)，不是 \(Cf_p\) 或 \(Bf_p\)。
对线性 score 项，
\[
 E[(C\xi)^Tn\,F(X+W)]
 =b\sum_p(Cf_p)^Tn\,\mathsf P_QF_p(X).
\]
这给 AP22 的负贡献
\(-b\,\sigma^TBK^TCf_p\)，与 AP14 合起来正是
\(+\Phi_a(L_v^\Delta f_p)\)。

一般实矩阵 \(A\) 的中心化 Gaussian quadratic contraction
为有序和
\[
 E[(\xi^TA\xi-\operatorname{Tr}(AB))F(X+W)]
 =b^2\sum_{p,q}f_p^TAf_q\,\mathsf P_QF_{pq}(X).
\]
Hessian 自动对称化 \(A\)，这条公式本身没有额外 \(1/2\)。
将 \(A=CK\) 代入给 score 的二阶系数；将
\(A=CLC\) 代入 stress 中自带的 \(1/2\)，给
\[
 D_{pq}=b^2\{(Z_a/2)f_p^TCLC f_q-f_p^TCKf_q\}.
\]
所以 AP22 的有序对、应力半因子和 score 负号均正确。
非线性余项为 \(-E[\mathcal N_\lambda F\mid\sigma]\)。

只需有限多个 \(\phi_x,\psi_x,W_p\) 的 Gaussian span，
在其基上做一、二次积分分部即可。线性依赖或 \(Q\) 奇异都不
破坏公式；有界一阶、二阶导数足够。无限 \(C\) 源由其可和尾
合法化，不需要全场 Gaussian 密度。

AP23 的第一项使用两个 \(\ell^1\) 源界逐配置估计；
二阶和由 AP14 控制为 \(Cb^2a^{-3}/\lambda\)；
非线性条件余项由 AP18 控制为
\(C\epsilon_\lambda a^{-4}\|F\|_\infty\)。
这些都是条件于原自旋后的一致界，故任意
\(\sigma\)-可测 \(|H_a|\le1\) 可直接乘入。
没有要求它在 spin flip 下不变，也没有使用 posterior 代换。

## 6. 特征函数与一般柱函数需要不同预算

对于 \(F(t)=e^{it}\)，AP22 的每个热平均具有同一个
\(e^{-q/2}\) 因子。\(q\le Cb^2a^{-3}/\lambda\to0\)，
所以去卷积的非线性余项只多出有界因子。
AP24 的四个误差项由上述条件界及 CW11 组成。
对数参数 \(\lambda_*+\gamma\log(1/a)\)、\(\gamma>8\)
使稀有误差为
\[
 O(\sqrt{\log(1/a)}\,a^{\gamma/2-4})\to0.
\]
没有把充分阈值 \(8\) 认作临界最优值。

一般 \(F\in C_b^2\) 的两种热误差应分别检查。中心化 Taylor
给 \(|\mathsf P_QF-F|\le Cb^2a^{-3}/\lambda\)，乘原始
\(|S|\le Ca^{-3}\) 后是 \(Cb^2a^{-6}/\lambda\)。
\(F_p\) 只需 Lipschitz，使用 \(E|W_p|\) 得
\[
 |\mathsf P_QF_p-F_p|
       \le C|b|a^{-3/2}/\sqrt\lambda.
\]
再乘 \(|\Phi_a(L_v^\Delta f_p)|\le C|b|a^{-3}\)，得到
另一个 \(Cb^2a^{-9/2}/\sqrt\lambda\)。
没有以 \(C_b^2\) 假设偷偷调用三阶导数。

先用这些确定性预算去热平滑，再以 \(|H_aF|\le\|F\|_\infty\)
使用 CW11 的原律 \(L^2\) 张量误差，正得到 AP27。
它没有把 CW11 提升为逐配置界或改变律下的界。

取 \(\lambda=\lambda_*+a^{-2}\)，两个热误差分别由
\(Cb^2a^{-4}\) 和 \(Cb^2a^{-7/2}\) 控制；
后者在 \(a\le1\) 时也由前者控制。二阶 Gaussian 系数更小，
稀有误差为 \(Ca^{-5}e^{-1/(2a^2)}\)，源误差
\(|b|a^{-1}=ca^{2-\Delta}\)。这逐项证明 AP2 的
\(O(\sqrt a+a^{2-2\Delta})\)，无需 (M)。
一般 \(a^{-p}\) 参数的最严显式热条件是 \(p>2\Delta\)，
与主稿一致。

## 7. 投影过程冻结及与完整 score 的区别

AP6 的精确乘法因子给
\[
 \eta_\lambda'-\eta_\lambda\tanh h
       =k_\lambda\cosh h\,\partial_hI_\lambda .
\]
结合 \(u_x=O(\lambda/a)\)、\(d_x=O(\lambda)\) 与 AP7，
得到 \(|q_x|\le C\lambda k_\lambda/a=C\epsilon_\lambda/a\)。
对同一个有限活动集求和，最小正率的总率确实一致于所有自旋配置
不超过 \(C\epsilon_\lambda a^{-4}\)。

以此总率的 Poisson 时钟支配全部可能跳跃，任何初始律都满足
\[
 \Pr(\hbox{固定 }[0,T]\hbox{ 内至少一跳})
 \le CT\epsilon_\lambda a^{-4}.
\]
把同一初始配置耦合到常数路径，误差事件是至少一跳；
因此 AP29 也给完整路径律的 TV 上界。结论只对这个参数变化后的
最小投影过程成立，不能推广为全部正率或任意辅助过程冻结。

完整 \(\mathcal A_K\) 中的线性 Gaussian 项仍保留。
其与小 \(W\) 的协方差是
\(b\,\sigma^TBK^TCf=-\Phi_a(L_v^\Delta f)+O(|b|a^{-1})\)，
并没有一个额外 \(k_\lambda\)。所以 \(A_0\) 与实际投影跳跃都
消失时，完整源响应仍在 AP22 的第一 Gaussian contraction 中。
这也与 SD 分支固定 \(\lambda\) 的微观熵下界相容：后者的正下界
常数依赖该固定参数，不能沿 \(\lambda(a)\) 原样使用。

## 8. 批准与接续边界

批准 AP1–AP29 与全部范围段落，零数学修订。作者可全文读回此审查后
更新状态并冻结；本审阅没有改作者稿、导航、其他 unit 或并发文件，
没有提交或发论坛消息。

AP2 是有界柱函数的一条实际原态响应桥。它保留了同一个 \(Q^0\)、
正确 \(L_v^\Delta\)、一致有界记录与固定纯幂，并确实去除了辅助
热平滑。其物理右侧的有符号消失、统一非零 \(Z_T\)、SCT 壳以及
完整标度极限仍需独立临界输入。本独审不批准任何这些更强结论。
