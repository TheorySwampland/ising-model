# 非线性环流余项：保守接触抽除与两个有限原型障碍

日期：2026-10-09，第四批，/root/exchange_stress。
已完整重读 root AGENTS、ENTRY、input/problem.md 和 input/README.md；未读 AGENTS2。
本批固定基线为 [3a3508a](https://github.com/TheorySwampland/ising-model/commit/3a3508a4335e81173eb42b3517cce6b2e4fddad2)。
第三批的实际张量、RN 方向和已支付应变预算沿用 [loop-action-response](loop-action-response.md)，不重跑旧有限核验。
状态：主体 (N1)–(N19) 及新增无矩特征版本 (N11a) 已由 /root/weyl_contact
[独立复核通过](review-nonlinear-loop-contact.md)；本稿冻结。

这里得到三项新结论：实际四点旋转轨道上的保守 heat-bath contact 可以完整抽除，
其一阶源系数由一个显式有限配分函数的导数给出，所有更高源接触在正确体积归一化下为小量；
但任何统一幅度 \(Z_T\) 都不能逐个微观外壳消掉这个一阶系数；
并且三个缺陷自旋严格排除了任意有限支持逐配置散度原像。
后二者均不否定宏观有符号混合 Ward，更不否定完整题面。

## 1. 保留任意统一幅度的正确待估计量

始终在原题临界最近邻自由态中使用实际自旋。
有限代数和有限能量部分对每个 \(0<\beta<\infty\) 成立。
以 \(ij=12\) 为例，取
\(p_0=x,p_1=x+e_1,p_2=x+e_1+e_2,p_3=x+e_2\)，
\(T\) 把旧自旋从 \(p_k\) 移到 \(p_{k+1}\)。
外壳四组和为 \(A_k\in\{-4,-2,0,2,4\}\)。固定
\[
\begin{split}
\Delta^\pm&=\beta\sum_kA_k(\sigma_{k\pm1}-\sigma_k),\\
S&=e^{\Delta^+}-e^{\Delta^-},\qquad
D=\Delta^+-\Delta^-
=\beta\sum_kA_k(\sigma_{k+1}-\sigma_{k-1}).
\end{split}
\tag{N1}
\]
所有下标模四。\(Z\) 以下表示待校准的应力幅度，与配分函数的字体区分。
定义
\[
N_p^Z=S_p-ZD_p,\qquad
\mathcal M_a^Z(h)=\frac1{2a^2}\sum_ph(ap_{\rm center})N_p^Z .
\tag{N2}
\]
第三批精确式 \(\mathcal D_a=-T_a^0(e^a[h])\) 给
\[
\mathcal M_a^Z=\mathcal A_a+ZT_a^0(e^a[h]).
\]
因此 [open-estimate](open-estimate.md) (9.6) 的左侧插入准确等于
\[
\mathcal M_a^Z(h)+(1-Z)
\{T_a^0(e^a[h])-T_a^0(e(v_h))\}.
\tag{N3}
\]
第二项已有无条件 \(L^2\) 上界 \(C_h|1-Z|\sqrt a\)，与场乘积配对仍须其实际矩界。
故以下保留任意有限、与测试函数无关的统一 \(Z\)，而非预先固定 \(Z=1\)。

## 2. 一个真正保守且可计算的 core contact

给定 core 外部全部自旋，再给定四个 core 自旋在 \(C_4=\langle T\rangle\)
下的旋转轨道 \(\mathcal O\)。这比只给 core 总磁化更细；它保留总磁化和内部四边能量。
全部十六种 core 配置形成六个轨道：大小分别为 \(1,1,2,4,4,4\)。
三个非平凡大小四轨道分别有总磁化 \(2,-2,0\)，最后一个是相邻的两个负自旋。
对侧两个负自旋的大小二轨道，以及两个常量轨道，均满足 \(S=D=0\)。

在每个给定轨道上，条件概率完全显式：
\[
\nu_{A,\mathcal O}(s)
=\frac{e^{\beta A\cdot s}}{\mathcal Z_{\mathcal O}(A)},\qquad
\mathcal Z_{\mathcal O}(A)=\sum_{s\in\mathcal O}e^{\beta A\cdot s}.
\tag{N4}
\]
内部环能量已因轨道不变而约掉。
这里对实 \(A\) 的解析延拓仅用于有限公式求导；最终均在可实现的离散外场上取值。
没有把外壳自旋当作连续变量。

令 \(\Pi_p\) 表示 (N4) 的条件平均，写
\[
m_k=\Pi_p\sigma_k,\qquad C_p=\Pi_pD_p,
\qquad K_p^Z=S_p-Z(D_p-C_p).
\tag{N5}
\]
RN 换元在每个轨道内部保持总质量，故
\[
\Pi_pS_p=0,\qquad \Pi_pK_p^Z=0,
\qquad N_p^Z=K_p^Z-ZC_p.
\tag{N6}
\]
这些量全部是二十点范围内的实际局域函数。
有界性例如 \(|S|\le2e^{32\beta}\)、\(|D|\le32\beta\)，
使 \(\|K^Z\|_\infty\le2e^{32\beta}+64|Z|\beta\)。

这可以实现为原 Gibbs 态中的合法保守 Markov 更新：保持外部与轨道，
按 (N4) 重新选一个旋转配置。转移概率非负，且条件 detailed balance 精确成立。
其生成元 \(L_p=\Pi_p-I\) 满足有限 Poisson 式
\(L_p(-K_p^Z)=K_p^Z\)。若 \(\sigma'\) 是这次条件独立更新，则
\[
\langle K_p^ZF\rangle
=\tfrac12\mathbb E[(K_p^Z(\sigma)-K_p^Z(\sigma'))
                          (F(\sigma)-F(\sigma'))].
\tag{N7}
\]
这不是新 Gibbs 图，也不是空间 Ward；它只是实际可实现的保总自旋 contact。
下面的关键是把它对平滑场的作用算出，而非停留在条件投影的定义。

### 2.1 一阶接触系数完全由有限能量响应给出

定义
\[
\ell_k=m_{k-1}-m_{k+1},\qquad
B_{p,k}^Z=\Pi_p(K_p^Z\sigma_k).
\]
条件 RN 换元直接给 \(\Pi_p(S\sigma_k)=\ell_k\)。另一方面
\[
\frac1\beta\partial_{A_k}C_p
=\Pi_p(\sigma_{k+1}-\sigma_{k-1})
  +\operatorname{Cov}_{\nu}(D,\sigma_k)
=-\ell_k+\operatorname{Cov}_{\nu}(D,\sigma_k).
\]
因此
\[
\boxed{\quad
B_{p,k}^Z=(1-Z)\ell_k-\frac Z\beta\partial_{A_k}C_p,
\qquad \sum_kB_{p,k}^Z=0 .\quad}
\tag{N8}
\]
最后一个等式也可由 core 总磁化恒定及 \(\Pi K=0\) 直接得到。
在裸幅度 \(Z=1\) 时，第一接触就是 \(-\beta^{-1}\nabla_A C_p\)，没有新的未知系数。

实际计算最多只需四项。若 \(s^{(r)}=T^rs\) 遍历轨道，令
\(E_r=\beta A\cdot s^{(r)}\)，则
\[
C_p=
\frac{\sum_re^{E_r}(E_{r-1}-E_{r+1})}{\sum_re^{E_r}}.
\tag{N9}
\]
这给 \(C\)、\(B^Z\) 和各阶接触的直接求值方式；不依赖未知无限体积条件概率。

## 3. 已支付全部更高源接触，准确保留第一项

令 \(\Psi_a(f)=b_a\sum_x\sigma_xf(ax)\)，\(h\in C_c^\infty\)，
\(F_a=\prod_{r=1}^n\Psi_a(f_r)\)，\(f_r\) 为固定 Schwartz 函数。
假设这些源所需的统一矩条件 M；允许任意重叠源。
另只需 \(|b_a|a\le1\)，题面的纯幂自动满足。

以每个 plaquette 中心 \(c_p\) 为基准，把源精确分成
\[
\begin{split}
\overline\Psi_{a,p}(f)
&=b_a\left[\sum_{x\notin p}\sigma_xf(ax)
                  +f(ac_p)\sum_{k=0}^3\sigma_{p_k}\right],\\
\delta\Psi_{a,p}(f)
&=b_a\sum_k\sigma_{p_k}[f(ap_k)-f(ac_p)].
\end{split}
\tag{N10}
\]
第一项对保守更新不变，第二项逐配置为 \(O_f(|b_a|a)\)。
所以 \(\overline\Psi\) 的实际统一矩由 M 和这个确定性差控制。
用 (N6) 展开乘积，零阶项消失，一阶项为
\[
b_a\sum_{r,k}[f_r(ap_k)-f_r(ac_p)]
\left\langle B_{p,k}^Z
\prod_{s\ne r}\overline\Psi_{a,p}(f_s)\right\rangle.
\]
每个二次及更高项带至少 \((|b_a|a)^2\)，其余有限乘积用 M 和 Hölder 控制。
把一阶项中的 \(\overline\Psi\) 换回 \(\Psi\) 也只付同样误差。
在 \(O_h(a^{-3})\) 个 plaquettes 上乘 \(1/(2a^2)\) 后，得到真正的混合预算
\[
\boxed{\begin{aligned}
\langle\mathcal M_a^Z(h)F_a\rangle
={}&-\frac Z{2a^2}\sum_ph(ac_p)\langle C_pF_a\rangle\\
&+\frac{b_a}{2a^2}\sum_{p,r,k}h(ac_p)
[f_r(ap_k)-f_r(ac_p)]
\left\langle B_{p,k}^Z\prod_{s\ne r}\Psi_a(f_s)\right\rangle\\
&+O_{h,\mathbf f,n,\beta,Z}(b_a^2a^{-3}).
\end{aligned}}
\tag{N11}
\]
同一分解还有**不需要 M** 的特征源版本。对实 Schwartz \(f\)，令
\(F_a=e^{i\Psi_a(f)}\)。在 (N10) 的不变基准上展开
\(e^{i\delta\Psi}=1+i\delta\Psi+O(|\delta\Psi|^2)\)，零阶项由 \(\Pi K=0\) 消失。
基准相位的模长为一；把一阶项中的基准相位换回真实相位，
用 \(|e^{iu}-e^{iv}|\le|u-v|\) 再付 \(O(b_a^2a^2)\) 每个 plaquette。
因此无条件得到
\[
\boxed{\begin{aligned}
\langle\mathcal M_a^Z(h)e^{i\Psi_a(f)}\rangle
={}&-\frac Z{2a^2}\sum_ph(ac_p)\langle C_pe^{i\Psi_a(f)}\rangle\\
&+\frac{i b_a}{2a^2}\sum_{p,k}h(ac_p)
[f(ap_k)-f(ac_p)]\langle B_{p,k}^Ze^{i\Psi_a(f)}\rangle
+O_{h,f,\beta,Z}(b_a^2a^{-3}).
\end{aligned}}
\tag{N11a}
\]
该误差仅用局域有界性和平滑采样差，不用原场目标矩界；
固定实线性组合 \(f=\sum_rt_rf_r\) 覆盖所有有限联合特征源。
它仍保留两个显式主项，没有证明整个特征响应趋零。

四个实际采样差保留不变；没有把它们泰勒展开后忽略一个未支付的体积因子。
利用 \(\sum B_k=0\)，任一统一基准值都可用于此式。
当 \(Z=1\) 时第二行的系数可直接替换成 \(-\beta^{-1}\partial_{A_k}C_p\)。
题面 \(b_a=c_\Phi a^{3-\Delta}\)、\(\Delta<1\) 给
\(b_a^2a^{-3}=O(a^{3-2\Delta})\to0\)。

这里新增的实际小量仅是**全部至少二阶的保守接触**。
第一行的 \(C\) 和第二行的精确一阶系数仍须联合控制；各自粗略体积界不趋零。
例如只用局域有界性，第二行大小预算为 \(O(|b_a|a^{-4})\)，
题面归一化下发散。不能凭它含一个平滑采样差就删除。
第一行更不能由第三批局部投影非零或其多项式次数推断宏观维数。

## 4. 一个统一 \(Z\) 不能把该 contact 降成纯二阶接触

现在给 (N11) 中真正一阶项的可证伪原型测试。
取恰有一个负 core 自旋的大小四轨道，再取实际外场
\[
A=(m,0,0,0),\qquad m=2\text{ 或 }4.
\]
若负自旋在位置 \(r\)，条件权正比于 \(e^{-2\beta A_r}\)。
写 \(u=e^{-2\beta m}\)，配分母为 \(3+u\)。
四个 \(D\) 值依次为 \((0,-2\beta m,0,2\beta m)\)，故 \(C_p=0\)。
由 (N8) 或直接四项求和，
\[
\boxed{\quad
(B_{p,0}^Z,B_{p,1}^Z,B_{p,2}^Z,B_{p,3}^Z)
=(0,b_m^Z,0,-b_m^Z),\qquad
b_m^Z=\frac{2(1-e^{-2\beta m})-4Z\beta m}{3+e^{-2\beta m}}.
\quad}
\tag{N12}
\]
这不是只能被任意微观 source 检测的方向：
对 core 上仿射采样 \(f(ap_k)=\mathrm{const}+a(p_k)_1\)，
一阶系数之和准确为 \(a b_m^Z\)；沿第二坐标则为其负值。
所以它直接检测平滑源的真实一阶 jet。

两个外场分别要求
\[
Z=\rho_m:=\frac{1-e^{-2\beta m}}{2\beta m}.
\]
但对每个 \(\beta>0\)，
\[
\rho_2-\rho_4=\frac{(1-e^{-4\beta})^2}{8\beta}>0.
\tag{N13}
\]
故**不存在一个统一幅度使所有真实微观外壳上的该一阶 contact 都为零**。
这严格排除了在此保守 core 原型中“先调一个 \(Z\)，其余仅剩已支付二阶碰撞”的捷径。

还能量化为实际原态下界。令 \(q=e^{-4\beta}\)；
任意实 \(Z\) 至少离 \(\rho_2,\rho_4\) 之一不小于二者间距的一半。
(N12) 中两个比例因子的较小者是 \(8\beta/(3+q)\)，因此
\[
\max(|b_2^Z|,|b_4^Z|)
\ge\frac{(1-q)^2}{2(3+q)}=:d_\beta>0.
\]
每个外场可由十六个外壳自旋实现，再指定四个 core 自旋中的一个相应配置。
最近邻有限能量令该二十点事件概率至少 \(p_\beta^{20}\)，
\(p_\beta=(1+e^{12\beta})^{-1}\)。因而统一于 \(Z\)，
\[
\boxed{\qquad
\|B_{p,1}^Z\|_{L^2(\mu_\beta^{\mathrm f})}
\ge d_\beta p_\beta^{10}>0 .\qquad}
\tag{N14}
\]
这只是局部系数的下界。它不排除其宏观有符号涂抹与第一行 \(C\) 发生抵消，
也不排除一个统一的、由混合响应校准的非零 \(Z_T\)。

## 5. 三个缺陷排除全部有限支持逐配置 primitive

在全 \(+\) 背景只把
\[
\mathcal D=\{(0,0,0),(0,1,0),(1,0,1)\}
\tag{N15}
\]
三个自旋变为 \(-\)。仍固定 \(12\) 方向 plaquettes。
只有 core 含缺陷的十个 anchors 可能贡献：若四个 core 自旋都为 \(+\)，
无论外场怎样都由 (N1) 得 \(\Delta^\pm=0\)。
完整表如下，\(n_\pm=\Delta^\pm/(2\beta)\)。

| anchor \(x\) | core \((\sigma_0,\sigma_1,\sigma_2,\sigma_3)\) | \((A_0,A_1,A_2,A_3)\) | \(n_+\) | \(n_-\) |
|---|---|---|---:|---:|
| \((-1,-1,0)\) | \((+,+,-,+)\) | \((4,4,2,4)\) | -2 | -2 |
| \((-1,0,0)\) | \((+,-,-,+)\) | \((4,4,4,4)\) | 0 | 0 |
| \((-1,1,0)\) | \((+,-,+,+)\) | \((4,2,4,4)\) | -2 | -2 |
| \((0,-1,0)\) | \((+,+,+,-)\) | \((4,4,2,2)\) | 0 | -2 |
| \((0,-1,1)\) | \((+,+,-,+)\) | \((4,4,4,2)\) | 0 | 2 |
| \((0,0,0)\) | \((-,+,+,-)\) | \((4,2,4,4)\) | 0 | 2 |
| \((0,0,1)\) | \((+,-,+,+)\) | \((2,4,4,2)\) | 2 | 0 |
| \((0,1,0)\) | \((-,+,+,+)\) | \((2,4,4,4)\) | -2 | -2 |
| \((1,-1,1)\) | \((+,+,+,-)\) | \((4,4,4,4)\) | 0 | 0 |
| \((1,0,1)\) | \((-,+,+,+)\) | \((4,4,4,4)\) | 0 | 0 |

写 \(t=e^{2\beta}\)。表中逐项求和给
\[
\boxed{\quad
\sum_{x\in\mathbb Z^3} S_x=2-t^2-t^{-2}=-4\sinh^2(2\beta),
\qquad \sum_xD_x=0 .\quad}
\tag{N16}
\]
这是有限和，不涉及无限的背景能量差。
第二式也与第三批 \(D\) 的 commutator/离散应变式一致，但此处由完整表独立证明。
因此对每个标量 \(Z\)，
\[
\sum_xN_x^Z=-4\sinh^2(2\beta)\ne0.
\tag{N17}
\]

设存在任意有限支持局域函数 \(q_i\)，其平移为 \(q_i(x)=\tau_xq_i\)，满足
\[
N_x^Z=\sum_{i=1}^3[q_i(x)-q_i(x-e_i)]
\tag{N18}
\]
逐配置成立。把三个缺陷配置与全正配置相减，每个 \(q_i\) 的差只在有限多个 anchors 非零；
故右侧求和准确为零，左侧为 (N17)，矛盾。
这排除了所有有限半径的普通散度，因而也排除二次或更高差分 primitive。
半径可以任意大；结论并不限于第三批二十点原型。
如果 (N18) 仅声称在原 Gibbs 态几乎处处成立，有限能量使每个相关有限模式都具有正概率，
仍推出同一有限函数恒等式，所以同样矛盾。

### 5.1 对固定半径、任意系数和任意 \(Z\) 的实际 \(L^2\) 退出线

更具体地，假设每个 \(q_i\) 的依赖支持在 \(B_R=[-R,R]^3\)，\(R\ge2\)，并令
\[
r_x=N_x^Z-\sum_i[q_i(x)-q_i(x-e_i)].
\]
\(r_x\) 依赖支持至多 \(x+B_{R+1}\)，全正配置上为零。
在三个缺陷配置上，非零 anchors 包含于
\([-R-1,R+2]^3\)，至多 \((2R+4)^3\) 个，而其总和由 (N17) 固定。
故其中某个 \(|r_x|\) 至少为 \(4\sinh^2(2\beta)/(2R+4)^3\)。
把该有限模式平移到原点并用有限能量，得到
\[
\boxed{\quad
\|r_0\|_2\ge
\frac{4\sinh^2(2\beta)}{(2R+4)^3}
\,p_\beta^{(2R+3)^3/2} .\quad}
\tag{N19}
\]
此下界与所有 \(q_i\) 的系数、范数和 \(Z\) 无关。
支持半径扩大时右侧迅速衰减，所以它不排除增长支持的近似表示，
更不排除正确归一化下混合而非普通 \(L^2\) 的抵消。
它排除的是：在固定有限半径内，仅调幅度和局域 primitive，令余项普通 \(L^2\) 任意趋零。

## 6. 对研究方向的具体约束

(N11) 现在把全部高阶保守碰撞支付掉，只留下两个完全可计算的实际局域量
\(C_p\) 与 \(B_{p,k}^Z\) 的联合混合插入。
(N12)–(N14) 说明逐个外壳校准同一个 \(Z\) 不可能清空第一 jet；
(N16)–(N19) 则说明无 DLR/contact 的有限空间 primitive 不可能逐配置吸收余项。
这两类障碍不同：前者检测真实平滑源的第一 jet，后者检测平移轨道商。

正确扩大接口可沿下列任一方向推进，而不能把已有反项改名当作估计：

1. 在固定归一化源的混合配对中直接证明 (N11) 的两条显式主项相互抵消，
   并校准同一个有限非零 \(Z_T\)。该目标允许真实空间有符号抵消，不要求逐外壳为零。
2. 使用扩大但可量化的 core，把 \(C\) 的有效作用继续传至边界；
   需同时控制其第一接触和实际支持半径，不能只反复条件投影。
3. 构造允许真正 DLR 接触的局域或介观张量表示，
   并对该接触的全部第一 jets 及系数范数给出预算；固定有限半径的纯空间散度已被 (N19) 排除。

上述结果没有证明原场纯幂矩条件 M，没有建立 \(Z_T\) 的宏观存在或非零性，
没有支付迹/Weyl 和 SCT 连接区域，也没有给完整极限的反例。
自由有限盒中先对内部 core 证明所有条件式；固定 \(a\) 后取题面自由无限体积极限。
有界局域函数、固定网格上的绝对收敛 Schwartz 自旋和及有限能量使这些传递直接成立；
只有 (N11) 的多项式混合误差使用 M，(N11a) 的特征源误差无条件。

## 7. 新核验与来源边界

[nonlinear_loop_contact.py](../check/nonlinear_loop_contact.py) 和
[精确输出](../check/nonlinear_loop_contact.json) 只验证本批新增内容：
三个缺陷的全部十行表和 Laurent 多项式；六个条件轨道在全部可实现外场上的接触；
任意 \(Z\) 公式的系数，及三源乘积的全部阶数。
数值权取 \(e^{2\beta}=2\) 时为精确有理数，\(D\)、\(C\)、\(K\) 的 \(\beta\) 系数分开处理。
证明对全部 \(\beta>0\) 的结论由正文解析公式承担，绝不从该核验点外推。
新增的一阶幅度 witness 也独立核对两个外场的完整向量。

本稿的条件概率、解析导数、有限能量、有限和与源乘积估计均自足。
仅在 (N3) 使用同 unit 第三批实际 tensor 和 \(O(\sqrt a)\) 一致性，
在 (N11) 使用明确列出的源矩前提。
没有采用其他 unit 的 contact CLT、有限强度 tilt 或随机 Hessian 作为应力尺度估计。
