# 原 native 全阶局部占据与原核均值的阶数选择

2026-10-12 UTC；Ising 3.3.9。唯一新数学作者：/root/overlap_subdivision_review。本文在本人的 NBS 实际作者接收、GCL 指定审查交付和有限来源映射工作之后独立形成。作者冻结时本稿有 0 张完整审票；没有预选后继审者，parent 尚未采用本稿。旧主稿、审票、接收及来源均保持原字节。

## 1. 原事件上的新费用

本文将已闭合 OM 的原源齐次全阶矩，经过合法局部测试、原物理 pair 混合和有限 native 通过，用于同一原事件的随机逆平方核平均。与旧 NLA/NBS 的第四矩费用相比，新界减少了 bubble 的幂，代价是明确的对数。它是原均值的一项正向上界，没有证明 NE7 的一致常数。

模型与全部源保持原样：\(G_c\) 为题定三维最近邻、零场、临界无限自由态二点函数，每条 lattice edge 的耦合为原 \(\beta_c\)。对所有充分大实 \(R\)，
\[
\begin{gathered}
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad F_R=G_c*w_R,\quad
\lambda_R=F_R(0),\quad V_R=w_R^{\mathsf T}G_cw_R,\\
\mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G_c(z)^2\ge1,\quad
\ell_R=\lambda_R/\mathcal B_R,\quad n_R=b_0\ell_R,\quad
\chi_s=\sum_{|z|_\infty\le s}G_c(z).
\end{gathered}
\tag{NOM1}
\]
原 \(Q_R\) 先按 \(w_R(a)w_R(b)G_c(a-b)/V_R\) 抽有序物理 marks，再抽边界为 \(\{a\}\mathbin{\triangle}\{b\}\) 的原 sourced current。\(S\) 是含物理根的完整 odd-edge component，\(\xi\) 为完整内部奇边记录，\(N=|S|\ge1\)、\(M=|\xi|\)。重复 marks 保留，零奇边记录为 marked singleton；一般重复 marks 的记录仍可含非空偶图。

使用原已固定的 \(M_0,b_0,\eta_0>0\) 与同一事件：
\[
\begin{gathered}
\mathcal A_R=\left\{S\subset Q_{M_0R},\
                 \sum_{x\in S}w_R(x)>b_0\ell_R\right\},
\qquad Q_R(\mathcal A_R)\ge\eta_0,\\
P_r(S)=\sum_{x,y\in S}\mathbf1_{\{|x-y|_\infty<r\}},
\quad P_1(S)=N,\quad
\mathcal K_R(S)=\sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y),
\quad D_R=\frac{R^3\mathcal K_R(S)}{\lambda_RN^2}.
\end{gathered}
\tag{NOM2}
\]
所有点对有序，onsite 全保留。这里 \(P_r/N^2\) 只是原记录的函数，没有把物理 marks 改抽为均匀计数点对。原事件上 \(w_R\le1\) 给 \(N>n_R\)。

沿用 OM 的显式旧常数
\[
C_p=2^{1-p}d_{p-1},\qquad
d_j=(-1)^j(\operatorname{sech}^4)^{(2j)}(0),\qquad
(C_1,C_2,C_3,C_4,C_5)=(1,2,14,188,4016).
\]
令
\[
a_{p,R}=C_p^{1/(p-1)}
         \lambda_R^{1/(p-1)}n_R^{-p/(p-1)},\qquad
\mathfrak a_R=\inf_{p\in\mathbb N,\ p\ge2}a_{p,R},
\qquad L_R=1+\log\mathcal B_R .
\tag{NOM3}
\]
这个 infimum 只选择确定性估计参数，不依赖抽出的 current、marks 或事件。

本文证明存在同一个常数 \(C\)，只依赖原模型与原固定事件常数，对所有充分大实 \(R\) 及 \(1\le r\le2R\)，
\[
\boxed{\quad
E_{Q_R}\!\left[\mathbf1_{\mathcal A_R}\frac{P_r}{N^2}\right]
\le\min\{1,C\chi_{6r}\mathfrak a_R\},\qquad
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]
\le \frac{CR^3}{\lambda_R}
 \min\{n_R^{-1}+\mathcal B_R\mathfrak a_R,\sqrt{\mathfrak a_R}\}.
\quad}
\tag{NOM4}
\]
此外可以选择显式有限阶数，得到
\[
\boxed{\quad
\mathfrak a_R\le C\frac{\mathcal B_RL_R^2}{\lambda_R},\qquad
\mathcal F_R^{\log}=\frac{R^3\mathcal B_R^2L_R^2}{\lambda_R^2},
\quad
\mathcal U_R^{\log}=\frac{R^3\mathcal B_R^{1/2}L_R}{\lambda_R^{3/2}},
\qquad
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]
\le C\min\{\mathcal F_R^{\log},\mathcal U_R^{\log}\}.
\quad}
\tag{NOM5}
\]
这些不等式不添加关于 \(\mathcal B_R\) 或临界指数的假设。所谓严格尺度改进的条件与未付常数，见第 7 节。除以真实 \(Q_R(\mathcal A_R)\ge\eta_0\)，还给同一事件下的条件均值，成本至多 \(\eta_0^{-1}\)。

## 2. 先行归属和准确新增范围

有限原 \(Q_k\) 的全部矩及 \(H_{p,k}/F_k\) 源因子属于 Ising 3.3.5 的 OM；数学作者为该 unit 的 advance_current_occupation 与 root。OM 的全阶符号、删除比较和选锚输入，通过另立 OA 附注采用 AM59 的内部有限图证明。原 OM 的历史外部前提及旧条件状态不倒改；OM 的完整审查与实际作者接收已闭合。这里取完整 observed-space 谱帽不超过一的更窄合法应用范围，不借 source-active 压缩省略任何需要的谱条件。

AM59 的 marked-root 平均和非循环归纳、OM 的连通网络拆分、常数序列、平方根指数矩与各固定阶 UI 都保持旧归属。旧 OC3 的三阶常数 10 更强，不被一般 \(C_3=14\) 覆盖。本文不用 OM28 的重复标签公式另作推导，也不扩大其已明确的 \(r\ge2\) 使用域。

NLA 已在第四阶使用小局部测试率、原 pair 混合、有限 vacuum 分子比较和 native TV 通过，并给样本内第四矩插值。NBS 已支付旧 MMS 系数下的有限 dyadic 平方和。NKA 已证明完整 native RN、原随机 \(N^{-2}\) 热积分和窗外项。上述机制和独审都不是本稿新造。本文的新组合是：保留 OM 全阶源齐次链，获得原 native 的全阶局部分子界；证明插值中的几何常数对阶数一致；用 OM 的显式常数选择随确定 \(R\) 变化的一个有限阶，支付 NOM4–5。

本阶段没有新远端全库检索或全球首创主张。Parent 只给原 NE7/NKA19 目标、范围与已公开 OM 来源方向，未给本稿公式、证明或修补。作者没有向任何未来审者传形成步骤，也没有打开其他形成中稿。没有数学程序、枚举、模拟、CAS 或旧 checker；uv Python 仅用于文本、JSON、路径、时间和字节身份。

## 3. 合法小测试率下的全阶局部有限式

固定任意有限自由零场 pair ferromagnet，耦合有限非负，取整个有限图上的严格正源 \(w\)。写 \(G\)、\(F=Gw\)、\(V=w^{\mathsf T}Gw>0\)。原 \(Q_k\) 仍先以 \(w_aG_{ak}/F_k\) 选另一物理端点，再抽 sourced current 加独立 vacuum，取完整正支持并集的根分量 \(C\)。所有 \(F_k>0\)，而该 law 的定义不依赖下面的测试率。

已闭合 OM2/OA §3 在合法 \(q\) 下给
\[
E_{Q_k}\left(\sum_{i\in C}q_i\right)^p
\le \frac{C_p}{F_k}[(GD_q)^pF]_k,\qquad
D_q=\operatorname{diag}(q),\quad p=1,2,\ldots .
\tag{NOM6}
\]
这里保留整个 \([(GD_q)^pF]_k\)，不先用适配放松为 \(F_k\)。

对非空有限 \(D\) 定义
\[
\mathsf G_D=(G(i,j))_{i,j\in D},\quad
g_{k,D}=(G(k,i))_{i\in D},\quad F_D=(F_i)_{i\in D}.
\]
\(\mathsf G_D\) 是全图相关矩阵的限制，不是诱导图 \(D\) 自己的两点函数。选足够小的 \(\epsilon>0\)，使
\(\epsilon F_i\le w_i\) 对所有 \(i\in D\) 成立，并使
\(\epsilon\|\mathsf G_D\|_{\rm op}\le1\)。有限图严格正源保证其存在。取 \(q_i=\epsilon\mathbf1_D(i)\)，全 observed-space covariance 的非零块恰为 \(\epsilon\mathsf G_D\)，所以完整谱帽合法。

将此代入 NOM6，两侧精确同阶：
\[
[(GD_q)^pF]_k
=\epsilon^p g_{k,D}^{\mathsf T}\mathsf G_D^{\,p-1}F_D,\qquad
\boxed{\quad
E_{Q_k}|C\cap D|^p
\le \frac{C_p}{F_k}
g_{k,D}^{\mathsf T}\mathsf G_D^{\,p-1}F_D .
\quad}
\tag{NOM7}
\]
小测试率先合法选择，再精确消去。原 \(w\)、\(Q_k\)、source endpoint mixture、current 耦合及完整根分量没有变化。根可在 \(D\) 外；此时 \(q_k=0\)，这是 OM 明确允许的原范围。没有把测试率解释为更换实际观察实验。若 \(D=\varnothing\)，两边直接取零，另行处理。

按原有序 pair 实验的根概率 \(w_kF_k/V\) 混合。原 source 给
\(\sum_kw_kg_{k,D}=F_D\)，因此
\[
\boxed{\quad
E_{\mathcal Q}|C\cap D|^p
\le \mathfrak m_p(D):=
\frac{C_p}{V}F_D^{\mathsf T}\mathsf G_D^{\,p-1}F_D .
\quad}
\tag{NOM8}
\]
\(\mathcal Q\) 是原 source-plus-vacuum 有序 pair 混合法。此处先完成真实混合，再作后续上界；没有丢掉 root 分母、使用计数根，或将 source 改为局部 source。

令 \(L_D=\max_{i\in D}\sum_{j\in D}G(i,j)\)、\(F_*=\max_{i\in D}F_i\)。矩阵逐项非负给
\[
\mathfrak m_p(D)\le
\frac{C_pF_*^2}{V}|D|L_D^{p-1}.
\tag{NOM9}
\]
这是 \(p-1\) 次非负 row-sum 估计；其额外乘数为一，不随 \(p\) 增长。重复指标、重复 marks、正偶数流和 singleton 从 OM 中完整继承。

## 4. 固定尺度的原 native 通过

固定实 \(R\)、整数 \(p\ge1\) 与有限 \(D\)。在自由外盒 \(H\) 内仅把原 Gaussian 限制为 \(w_R|_H>0\)。使用该盒自身的 \(G_H,F_{R,H},V_{R,H}\)，令 \(S_H\) 为原 sourced current 的完整 odd 分量。同一实验独立加 vacuum 后的正支持并集根分量 \(C_H\) 满足 \(S_H\subseteq C_H\)。

包含关系只用于非负局部分子：
\[
E_{Q_{R,H}}|S_H\cap D|^p
\le E_{\mathcal Q_{R,H}}|C_H\cap D|^p
\le\mathfrak m_{p,R,H}(D).
\]
取 \(H\) 最终包含 \(D\)。原完整 marked native 记录的 TV 通过是已采用 NKA/NLA 的合同；\(|S_H\cap D|^p\le |D|^p\) 是确定有界测试，所以其期望真实收敛。右侧只含固定有限矩阵与固定可和源；\(G_H|_D\)、\(F_{R,H}|_D\) 和 \(V_{R,H}\) 各自收敛到原量。

用旧 \(F_R\le\lambda_R\)、\(V_R\ge cR^3\lambda_R\)，得到
\[
\boxed{\quad
E_{Q_R}|S\cap D|^p
\le \frac{C_p}{V_R}
 F_{R,D}^{\mathsf T}\mathsf G_{c,D}^{\,p-1}F_{R,D}
\le C_0 C_p\frac{\lambda_R}{R^3}|D|
 \left(\max_{i\in D}\sum_{j\in D}G_c(i-j)\right)^{p-1}.
\quad}
\tag{NOM10}
\]
\(C_0\) 与 \(p,D,R\) 无关。辅助 vacuum 没有进入最终 law，也没有把 \(|C_H|\) 放进原 \(N^{-2}\)。不需要构造无限 augmented density、全阶全局 UI 或对 \(p,D,R\) 一致的 TV。

对每个固定 \(u>0\)，NKA 已闭合的原辅助 native 法也允许同一论证；其矩阵式必须完整换为该 law 自己的 \(G_u,F_{R,u},V_{R,u}\)。本文的实际均值改进直接在临界 \(Q_R\) 下证明，不将亚临界矩擅自写成临界核或原物理 marks 的同一先验。

## 5. 同一样本的全阶点对插值

沿用 NLA 的确定分块。对 \(1\le r\le2R\) 取 \(m=\lceil r\rceil\)，
\[
B_j=mj+\{0,\ldots,m-1\}^3,\quad
\widetilde B_j=mj+\{-m,\ldots,2m-1\}^3,\quad
\mathcal J_{R,m}=\{j:B_j\cap Q_{M_0R}\ne\varnothing\}.
\]
令 \(a_j=|S\cap\widetilde B_j|\)、\(X_{p,r}=\sum_{j\in\mathcal J_{R,m}}a_j^p\)。
每个点属于至多 27 个扩大盒。扩大盒内点差小于 \(3m\le6r\)，其 row sum 至多 \(\chi_{6r}\)。又
\(\#\mathcal J_{R,m}\,|\widetilde B_j|\le C_{M_0}R^3\)，因为 \(m\le2R+1\le3R\)。
逐盒使用 NOM10 后只求有限和，得到
\[
E_{Q_R}X_{p,r}\le C_1 C_p\lambda_R\chi_{6r}^{p-1},
\tag{NOM11}
\]
其中 \(C_1\) 同时对所有整数 \(p\ge1\) 一致。没有将临界全空间的 \(\sum_x F_R(x)^2\) 当作有限。

在同一个 realized \(S\) 上，若 \(\mathcal A_R\) 发生，则
\[
\begin{aligned}
P_r(S)&\le\sum_{j\in\mathcal J_{R,m}}a_j^2\\
&\le
\left(\sum_j a_j\right)^{(p-2)/(p-1)}
\left(\sum_j a_j^p\right)^{1/(p-1)}
\le(27N)^{(p-2)/(p-1)}X_{p,r}^{1/(p-1)} .
\end{aligned}
\tag{NOM12}
\]
对 \(p>2\)，这是指数 \((p-1)/(p-2)\) 与 \(p-1\) 的 Hölder；\(p=2\) 时中间式直接为 \(\sum a_j^2=X_{2,r}\)，不使用无意义的 \(0^0\)。事件上点对的第一个点在某个 \(B_j\) 内，距离小于 \(r\) 的第二个点在对应扩大盒内，所以第一行保留全部有序点对。

先除以同一个随机 \(N^2\)，再在原事件上用 \(N>n_R\)，最后才取原期望和 Jensen：
\[
\begin{aligned}
E_{Q_R}\!\left[\mathbf1_{\mathcal A_R}\frac{P_r}{N^2}\right]
&\le27^{(p-2)/(p-1)}n_R^{-p/(p-1)}
 E_{Q_R}X_{p,r}^{1/(p-1)}\\
&\le27^{(p-2)/(p-1)}
 (C_1C_p)^{1/(p-1)}
 \lambda_R^{1/(p-1)}n_R^{-p/(p-1)}\chi_{6r}.
\end{aligned}
\tag{NOM13}
\]
几何乘数满足 \(27^{(p-2)/(p-1)}\le27\) 和
\(C_1^{1/(p-1)}\le\max(1,C_1)\)，故一个与 \(p\) 无关的常数给
\[
E_{Q_R}\!\left[\mathbf1_{\mathcal A_R}\frac{P_r}{N^2}\right]
\le \min\{1,Ca_{p,R}\chi_{6r}\}\quad\hbox{对每个 }p\ge2.
\tag{NOM14}
\]
取确定性 infimum 即得 NOM4 的点对式。没有假定质量与局部占据独立，没有对条件 current 重新施加 OM，也没有用 \(E N\) 替换分母。

## 6. 显式常数允许选择随实尺度变化的有限阶数

这里只使用 OM18 已证明的普通标量正项级数：
\[
\sum_{p\ge1}\frac{C_p\eta^{2p}}{(2p)!}
=\frac{\tan^2(\eta/\sqrt2)}3
  -\frac43\log\cos(\eta/\sqrt2),
\qquad 0\le\eta<\pi/\sqrt2 .
\tag{NOM15}
\]
这是旧 \(C_p\) 的系数身份，不是从一个实际质量分布的上界反推其常数，也不是观察时间的 Taylor 级数。

在 \(\eta=1\) 处，记右侧有限正数为 \(K_{\rm sc}\)。非负系数给
\(C_p\le K_{\rm sc}(2p)!\)。对 \(p\ge2\)，
\((2p)!\le(2p)^{2p}\)、\(p\le2^{p-1}\)，因而
\[
C_p^{1/(p-1)}
\le \max(1,K_{\rm sc})(2p)^{2p/(p-1)}
\le64\max(1,K_{\rm sc})p^2 .
\tag{NOM16}
\]
这些均为解析不等式，不需要计算任何高阶系数。

令 \(\log^+x=\max(0,\log x)\)，并取
\[
p_R=2+\left\lceil\log^+(\lambda_R/n_R)\right\rceil .
\tag{NOM17}
\]
它对每个实 \(R\) 是一个有限整数。写 \(y=\log^+(\lambda_R/n_R)\)，则
\(p_R\le y+3\) 且 \((\lambda_R/n_R)^{1/(p_R-1)}\le e\)；
当比值小于一时后一项直接不超过一。由 NOM16，
\[
\mathfrak a_R\le a_{p_R,R}
\le\frac{C}{n_R}[1+\log^+(\lambda_R/n_R)]^2
\le C\frac{\mathcal B_R(1+\log\mathcal B_R)^2}{\lambda_R}.
\tag{NOM18}
\]
最后仅用 \(\lambda_R/n_R=\mathcal B_R/b_0\)、\(\mathcal B_R\ge1\)，其中 \(b_0\) 固定。

极限次序没有被这一选择改变：先固定任意实 \(R\)、有限 \(D\) 与有限整数 \(p\)，完成真实自由盒通过；再在已经构造的原 \(Q_R\) 上证明对每个 \(p\) 的不等式；最后选择确定的 \(p_R\) 或取 infimum。没有把 \(p\to\infty\) 与盒极限交换，也没有要求有限盒中存在一个同时对所有 \(R,D\) 合法的统一正测试率。使用 ceiling 不会把 \(R\) 限制为整数或子序列。

## 7. 原核一阶均值、onsite 与实际尺度改进

NBS7、11、12 的已付 MMS 系数和有限平方和给
\[
\mathcal K_R(S)\le
N+27\sum_{j=0}^{J_R}2^{-3j}\chi_{2^{j+1}}P_{2^{j+1}}(S),
\qquad
\sum_{j=0}^{J_R}2^{-3j}\chi_{12\cdot2^j}^2\le C\mathcal B_R,
\quad J_R=\max\{j\ge0:2^j<R\}.
\tag{NOM19}
\]
这里只重用已审 NBS 的确定性估计；MMS 的正确 primary 定位按 NBS 最终票及本人实际接收采用 ADC v4 §5.1、Proposition 5.1、(5.4)，不倒改旧主稿的段号。

NOM14 在每个所需半径 \(2^{j+1}\le2R\) 合法。保留原 onsite 的 \(N\)，再除以随机 \(N^2\)，得到
\[
E_{Q_R}\!\left[\mathbf1_{\mathcal A_R}\frac{\mathcal K_R}{N^2}\right]
\le n_R^{-1}+Ca_{p,R}\mathcal B_R .
\tag{NOM20}
\]
对所有 \(p\) 取 infimum 后，第一项仍显式保留为 \(n_R^{-1}\)。

另一方面，旧红外包络 \(G_c(z)\le C/(1+|z|_\infty)\)、
\(\chi_{6r}\le Cr^2\)，以及 NOM14 的 cap \(P_r/N^2\le1\) 给
\[
\begin{aligned}
E_{Q_R}\!\left[\mathbf1_{\mathcal A_R}\frac{\mathcal K_R}{N^2}\right]
&\le C\left[
\min(1,Ca_{p,R})
+\sum_{j\ge0}2^{-j}\min(1,Ca_{p,R}2^{2j})\right]\\
&\le C\sqrt{a_{p,R}} .
\end{aligned}
\tag{NOM21}
\]
第一项使用 \(P_1=N\) 和固定有限的 \(\chi_6\)，仍是 onsite。若 \(a_{p,R}\ge1\)，几何和有固定上界；若 \(0<a_{p,R}<1\)，在 \(2^j\le a_{p,R}^{-1/2}\) 与其补集处分开，前段为 \(Ca_{p,R}\sum 2^j\le C\sqrt{a_{p,R}}\)，后段为 \(C\sum2^{-j}\le C\sqrt{a_{p,R}}\)。此处延长为无限几何级数只增大非负上界。常数不依赖 \(p\)。

分别对 NOM20、21 取 infimum，再乘回原 \(R^3/\lambda_R\)，得到 NOM4 的原均值式。代 NOM18，利用 \(\mathcal B_R,L_R\ge1\) 吸收显式 onsite 成本
\(R^3/(\lambda_R n_R)=b_0^{-1}R^3\mathcal B_R/\lambda_R^2\)，即得 NOM5。

与旧已付
\(\mathcal F_R=R^3\mathcal B_R^{7/3}/\lambda_R^2\) 和
\(\mathcal U_R=R^3\mathcal B_R^{2/3}/\lambda_R^{3/2}\) 的比值准确为
\[
\frac{\mathcal F_R^{\log}}{\mathcal F_R}
=\frac{L_R^2}{\mathcal B_R^{1/3}},\qquad
\frac{\mathcal U_R^{\log}}{\mathcal U_R}
=\frac{L_R}{\mathcal B_R^{1/6}},\qquad
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]
\le C\min\{\mathcal F_R,\mathcal U_R,
           \mathcal F_R^{\log},\mathcal U_R^{\log}\}.
\tag{NOM22}
\]
最后一式直接与旧 NBS/NLA 已付界合并。沿任意满足 \(\mathcal B_R\to\infty\) 的实尺度子族，两个显示比值均趋零，因此新的两费用最小值相对旧两费用最小值也趋零。本文没有另证真实三维 \(\mathcal B_R\to\infty\)，更没有将此条件当作 NOM4–5 的前提。若该量有界，NOM4–5 仍成立，只是不据此宣称一个发散的改善因子。

原点对式还给：设 \(s_R^\log=\sqrt{\lambda_R/\mathcal B_R}/L_R\)，则对 \(1\le r\le2R\)，
\[
E_{Q_R}\!\left[\mathbf1_{\mathcal A_R}\frac{P_r}{N^2}\right]
\le\min\{1,C(r/s_R^\log)^2\}.
\tag{NOM23}
\]
旧 \(\mathcal B_R\le C\sqrt{\lambda_R}\)、\(\lambda_R\ge cR\) 保证
\(s_R^\log\ge c\lambda_R^{1/4}/(1+\log\lambda_R)\to\infty\)，而
\(\lambda_R\le CR^2,\mathcal B_R\ge1\) 给 \(s_R^\log\le CR\)。
所以确定 \(r_R=o(s_R^\log)\)、\(r_R\ge1\) 时，上述原同事件的平均密集度趋零。它仍是计数函数的期望，不是物理 marks 的条件分布定理。

## 8. 原 NKA19 近窗与完整 RN 因子

为明确 law，仍令
\(\beta(u)=\operatorname{arctanh}(e^{-u}\tanh\beta_c)\)；
\(Q_{R,u}\)、\(F_{R,u}\)、\(V_{R,u}\) 属该逆温下完整原 Gaussian 实验。
对有限 \(S\)，令 \(\mathcal I(S)\) 包含至少一个端点在 \(S\) 的全部 lattice edges，
\[
d_\beta(S)=(\cosh\beta)^{|\mathcal I(S)|}
 E_{\mu_\beta^{\rm free}}
 \exp\!\left[-\beta\sum_{xy\in\mathcal I(S)}\sigma_x\sigma_y\right],
\qquad
\kappa_u(S)=d_{\beta_c}(S)/d_{\beta(u)}(S).
\]
这是旧有限局部可观测量的定义，没有无限 partition quotient。已审 NKA9、12 在完整记录上给
\[
\frac{dQ_R}{dQ_{R,u}}(a,b,S,\xi)
=\frac{V_{R,u}}{V_R}e^{uM}\kappa_u(S),\qquad
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]
=\frac{9R^3}{\lambda_RV_R}
\int_0^\infty uV_{R,u}
E_{Q_{R,u}}\!\left[
\mathbf1_{\mathcal A_R}\mathcal K_R(S)
e^{-u(3N-M)}\kappa_u(S)\right]du .
\tag{NOM24}
\]
它来自原 \(N^{-2}=9\int_0^\infty ue^{-3uN}\,du\) 与完整 RN。积分中事件阈值、核 \(G_c\)、原 \(\lambda_R,n_R\) 全为临界原量；\(Q_{R,u}\) 自己的物理 pair prior 及 \(V_{R,u}\) 不省略。

固定 \(a>0\)，旧窗口 \(u_R^{(a)}=(a+4)\log R/(3n_R)\) 不变。将 NOM24 的积分限到 \(0<u<u_R^{(a)}\) 定义同一个 \(\mathscr J_R^{\rm near}\)。非负性与本稿新均值界给
\[
\boxed{\quad
0\le\frac{9R^3}{\lambda_RV_R}\mathscr J_R^{\rm near}
\le C\min\{\mathcal F_R,\mathcal U_R,
           \mathcal F_R^{\log},\mathcal U_R^{\log}\}.
\quad}
\tag{NOM25}
\]
窗外仍是旧已付 \(O_a(R^{-a})\)。这里的新右侧来自 NOM6–21 的实际有限矩、原 native 通过及同样本估计；没有把纯等价重写计为新的费用支付。本文也没有在这些右侧之外再证明 \(\kappa_u\) 与原质量、局部占据的额外联合增益。

## 9. 未付项、实际阅读及冻结边界

NOM4–5 支付的是带明确尺度费用的原一阶均值，不是原 NE7 一致常数。原 NKA19 的一致近窗常数、原规范化第四振幅正下界，以及 input/problem.md 的完整目标均仍 OPEN。没有将一个上界尺度的性质当成原均值的下界或反例，也没有开启另一个静态 cut 费用障碍论证。

完整 Gaussian 是当前路线固定探针。原题仍要求固定纯幂归一化、全部实 mesh、全部实 Schwartz 混合矩、唯一非 Gaussian \(\mathcal S'\) 场、OS／cluster、光滑分离核和完整有限像 Möbius／SCT。本文没有改变这些量词。

下列是本阶段本人的真实读深；配套 author-freeze 给全部五身份与保护集合。原作者、审者、parent 的源账不会自动转为本人的新阅读。

| 来源 | 精确 Git blob | 本阶段阅读与使用 |
|---|---|---|
| OM 原主稿，固定 bf341866 | 453bb1a9849a4697717470f5b80b214584a3deb8 | 先前已本人全文读 732 LF；本阶段新读 1–220、340–455，采用 OM2/17 的完整 \(H_{p,k}/F_k\) 与 OM18 系数级数。不是本阶段新全文。 |
| OM 完整审票 | f5421a282fc618dfeedcb1967af6c61d3d0ad188 | 先前本人已全文读 377 LF，本阶段复用同一旧完整票，未重称新全文或新独审。 |
| OM 实际作者接收 | f1378b74cc9ac5a3f8aeada80063a906e81f48eb | 本阶段新全文 156 LF；完整接收、谱帽兼容域、原 law、OM28 使用域和真实角色。 |
| OA 前提采用附注 | 8d0cb20cb517c0cd73184615addf13ec83e37b85 | 本阶段新全文 146 LF；原 OM 全阶前提用 AM59 内部证明支付的准确范围。 |
| AM59 主稿／两完整票／intake | 46c8717eda97e0b68b39a30870c454fee9cbeb36 / 59fd8cd1be681e6952b6a29482f25beafc605b04 / c3226d697123b448782c429ec612cb25ec91e650 / 22fafc07e360dbcef493ad87e4fffbb198c94de9 | 341／158／200／158 LF 均在 GCL 指定前本人实际全文读过；本阶段复用，不增加票或新全文。 |
| AM59 source | 1e0763bcc81f4e29c03809c81d4e392d62941efd | GCL 审查阶段本人全文读 266 LF；本阶段仅复用身份与原源责任，不继承其祖先阅读。 |
| NLA 旧主稿 | 018c5a34bb1233ad2653db6148e46eaf0c5826d5 | 本阶段新全文 1–210、211–386；原事件、局部测试和通过、分块、原随机分母与旧费用。 |
| NBS 旧主稿 | 1c8daa0310d0975e3e34ff39c5711f098faf5790 | 自己已闭合旧作者全文；本阶段新读 1–175，并在主稿自读中复核 75–180，采用旧 MMS 和有限 dyadic 平方和。后续引用的旧费用及 RN 桥梁亦由本人此前完整自读并实际接收的原链承载。 |
| NBS 最终票／delivery／实际接受 | 0b83745d1f8a17c2077e7fb5a59b2d05c043e5b8 / e5fdf9fb3fd85198a085f7e097cef2f4fd5dbd2e / dd7394c55fb9597a618a4aee60cbc8dbe4171cc0 | 本阶段开始前已本人全文读 402／103／124 LF 并真实接收；此次身份复用，不重计票。MMS locator 采用 §5.1 澄清。 |
| NKA-v2 旧主稿 | bf702e69f0b7d4ea26a3446945ce555c4b6c69cb | 本阶段新读 95–259／340 LF；原局部因子、完整 RN、原核积分和既有窗外支付。不是新全文。 |
| NCP 旧主稿 | 927ae2636b0ccf5376c764bfde22bc1b9783519c | 本阶段仅新读 75–180／311 LF；核 NCP10 二阶逆质量的分母为 \(\lambda_R\)，未据此宣称另一项免费改进；不是本文新证明输入。 |

OM/OA 的其他 source/freezes 及本 unit 旧保护文件在本阶段只作身份与已采用角色定位；不重称本人全文阅读。没有新读外部 CJN、Shlosman、MMS 原论文或 ADC 全文。PG/GCL 的 Gram-law 定理不是本稿数学前提，不能把该 \(\Pi_0\) 质量结果移入原 native。

新主稿完成后须本人逐段全文自读，另作来源、形成和实际自读 freeze，再交完整精确身份；后继审者只能在该冻结后由 parent 指定。当前只有作者的解析证明，没有预签任何审票、真实作者接收、parent 采用或出版。只写新的 scratch 文件，不改 repo、remote、其他 unit、共享文件、所有旧稿或 AGENTS2。
