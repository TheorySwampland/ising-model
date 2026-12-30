# 原接受相互作用的逐点删域响应

日期：2026-10-08（Asia/Shanghai），第十二批。作者：accepted_geometry。
固定原三维临界零场自由态、完整 Gaussian 源和全部实格距的题面；其他 unit 只读且地位平等。
基础文件和本次读取范围固定在 main 提交
[c371505fb782c56d8dc9994101c4b30b297c3179](https://github.com/TheorySwampland/ising-model/tree/c371505fb782c56d8dc9994101c4b30b297c3179)；
逐文件 blob、来源认证范围及有限检查见 [来源记录](../input/accepted-domain-source.json)。

本稿给三个有限、可接续的结论。

1. 正耦合单调改变时，任意有限自旋边缘的全变差由同一边缘内的两点函数差控制，常数为锐的 \(1/2\)。其证明只用有限 FK 耦合，在下文自含重建。
2. 完整分量的 \(\log W_H(K,L)\) 可精确逐顶点展开；除直接跨边的 \(\log\cosh\) 成本外，只剩至多六个邻点的偶多项式在真实逐步删域中的损失。上项由实际两点删域差控制，保留原 Green 乘积上界会丢失的环境信息。
3. defect 同行的精确 clock 删除式改写成实际删边降幅后，得到常数一的累计配对平方预算；四源相同时为 \(\sum_k(d_kV)^2\le(Q_{\rm initial}-Q_{\rm final})/3\)。

这些结论没有证明原接受次概率下的高分支总成本足够小。特别是，局部展开的相关函数属于部分耗尽域，第二分量却仍按最终删域 \(H\setminus K\) 的原源律抽取。下文不交换这两个实验。还保留了有限图反例：条件互信息可以为零而 \(\log W>0\)，增加域内通道可以降低真实删域响应，高分支条件本身也没有逐记录的小相互作用界。

## 1. 固定概率律与新局部量的范围

沿用已独审的 [PR1–PR11](positive-response-transfer.md) 和
[AI1–AI39](accepted-interaction-response.md)。有限简单图 H、有限非负耦合 \(J_e\)、自由边界、零外场；令
\[
 Z_0(D)=2^{-|D|}\sum_{\sigma_D}
     \exp\!\left(\sum_{e\in E(D)}J_e\sigma_{e_-}\sigma_{e_+}\right).
\tag{AD1}
\]
孤立顶点对 \(Z_0\) 的贡献为一。删除顶点总是删除其全部邻边。
对同一个非零非负源 \(w\)，写
\[
 F_x=\sum_aw_aG_H(x,a),\quad
 V=\sum_xw_xF_x,\quad
 \nu(x)=w_xF_x/V.
\tag{AD2}
\]
\(Q_H^x\) 保留原 partner 权重 \(w_aG_H(x,a)/F_x\)，抽源为
\((x\triangle a,\varnothing)\) 的两条 current，并取含 x 的完整并集分量；
\(Q_H=\sum_x\nu(x)Q_H^x\)。只在 \(F_x>0\) 使用根 x。

不相交的两个完整顶点分量 K,L 给
\[
 W_H(K,L)=
 \frac{Z_0(H)Z_0(H\setminus(K\cup L))}
      {Z_0(H\setminus K)Z_0(H\setminus L)}.
\tag{AD3}
\]
对任意允许的原根对概率 \(\rho\)，实际接受次概率及成本为
\[
 \mu_\rho=\mathbf1_{\{K\cap L=\varnothing\}}W_H(K,L)^2P_\rho,
 \qquad
 J_\rho=\int\log W_H(K,L)\,d\mu_\rho,
\tag{AD4}
\]
其中 \(P_\rho=\rho(x,y)Q_H^x(K)Q_H^y(L)\)。
它也由同源顺序实验产生：抽 K 后以
\(F_y^{H\setminus K}/F_y\) 接受，再按 \(Q_{H\setminus K}^y\) 抽 L。
被删根或剩余零势通道贡献零。

以下的确定图公式对任意不相交 K,L 成立，不要求它们连通；应用到 AD4 时仍保留实际完整分量。引入的有限 FK 耦合只用于证明确定相关函数不等式，不将 current 分量替换成 FK 分量。

## 2. 有限自旋边缘的两点差控制

### 2.1 定理

在同一有限顶点集上取两组零场铁磁耦合
\(0\le J'_e\le J_e<\infty\)。允许零耦合，因此删域可在保留被删顶点为孤立点的共同空间上处理。令 \(\mu_J^A\) 为有限顶点集合 A 上的自旋边缘，采用
\(\|P-Q\|_{\rm TV}=\sup_B|P(B)-Q(B)|\)。则
\[
 \boxed{\quad
 \|\mu_J^A-\mu_{J'}^A\|_{\rm TV}
 \le\frac12\sum_{\{a,b\}\subset A}
       [G_J(a,b)-G_{J'}(a,b)].
 \quad}
\tag{AD5}
\]
求和是不同顶点的无序对。右边也可与一取最小值。对任何有界 A-局部函数 f，
\[
 |\mathbb E_Jf-\mathbb E_{J'}f|
 \le\frac{\operatorname{osc}(f)}2
       \sum_{\{a,b\}\subset A}[G_J(a,b)-G_{J'}(a,b)].
\tag{AD6}
\]
特别地，对偶集合 \(B\subset A\)，
\[
 \boxed{\quad
 0\le G_J(B)-G_{J'}(B)
 \le\sum_{\{a,b\}\subset B}
       [G_J(a,b)-G_{J'}(a,b)],
 \quad G_J(B)=\mathbb E_J\prod_{b\in B}\sigma_b.
 \quad}
\tag{AD7}
\]
重复自旋先按奇数重数化成集合 B；空集合差为零，奇集合两边零场矩均为零。

AD5–AD7 不要求平移对称或临界性，不适用于一般有符号场、非单调耦合改变，亦不比较不同规范的标度场。

### 2.2 自含有限证明

写 \(p_e=1-e^{-2J_e}\)。恒等式
\[
 e^{J_e\sigma_u\sigma_v}
 =e^{J_e}\big[(1-p_e)+p_e\mathbf1_{\{\sigma_u=\sigma_v\}}\big]
\tag{AD8}
\]
给标准 Edwards–Sokal 联合表示：边集 \(\omega\) 的边缘正比于
\(\prod_ep_e^{\omega_e}(1-p_e)^{1-\omega_e}2^{k(\omega)}\)；
给定边集，每个连通分量独立取均匀的正、负自旋。这里采用
\(p=1-e^{-2J}\)，已计入 Ising 与二态 Potts 的耦合系数差。

给定其他边，某边打开的条件概率为
\[
 \begin{cases}
 p_e,&\text{两端已由其他开边连通},\\
 p_e/(2-p_e),&\text{否则}.
 \end{cases}
\tag{AD9}
\]
它在 \(p_e\) 及其他边的连通关系上均递增。对两套单边热浴链共用更新边和均匀随机数，从有序初态出发便保持
\(\omega'\subset\omega\)。有限正参数下取平稳联合分布得到单调耦合；零参数由有限概率的连续性传递。这个证明没有对 current support 使用 FKG。

给定耦合的一对边集，设其在 A 上诱导的分区为
\(\mathcal P'\preceq\mathcal P\)，分区块数分别为 \(r'\ge r\)，
\(m=r'-r\)。细分区的自旋 law 均匀分布在 \(2^{r'}\) 个兼容赋值上；
粗分区的 \(2^r\) 个兼容赋值构成其子集。因此二者的条件全变差恰为
\[
       1-2^{-m}\le m/2.
\tag{AD10}
\]
每次合并至少产生一个新连通顶点对，所以
\[
 m\le
 \sum_{\{a,b\}\subset A}
  [\mathbf1_{\{a\leftrightarrow b\text{ in }\omega\}}
   -\mathbf1_{\{a\leftrightarrow b\text{ in }\omega'\}}].
\tag{AD11}
\]
在共同 FK 耦合上对条件全变差取期望，使用混合下的凸性以及
\(G_J(a,b)=\phi_J(a\leftrightarrow b)\)，便得 AD5。
AD6 是有界函数与全变差的对偶界。

另一个直接证明给出 AD7 的符号和所用小集合：给定 FK 分区，
\(G_J(B)\) 的被积函数是“每个分区块含偶数个 B 点”的指标。
该指标在合并分区块时递增；一旦发生 \(0\to1\)，至少有一对 B 点新连通。
因此其指标差被 AD11 在 B 上的右边控制。取期望得 AD7。

常数 \(1/2\) 是锐的：两点图从零耦合加到 \(J>0\) 时，
\(\|\mu_J-\mu_0\|_{\rm TV}=\tfrac12\tanh J\)，而唯一两点差为 \(\tanh J\)。

本段结构归属标准有限 FK/Edwards–Sokal 表示；新用途是本稿的删域局部响应。
原始出处为 Edwards–Sokal, *Phys. Rev. D* 38 (1988), 2009–2012,
[DOI 10.1103/PhysRevD.38.2009](https://doi.org/10.1103/PhysRevD.38.2009)。
实际一级原文读取及未成功取得的截图范围如实记入来源表；AD8–AD11 已给所需全部有限证明，不以未读论文的结论填充推导。

## 3. 逐顶点插入的精确相互作用

取 K 的任意顺序 \(\pi=(v_1,\ldots,v_m)\)，并令
\[
 D_i=H\setminus\{v_1,\ldots,v_i\},\quad
 E_i=D_i,\quad
 N_i=\{a\in E_i:\{v_i,a\}\in E(H)\},\quad
 t_{ia}=\tanh J_{v_ia}.
\tag{AD12}
\]
这里 \(D_0=H\)，在第 i 项把 \(v_i\) 插回 E_i。
定义至多 \(|N_i|\) 个邻点上的偶多项式期望
\[
 S_i(B)=
 \sum_{\substack{A\subset N_i\\|A|\ {\rm even}}}
       \left(\prod_{a\in A}t_{ia}\right)G_B(A).
\tag{AD13}
\]
当 B 缺少某个 \(a\in N_i\) 时，将该 a 保留为独立孤立自旋以解释矩。
因为 A 是无重复集合，包含被删点的非空单点因子使矩为零。
于是 AD13 在 \(B=E_i\setminus L\) 时恰等于只取仍存邻点的多项式。
空集合项为一，因此 \(S_i(B)\ge1\)。

对 \(v_i\) 的自旋求和并除以二，直接得
\[
 \frac{Z_0(E_i\cup\{v_i\})}{Z_0(E_i)}
 =\prod_{a\in N_i}\cosh J_{v_ia}\ S_i(E_i).
\tag{AD14}
\]
在删除 L 后作同样操作，沿 K 的顺序望远镜相消：
\[
 \boxed{\quad
 \log W_H(K,L)=
 \sum_{e\in E(K,L)}\log\cosh J_e+
 \sum_{i=1}^m
        \log\frac{S_i(E_i)}{S_i(E_i\setminus L)}.
 \quad}
\tag{AD15}
\]
每条 K–L 边只在其 K 端被插入时出现一次。每个对数比非负，因
AD7 逐项适用于 AD13。该推导同时独立给出 \(W\ge1\) 及
AI6 的直接接触下界。

AD15 没有以 GKS 的三阶响应单调性替换任何项。不同 i 的 E_i 确实不同；
其有序性只是顶点逐步删除，没有宣称某个删域差本身随 i 单调。

### 3.1 两点删域差的上界

记
\[
 \Delta_i^L(a,b)=G_{E_i}(a,b)-G_{E_i\setminus L}(a,b)\ge0,
\tag{AD16}
\]
仍对被删端点使用孤立点约定。由 AD7，
\[
 0\le S_i(E_i)-S_i(E_i\setminus L)
 \le\sum_{\{a,b\}\subset N_i}c_i(a,b)\Delta_i^L(a,b)=:\mathsf B_i,
\tag{AD17}
\]
其中系数完全局部，准确等于
\[
 \begin{split}
 c_i(a,b)
 &=t_{ia}t_{ib}
  \sum_{\substack{C\subset N_i\setminus\{a,b\}\\|C|\ {\rm even}}}
      \prod_{c\in C}t_{ic}\\
 &=\frac{t_{ia}t_{ib}}2
  \left[
    \prod_{c\ne a,b}(1+t_{ic})+
    \prod_{c\ne a,b}(1-t_{ic})
  \right].
 \end{split}
\tag{AD18}
\]
于是一个新的确定成本为
\[
 \begin{split}
 \mathsf C_H^\pi(K,L)
 &=\sum_{i=1}^{|K|}
       \log\!\left(1+
         \frac{\mathsf B_i}{S_i(E_i\setminus L)}\right),\\
 \log W_H(K,L)
 &\le\sum_{e\in E(K,L)}\log\cosh J_e+\mathsf C_H^\pi(K,L).
 \end{split}
\tag{AD19}
\]
这保留两点函数的真正相减。若 H 最大度六、\(0\le t_e\le q=13/50\)，则
\[
 c_i(a,b)\le
 q^2(1+6q^2+q^4)=:c_q<0.096,
\tag{AD20}
\]
因为其他邻点最多四个。进一步
\[
 \mathsf C_H^\pi(K,L)
 \le c_q\sum_{i=1}^{|K|}
               \sum_{\{a,b\}\subset N_i}\Delta_i^L(a,b).
\tag{AD21}
\]
严格比较只需保留 AD20 的有理表达，不依赖所显示的小数。
小的单项系数没有消除求和中的随机大分量大小。

在 FK 单调耦合中，\(\Delta_i^L(a,b)\) 是删除 L 后失去的连接概率。
当 a,b 均未删时，它测量 E_i 中新增的连通关系；当 a 或 b 被删时，低图端点是孤立的。
因此 AD19 保留了逐点插入所看到的实际回路或直接邻域连接，而不是把所有环境恢复为原图。

对所有 K 顺序及交换后的 L 顺序取最小值，可得对称的有限上界。
为了同时保留旧的低分支预算，固定
\[
 \begin{split}
 \Theta_H(K,L)=\min\bigg\{&
  \sum_{e\in\partial K}J_e,\ 
  \sum_{e\in\partial L}J_e,\\
 &\sum_{e\in E(K,L)}\log\cosh J_e+
   \min\{\min_\pi\mathsf C_H^\pi(K,L),
             \min_\eta\mathsf C_H^\eta(L,K)\}
 \bigg\}.
 \end{split}
\tag{AD22}
\]
有限图上顺序数有限；也可选择任意固定顺序，得到一个稍弱且直接可计算的上界。
由 AD19 与 AI6，
\[
              0\le\log W_H(K,L)\le\Theta_H(K,L).
\tag{AD23}
\]
这里的最小化改变确定上界，不改变任何根、partner 或分量的抽样律。

## 4. 实际删边降幅的配对平方预算

这一节使用固定 c371505 下 defect 同行
[signed-energy-product.md](https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md)
及其独审所证明的有限规范化四阶比较，并从
[clock-response-comparison.md](https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-defect/work/clock-response-comparison.md)
的精确删除式继续。基础主稿和两个直接独审均全文读取。
本段不依赖其无穷 signed Gibbs 唯一性链，也不把有限 all-connected current 条件律识别为无穷条件律。

固定四个非负有限源 \(w_i\)，令
\[
 M_i=\sum_xw_i(x)\sigma_x,\quad
 C_{ij}(J)=\langle M_iM_j\rangle_J,\quad
 Q_J=-\kappa_{4,J}(M_1,M_2,M_3,M_4).
\tag{AD24}
\]
源在整个删边过程中保持不变。对正边 e，分别以 \(J^{e,0}\)、\(J^{e,-}\)
表示将该边删除、反号。定义真实删除降幅
\[
          d_eC_{ij}=C_{ij}(J)-C_{ij}(J^{e,0})\ge0.
\tag{AD25}
\]

简要重算所需代数。令 \(t=\tanh J_e\)、\(G_e=\langle\sigma_u\sigma_v\rangle_J\)，
归一化二态倾斜使每个 raw moment 在
\(r=\tanh\lambda/(1+G_e\tanh\lambda)\) 中为仿射函数。
因此四阶亏量在 r 中为二次式，其二次项为三个配对中两个能量协方差的乘积之和。完整展开式为
\[
 Q_{J+\lambda e}=Q_J+r\,\partial_eQ_J+
 r^2\!\sum_{\{ij,kl\}}
    \operatorname{Cov}_J(M_iM_j,\sigma_u\sigma_v)
    \operatorname{Cov}_J(M_kM_l,\sigma_u\sigma_v).
\tag{AD26}
\]
令 \(-R\) 为反号坐标、\(-p\) 为删除坐标，则
\[
 \gamma=p/R=
 \frac{1+t^2-2tG_e}{2(1-tG_e)},\qquad
         0<\gamma\le\frac12,
\tag{AD27}
\]
最后一项用 \(G_e\ge t\)。所有耦合有限使分母严格正。
真实降幅等于相应反号降幅的 \(\gamma\) 倍。
消去 AD26 的一次项，准确得到
\[
 \boxed{\quad
 Q_J-Q_{J^{e,0}}
 =\gamma(Q_J-Q_{J^{e,-}})
  +\frac{1-\gamma}{\gamma}
       \sum_{\{ij,kl\}}d_eC_{ij}\,d_eC_{kl}
 \ge\sum_{\{ij,kl\}}d_eC_{ij}\,d_eC_{kl}.
 \quad}
\tag{AD28}
\]
不等号使用规范化比较 \(Q_{J^{e,-}}\le Q_J\) 以及
\((1-\gamma)/\gamma\ge1\)。
这是同行 clock 精确式 (15) 的后续改写：上界针对实际删除响应，因此无需其反号响应预算中的 \(\cosh\) 常数。
当 \(J_e=0\) 时删除和反号均无变化，AD28 的不等式直接为零，不定义 \(\gamma\)。

沿有限个不同边 \(e_1,\ldots,e_m\) 逐次删除，记 \(J^{(k)}\) 为当前耗尽背景，
\[
 d_kC_{ij}=C_{ij}(J^{(k-1)})-C_{ij}(J^{(k)}).
\]
每一步都用本步的 AD28，望远镜求和给
\[
 \boxed{\quad
 \sum_{k=1}^m\sum_{\{ij,kl\}}d_kC_{ij}\,d_kC_{kl}
 \le Q_{J^{(0)}}-Q_{J^{(m)}}.
 \quad}
\tag{AD29}
\]
四个源都为 w 时，三个配对一致：
\[
 \boxed{\qquad
 \sum_{k=1}^m(d_kV)^2
       \le\frac{Q_{J^{(0)}}-Q_{J^{(m)}}}{3}
       \le\frac{Q_{J^{(0)}}}{3}.
 \qquad}
\tag{AD30}
\]
常数一和 \(1/3\) 是本段已经证明的系数；没有主张它们在各自完整类别最优。

### 4.1 顶点删除及原源对角项

若删除 L 的全部邻边而保留 L 上的孤立自旋，最终量为
\[
 V_{\rm final}=V_{H\setminus L}+\sum_{x\in L}w_x^2,\qquad
 Q_{\rm final}=Q_{H\setminus L}+2\sum_{x\in L}w_x^4.
\tag{AD31}
\]
于是任意这样的实际边顺序满足
\[
 \sum_k(d_kV)^2
 \le\frac13\left[
 Q_H-Q_{H\setminus L}-2\sum_{x\in L}w_x^4
 \right].
\tag{AD32}
\]
无论 L 是否来自随机 current 历史，这都是每个确定 L 的函数不等式；
因此可以在给定历史 law 下积分。但积分没有把其中的自由 Ising 期望改成对该历史的条件自旋期望。

对第一原分量 \(K\sim Q_H\)，PR7 与 AI3 还给准确的分解
\[
 \begin{split}
 \delta_H
 &=\mathbb E_{Q_H}\frac{V_H-V_{H\setminus K}}{V_H}\\
 &=\sum_x\nu(x)^2+
    \mathbb E_{Q_H}\sum_k\frac{d_kV(K)}{V_H}.
 \end{split}
\tag{AD33}
\]
第二行保留被删源自旋的孤立方差，
\(\mathbb E_{Q_H}\sum_{x\in K}w_x^2/V_H
=\sum_xw_x^2F_x^2/V_H^2=\sum_x\nu(x)^2\)。
这与原四阶缺陷的对角贡献一致。它不是新的规模无关正下界。

AD29 的关键限定仍是同一耗尽顺序的当前背景。将各 \(d_kC\) 移到原图，
或者将 AD19 中不同插入域的两点损失拼成一个并不存在的单一删除顺序，都没有得到此证明的许可。

## 5. 回到同一个接受次概率

对 AD4 原样积分 AD23，可定义
\[
 \mathcal D_\rho
 :=\int\Theta_H(K,L)\,d\mu_\rho,\qquad
                     J_\rho\le\mathcal D_\rho.
\tag{AD34}
\]
所有权重都保留：这不是 \(Q_H\otimes Q_H\) 下的无权平均。
若不作 AD22 的最小化，也可直接将任意固定顺序 AD19 的右侧放进
PR11 的接受实验，但所得预算会稍弱。

沿 AI 的低分支类
\(\mathcal A_H=\{K:B_H(K)\le\varepsilon|K|\}\) 和
\(\mathcal E=\{K\in\mathcal A_H\text{ 或 }L\in\mathcal A_H\}\)，
AD22 保证
\(\Theta_H(K,L)\le6\beta\min(|K|,|L|)\)。
因而 AI29、AI31 的同一实际边缘预算给
\[
 \int_{\mathcal E}\Theta_H\,d\mu_\rho
 \le C D_\rho\frac{\|w\|_2^2}{V_H},
 \qquad
 \rho\le D_\rho\,\nu\otimes\nu.
\tag{AD35}
\]
这不仅控制已知的低分支 J，也控制新确定上界在该部分的成本。
两个分量都高分支时，AD35 没有任何对应的小量结论。

对原完整 Gaussian 源 \(w_N(x)=e^{-|x|^2/(2N^2)}\)，
每个有限源截断与外部自由盒均可用以上不等式。严格保留 PR28 的顺序：
固定实 \(N,t\)，先外盒 \(M\to\infty\)，再源截断 \(S\to\infty\)，最后才讨论 \(N\to\infty\)。
对高分支部分 \(\int_{\mathcal E^c}\Theta\,d\mu\) 取相应上极限；
它若与原增强相交量形成统一严格正差，才会给原固定热时间的四阶证书。
这里只提供可以检验该差的实际局部量，没有给差为正的估计。

具体未闭合的是以下核：
\[
 \mathbb E_{\rho,x,y,K}\left[
 \frac{F_y^{H\setminus K}}{F_y}
  \mathbb E_{Q_{H\setminus K}^y}
   \sum_i\log\!\left(1+
       \frac{\sum_{\{a,b\}\subset N_i}
                 c_i(a,b)\Delta_i^L(a,b)}
            {S_i(E_i\setminus L)}\right)
 \right].
\tag{AD36}
\]
式内 E_i 只删掉 K 的前 i 个顶点，而第二分量 L 按最终 \(H\setminus K\) 抽取。
不能在固定 i 用 \(Q_{E_i}^y\) 替换这个 law 后直接调用 physical response switching；
也不能由 AD29 的当前背景预算，断言这里的局部源邻点权重已经变成原四个 w。
这两点分别是抽样律和源权重的真实缺口。

在固定 \(t_0>0\)、\(b_N(t_0)\ge\mu_*/2\) 下，AI35 保证 AD35 的低分支误差
\(O(N^{-1})\)，覆盖全部实 N。没有通过让热时间趋零删去 \(t^{3/2}\) 因子，也没有使用 plane、IIC 或改权源。

### 5.1 同域平均的准确四阶形式

当抽样域与被扰动相关函数的域确实一致时，有一个直接的原 current 恒等式。
固定有限 D、同一个限制源 \(w|_D\)、\(F_y^D>0\) 及不同的 \(a,b\in D\)，则
\[
 \boxed{\quad
 \mathbb E_{L\sim Q_D^y}
       [G_D(a,b)-G_{D\setminus L}(a,b)]
 =-\frac{\kappa_{4,D}(M_D,\sigma_y,\sigma_a,\sigma_b)}
              {2F_y^D}.
 \quad}
\tag{AD44}
\]
若 a 或 b 在 L 中，左边第二项按零处理，与前面的不同端点孤立约定一致。

证明保留原 partner：固定 \(c\in D\)，在边界为
\((y\triangle c,a\triangle b)\) 的两条物理 current 的不连接事件上，
分解含 y 的完整分量 L。内部是 \((y\triangle c,\varnothing)\) 的连通 activity，
外部留下有源与无源配分函数；相对增强分量 law 的因子正是
\(G_{D\setminus L}(a,b)/G_D(a,b)\)。
再使用有索引的四阶 switching
\[
 -\kappa_{4,D}(\sigma_y,\sigma_c,\sigma_a,\sigma_b)
 =2G_D(y,c)G_D(a,b)\,
       \mathbb P^{yc,ab}_D(y\leftrightarrow a)
\]
并以 \(w_c/F_y^D\) 求和，即得 AD44。中间的除法只在两点函数非零时使用；
若 \(G_D(a,b)=0\)，两端 a,b 属于不同正耦合连通块，左边差为零，
四阶累积量也因独立块分解为零。重复的 \(y,c,a,b\) 按带索引 switching 处理；
这里仍只要求两个 probe 端点 \(a\ne b\)。

对 AD36 最后一个插入点，\(E_m=H\setminus K\)，其邻点都在这个最终域中。
将 AD19 中该项用 \(\log(1+x)\le x\)、\(S_m^-\ge1\) 放大后，便可逐对使用 AD44。
这给该单项的真实四阶平均；其余插入点仍不在同一个域。

对较早的 E_i，令 \(A_i=K\cap E_i\)、\(D=E_i\setminus A_i=H\setminus K\)。
把 PR5 用在确定删除集 \(A_i\) 上，在原允许根的 \(F_y^H>0\) 范围准确得到
\[
 \boxed{\quad
 \frac{F_y^D}{F_y^H}
   \mathbb E_{Q_D^y}\Delta_i^L(a,b)
 =
 \frac{F_y^{E_i}}{F_y^H}
 \mathbb E_{Q_{E_i}^y}\!
 \left[
  \mathbf1_{\{L\cap A_i=\varnothing\}}
  W_{E_i}(A_i,L)^2\,\Delta_i^L(a,b)
 \right].
 \quad}
\tag{AD45}
\]
原零势或被删根通道两边均为零；不先定义不存在的 \(Q_D^y\) 再乘零。
PR5 对任意确定删除顶点集成立，无须把 \(A_i\) 另说成该域的一条实际随机分量。

AD45 把背景错配具体化为一个更小删除集的额外相互作用权重。
它保留归一化，但尚未给这个权重的递归可积界；
删除右边的 \(W_{E_i}^2\) 会使抽样 law 改变。
因此 AD44 只在域已对齐时提供四阶闭合，不能单凭它或 AD29 把全部 AD36 成本落到原四阶亏量上。

## 6. 准确校准与失败机制

### 6.1 森林与单圈

若 H 是森林，其偶子图只有空图，因此
\[
            W_H(K,L)=
                 \prod_{e\in E(K,L)}\cosh J_e.
\tag{AD37}
\]
这也由 AD15 得到：删去 v 后，它的不同邻点属于不同树分量，所有
\(\Delta_i^L(a,b)\) 都为零。新上界在森林上精确，远处经过 U 的唯一通道不会被误记为回路成本。

在同耦合的长度 \(\ell\) 单圈上，取不相邻的非空单点 K,L。
每个单点删除后都成为森林，故
\[
                  W_H(K,L)=1+t^\ell,\qquad t=\tanh\beta.
\tag{AD38}
\]
逐点式保留这条真实长路径的 \(t^\ell\) 衰减。该式对任意 \(\ell\ge4\) 解析成立，
有限检查只另核了其中若干长度，未用枚举代替公式。

### 6.2 条件互信息不是 \(\log W\)

令 K=\{k\}、L=\{l\}、U=\{a,b\}。
四条边 ka,kb,la,lb 的耦合均为 \(\beta>0\)，另外 ab 的耦合为 \(\kappa\ge0\)，没有 kl 边。
设 \(t=\tanh\beta\)、\(a_0=t^2\)、\(m=\tanh\kappa\)。
逐点求和给边界因子 \(1+a_0\sigma_a\sigma_b\)，于是
\[
 \begin{split}
 W_H(K,L)
 &=\frac{1+2a_0m+a_0^2}{(1+a_0m)^2}\\
 &=1+\frac{a_0^2(1-m^2)}{(1+a_0m)^2}>1.
 \end{split}
\tag{AD39}
\]
另一方面，零场 Ising 的有限 Markov 分解使
\(\sigma_k\) 和 \(\sigma_l\) 在给定 \((\sigma_a,\sigma_b)\) 后独立，
所以 \(I(\sigma_k;\sigma_l\mid\sigma_a,\sigma_b)=0\)。
因此用该条件互信息替代接受相互作用是错误的，即使没有任何无限极限。

一般无 KL 边时，分别积分 K,L 得两个非负边界消息 \(A_K,A_L\)，准确的是
\[
 W_H(K,L)=
 \frac{\mathbb E_U[A_KA_L]}
      {\mathbb E_UA_K\,\mathbb E_UA_L}.
\tag{AD40}
\]
这是消息的归一化乘积期望，不是上述 Shannon 条件互信息。
当 \(m=0\) 时，AD39 的单独偶通道
\(\mathbb E_U(\sigma_a\sigma_b)=0\)，但两个消息相乘仍产生 \(a_0^2\)。
因此也不能只保留每个消息中“自身期望非零”的奇偶通道再做概率重归一化。

### 6.3 真正域损失也不能单调移回大图

AD39 随 m 严格递减：
\[
 \frac{dW}{dm}
  =-\frac{2a_0^2(m+a_0)}{(1+a_0m)^3}<0.
\tag{AD41}
\]
在 \(E=\{a,b,l\}\) 中，删去 l 的两点损失同样准确为
\[
 G_E(a,b)-G_{E\setminus\{l\}}(a,b)
 =\frac{a_0(1-m^2)}{1+a_0m},
\tag{AD42}
\]
也随 m 严格下降。可把 ab 边替换成两条同耦合边 a–v–b，
得到全部耦合相同的四圈校准：增加顶点 v 后，相对 l 的删域差下降，
尽管每一个未相减的两点函数本身都随域增大。

相反，若低图只有 l–b 边及孤立 a，再加入 v 和 a–v、v–l 两条边，
则删除 l 的 a,b 两点损失从零变成 \(t^3>0\)。
两种例子均为有限简单图，后两个同耦合图可嵌入三维立方格点。
所以“部分耗尽域的响应较大”与“完全耗尽域的响应较大”都不是一般定理。
AD36 的背景错配不能用一个未证单调性抹去。

### 6.4 高分支条件不提供逐记录小成本

在足够大的真实自由盒中取两个相邻的边长 \(\ell\ge2\) 格点立方体 K,L。
各自的诱导图每个顶点至少有三条内部边，故
\(B_H(K)=|K|\)、\(B_H(L)=|L|\)，而两立方体间有 \(\ell^2\) 条跨边。
AD15 给
\[
                  \log W_H(K,L)\ge
                            \ell^2\log\cosh\beta.
\tag{AD43}
\]
原 Gaussian 源在每个顶点严格为正；有限盒中选内部 spanning tree 的正偶 current、
跨分量边零 current，就给这些完整分量记录正质量。因此这不是被实际记录空间禁止的图形。

它排除了仅凭高分支标签得到对每个记录统一小成本的尝试。
这些大盒分量的概率可能极小；AD43 不证明平均 J 大，也不反驳临界原模型的非 Gaussian 极限。
仍需同一个接受历史下的概率及域响应信息。

## 7. 有限检查、归属与接续结论

作者用标准库整数与 Fraction 算术完成以下校准，脚本和报告的精确字节见来源记录：

- 五个标记顶点上的全部 1024 个简单图，以及其中 59049 对有序嵌套图：
  核对 944784 个偶矩差不等式、59049 个自旋全边缘 TV 不等式；
  使用 AD5 的 \(1/2\) 常数，最大精确比例为 \(1/2\)。
- 在度六星图、星图加邻点圈、diamond 和六圈上核对逐点 \(S\) 比、
  局部系数 AD18、两点差预算及全部有序不交顶点集的望远镜恒等式。
- 独立有理式核对 AD39–AD42 的参数变化，并保留 AD37–AD38 的解析公式。

这些是作者有限计算，不能冒充作者外复核，更不认证原临界极限。
AD28–AD32 通过已全文重建的有限 clock 输入作代数推导，没有把他人的有限检查记录当作本次运行。

本稿改变了可继续估计的对象：原 \(\log W\) 已有一个由局部偶消息和实际删域两点损失组成的非负上界，
在森林上精确，在长圈上保留路径衰减，并可与已有低分支预算兼容。
已经证实的局部删边平方预算仍缺少与 AD36 的最终分量 law、逐点部分域及原源权重之间的共同桥梁。

接续应优先寻找 AD36 的真实 law 下背景比较或可累加的局部回路损失，而不是继续将所有删域量换回原 Green。
如果采用一个新的条件或探针，必须同时给出其与原源及接受因子的 Radon–Nikodym 或 switching 关系。
本稿没有证明 \(\liminf\delta_N>0\)、固定纯幂全 law 极限、残余零谱质量为零或特殊共形协变。
