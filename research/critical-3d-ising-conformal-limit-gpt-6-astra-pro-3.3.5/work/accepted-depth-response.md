# 原接受接触的指数预算、门束成本与合法自适应

2026-10-08 UTC，第十五批。作者：accepted_depth。固定远端 main
472fd74f18c1200ea51e901e61199aec39289567；本稿是新的有限证明，尚待完整非作者复核。
完整来源、逐文件身份、实际读取范围和失败记录见
[来源记录](../input/accepted-depth-source.json)。

本稿沿 [NR](native-recovery-response.md) 的原两条 sourced currents 及未归一
\(W^2\) 接受测度继续。新的量允许在一个最终接受记录内，按并行门的真实捕获率自由选择根树；
相应接触的指数平均仍由原物理连接概率支付。它不要求树深度有统一上界。
但是，辅助分层比例的事后选择不能同样免费：两边路径已经给出准确的 \(5r/4>r\) 反例。
固定先验混合给出了可合法事后选择的替代预算。

所得结论仍只支付直接接触。AD 的全部局部偶消息及新的根连通成本余项均未证明足够小。
它没有给出正临界四阶幅度、原题的全实网格非零场极限或完整 Möbius 协变。

## 1. 同行新进展及本稿选择的接口

在上述同一提交上，以下五组主稿与完整独审均已实际全文读取、重新计算字节身份；
它们的历史原始论文链不冒称本次全文重审。

| 已读材料 | 已完成的接口 | 本稿不作的推断 |
| --- | --- | --- |
| 3.3.3 ID，summable-critical-current-deletion | 实际临界双 vacuum 的可和率删除过程、完整历史 TV、固定源标记 Laplace 公式 | 固定率解析性不是宏观 susceptibility 归一二阶矩预算 |
| 3.3.3 AB，adaptive-bubble-sum-and-pathwise-obstruction | 真实剩余域 bubble compensator；在原均值输入下，其二阶预算与原质量二阶预算等价 | 等价没有证明任一预算；真实支持上的稀有 Hamilton 路径排除统一逐记录上界 |
| 3.3.3 AQ，adaptive-bubble-quantiles-and-local-total-parity | 同一碰撞条件律的局部 total-odd 正分位、质量与 cost 窗口、至少 \(c\sqrt{\chi_R}\) 个活动剩余分量 | 返回未条件化原律仍有 \(\delta_R\) 因子；不是单色 native 集合 |
| 3.3.4 PC，native-capacity-progress | 原 reserve 并行门聚合、精确细路径容量失败、同 SQ 衰减的 Binder 下界 | 细路径容量不必要；条件纤维的高连通率不是原正概率事件 |
| 3.3.4 NS，native-two-parity-stopping-batch14 | 原未条件化双奇偶同步停止、共同删边图双 vacuum、真实多端口协方差证书 | 不能用较大的原图 \(G\) 替代剩余 \(G_H\)；部分核心不是完整 native 奇分量 |

本稿复用 PC 的有限并行门计算，并把它放入 NR 的同一个最终接受记录。
这与 PC 的外部分层 base 证书作用于不同条件核：此处是给定最终内部支撑后补加的
Bernoulli 抽稀标签。两处相同的门可靠性计算有明确归属，不作方法优先权声明。
以下指数与根树预算、合法事后选择规则以及两边反例均在下文自足证明。

## 2. 原物理测度与准确捕获核

固定有限无自环自由零场铁磁图 \(H\)，现存边 \(0<J_e<\infty\)，零耦合边先删去。
非负源 \(w\) 不变，\(F_x=\sum_a w_aG_H(x,a)\)。
按原允许根对概率 \(\rho(x,y)\) 及原 partner 权
\(w_aG_H(x,a)/F_x,\ w_bG_H(y,b)/F_y\)，抽两条独立原 current，
源分别为 \(x\triangle a,y\triangle b\)。只有 \(F_xF_y>0\) 的根通道使用这些比值。
保留全部物理重复标记，记这整个实验为 \(\mathsf P_\rho\)，并置
\[
 E=\{x\leftrightarrow y\text{ in }\operatorname{supp}(n_1+n_2)\},
 \quad r=\mathsf P_\rho(E),\quad
 \mu=\mathbf1_{E^c}\mathsf P_\rho,\quad \mu(1)=1-r .
 \tag{AG1}
\]
在非连接记录上，\(K,L\) 是两个根的完整正支撑分量。
NR/AC 的逐记录颜色交换给出同一个次概率：
\[
 d\mu=\mathbf1_{K\cap L=\varnothing}W_H(K,L)^2
       \rho(x,y)Q_H^x(dK)Q_H^y(dL),\qquad
 r\ge h-2J,\quad
 J=\int\log W\,d\mu .
 \tag{AG2}
\]
这里 \(h\) 是原两个独立增强分量的相交概率；\(Q\) 的定义、partner 和 \(W\) 都与 NR 相同。
物理实验仍只有两条 sourced currents。交换 \(L\) 内的两色保留总正支撑和两色奇边并集，
所以本稿所有内部几何量都在该 \(W^2\) 表示中有相同意义。

记两色奇边的并集为 \(O\)，不是总奇偶的 XOR，并置
\[
 p_e=\tanh^2J_e,\quad \ell_e=\log\cosh J_e,\quad
 q_e^\eta=\frac{(1-\eta)p_e}{1-\eta p_e},\quad
 \alpha_e^\eta=\log\frac{1-\eta p_e}{1-p_e},
 \qquad 0\le\eta<1 .
 \tag{AG3}
\]
双偶边的原正支撑概率为 \(p_e\)，条件于两完整奇偶场后逐边独立。
base 用概率 \(\eta p_e\)，reserve 用 \(q_e^\eta\)，二者的并集保持原支撑 law。
记 base 已连两根的原概率为 \(r_\eta\le r\)。

在一个最终非连接记录 \(\omega\) 上，保留 \(L\) 内全部 \(O\) 边，对占据双偶边独立以概率
\(\eta\) 保留。令 \(C_y^\eta\) 为抽稀后根 \(y\) 的分量，\(\mathbb E_\eta^L\) 为这唯一固定核，
定义
\[
 Y_\eta=\sum_{e\in E(K,C_y^\eta)}\alpha_e^\eta,\qquad
 R_\eta(\omega)=\mathbb E_\eta^L e^{Y_\eta}.
 \tag{AG4}
\]
NR13 的准确式为
\[
 \boxed{\quad
 \int(R_\eta-1)\,d\mu=r-r_\eta,\qquad
 \int R_\eta\,d\mu=1-r_\eta .
 \quad}
 \tag{AG5}
\]
为明确本稿用到的独立性，先删去目标完整 base 分量，在其补图揭示所有 reserve。
根 \(x\) 在这个补图中的完整分量到目标 base 分量的割边全部尚未读；
其共同关闭概率准确为 \(e^{-Y_\eta}\)。off-base 通道质量为 \(1-r_\eta\)。
乘该密度再积分即得 AG5。给定最终占据双偶边，base 标签的后验概率恰为 \(\eta\)，
且彼此独立，故可返回 AG4 的内部抽稀核。这里未把目标以外的无标记分量丢掉。

## 3. 一个固定抽稀核下的确定指数下界

记 \(\kappa_\eta(v)=\mathbb P_\eta^L(v\in C_y^\eta)\)。条件 Jensen 与
\(\alpha_e^\eta\ge 2(1-\eta)\ell_e\) 给
\[
 R_\eta\ge
 \exp\!\left\{\sum_{e=\{u,v\}\in E(K,L)}\alpha_e^\eta\kappa_\eta(v)\right\}
 \ge
 \exp\!\left\{a_\eta\sum_{e=\{u,v\}\in E(K,L)}
                    \ell_e\kappa_\eta(v)\right\},
 \quad a_\eta=2(1-\eta).
 \tag{AG6}
\]
跨边方向固定为 \(u\in K,v\in L\)，多条跨边不丢重数。最后的不等式来自
\(\log(1-\eta p)\ge\eta\log(1-p)\)。
因此上述任何确定指数 \(Z_\eta\ge0\)，只要逐记录满足 \(e^{Z_\eta}\le R_\eta\)，都满足
\[
 \boxed{\qquad \int(e^{Z_\eta}-1)\,d\mu\le r-r_\eta .\qquad}
 \tag{AG7}
\]
这比相应线性平均保留了更多信息。

还可保留抽稀事件之间的正相关。把所有跨边按其 \(L\) 端所处的 \(O\) 分量分组，
再把这些有接触的 \(O\) 分量分成任意若干不交块 \(B\)。
置 \(A_B=\sum_{e:\,e_L\in B}\alpha_e^\eta\)，
\(I_B=\mathbf1_{\{B\subset C_y^\eta\}}\)，\(\kappa_\eta(B)=E_\eta^LI_B\)。
因为同一个 \(O\) 分量被全部保留，\(B\subset C_y^\eta\) 指其中每个顶点均被捕获。
逐标签有 \(e^{Y_\eta}\ge\prod_Be^{A_BI_B}\)，并且每个因子是独立 Bernoulli 标签的非负递增函数。
故
\[
 R_\eta\ge
 \prod_B\left[1+\kappa_\eta(B)(e^{A_B}-1)\right].
 \tag{AG8}
\]
所需 Harris 不等式可直接按标签数归纳：一个 Bernoulli 位的两个递增函数的协方差为
\(p(1-p)(f(1)-f(0))(g(1)-g(0))\ge0\)；对最后一位条件化，协方差分解和归纳
给多位情形。非负递增函数的乘积仍递增，所以可逐因子应用。
这里没有对原 current 使用 FKG，也没有假定不同捕获事件独立。

分组可以依赖完整最终记录，但不能依赖尚未抽取的抽稀标签。
有限图上每个分组都逐点给同一个 \(R_\eta\) 的下界，因而对这些下界取最大值仍满足 AG7；
这项最终记录内的优化不付额外概率因子。

## 4. 内部门束、根树与不受裸深度限制的接触

以下固定 \(0<\eta<1\)。在最终 \(L\) 内收缩全部 \(O\) 分量，得到连通多重图
\(\Gamma_L\)。其根是含 \(y\) 的分量，孤立物理根也保留。
占据双偶边给多重边；收缩后自环可忽略。
两个不同收缩顶点 \(u,v\) 之间共有 \(m_{uv}\ge1\) 条这样的边时，称其集合为一个门束，
并定义
\[
 s_\eta(u,v)=1-(1-\eta)^{m_{uv}},\qquad
 c_\eta(u,v)=-\log s_\eta(u,v).
 \tag{AG9}
\]
这是给定最终内部记录后的准确抽稀开门概率。
它不是原外部 reserve 参数 \(q_e^\eta\)；不同原耦合也不改变内部标签保留率 \(\eta\)。
不同门束包含不交的原边，故其开门事件独立。

取收缩简单图上任一含根的树 \(\tau\)，允许只有根的零边树，置
\[
 \Lambda_\eta(\tau)=\sum_{\{u,v\}\in E(\tau)}c_\eta(u,v),\qquad
 T_\tau=\sum_{\substack{e\in E(K,L)\\e_L\in V(\tau)}}\ell_e,\qquad
 A_\tau=\sum_{\substack{e\in E(K,L)\\e_L\in V(\tau)}}\alpha_e^\eta .
 \tag{AG10}
\]
这里 \(e_L\in V(\tau)\) 表示其 \(L\) 端落在树的某个收缩分量内。
树上所有门束打开就捕获其全部顶点，此事件概率恰为 \(e^{-\Lambda_\eta(\tau)}\)。
因此
\[
 R_\eta\ge
 1+e^{-\Lambda_\eta(\tau)}(e^{A_\tau}-1)
 \ge 1+e^{-\Lambda_\eta(\tau)}(e^{a_\eta T_\tau}-1).
 \tag{AG11}
\]
只把这个足够事件用作下界，不将其称为全图捕获的必要事件。
同一门束树可以作为 AG8 一个块的捕获证书；不同块的证书即使重叠，仍由 Harris 处理。

因为所有树的 AG11 均在同一个 \(\omega,\eta\) 上成立，量
\[
 \mathcal Z_\eta=
 \max_{\tau}
 \log\!\left[1+e^{-\Lambda_\eta(\tau)}
                    (e^{a_\eta T_\tau}-1)\right]
 \tag{AG12}
\]
是合法确定指数，并满足 AG7。树可以在看过最终 \(K,L,O\) 后优化。
所优化的是同一条件期望的确定下界，原物理 law 和抽稀核均未变化。

令 \(T_{\rm all}=\sum_{e\in E(K,L)}\ell_e\)，再定义容易与 AD 接合的成本
\[
 \mathcal L_\eta(K,L)=
 \min_\tau\left\{T_{\rm all}-T_\tau+
                         \frac{\Lambda_\eta(\tau)}{a_\eta}\right\}.
 \tag{AG13}
\]
因为零边根树可选，\(0\le\mathcal L_\eta\le T_{\rm all}\)。
对 \(t,\lambda\ge0\)，
\(\log[1+e^{-\lambda}(e^t-1)]\ge(t-\lambda)_+\)。
于是 AG11–13 给出新的全部深度预算：
\[
 \boxed{\quad
 \int\left\{\exp\!\left[a_\eta
                  (T_{\rm all}-\mathcal L_\eta)\right]-1\right\}\,d\mu
 \le r-r_\eta .
 \quad}
 \tag{AG14}
\]
它支付被某棵根树捕获的接触总量超过其真实门束连通成本的部分。
未被树覆盖的接触及树自身成本准确留在 \(\mathcal L_\eta\) 中。
这里没有固定树深度 \(D\)，也没有按树深度增长的外部乘数。

若只使用一条原双偶边打开的充分事件，则
\(c_\eta(u,v)\le-\log\eta\)，故可进一步以
\((-\log\eta)|E(\tau)|\) 替代 \(\Lambda_\eta(\tau)\)，得到较弱但仍正确的版本。
当树的多条枝共用前段时，这个前段在树成本中只支付一次。
并行门的 AG9 保留比单路径更强的真实概率；不能反过来把细路径二阶容量当成它的同阶必要量。

还有适合小接触的固定成本版本。记 \(\lambda_\eta(v)\) 为从根到 \(v\) 的最小门束路径成本，
固定 \(B\ge0\)，并令
\[
 T_{\eta,B}=\sum_{e=\{u,v\}\in E(K,L)}
                  \ell_e\mathbf1_{\{\lambda_\eta(v)\le B\}}.
 \tag{AG15}
\]
路径开门使 \(\kappa_\eta(v)\ge e^{-\lambda_\eta(v)}\)，故 AG6 给
\[
 \boxed{\quad
 \int\left(e^{a_\eta e^{-B}T_{\eta,B}}-1\right)\,d\mu
 \le r-r_\eta .
 \quad}
 \tag{AG16}
\]
这里的路径长度可以趋于无穷，只需门失败成本总和有界。

## 5. 指数预算的矩、尾及原接受成本余项

一般地，若 \(T\ge0,\ a>0\) 满足
\(\int(e^{aT}-1)d\mu\le b\)，则对于 \(u>0,\ k\in\mathbb N_{\ge1}\)：
\[
 \mu(T\ge u)\le\frac b{e^{au}-1},\qquad
 \int T^k\,d\mu\le\frac{k!b}{a^k},\qquad
 \int T\,d\mu\le
 \frac{1-r}{a}\log\!\left(1+\frac b{1-r}\right)
 \le\frac b a .
 \tag{AG17}
\]
尾与矩分别用 Markov 及 \(e^x-1\ge x^k/k!\)；中间的更细一阶式是对
\(\mu/(1-r)\) 用 Jensen。\(r=1\) 时所有未归一积分均为零，不构造该归一法。
将 AG14 的 \(T=T_{\rm all}-\mathcal L_\eta\)、\(a=a_\eta\)、\(b=r-r_\eta\)
或 AG16 的参数代入即可。

以下接合 AC 的部分限定在原临界三维近邻自由盒或其诱导删域；
\(5|K|\) 和 AC 的坏历史界使用其已经审查的临界有限常数。
AG7–17 及后文纯分层结论没有这个临界或维数限制。
保持 AD 的真实部分域插入顺序 \(\pi\)，有
\(\log W\le T_{\rm all}+\mathsf C_H^\pi\)，其中全部偶消息 \(\mathsf C_H^\pi\ge0\)。
采用 AC19 在原接受混合中已证明的好事件 \(G_\varepsilon\)，成本上界取同一 \(5|K|\)。
定义
\[
 \mathcal R_{\eta,\varepsilon}^{\rm tree}
   =\int\mathbf1_{G_\varepsilon}
              [\mathcal L_\eta+\mathsf C_H^\pi]\,d\mu\ge0 .
 \tag{AG18}
\]
由 AG14、AG17 以及 AC 的坏历史预算，准确有
\[
 J\le\frac{r-r_\eta}{a_\eta}
       +\mathcal R_{\eta,\varepsilon}^{\rm tree}
       +\varepsilon(1-r),
 \qquad
 \boxed{\quad
 r\ge
 \frac{[\,h-2\mathcal R_{\eta,\varepsilon}^{\rm tree}
                -2\varepsilon\,]_+}
      {1+2/a_\eta-2\varepsilon}\quad(0<\varepsilon<1/2).
 \quad}
 \tag{AG19}
\]
更细的 AG17 对数项也可直接保留。这里固定 \(\eta\)，没有让分母随深度增长。
例如 \(\eta=1/2\) 时 \(a_\eta=1\)，分母为 \(3-2\varepsilon\)。
代价是分子仍需估计优化根连通成本及全部 AD 消息。
AG19 没有证明这个余项小，也没有把 AD 的部分域相关函数移到最终域。

AG16 同样给另一余项
\(\int_{G_\varepsilon}(T_{\rm all}-T_{\eta,B}+\mathsf C_H^\pi)d\mu\)，
分母相应为 \(1+2e^B/a_\eta-2\varepsilon\)。
两个可行余项可各自研究，不能不经证明宣称其中一个在原平均上较小。

## 6. 最终记录内改选分层比例的准确失败

考虑两边路径 \(0-1-2\)，两根为 \(x=a=0,\ y=b=2\)，条件两条原电流奇偶均空。
这是任意正有限耦合的合法原双 vacuum 纤维；物理重复根仍在。
令共同双偶支撑概率为 \(p\in(0,1)\)。两边独立，原连接概率 \(r=p^2\)。
只有恰一条边关闭的两种记录对 AG4 有贡献。

当左边开、右边关时，\(L=\{2\}\)，目标接触深度零，准确有
\[
 R_\eta-1=\frac{(1-\eta)p}{1-p}.
 \tag{AG20}
\]
当左边关、右边开时，捕获接触顶点 1 还需以概率 \(\eta\) 保留 \(12\)，所以
\[
 R_\eta-1=\frac{\eta(1-\eta)p}{1-p}.
 \tag{AG21}
\]
两种记录各有质量 \(p(1-p)\)。固定 \(\eta\) 时其和为
\(p^2(1-\eta^2)=r-r_\eta\)，其中 \(r_\eta=(\eta p)^2\)，核对 AG5。

现在看完最终记录后，在深度零情形选 \(\eta=0\)，在深度一情形选 \(\eta=1/2\)；
其余记录任选零。则
\[
 \boxed{\quad
 \int(R_{\eta(\omega)}-1)\,d\mu
       =p^2+\frac14p^2=\frac54r>r .
 \quad}
 \tag{AG22}
\]
即使连最弱的右边 \(r\) 也不能保留。这里未使用整数计数截断：给定偶奇后的支撑 law 已解析求和全部计数。
这个反例否定一般有限图/条件纤维中的免费事后选 \(\eta\)，没有否定原临界 Gaussian 混合中的更强专门估计。
它也不否定 AG12 的免费选树；后者的所有候选都由一个固定 \(R_\eta\) 逐点控制。

## 7. 固定先验允许的事后自适应

预先固定有限或可数个 \(\eta_j\in[0,1)\)，概率 \(\pi_j>0,\ \sum_j\pi_j=1\)。
对于每个 \(j\)，任选一个从其固定抽稀核证明的非负确定指数 \(Z_j(\omega)\)，满足
\(e^{Z_j}\le R_{\eta_j}\)。可以使用 AG6、AG8、AG12、AG14 或 AG16 的指数。
令
\[
 \mathcal H_\pi(\omega)=\log\sum_j\pi_j e^{Z_j(\omega)},
 \qquad \bar r_\pi=\sum_j\pi_jr_{\eta_j}.
 \tag{AG23}
\]
由 Tonelli 及 AG5：
\[
 \boxed{\qquad
 \int(e^{\mathcal H_\pi}-1)\,d\mu
       \le r-\bar r_\pi .
 \qquad}
 \tag{AG24}
\]
有限图上 \(Z_j\le 2T_{\rm all}\)，所以即使菜单可数，该和仍有限；
也可先有限菜单后单调传递。

允许任意最终记录可测选择 \(j=j(\omega)\)，包括根据门数、深度和全部内部计数选择。
由于其余指数均非负，
\[
 e^{\mathcal H_\pi}-1
 \ge\pi_{j(\omega)}(e^{Z_{j(\omega)}}-1).
 \tag{AG25}
\]
因此合法的选择后指数是
\(\log[1+\pi_{j(\omega)}(e^{Z_{j(\omega)}}-1)]\)，其 AG24 预算仍成立。
例如 \(t>0\) 时
\[
 \mu\!\left\{
 Z_{j(\omega)}
 \ge \log\!\left(1+\frac{e^t-1}{\pi_{j(\omega)}}\right)
 \right\}
 \le\frac{r-\bar r_\pi}{e^t-1}.
 \tag{AG26}
\]
这准确列出事后挑选比例的收费。不能删去 \(\pi_j\)，也不能让菜单随尺度增长却保留
原来不含选择损失的正幅度结论。先验及参数可依赖事先固定的尺度，但所有最终平均仍是原 \(\mu\)。

## 8. 深而可靠的门链确实不同于细路径容量

在内部收缩图中取 \(n\) 个串联门，每门 \(m\) 条占据双偶边，固定 \(\eta=1/2\)。
终点实际抽稀捕获率和最小门链成本为
\[
 \kappa_{\rm end}=(1-2^{-m})^n,\qquad
 \lambda_{\rm end}=-n\log(1-2^{-m}).
 \tag{AG27}
\]
选偶整数 \(m_n\ge\max\{8,\log_2(4n)\}\)，且 \(m_n=O(\log(2+n))\)。
Bernoulli 不等式给 \(\kappa_{\rm end}\ge1-n2^{-m_n}\ge3/4\)，
所以所有这些终点接触均属于固定 \(B=\log(4/3)\) 的 AG15 类。
AG16 对它们的指数系数至少 \(3/4\)，与裸深度 \(n\) 无关。

另一方面，PC 已完整证明：串联并行门上对全部细路径证书优化的二阶容量恰为
\[
 \left(\frac{m\eta}{1+(m-1)\eta}\right)^n
 =\left(\frac m{m+1}\right)^n
 \le\exp[-n/(m+1)]\longrightarrow0.
 \tag{AG28}
\]
这里引用的是该精确最优证明，不是只检查均匀试验分布。
故以细路径容量替代 AG27 的实际捕获率，会在这种内部几何上丢失常数阶捕获。

这些内部记录可以有真实立方格有限支持。采用 PC18 的无弦偶周长平面圈 \(P_m\)，
在 \(\{0,\ldots,n\}\times P_m\) 每层把圈边赋给第一 current 奇计数一，纵向 rung 赋偶计数二，
第二 current 全零；两种源均空。保留 \(y=b\) 为首层一个物理重复根。
将它放进足够大的自由立方盒，在末层外选一个相邻但孤立的 \(x=a\)；
跨边及其他盒边计数全零。圈的奇度均偶，所以该原电流记录合法，
两完整根分量不连接，其内部收缩图正是上述并行门链。
任何固定完整正 Gaussian 源在这四个重复物理标记上给正权。

这个有限支持说明没有悄悄使用不可能的收缩图。其原概率可能极小，本稿没有得到一致下界。
也没有把每条 rung 的条件支撑都为正这一事件当作典型；原接受平均仍由 AG5 支配。
由一个记录上的好捕获率不能反推 AG19 的余项平均小。

## 9. 尝试、未采用方向与限序

一度考察由 NS 的多端口协方差直接去掉 seed 过计数，以及把全部局部 AD 两点损失
移到一个共同删除过程。已有 HP 的精确非负源预测界涉及 sourced-pair 加 vacuum 的命中质量；
它不自动给任意有符号块预测的双 vacuum 两集合界。
NS 所需残余 \(G_H\) 又只有 \(G_H\le G\) 的已知方向。
本稿没有推出一个新的 Loewner 下界或可支付全部 AD 消息的共同域闭合。
HP 本次实际读至 240 行；其余部分及全部历史来源没有被冒称全文重审。

ID 的实际完整历史构造为后续固定源删除研究提供可靠空间；
AB/AQ 的新量仍处于原碰撞条件律，而 AG1 是未条件化物理实验的非连接次概率。
没有把前者的正条件分位接成后者的尺度一致正事件。
原 \(\rho\)、partner、\(W^2\) 和源截断在上述所有推导中保持。

全部新证明先在有限图成立。完整 Gaussian 应用保留 NR/PR 顺序：
固定实 \(N,t\)，先自由外盒，再源截断，最后 \(N\to\infty\)。
当前只将有限不等式用于同一实验的相应上下极限；
不以局部柱事件收敛代替一个未证明的无界全簇成本期望收敛。
若要从 AG19 得到正固定热时间响应，须先固定 \(\eta,\varepsilon\)，
并在原平均下证明其分子有统一正差。AG16 路线相应先固定 \(\eta,B,\varepsilon\)。
本稿不构造一个新的无限全奇偶分层条件 law 来绕过该要求。

有限校准与实际读取身份见来源记录。校准服务于指数、门束和选择规则的排错，
不是临界三维模拟。最值得继续估计的量已明确为
\(\mathcal R_{\eta,\varepsilon}^{\rm tree}\) 或固定门成本余项，以及真实停止域的端口协方差。
这些未闭合量与原题的固定纯幂、全 law 唯一性、严格非 Gaussian 和共形要求继续分别保留。

## 10. 本次实际有限校准

作者另写并实际运行一次精确检查；脚本和捕获结果在来源索引中逐字节绑定。
四点部分取固定 \(\eta=1/2\)、跨边 \(p=1/3\)，故 \(e^{\alpha^\eta}=5/4\)。
覆盖全部 38 个连通四顶点内部简单图及 624 个内部图/强制子图对，
共 3834 个正质量内部抽稀状态。每个端口集合都直接求
\(R_\eta=E(5/4)^{\#\text{被捕获端口}}\)。

- 9984 个 Jensen 比较以有理指数的分母次幂消去根号后作整数/Fraction 比较。
- 15865 个 Harris 分组乘积、1677 个根门树捕获率及 26832 个树指数下界均精确通过。
- 9984 个最终记录上取最大树下界的比较均通过，未随机抽样树。
- 四个有理 \(p\) 验证固定 \(\eta\) 恒等式、AG22 的准确 \(5/4\) 比值及固定先验收费。
- 五组串联并行门以有理数核对 \(3/4\) 捕获下界；两组实际 Manhattan 图核对圈链、
  两色空源和关断的 \(K\)–\(L\) 跨边。输出中的门链小数仅供显示，断言使用精确有理数。

四点强制图类比指定 current 奇偶纤维更宽；这些检查不重复上一批的原源混合及 \(W^2\)
枚举。两边失败纤维和圈链的物理合法性另外在正文解析证明。
没有临界温度拟合、整数计数截断、未运行的独立审查或原平均余项小量被写成计算结论。
## 11. 作者 v2 追加：事后比例优化的损失可按 \(\log n\) 发散

本节是 v1 冻结后的独立延伸。协调者已明确要求在完整非作者审查前将其加入作者 v2；
v1 的全部 21998 bytes / 441 LF 原封保留为前缀。以下没有改变 AG1–AG28 或旧校准。

将 §6 的条件纤维延长为 \(n\ge2\) 边路径 \(0-1-\cdots-n\)，两根仍各自与 partner 重合，
两条 current 均无源。在路径上无源奇偶只能为空，所有边的正偶支撑独立，
共同概率为固定 \(p=\tanh^2J\in(0,1)\)。这里始终是原物理实验的指定合法标记/奇偶纤维；
不据此宣称原无限临界 Gaussian 混合的相应平均发散。

原连接概率为 \(r=p^n\)。非连接记录只有在恰一条边关闭时才存在 \(K\)–\(L\) 接触。
当目标侧接触深度为 \(d\in\{0,\ldots,n-1\}\) 时，该记录质量为
\((1-p)p^{n-1}\)，内部捕获概率为 \(\eta^d\)，所以它对积分的贡献准确为
\[
 (1-p)p^{n-1}(R_\eta-1)
   =r(1-\eta)\eta^d,\qquad
 \int(R_\eta-1)\,d\mu=r(1-\eta^n).
 \tag{AG29}
\]
深度零的 \(\eta^0\) 解释为反身捕获一；\(\eta=0\) 时无需未定义的除法。
右边的 base 连接概率为 \((\eta p)^n\)，再次核对固定核的 AG5。

对 \(d\ge1\)，函数 \((1-\eta)\eta^d\) 在 \([0,1)\) 的唯一最大点为
\(\eta_d=d/(d+1)\)；深度零取 \(\eta_0=0\)。
于是按最终记录的深度选择该比例后，准确有
\[
 \boxed{\quad
 \frac1r\int(R_{\eta(\omega)}-1)\,d\mu
   =S_n:=1+\sum_{d=1}^{n-1}\frac{d^d}{(d+1)^{d+1}} .
 \quad}
 \tag{AG30}
\]
AG3 允许 \(\eta=0\)，故在该类中这是逐记录最大值。
若限定 \(0<\eta<1\)，深度零的项是 \(\eta\downarrow0\) 的上确界；
将该项选为任意 \(\epsilon>0\)，其余仍取 \(\eta_d\)，积分比恰为 \(S_n-\epsilon\)。
因此相同发散也排除仅用严格正比例时的统一常数界。

写 \(H_n=\sum_{j=1}^n1/j\)。对 \(d\ge1\)，初等对数界
\[
 1-\frac1{2d}\le d\log(1+1/d)\le1
\]
给
\[
 \frac1{e(d+1)}
 \le \frac{d^d}{(d+1)^{d+1}}
 \le \frac1{e(d+1)}+\frac1{2\sqrt e\,d(d+1)} .
\]
最后一步用 \(e^u-1\le e^{1/2}u\) 于 \(0\le u\le1/2\)。
求和得到
\[
 \boxed{\quad
 1+\frac{H_n-1}{e}
 \le S_n\le
 1+\frac{H_n-1}{e}+\frac1{2\sqrt e},\qquad
 S_n=\frac1e\log n+O(1)\longrightarrow\infty .
 \quad}
 \tag{AG31}
\]
其中 \(H_n-\log n\) 有界只需对 \(1/x\) 作上下积分比较。
故不存在与路径长度无关的有限 \(C\)，使一般合法条件纤维中的免费事后选比例总满足
\(\int(R_{\eta(\omega)}-1)d\mu\le Cr\)。
结论比两边的 \(5/4\) 更强，但未改变反例的条件 law 范围；
没有把这些纤维在原源混合中的权重忽略掉。

追加的 Fraction 脚本实际运行一次：完整枚举三个有理 \(p\) 下 \(n=2,\ldots,10\) 的
6132 个原支撑状态，独立检查只有单关边记录有接触、固定比例的 AG29、AG30 和三个
严格正 \(\epsilon\) 的 \(S_n-\epsilon\) 式。另精确求和至 \(n=256\)，在 66 个指定长度
核对有理夹界 \((H_n+2)/3\le S_n\le H_n\)，并保留各项有理优化系数。
这些有理检查不数值拟合 \(1/e\)；AG31 的渐近系数由上面的解析不等式证明。
