# 第四十五批：真实邻点对预算与三种距离的分离

Unit **Ising 3.3.10** · 2026-10-13 UTC。数学主稿已在唯一完整独审 scoped PASS、零数学 R1，并经 root 与主要作者实际完整接收后采用。root 已实际完整接收最终报告、采用范围、来源内容与文档 handoff；来源采用已读原串逐字节复核后的完整组成接收，未冒称再次阅读全文序列化。B45 远端发布等待随后实际执行。

主稿：[真实邻点对响应预算][CP]。完整证据链见[独立审阅][Review]、[来源与接收记录][Source]与[采用范围][Scope]。

## 1. 本批已经得到什么，仍缺什么

本批把原临界模型的完整保留端点删点损失，与**每次真实删点之后的图上，邻点对能量协方差的非负总预算**作一致双边比较。随后证明两类短距离贡献可以去掉：源端点接近正在删除的顶点，以及两个源端点彼此接近。两类去除都有明确趋零误差，保留原完整 Gaussian、原方差和全部实数尺度。[CP，第 2–8 节][CP]

记 \(\mathfrak d_R\) 为普通 RI 强度 \(\alpha/R\) 下归一化的真实保留端点损失，\(\mathfrak t_R\) 为三种距离同时大于确定性半径 \(M_R\) 的剩余协方差预算，则
\[
 c_-\mathfrak t_R\le\mathfrak d_R
 \le c_+\mathfrak t_R+c_+\varepsilon_R,
 \qquad \varepsilon_R\longrightarrow0,
\]
其中 \(c_-,c_+>0\) 只依赖原 \(\beta_c\)。这使正宏观响应成为一个明确的、真实后继图上的分离预算问题；**本批没有证明这个剩余预算具有正的下极限**。原三维临界 Ising 的非高斯共形标度极限仍然 **OPEN**。[CP33–44][CP]

本批另给出两种有限图充分下界：源剖面的 determinant/TV 证书，以及指定切口的配分函数比证书。六环例子说明 TV 证书可以为零而真实协方差严格为正，因此不能把这项充分条件升级为必要条件。[CP45–47][CP]

## 2. 原模型、源和法则始终固定

物理模型是 \(\mathbb Z^3\) 上原零外场最近邻 Ising，在自己的临界耦合 \(\beta_c\)；每条保留物理边保持这一耦合。\(G_D\) 表示诱导保留图 \(D\) 上的 canonical free 两点函数，端点缺失时延拓为零。最终使用
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 V_R=\sum_{x,y}w_R(x)w_R(y)G_{\mathbb Z^3}(x,y),
 \qquad R\ge1\text{ 为实数}.
\]
有限及可数删点比较先对任意固定非零、非负 \(w\in\ell^1\) 建立，\(V_w\) 始终是原完整图方差；没有换用紧支撑源或一个假设的方差幅度。[CP1、CP21–26][CP]

障碍为原普通 random interlacement（RI），探针每条有向最近邻边的速率为一，\(g=(-\Delta)^{-1}\)、\(\gamma=g(0)\)。其精确单点占据概率是
\[
 p_u=P(v\in\mathcal O^u)=1-e^{-u/\gamma}.
\]
近删点上界只在逐实现的确定性上界之后使用这个边际；没有把相关 RI 换成独立坐标删点。对各实数 \(R\) 分别成立的期望不等式也不要求障碍跨 \(R\) 共用一个耦合。[CP2、CP29–31][CP]

## 3. 有限复制论证为什么恰好给系数一

在任意有限零场铁磁图 \(K\) 上，令 \(U_z=\sum_xz_x\sigma_x\)、\(z\ge0\)，并记
\[
 C_K(x,y;a,b)=\operatorname{Cov}_K(\sigma_x\sigma_y,\sigma_a\sigma_b),
 \qquad C_K(z;a,b)=\sum_{x,y}z_xz_y C_K(x,y;a,b).
\]
对每个偶集合 \(A\)，本批证明
\[
 0\le\operatorname{Cov}_K(U_z^2,\sigma_A)
 \le\sum_{\{a,b\}\subseteq A} C_K(z;a,b).
 \tag{R45.1}
\]
外层邻点对是无序对，每对仅计一次；源端点 \(x,y\) 的展开是有序二重和。[CP3–10][CP]

证明先用有限 switching 得到奇集合 star 界。若 \(B\) 为奇集而 \(x\notin B\)，带源 \(\{x\}\cup B\) 的 current 必须把 \(x\) 连到某个 \(a\in B\)。加上独立 sourceless current、取并集上界，再 switching，得到
\[
 \langle\sigma_x\sigma_B\rangle
 \le\sum_{a\in B}G(x,a)\langle\sigma_{B\setminus\{a\}}\rangle
 \le\sum_{a\in B}G(x,a).
\]
若 \(x\in B\)，右侧已有 \(G(x,x)=1\)，同一上界成立。这里有限 switching 的原始出处及完整有限推导均明确保留。[CP5–6][CP]；原始有限 switching 见 [ADS, Lemma 2.2][ADS]

取两个独立副本 \(\sigma,\sigma'\)，条件于 \(\tau_q=\sigma_q\sigma'_q\)。\(\tau=+1\) 与 \(-1\) 两侧上的条件自旋独立，侧内耦合为 \(2J\)，跨侧边消失。这只是两个有限 Hamiltonian 相加的恒等式。利用
\[
 \operatorname{Cov}(X,Y)=\tfrac12 E[(X-X')(Y-Y')],
\]
只有 \(x,y\) 分居两侧、\(A\) 在每侧的基数均奇时才有贡献，其条件贡献恰为两个侧内自旋期望之积的两倍。分别使用奇集 star 界后，对固定无序 \(\{a,b\}\) 仅存在一种与 \(x,y\) 两侧相容的方向；这一项正是同一复制公式中的 pair 协方差。因此两边共有的系数二相消，R45.1 的比较系数为一。[CP7–10][CP]

重复标签由 \(G(x,x)=1\) 处理；\(x=y\) 时两边为零。\(2\beta_c\) 从未进入任何无限体积唯一性或临界性断言。

## 4. 真正删星的分母与统一常数

令 \(H\) 为原耦合的有限诱导图，删除 \(v\)，得到 \(K=H-v\)。固定 \(z_v=0\)，邻集 \(N=N_H(v)\)、度数 \(d\le6\)，并令 \(t=\tanh\beta_c\)。精确积分自旋 \(\sigma_v\) 给
\[
 d_H(v;z)=\langle U_z^2\rangle_H-\langle U_z^2\rangle_K
 =\frac{\displaystyle\sum_{\substack{A\subseteq N\\|A|\ge2\ \mathrm{even}}}
 t^{|A|}\operatorname{Cov}_K(U_z^2,\sigma_A)}{Q_{K,N}},
\]
\[
 Q_{K,N}=\sum_{\substack{A\subseteq N\\|A|\ \mathrm{even}}}
 t^{|A|}\langle\sigma_A\rangle_K,
 \qquad 1\le Q_{K,N}\le q_d(t),\quad
 q_d(t)=\frac{(1+t)^d+(1-t)^d}{2}.
\]
分子、分母均属于真实删后图 \(K\)。保留所有二元项给下界；用 R45.1 控制更大的偶集，对一个固定 pair 的剩余偶子集求和给 \(q_{d-2}\)。于是
\[
 c_- B_H(v;z)\le d_H(v;z)\le c_+B_H(v;z),
 \qquad B_H(v;z)=\sum_{\{a,b\}\subseteq N_H(v)} C_{H-v}(z;a,b),
\]
\[
 c_-:=\frac{t^2}{1+15t^2+15t^4+t^6},\qquad
 c_+:=t^2(1+6t^2+t^4).
 \tag{R45.2}
\]
这是度数至多六时的固定正比较常数。度数为零或一时，cosh 更新因子是常数，损失和预算均为零；单个非零源的 \(U_z^2\) 也恒定。因而这里没有虚构一个普遍的“单剖面平方下界”，也没有比较两个不同背景图上的 pair response。[CP11–15][CP]

## 5. 双 current 通道与两点剖面证书

有限图 current 权重是 \(\prod_e J_e^{n_e}/n_e!\)，源标签按对称差消去。源分区函数为零时保留未归一化的和，不把不存在的概率单独定义为一个数。固定总 current、给边副本编号并作红蓝着色，可逐项核对 switching 的可行奇源分配具有相同着色数，没有额外因子二。[CP16–18][CP]

对不同 \(a,b\)，精确公式保留两个通道：
\[
 \begin{aligned}
 C_K(x,y;a,b)
 &=G_K(x,a)G_K(y,b)P_K^{xa,yb}(a\not\leftrightarrow b)\\
 &\quad+G_K(x,b)G_K(y,a)P_K^{xb,ya}(a\not\leftrightarrow b).
 \end{aligned}
 \tag{R45.3}
\]
源对退化时仍按标签出现次数进行分量奇偶计数。两个配对的共同连接质量 \(T\) 满足
\(0\le T\le\min(A_1,A_2)\)，故
\[
 C_K(x,y;a,b)=A_1+A_2-2T\ge|A_1-A_2|.
\]
只有在完整有序 \(x,y\) 求和后交换两个端点，才能将 R45.3 合并成两倍一个通道。点态公式不能直接乘二。[CP17–19][CP]

写实际图剖面 \(F_a=\sum_xz_xG_K(x,a)\)，当 \(F_a>0\) 时设 \(\mu_a(x)=z_xG_K(x,a)/F_a\)。逐项 determinant 的绝对值给
\[
 C_K(z;a,b)\ge
 2F_aF_b\operatorname{TV}(\mu_a\otimes\mu_b,\mu_b\otimes\mu_a)
 \ge2F_aF_b\operatorname{TV}(\mu_a,\mu_b).
 \tag{R45.4}
\]
零剖面质量对应零项。此下界是充分证书。无限图的陈述只通过有限自旋相关及其加权 current 质量的极限传递；没有从局部弱收敛推出无限 current 的全局不连接事件极限。[CP20、CP27、CP36][CP]

## 6. 固定最终源，才有真实可数预算与无删点个数的尾界

先固定一个任意有限或可数障碍 \(S\)，从开始就使用最终源
\(z=w1_{\mathbb Z^3\setminus S}\)。按每个顶点具有有限前驱的径向顺序枚举 \(S=\{v_1,v_2,\ldots\}\)，令 \(H_j=\mathbb Z^3\setminus\{v_1,\ldots,v_j\}\)。预算定义为
\[
 \mathcal B_n(S;w)=\sum_{j\le n}
 \sum_{\{a,b\}\subseteq N_{H_{j-1}}(v_j)} C_{H_j}(z;a,b).
 \tag{R45.5}
\]
未来仍会删除的顶点，源系数已经为零。延长前缀时，先前每项的图与源完全不动，所以这个非负和确实单调增加；这与“协方差随任意背景变更单调”是两种不同的命题。[CP21–24][CP]

先在固定诱导图中通过有限 free exhaustion 传递有限相关恒等式，再以固定可和源控制尾部。逐次删星望远镜和给
\[
 c_-\mathcal B_n\le G_E(z,z)-G_{H_n}(z,z)\le c_+\mathcal B_n,
 \qquad 0\le\mathcal B_n\le V_w/c_-.
\]
要把方差极限识别为真正的最终补域 \(D=E\setminus S\)，还需已发表的 [ORM14–15][ORM] 一致诱导域逼近：当 \(H_n\) 与 \(D\) 在内盒 \(J_L\) 上相同时，
\[
 0\le G_{H_n}(z,z)-G_D(z,z)\le E_L(w)\longrightarrow0.
\]
这里先固定源与障碍，再取域极限；只使用定性的原临界零磁化输入，没有额外衰减速率。由此得到
\[
 c_-\mathcal B(S;w)\le d_E(S;w)
 :=G_E(z,z)-G_{E\setminus S}(z,z)
 \le c_+\mathcal B(S;w).
 \tag{R45.6}
\]
计数和、有限 free 逼近及固定枚举给出可测性；统一上界支付期望极限。预算的数值可以依赖删除顺序，比较常数不依赖顺序。[CP24–27][CP]

源尾问题通过逐项核界解决。对有限前缀 \(F\) 的预算核 \(K_F(x,y)\)，代入 \(\delta_x+\delta_y\)，利用对角响应为零并消去共同的有序交叉系数二，得到
\[
 0\le K_F(x,y)\le c_-^{-1}
 [G_E(x,y)-G_{E\setminus F}(x,y)]\le c_-^{-1}G_E(x,y).
\]
这不是协方差差矩阵的 PSD 或 Loewner 比较。对 \(0\le p\le q\)、\(\|q\|_1\le W\)，将 \(q_xq_y-p_xp_y\) 分成两项非负乘积，便有
\[
 0\le\mathcal B_F(q)-\mathcal B_F(p)
 \le2c_-^{-1}W\|q-p\|_1.
\]
因此有限窗口源 \(z_N=w1_{E\setminus(S\cap J_N)}\) 与最终源的预算差至多
\[
 2c_-^{-1}\|w\|_1\sum_{x\notin J_N}w_x\longrightarrow0.
 \tag{R45.7}
\]
**没有 \(|S\cap J_N|\) 乘在源尾前面**，通常有限窗口源预算与固定最终源预算有相同极限。[CP26a–c][CP]

## 7. 普通 RI 下，近删点贡献的常数为什么是 60

以下全部距离取 \(\ell^1\)，定义 \(\chi_L=\sum_{|h|_1\le L}G_E(0,h)\)。将每次预算展开为有序源端点和，保留 \(|x-v_j|_1\le L\) 或 \(|y-v_j|_1\le L\) 的部分，得到 \(\mathcal B^{\rm near}\)；其余部分非负。[CP28][CP]

先逐实现用有限四点的两通道上界，再只对其中的两点因子用 GKS，将实际图因子上界为原全图因子，并把邻集扩大到原六个邻点。固定偏移 \(r,f\) 时，平移不变性和原协方差的 Cauchy–Schwarz 给
\[
 \sum_v w(v+r)(G_E*w)(v+f)\le V_w.
\]
这是两个平移线性自旋量的协方差界，两者方差均为 \(V_w\)。所有随机依赖已在上界中消去，剩下 \(1_{\{v\in\mathcal O^u\}}\) 后才取期望。[CP29–30][CP]

六个方向各出现在五个无序邻点对中。两个“哪一个源端点近”的选择与两个 current 上界通道相加，精确得到
\[
 \frac{E\mathcal B^{\rm near}(\mathcal O^u;w,L)}{V_w}
 \le 10p_u\sum_{e\sim0}\sum_{|r|_1\le L}G_E(r-e)
 \le60p_u\chi_{L+1}.
 \tag{R45.8}
\]
整个估计仅用原 RI 单点边际；没有条件占据率下界或独立坐标 Jensen 步骤。[CP31][CP]

在 \(u_R=\alpha/R\) 下，若 \(\chi_{L_R+1}=o(R)\)，近块消失，完整保留响应的正下极限等价于远源预算的正下极限。仅用 \(G\le1\) 就允许 \(L_R\to\infty\)、\(L_R=o(R^{1/3})\)。此外，完整方差损失
\(\mathfrak l_R=1-EV_{w_R}(E\setminus\mathcal O^{\alpha/R})/V_R\)
与保留响应的差只是端点被占据的费用：
\[
 0\le\mathfrak l_R-\mathfrak d_R
 \le2p_{\alpha/R}\le\frac{2\alpha}{\gamma R}.
 \tag{R45.9}
\]
这把正下极限条件传回原完整 Gaussian 方差损失，但没有将静态响应自动等同于强度积分的响应测度。[CP32–36][CP]

## 8. 全实数 Gaussian 重叠使对角尺度可忽略

第二类可去除贡献是 \(|x-y|_1\le M\) 的源对角带，与源到删点的距离不同。可数预算的逐项核仍满足 \(0\le K_S(x,y)\le c_-^{-1}G_E(x,y)\)、\(K_S(x,x)=0\)，故每个障碍实现均有
\[
 \mathcal B^{\rm pair}(S;w_R,M)
 \le c_-^{-1}\sum_{|h|_1\le M}G_E(h)A_R(h)
 \le c_-^{-1}\chi_M\|w_R\|_2^2,
\]
其中 \(A_R(h)=\sum_x w_R(x)w_R(x+h)\)，最后一步是平移源的普通 \(\ell^2\) Cauchy–Schwarz。此界不使用任何 RI 几何。[CP37–38][CP]

此处明确采用原临界磁化率不可求和这一经典接口：\(\sum_hG_E(h)=\infty\)。主要作者和独审分别在 [AD v4][AD] 的适用范围及 Proposition 5.2 后文核对了原 Ising、\(d>2\) 的陈述；并未把该论文四维主定理移植到三维，也未重新证明其背后的 sharpness。[CP39、完整独审第 2、9 节][Review]

完整 Gaussian 配方后精确满足
\[
 A_R(h)=e^{-|h|^2/(4R^2)}\sum_xe^{-|x+h/2|^2/R^2}.
\]
以移位格点为中心、边长 \(1/R\) 的小立方体铺满 \(\mathbb R^3\)，用均值定理及可积的 Gaussian 梯度包络，求和后的 Riemann 误差为 \(O(1/R)\)，尾部也包含在内。因而每个固定 \(h\) 都有 \(A_R(h)/A_R(0)\to1\)，且 \(R\) 遍历所有实数。[CP40][CP]

令
\[
 v_R=\frac{V_R}{\|w_R\|_2^2}
 =\sum_hG_E(h)\frac{A_R(h)}{A_R(0)}.
\]
先保留任意固定有限个非负项，再使这些有限部分和任意大，即得 \(v_R\to\infty\)。这个论证不交换发散全和与极限，不要求 \(v_R\) 单调，也不支付一个临界纯幂或正幅度。[CP41][CP]

## 9. 明确的三距离余项与显式误差

取
\[
 M_R=\left\lfloor\min\{R^{1/4},v_R^{1/6}\}\right\rfloor.
 \tag{R45.10}
\]
因为 \(R,v_R\ge1\)，半径至少为一；由于两者发散，\(M_R\to\infty\)。只用 \(G\le1\) 及包含 \(\ell^1\) 球的立方体计数，便有
\[
 \frac{\chi_{M_R}}{v_R}\le\frac{27}{\sqrt{v_R}},\qquad
 \frac{\chi_{M_R+1}}{R}\le125R^{-1/4}.
\]
\(27\) 与 \(125\) 分别来自 \((2M+1)^3\le27M^3\)、\((2M+3)^3\le125M^3\)。[CP42][CP]

在原实际后继图预算中，仅保留
\[
 \min\{|x-v_j|_1,|y-v_j|_1,|x-y|_1\}>M_R
\]
的非负项，定义
\[
 \mathfrak t_R=\frac1{V_R}E\!\sum_j
 \sum_{\{a,b\}\subseteq N_{H_{j-1}}(v_j)}
 \sum_{\substack{x,y\notin\mathcal O^{\alpha/R}\\
 \min(|x-v_j|_1,|y-v_j|_1,|x-y|_1)>M_R}}
 w_R(x)w_R(y)C_{H_j}(x,y;a,b).
 \tag{R45.11}
\]
去掉的两类块可以重叠；并集上界已经足够。结合 R45.8 与对角带界，得到
\[
 0\le\frac{E\mathcal B}{V_R}-\mathfrak t_R
 \le\varepsilon_R
 :=\frac{7500\alpha}{\gamma}R^{-1/4}
   +\frac{27}{c_-\sqrt{v_R}}\longrightarrow0,
\]
\[
 c_-\mathfrak t_R\le\mathfrak d_R
 \le c_+\mathfrak t_R+c_+\varepsilon_R.
 \tag{R45.12}
\]
其中 \(7500=60\times125\)。再加 R45.9 的端点费用，原完整方差损失与 \(\mathfrak t_R\) 的正 liminf 条件等价，适用于每个固定 \(\alpha>0\) 和全部实数 \(R\to\infty\)。固定正比较常数并不意味着这些量的数值极限相等或存在。[CP43–44][CP]

这里有两个必须保留的边界。第一，\(M_R\le R^{1/4}\)，三种距离共同发散仍不是固定比例 \(cR\) 的分离。第二，\(|x-y|>M_R\) 的联合限制耦合两个源端点；虽然条件在 \(x,y\) 交换下对称，使有限两通道仍可合并，但不能把它写成两个独立截断剖面的乘积。在此余项中 \(x,y,a,b\) 确实互异，而无限图解释仍通过加权自旋协方差极限。[CP43–44][CP]

**没有获得 \(\liminf_{R\to\infty}\mathfrak t_R>0\)。** 真实删后图上的远源剖面因子与 current 分离因子都缺少足够的下界。排除可忽略贡献本身不能建立这个正预算。

## 10. 两个有限下界证书各自还缺什么

### 10.1 TV 为零并不迫使真实协方差为零

取 \(a=e_1,b=e_2,x=e_1+e_2,p=e_1+e_3,q=e_2+e_3,y=e_3\)。这六点的诱导最近邻图恰是 \(a-x-b-q-y-p-a\) 六环；加入 \(v=0\)，新增邻边恰连到 \(a,b,y\)。在这个**有限七顶点图**中，最终删除 \(\{v,a,b,p,q\}\) 并先删 \(v\)，保留源仅在 \(x,y\)，系数取它们的原 Gaussian 值。这不是在整座无限晶格只删五点后宣称其余 Gaussian 源都消失。[CP45、独审第 10 节][Review]

交换坐标轴一、二固定 \(x,y\) 而交换 \(a,b\)，故 \(\mu_a=\mu_b\)，R45.4 的两个 TV 均为零。但第一 current 只取边 \(x-a\)，第二只取路径 \(y-q-b\)，就给一个总权重 \(\beta_c^3>0\) 的不连接事件。反向有序源对同样成立，因此
\[
 C_K(z;a,b)\ge\frac{4z_xz_y\beta_c^3}{(Z_K^\varnothing)^2}>0.
\]
这校准的是有限证书的非必要性，并未产生原 RI 平均的宏观下界。[CP45][CP]

### 10.2 指定切口必须支付共同正常化，并保留切后剖面

在有限图 \(K\) 中选择顶点分割 \(A\sqcup A^c\)，\(a\in A,b\in A^c\)。令 \(K^{\rm cut}\) 删除全部跨边但保持相同顶点集，包含所有孤立点。只保留两个 currents 均不使用跨边的非负项，得到
\[
 C_K(z;a,b)\ge
 2\left(\frac{Z_{K^{\rm cut}}^\varnothing}{Z_K^\varnothing}\right)^2
 F_{K^{\rm cut},z}(a)F_{K^{\rm cut},z}(b)
 \ge 2\operatorname{sech}^2\!\bigl(J(\partial A)\bigr)
 F_{K^{\rm cut},z}(a)F_{K^{\rm cut},z}(b).
 \tag{R45.13}
\]
物理配分函数为 \(2^{|V|}Z_K^\varnothing\)，相同顶点集使自旋计数因子完全相消。切图中翻转整个 \(A\) 保持 Gibbs 权重而反转跨边能量，于是配分函数比等于该能量的 cosh 期望，至多 \(\cosh J(\partial A)\)；两个 currents 产生平方。[CP46–47][CP]

右侧必须是**切后图自己的剖面**。用 GKS 得知它不超过全图剖面，不能据此把下界右侧换成更大的全图量。跨边耦合总和很大时，显式费用也可能很差。当前没有证明普通 RI 提供足够典型的低费用分割，并同时留下两个足够大的剖面。

## 11. 形成、完整独审、采用与剩余原始目标

本批形成作者为 `/root/critical_profile_quantitative`、其有限代数协作者 `/root/critical_profile_quantitative/pair_covariance_certificate` 与 `/root`。有限 switching、重复标签、系数一复制证明、有限证书和六环校准属于作者侧合作；root 的固定最终源可数预算及 Gaussian 分离半径同样属于形成贡献。本文档整合者 `/root/batch44_author_recovery` 在 B45 仅负责文档，**没有数学形成，也不增加独审票**。[Source][Source]

唯一完整独审由 `/root/batch45_review_recovery` 完成，覆盖冻结主稿全部 559 行、十二节、CP0–47、CP26a/b/c 及全部无编号论证，结论为 scoped PASS、零数学 R1。先前 `/root/protected_patterns_continuation` 因连续服务中断未交付完整票；其不完整记录和别批审阅不转为本批票。root 与主要作者分别实际全文接收了审票 170 行、handoff 403 行，主要作者接受回执亦已被 root 完整接收。[Review][Review] [Scope][Scope]

采用时仅修改主稿 **LF 3**，其余 **558 LF** 与独审初冻逐字一致。状态段明确：writer 与 child 的“未读 B44”是他们个人形成来源范围；root 另行参与过 B44。B44 没有成为本批数学前提。初始 source、freeze、镜像及审票保留原历史状态，未来动作没有回填到旧原串。[Scope][Scope]

外部数学接口保持可核查的范围：有限 switching、[ORM14–15][ORM] 的固定源一致诱导域逼近及其定性临界零磁化前提，以及 [AD v4][AD] 的原临界不可求和陈述。作者和独审各自的全文或选段阅读被分别记录；文档整合者完整接收来源账，不因此继承任何人的底层 primary 全文阅读。九份必要原串各保留一次，其中初始 source 内已有的三个完整形成原文不再额外复制；没有递归复制前批 source 或再次嵌入整票。[Source][Source]

[第 44 批发布回执][Pub44]记录提交 `083e9b20b8dcbf4295ed89324e36c4b4d9bc241b`、root 于 01:43:16 UTC 的 exact main/immutable 读回及 own tree 的 504 个 blobs。这里仅接收该回执作为发布基线，没有代称文档整合者重新执行远端审计。root 已于 02:18:12 完整读取最终报告 316 LF、02:15:40 完整读取 scope 71 LF、02:18:24 完整读取文档 handoff 714 LF；来源全部外围与九份输入元数据于 02:15:47 阅读，九份此前已全文读取的原串于 02:18:12 再核对逐字节相同，完成完整内容的组成接收。九份输入原串保持不变，最终文档 handoff 另保存完整原串一次；精确状态逆向列在来源外围。B45 发布尚待实际执行。

剩余核心量是原 \(\alpha/R\) 障碍、原 \(w_R,V_R\) 及真实更新图下的 \(\mathfrak t_R\)。本批证明了等价条件与趋零误差，未支付其正下极限。native 容量或 Binder/non-Gaussian 正裕度、唯一临界指数与幅度、完整实网格场及混合矩收敛、OS/clustering 与 Möbius/SCT 协变性也都没有由这些比较自动得到。原始联合问题继续 **OPEN**。

[CP]: ../work/critical-neighbor-pair-response-budget.md
[Review]: ../msg/batch45-critical-neighbor-pair-response-budget-review.md
[Source]: ../input/batch45-source.json
[Scope]: ../msg/review-batch45-scope.md
[ORM]: ../work/obstacle-response-measure.md
[ADS]: https://www.unige.ch/~duminil/publi/Ising3d.pdf
[AD]: https://arxiv.org/html/1912.07973v4
[Pub44]: publication-batch-44.json
