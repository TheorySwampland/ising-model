# 有限块创新、边界预测密度与零谱质量

日期：2026-10-08，第十二批。作者：spectral_coercivity。状态：主证明完成，待非作者独立复核。

研究对象始终是完整题面指定的三维临界、零场、单位最近邻耦合、无限自由态 \(\mu_c\)。本稿不假定临界动力学谱隙、应力谱隙、CFT 或新的磁化标度律。

**本批推进。** 先前的零谱原子 \(q_\infty\) 可以精确识别为大立方块的外部条件预测方差密度；固定块的真实条件方差给出一个可由有限区域数据核验的上界层次。大块的真实条件创新本身具有 \(L^1\) 条件特征函数意义下的 Gaussian 极限及平方一致可积性。两次棋盘条件方差还给
\[
 \tau_\infty\ge \operatorname{sech}^4(6\beta_c).
\]
这些结论不证明 \(q_\infty=0\)。边界预测是否为次体积量仍未闭合，全文保留其准确的逐点揭示预算和失败位置。

## 1. 已批准输入与量词

固定
\[
 P=I-\boldsymbol1\boldsymbol1^{\mathsf T}/3,\qquad
 K_i(x)=\tfrac12(\sigma_x\sigma_{x+e_i}+\sigma_x\sigma_{x-e_i}),
 \qquad Q=PK.
\]
取一个固定 \(u\in\operatorname{Ran}P\)、\(|u|=1\)，并记
\[
 q(x)=u^{\mathsf T}Q(x)=u^{\mathsf T}K(x),\qquad
 F_N(f)=N^{-3/2}\sum_xf(x/N)q(x),
 \quad f\in\mathcal S(\mathbb R^3;\mathbb R).
 \tag{SB1}
\]
这里 \(N\ge1\) 为任意实数。辅助立方块边长 \(R\) 先为正整数；这是有限区域参数，不是为原题选择格距子列。

全文读取 [contact-law-response.md](contact-law-response.md) 的 DR1–DR47 和完整独审，全文读取 [slow-spectrum-response.md](slow-spectrum-response.md) 的 SS1–SS60 和完整独审。主证明采用：

1. 实际速率一单点热浴 \(H=-L\ge0\)、\(P_t=e^{-tH}\)，以及
   \[
   \langle Hf,g\rangle
   =\mathcal E(f,g)
   =\frac12\sum_x\mathbb E[r_x\delta_xf\,\delta_xg],
   \quad
   r_x=\tfrac12\bigl[1-\sigma_x\tanh(\beta_c\sum_{y\sim x}\sigma_y)\bigr].
   \tag{SB2}
   \]
   有 \(r_*\le r_x\le1\)，其中
   \(r_*=\tfrac12[1-\tanh(6\beta_c)]>0\)。
2. 已独审的实际全双源 HQ。对有限标量系数 \(a,b\)，
   \[
   \left|\operatorname{Cov}\Big(\sum_xa_xq(x),\sum_yb_yq(y)\Big)
      -\kappa\sum_xa_xb_x\right|
   \le C_{\rm HQ}D(a)^{1/2}D(b)^{1/2},
   \quad D(a)=\sum_{x,i}|a_{x+e_i}-a_x|^2.
   \tag{SB3}
   \]
   同时有普通 \(\ell^2\) 方差预算和 \(\kappa>0\)。
3. 固定有界偶局部函数的已证协方差界
   \[
   |\operatorname{Cov}(A,\tau_zB)|\le C_{A,B}(1+|z|)^{-2}.
   \tag{SB4}
   \]
   常数只对固定函数使用，绝不对本稿的大块条件预测函数直接宣称一致。
4. 对 \(\|f\|_2=1\)，先 \(N\to\infty\) 后改变 \(T\) 的实际谱接口
   \[
   \|P_TF_N(f)\|_2^2\longrightarrow\kappa_T,\quad
   \mathcal E(P_TF_N(f),P_TF_N(f))\longrightarrow b(T)/2,
   \]
   \[
   \kappa_T=\int e^{-2T\lambda}\nu(d\lambda),\quad
   b(T)=2\int\lambda e^{-2T\lambda}\nu(d\lambda)\longrightarrow0,
   \quad
   \tau_\infty=\kappa-q_\infty,\quad q_\infty=\nu(\{0\}).
   \tag{SB5}
   \]
5. 固定偶局部势 \(\psi\) 的得分 \(H\psi\)。定义有限和
   \[
   a_\psi=\sum_z\delta_0(\tau_z\psi),\qquad
   \mathfrak b(\psi,\phi)=\tfrac12\mathbb E[r_0a_\psi a_\phi],
   \quad
   \mathfrak g(\psi,\phi)=\mathfrak b(\psi,H\phi).
   \]
   SS44 已证明
   \[
   \sup_{\substack{\psi\ {\rm 偶局部}\\ \mathfrak g(\psi,\psi)>0}}
       \frac{\mathfrak b(\psi,q)^2}{\mathfrak g(\psi,\psi)}
   =\tau_\infty.
   \tag{SB6}
   \]
   有限家族线性组合仍是单个偶局部势，所以这里与该稿的有限家族上确界一致。其多项式势 \(\psi_d\) 可取
   \(\mathfrak b(\psi_d,q)=\mathfrak g(\psi_d,\psi_d)=\tau_d\uparrow\tau_\infty\)。

HQ 只按 [symmetric-contact.md](symmetric-contact.md) 的 SC1–SC4 和独审中的已批准双源接口使用；本稿没有重新认证它的整条转移谱证明。SB4 的主稿和独审全文重读。精确 ref、blob、校验值和读取深度见 [来源清单](../input/spectral-coercivity-source.json)。

## 2. 实际有限块及其近邻边界函数

令
\[
 B_R=\{1,\ldots,R\}^3,\qquad
 \partial_{\rm o}B_R=\{y\notin B_R:\operatorname{dist}_1(y,B_R)=1\}.
\]
这个外边界由六个不交的 \(R\times R\) 面组成，恰有 \(6R^2\) 个顶点。记 \(\mathcal O_R=\sigma(\sigma_x:x\notin B_R)\)。

定义内部中心键和以及全部触块边的平坦各向异性和
\[
 Q_R=\sum_{x\in B_R}q(x),\qquad
 A_R=\sum_{\substack{e=\{x,x+e_i\}\\e\cap B_R\ne\varnothing}}
              u_i\,\sigma_x\sigma_{x+e_i}.
 \tag{SB7}
\]
每条无向边只出现一次。每方向触块边数都是 \(R^2(R+1)\)，故立方对称和 \(\sum_i u_i=0\) 给
\(\mathbb EA_R=\mathbb EQ_R=0\)。
原模型在 \(\mathcal O_R\) 下的条件 law 是有限最近邻 Gibbs law；它只依赖
\(\eta=\sigma_{\partial_{\rm o}B_R}\)。令
\[
 m_R(\eta)=\mathbb E[A_R\mid\mathcal O_R],\qquad
 I_R=A_R-m_R,\qquad
 v_R=\mathbb EI_R^2
     =\mathbb E\operatorname{Var}(A_R\mid\mathcal O_R),
 \quad p_R=\mathbb E m_R^2.
 \tag{SB8}
\]
这些是原 \(\mu_c\) 上的条件量，不改变边界分布。\(m_R\) 和条件方差都是有限外边界的偶函数：同时翻转内外全部自旋给出这个偶性；它不使其支撑成为固定大小。

它们有直接的有限耦合响应表达。取
\[
 Z_R^\eta(t)=
 \sum_{\sigma_{B_R}}
 \exp\!\left\{
 \sum_{\substack{e=\{x,x+e_i\}\\e\cap B_R\ne\varnothing}}
       (\beta_c+t u_i)\sigma_x\sigma_{x+e_i}
 \right\},
 \tag{SB9}
\]
外端点按 \(\eta\) 固定。只在 \(t=0\) 求导；这是有限和，不要求任何热力学可微性：
\[
 m_R(\eta)=\left.\partial_t\log Z_R^\eta(t)\right|_{t=0},
 \qquad
 c_R(\eta)=\left.\partial_t^2\log Z_R^\eta(t)\right|_{t=0}
           =\operatorname{Var}_{R,\eta}(A_R)\ge0,
 \qquad v_R=\mathbb E c_R(\eta).
 \tag{SB10}
\]
在 \(t=0\) 附近可取足够小区间使全部耦合仍铁磁，但本稿的新证明并不使用变形态不等式。外边界的分布始终取原 \(\mu_c\) 的有限边缘。

### 2.1 缺边壳层的方差必须单独估计

内部边在 \(A_R\) 与 \(Q_R\) 中的系数都为 \(u_i\)，跨边界边的系数分别为 \(u_i\) 与 \(u_i/2\)。所以
\[
 E_R:=A_R-Q_R
 =\frac12\sum_{\substack{e=\{x,x+e_i\}\\
                 |\{x,x+e_i\}\cap B_R|=1}}
          u_i\sigma_x\sigma_{x+e_i}.
 \tag{SB11}
\]
这里的壳层源一般不能写成逐点无迹的 \(Q\) 源，因此不把 SB3 直接套给它。

单键的四点比较及原红外上界给
\[
 |\operatorname{Cov}(B_i(x),B_j(y))|
 \le C(1+|x-y|)^{-2}
\]
（有限个端点交叠吸入常数）。它也包含在 SB4 中。跨边界边的锚点位于六个二维面或其固定平移。对任一锚点 \(x\)，每个面的距离壳中至多有 \(C(n+1)\) 个点，整个立方体直径为 \(O(R)\)，故
\[
 \sup_x\sum_{\substack{y\ {\rm 为}\\{\rm 跨边界边锚点}}}
           (1+|x-y|)^{-2}
 \le C\sum_{n=0}^{CR}(n+1)^{-1}
 \le C\log(2+R).
 \tag{SB12}
\]
六个面之间的交叉项已经包含在同一个行和中；没有把它们当作独立随机量。因此
\[
 \boxed{\operatorname{Var}E_R\le C R^2\log(2+R).}
 \tag{SB13}
\]
另一方面，\(D(\mathbf1_{B_R})=6R^2\)，所以 SB3 直接给
\[
 \operatorname{Var}Q_R=\kappa R^3+O(R^2).
 \tag{SB14}
\]
用 Cauchy–Schwarz 处理 \(Q_R,E_R\) 的交叉项，得到
\[
 \frac{\operatorname{Var}A_R}{R^3}
 =\kappa+O\!\left(\sqrt{\frac{\log(2+R)}R}\right).
 \tag{SB15}
\]
这足以传递密度；本稿不主张更好的误差阶。

## 3. 固定块的条件 Poincaré 比较

本节的常数允许随固定 \(R\) 指数增长。它们从来不作为临界全空间谱隙。

给定任意边界 \(\eta\)，设 \(\pi_{R,\eta}\) 为 \(B_R\) 上的条件 law、\(\pi_0\) 为独立均匀自旋 law。触块边数
\[
 M_R=3R^2(R+1).
\]
有限能量给
\[
 e^{-2\beta_cM_R}\le\frac{d\pi_{R,\eta}}{d\pi_0}
 \le e^{2\beta_cM_R}.
\]
对任意函数 \(F\)，以 \(\pi_0F\) 作方差的测试常数，并用独立自旋的有限乘积方差不等式，
\[
 \begin{aligned}
 \operatorname{Var}_{R,\eta}F
 &\le e^{2\beta_cM_R}\operatorname{Var}_0F\\
 &\le \tfrac14 e^{4\beta_cM_R}
           \sum_{x\in B_R}\mathbb E_{R,\eta}|\delta_xF|^2\\
 &\le \mathfrak c_R\,\mathcal E_{R,\eta}(F,F),
 \qquad
 \mathfrak c_R=\frac{e^{4\beta_cM_R}}{2r_*}.
 \end{aligned}
 \tag{SB16}
\]
有限乘积方差不等式可由逐个独立自旋的 Doob 分解证明；其单自旋条件方差是 \(|\delta_xF|^2/4\)。整个比较对所有 \(\eta\) 成立。

取周期 \(L=R+1\)，以
\[
 B_{R,k}=Lk+B_R,\quad k\in\mathbb Z^3,\qquad
 \mathcal G_R=\sigma\bigl(\sigma_x:
           x\notin\bigcup_kB_{R,k}\bigr)
 \tag{SB17}
\]
保留一层网格。两个不同块之间没有直接的最近邻边。条件于网格，块内自旋彼此独立，每个块服从由相邻网格自旋给定的原 Gibbs 条件 law。

这个无限条件乘积不需额外遍历假设：任一 cylinder 只涉及有限多个块，有限并集的 DLR 条件密度已分解为这些块的乘积，而且只依赖网格上的邻点；再用条件期望的塔式性质即可认定它在 \(\mathcal G_R\) 下的 law。有限 cylinder 稠密性完成延拓。

在这个条件乘积上张量化 SB16，并取原期望，得到
\[
 \boxed{
 \mathbb E\operatorname{Var}(F\mid\mathcal G_R)
 \le\mathfrak c_R\mathcal E(F,F).
 }
 \tag{SB18}
\]
仅把块内翻转计入时已成立，补上网格翻转只增加右端。对于本稿使用的 \(F=P_TF_N(f)\)，固定 \(T,N\) 的传播振荡界及 Schwartz 源绝对收敛，使有限 cylinder 逼近同时在 \(L^2\) 和形式范数收敛；所以 SB18 确实适用。这里没有对任意未核对的算子域直接作张量化。

## 4. 一个真实有限参数的零谱上界

固定 \(R\)，取 \(\|f\|_2=1\)，并在同一原配置上定义
\[
 J_{N,R}=F_N(f)-\mathbb E[F_N(f)\mid\mathcal G_R].
 \tag{SB19}
\]
每条触块边属于至多一个块。\(F_N\) 的实际无向边系数是
\[
 N^{-3/2}u_i\,\frac{f(x/N)+f((x+e_i)/N)}2.
\]
令 \(p(f)=\max_{|\alpha|\le1}\sup_x(1+|x|)^8|\partial^\alpha f(x)|\)。将边系数在第 \(k\) 块中换成 \(N^{-3/2}f(Lk/N)u_i\)，并对该块条件中心化。固定 \(R\) 的 Taylor 误差为
\(O_R(N^{-5/2}p(f)(1+|Lk|/N)^{-8})\) 每条边。各块中心化误差条件独立，所以
\[
 \left\|J_{N,R}
       -N^{-3/2}\sum_k f(Lk/N)\tau_{Lk}I_R\right\|_2
 \le C_R N^{-1}p(f).
 \tag{SB20}
\]
具体地，单块误差的条件方差至多
\(C_RN^{-5}p(f)^2(1+|Lk|/N)^{-16}\)，求和为 \(O_R(N^{-2})\)。
这避免了对误差直接取全体积的一致范数。

条件独立和固定周期 Riemann 和于是给
\[
 \lim_{N\to\infty}\|J_{N,R}\|_2^2
 =\frac{v_R}{(R+1)^3}=:\eta_R,\qquad
 \langle F_N,J_{N,R}\rangle=\|J_{N,R}\|_2^2.
 \tag{SB21}
\]
所有 \(N\) 极限仍沿全部实数。无限 Schwartz 和先由绝对源截断成立，再用同一个 \(L^2\) 估计传递。

为比较同一个 \(H\) 的快速谱，对固定 \(T\) 用 SB18：
\[
 \begin{aligned}
 |\langle P_TF_N,J_{N,R}\rangle|
 &=|\langle P_TF_N-\mathbb E[P_TF_N\mid\mathcal G_R],J_{N,R}\rangle|\\
 &\le[\mathfrak c_R\mathcal E(P_TF_N,P_TF_N)]^{1/2}
       \|J_{N,R}\|_2.
 \end{aligned}
 \tag{SB22}
\]
另有
\[
 \|(I-P_T)F_N\|_2^2
 \longrightarrow d_T:=\kappa+\kappa_T-2\kappa_{T/2}.
\]
将 \(F_N=(I-P_T)F_N+P_TF_N\) 放入 SB21，先取 \(N\) 上极限，得到
\[
 \eta_R\le\sqrt{d_T\eta_R}
           +\sqrt{\mathfrak c_R b(T)\eta_R/2}.
\]
若 \(\eta_R=0\)，结论显然；否则除以 \(\sqrt{\eta_R}\)，然后令 \(T\to\infty\)。此时 \(R\) 始终固定，\(\mathfrak c_R<\infty\)，而 \(d_T\to\tau_\infty\)、\(b(T)\to0\)。因此
\[
 \boxed{
 \frac{v_R}{(R+1)^3}\le\tau_\infty,\qquad
 q_\infty\le \kappa-\frac{v_R}{(R+1)^3}
 \quad\text{对每个整数 }R\ge1.
 }
 \tag{SB23}
\]
这个不等式不要求 \(R\) 随 \(N\) 增长时的条件谱隙。不同 \(R\) 或其他局部得分的快速预算只能取最大值，不能相加。

### 4.1 两次棋盘条件方差给显式正量

令
\[
 s_*=\operatorname{sech}^2(6\beta_c).
\]
在任意边界 \(\eta\) 下，任一内部自旋给定其余自旋的方差至少为 \(s_*\)。将 \(B_R\) 按奇偶分为 \(O\cup E\)。给定内部偶点和外部边界，奇点自旋独立；\(A_R\) 的奇点系数为
\[
 S_y=\sum_{\substack{x\in E\\x\sim y}}u_{\operatorname{dir}(xy)}\sigma_x
       +\sum_{\substack{x\notin B_R\\x\sim y}}
                u_{\operatorname{dir}(xy)}\eta_x,\qquad y\in O.
\]
由全方差分解，
\[
 \operatorname{Var}_{R,\eta}A_R
 \ge s_*\sum_{y\in O}\mathbb E_{R,\eta} S_y^2.
 \tag{SB24}
\]
第二次给定全部内部奇点和 \(\eta\)，内部偶点相互独立。对每个线性 \(S_y\)，
\[
 \mathbb E_{R,\eta}S_y^2
 \ge\mathbb E_{R,\eta}\operatorname{Var}(S_y\mid\sigma_O,\eta)
 \ge s_*\sum_{\substack{x\in E\cap B_R\\x\sim y}}
                      u_{\operatorname{dir}(xy)}^2.
\]
每条内部边恰好出现一次，各方向有 \(R^2(R-1)\) 条，故
\[
 \boxed{
 c_R(\eta)\ge s_*^2R^2(R-1)
 \quad\text{对任意边界 }\eta.
 }
 \tag{SB25}
\]
这是下界，未假定条件方差在不同边界下有相同的体积主项。跨边界边可能相互抵消，所以没有把它们虚加进最后的平方和。

平均 SB25 并在 SB23 中令 \(R\to\infty\)，得到
\[
 \boxed{
 \tau_\infty\ge\operatorname{sech}^4(6\beta_c),\qquad
 0\le q_\infty\le\kappa-\operatorname{sech}^4(6\beta_c).
 }
 \tag{SB26}
\]
两次条件方差的代数复用了既有 SC36 的实际有限能量机制；本稿新增的是它对完整快速谱预算的覆盖。没有断言这个显式常数超过所有既有数值或局部谱证书。

## 5. 局部得分从下方穷尽块创新

固定一个由非空有限集合 \(S_\psi\) 支撑的偶局部势 \(\psi\)，令
\[
 \mathcal Z_R^\psi=\{z:z+S_\psi\subset B_R\},
 \qquad n_R^\psi=|\mathcal Z_R^\psi|=R^3+O_\psi(R^2),
\]
\[
 U_R^\psi=\sum_{z\in\mathcal Z_R^\psi}\tau_z\psi,
 \qquad S_R^\psi=H U_R^\psi.
 \tag{SB27}
\]
对于充分大 \(R\)，\(\mathcal Z_R^\psi\) 是各方向删去固定厚度后的矩形。\(U_R^\psi\) 的全部翻转位置都在 \(B_R\)，因此由实际 DLR 积分分部，
\[
 \mathbb E[S_R^\psi\mid\mathcal O_R]=0.
 \tag{SB28}
\]
\(H\psi\) 的依赖支撑允许扩到外边界；条件消去所需的是原势的翻转位置。没有把扩张后的支撑误当作必须位于内部。

对每个 \(x\in B_R\)，\(A_R\) 包含触及 \(x\) 的全部六条边，于是精确地
\[
 \delta_xA_R=a_q(\tau_x\sigma).
\]
将此式代入 SB2，平移每个有限和，得到
\[
 \boxed{
 \mathbb E[A_RS_R^\psi]
 =n_R^\psi\,\mathfrak b(\psi,q).
 }
 \tag{SB29}
\]
例如单个平移的贡献为
\(\frac12\sum_x\mathbb E[r_x\delta_x(\tau_z\psi)a_q(\tau_x\sigma)]\)；
令 \(x\) 回到原点并对有限的 \(z-x\) 求和，恰为 \(\mathfrak b(\psi,q)\)。不存在未定义的无限平坦总源。

SS 的精确得分接触说明 \(H\psi\) 的普通协方差有限程，故矩形重叠计数给
\[
 \operatorname{Var}S_R^\psi
 =n_R^\psi\,\mathfrak g(\psi,\psi)+O_\psi(R^2).
 \tag{SB30}
\]
其体积主系数也可直接用 SB2 计算为
\(\frac12\mathbb E[r_0a_\psi a_{H\psi}]\)，与 SB6 一致。

当 \(g=\mathfrak g(\psi,\psi)>0\) 时，SB28 和 Cauchy–Schwarz 给
\[
 v_R=\|I_R\|_2^2
 \ge
 \frac{(n_R^\psi)^2\mathfrak b(\psi,q)^2}
      {\operatorname{Var}S_R^\psi}.
 \tag{SB31}
\]
先 \(R\to\infty\)，再对固定 \(\psi\) 取上确界，使用 SB6：
\[
 \liminf_{R\to\infty}\frac{v_R}{R^3}\ge\tau_\infty.
\]
相反，SB23 给
\(v_R/R^3\le(1+1/R)^3\tau_\infty\)。所以
\[
 \boxed{
 \frac{v_R}{R^3}\longrightarrow\tau_\infty,\qquad
 \frac{v_R}{(R+1)^3}\longrightarrow\tau_\infty.
 }
 \tag{SB32}
\]
这里并非先宣称块创新属于某个尚未构造的涨落 Hilbert 算子值域。上界来自实际动态条件 Poincaré，下界来自固定局部得分和原模型有限和，两条估计独立夹住同一个量。

因此，SB23 的有限参数上界确实达到准确的零谱质量：
\[
 \boxed{
 q_\infty
 =\inf_{R\ge1}\left(\kappa-\frac{v_R}{(R+1)^3}\right).
 }
 \tag{SB33}
\]
单个 \(R\) 的序列未证明单调；若需要单调证书，可将 \(R\le R_0\) 的创新强度取最大值。每个 \(v_R\) 是 SB10 给出的有限边界期望，避免高阶谱矩矩阵的求逆，但未消去原边界边缘数据的估计义务。

## 6. 零谱质量就是边界预测的密度

由正交条件分解，
\[
 \operatorname{Var}A_R=v_R+p_R.
\]
结合 SB15、SB32：
\[
 \boxed{
 q_\infty
 =\lim_{R\to\infty}
   \frac1{R^3}\operatorname{Var}
   \bigl(\mathbb E[A_R\mid\mathcal O_R]\bigr)
 =\lim_{R\to\infty}
   \frac1{R^3}\mathbb E\!\left[
   \left(\left.\partial_t\log Z_R^\eta(t)\right|_{t=0}\right)^2\right].
 }
 \tag{SB34}
\]
最后一个等式使用 \(\mathbb Em_R=0\)。这是对原 \(\mu_c\) 边界边缘的平均，绝非对所有边界的上确界。

条件期望在 \(L^2\) 中收缩，SB13 给
\[
 \left\|\mathbb E[A_R\mid\mathcal O_R]
       -\mathbb E[Q_R\mid\mathcal O_R]\right\|_2
 \le C R\sqrt{\log(2+R)}.
\]
两项的方差均为 \(O(R^3)\)，所以它们的方差除以 \(R^3\) 相差
\(O(\sqrt{\log(2+R)/R})\)。由此
\[
 \boxed{
 q_\infty
 =\lim_{R\to\infty}\frac1{R^3}
   \operatorname{Var}\left(
      \mathbb E\left[\sum_{x\in B_R}u^{\mathsf T}Q(x)
                       \,\middle|\,\sigma_{B_R^c}\right]\right).
 }
 \tag{SB35}
\]
这证明了原 SS60 中密度极限的存在，并识别其值。SS60 先前只是待证的零极限条件；本稿仍没有证明该值为零。

另有一个只含实际边界量和静态壳层误差的有限上界：
\[
 q_\infty
 \le \frac{p_R}{R^3}
       +C\sqrt{\frac{\log(2+R)}R},
 \qquad R\ge2.
 \tag{SB36}
\]
证明将 SB23 写成
\[
 \kappa-\frac{v_R}{(R+1)^3}
 =\frac{p_R}{R^3}
   +\left(\kappa-\frac{\operatorname{Var}A_R}{R^3}\right)
   +\frac{v_R}{R^3}
       \left[1-\left(\frac R{R+1}\right)^3\right],
\]
再用 SB15 和 \(v_R/R^3=O(1)\)。它不是已知 \(p_R=o(R^3)\) 的证明。

## 7. 单个大块的真实条件 Gaussian 创新

这节给出 SB34 的概率实现。它不同于固定小块周期和的条件 CLT：这里取的是一个随 \(R\) 增长的完整大块，并条件于其全部外部。

### 7.1 严格内支撑得分的条件 Stein 界

仍固定 \(\psi\)，设
\[
 \widehat U_R^\psi=R^{-3/2}U_R^\psi,\qquad
 \widehat S_R^\psi=H\widehat U_R^\psi,\qquad
 g=\mathfrak g(\psi,\psi).
\]
原势只在 \(B_R\) 翻转。若 \(Z_R\) 是任意 \(\mathcal O_R\)-可测、\(|Z_R|\le1\) 的复变量，则 \(\delta_xZ_R=0\) 于所有活跃翻转位置。实际积分分部因而精确给
\[
 \mathbb E[Z_R\widehat S_R^\psi e^{it\widehat S_R^\psi}]
 =\frac12\sum_x
   \mathbb E\!\left[
    r_x\delta_x\widehat U_R^\psi\,Z_Re^{it\widehat S_R^\psi}
       (e^{it\delta_x\widehat S_R^\psi}-1)\right].
 \tag{SB37}
\]
对只依赖有限外部自旋的 \(Z_R\) 先成立；一般 \(Z_R\) 由条件 cylinder 逼近和 \(L^2\) 收敛传递。

定义
\[
 \Gamma_R^\psi=\tfrac12\sum_xr_x
       \delta_x\widehat U_R^\psi\,\delta_x\widehat S_R^\psi.
\]
距矩形边界一个固定厚度以外，翻转和平坦系数完全相同，给
\(R^{-3}\tfrac12r_0a_\psi a_{H\psi}\) 的平移平均。
边缘只有 \(O_\psi(R^2)\) 个格点，每项 \(O_\psi(R^{-3})\)，其确定总误差为 \(O_\psi(R^{-1})\)。
这个固定偶局部平均由 SB4 的三维双和计数给方差 \(O_\psi(R^{-2})\)。因此
\[
 \|\Gamma_R^\psi-g\|_2\le C_\psi R^{-1},\quad
 \sup_x|\delta_x\widehat S_R^\psi|\le C_\psi R^{-3/2},\quad
 \sum_xr_x|\delta_x\widehat U_R^\psi
                 \delta_x\widehat S_R^\psi|\le C_\psi.
 \tag{SB38}
\]
最后一项是绝对乘积和；未假定随机 \(\Gamma_R^\psi\) 逐点非负。

在 SB37 中展开一次指数，二次余项由最大跳幅付出 \(R^{-3/2}\)，替换 \(\Gamma_R^\psi\) 的误差为 \(O_{\psi,t}(R^{-1})\)，且对所有 \(|Z_R|\le1\) 一致。解特征函数微分方程并取 \(L^1\) 条件对偶：
\[
 \boxed{
 \left\|
  \mathbb E[e^{it\widehat S_R^\psi}\mid\mathcal O_R]
      -e^{-g t^2/2}\right\|_1
 \le C_{\psi,t}R^{-1}.
 }
 \tag{SB39}
\]
实指数版本同样由 SB38 给每个固定 \(t,\psi\) 的统一指数矩，因此固定得分的所有有限矩收敛。这是固定 \(\psi\) 的结论，尚未向块创新传递高阶矩。

### 7.2 通过二次逼近传给真实创新

对 SS 的固定最优势 \(\psi_d\)，有 \(b=g=\tau_d\)。由 SB28–SB32，
\[
 \begin{aligned}
 &\lim_{R\to\infty}
  \mathbb E\left|
       \frac{I_R}{R^{3/2}}-\widehat S_R^{\psi_d}
           \right|^2\\
 &\qquad=
  \lim_R\left[
   \frac{v_R}{R^3}
    -2\frac{n_R^{\psi_d}}{R^3}\tau_d
    +\operatorname{Var}\widehat S_R^{\psi_d}\right]
  =\tau_\infty-\tau_d.
 \end{aligned}
 \tag{SB40}
\]
利用 \(|e^{ita}-e^{itb}|\le |t||a-b|\)、条件期望 \(L^1\) 收缩及 SB39，先 \(R\to\infty\) 后 \(d\to\infty\)，得到
\[
 \boxed{
 \left\|
   \mathbb E\!\left[e^{it I_R/R^{3/2}}\mid\mathcal O_R\right]
       -e^{-\tau_\infty t^2/2}
 \right\|_1\longrightarrow0.
 }
 \tag{SB41}
\]
没有交换一个随 \(R\) 恶化的条件 Poincaré 常数。大块条件 CLT 的证明使用固定得分逼近及已经识别的二阶密度，不使用大块统一谱隙。

SB32 给 \(\mathbb E(I_R/R^{3/2})^2\to\tau_\infty\)，因此 law 加精确二阶矩收敛给
\[
 \frac{I_R}{R^{3/2}}\Longrightarrow N(0,\tau_\infty),
 \qquad
 \left\{\left(\frac{I_R}{R^{3/2}}\right)^2\right\}_{R\ge1}
 \ \text{一致可积}.
 \tag{SB42}
\]
这里只自动得到平方 UI。固定得分的全矩不能通过 SB40 的 \(L^2\) 逼近直接传给真实块创新。

对取值于固定 Polish 空间的 \(\mathcal O_R\)-可测随机变量 \(Y_R\)，沿任何 \(Y_R\Longrightarrow Y\) 的子列，SB41 给
\[
 (Y_R,I_R/R^{3/2})\Longrightarrow(Y,W),\qquad
 W\sim N(0,\tau_\infty),\quad W\perp Y.
 \tag{SB43}
\]
例如 \(Y_R=m_R/R^{3/2}\) 的二阶预算为 \(q_\infty+o(1)\)，所以它紧；但没有由此证明其 law 唯一、平方 UI 或极限方差等于 \(q_\infty\)。

最后，令
\[
 \widetilde I_R=Q_R-\mathbb E[Q_R\mid\mathcal O_R].
\]
由 SB13 和条件正交投影收缩，
\[
 \|I_R-\widetilde I_R\|_2^2
 =\|(I-\mathbb E[\cdot\mid\mathcal O_R])E_R\|_2^2
 \le C R^2\log(2+R).
 \tag{SB44}
\]
所以 SB41–SB43 原样传到原中心键块和的真实创新 \(\widetilde I_R\)。对于向量 \(Q_R\)，固定线性组合给条件特征函数版本的 \(N(0,\tau_\infty P)\) 极限。以 \(\lfloor N\rfloor\) 取块、\(N^{-3/2}\) 归一，亦覆盖全部实 \(N\to\infty\)，但本节不据此宣称已证明全部 Schwartz 源的原场全矩。

块创新在每个有限 \(R\) 已满足对外部量的精确线性零配对。这不使同源有限实倾斜等价，也不改善原始应力的分离 OS 范数。

## 8. 边界逐点揭示的准确剩余估计

SB34 使下一项任务成为原模型的有限壳层问题，而不只是一个抽象谱猜测。列出 \(\partial_{\rm o}B_R=\{z_1,\ldots,z_{6R^2}\}\)，顺序固定，令
\[
 \mathcal F_j=\sigma(\sigma_{z_1},\ldots,\sigma_{z_j}),\qquad
 M_j=\mathbb E[A_R\mid\mathcal F_j].
\]
由于 \(\mathbb EA_R=0\)、\(M_{6R^2}=m_R\)，Doob 正交给精确恒等式
\[
 p_R=\sum_{j=1}^{6R^2}
          \mathbb E\operatorname{Var}(M_j\mid\mathcal F_{j-1}).
 \tag{SB45}
\]
给定过去，记新自旋为正的概率为 \(\pi_j\)，两个条件均值之差为 \(d_j\)。则
\[
 \operatorname{Var}(M_j\mid\mathcal F_{j-1})
 =\pi_j(1-\pi_j)d_j^2
 =\frac{\operatorname{Cov}(A_R,\sigma_{z_j}\mid\mathcal F_{j-1})^2}
        {\operatorname{Var}(\sigma_{z_j}\mid\mathcal F_{j-1})}.
 \tag{SB46}
\]
原有限能量经塔式性质给分母至少 \(s_*\)，因此
\[
 p_R\le s_*^{-1}\sum_j
       \mathbb E\operatorname{Cov}
          (A_R,\sigma_{z_j}\mid\mathcal F_{j-1})^2.
 \tag{SB47}
\]
这是同一个真实已钉背景上的平方和。不能把每次条件协方差替换成零场的 \(Q\) 二点核；第一次揭示之前的偶奇协方差虽然为零，随后混号钉扎破坏了这个单次奇偶消去。

### 8.1 原二点替换仍没有面积预算

为检验是否能直接拼接已有边界影响界，本稿重读 [boundary-response.md](boundary-response.md) §§1–2 及其独审，并浏览 [Ding–Song–Sun, Theorem 1.1](https://arxiv.org/html/2107.09243v3) 的完整有限图条件及 §2 证明。只使用单点无限扰动在任意有限混号背景中的比较；未使用该文的高温强混合结论。

有限自由外盒中，删除已经钉住的顶点 \(T_{j-1}\)，记剩余自由比较图为 \(D_{j-1}\)。对
\(c_x(A_R)=\operatorname{osc}_x(A_R)/2\)，函数
\(\sum_xc_x(A_R)\sigma_x\pm A_R\) 递增。单点揭示的两种 Gibbs law 随该自旋单调，DSS 的单自旋差界遂给
\[
 |d_j|
 \le 2\sum_{x\in\operatorname{supp}A_R\setminus T_{j-1}}
                  c_x(A_R)G^0_{D_{j-1}}(x,z_j).
 \tag{SB48}
\]
若 \(x=z_j\)，直接跳幅由 \(G^0_D(z_j,z_j)=1\) 包含；已钉顶点的项为零。固定 \(R,j\) 后，自由外盒极限对有限条件概率合法，零场比较核可再由 GKS 放大到原完整 \(G\)。

有 \(c_x(A_R)\le2\sum_i|u_i|\le2\sqrt3\)，支撑位于边长 \(O(R)\) 的立方体。仅用 \(G(x)\le C(1+|x|)^{-1}\)，SB48 至多给
\[
 |d_j|\le CR^2,\qquad
 \sum_j\mathbb E[\pi_j(1-\pi_j)d_j^2]\le CR^6.
\]
原方差已把 \(p_R\) 限制为 \(O(R^3)\)；这次替换没有改进该尺度。有限度数只界定局部振幅，不能消去内部 \(R^3\) 个键对新边界自旋的总响应。

一个足够的、现在完全具体的补充是
\[
 \sum_{j=1}^{6R^2}
   \mathbb E\operatorname{Cov}
      (A_R,\sigma_{z_j}\mid\mathcal F_{j-1})^2
       =o(R^3).
 \tag{SB49}
\]
例如 \(O(R^2\log(2+R))\) 即足够。由 SB34、SB47 可知 SB49 蕴含 \(q_\infty=0\)。它尚未证明。较直接的等价目标是 SB45 的精确跳幅预算为 \(o(R^3)\)；\(\pi_j(1-\pi_j)\) 在本模型有一致正下界，因此这两种平方预算只差模型常数。

未把六个面各自的预测方差相加；它们的联合条件投影包含跨面信息。也未把 \(m_R\) 的全局偶性与 SB4 的固定局部函数混淆。所有可能改进都必须保留已钉删点图、真实条件交叉响应，或另证对此增长支撑函数有效的一致常数。

## 9. 涨落域与不可交换极限

普通 \(L^2(\mu_c)\) 中的动态松弛，只涉及固定函数。这里实际的循环涨落空间可用 SS 的测度 \(\nu\) 表示为 \(L^2(\nu)\)：原平坦密度对应常数函数 \(1\)，正生成元在它的循环域中对应乘以 \(\lambda\)。局部得分多项式的闭包是零点取零的子空间，所以
\[
 \|\operatorname{Proj}_{\ker H_{\rm fl}}1\|^2=\nu(\{0\})=q_\infty.
 \tag{SB50}
\]
这个表示只用于 SS 已构造的循环空间；没有声称整个局部观测量空间自动有同一个自伴算子域。

SB34–SB35 的意义是把这个涨落投影范数实现成实际边界预测的密度。它没有将 \(m_R\) 变成某个固定尾可测随机变量，也没有把 \(R\to\infty\) 与条件期望互换。即使另已证明原态尾平凡，并对穷竭全空间的居中盒 \(\Lambda_R\uparrow\mathbb Z^3\) 及固定 \(F\) 有
\(\mathbb E[F\mid\sigma_{\Lambda_R^c}]\to\mathbb EF\)，
仍不足以控制同时增长的体积平方根规范键和。本稿的角点盒 \(B_R\) 用于有限边数计数，本身不穷竭全空间；其预测密度因原态平移不变性可平移为居中盒的相应密度。同样，\(\mathfrak c_R\) 的存在只在先固定 \(R\)、再令动态时间趋无穷的 SB22–SB23 中使用。

静态 HQ 已给 SB14 的准确体积主项，单键协方差已给 SB13 的小壳层误差；两者合在一起仍未控制 \(m_R\) 的非线性投影。SB49 明确给出了还需要的原模型估计。没有把有限线性外部配对的小量当作全部外部 sigma 代数的投影范数。

## 10. 结论、失败记录与接续

本稿证明了以下可复用对象：

- 对每个固定 \(R\)，真实条件方差 \(v_R\) 给 SB23 的零谱上界，且 SB32–SB33 证明此层次达到正确值；
- 零谱原子等于有限近邻边界的各向异性条件自由能一阶响应方差密度，并与原 \(Q_R\) 的预测密度一致；
- 两次棋盘条件方差给 \(\tau_\infty\ge\operatorname{sech}^4(6\beta_c)\)；
- 单个大块的实际条件创新具有 SB41 的 \(L^1\) 条件 Gaussian 极限、平方 UI 和对全部外部变量的渐近独立；
- 原二点界直接控制边界逐点揭示仍不能产生次体积预测，准确缺口为 SB49 或等价的真实跳幅平方预算。

没有证明零谱原子消失，没有识别边界预测 law，没有把抽取场的全部矩传给原块和或完整原场，也没有得到有限实倾斜的同源等价。壳层误差只在普通 \(L^2\) 中小；任何额外的应力规范都必须重新计入其尺度。

可验证的有限数据入口是 SB10 的 \(c_R(\eta)\) 及原边界边缘。若有 \(\kappa\le\overline\kappa\) 和严格的 \(v_R\ge\underline v_R\)，则
\[
 q_\infty\le\overline\kappa-\underline v_R/(R+1)^3
\]
是合法证书；边界取样的非严格数值值不能自动当成 \(\underline v_R\)。当前只有 SB25 的解析统一下界，不声称已获得趋零的数值上界。

独立复核应特别检查：一层网格分块的条件乘积和源系数；SB16 的有限 \(R\) 常数与 SB23 的极限顺序；两次棋盘条件方差中只保留内部边；SB29 的原势翻转位置和全触边定义；SB13 的六面行和；SB39 乘任意外部因子的合法性；以及 SB40 的先 \(R\) 后固定得分层次逼近。主证明不需要新的 peer 未审定理。

一个系数校准可在另一个参数 \(\beta=0\) 下手算：不同无向边的自旋乘积在乘积 law 中正交，所以
\[
 \operatorname{Var}A_R=v_R=R^2(R+1),\quad p_R=0,\quad
 \operatorname{Var}Q_R=R^3-\tfrac12R^2,\quad
 \eta_R=\frac{R^2}{(R+1)^2}.
\]
此时 \(Hq=2q\)、\(\kappa=1\)、\(\nu=\delta_2\)，因此块创新密度趋于 \(\tau_\infty=1\)，SB26 的下界也趋于等号。条件方差 \(c_R(\eta)\) 本身可以依赖边界，只有其平均使用上述正交性。这个非临界校准只检查 \(1/2\)、周期体积及快谱常数；没有把它当作临界估计或计算实验。

原始完整题面的非零固定纯幂全实格距磁化场 law、严格非 Gaussian 幅度、全部 Schwartz 矩及同一 law 的完整有限域 Möbius 协变仍未证明。这里新识别的是与原度量键响应有关的慢接触预算及其真实边界实现。


