# 正则保护半径扩大电流增长窗

日期：2026-10-07。Unit：Ising 3.3.3。根研究分支在[首批固定奇源定理](growing-odd-source-factorization.md)与[源数一致补充稿](logarithmic-source-cardinality.md)之后重新选择二次外部比较的最大半径。首批已经发布为 [4a7eb47e3617168dc00c4e2498d2d0b64eee5a16](https://github.com/TheorySwampland/ising-model/commit/4a7eb47e3617168dc00c4e2498d2d0b64eee5a16)。两个前稿保持原文，其旧充分指数仍成立。

本稿只增加一个确定性的正则保护半径选择：将最后一个保留正则半径用于控制全部短源分母，其余半径继续做原二次比较。该选择将实际外部根窗由任意 \(\nu<1/6\) 扩大到任意 \(\nu<1/5\)，相应奇源根运输窗由 \(a<1/36\) 扩大到 \(a<1/30\)，完整局部 IIC 窗由 \(\delta<1/108\) 扩大到 \(\delta<1/90\)。后者保留源数一致性，允许 \(k_N=o(\log N)\)。

所有模型、边界态、电流与观察约定均与[确切题面](../input/problem.md)及首批一致：三维最近邻单位耦合、零场、固定临界无限自由态；原单电流保留全部非负整数计数。外部观察包含跨界边。原始非高斯共形标度极限仍未解决。

## 1. 被复用的实际定理

记
\[
G(x)=\langle\sigma_0\sigma_x\rangle,\qquad
q(j)=G(je_1),\qquad
\chi_R=\sum_{x\in\Lambda_R}G(x),\qquad
\Lambda_R=\{x:\|x\|_\infty\le R\}.
\tag{GS1}
\]

以下均是实际临界态的已核输入，不假定临界指数存在。

1. [regular-annuli-susceptibility-upgrade.md](regular-annuli-susceptibility-upgrade.md) 的 Theorem 1：对每个固定 \(\gamma>3/2\) 和固定比例间隔 \(Q\)，若 \(U\ge m^\gamma\) 且 \(m\) 充分大，在 \([m,U/2]\) 中至少有 \(c_{\gamma,Q}\log(U/m)\) 个两两相邻比至少 \(Q\) 的完整 P1–P4 正则 dyadic 半径。常数对全部这些 \(m,U\) 一致。其原始 unit 磁化率输入为 \(\chi_R\ge cR^{4/3}\)；严格版本 \(\chi_R/R^{4/3}\to\infty\) 不需要用于本稿。
2. [quadratic-annular-source-comparison.md](quadratic-annular-source-comparison.md) 的 (6)：根 \(x,x'\in\Lambda_h\)、共同远端 \(p\notin\Lambda_S\)，正则标记半径在 \([m,H/2]\)，且 \(m\ge6h,H\ge2m,S\ge6H\) 时，
\[
\operatorname{TV}\left(
\mu_{xp}|_{\mathcal E_{\Lambda_S}},
\mu_{x'p}|_{\mathcal E_{\Lambda_S}}\right)
\le C\left[
\frac{|x-x'|}{m}+\frac1L+
\frac{\rho_H(S)}{g_*(H)}
\right],
\tag{GS2}
\]
其中
\[
g_*(H)=\min_{\substack{x,y\in\Lambda_H\\x\ne y}}G(x-y),\qquad
\rho_H(S)=\max_{\substack{x,y\in\Lambda_H\\x\ne y}}
\mu_{xy}(C_x\not\subset\Lambda_S).
\tag{GS3}
\]
3. 首批 GO9 的有限源反射及同一无限自由极限：
\[
G(x-y)\,\mu_{xy}(C_x\not\subset\Lambda_S)\le C/S
\quad(x,y\in\Lambda_H,\ x\ne y,\ S\ge4H+4).
\tag{GS4}
\]
因此始终保留两次短源分母，
\[
\frac{\rho_H(S)}{g_*(H)}
\le \frac{C}{S\,g_*(H)^2}.
\tag{GS5}
\]

(GS2) 的远端 \(p\) 相关 admissible 标记集合继续准确采用原稿 (3)。两个近根使用相同集合；每个集合仍包含原证明保证的正比例扇区。以下只改变可用正则半径的选择及其外部包络，不将这些集合替换成整个环带。后面的奇源局部比较则仍使用其原稿指定的完整环带；两种标记约定各自保留。

## 2. 一个正则半径控制整个近根立方体的源分母

设 \(R\) 是同一组常数的完整 P1–P4 正则半径。P3 与 P1 给
\[
c\chi_R
\le\chi_{2R}-\chi_R
=\sum_{z\in\Lambda_{2R}\setminus\Lambda_R}G(z)
\le C R^3q(R).
\]
最后一步只用 \(Re_1\) 与上述壳中所有点均在 P1 的
\(\operatorname{Ann}(R/2,8R)\) 内。于是
\[
q(R)\ge c\frac{\chi_R}{R^3}\ge cR^{-5/3}.
\tag{GS6}
\]
常数只依赖固定模型与该组正则性常数。

当 \(R\) 为充分大的 dyadic 半径时，令 \(H=R/8\)，它仍是整数。任意 \(x,y\in\Lambda_H\) 满足
\(\|x-y\|_1\le6H\le R\)。MMS 及轴向单调性遂给
\[
G(x-y)\ge q(\|x-y\|_1)\ge q(R)\ge cR^{-5/3}.
\]
故
\[
\boxed{g_*(H)\ge cH^{-5/3},\qquad
\frac{\rho_H(S)}{g_*(H)}\le C\,\frac{H^{10/3}}S.}
\tag{GS7}
\]

该下界只用于这样选出的 \(H=R/8\)。本稿没有宣称所有半径上的 \(g_*(H)\ge cH^{-5/3}\)，也没有把选定正则尺度的二点下界外推为全尺度纯幂定律。

## 3. 对每个外尺度选保护半径，不抽取尺度子列

**定理 3.1。** 对每个固定 \(0<\nu<1/5\)，存在 \(C_\nu,S_\nu\)，使所有实数 \(S\ge S_\nu\)、\(1\le h\le S^\nu\) 满足
\[
\boxed{
\mathfrak m_h(S):=
\sup_{\substack{x,x'\in\Lambda_h\\p\notin\Lambda_S}}
\operatorname{TV}\left(
\mu_{xp}|_{\mathcal E_{\Lambda_S}},
\mu_{x'p}|_{\mathcal E_{\Lambda_S}}\right)
\le\frac{C_\nu}{\log S}.}
\tag{GS8}
\]

**证明。** 先固定
\[
\nu<d,\qquad \gamma_e>3/2,\qquad
\gamma_e d<e<3/10,
\qquad m=\lceil S^d\rceil,\quad U=\lfloor S^e\rfloor.
\tag{GS9}
\]
这样的参数存在，因为 \(\nu< (3/10)/(3/2)=1/5\)。全部参数在 \(S,h,p\) 变化前固定。严格幂差保证充分大 \(S\) 时 \(m\ge6h\) 与 \(U\ge m^{\gamma_e}\)。

选择一个固定 dyadic 倍率 \(Q\)，不小于 \(32\) 及二次定理 (2) 所需的全部几何与 P4 分离常数。正则半径定理给
\[
m\le R_1<\cdots<R_J\le U/2,\qquad
R_{j+1}\ge Q R_j,\qquad
J\ge c\log(U/m)\ge c'\log S .
\tag{GS10}
\]
选 \(R_*=R_J\) 作保护半径，令
\[
H=R_*/8,\qquad L=J-1,
\]
并仅用 \(R_1,\ldots,R_{J-1}\) 做二次比较。充分大 \(S\) 时 \(J\ge2\)，因此
\[
H\ge Qm/8\ge4m,\qquad
H\le U/16,\qquad
R_{J-1}\le R_*/Q\le H/4.
\tag{GS11}
\]
所有剩余标记都在 \(\Lambda_{H/2}\) 中，特别满足 (GS2) 的近根包络。删掉一个半径后仍有 \(L\ge c''\log S\)。不要求 \(R_*\) 与 \(U\) 可比；其上界足以控制尾项，其下界由已选半径的间隔保证。

因为 \(e<1\)，还同时有 \(S\ge6H\) 与 \(S\ge4H+4\)。将 (GS7)、(GS10)–(GS11) 插入 (GS2)，用 \(|x-x'|\le2h\)，得到
\[
\mathfrak m_h(S)\le
C_\nu\left[
S^{\nu-d}+\frac1{\log S}+S^{(10/3)e-1}
\right].
\tag{GS12}
\]
两个幂指数均严格为负，所以 (GS8) 成立。

此过程对每个充分大的 \(S\) 重新选择一组实际正则半径。正则性常数及保留比例依赖已固定参数，均不依赖 \(S\) 或源位置。没有先把外尺度限制到某条正则子列。∎

## 4. 扩大的奇源根运输

对有限正奇数源数 \(k=|P|\)，令
\[
f_x=g_{\{x\}\cup P},\quad
\nu_x=\mathcal L(\mathbf n_0+\mathbf n_{\{x\}\cup P}),\quad
1\le\Omega_x=E_{\nu_x}K_x\le k.
\]
保留首批 GO5 的完整外部总流和根标记端口划分
\((N_{\mathrm{tot}}|_{\mathcal E_{\Lambda_s}},\mathcal R_x)\)。

**推论 4.1。** 对每个固定 \(0<a<1/30\)，可选 \(b,c_a>0\) 及 \(C_a,N_a\)，均不依赖有限奇数 \(k\)。设
\(h=\lfloor N^a\rfloor,s=\lfloor N^b\rfloor\)，则所有 \(N\ge N_a\)、\(u,v\in\Lambda_h\) 与任意 \(P\subset\Lambda_N^c\) 满足
\[
\left|\frac{f_v}{f_u}-1\right|
+\left|\frac{\Omega_v}{\Omega_u}-1\right|
\le C_a\left[\frac{k}{\log N}+k^3N^{-c_a}\right],
\tag{GS13}
\]
以及
\[
\begin{split}
&\operatorname{TV}\left(
\mathcal L_{\nu_u}(N_{\mathrm{tot}}|_{\mathcal E_{\Lambda_s}},\mathcal R_u),
\mathcal L_{\nu_v}(N_{\mathrm{tot}}|_{\mathcal E_{\Lambda_s}},\mathcal R_v)
\right)\\
&\hspace{12mm}\le
\min\left\{1,C_a\left[\frac{k}{\log N}+k^2N^{-c_a}\right]\right\}.
\end{split}
\tag{GS14}
\]

**证明。** 固定
\[
0<\kappa<1/3,\quad 0<\nu<1/5,\quad
a<\nu b,\quad b<\kappa/2.
\tag{GS15}
\]
这些参数存在，因为 \(a< (1/5)(1/3)/2=1/30\)。
首批的精确混合与全部固定源无限体积身份不变。令
\[
D_W=\operatorname{TV}(\alpha_u,\alpha_v)
+\sum_p\alpha_{u,p}\operatorname{TV}(\mu_{up}^{\mathrm{ext}},\mu_{vp}^{\mathrm{ext}}),
\quad W=\Lambda_s,
\]
并令 \(\beta_x\) 为有非根带源组件触窗的概率，
\(e_x=E_{\nu_x}(M_W^x/\widehat K_W)\le\beta_x\)。
两点相对移动界及 (GS8) 给
\[
D_W\le C\left[(\log N)^{-1}+N^{a-\kappa}\right],\qquad
e_x,\beta_x\le C k^2N^{2b-\kappa}.
\tag{GS16}
\]
阈值只需保证两点相对移动误差小于 \(1/4\)，故独立于 \(k\)。

源数补充稿 LC10–LC14 的相对身份，在两个根方向分别应用，给
\[
\left(\frac{\Omega_v}{\Omega_u}-1\right)_+
\le(k-1)D_W+k e_u,
\]
以及对应的反向比率上界。若正数 \(R\) 满足
\((R-1)_+\le B\)、\((R^{-1}-1)_+\le B\)，则
\(|R-1|\le B\)。同理，LC12 同时给两方向的 \(f\) 比。
因此其总误差至多
\[
C[kD_W+k(e_u+e_v)+kN^{a-\kappa}]
\le C\left[\frac{k}{\log N}+k^3N^{-c_a}\right],
\]
其中取 \(c_a\le\min(\kappa-a,\kappa-2b)>0\)。这里不需要令这个上界先小于一。

首批 GO22 的标记外部比较为
\[
\operatorname{TV}_{\mathrm{marked}}\le
2(\beta_u+\beta_v)+kD_W .
\]
结合 (GS16) 与概率截断即为 (GS14)。∎

固定 \(k\) 时，\(|\Omega_v-\Omega_u|\le k|\Omega_v/\Omega_u-1|\)，于是首批 GO5 的全部量都在扩大后的 \(a<1/30\) 范围中以 \(O_{k,a}(1/\log N)\) 稳定。若 \(k_N=o(\log N)\)，(GS13) 的相对量及 (GS14) 的标记外部 TV 仍一致趋零。增长 \(k\) 时，本稿没有把相对重数稳定误写成绝对均值差的同一速率。

## 5. 扩大的完整局部 IIC 窗及增长源数量

**推论 5.1。** 对每个固定 \(0<\delta<1/90\)，存在独立于有限奇数 \(k\) 的
\(C_\delta,c_\delta,N_\delta>0\)，使所有充分大实数 \(N\)、整数
\(1\le n\le\lfloor N^\delta\rfloor\)、\(u\in\Lambda_n\) 及任意
\(P\subset\Lambda_N^c,\ |P|=k\)，满足
\[
\boxed{
\operatorname{TV}\left(
\mu_{\{u\}\cup P}|_{E(\Lambda_n)},
\mu_{u\infty}|_{E(\Lambda_n)}
\right)
\le
\min\left\{1,C_\delta\left[
\sqrt{\frac{k}{\log N}}+k^2N^{-c_\delta}
\right]\right\}.}
\tag{GS17}
\]
目标也可换成任意原远端口 \(p_0\in P\) 的 \(\mu_{up_0}\)。
故允许 \(k_N=o(\log N)\)，仍在这些多项式增长窗上得到一致局部 IIC 收敛。

**证明。** 源数补充稿 LC8–LC28 的有限代数、源数预算、正亏损、共同环带混合与完整计数极限，均不依赖其中 LC6 的具体充分指数 \(1/6\)。唯一替换是使用本稿 (GS8) 的 \(\nu<1/5\)。固定
\[
\gamma_\ell>3/2,\quad 0<\kappa<1/3,\quad 0<\nu<1/5,
\qquad
2\delta<\alpha,\quad
\gamma_\ell\alpha<a<\nu b,\quad b<\kappa/2.
\tag{GS18}
\]
这些参数存在，因为其严格下端要求逼近 \(3\delta\)，上端容量逼近 \(1/30\)，且 \(\delta<1/90\)。

照原稿取
\(r=\lceil N^\alpha\rceil,M=\lfloor N^a\rfloor,s=\lfloor N^b\rfloor\)。
局部比较仍选自己的 \(L\asymp\log N\) 个完整正则环带。对这个内部选择，\(\gamma_\ell\) 与定理 3.1 证明内部使用的 \(\gamma_e\) 可以不同；后者已封装为一个对全部 \(M\le s^\nu\) 成立的外部模定理。

LC31–LC32 的实际源预算现在仍准确为
\[
B_k\le C\left[
\frac{k}{\log N}+kN^{a-\kappa}+k^3N^{2b-\kappa}
\right],\qquad
\text{二击平方根修正}\le
C k^{3/2}\frac{N^{(5a/3-\kappa)/2}}{\log N}.
\tag{GS19}
\]
新的范围给 \(a<\nu\kappa/2<\kappa/10\)。因此原稿全部五个必要正幂差仍严格为正：
\[
\frac{\kappa-a}{2},\quad
\frac{\kappa-2b}{2},\quad
\frac{\kappa-5a/3}{2},\quad
\alpha-2\delta,\quad
\kappa-2\delta.
\tag{GS20}
\]
取 \(c_\delta\) 不大于它们最小值的一半。开方次可加性与
\(k^{1/2},k,k^{3/2}\le k^2\) 将所有其余误差吸收为
\(C_\delta k^2N^{-c_\delta}\)。共同混合仍只在原远端 \(N\) 使用一次两源 IIC；因 \(\delta<1/90<1/9\)，该项不成为新限制。这正是 LC28–LC34 的同一完整证明，得到 (GS17)。

尺度选择和误差截断不要求 \(B_k\) 小，所以所有阈值保持独立于 \(k\)。先为每个有限源集完成自由体积极限，再应用上述统一不等式允许 \(k\) 随 \(N\) 增长。未取无限源电流。∎

一个严格位于新增范围内的参数实例是
\[
\delta=\frac1{100},\quad
\kappa=\frac{33}{100},\quad
\nu=\frac{39}{200},\quad
\gamma_\ell=\frac{38}{25},\quad
\alpha=\frac{101}{5000},\quad
a=\frac{31}{1000},\quad
b=\frac{41}{250}.
\tag{GS21}
\]
确有
\(2\delta=0.02<0.0202=\alpha\)，
\(\gamma_\ell\alpha=0.030704<0.031=a<0.03198=\nu b\)，
\(b=0.164<0.165=\kappa/2\)。
为了构造这一个 \(\nu\) 对应的定理 3.1，可另取
\(\gamma_e=38/25,d=49/250,e=299/1000\)；
\(\nu<d\) 且 \(\gamma_e d=0.29792<e=0.299<0.3\)。
这些是精确有理数比较的十进制写法，不是数值试验对渐近结论的替代。

## 6. 来源、审查与实际剩余义务

新增步骤是 (GS6)–(GS12) 的保护半径选择及其代入。P1–P4、全尺度磁化率、二次颜色交换、单电流有限反射、精确奇源反向倾斜和源数一致方差均保留各自原证明的归属。

关键既有来源的固定 Git blob 为：

| 来源 | Git blob |
|---|---|
| regular-annuli-susceptibility-upgrade.md | c952f5895a4d4627b8a140022169b56ca6ddb574 |
| quadratic-annular-source-comparison.md | 69250e88477e475c0659aa22615b92fb5910a8e0 |
| 首批 growing-odd-source-factorization.md（4a7eb47） | 2268ef099a200e597928b4e40fbc6f11e1f01a4e |
| 本次 logarithmic-source-cardinality.md 冻结稿 | b964a223878dfb7cbfdf886f0ae898a0207956e2 |

源数补充稿的[独立复核](review-logarithmic-source-cardinality.md)已检查全部显式 \(k\) 常数、阈值、有限源极限次序与 (LC28) 的共同混合。根分支在写本稿前重读以上关键原式、完整参数证明及两个前稿；另一独立分支另行重算保护半径几何和源数继承。最终正文还须按其固定哈希审查，复核记录另存。

本稿没有重新执行有限颜色交换，也没有用保护半径改变任何有限图的法则。(GS2)–(GS5) 已经在固定半径的无限临界法则中成立，此处仅使用这些真实不等式的统一半径选择。不存在将无限态正则性直接塞入有限图相关函数的步骤。

正则保护不改变 \(1/\log\) 的外部速率或局部平方根速率。它没有使径向响应可积、没有生成实际非高斯缺陷的正下界，也没有使除以格距的特殊共形响应消失。全部源数、窗口和外部记录结论仍属于原题的中间输入。原始固定纯幂全标度极限及完整 Möbius 联合目标保持未解决。

