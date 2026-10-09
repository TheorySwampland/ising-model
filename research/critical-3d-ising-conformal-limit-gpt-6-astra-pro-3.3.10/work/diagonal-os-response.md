# Actual diagonal traceless contact covariance and the full coordinate OS interface

日期：2026-10-09 UTC。Ising 3.3.10，第七批。作者：/root/spectral_boundary。  
固定阅读基线：`c7096116896b587e2d19d4882a231cc704618627`。状态：DO1–DO28 已由不同作者 /root/retained_transport [完整独立复核通过](review-diagonal-os-response.md)。作者已全文读回独审，无未解决的数学修正；本稿冻结。

本稿处理同一个实际能量线性化候选 \(Q^0\) 的 diagonal traceless \(E_g\) 部分。新增结论是完整矩阵的二次动量接触余项、全部原生坐标反射的任意 profile OS Dirichlet 界，以及正的普通接触系数。与上一批已经批准的 off-diagonal 结论合并后，同一个 \(Q^0\) 的全部 pointwise-traceless tensor 现在具有任一坐标法向的真实 OS Dirichlet 预算。仍只给 smooth raw body 的平方 \(O(R)\)，不声称 \(O(1)\)、非零 Ward 幅度或 SCT 闭合。

证明方法借鉴并逐项重建平等 peer 3.3.5 的 [symmetric-contact.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/symmetric-contact.md) SC9–SC39；该稿和其独审已在上述固定 commit 全文读取。那个 observable 是中心平均最近邻键，本稿则是原 \(Q^0\) 内的中心距离二自旋对。下文逐一验证变换字符、端点支撑、谱种子和普通方差，才使用同一矩阵机制；正接触下界另作适用于本对象的新证明。没有把两个 observable 认作相同，也没有使用四十五度连续旋转。

## 1. 同一对象与主结论

全篇在原题指定的零场、最近邻、临界自由态 \(\mu_c\) 中。令
\[
R_i(x)=\sigma_{x-e_i}\sigma_{x+e_i},\quad
P=I-\tfrac13\mathbf1\mathbf1^{\mathsf T},\quad
\mathcal R(x)=P(R_1,R_2,R_3)^{\mathsf T}(x),\quad E=\operatorname{Ran}P.
\tag{DO1}
\]
\(\mathcal R\) 准确中心化，因为三个 \(R_i\) 的均值相同。记
\[
\mathcal R(h)=\sum_xh(x)^{\mathsf T}\mathcal R(x),\qquad
D(h)=\sum_{x,r}|h(x+e_r)-h(x)|^2.
\tag{DO2}
\]
复源按 Hermitian 配对，\(h\) 可在每点任意变号且有有限支撑。只有 \(Ph\) 有效。

普通 covariance 的连续矩阵乘子 \(F\) 满足
\[
\boxed{\quad F(0)=\kappa_R P,\qquad
\|F(k)-\kappa_R P\|\le C\sum_r(1-\cos k_r),\qquad
\kappa_R\ge\tfrac12\operatorname{sech}^4(6\beta_c)>0.\quad}
\tag{DO3}
\]
因而任意两个不同有限复源都有
\[
\boxed{\left|\mu_c[\overline{\mathcal R(h)}\mathcal R(g)]
-\kappa_R\langle Ph,Pg\rangle_{\ell^2}\right|
\le C D(Ph)^{1/2}D(Pg)^{1/2}.}
\tag{DO4}
\]
常数与 profile、支撑大小、反射面平移均无关。

若完整自旋端点严格位于一个合法坐标 site/bond 面的同一正半空间，则
\[
\boxed{\quad 0\le\|\mathcal R(h)\|_\theta^2
\le C D(Ph).\quad}
\tag{DO5}
\]
相同结论也适用于原生对角 site 面 \(x_i\pm x_j=c\)，但反射必须按其真实分量置换作用在整个 observable 上。这里不是任意法向的连续旋转结论。

## 2. 已有 ordinary 输入与真实几何

本 unit [diagonal-shear-variance.md](diagonal-shear-variance.md) D1–D7 及 [独审](review-diagonal-shear-variance.md) 已证明所有 \(Z_{ij}=R_i-R_j\) 的任意 signed 源普通 \(\ell^2\) 方差界。由两个独立分量合并得到
\[
0\preceq F(k)\preceq MP,\qquad F=PFP
\quad\text{a.e. }k\in\mathbb T^3.
\tag{DO6}
\]
这是原态输入，不以待证 OS 界或场矩条件 M 为前提。该旧证明的原始输入仅是实际 RP、Lebowitz 和临界 \(G(x)\le C/(1+|x|)\)；本稿不重跑它。

若整数仿射格点对称 \(\rho\) 的线性部分满足 \(Ae_i=\epsilon_i e_{\pi(i)}\)，则 unordered endpoint pair 给
\[
\rho R_i(x)=R_{\pi(i)}(\rho x),\qquad
\rho\mathcal R(x)=U_\pi\mathcal R(\rho x).
\tag{DO7}
\]
\(U_\pi\) 与 \(P\) 交换。所有坐标反射均逐分量为偶；对 \(i,j\) 的正交换和带负号交换，\(Z_{ij}\) 都为奇。每个 \(R_i(x)\) 的完整支撑是 \(x\pm e_i\)，任一坐标或原生对角投影的端点偏移至多一；没有分量相关 anchor shift。

设 \(C(z)=\mu_c[\mathcal R(0)\mathcal R(z)^{\mathsf T}]\)。坐标反射使 \(C\) 对每个坐标分别为偶，而 ordinary covariance 给 \(C(-z)=C(z)^{\mathsf T}\)。因此 \(F\) 可取实对称，分别偶于每个 \(k_i\)，且
\[
F(\pi k)=U_\pi F(k)U_\pi^{\mathsf T}.
\tag{DO8}
\]
这些起初均是 a.e. 等式；规范连续代表建好后才逐点使用。

## 3. 三个坐标方向的正尾矩和单边 Loewner 控制

固定坐标 \(i\)，使用原态关于 \(x_i=0\) 的实际 OS 空间。site 与 bond RP 给法向单位平移 \(T_i\) 的正自伴收缩，切向平移 \(U_z\) 是与它交换的酉算子。所需性质与本 unit [shear-contact-spectrum.md](shear-contact-spectrum.md) C4–C5 相同；此处只换入已核清字符和支撑的新种子。所有 \(\mathcal R_\alpha(2e_i)\) 的端点均严格在正侧，故
\[
\xi_\alpha=[\mathcal R_\alpha(2e_i)],\qquad
(\xi_\alpha,T_i^{n-4}U_z\xi_\beta)_\theta
=C_{\alpha\beta}(ne_i+z),\quad n\ge4,\ z_i=0.
\tag{DO9}
\]
直接计算是反射中心 \(-2e_i\) 与平移中心 \((n-2)e_i+z\) 的差为 \(ne_i+z\)。不能把半径一源的安全 lag 擅改为二。

为说明此处没有新 RP 前提：\(T_i\) 的对称性来自原反射与平移，\((u,T_i u)_\theta\ge0\) 是把平移后的源关于 \(x_i=1/2\) 作 bond RP；收缩性是同一反射正性构造中的平移 Cauchy–Schwarz。切向酉性、交换性先在有限柱函数核成立再延拓。不同法向的 \(T_i\) 从未放在同一个空间相乘。

联合谱是 \([0,1]\times\mathbb T^2\) 上正矩阵测度。其切向边缘由 \(n=4\) 的普通 Fourier coefficient 唯一确定：
\[
c_n(p)=\int_{\mathbb T} e^{int}F(p,t)\frac{dt}{2\pi},\qquad
c_n(p)=\int_{[0,1]}\lambda^{n-4}\sigma_p(d\lambda),\quad n\ge4,
\qquad 0\preceq\sigma_p([0,1])=c_4(p)\preceq MP.
\tag{DO10}
\]
先由 \(c_4\) 有界获得关于 Lebesgue 切向变量的 disintegration，再取全部整数 \(n\) 的共同好集合。矩阵测度可在二维 \(E\) 上用 trace 测度分解，极化恢复非对角项。没有对原始坏纤维 \(p=0\) 任意赋值。

下面给完整的尾矩分析。固定一个好 \(p\)，写 \(f(t)=F(p,t)|_E\)，\(s=1-\cos t\)。把 \(\sigma_p\) 分成 \([0,1/2)\) 与 \([1/2,1]\)，并在后一部分设 \(\nu=\lambda^{-4}\sigma_p\)。其质量至多 \(16M\)。高谱部分的 Poisson 混合生成所有 \(n\ge4\) 的高谱 Fourier coefficients；低谱系数几何衰减，余下有限低阶系数统一有界。因此作为矩阵测度，
\[
f(s)=A_p(s)+
\int_{[1/2,1)}\frac{1-\lambda^2}{(1-\lambda)^2+2\lambda s}\,\nu_p(d\lambda),
\qquad \|A_p\|+\|A_p'\|\le C M.
\tag{DO11}
\]
具体地，用 \(\cos nt=T_n(1-s)\)、\(\|T_n'\|_\infty\le n^2\) 和几何系数逐项求导，得到整个 \([0,2]\) 上的余项界。若有 \(\lambda=1\) 原子，Poisson 混合将产生正矩阵点质量；原有界密度与余项均绝对连续，\(\lambda<1\) 部分也由 Tonelli 绝对连续，所以该原子为零。\(\lambda=0\) 合法留在几何余项中，没有除零。

正积分随 \(s\) Loewner 单调递减，故存在与 \(i,p\) 无关的 \(\gamma\) 使
\[
f(s')-f(s)\preceq\gamma(s'-s)P\quad(0<s\le s'\le2).
\tag{DO12}
\]
对每个 \(\delta>0\)，Poisson kernel 在 \(s\ge\delta\) 的导数一致有界，故 \(\|\partial_s f\|\le C_\delta\) 对所有好切向纤维统一。连续代表继承 \(0\preceq f\preceq MP\)，所以正积分在 \(s\downarrow0\) 时有界单调收敛；得到该纤维的有限端点值。这一步仅依靠真实正尾矩，单独的非负 Fourier 系数并不足够。

## 4. 所有零面的规范值与正矩阵缺陷

由分别偶性，把 \(F\) 看作 \(s=(s_1,s_2,s_3)\in[0,2]^3\) 的函数。三个轴的上一节估计在内部紧矩形给一致弱偏导界，故有唯一的局部 Lipschitz 联合代表。令
\[
G(s)=F(s)-\gamma(s_1+s_2+s_3)P.
\tag{DO13}
\]
\(G\) 有界，且在每个坐标中 Loewner 单调不增。该性质先在好纤维成立，再由内部连续性延拓到所有内部纤维。

零面值由同时趋零的坐标取共同 \(\varepsilon\downarrow0\) 极限定义：在坐标偏序中，这是一条 cofinal 路径。有界单调实二次型经极化确定唯一矩阵极限。在全零角，
\[
G(\varepsilon,\varepsilon,\varepsilon)\preceq G(s)\preceq G(0)
\quad(0<s_j\le\varepsilon),
\]
正矩阵差的迹趋零，故其范数趋零。部分零面先用其余非零坐标的统一 Lipschitz 常数移动非零坐标，再对零坐标作相同夹逼；该常数不依赖趋零的其他坐标。高端 \(s_i=2\) 用远离零的导数界处理。这给整个闭立方体、因而整个 torus 上的规范连续代表。

于是 (DO8) 逐点延续。\(F(0)\) 与全部分量置换交换，在 \(E\) 上为标量（等价地，一个交换全部置换的实矩阵具有相同对角元及相同非对角元）。因此 \(F(0)=\kappa_RP\)。更关键的是
\[
\mathcal D(k):=\kappa_RP-F(k)+\gamma\sum_r s_rP
=G(0)-G(s)\succeq0.
\tag{DO14}
\]
这里正的是带有明确 \(\gamma\sum s_r\) 修正的缺陷；没有假定 \(F-\kappa_RP\) 为正。

## 5. 原生对角负尾、两个 alias 与二维 frame

固定不同 \(i,j,\ell\)，令 \(a_{ij}=e_i-e_j\) 表示分量空间中的向量，\(f_{ij}=a_{ij}^{\mathsf T}F a_{ij}\)。空间取
\[
v=e_i-e_j,\quad w=e_i+e_j,\quad
\Lambda=\mathbb Zv+\mathbb Zw+\mathbb Ze_\ell.
\]
\(\Lambda\) 指标为二。限制 \(Z_{ij}\) 到一个 anchor coset，所得 ordinary spectral density 记 \(H(\theta,\phi,\eta)\)，其法向层对应位移 \(nv\)。本 unit D3–D4 已给完整切向矩阵的
\[
c_n(\phi,\eta)\le0\quad(n\ge1)\quad\text{a.e. }(\phi,\eta).
\tag{DO15}
\]
再核查最近层：coset 基点为 \(r\)，中面为 \(v\cdot x=v\cdot r+n\)，高侧源端点最低投影为 \(v\cdot r+2n-1\ge v\cdot r+n\)。\(n=1\) 的 plane spins 可以用闭半空间 site RP，故本对象的负尾从一开始。此反射是原整数图的交换，不是以四十五度旋转产生的新晶格。

普通非负有界 \(H\) 的 Fejér 平均在零处非负，固定有限尾和后让阶数增长给
\[
\sum_{n\ge1}(-c_n)\le c_0/2.
\]
故 Fourier 尾绝对可和，并在好纤维上有
\[
H(\theta,\phi,\eta)-H(0,\phi,\eta)
=2\sum_{n\ge1}(-c_n)(1-\cos n\theta)\ge0.
\tag{DO16}
\]
这比一般保留一个不定短 lag 的版本略强，但后续只需它的非负下界。

指标二的准确 alias 恒等式为
\[
H(\theta,\phi,\eta)=\tfrac12\left[
f_{ij}\!\left(\tfrac{\phi+\theta}{2},\tfrac{\phi-\theta}{2},\eta\right)
+f_{ij}\!\left(\tfrac{\phi+\theta}{2}+\pi,\tfrac{\phi-\theta}{2}+\pi,\eta\right)\right].
\tag{DO17}
\]
坐标在这里依次是 \(i,j,\ell\)。可对每个 Fourier coefficient 检查：平均筛出 \(x_i+x_j\) 为偶，变量替换则给 \(nv+mw\)。两项缺一不可。右侧已连续，先与好纤维的绝对收敛代表匹配，再连续延拓，使 (DO16) 对全部 \((\phi,\eta)\) 成立；此后才允许令 \(\phi=0\)。

取 \(\theta=2t,\phi=0\)、\(0\le t\le\pi/2\)，利用每个坐标分别偶性，得
\[
H(2t,0,\eta)=\tfrac12[f_{ij}(t,t,\eta)+f_{ij}(\pi-t,\pi-t,\eta)].
\]
高 alias 的两个 \(s\) 坐标均由 \(2\) 变成 \(2-(1-\cos t)\ge1\)。上一节远离零的 \(s\)-导数界统一给
\[
|f_{ij}(\pi-t,\pi-t,\eta)-f_{ij}(\pi,\pi,\eta)|
\le C(1-\cos t).
\]
由 (DO16) 得低 alias 的下界，再结合 (DO12) 逐坐标的上界，得到
\[
|f_{ij}(t,t,\eta)-f_{ij}(0,0,\eta)|\le C(1-\cos t).
\tag{DO18}
\]
高 alias 若仅使用关于角度的 \(O(t)\) Lipschitz 界，将不足以证明此式；这里使用的是关于 \(s\) 的界。

由 \(G\) 的坐标单调性，以 \(s_* =\max(s_i,s_j)\) 的正方形夹逼任意矩形位置，得到
\[
0\le a_{ij}^{\mathsf T}[\mathcal D(k)-\mathcal D(k_\ell e_\ell)]a_{ij}
\le C(s_i+s_j).
\tag{DO19}
\]
当 \(s_*\le1\)，这是 (DO18) 的直接夹逼；当 \(s_*>1\)，\(\mathcal D\) 的全域有界性吸收进同一个右端。第三坐标 \(k_\ell\) 任意，常数统一。

现在处理此前不能遗留的轴矩阵。对 \(k=t e_\ell\)，使用另外两个极化 \(a_{i\ell},a_{j\ell}\) 的 (DO19)，其剩余坐标为零，得到
\[
a_{i\ell}^{\mathsf T}\mathcal D(te_\ell)a_{i\ell}
+a_{j\ell}^{\mathsf T}\mathcal D(te_\ell)a_{j\ell}\le C(1-\cos t).
\]
在 \(E\) 上有准确 frame 恒等式
\[
a_{i\ell}a_{i\ell}^{\mathsf T}+a_{j\ell}a_{j\ell}^{\mathsf T}-P
=\tfrac13(e_i+e_j-2e_\ell)(e_i+e_j-2e_\ell)^{\mathsf T}\succeq0.
\tag{DO20}
\]
因为 \(\mathcal D\succeq0\)，两个二次型之和控制其 trace，继而控制算子范数；所以轴矩阵为 \(O(1-\cos t)\)。回到 (DO19)，每个 \(a_{ij}\) 的全频率二次型都为 \(O(\sum s_r)\)。再用两个独立极化和相同 frame，得到
\[
\boxed{0\preceq\mathcal D(k)\preceq C\sum_r s_rP.}
\tag{DO21}
\]
(DO14) 立即给 (DO3) 的矩阵余项。Parseval 后在非负权 \(\sum s_r\) 中作 Cauchy–Schwarz，得到任意不同复源的 (DO4)。没有把矩阵二次型结论仅用于常数 polarization，也没有删去第三频率。

## 6. 本对象特有的普通正接触下界

以下下界不借用 peer 的最近邻键下界。对任意有限复系数 \(h_i(x)\)，令 \(X=\sum_{x,i}h_i(x)R_i(x)\)，并置 \(v_* =\operatorname{sech}^2(6\beta_c)\)。原 DLR 给
\[
\boxed{\operatorname{Var}_\mu X\ge\tfrac12v_*^2\sum_{x,i}|h_i(x)|^2.}
\tag{DO22}
\]
证明如下。固定一个 checkerboard 颜色，只保留出现在相应端点对中的有限个该色自旋，条件于其余全部自旋。被保留自旋之间没有最近邻边，所以条件独立。每点条件均值为 \(m_u=\tanh(\beta_c H_u)\)，条件方差 \(v_u=1-m_u^2\ge v_*\)。写 \(\sigma_u=m_u+\xi_u\)。

此颜色内部的每个距离二对展开为常数、线性项和 \(\xi_u\xi_v\)。条件乘积律下，不同 unordered pairs 的二次项相互正交，并与所有常数、线性项正交：即使两对共享一个端点，另一个端点仍以一次方出现且条件均值为零。每对 \(\{x-e_i,x+e_i\}\) 有唯一 midpoint 和 axis，因此没有不同 \((x,i)\) 在最高二次项上抵消。另一颜色的所有对在此条件化下已固定。

于是条件方差至少为该颜色全部对的 \(\sum|h_i(x)|^2v_{x-e_i}v_{x+e_i}\)，再取期望给 \(v_*^2\) 倍的相应系数平方和。对两种端点颜色分别所得两个下界相加并除以二，证明 (DO22)。这里只条件化有限组待更新自旋，未使用整个无限子格的形式乘积律。复源可直接用正交的 Hermitian 方差，或分实虚部。

对 \(X=\mathcal R(h)=R(Ph)\) 使用 (DO22)，结合 ordinary 有界乘子，得
\[
F(k)\succeq\tfrac12v_*^2P\quad\text{a.e. }k.
\]
以已经建立的规范连续角极限取 \(k\to0\)，得到 (DO3) 的严格 \(\kappa_R\) 下界。这是普通局部接触系数的非零性。严格分离的反射配对会准确消去这项，故它不提供分离 OS 范数、连续应力或 Ward 匹配系数的正下界。

## 7. 实际 OS、全张量与保留相位

对任一 (DO5) 所列原生反射，(DO7) 给相应 profile 变换 \(h\mapsto h^\theta\)，包含准确的分量置换和空间反射。\(P\) 与置换交换，整数 signed permutation 保持 NN Dirichlet 和，故
\[
D(Ph^\theta)=D(Ph).
\]
完整端点严格正支撑确保所有 anchor 也严格正；其反射 anchor 严格负。于是 \(\langle Ph^\theta,Ph\rangle=0\)。将 (DO4) 用于这两个源，ordinary contact 精确消失，再用原态 RP 的非负性，证明 (DO5)。这里使用 ordinary 双源余项，不对接触减后的 covariance 赋予正性。

实际 \(Q^0\) 的对角部分准确为 \(Q^0_{ii}=\beta_c(1-R_i)/2\)。若顶点源逐点 \(\sum_i E_{ii}=0\)，其对角收缩是
\[
T^0_{\rm diag}(E)=-\tfrac{\beta_c}{2}\mathcal R(E_{11},E_{22},E_{33}).
\tag{DO23}
\]
因此这一整个 diagonal sector 满足 (DO5)。另一方面，上一批 [shear-spectral-boundary.md](shear-spectral-boundary.md) SB20 已给相同实际 \(Q^0_{ij}\) 的全部 off-diagonal sector 对任意坐标 site/bond 面的 OS Dirichlet 界。保持 vertex 与真实 plaquette-center 的各自 anchor，按同一个坐标 OS Hilbert 空间的 triangle inequality 合并，得到
\[
\boxed{\quad
\|T^0(E)\|_\theta^2\le C\left[
\sum_iD(E_{ii})+2\sum_{i<j}D(E_{ij})\right].\quad}
\tag{DO24}
\]
这里 \(T^0(E)\) 是完整对称收缩，off-diagonal 项计两次；右边的常数已吸收有限分量因子。支撑要求逐分量检查其全部自旋端点。结论适用于任意有限复数/有符号 tensor profiles，常数对面位置统一，但只包括 pointwise-traceless 部分。没有给 scalar trace 加上此结论。

对固定 smooth 物理体源 \(E(a\cdot)\)，有 \(D(E(a\cdot))=O(a^{-1})\)，所以 (DO24) 给 raw 平方 OS \(O(a^{-1})\)。更一般的外态 \(A\) 仅通过
\[
|(T^0(E),A)_\theta|\le C\left[\sum_iD(E_{ii})+2\sum_{i<j}D(E_{ij})\right]^{1/2}\|A\|_\theta
\tag{DO25}
\]
配对，保留其实际 OS 范数。

这补齐 [retained-transport-response.md](retained-transport-response.md) RT19 中此前仅允许 off-diagonal 的限制。准确地，设 \(S_a=T^0(E(a\cdot))\) 的 smooth、紧支撑、pointwise-traceless profile 全部位于一个固定坐标面的负侧，标量 probes 全部位于正侧，且存在固定正物理间隙。令 \(\widehat S_a=\Pi S_a\)，沿用原偶子格条件均值 \(\Psi_a\) 和两倍原奇子格线性场 \(\Xi_a\)。若 \(|H_a|\le1\) 且仅依赖该正半空间内的奇自旋，则
\[
\boxed{\left|\nu[\widehat S_aH_a(e^{i\Psi_a(f)}-e^{i\Xi_a(f)})]\right|
\le C_{E,f}|b_a|a^{-2}.}
\tag{DO26}
\]
证明仍全部在原 \(\mu_c\) 中：条件投影等式把左边变成 \(\mu_c[S_aH_a(e^{i\Psi}-e^{i\Xi})]\)；取近似该物理面的整数 site 反射，小 \(a\) 下全部 stress 端点和条件均值的一层 collar 仍在相应开半空间。原 OS Cauchy–Schwarz 中 stress 因子由 (DO24) 为 \(O(a^{-1/2})\)，外态普通 L² 范数由 RT13 为 \(O(|b_a|a^{-3/2})\)。其积即 (DO26)。没有给 \(\Pi\) 假设 OS contraction，也没有让 \(H_a\) 依赖另一侧。对目标 \(b_a=ca^{3-\Delta}\)、\(1/2<\Delta<1\)，误差 \(O(a^{1-\Delta})\) 消失，无需矩前提 M。

一般 SCT shell 未必与全部外源由同一坐标面分离；(DO26) 不处理这种重叠几何，更不处理 scalar trace、应力匹配或 nonlinear RN remainder。它只关闭完整 traceless tensor 在上述真实分离情形中的相位线性化。

## 8. 一个确已改善的轴谱结论及其边界

全矩阵余项还给同一实际 \(\mathcal R\) 的每个坐标零切向纤维更强的谱事实。由连续 \(F\) 和 (DO10)，好点 \(p\to0\) 的有限正矩阵测度有弱极限；全部 Hausdorff 矩由 \(\int e^{int}F(0,t)dt/(2\pi)\)、\(n\ge4\) 唯一固定，故规范测度 \(\sigma_{i,0}\) 唯一。不是 sharp 零动量 Hilbert 向量。

对其 Poisson 分解作 \(s=1-\cos t\) 的零点差商，正积分部分准确为
\[
\int_{[1/2,1)}\frac{2\lambda(1+\lambda)}{(1-\lambda)[(1-\lambda)^2+2\lambda s]}\,\nu_{i,0}(d\lambda),
\quad \nu_{i,0}=\lambda^{-4}\sigma_{i,0}.
\]
它随 \(s\downarrow0\) Loewner 单调增加。由 (DO3) 的轴向 \(O(s)\) 模连续性与余项有界导数，其 trace 一致有界。因此单调收敛给真实原模型的
\[
\boxed{\quad\int_{[1/2,1)}(1-\lambda)^{-3}\operatorname{tr}_E\sigma_{i,0}(d\lambda)<\infty.\quad}
\tag{DO27}
\]
这不是对 OS Dirichlet 的必要条件主张；这里由已经独立证明的更强 ordinary quadratic modulus 推出。正谱立即给
\[
\operatorname{tr}_E\sigma_{i,0}([1-\varepsilon,1])=o(\varepsilon^3),
\qquad
\|\widehat F_i(n)\|=o(n^{-3}),
\quad n\to\infty.
\tag{DO28}
\]
这里 \(\widehat F_i(n)=\int e^{int}F(te_i)dt/(2\pi)\)。前式把小区间的逆三次矩积分提出 \(\varepsilon^3\)，后式对 \(n^3\lambda^{n-4}(1-\lambda)^3\) 用有界支配收敛；远离一的谱指数衰减。有限逆三次矩并不蕴含任何固定 \(O(\varepsilon^{3+\eta})\) 或四次质量。本稿未把这一更细 Eg 轴谱升级为六次联合低能质量或 raw \(O(1)\)。

## 9. 来源、失败边界与接续

本批已完整读取当前 ENTRY.md、input/problem.md、input/README.md 及 open-estimate.md §12；原 AGENTS.md 规则与 root 核对的基线相同，未读 AGENTS2.md。未改变原题的模型、全序列量词、非 Gaussian 要求或全部 Möbius 协变目标。

采用和复核的直接来源如下；所有 peer 文件均在本稿首部固定 commit 获取全文：

| 输入 | 本稿的采用范围 | 固定 Git blob |
|---|---|---|
| 本 unit diagonal-shear-variance.md 及独审 | D1–D12 全文；ordinary signed 矩阵输入、原生对角 lag 1、实际 \(Q^0\) 系数 | 主稿 `251805bf719fb5d9de50b1a25a3329df548dafd7`；独审 `89b3c9d45e2462666e45810527a94d16bce9aaaa` |
| peer 3.3.5 symmetric-contact.md | 全文读；采用 SC9–SC39 的矩阵正尾、规范零面、双 alias 与 frame 证明方法；不采用其 NN 下界为本对象下界 | `a9b34f065952dd8a0e3788cee346935586a7cc1f` |
| peer 3.3.5 review-symmetric-contact.md | 全文读；核对正尾 lag 4、零面构造、high-alias 关于 \(s\) 的导数、全矩阵量词 | `72b6acb8e66ba64ea7a8df18c43340e5f2a8f777` |
| 本 unit shear-contact-spectrum.md C4–C12 | 此次重读正坐标转移/规范尾谱和 Poisson 差商；此前已全文审读主稿及独审 | `fabd8bf072be5479eeabdb5d68085a65bdaaa313` |
| 本 unit shear-spectral-boundary.md SB1–SB26 及独审 | 已全文读；只在 DO24 合并其已审 all-coordinate off-diagonal OS | 主稿 `dc840b8bb5332418f015b2573583691568e6ebe9`；独审 `daf27c10b8423f6d00197fa6fa1b520bcb14928e` |
| 本 unit retained-transport-response.md RT1–RT19 | 此次重读；此前本人已完成全稿非作者独审，采用 RT13 的实际无 M 相位差 | `e04b2f5ee8aae8b1ed64feb409148bf0cbddc031` |

此次没有采用 peer 后续点核 fusion、raw \(O(1)\) 或 trace 结论，也没有为了新对象重跑旧 scalar Hardy 或旧谱 bootstrap。新风险均为解析量词与矩阵正性，故没有添加仅复述实现的数值测试。

三条失败边界保留为准确接续记录：第一，普通 \(\ell^2\) 方差本身只给体积阶；提升依赖正坐标谱、原生对角负谱和两个 alias 的全部结构，少一个 high alias 就不能推出 (DO18)。第二，\(\kappa_R>0\) 的二次 chaos 证明只支付普通接触，分离后该项恰为零，不能充当 \(Z_T\ne0\) 的证据。第三，任意法向、scalar trace、SCT shell 的重叠源和实际 Ward/RN matching 仍未闭合；(DO24) 把先前 full traceless coordinate OS 缺口关闭，不等于完整共形协变。

最有价值的下一步应在同一全 tensor 上检查真实 signed Ward source 与这份二维动量余项是否还有附加抵消，或为 SCT shell 建立能保持原符号、可用同一坐标面分离的分解及可和误差。仅重复 smooth-body \(D=O(R)\) 不能支付剩余的一个尺度幂。
