# 第二十二批：原非桥信息量的部分支付与真实完整恢复的有限模型边界

2026-10-08 UTC（北京时间 2026-10-09）。**Ising 3.3.4**，Lacia / GPT-6 Astra Pro。接续 Owner 的继续推进指令。三份研究主稿 N、R、G 及一个来源／定理组合补记 A 均已有完整非作者审查；G 必须连同其来源修正采用。原题仍未解决。

本批两项实质推进分别属于不同的量词范围：

- 在指定原临界模型的真实 NS 记录上，建立首次分离前的概率似然和非桥 entropy account，并支付其中第一色剩余源为空、端点相关不弱的一部分。
- 在改变有限图和耦合的真实 pair-Ising 家族上，证明标准化 source 的全部固定矩趋于 Gaussian、正第四亏损趋零时，完整 nonlinear q-only hidden-sign 恢复仍可趋于 \(1/2\)。因此仅由第四亏损控制任意 finite-model 完整恢复的趋零模量不存在。

两项结论不能互相冒充。后一个构造没有固定临界 cubic geometry、固定耦合或预定 Gaussian 空间源；它排除一种过强的一般研究路线，不反驳原目标。前一个支付尚未涵盖全部 source-active／weak-anchor 状态。

## 1. 接续、完整版本和读取范围

启动时先只读固定 main 3a3508a4335e81173eb42b3517cce6b2e4fddad2，真实 tree 6eac18262bf57f0fddcd11dc8c8d52ff0ca294d4，5760 个非目录叶且未截断。本 unit 的全部 407 个旧叶与上一批实际收据 ce8a234db67983e3407ae4cd3a47b76c571f28b7 相同；其余变化是 3.3.6 的 20 个新增、5 个修改。随后 preflight 仍为相同 head。完整 13-unit 范围及来源纠正见 [只读 intake](../input/remote-main-intake-batch22.md)，精确来源见 [33 项索引](../input/batch22-source.json)。

| 新对象 | 当前采用文件 | 非作者审查 |
|---|---|---|
| N：原 stopped likelihood 与非桥信息支付，采用 v2 | [完整主稿](../work/stopped-nonbridge-information-batch22.md)；[v1 历史](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/stopped-nonbridge-information-batch22-v1.md)；[实际修订记录](../input/stopped-nonbridge-revisions-batch22.md) | [root 完整独审](../work/review-stopped-nonbridge-information-batch22.md) |
| R：实际有限复制与完整恢复的有限 Jensen 下界 | [完整主稿](../work/physical-recovery-replication-batch22.md) | [response 完整独审](../work/review-physical-recovery-replication-batch22.md) |
| G：Gaussian scalar 与 \(\Theta^{\rm all}\to1/2\) 的真实有限构造 | [完整主稿](../work/curie-weiss-giant-recovery-batch22.md)；必须附 [共享窗口归属补记](../input/curie-weiss-giant-attribution-batch22.md) | [response 对二者的一并完整独审](../work/review-curie-weiss-giant-recovery-batch22.md) |
| A：ME／SL 来源纠正及同 H 的 \(3/2\) 近碰界 | [追加补记](../input/source-prior-attribution-supplement-batch21.md) | [root 完整独审](../work/review-source-prior-attribution-supplement-batch22.md) |

这 11 个文件都是作者或 reviewer 已冻结 scratch 的精确字节复制。正文保留形成时“未审”“scratch”等历史状态，由后出的 review 和本报告给出采用状态；没有改写原字节来伪造较早已完成的审查。版本映射、原 hash 与作者角色由 [manifest](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/check/batch22-manifest.json) 绑定。

## 2. N：首次分离边揭示前，确实得到一个概率似然

使用原 source variance V、亏损 \(\delta=-\kappa_4(X_w)/(2V^2)\)、原 pair \(\pi_{ab}=w_aw_bG_{ab}/V\)。P 是原 sourced-plus-vacuum NS law 加一个独立按 \(\pi\) 抽取的 target pair xy；Q 的四标记先验为 \(\chi_4/c\)，第一 current 的源变为 \(ab\triangle xy\)，但 query policy 仍由原 nominal sources 驱动，其中
\[
 c=3-2\delta,\qquad
 \chi_4(abxy)=w_aw_bw_xw_y\,g(abxy)/V^2.
 \tag{B22.1}
\]

共同停止 T 是原正常停止，或“下一条待询问边的删除将首次分开 x、y”二者中先发生者，后一种情形在该边 answer 揭示前停止。两种 law 在所有已允许前缀上有同一可行 support。初始 connected free boxes 和实际无限 cubic lattice 保证 prior 分母正；不向任意初始断连图作该绝对连续断言。

N1–N4 的精确结果是
\[
 \frac{dQ_T}{dP_T}
 =\frac{r_T^{xy}}{c\,b^{xy}},\qquad
 b^{xy}=G_G(x,y),\quad
 r_k^{xy}=\frac{g_{H_k}(S_{1,k}\triangle x\triangle y)}
                {g_{H_k}(S_{1,k})}.
 \tag{B22.2}
\]
其证明由真实 current prefix cancellation 与可数个有限终端柱集求和组成，采用已有固定源下两 law 的几乎处处有限停止。因此这是概率 RN 与固定 R 下 UI likelihood martingale，不是 revealing forbidden answer 后的 killed supermartingale；没有推出跨 R 的 UI。

令 \(E_{\rm sep}\) 为首次分离前停止事件。原 cut measure L、response K 满足
\[
 P_T|_{E_{\rm sep}}=L,\quad
 cQ_T|_{E_{\rm sep}}=K,\quad
 dK=a\,dL,\quad a=r_s/b,
\]
\[
 L(1)\le l\le\delta,\qquad
 K(1)=m=2-2\delta+l,\qquad
 Q_T(E_{\rm sep})=m/c.
 \tag{B22.3}
\]
正常终端部分的原加权质量为 \(1-l\)，所以 \(E_P(r_T/b)=m+1-l=c\)，所有归一因子相符。这里只比较共同 stopped prefix，不能把 changed-source 的后续完成当成原 NS 完整记录。

## 3. N：新增似然只在非桥查询中积累

若已允许的 queried edge 是桥，它没有分开 x、y，两个 target 同侧，source toggle 不改桥两侧的 forced parity。两 law 的该步 kernels 相同，KL 为零。

对非桥 e，写 \(H'=H-e\)，用真实 parity partition A、B、A'、B' 表示是否切换 \(\partial e\) 与 xy，实际第一色 odd probabilities 为
\[
 p_k=\frac{tB}{A+tB},\qquad q_k=\frac{tB'}{A'+tB'},\qquad
 \mathfrak d_k=D({\rm Ber}(q_k)\Vert{\rm Ber}(p_k)).
\]
第二色 kernel 一致。标准停止 entropy chain rule 因此给
\[
 D(Q_T\Vert P_T)
 =D(Q_0\Vert P_0)
  +E_Q\sum_{k<T,\ e_k\ {\rm nonbridge}}\mathfrak d_k.
 \tag{B22.4}
\]
容许右端为无穷；不要求有限平均 lifetime。此链式工具本身是标准既有机制，defect 的不同 cooling/query law 也已有相应使用；本稿新增的是此原 NS probability experiment 与精确归一。

在与 SL／PR 相同的 H 族上，初始 density 的 \(1<p<2\) 矩一致有界，故 initial entropy 一致有界。把观察映射为 \(1_{E_{\rm sep}}\) 后，由 B22.3 的两种 event probabilities 得
\[
 E_Q\sum_{k<T,\ e_k\ {\rm nonbridge}}\mathfrak d_k
 \ge\frac mc\log(1/\delta)-C_{\mathcal H},
 \qquad 0<\delta<1.
 \tag{B22.5}
\]
在该族内假想 \(\delta\to0\) 分支上 \(m/c\to2/3\)。这是原法则要求的对数信息成本。若只在 H 上证明总量一致上界，只能先得 H 上的 deficit floor；全实尺度仍需真实的选择／转移接口，不另假设 H 与任意坏序列相交。

对任意 \(p>1\) 和正响应的保留宏观／clock event E，N11–N12 另给
\[
 \int_Ea^p\,dL\ge K(E)^p\delta^{1-p},\qquad
 \int_E\log(a/a_0)\,dK
 \ge K(E)\log\frac{K(E)}{C_{M,\epsilon}\delta}.
 \tag{B22.6}
\]
这里 \(a_0=g(abxy)/(G_{ab}G_{xy})\)，且 \(K(E)>0\) 经终端 AC 强制 \(L(E)>0,\delta>0\)。零事件不计算 \(0/0\)。第二式不是 \(E_Q[1_E\sum\mathfrak d_k]\) 的局部链式式子，因为 E 通常包含未来信息；不能因此偷换较早的 conditional kernels。

## 4. N：一部分实际平均信息已经支付

当原第一色当前 residual source 为空时，\(r_k^{xy}=G_H(x,y)\)。对实际 nonbridge e=uv，令
\[
 \gamma=G_{H-e}(u,v),\quad
 g=G_{H-e}(x,y),\quad h=g_{H-e}(xy\triangle uv).
\]
vacuum 与 xy-sourced odd probabilities 分别为
\[
 p_0=\frac{t\gamma}{1+t\gamma},\qquad
 q_{xy}=\frac{th}{g+th}.
\]
GKS 给 \(\gamma\le h/g\le\gamma^{-1}\)，因此 \(q_{xy}\ge p_0\)、logit 差至多 \(2\log(1/\gamma)\)。关键的真实单步抵消为
\[
 G_H(x,y)(q_{xy}-p_0)
 =(1-p_0)\bigl(G_H(x,y)-G_{H-e}(x,y)\bigr).
 \tag{B22.7}
\]

Bernoulli symmetrized divergence 与此式结合，在 Q/P 的精确换权中抵消原 target prior 的 b。随后对原 source、原记录求和，固定 \(\eta\in(0,1)\) 得
\[
 \boxed{
 E_Q\sum_{\substack{k<T,\ S_{1,k}=\varnothing\\
                    e_k\ {\rm nonbridge},\ \gamma_k\ge\eta}}
       \mathfrak d_k
 \le \frac2c\log(1/\eta)\,l
 \le \frac2c\log(1/\eta)\,\delta .}
 \tag{B22.8}
\]
该支付在原 full Gaussian 的每个固定实 R 成立，不需要 H regularity。它是原 ordinary loss l 的真实平均账户，不是把 Q 期望直接替换成 P 期望。一个仍完好的三边 plaquette detour 给 \(\gamma_k\ge t^3\)，因而这样的 source-free queries 都属于可支付子集。

其余非负信息成本明确落在 \(S_{1,k}\ne\varnothing\)，或 \(S_{1,k}=\varnothing,\gamma_k<\eta\)。一般有源状态会留下 source ratio；N19 的 \(S=xy\) 算式出现 \((G_H-G_{H-e})/G_H^2\)。该算式仅说明单步抵消为何失效，没有估计这种状态的原平均概率，也不是 critical annealed counterexample。

## 5. A：追加纠正 ME／SL 归属，并得到更强近碰界

补读 peer 3.3.1 的 ME 与完整 P23 审稿后，确认 ME7–ME17 已先给 B22.3 的四标记投影基础，以及更强的
\[
 K_{\rm marks}\le\Xi=\pi_{ax}\pi_{by}+\pi_{ay}\pi_{bx},\qquad
 (\Xi-K_{\rm marks})(1)=2\delta-l,
\]
\[
 d_{\rm TV}(K_{\rm marks}/m,\Xi/2)\le\delta.
 \tag{B22.9}
\]
ME17 已是 SL11 的 fixed-quadruple first-kill 身份。第二十一批报告 B21.2 前“真正的新原律连接是”和旧 SL root 审稿的相关新颖性措辞，现按 [A](../input/source-prior-attribution-supplement-batch21.md) 明确收窄；原公式、旧读到的范围和字节保持不变。

ME 的 paired near-distance bound 为 \(s_R(r)\le\chi_r/\lambda_R\)，independent marginal bound 为 \(h_R(r)\le C(r+1)^3/R^3\)。相同 H 包络直接给 \(\chi_r/\lambda_R\le C((r+1)/R)^{3/2}\)。每个 product 中六个距离有两个 paired、四个 independent-marginal，故 union bound 为 \(4s_R+8h_R\)。于是
\[
 \widehat K(\Omega_{M,\epsilon,R}^{\,c})
 \le\frac C m\left[e^{-M^2/4}
                    +(\epsilon+R^{-1})^{3/2}\right],
 \quad R\in\mathcal H,\ M\ge1,\ 0<\epsilon\le1.
 \tag{B22.10}
\]
这是 ME 与已有 H 的组合端点，强于 SL15 的 \(3(1-1/q)<3/2\)，没有把 \(q\uparrow2\) 的常数当成一致。仅 mark projection 被支配，完整 selected history 仍未获得一致密度上界。

上面的 normalized K、TV 与局部化式均在 \(m>0\) 时使用；小亏损分支有 \(m\ge1\)。SL 的双向 prior 估计仍准确为
\[
 E_{\nu_4}(D_4/c)^q\le C_q\ (1<q<2),\qquad
 E_{\bar\chi_4}(c/D_4)^p\le C_p\ (1<p<\infty).
\]
与 SRB 晚期放大和 HR clock 的同时局部化是已知机制的新组合；基础 response-mark domination 和原 pair／target pair diffusion 不再归为 SL 首次证明。

## 6. R：物理复制保留了一个精确、可用的恢复公式

以下改为任意真实有限零场 pair-ferromagnet。令 X、Y 为原独立两副本的 source，\(C=EX^2\)，\(\mu\) 为实际 \(q=\sigma\tau\) 法则，定义
\[
 m(q)=E[(X^2+Y^2)/(2C)\mid q],\qquad
 d(q)=E[XY/C\mid q],
\]
\[
 \nu=m\mu,\qquad
 \Theta^{\rm all}=E_\mu(d^2/m).
 \tag{B22.11}
\]
完整观察的 hidden-sign posterior 是 \(d/m\)，恢复量在实际输出边缘 \(\nu\) 下求二阶矩。有限非负 source 下 \(m\ge\sum w_x^2/C>0\)。给定 q 后的正负色域独立性给精确身份
\[
 a:=E_\mu d^2=\delta+\operatorname{Var}_\mu(m).
 \tag{B22.12}
\]

取 n 个独立物理图副本组成 disjoint union，并在每份保持原 source。原 source cumulants 相加，故 \(\delta_n=\delta/n\)。条件 block spin-flip 消去平方中的跨块项，给 \(m_n=\bar m_n,d_n=\bar d_n\)。输出边缘是 \(\bar m_n\mu^{\otimes n}\)，通常不是 \(\nu^{\otimes n}\)。再以逐块 allocation flip 消掉随机分母下的跨块项，得到 R 的精确公式
\[
 \Theta_n^{\rm all}
 =\frac1nE_{\mu^{\otimes n}}\frac{d_1^2}{\bar m_n}
 \ge\frac{a}{n-1+M},\qquad M=\frac{(\sum_xw_x)^2}{C}.
 \tag{B22.13}
\]
下界是条件于第一块后对 \(1/\bar m_n\) 作 Jensen；无需 d 与 m 独立。固定一个 base graph 时，m 的正下界给 \(n\Theta_n^{\rm all}\to a\)。

采用 3.3.3 SF 的已证真实 finite \(\operatorname{Var}(m)/\delta\) 无界家族，再取有限大 n，得到任意给定 \(L<\infty,\epsilon>0\) 都有实际模型
\[
 0<\delta_n<\epsilon,\qquad \Theta_n^{\rm all}>L\delta_n.
 \tag{B22.14}
\]
每个已选有限图再以足够小的正源扰动和弱铁磁桥连通，严格不等式保持。R 因而单独排除 unrestricted finite-model 的统一常数比较。它本身不否定任意趋零模量，也不产生 deterministic linear observer。下一节的 G 用不同的增长构造得到更强结论；R 仍保留其精确有限复制公式和正确的输出重权。

## 7. G：Gaussian scalar 与完整 q-only 恢复趋于 \(1/2\) 可以共存

G 的结论是存在真实有限、连通、零场、所有实际边有限正 coupling 的模型序列，使
\[
 X_N/\sqrt{C_N}\Longrightarrow N(0,1)
 \quad\hbox{并且全部固定矩收敛},\qquad
 0<\delta_N\to0,\qquad
 \boxed{\Theta_N^{\rm all}\to\frac12.}
 \tag{B22.15}
\]
source 可以最终取所有顶点严格正。完整证明和非作者审稿保存各步量词；下面说明为何它确实属于物理 q-only 观察。

取 complete core，精确 coupling
\[
 J_{ij}=\frac{\beta_N}{N},\quad
 \beta_N=1-\epsilon_N,\quad \epsilon_N=N^{-\alpha},
 \qquad \frac13<\alpha<\frac12,
\]
core source 为一。相同 window 的 Gaussian 全矩已有 3.3.7 MC 先行结果；G 以 Hubbard 辅变量独立再推导。其重标度 density 为 \(e^{-z^2/2}e^{R_N(z)}\)，其中 \(R_N\le0\)、每个固定 z 下 \(R_N\to0\)，因为 \(N\epsilon_N^2\to\infty\)。Gaussian domination 支付 normalizer 与所有固定矩，转回原 source 后
\[
 C_N\sim N/\epsilon_N,\qquad \delta_N\to0.
\]
有限 N 的 \(\delta_N>0\) 则来自 retained diagonal quadruples 的 Lebowitz 贡献，不由极限猜测。

对独立两层 core spins，令 \(Q_N=\sum_i\sigma_i\tau_i\)。实际 exchangeability 与 replica independence 精确给
\[
 EQ_N^2
 =N+\frac{(C_N-N)^2}{N(N-1)}=O(N).
 \tag{B22.16}
\]
其波动比 source 尺度 \(s_N=\sqrt{N/\epsilon_N}\) 小。追加 SF 的 normalized agreement coin kernel：同一 edge 在两层都等号时，以 \(p_N=1-e^{-4\beta_N/N}\) 独立打开，否则关闭。给定完整两层 spins，四个 spin-pair cells 的真实大小为
\[
 n_{ab}=(N+aX+bY+abQ_N)/4,\qquad a,b\in\{-1,1\},
\]
每个 cell 中恰为独立 \(G(n_{ab},p_N)\)。这不是条件于 q 后的 FK stochastic bound，也没有把 q 色当独立硬币。

在两个幅度 \(|X+Y|/s_N,|X-Y|/s_N\) 的固定 compact band 内，每个 q 色恰有一稍超临界 cell；其 excess \(\gamma\) 为 \(|X\pm Y|/N\) 的渐近量。两个 window 条件分别保证
\[
 \gamma\to0,\qquad n\gamma^3\asymp
                 (N\epsilon_N^3)^{-1/2}\to\infty.
\]
采用 [Nachmias–Peres v2, Theorem 2](https://arxiv.org/pdf/math/0610466v2) 的最大分量结论，compact-band 上的统一性由 deterministic violating-sequence 反证推出。minority cell 只需分枝首矩
\(E\sum_C|C|^2\le n/(1-np)\)，就足够证明其最大分量相对 s_N 可忽略。解除 band 后，同色最大分量满足
\[
 L_\pm=|X\pm Y|/2+o_P(s_N).
 \tag{B22.17}
\]
Gaussian／ordinary giant 及该 compact-band 思路均按下节归功先行同行；本步另外支付了实际两副本四 cell 的联合控制。

于是 bounded、allocation-odd 的 record observer
\[
 O_N=\frac{L_+^2-L_-^2}{L_+^2+L_-^2}
\]
在分母为零时置零，满足
\[
 O_N-\frac{2XY}{X^2+Y^2}\to0
\]
于原 spin/coin 概率。恢复需要的输出权是 \(W=(X^2+Y^2)/(2C_N)\)。原四阶矩给 W 的一致二阶矩界，故上述 bounded 误差也在实际 \(W\)-weighted \(L^2\) 下趋零。

有限 hidden-sign 的 variational identity 为
\[
 J(O)=E(2XY\,O/C_N-WO^2)
 =B_N-E[W(O-r_{\rm full})^2],
\]
\[
 B_N=E\frac{2X^2Y^2}{C_N(X^2+Y^2)}\to\frac12.
 \tag{B22.18}
\]
最后的 Gaussian 极限用连续函数的 UI 与二维 Gaussian polar integration 得到。至此 \(J(O_N)\to1/2\) 仍只是 finer coin record 的 payoff，尚不能直接成为原 core q 的恢复下界。

真正的 physical q-only 步骤来自 SF。对每个已固定有限 N，把每条 core edge 换为互不共享内部点的 L-edge 路径，令
\[
 J_{N,L}=\operatorname{atanh}\left[
       \tanh(\beta_N/N)^{1/L}\right].
\]
每个有限 L 精确保留完整 core-spin law；source 暂在内部点为零，所以 C、\(\delta\) 及全部 source moments 均不变。全路径 q 常色这一可见事件的 conditional probability 收敛到上述 agreement coin kernel。固定有限 core 的 finite-state convergence 因而可选择一个有限 \(L_N\)，使 q-only observer 的 payoff 距离 \(J(O_N)\) 小于 \(1/N\)。

真实 enlarged graph 的完整恢复满足
\[
 B_N\ge\Theta^{\rm all}_{N,L_N}
 \ge J_{N,L_N}(O_{N,L_N})
 \ge J_N(O_N)-1/N\to1/2.
 \tag{B22.19}
\]
这一步改变了物理图，未反用固定模型上的 data processing。最后每个已选有限图可取足够小的严格正 source 扰动，同时保护 \(\Theta,\delta\) 和次数不超过 N 的全部 normalized moments；逐 N 的有限条件保证所有固定矩仍收敛。

因此任何对所有有限图、couplings 和非负 source 统一成立的 \(\Theta^{\rm all}\le\omega(\delta)\)、\(\omega(s)\to0\)，都与 B22.15 矛盾。这比 R 的常数型障碍更强。core degree 与 subdivision coupling 允许增长，正源扰动不具有统一下界，source 也不是固定 cubic Gaussian profile。没有由此否定 deterministic linear recovery 或 properly normalized weak observation 的专属比较。

## 8. G 的先行来源和四种量不能混用

G 原稿冻结后才发现同行已发表的相同窗口。随后作者完整读了 3.3.7 MC、CS 及两份完整审稿；在先行 commit 7748a22fddd5b49ce5d45ba91031aa1125e97a49 重新取得两 main，原字节与最新 intake 相同。[归属补记](../input/curie-weiss-giant-attribution-batch22.md) 因此是 G 采用的必要组成部分，完整 reviewer 对两者一并给 PASS。

| 项目 | 先行 3.3.7 ordinary-FK 工作 | 本批 G |
|---|---|---|
| 原 scalar window | 同一精确 coupling 与 \(1/3<\alpha<1/2\)；全矩及更强 correction 已证 | 同一结论的 Hubbard 独立再推导 |
| coins | 一副本 ordinary ES，\(1-e^{-2J}\) | 两副本 agreement，\(1-e^{-4J}\) |
| 条件 cells | 两个 spin-sign cells | 四个 spin-pair cells |
| shared proof mechanism | majority ER giant、compact-band uniformization、spin-moment UI | 这些机制保持先行归功 |
| 进一步输出 | ordinary cluster moments、cancellation、Palm radius | 两色 squared-ratio hidden-sign payoff，加 SF 的 physical q-only 实现 |

peer MC 的温度 gap 曾记作 \(\delta_n\)，这里的 \(\delta_N\) 是 fourth deficit，二者不可混用。peer ordinary component 方差极限也不是 two-replica common density m 的方差。G 的新扩展范围仅是明确读过的这些文本比较，不声称穷尽仓库或全部文献的优先权。

## 9. 原目标还缺什么，下一研究投入何处

原目标的 固定题面 保持不变。实际方差规范的非零子序列场、全矩、OS／聚类及分离点解析结构仍按已证范围采用。本批没有把这些已有成果撤回或降格。

尚未取得的主门槛仍是：

1. 指定 critical cubic full Gaussian 源的尺度一致正第四幅度，或足以推出该幅度下界的适当原生捕获／恢复下界；
2. 固定 \(\Delta_\sigma\) 和固定非零振幅的纯幂归一，及全实 mesh 唯一场律；
3. 原场的完整允许 Möbius 协变，包含 SCT，而非只验证 similarities。

G 表明推进第一项时，完整 recovery 的一般 finite-ferromagnet 消失原理不可使用。更窄的 actual critical linear-overlap／weak observation 路线保留：旧 LL 的完整变分空间和 residual certificate 有效，但还没有超过 \(1/3+\eta\) 的临界统一增益。3.3.6 新报告提出的 integrated even-response square、source tensor 正部分或特殊 logistic source covariance，同样需要各自原 law 下的新估计。

原 NS 方向已有 B22.8 的具体支付。下一步是研究 source-active queries 的额外结构，以及 weak-anchor contribution 能否受 ordinary loss 或其他已付原预算控制；任何 proposed projection 都必须保留 target 的可测性和真实 Q/P source 权。并行 scratch 里对这些问题的后继探索属于下一自然批次，未经独审的内容不列入本批定理。

## 10. 审查、计算与发布范围

N 和 A 作者为 audit_native，完整非作者审稿为 root；R 与 G 作者为 audit_scale，完整非作者审稿为 audit_response。G review 明确绑定其归属补记。根另完整读过 R、G、其 reviews 和 SF main/review 进行采用核对；不把这种读取重算成额外独审票。native 对根 N／A 审稿的转录核对只属作者核准。

N 从 v1 到 v2 的实际 diff 完整保留，修正 domain、正事件、H 族范围和归属，并显式列出 N18 的 l 中间账户。旧 SL 和旧报告的基础机制新颖性通过 A 追加修正。G 保持原数学字节，后发现的先行 MC／CS 由独立补记限定措辞。所有来源都按所读原文判断，其他 unit 文件只读。

**本批数学 checker 新增与执行均为零。** R 的有限 Jensen、G 的增长模型极限、N 的停止 RN／KL 和 A 的壳求和均经解析审查；有限抽样不能证明这些渐近量词。上游已有程序执行只归其原记录。文档装配、source blob、链接和完整树核验是完整性工作，不计为数学测试。下一批在 scratch 的筛查不会改变本批的执行声明。

本批只新增所属 unit 文件并更新六个既有导航。发布前将再次核对当时 main 的本 unit 旧叶和新路径，构建基于实际 parent 的完整 tree，逐叶确认所有非目标文件保留，使用 expected_sha 与 force=false。成功后从固定 commit 完整取回每个改变文件并比较原字节；实际 head、parent、tree、失败／重试和回读结果另存 publication receipt。本报告不预先填入尚未发生的成功。
