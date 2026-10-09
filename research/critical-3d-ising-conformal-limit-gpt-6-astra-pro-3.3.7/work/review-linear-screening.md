# 全微观平面最优线性预测：独立审查

Unit **Ising 3.3.7**，batch **010**。日期：**2026-10-09 UTC**。审查者：thermal_geometry010。

**结论：PASS；零项必修的数学、来源适用范围或极限次序修订。** 本票覆盖冻结作者稿的 Theorem LS1、显式解码器 LS36、原模型非线性余量 LS39--LS44，以及另加 Gaussian bulk 法则假设后的 LS46。主结果始终以尚未证明的 H2 为前提；没有证明原三维临界 Ising 的完整题面。

本审查者没有参与 LS 候选或证明的形成。作者 boundary_screening010 与协调者 root 共同形成 Fourier 加强；root 对前一份 BS 迹定理的独立审查不能延伸为 LS 的独立票。本票不以作者自查或 root 的旧 PASS 代替新证明审读。

## 1. 冻结对象与精确命题

以下两个作者文件全文读完，实际字节独立重算，均吻合作者冻结身份：

| 文件 | bytes | LF | SHA256 | Git blob |
| --- | ---: | ---: | --- | --- |
| work/linear-screening.md | 26713 | 483 | 9aa370fcbf174892058b41223413fcf587b4ffeffb76ef80769e2ac2efd562c5 | 9dbe56fbf0fde5fbff8b3551bb11c09a4d7d6f53 |
| msg/linear-screening.md | 13219 | 107 | cdb812ce3dc013ec824524b3b028dc61baf2f89e0a8da6d33226cdf756a05e47 | df4f447b0ff94f253a76a6ab9065aeca87933076 |

所有文件均为零 CR。字节重算只读，没有改作者包。

设原模型为三维最近邻、零外场、临界自由态
\(\mu=\mu_{\beta_c}^{\mathrm f}\)，固定 \(c>0\)、\(1/2<\Delta<1\)，并且对所有实 \(a\downarrow0\)，
\[
 U_a(f)=ca^{3-\Delta}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x.
\]
H2 是：对每一对实紧支撑光滑 bulk 测试函数，
\[
 E[U_a(f)U_a(g)]
 \longrightarrow Q(f,g)
 :=\iint f(x)g(y)|x-y|^{-2\Delta}\,dx\,dy.
 \tag{RLS1}
\]
这里的 \(c,\Delta\) 不随网格或源改变；不允许缓变校正，也不是只沿整数或某一子序列的假设。

令 \(\mathcal L\) 为整张原格点平面 \(\{0\}\times\mathbb Z^2\) 上所有单自旋的实闭线性包。所审主结论是每个固定实 \(f\in\mathcal S(\mathbb R^3)\) 都满足
\[
 \|P_{\mathcal L}U_a(f)\|_2^2
 \longrightarrow
 \frac1{(2\pi)^2}\int_{\mathbb R^2}\frac{|B_f(q)|^2}{A(q)}\,dq,
 \tag{RLS2}
\]
其中 \(A,B_f\) 是作者 LS3--LS5 的精确 Fourier 积分。这是完整微观线性包上的最优值；没有把优化空间缩成固定光滑测试，也没有依赖 Gaussian 法则。

余量及显式核结论则收窄到
\(f\in C_c^\infty(\{t>0\}\times\mathbb R^2;\mathbb R)\)；严格余量还要求 \(f\ne0\)。这些限制在作者稿中已经清楚。

## 2. 实际采用的 BS 前提

完整读了 BS 主稿、root 独立审查和两个交接，也完整读了旧 plane-rank、其完整独立 review，以及 information-flow。详细身份和实际原始文献读取范围在[审查交接](../msg/review-linear-screening.md)。

独立核对了 LS 真正采用的 BS 证明环节：

- H2 对正测试的有界性控制位移正测度的局部质量，Riemann 卷积将其极限识别为 Riesz 测度。不存在把有符号测试的抵消当成正质量控制的步骤。
- 坐标 MMS 的矩形夹逼先处理没有零坐标的点，对角 MMS 移动处理零坐标和整数取整。全实网格假设使移动格点的局部一致极限合法。它不是泛泛的“分布极限可限制到平面”。
- 因而全尺度空间包络
  \(G(x)\le C(1+|x|)^{-2\Delta}\)
  成立；它以 H2 为条件，不是新证明的无条件三维指数。
- 原平面协方差的对角附近行和由 \(2\Delta<2\) 控制。平面尾估计 BS22 对
  \(p_m(h)=\sup_z(1+|z|)^m|h(z)|\)、\(m>2\)
  有效，允许 LS 的非 Schwartz 解码器在最后去紧截断。
- BS 的 joint-law 结论另需 bulk 法则收敛。二阶尾控制及经典配对上界给所有固定高阶混合矩的统一可积性；有符号系数一律先取绝对包络。

这些前提已足够服务 LS。没有采用旧同伴文本中未重读的广义 posterior 或 boundary-germ 定理，也没有将 root 的 BS 审查票计作 LS 新证明票。

## 3. Gaussian 窗口与均匀亚临界谱上界

在固定 \(\beta_0=\beta_c/2\le\beta<\beta_c\) 上，原亚临界相关函数可求和，故 \(g_\beta\) 是连续非负 torus 密度。实际调用的经典 Fourier 输入均来自 [ADC v4，§5.2--§5.3](https://arxiv.org/html/1912.07973v4)：坐标单调性、infrared 上界及 Corollary 5.5 的小动量比较。该节的最近邻反射正性工具适用三维；没有使用论文的四维 Gaussianity 结论。

审查重新计算正周期 Gaussian 的 Fourier 系数：
\[
 (2\pi)^{-3}\int_{\mathbb T^3}
 \sum_{m\in\mathbb Z^3}e^{-|p+2\pi m|^2/r^2}
 e^{-ipx}\,dp
 =\frac{r^3}{8\pi^{3/2}}e^{-r^2|x|^2/4}.
\]
这个系数确实非负。因此 \(0\le G_\beta\le G\) 与 BS 空间包络可直接进入求和，得到
\[
 \int_{|p|\le r}g_\beta(p)\,dp\le Cr^{2\Delta},
 \qquad 0<r\le1.
 \tag{RLS3}
\]
常数对所定温度区间一致。这里没有用 \(\chi(\beta)\) 作为未支付的整体代价。

小立方体 \(Q_r=[r/12,r/6]^3\) 的选择正确：其体积为固定常数乘 \(r^3\)，并满足 \(|p|<r\)、\(\|p\|_1\le r/2\)。作者 LS9 仅在 \(\|p\|_1\le1\) 使用，所以轴点没有越出 Brillouin 区的问题。两次比较方向是
\[
 g_\beta(r,0,0)
 \le g_\beta(\|p\|_1,0,0)
 \le g_\beta(p)+C.
\]
平均后得到轴上 \(Cr^{2\Delta-3}\) 上界，坐标单调性再控制所有小动量方向，infrared 上界控制剩下的紧区域。故
\[
 0\le g_\beta(p)\le C|p|^{-s},\qquad s=3-2\Delta\in(1,2)
\]
是已支付的均匀结论。只用坐标单调而不做轴平均，会漏掉细轴方向；作者的额外比较确实补上这一点。

## 4. 临界谱密度与共同代表元

不能在临界点直接假设相关函数绝对可求和。作者没有这样做。

因为 \(s<3\)，上述包络在 torus 可积；还可选
\(1<p<3/s\)
得到一致 \(L^p\) 界。任意温度趋临界的弱密度聚点，其 Fourier 系数都等于原临界自由态的 \(G(x)\)。这一点由有限自由态的温度连续性与 GKS 的两个单调上确界交换给出：
\[
 \sup_{\beta<\beta_c}\sup_\Lambda G_{\Lambda,\beta}(x)
 =\sup_\Lambda\sup_{\beta<\beta_c}G_{\Lambda,\beta}(x)
 =\sup_\Lambda G_{\Lambda,\beta_c}(x).
\]
有限测度的 Fourier 唯一性识别出唯一临界谱测度。弱 \(L^p\) 紧性和包络保证它有密度，排除原点原子以及别的奇异部分；没有从临界唯一性偷推绝对 Fourier 收敛。

作者对单调代表元的 Helly 细节也成立。选有理点收敛的一个子序列，定义右侧有理上确界 \(h_+\) 与左侧有理下确界 \(h_-\)。它们夹住点值的上下极限，并且
\[
 h_-(x+\epsilon\mathbf1)\le h_+(x).
\]
若某点有严格间隙，该点就是沿 \(\mathbf1=(1,1,1)\) 的一维单调函数 \(h_-\) 的右跳点。每条这样的直线只有可数跳点；对相应线坐标应用 Fubini，间隙集为三维零测集。这一步不需要错误地从各坐标线的不连续性推联合连续性。

有理集合可数保证代表元可测；局部有界、可数紧矩形穷尽及全局可积包络给所选子序列的 \(L^1\) 收敛。Fourier 唯一性再次识别它是已经构造的临界 \(g\)。在开正交象限上固定这个单调代表元，反射到其他象限即可。没有宣称完整温度族在每个动量点逐点收敛。

## 5. 全实网格谱极限与 alias

逐项核对
\[
 F_a(k)=c^2a^s g(ak)\mathbf1_{[-\pi/a,\pi/a]^3}(k),
 \qquad
 \widehat f_a(k)=a^3\sum_x f(ax)e^{-iakx}.
\]
将 \(p=ak\) 代入原谱协方差，确实得到作者 LS20；没有额外 \(a^3\) 或 \(2\pi\) 因子。Riesz Gaussian 积分给
\[
 B_\Delta=
 2^{3-2\Delta}\pi^{3/2}
 \frac{\Gamma(3/2-\Delta)}{\Gamma(\Delta)}.
\]
沿法向积分后，
\(B_\Delta(2\pi)^{-1}\sqrt\pi\,\Gamma((s-1)/2)/\Gamma(s/2)\)
恰为作者的 \(A_\Delta\)。

Poisson 展开中的 shifted argument 在基本立方体内满足
\[
 |k+2\pi m/a|\ge |k|,
 \qquad |k+2\pi m/a|\ge\pi|m|/a \quad(m\ne0).
\]
第一个式子可逐坐标检查，第二个用
\(2|m_i|-1\ge|m_i|\)
处理非零坐标。于是 \(N+4\) 阶 Schwartz 衰减提供
\[
 |\widehat f_a(k)|
 \le C_{f,N}(1+|k|)^{-N},
 \quad 0<a\le1,\ k\in[-\pi/a,\pi/a]^3.
 \tag{RLS4}
\]
三维的 \((1+|m|)^{-4}\) 求和可收敛；非零 aliases 在固定紧集上一致趋零。

H2 已由 BS 延至 Schwartz，故可选 Fourier 紧支撑测试
\(\widehat f=\psi\)、\(\widehat g=1\) 于 \(\operatorname{supp}\psi\)，并通过实虚部作合法的复化。网格足够小时，这两个测试在基本区完全没有非零 alias。协方差极限因此识别 \(F_a\to B_\Delta|k|^{-s}\) 的分布极限。

固定的临界单调代表元使每个 \(F_a\) 在开象限单调；越过基本区边界时只降到零。在不触原点的上下矩形上，以平均值夹逼点值，利用极限密度的连续性，得到每个开象限点的收敛。矩形积分可由光滑近似和局部一致包络从分布收敛得到。由此排除的是一组与 \(a\) 无关的坐标平面，足以作后续几乎处处法向纤维积分。没有依赖随网格变化的零测集，也没有退化成只沿一个网格子序列的结论。

## 6. 完整微观投影公式和幂次

作者 LS25--LS27 是平稳协方差的 Hilbert 表述，本身不需要 Gaussianity。平面自旋系数的 Fourier 多项式稠密于
\(L^2(A^{\mathrm{lat}}(q)dq)\)；
有限性来自这张平面谱测度总质量等于 \(G(0)=1\)。有零密度的区域按零范数商处理。

对 \(X=\sum u_x\sigma_x\)、\(u\in\ell^1\)，其协方差泛函的代表元是
\(B_u^{\mathrm{lat}}/A^{\mathrm{lat}}\)。它属于所需 Hilbert 空间，因为法向 Cauchy--Schwarz 给
\[
 \frac{|B_u^{\mathrm{lat}}(q)|^2}{A^{\mathrm{lat}}(q)}
 \le\frac1{2\pi}\int g(p,q)|\widehat u(p,q)|^2\,dp.
\]
右侧对切向积分恰受 \(\operatorname{Var}X\) 控制。密度为零处的分子也为零；个别无穷密度纤维可置于 Fubini 零测例外。Hermitian 对称保证实系数闭包得到相同最优值，而非扩大成错误的复优化空间。

最重要的尺度检查为
\[
 \widehat u(ak)=ca^{-\Delta}\widehat f_a(k),\qquad
 A_a(q)=c^2a^{s-1}A^{\mathrm{lat}}(aq),
\]
\[
 B_u^{\mathrm{lat}}(aq)=c^{-1}a^{\Delta-2}B_{a,f}(q).
\]
因此原商的系数是 \(a^{-2}\)，它被切向变量变换的 \(a^2\) 精确消去。作者 LS29 正是全部微观平面投影能量，不是预设的连续候选能量。这支付了原路线中最优值的上界问题所需的关键入口。

## 7. 逆协方差商的极限

对几乎每个非零切向 \(q\)，
\[
 A_a(q)\to A(q)>0,\qquad B_{a,f}(q)\to B_f(q).
\]
法向主导函数为
\((\omega^2+|q|^2)^{-s/2}\)，在无穷处可积正是由于 \(s>1\)，也就是 \(\Delta<1\)。原点和切向坐标轴可丢在固定零测集中。

不能直接用分母的下界作统一估计。作者实际使用的是先在每个网格作 Cauchy--Schwarz：
\[
 0\le\frac{|B_{a,f}(q)|^2}{A_a(q)}
 \le C_{f,N}\int_{\mathbb R}
 |(\omega,q)|^{-s}(1+|(\omega,q)|)^{-2N}\,d\omega.
 \tag{RLS5}
\]
右侧对 \(q\) 可积，因为三维原点需要 \(s<3\)，无穷处只需 \(2N>3-s\)。这样同时控制小分母和高切向频率，不需要任何额外一致椭圆性，也没有把 \(\sup\) 与极限裸交换。

分子、分母的法向极限识别商的几乎处处极限，再用 RLS5 作切向 dominated convergence，完整证明 RLS2。此步骤对于每个固定 Schwartz bulk 源成立，包括跨越平面的源；下面的具体 \(p_f\) 公式没有被错误推广到这些源。

## 8. 显式解码器与 signed 尾

完整核对了旧 plane-rank P4a--P6 及其独立 review 的法向 Gaussian 积分。对正高度 \(t\)，
\[
 p_t(z)=\frac{1-\Delta}{\pi}
 \frac{t^{2-2\Delta}}{(t^2+|z|^2)^{2-\Delta}}
\]
是积分为一的非负核，且其 Fourier 变换给正确的 covariance normal equation。平均到紧支撑严格上半源 \(f\) 后，
\[
 \widehat p_f=B_f/A,\qquad
 |p_f(z)|\le C_f(1+|z|)^{-(4-2\Delta)}.
\]
这里 \(p_f\) 可以有符号，证明并未利用它必非负。

由于 \(4-2\Delta>2\)，可选择
\(2<m<4-2\Delta\)；
平滑截断 \(p_f\) 的尾在 BS22 的 \(p_m\) 范数中趋零。这给原 lattice plane 解码器
\(Z_a=ca^{2-\Delta}\sum_zp_f(az)\sigma_{(0,z)}\)
的一致二阶尾控制及混合尾控制。BS3 的紧截断极限遂给
\[
 E[U_a(f)Z_a(f)]\to L_\Delta(f),\qquad
 E[Z_a(f)^2]\to L_\Delta(f).
\]
RLS2 加 Hilbert 展开得到
\(\|P_{\mathcal L}U_a(f)-Z_a(f)\|_2\to0\)。
这是新支付的渐近最优性；已知 explicit decoder 本身没有被重算成新发现。

## 9. 原无限平面条件乘积的适用范围

information-flow IF1--IF3 的完整证明已独立核对。有限图的 signed 背景比较使用 [Ding--Song--Sun，Theorem 1.1](https://arxiv.org/html/2107.09243v3)。任意已固定平面图样产生共同有符号场，而远处外边界场夹在 \(\pm h_N\) 之间；该有限不等式移去共同 signed 场后，单调耦合给每个固定有限目标集的总变差上界
\[
 \sum_{x\in K}\langle\sigma_x\rangle_{Q_N}^{+}\to0.
\]
最后的临界消失输入来自 [Aizenman--Duminil-Copin--Sidoravicius 的原始连续性结果](https://www.unige.ch/~duminil/publi/Ising3d.pdf)，适用于原三维最近邻模型。这里没有从一般有限 DLR 自动断言无限两侧独立。

上界对整个平面图样和外层图样一致。先在固定有限目标上构造可测半空间核，再在给定全平面和远外部的有限条件乘积中替换两侧核，最后平均外部并取极限，得到真正的无限临界条件乘积。

对 LS 的每个固定 \(a\)，严格上半紧源涉及有限个自旋，因此这个原无限体积恒等式可直接用于 \(U_a(f)\)：
\[
 \|E[U_a(f)\mid\mathcal B]\|_2^2
 =E[U_a(f)U_a(\theta f)].
 \tag{RLS6}
\]
不需要将 IF 的收敛速率统一到 \(a\downarrow0\)；没有同时选择未经控制的外盒大小 \(N(a)\)。然后才用 H2 取网格极限。此次审查重建的是这个已继承的固定网格无限半空间接口，没有新增临界混合速率。

## 10. 每个非零 signed 上半源的严格余量

嵌套正交投影使
\[
 \|M_a-P_{\mathcal L}U_a\|_2^2
 =E[U_a(f)U_a(\theta f)]-\|P_{\mathcal L}U_a\|_2^2.
\]
由 H2 和 RLS2，极限确为
\(R_\Delta(f)=Q(f,\theta f)-L_\Delta(f)\)。
下一个问题是对有符号源严格为正；单纯点核正性不够。

独立重新核对了连续速率概率：
\[
 \rho=\frac32-\Delta\in(1/2,1),\qquad
 \nu_q(dr)=Z_q^{-1}(r^2-|q|^2)^{-\rho}
       \mathbf1_{r>|q|}\,dr,
\]
\[
 Z_q=\frac12|q|^{1-2\rho}
 B(\rho-\tfrac12,1-\rho).
\]
在 \(r=|q|\) 处 \(\rho<1\) 保证可积，无穷处 \(2\rho>1\) 保证可积。原 full Fourier 密度的 resolvent 分解给
\[
 Q_q(t)=A(q)\int e^{-r|t|}\nu_q(dr).
\]
\(A(q)\) 的归一化与第 5 节一致，并非只差一个未追踪常数。

对
\(H_f(q,r)=\int_0^\infty e^{-rt}\widehat f_t(q)\,dt\)，
反射协方差及线性投影两项之差是
\[
 R_\Delta(f)=\frac1{(2\pi)^2}\int A(q)
 \left[\int|H_f|^2\,d\nu_q-\left|\int H_f\,d\nu_q\right|^2\right]dq.
 \tag{RLS7}
\]
括号是复值函数的实非负方差。正高度的紧支撑及已付能量界使这些积分合法。

若某个 \(q\) 的时间剖面不恒零而该方差为零，\(H_f(q,\cdot)\) 就在连续正密度支持上几乎处处为常数。连续性和解析性将它延成整段常数；沿实轴趋无穷时它趋零，所以常数为零。紧支撑 Laplace 唯一性随即迫使该时间剖面为零，矛盾。非零 \(f\) 的切向 Plancherel 范数保证非零时间剖面占有正测度的 \(q\) 集；而 \(A(q)>0\)。故 \(R_\Delta(f)>0\) 对每个非零实 signed 紧支撑严格上半源成立。

旧点回归常数
\([2^{-2\Delta}-(1-\Delta)]R^{-2\Delta}\)
也匹配；其正号仅在 \(1/2<\Delta<1\)。作者先对每个固定 mollifier 源取 \(a\downarrow0\)，再去 mollifier，不声称未平滑原点自旋的最优微观投影极限，也没有给不存在的连续点场赋有限方差。

## 11. Gaussian 分支的 LS46

这部分额外假设 BS4 所需的 bulk 法则收敛，并假设该极限 Gaussian。它不能从 H2 单独推出。

BS 的法向 \(L^2\) 迹构造使 bulk 与有限光滑 trace 联合 Gaussian；\(p_f\) 的尾用第 8 节先截断再去截断。因此 \(T(p_f)\) 是 \(U=\Phi(f)\) 在整张 Gaussian trace 的条件均值。对任意固定有限 Schwartz trace 向量 \(\mathbf T_a\) 和固定有界连续 \(H\)，有
\[
 E[(M_a-P_{\mathcal L}U_a)H(\mathbf T_a)]
 =E[(U_a-Z_a)H(\mathbf T_a)]+o(1).
\]
第一个替换是原微观条件期望的精确性质，第二个是 LS36 与 Cauchy--Schwarz。联合分布收敛配合二阶一致界给统一可积性，极限为
\(E[(U-T(p_f))H(\mathbf T)]=0\)。

若 \(H\) 是固定多项式，替换误差仍由
\(\|P_{\mathcal L}U_a-Z_a\|_2\|H(\mathbf T_a)\|_2\)
控制；后一因子由配对高阶矩界一致有界。传极限所需的更高阶统一可积性和 \(p_f\) 截断去除，同样用绝对系数包络及 BS22 支付。没有把任意 signed 源方差直接放进非负系数专用的 Gaussian 上界。

于是 LS46 同时成立：\(N_a\) 的平方范数趋向正数，而它与每个固定有限光滑 trace 的固定连续/多项式函数渐近正交。该结论没有把有界连续 \(H\) 的量词强化成依赖 \(a\) 的解码器族，也没有交换条件 sigma-field 与极限。因此它与假设的 Gaussian bulk 分支并不矛盾，尚不产生四阶 cumulant 下界。

## 12. 原始文献的精度问题和审查边界

ADC 的 Appendix A.3 已全文读至有限 transfer-matrix 证明结束，§5.2--§5.3 已全文读至 Corollary 5.5 的证明结束。主 §5.3 的谱质量是平面 covariance quadratic form；正谱权重和 Fourier 单调性确实支持 LS。

作者标出的 Appendix (A.21) 一般 \(v\) 总质量界不能使用。若 \(v\) 是两个相邻平面点的正单位和，其零距离协方差为 \(2+2G_\beta(e)>2\)，已超过那个显示界的右侧。此处无需数值实验。主文 (5.16) 的正确质量及 transfer 矩阵非负谱权重不受这一附录显示式影响。LS 用自己证明的 Gaussian-window 质量界，而未依赖错误式。因此这是被作者如实隔离的原文问题，不是 LS 必修漏洞，也不是新的历史优先权主张。

对 DSS，本次直接读了有限图设定、Theorem 1.1 及 §2 全部有限归纳证明，包括其 Lemma 2.1 的代数结尾。对 ADS，本次核的是原始 nearest-neighbor/三维适用声明与 Corollary 1.4--1.5；没有声称重新审完该长篇的所有随机流祖先证明。information-flow 本地无限平面 passage 则已完整重建。

完整题面的以下要求仍未关闭：H2 本身、固定纯幂的原场全实网格法则及全部混合矩、非 Gaussian、完整 OS/clustering、分离点光滑 Schwinger 函数以及完整有限像 Möbius/SCT 协变。本票认可的是新增条件桥，不是主问题成功声明。

## 13. 执行记录与最终处置

本独审 **零次数学程序运行，零次旧 checker 重跑，零次模拟**。解析核对涵盖谱构造、归一化、alias、逆商支配、半空间次序、strict signed 余量和 Gaussian 条件分支。元数据命令使用 uv 指定运行时，仅计算 UTF-8 字节、LF/CR、SHA256 和普通 Git blob 身份；它不是数学检验。

一次原始来源访问
https://arxiv.org/html/1311.1937v2
返回 Internal Error；随后成功读取作者公开 PDF，未以失败抓取充作已读原文。其余实际原始阅读范围、工具回执和本票冻结身份在交接中分别记录。没有因审查而变更作者冻结稿或其他并发文件。

**最终处置：LS 冻结 v1 可采用为一个经过非作者完整解析复核的条件定理包。零项待修正。** 下一项真正需要的新证据是排除 LS46 描述的非线性信息丢失，或把 LS39 接到原 bulk connected-correlation 的严格下界；本审查不将这些尚未证明的接口算作已完成。

