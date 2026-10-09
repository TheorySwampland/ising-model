# Growing checkerboard projections preserve the actual tensor response

日期：2026-10-09。Unit Ising 3.3.10，第五批。作者：/root。  
状态：PI1–PI26 已由 /root/auxiliary_transport 独立推导、全文读回并批准，见 [独审](review-tensor-projection-iteration.md)。graph distance 的量词及既有分离接触来源路径已修正并读回；没有剩余数学修订。

本稿把第四批同一个实际无迹张量的一次条件接触扣除，推进到随网格增加次数的交替棋盘投影。关键新增点是对支持半径的显式多项式预算；不能把固定局部函数的 Walsh 展开常数偷偷当成与迭代次数无关。证明只用原临界自由态、有限条件独立、普通 FKG covariance domination 和两次合法的普通 covariance 切片。

对题面的 \(b_a=c a^{3-\Delta}\)、\(1/2<\Delta<1\)，任意固定
\[
0\le\kappa<(3-2\Delta)/17
\]
及 \(n_a=O(a^{-\kappa})\) 次交替投影，都保持同一 raw 张量对固定特征源的混合响应，误差趋零。固定多项式源版本保留原场矩条件 \(M\)。分离的 OS 配对在支持尚未相遇时甚至准确不变，因此本稿不降低已有 OS 范数，也不证明 Ward 响应消失。

## 1. 模型、真实中心与投影类

全程用题面原态 \(\mu=\mu_{\beta_c}^{\mathrm f}\)。记两个棋盘颜色为 \(E,O\)，
\[
\Pi_c F=E_\mu[F\mid \sigma_{c^c}],\qquad c\in\{E,O\},
\qquad
m_u=\tanh\!\left(\beta_c\sum_{v\sim u}\sigma_v\right).
\tag{PI1}
\]
给定保留颜色，待积分颜色的自旋独立。对有限局部函数，\(\Pi_c\) 只增加一圈最近邻支持，且在全部 \(L^p\)、包括 \(p=\infty\) 上收缩。

先处理一个实张量分量族 \(q_z\)，其中 \(z\) 是其真实中心，中心集为固定平移格 \(\Gamma\)。所需的条件为：

1. \(q_z\) 自旋偶，\(\|q_z\|_\infty\le K\)，支持包含在以 \(z\) 为中心的半径 \(\rho\ge1\) 立方盒；\(K\) 与 \(\rho\) 显式保留。
2. 族对所有保色平移 \(t\in S=\{t\in\mathbb Z^3:\sum_i t_i\text{ even}\}\) 协变。可有两个 anchor parity 模板，无需全平移协变。
3. 对经过整数格点的下列两组原生反射，完整族有奇的分量字符：
   - shear \(q_{ij}\)：法向 \(e_i,e_j\)，\(\Gamma=\mathbb Z^3+(e_i+e_j)/2\)；
   - diagonal difference \(q_{ii}-q_{jj}\)：法向 \(e_i+e_j,e_i-e_j\)，\(\Gamma=\mathbb Z^3\)。
   准确地，若 \(\theta\) 是其中一个反射，便有
   \(\theta q_z=-q_{\theta z}\)，包括被反射后可能改变的 anchor 模板。

这些条件适用于原来的 \(Q^0_{ij}\) 和 \(Q^0_{ii}-Q^0_{jj}\)。反射经过整数点或具有整数 diagonal level，故保留棋盘颜色；\(\Pi_c\theta=\theta\Pi_c\)。因此任意连续投影后的族仍满足全部条件，只把 \(\rho\) 增加至多一。**没有假定投影后的单个 half-grid observable 关于它自己的几何中心仍有原来的字符**；那种反射可能换色。本稿只在整数 contact site 上使用字符。

对固定实 \(k\in C_c^\infty(\mathbb R^3)\)，定义
\[
T_a(q,k)=\sum_{z\in\Gamma}k(az)q_z,\qquad
\Phi_a(f)=b_a\sum_x\sigma_x f(ax).
\tag{PI2}
\]
全无迹源按实际中心写为有限个上述分量源之和：对角源在同一 vertex 处用 \(\sum_i k_{ii}=0\) 化为两个 diagonal differences，off-diagonal 的 full symmetric contraction 保留因子二。因而以下分量估计直接适用于前批的同一 \(T_a^0(k)\)，没有替换张量。

设
\[
0<a\le\tfrac12,\qquad a\rho\le1,\qquad |b_a|\rho^3\le1.
\tag{PI3}
\]
常数可依赖固定 probes、\(k\)、维数与 \(\beta_c\)，但不依赖 \(a,\rho,K\) 或投影次数。

多项式版本采用前批 moment-transfer.md 的 \(M\)：一个固定非负 bump 的二阶矩统一有界，因此全部固定 Schwartz 混合矩有共同连续半范数控制。这个输入未被证明；特征源版本完全不需要它。

## 2. 任意局部函数的 FKG oscillation bound

对有限实自旋函数 \(F\)，令
\[
c_x(F)=\tfrac12\sup_\sigma|F(\sigma)-F(\mathrm{flip}_x\sigma)|,
\qquad L_F=\sum_x c_x(F)\sigma_x.
\]
则 \(L_F+F\) 与 \(L_F-F\) 都是 increasing。把有限铁磁 FKG 分别用于同号与异号的四个组合，成对相加，准确得到
\[
\boxed{\quad
|\operatorname{Cov}_\mu(F,G)|
\le\sum_{x,y}c_x(F)c_y(G)\,G_\mu(x-y),
\qquad G_\mu(x-y)=\mu(\sigma_x\sigma_y).
\quad}
\tag{PI4}
\]
零场自旋均值为零。有限自由图证明后取局部无限体积极限；不存在对任意偶函数声称 FKG 的步骤，也没有改变参考态。

用已经审核的原三维界 \(G_\mu(x)\le C/(1+|x|)\)。若 \(F_u\) 的支持在 \(u\) 周围 \(C\rho\) 内、\(\|F_u\|_\infty\le L\)，则 \(\sum_xc_x(F_u)\le C L\rho^3\)。端点的可能偏移满足
\[
(1+|x-y|)^{-1}\le C\rho(1+|u-v|)^{-1}.
\]
所以
\[
|\operatorname{Cov}(F_u,F_v)|
\le C L^2\rho^7(1+|u-v|)^{-1}.
\tag{PI5}
\]
近距离用这个略粗的 buffer 因子 \(\rho\)，避免任何隐藏的支持依赖常数。PI4 是标准 FKG 的直接推论；peer 3.3.5 的 contact-law-response.md, DR14 也给出了该证明。此处独立重建，不采用该稿未全文审阅的动态或全阶响应结论。

## 3. 不展开 Walsh 基的一阶条件接触

固定待积分颜色 \(c\)。令
\(S_z\subset c\) 为 \(q_z\) 支持中的该色格点，\(|S_z|\le C\rho^3\)，并定义
\[
g_{z,u}=\Pi_c[q_z(\sigma_u-m_u)]\quad(u\in S_z),
\qquad g_{z,u}=0\quad(u\notin S_z).
\tag{PI6}
\]
也可选择协变的大支持盒，把无依赖的项置零；独立性保证这个定义相同。每个 \(g_{z,u}\) 是保留颜色的 spin-odd 局部函数，
\[
\|g_{z,u}\|_\infty\le2K,\qquad
\operatorname{supp}(g_{z,u})\subset B(z,\rho+1).
\tag{PI7}
\]

对 \(F_a=\prod_{r=1}^m\Phi_a(f_r)\)，有限条件展开给
\[
\mu[(q_z-\Pi_cq_z)F_a]
=b_a\sum_{r=1}^m\sum_{u\in S_z}f_r(au)
\,\mu\!\left[g_{z,u}\prod_{s\ne r}\Phi_a(f_s)\right]
+\mathcal E_z,
\quad
|\mathcal E_z|\le C_{\mathbf f,m,M}K b_a^2\rho^6.
\tag{PI8}
\]
证明不依赖局部函数的次数。把每个 \(\Phi_a(f_r)\) 写成
\(\Phi_a^{\mathrm{out},z}(f_r)+b_a\sum_{u\in S_z}\sigma_u f_r(au)\)。
给定保留颜色，\(q_z-\Pi_cq_z\) 与所有 outside 待积分自旋独立，零局部项准确为零；一次局部项给 PI6。至少两个局部项的大小由 \(C|b_a|\rho^3\) 的相应幂控制。PI3 使所有这些有限阶项由 \(C K b_a^2\rho^6\) 控制；outside 场的矩由
\(\Phi^{\mathrm{out}}=\Phi-\) 有界局部和及 \(M\) 控制。把一次项的 outside products 换回 full products，增加的误差仍至少二次。

同样，对任意 \(|H_a(\sigma_{c^c})|\le1\)，
\[
\mu[(q_z-\Pi_cq_z)H_ae^{i\Phi_a(f)}]
=i b_a\sum_{u\in S_z}f(au)
\,\mu[g_{z,u}H_ae^{i\Phi_a(f)}]+\mathcal E_z^{\rm ch},
\quad
|\mathcal E_z^{\rm ch}|\le C_f K b_a^2\rho^6.
\tag{PI9}
\]
只需 \(|e^{ix}-1-ix|\le x^2/2\) 与 \(|e^{ix}|=1\)，故无 \(M\)。在两式中加入同样的保留颜色 \(H_a\) 也不改变多项式估计。不能在随后不同颜色的整个迭代中保留任意这样的 \(H_a\)。

对 PI8、PI9 乘以 \(k(az)\) 求和，源有 \(O(a^{-3})\) 个真实中心，余项总计
\[
C K b_a^2\rho^6 a^{-3}.
\tag{PI10}
\]

## 4. Flat contact 的字符、cosets 与两个安全切片

定义完整平坦源的一阶接触
\[
g_u=\sum_z g_{z,u},\qquad u\in c.
\tag{PI11}
\]
每个 \(u\) 只被 \(C\rho^3\) 个中心覆盖。于是
\[
\|g_u\|_\infty\le C K\rho^3,\qquad
\operatorname{supp}(g_u)\subset B(u,2\rho+1),
\qquad
|\mu(g_ug_v)|\le C K^2\rho^{13}(1+|u-v|)^{-1}.
\tag{PI12}
\]
最后一步是 PI5 的 \(L=C K\rho^3\) 情形；\(g_u\) 自旋奇，均值为零。

经过 \(u\) 的任一指定整数反射保色，且
\(\theta(\sigma_u-m_u)=\sigma_u-m_u\)。对 PI6 反射并在全部中心上求和，准确得到
\[
\theta g_u=-g_u.
\tag{PI13}
\]
对不经过 \(u\) 的平移版本则是 \(\theta g_u=-g_{\theta u}\)。
这个完整求和正是恢复正确字符的必要步骤；不能对每个 \(g_{z,u}\) 单独声称它在 \(u\) 处奇。

为在真实 staggered family 上合法切片：

- shear：将颜色 \(c\) 分成四个 \(2\mathbb Z^3\) cosets，在每个 coset 用正交基 \(2e_i,2e_j,2e_k\)；
- diagonal difference：将颜色 \(c\) 分成两个
  \(L=\mathbb Z(e_i+e_j)+\mathbb Z(e_i-e_j)+\mathbb Z(2e_k)\)
  cosets，用这三个正交基向量。

全部基向量保色，相关函数在每个 coset 平稳。每个法向中点面都是原格点的合法整数 site 或 integer-level diagonal plane，并把该 coset 映回自身。因为局部支持宽度为 \(O(\rho)\)，在 normal index lag \(n\ge N_0\)、\(N_0\le C\rho\) 时，所有自旋处于相应 RP 半空间。PI13 因而使 ordinary layer covariance matrix \(C_n\preceq0\)。反射还给 \(C_n=C_{-n}=C_n^\top\)。

现在精确使用第四批 tensor-conditional-response.md 的 TC8–TC10：任意平稳有限矩阵序列满足上述长 lag 条件，则
\[
0\preceq\mathcal C(t)\preceq2(2N_0-1)C_0,\qquad
\operatorname{Var}\sum_n b_n^\top X_n
\le2(2N_0-1)\sum_n b_n^\top C_0b_n .
\tag{PI14}
\]
该结论的 Fejér 证明保留了所有短 lag，矩阵维数不进常数。首次切片后留下的普通 covariance 在另一个正交方向仍可用同一结论；这不是相乘两个 OS 形式。

两个切片各花 \(C\rho\)，只剩一条普通 covariance line。用 PI12 和直径 \(D\) 上的
\(\sum_{|j|\le C D}(1+|j|)^{-1}\le C\log(2+D)\)，再将有限个 cosets 以 ordinary Minkowski 合并，得到
\[
\boxed{\quad
\operatorname{Var}_\mu\sum_{u\in c}d_u g_u
\le C K^2\rho^{15}\log(2+D)\sum_u|d_u|^2 .
\quad}
\tag{PI15}
\]
\(d\) 支持在直径至多 \(D\) 的盒内即可；complex coefficients 以实虚部处理。固定 coset 数不依赖 \(\rho\)。

## 5. 真实中心差的完整预算

PI8、PI9 的一次项含有
\[
b_a\sum_u f(au)\sum_z k(az)g_{z,u}.
\]
先加减 \(k(au)\)，主项为 \(b_a\sum_u f(au)k(au)g_u\)。
由 PI15，因 \(D\le C_k/a\) 及
\(\sum_u|f(au)k(au)|^2\le C_{k,f}a^{-3}\)，
\[
\left\|b_a\sum_u f(au)k(au)g_u\right\|_2
\le C_{k,f}K\rho^{15/2}|b_a|a^{-3/2}
\sqrt{\log(2/a)}.
\tag{PI16}
\]

剩余中心差不可删除。按 offset \(r=z-u\) 分组；共有 \(C\rho^3\) 个可能 offset，包括真正的半格 offset。对每个固定 \(r\)，族 \(g_{u+r,u}\) 的 supnorm 只有 \(2K\)，不是 \(K\rho^3\)，因此 PI5 给 covariance envelope \(C K^2\rho^7/(1+|u-v|)\)。
它的系数为
\[
d_{u,r}=f(au)[k(a(u+r))-k(au)],
\quad
|k(a(u+r))-k(au)|\le C_k a\rho.
\]
由 \(a\rho\le1\)，支持仍在统一宏观盒中，且
\(\sum_u|d_{u,r}|^2\le C_{k,f}\rho^2a^{-1}\)。
三维普通 Schur 和是 \(O(a^{-2})\)，故每个 offset 的 L² 代价为
\(C K\rho^{9/2}a^{-3/2}\)。
对 \(C\rho^3\) 个 offsets 用 Minkowski，总计
\[
\left\|b_a\sum_{u,z}f(au)[k(az)-k(au)]g_{z,u}\right\|_2
\le C_{k,f}K\rho^{15/2}|b_a|a^{-3/2}.
\tag{PI17}
\]
这个较粗界已足够，而且对增长半径完全显式。没有先在错误的 coarse grid 上取平稳极限，也没有用未经证明的导数规则处理随机自旋。

## 6. 单次投影与增长次数

将 PI16、PI17 与剩余 fixed field product 配对，使用 \(M\)；特征源及保留 multiplier 的模至多一，无 \(M\)。加上 PI10，得到
\[
\boxed{
\left|\mu[(T_a(q,k)-\Pi_cT_a(q,k))F_a]\right|
\le C K\left[
\rho^{15/2}|b_a|a^{-3/2}\sqrt{\log(2/a)}
+\rho^6b_a^2a^{-3}
\right].
}
\tag{PI18}
\]
这里 \(F_a\) 可以是固定场多项式（需 \(M\)）或固定特征源（无需 \(M\)）。单次投影时可乘任意 \(|H_a(\sigma_{c^c})|\le1\)。常数只涉及上述固定源数据；尤其没有 \(\exp(C\rho^3)\) 的隐含 Walsh 常数。

现在令 \(c_1,c_2,\ldots\) 交替，或为任意确定颜色序列，定义
\[
P_n=\Pi_{c_n}\cdots\Pi_{c_1},\qquad
q_z^{(n)}=P_nq_z^{(0)},\qquad T_a^{(n)}=P_nT_a^0(k).
\tag{PI19}
\]
初始 \(\rho_0,K\) 固定。逐步支持半径满足
\(\rho_j\le\rho_0+j\)，supnorm 仍为 \(K\)，所有保色平移与所需反射字符都保持。由于投影线性，真实中心的固定 source 系数没有改变。

若
\[
a(\rho_0+n)\le1,\qquad |b_a|(\rho_0+n)^3\le1,
\]
对 \(j=1,\ldots,n\) 求和 PI18，得到
\[
\boxed{
\left|\mu[(T_a^0(k)-T_a^{(n)}(k))F_a]\right|
\le C\left[
(1+n)^{17/2}|b_a|a^{-3/2}\sqrt{\log(2/a)}
+(1+n)^7b_a^2a^{-3}
\right].
}
\tag{PI20}
\]
本式没有 arbitrary record multiplier：不同颜色的相继条件展开不再保留同一任意 \(H_a\)。全部固定 joint characteristic sources 仍包括在内。

对原题的纯幂 normalization，取 \(n_a=O(a^{-\kappa})\) 且
\[
\boxed{\quad 0\le\kappa<(3-2\Delta)/17. \quad}
\tag{PI21}
\]
两个误差的 mesh powers 分别为
\[
3/2-\Delta-\tfrac{17}{2}\kappa>0,\qquad
3-2\Delta-7\kappa>0.
\tag{PI22}
\]
PI3 的两个增长支持条件也自动满足。因而 PI20 趋零。一个无需预先知道 \(\Delta\) 在所要求开区间内具体数值的选择是任意 \(\kappa<1/17\)，例如 \(1/20\)；不声称这是最佳次数窗口。

已有 ordinary tensor bound 还给
\[
\|T_a^{(n)}(k)\|_2\le\|T_a^0(k)\|_2\le C_k a^{-3/2}
\tag{PI23}
\]
对所有 \(n\) 准确成立，来自每步 \(L^2\) 收缩。该界不是 OS 收缩。

## 7. 分离配对准确保持，OS 范数并不因此改善

设 \(U,V\) 是原自旋的有限局部函数。若它们依赖的待积分色格点不相交，则给定保留颜色的独立性给
\[
\mu[UV]=\mu[(\Pi_cU)(\Pi_cV)]
=\mu[(\Pi_cU)V].
\tag{PI24}
\]
可有共同的保留色自旋；充分条件是它们的完整支持不相交。

对任意两串投影 \(P_n,Q_m\)，若初始完整支持在原最近邻图上的 graph distance 大于 \(n+m\)（或直接检查增长后的支持仍不相交），依次删除左右最外一层投影可得
\[
\boxed{\quad
\mu[(P_nU)(Q_mV)]=\mu[UV].
\quad}
\tag{PI25}
\]
每步只用 PI24，投影支持每次增加一层，所以条件持续满足。这里无需 \(M\)，也无需两个序列相同或可交换。

尤其，对一个合法 lattice reflection \(\theta\)，可能保色也可能换色，但
\(\theta\Pi_c\theta^{-1}=\Pi_{\theta c}\)。
若 \(U\) 的全部自旋距平面保持正的物理间隙，且投影增加的支持尚未越过该间隙，PI25 给
\[
\boxed{\quad
\|P_nU\|_\theta^2
=\mu[\overline{\theta P_nU}\,P_nU]
=\mu[\overline{\theta U}\,U]
=\|U\|_\theta^2 .
\quad}
\tag{PI26}
\]
对 \(n=n_a\) 满足 PI21，物理支持扩大 \(a n_a\to0\)，因此固定正间隙最终总能保证此式。原张量不同法向的已证 body-source OS 预算被准确保留，不会因为多次投影而多出更小的 norm。

这项分离等式的一次局部投影机制已有 peer 3.3.5 的 slow-spectrum-response.md, SS47–SS49（前批已 pin 的 blob 4d52eee2ad9e8e595c8a98e7dc64acbcfe6a2854），亦由本 unit 前批 conditional-contact 稿说明。本稿独立证明 PI24–PI26；新增内容是 PI18–PI22 的增长半径与 raw 重叠响应预算，不把分离接触等式重新归为首次发现。

## 8. 对 Ward 路线的实际含义与失败边界

PI20 允许把同一个 actual \(Q^0\) 连续预测至微观半径 \(O(a^{-\kappa})\)，并在全部 fixed characteristic insertions 中保持原 raw mixed response；在 \(M\) 下固定多项式也成立。这比每次先固定一个局部 counterterm 再取 mesh limit 更强，仍完全处在原 Gibbs law 内。

它没有把投影后的张量证明为零，也没有构造一个无误差的 scalar transport。PI26 表明分离的真实应力信息准确存活；不能将 repeated conditional prediction 误称为对 OS 扇区的耗散。

在固定网格先取无限迭代，可能会涉及另一个 Markov 更新的长期收敛问题。本稿既未采用这种遍历结论，也未交换该限序与 \(a\to0\)。PI20 只批准明确的增长次数窗口；把 \(n\) 先送到无穷会失去误差控制。

以下仍未闭合：统一有限非零 \(Z_T\)、保留预测场的 Ward vanishing、trace/Weyl 与 canonical contacts、SCT 连接区间；原场纯幂全部实网格极限、非零非 Gaussian 性及全 Möbius 协变均不由本稿给出。对已有保留场 RW30 的应用应继续计算实际新 score，而不能以投影次数增加替代这个混合估计。

## 9. 来源、独审与核验范围

- 本批完整读取本 unit 的 ENTRY.md、input/problem.md、input/README.md；原模型与全部量词保持不变。
- 直接采用本 unit 第四批 [tensor-conditional-response.md](tensor-conditional-response.md) TC8–TC10 的有限短 lag matrix lemma；本次重新逐式检查其 Fejér 证明及维数无关的形式。其已发布 commit 为 2911734ca52016ba281a9bffcff7610f74f48825。
- 原 \(Q^0\) 的真实中心与 ordinary raw variance、\(M\) 的 Schwartz seminorm scope，分别来自已审的 [loop-action-response.md](loop-action-response.md)、[diagonal-shear-variance.md](diagonal-shear-variance.md)、[moment-transfer.md](moment-transfer.md)。
- Peer 3.3.5 的 contact-law-response.md 在固定 ref 6ac696c7e1ecafc6ddc04e4adf7816524c38bdde、blob ff79a636fa5fb57c1a63c753815257caec1d3ca5 只筛查了相关章节，实际采用范围仅 DR14 的 elementary FKG proof，已在 PI4 独立重建。不声称全文审查或采用其动态定理。
- [Lebowitz, GHS and other Inequalities](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf), §1 的 FKG statement 与 §2 的原有限铁磁背景，本次亲自打开；PI4 的四组合推导在本稿自足。原临界 \(G\) bound 的 primary 来源已在前批来源链中逐项核实。
- 不新增有限 spin 枚举：本次新增风险是支持依赖、staggered cosets 和增长限序，有限固定盒不能验证这些结论。证明交给不同作者逐项审查，避免重跑旧 projection check 造成虚假的独立临界证据。

