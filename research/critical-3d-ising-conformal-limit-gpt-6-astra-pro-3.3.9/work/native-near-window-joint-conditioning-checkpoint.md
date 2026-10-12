# 原 native 近窗的局部条件律：未闭合解析 checkpoint

2026-10-12 UTC。作者 /root/overlap_subdivision_review，Ising 3.3.9。此件在 NOM 四链闭合及第 34 批行政映射交付后独立形成。**本段没有支付更小的原一阶总费用，没有新正第四振幅定理。** 保存的是一个具体尝试的准确停点：直接条件化局部占据时，原法产生多源边界及外部分量合并；已有无条件矩不能直接消去相应的随机逆质量。下列有限分解是标准奇偶展开的逐项核算，不作为新的结构定理或另一个静态费用反例提交。

没有预选下一审者，没有向 parent 或潜在审者传递形成中的公式。Parent 只指定原核平均/原物理宏观响应的研究范围与公开来源导航。没有数学程序、枚举、CAS 或数值试验；文本与身份处理仅用工具及 uv run --no-project python。

首轮成文和全文自读后，应 parent 指令暂停本段，先完成独立 CCS 审查；其最终审票及 delivery 已交付后，才恢复本件来源冻结。本件从未在该间隙正式冻结或外发，CCS 的新结论不作为这里的数学前提，两个法则和角色不混用。

## 1. 完整保留的原目标

沿已冻结 NOM1–2，令 \(G_c\) 为题定三维最近邻零场临界自由态的相关函数，并保留
\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
F_R=G_c*w_R,\quad \lambda_R=F_R(0),\quad
V_R=w_R^{\mathsf T}G_cw_R,\quad
\mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G_c(z)^2 .
\tag{JC1}
\]
所有充分大实数 \(R\) 都在范围内。原 \(Q_R\) 先按 \(w_R(a)w_R(b)G_c(a-b)/V_R\) 选有序物理 marks，再抽取原 sourced current，最后保留其完整 marked odd-edge component \((S,\xi)\)。记 \(N=|S|\ge1\)，\(M=|\xi|\)。重复 marks 及 marked singleton 保留。没有给此法增加 vacuum；没有把均匀 counting pair 当成物理 marks。

原事件和原核仍为
\[
\begin{split}
n_R&=b_0\lambda_R/\mathcal B_R,\\
\mathcal A_R&=\{S\subset Q_{M_0R},\ \sum_{x\in S}w_R(x)>n_R\},\\
\mathcal K_R(S)&=\sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y),\\
D_R(S)&=\frac{R^3}{\lambda_RN^2}\mathcal K_R(S).
\end{split}
\tag{JC2}
\]
\(M_0,b_0\) 是旧 NE/NSR 已固定的常数；没有在本段改事件。所有点对有序，on-site 项为 \(R^3/(\lambda_RN)\)，一直保留。未付目标是 \(\sup_R E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]<\infty\)，不是改法、重新选 marks 或仅付某个确定性证书。

## 2. 这次实际检查的条件化路线

选择一个空间盒 \(D\)，希望利用其外部原记录控制局部占据与总质量的联合项。先严格留在有限自由盒 \(H\) 内，源为原 \(w_R\) 的限制，耦合为任意固定 \(\beta>0\)，\(\tau=\tanh\beta\)。设
\[
\mathcal P_K(B;\tau)=
 \sum_{\substack{\gamma\subset E(K)\\\partial\gamma=B}}\tau^{|\gamma|},
\qquad \mathcal P_K(B;\tau)=0\quad(B\not\subset K).
\tag{JC3}
\]
对不可实现的奇偶边界，此分区和也按零处理。此处 \(B\) 是模二源集；\(a\triangle b\) 表示 \(\{a,b\}\) 在 \(a=b\) 时取消。用 \(V_{\beta,H}=w_R^{\mathsf T}G_{\beta,H}w_R\)。

令 \(\eta\subset E(H)\) 是同一原 current 的**全图奇偶边集合**。这是在有限盒中保留原实验已有变量，之后仍投影回完整根分量；并非增加一个独立背景。原 marks 与该奇偶图的联合概率恰为
\[
Q_{\beta,H}(a,b,\eta)=
 \frac{w_R(a)w_R(b)\tau^{|\eta|}}
 {V_{\beta,H}\mathcal P_H(\varnothing;\tau)}
 \mathbf1_{\{\partial\eta=a\triangle b\}}.
\tag{JC4}
\]
证明：整数 current 在每边的偶/奇求和分别给 \(\cosh\beta\)、\(\sinh\beta\)。共同的 \(\prod_e\cosh\beta\) 取消；物理 pair prior 中的 \(G_{\beta,H}(a,b)\) 又与 sourced-current 归一化取消。剩余分母是 \(V_{\beta,H}\mathcal P_H(\varnothing;\tau)\)。将 JC4 对 \(\eta\) 求和即恢复原 pair prior，故没有更换 marks 法。此核算也包括 \(a=b\)。

现在取 \(D\subset H\)，把所有 crossing edges 放入外部：
\[
\eta=\gamma\sqcup\zeta,\qquad
\gamma\subset E(D),\qquad
\zeta\subset E(H)\setminus E(D),\qquad
B(a,b,\zeta)=(a\triangle b)\triangle\partial\zeta .
\tag{JC5}
\]
在 \((a,b,\zeta)\) 具有正概率时，\(B\subset D\)，且它在 \(D\) 每个连通件中的奇偶数必须可实现。逐项求和 JC4 得
\[
\begin{split}
Q_{\beta,H}(a,b,\zeta)
 &=\frac{w_R(a)w_R(b)\tau^{|\zeta|}
             \mathcal P_D(B;\tau)}
         {V_{\beta,H}\mathcal P_H(\varnothing;\tau)},\\
Q_{\beta,H}(\gamma\mid a,b,\zeta)
 &=\frac{\tau^{|\gamma|}\mathbf1_{\{\partial\gamma=B\}}}
          {\mathcal P_D(B;\tau)} .
\end{split}
\tag{JC6}
\]
这里只对正分母的外部状态使用第二式。边权乘法、模二边界和有限求和已经给出全部证明；没有假设局部分量正关联。

**真正的接口差别有两层。** 首先，\(B\) 可以有多个源：外部奇偶在边界留下源，原物理 marks 还可能在内部；这并非原单对/单根 positive-source 混合。其次，即使 \(\zeta\) 已全部固定，内部 \(\gamma\) 仍能把不同的外部奇图分量合并到物理根。因而外部进入 \(S\) 的顶点质量一般仍依赖 \(\gamma\)；不能先扣出一个固定 \(N_{\rm out}\)，再把分母当成只依赖局部占据的 \(N_{\rm out}+|S\cap D|\)。完整 \(S(\gamma,\zeta,a)\) 才是需要保留的函数。空 odd 图仍用物理根 singleton；不从边集合的空性删除根。

## 3. 随机逆平方确实留在哪里

令
\[
P_r(S)=\sum_{x,y\in S}\mathbf1_{\{|x-y|_\infty<r\}},
\qquad P_1(S)=N.
\tag{JC7}
\]
对 JC6 中的外部状态，定义有限、非负的未归一化量
\[
\Theta_{D,r}(a,b,\zeta)=
\sum_{\substack{\gamma\subset E(D)\\\partial\gamma=B}}
 \tau^{|\gamma|}
 \mathbf1_{\mathcal A_R(S(\gamma,\zeta,a))}
 \frac{P_r(S(\gamma,\zeta,a))}{N(S(\gamma,\zeta,a))^2}.
\tag{JC8}
\]
有限实验里 \(\mathcal A_R\) 使用 JC2 的原临界常数和原 Gaussian；即使后来取 \(\beta<\beta_c\)，也不重选事件。把 JC6 的两个因子相乘，得到
\[
E_{Q_{\beta,H}}\!\left[\mathbf1_{\mathcal A_R}\frac{P_r}{N^2}\right]
=\frac{\sum_{a,b,\zeta}w_R(a)w_R(b)\tau^{|\zeta|}
                          \Theta_{D,r}(a,b,\zeta)}
 {V_{\beta,H}\mathcal P_H(\varnothing;\tau)} .
\tag{JC9}
\]
不兼容项为零。条件期望本身是 \(\Theta_{D,r}/\mathcal P_D(B;\tau)\)；JC9 中的分区函数取消来自**原外部边缘权**，不允许事先删去这个权或另取均匀边界源。也可以把 \(P_r\) 换成原 \(\mathcal K_R\)，核中仍为 \(G_c\)，不是 \(G_\beta\)。这是一条有限恒等式，不是已经估计了其右侧。

已付 NOM10–14 控制的是原 root 混合下的无条件局部矩。使用 NOM 的固定有限盒覆盖，在原事件 \(\mathcal A_R\) 上，其同样本插值保留
\[
\frac{P_r(S)}{N^2}
\le C\,N^{-p/(p-1)}X_{p,r}(S)^{1/(p-1)},\qquad
X_{p,r}=\sum_j|S\cap\widetilde B_j|^p,\quad p\ge2 .
\tag{JC10}
\]
之后使用 \(N>n_R\) 与无条件 \(E X_{p,r}\) 才产生 NOM 的费用。本段没有证明 JC8 在原外部权下的更强界，也没有证明一个对每个多源 \(B\)、每个外部连接分割都有效的条件占据定理。尤其不能直接把 NOM10 的 \(\lambda_R/R^3\) 强度或原两源 \(Q_k\) 的归一化搬入 JC6。

因此，局部条件化这条尝试并未填上“局部占据大且总质量偏小”的联合控制。需要额外付的是原外部权下、多源及外部合并共同存在时的 JC8 平均；并非再次选择一个更高的无条件矩阶数。这里也没有断言这类条件定理为假，只说明本段已有依据没有提供它。

## 4. 热近窗检查：短回路因子已属旧结果

本段曾考虑利用 odd 图的短 plaquette 进一步压低 NKA 的热积分。回读确认，这已经是 NKA10–11 的结论，不再计新。沿旧 \(\tau_u=e^{-u}\tau_c\)、\(\beta(u)=\operatorname{arctanh}\tau_u\)，原有限分量因子满足
\[
\begin{split}
\kappa_{H,u}(S)&=d_{\beta_c,H}(S)/d_{\beta(u),H}(S),\\
-\log\kappa_{H,u}(S)&=\int_0^u
\left(E_{H,v}^{\rm ev}|\eta|
      -E_{H\setminus S,v}^{\rm ev}|\eta|\right)\,dv .
\end{split}
\tag{JC11}
\]
这里 \(d_{\beta,H}(S)=\mathcal P_{H\setminus S}(\varnothing;\tanh\beta)/\mathcal P_H(\varnothing;\tanh\beta)\)。这是旧 NKA 的 even 图占据差，不是新响应公式。积分内的法各为相应图上 \(\tau_v^{|\eta|}\) 的零源奇图法。有限盒与无限体积的区分必须保留：本段没有把无限临界能量密度的形式求导变成可积定理。

对无限格点中的有限完整分量，令 \(m_S\) 为至少一个端点在 \(S\) 中的格边数；旧短回路估计已经给出
\[
\kappa_u(S)\le e^{-m_S\gamma(u)},\quad
m_S\ge3N,\quad
\gamma(u)=\frac14\log\frac{1+\tau_c^4}
                              {1+\tau_c^4e^{-4u}},
\quad
e^{-u(3N-M)}\kappa_u(S)\le e^{-3u-3\gamma(u)N}.
\tag{JC12}
\]
在 \(u\asymp n_R^{-1}\)、\(N\asymp n_R\) 这段未控制的联合区间，**JC12 明写出的上界**只是常数阶，因为 \(\gamma(u)/u\) 趋于有限正数。由此不能额外抽出一个趋零的尺度因子。这不声称该质量区间在原法下有正比例概率，也不声称实际 \(\kappa_u\) 有相同下界；实际删除响应可能更强，但本段没有支付它。

NKA12 的完整 RN、原方差比、\(\kappa\)、原临界交叉核和同一 \(\mathcal A_R\) 都继续保留。NKA15 的窗外尾贡献已经支付；不能把这个尾界用于真正未控制的近窗。将 JC9 用于辅助 \(\beta(u)\) 时，其外部权、源方差和多源分区函数也必须随同变化。

## 5. 一项原始文献核验，不是原均值新支付

本段直接读取 Duminil-Copin–Panis 的 [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)，核到 Theorem 1.8 和 Remark 1.9：三维临界 bubble 发散，且其截断 bubble 满足平方至少为常数乘 \(\log n\)。实际阅读包括 §1 与完整 Ising 证明 §2；未读完 §3 的 Griffiths–Simon/\(\varphi^4\) 推广，也未另读该文引用的所有祖先。

对于本稿的 Gaussian bubble，令 \(B_s^\square=\sum_{|z|_\infty\le s}G_c(z)^2\)。在 \(s\le R\) 时 \(\mathcal B_R\ge e^{-3/4}B_s^\square\)。故这项既有文献在本模型中确实给 \(\mathcal B_R\to\infty\)，并给 \(\mathcal B_R^2\ge c\log R\) 对充分大实数 \(R\) 成立。这里的直接核算只需取整数 \(\lfloor R/16\rfloor\)，没有假设临界幂律指数存在。

它可以解除 NOM 对“两条新旧显式费用之比趋零”所写的 \( \mathcal B_R\to\infty\) 条件；这是旧文献对一个条件后果的适用性核验，**不是 NOM 总费用有界，更不是原正响应或正第四振幅下界**。Bubble 是两点函数的平方和；本段没有由它推出 JC11 的形状删除响应下界、局部条件独立性或 JC8 的逆质量控制。

## 6. 极限顺序、实际来源范围和下一停点

JC4–9 只在有限 \(H\) 中完成条件展开，尚未声称全图 \(\zeta\) 在无限体积下具有 total-variation 极限。若以后证明对 \(H\) 一致的估计，应先按原外部权聚合回完整有限根记录的有界函数，再使用 NOM/NKA 已付的 complete-record 通道；固定 \(R,D,p,u>0\) 后先取自由盒极限，最后才处理 \(u\) 积分和全部实数 \(R\to\infty\)。不能把局部弱收敛自动升级为外部整图条件律的收敛。

本段新发生的实际阅读：NOM 主稿 390 LF 全文；NKA-v2 主稿 340 LF 全文（先 95–340，再补 1–94）；NCP 1–200/311 LF；NMT 1–170/596 LF；own ENTRY、input/problem、input/README 全文。旧闭环的真实作者/审者角色保持历史，未重新计票。MB 本段仅在旧 intake/freeze 中作关键词定位，不算重新全文读 MB。UMT/UG41、parent 后来导航的 strict-plane 与 cubic-shell 新主稿/闭环均未打开，不作为输入。

外部论文实际可见 HTML 读域为 0–429/696 行，涵盖 §1、§2 到 Remark 2.6；有重叠返回但该范围内没有缺页。Abs 页实际读取；错误的 v3 URL 只返回 DisabledError，不算读取。没有保存或归档整段外部论文 web-return；来源 freeze 仅记录 URL、版本及读域。

**本段停点：** 原局部条件律和不能省略的外部质量合并已核清，但没有新的联合上界。原一阶费用维持已闭合 NOM 的上界，NE7/NKA19 的一致常数仍 OPEN。后继若重开，应直接处理 JC8 的原加权多源条件平均，或 JC11 中超出已付短回路界的、与原分量几何共同保留的删除响应；无需再重算已付矩阶优化、RN 或温度窗外尾。

完整题目仍要求固定纯幂归一化、全实网格、全部实 Schwartz 混合矩、非 Gaussian、OS/cluster 与全部有限像 Möbius/SCT。此 checkpoint 没有缩减这些要求，不申请把未付条件改称已付结论，也不预签独审、parent 采用或出版。
