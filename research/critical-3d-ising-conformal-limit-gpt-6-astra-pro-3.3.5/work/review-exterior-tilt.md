# Independent review of exterior positive tilts

日期：2026-10-07。第九批。固定三维零场最近邻临界自由 Ising 态。

**结论：通过被审稿新增 §§4–5 的精确陈述与证明。** 本次独立重建了全源归一化、非根命中概率的显式源数常数、相对 multiplicity 预算、完整实倾斜的正 Taylor 重求和，以及任意非零非负 \(\ell^1\) 远端源的极限。未发现需要修改的数学错误。

审阅对象是本 unit 的
[review-endpoint-progress.md](review-endpoint-progress.md)，本次读取时为
22,324 字节、491 行，Git blob
\(586f69e26ae8ee5c215654cacd7a6216a5debb84\)。
**批准范围为新增 R11–R27，连同它们对明确继承输入的量词使用；不是对被审稿全部历史输入的重新认证。**
其中 R9、R10 和定量桥界保留各自来源。本稿不把同行 review 标签当成这些历史长链的独立证明，也不将这个范围内的通过扩写为对局部 IIC 增长源数版或场独立性的批准。

## 1. 来源与独审范围

以下文件在固定提交
[731a34cea511eda2cdbad84cda6fa59755af6209](https://github.com/TheorySwampland/ising-model/commit/731a34cea511eda2cdbad84cda6fa59755af6209)
通过 GitHub connector 读取，路径前缀均为
\(research/critical\text{-}3d\text{-}ising\text{-}conformal\text{-}limit\text{-}gpt\text{-}6\text{-}astra\text{-}pro\text{-}3.3.3/work/\)。

| 文件 | Git blob | 本次使用 |
| --- | --- | --- |
| growing-odd-source-factorization.md | 2268ef099a200e597928b4e40fbc6f11e1f01a4e | 全文读取，重算 GO6–GO25 的接口、有限源与体积极限次序；其后全读以核对增长源数没有被扩展到局部 IIC。 |
| review-growing-odd-source-factorization.md | 1f82c14da71f851899b1fc4f4aef8a9214a8f887 | 全文读取；明确它原来只批准固定 cardinality，不能替代当前源数一致性的重算。 |
| source-multiplicity-response.md | ed714c80d02efcaac1d3136261465a64e5869dd6 | 完整核对 §§1–4 所需的 root-excluding switch、边界预算与共同 exterior 观测量。后续不作为当前新结论的输入。 |
| odd-source-total-current-mixing.md | d70cd8ba867c3f3d3dfe48806d13d7bb811eb8d4 | 全文读取，重算有限全源混合、逆倾斜、TV 常数与 infinite-law passage。 |

原字节已逐 blob 核对；固定来源和读取范围见
[source-pins.json](../input/exterior-tilt-source.json)。

另直接重新打开
[Aizenman–Duminil-Copin v4，§3.1–3.2](https://arxiv.org/html/1912.07973v4#S3)，
核对 Lemma 3.3 的完整有限 switching，以及 footnote 3、式 (3.10) 对固定有限源和 \(\beta\le\beta_c\) 的无限体积范围。
这里使用的是固定有限源的两 current 没有无限正路径及相应 switching 延拓，不借用其四维定量混合结论。

带重复标签的普通 Wick 上界还独立比对本 unit
[scalar-contact.md](scalar-contact.md) §2 的有限证明。该证明先处理互异标签，再配去重复对，并使用 \(G(x,x)=1\) 补回合法 Wick 配对；它没有 actual-spectator 高阶余项的历史错误。

当前证明真正需要的定量边界输入为：

\[
\eta(h,N)
=\sup_{\substack{u,v\in\Lambda_h\\p\notin\Lambda_N}}
\left|\frac{G_{vp}}{G_{up}}-1\right|
\le C_\kappa h(N-h)^{-\kappa},
\qquad 0<\kappa<1/3,
\tag{ET1}
\]
在右边充分小时使用；

\[
\mathfrak m_h(s)
=\sup_{\substack{u,v\in\Lambda_h\\p\notin\Lambda_s}}
\operatorname{TV}
\left(\mu_{up}|_{\mathcal E_{\Lambda_s}},
      \mu_{vp}|_{\mathcal E_{\Lambda_s}}\right)
\le \frac{C_\nu}{\log s},
\quad h\le s^\nu,\quad 0<\nu<1/6;
\tag{ET2}
\]

\[
\frac{G_{zp}G_{zq}}{G_{pq}}
\le C_\kappa
\min(|z-p|_\infty,|z-q|_\infty)^{-\kappa}.
\tag{ET3}
\]

(ET1)、(ET3) 来自所读 GO6 及其明确引用的 adaptive-spectral-regularity；
(ET2) 是 GO15。被审稿已经列出其 quadratic comparison 与 regular-annuli 历史来源。本次核对 GO9–GO15 的组合和指数范围，但没有把那两篇历史主稿以及其全部前置重新证明。因此这里的逻辑批准是：**在这些明确的实际模型输入下，新增 R11–R27 的结论成立，且没有添入未说明的新模型假设。**

§§2 的 DSS／有限倾斜算子，以及 §6 的 Lee–Yang 尺度障碍不进入下述新证明；它们不在本次独审批准范围。

## 2. 非根命中的源数常数确实只有成对计数

设 \(P\subset\Lambda_N^c\) 为有限奇数源集，\(|P|=k\)，根 \(x\in W=\Lambda_s\)，\(W\cap P=\varnothing\)。
令 \(A_x=\{x\}\cup P\)，\(F_x=g_{A_x}>0\)，
\(\nu_x=\mathcal L(n_\varnothing+n_{A_x})\)。

对 \(z\notin A_x\)，只计不含根的源分量。同步 source-multiplicity 原证先固定 \(p\in P\)，令
\(E_p=(A_x\setminus\{p\})\cup\{z\}\)，第一次 switching 精确给
\[
\nu_x(z\leftrightarrow p,\ z\not\leftrightarrow x)
=\frac{G_{zp}g_{E_p}}{F_x}
 Q^{zp,E_p}(z\not\leftrightarrow x).
\tag{ET4}
\]
在右端事件上，第二个单 current 的 \(z\) 分量不含 \(x\)，因此其中必有另一个源
\(q\in P\setminus\{p\}\)。只在这个单 current 的连接事件上添加独立 vacuum，再作第二次 switching，得到
\[
Q^{zp,E_p}(z\not\leftrightarrow x)
\le
\sum_{q\in P\setminus\{p\}}
\frac{G_{zq}g_{A_x\setminus\{p,q\}}}{g_{E_p}}.
\tag{ET5}
\]
没有从一个任意 union 连接事件中删掉有源 current；根项正是靠保留“不连根”事件排除的。

将两式相乘并对 \(p\) 求和，给
\[
\mathbb E_{\nu_x}M_z
\le
2\sum_{\{p,q\}\subset P}
\underbrace{\frac{G_{pq}g_{A_x\setminus\{p,q\}}}{F_x}}_{\omega_{pq}\le1}
\frac{G_{zp}G_{zq}}{G_{pq}}.
\tag{ET6}
\]
GKS 在使用桥界之前使每个 \(\omega_{pq}\le1\)；因此不存在隐藏的远端 source-normalizer 倒数，也不存在另一个随 \(k\) 增长的常数。非零 \(M_z\) 至少为二，所以命中概率可去掉前面的二。

每个远端非根分量若进入 \(W\)，必经 \(\partial_{\rm in}W\)。边界有 \(O(s^2)\) 个格点，且到全部 ports 的距离至少 \(N-s\)。由 (ET3)，
\[
\beta_x:=\nu_x(M_W>0)
\le C_\kappa\binom{k}{2}s^2(N-s)^{-\kappa}.
\tag{ET7}
\]
这正是被审 R14。对 \(k=1\)，求和为空，\(M_W=\beta_x=0\)；没有遗留一个虚假的 root-port 桥代价。

这些恒等式先对固定全部源的有限图成立，然后在固定 \(P,x,W\) 的无限体积 passage 中成立。marked components 的有限记录包括其零 crossing counts，因而是 cylinder；两 current 分量几乎处处有限保证这些记录耗尽总质量。此后才让 \(N,k\) 改变。每个 \(k\) 都先是有限数，但已经得到的 (ET7) 常数只含显示的 \(\binom{k}{2}\)，不会产生一个隐含的 \(N_k\) 限制。

## 3. 完整正混合、逆倾斜及相对 multiplicity

定义
\[
S_x=\sum_{p\in P}G_{xp}g_{P\setminus\{p\}},
\qquad
\Omega_x=S_x/F_x,
\qquad
\alpha_{x,p}=G_{xp}g_{P\setminus\{p\}}/S_x.
\]
令 \(\lambda_x\) 是按 \(\alpha_{x,p}\) 混合
\((xp,P\setminus\{p\})\) 两个独立 current 之和的律。带完整配分函数的 switching 给
\[
S_x=F_x\,\mathbb E_{\nu_x}K_x,
\qquad
\frac{d\lambda_x}{d\nu_x}=\frac{K_x}{\Omega_x},
\qquad
1\le K_x,\Omega_x\le k.
\tag{ET8}
\]
switching compatibility 正好是根与被选择 port 相连；对所有 ports 求和才产生 \(K_x\)。因此 \(\lambda_x\) 不是 \(\nu_x\)，此区别在被审稿中一直保留。

exterior 包含所有不完全位于 \(W\) 的边，特别保留 crossing edges。于是 first-entry 路径使一个共同 exterior 函数满足
\[
\widehat K_W=K_x+M_W,\qquad 1\le\widehat K_W\le k .
\]
令 \(H_W=1/\max(1,\widehat K_W)\)，则
\[
A_x:=\mathbb E_{\lambda_x}H_W
=\frac{1-e_x}{\Omega_x},
\qquad
e_x=\mathbb E_{\nu_x}\frac{M_W}{\widehat K_W}
\le\beta_x.
\tag{ET9}
\]

### 3.1 混合比较与 oscillation

若 \(\eta<1/2\)，各 pair 比
\(r_p=G_{vp}/G_{up}\in[1-\eta,1+\eta]\)。
它们的 \(\alpha_u\) 加权平均是 \(S_v/S_u\)，故
\[
\operatorname{TV}(\alpha_u,\alpha_v)
\le\frac{\eta}{1-\eta}.
\]
对每个 \(p\)，附加的 \(P\setminus\{p\}\) current 在两根比较中完全相同且独立，是共同 Markov kernel。它的源数与几何不产生新 TV 常数。因此
\[
\operatorname{TV}(\lambda_u^{\rm ext},\lambda_v^{\rm ext})
\le d:=\mathfrak m_h(s)+\frac{\eta}{1-\eta},
\]
\[
|A_v-A_u|\le(1-1/k)d.
\tag{ET10}
\]
后一式使用函数 oscillation，TV 约定是
\(\sup_{0\le F\le1}|P(F)-Q(F)|\)，没有漏掉或多加二。

### 3.2 新的相对代数

置 \(r=\Omega_u/\Omega_v\)。由 (ET9) 精确有
\[
(r-1)(1-e_v)
=\Omega_u(A_v-A_u)-e_u+e_v.
\]
因而
\[
\left|\frac{\Omega_u}{\Omega_v}-1\right|
\le
\frac{(k-1)d+e_u+e_v}{1-e_v}.
\tag{ET11}
\]
这是被审 R15。它没有先估计绝对差再除以 \(\Omega_v\ge1\)，因此确实少付一个 \(k\)。

又因
\(F_v/F_u=(S_v/S_u)(\Omega_u/\Omega_v)\)，
\[
\left|\frac{F_v}{F_u}-1\right|
\le\eta+
(1+\eta)\frac{(k-1)d+e_u+e_v}{1-e_v}.
\tag{ET12}
\]
这核准 R16 的方向、分母及因子 \(1+\eta\)。

旧的绝对 multiplicity 估计仍可直接重算：
\(A_x\ge1/k\)，所以
\[
\frac{|\Omega_u-\Omega_v|}{k}
\le(k-1)d+e_u+e_v.
\tag{ET13}
\]
被审稿没有把绝对差本身误称也享有同一个新阶数。

### 3.3 完整 exterior 和 marked partition

(ET9) 对事件成立的形式是一个缺失质量 \(e_x\) 的正子测度恒等式。归一化的 \(H_W\)-tilt 与 \(\nu_x^{\rm ext}\) 相差至多 \(e_x\) 的 TV；此处无需 \(1/(1-e_x)\)。

共同正函数 \(H\in[m,M]\) 的 normalized tilt 将 TV 至多放大 \(M/m\)。可在两均值中选择较大者作分母，对任意事件控制单侧差，再取 supremum。这里 \(M/m=k\)。

当 \(M_W=0\)，删除内部边并 wiring \(W\) 所得共同 exterior partition，与真实的 \(P\cup\{\star\}\) marked partition 一致。每个根的替换只费 \(\beta_x\)。所以
\[
\operatorname{TV}(\hbox{完整 joint exterior record})
\le 2(\beta_u+\beta_v)+kd.
\tag{ET14}
\]
保留的是 total-current 的全部整数 exterior counts 与 marked partition；没有推出局部 single-current 与 exterior 的独立性。

结合 (ET7)、(ET11)–(ET14)，在
\(C_\kappa k^2\varepsilon\le1/2\)、
\(\varepsilon=s^2(N-s)^{-\kappa}\) 时，得到恰与 R19 一致的
\[
\left|\frac{F_v}{F_u}-1\right|
+\frac{|\Omega_u-\Omega_v|}{k}
+\operatorname{TV}(\hbox{同一 joint record})
\le C_\kappa(kd+k^2\varepsilon).
\tag{ET15}
\]

## 4. 增长源数的统一阈值

固定 \(0<a<1/36\)，可选择一次且以后不变的
\[
0<\kappa<1/3,\qquad0<\nu<1/6,\qquad
a<\nu b,\qquad b<\kappa/2 .
\]
令 \(h=\lfloor N^a\rfloor\)、\(s=\lfloor N^b\rfloor\)。严格指数间隙使
\(2h\le s\le N/2\)、\(h\le s^\nu\) 最终同时成立。

GO15 的前一步为
\[
\mathfrak m_h(s)
\le C_\gamma\left[
\frac{h}{m}+\frac1{\log(H/m)}+\frac{H^4}{s}
\right].
\]
取 \(\nu<d_0\)、\(\gamma>3/2\)、
\(\gamma d_0<e_0<1/4\)，
\(m\asymp s^{d_0},H\asymp s^{e_0}\)。
这些参数存在恰因 \(\nu<1/6\)，且与 \(k\) 无关。本次核对了这一代入与 rounding，不对其更早的 regular-annuli 与 quadratic theorem 证明重复作无范围批准。

于是存在 \(\delta_*=\kappa-2b>0\)，使
\[
d\le C_a/\log N,\qquad
\varepsilon\le C_aN^{-\delta_*}.
\tag{ET16}
\]
因此对每一个有限奇数 \(k\)，(ET15) 的唯一新增小量条件是显示的
\(C_a k^2N^{-\delta_*}\le1/2\)。
对 \(k_N=o(\log N)\)，整个 (ET15) 趋零。绝对 multiplicity 差除以 \(k\) 后才包含在这个结论中。

实倾斜重求和将用
\(k\le2\lceil\log N\rceil+1=O(\log N)\)。
在这个较大范围内，单个 spin ratio 的上界不必趋零；所需的是 (ET15) **仍合法且常数一致**。
因为 \((\log N)^2N^{-\delta_*}\to0\)，这一点成立。之后由 Taylor 权重完成求和，不能把这个步骤误写成所有这些阶数逐个一致趋零。

这次追踪没有延伸 GO35 的 annular 二阶比较中全部源数常数，因此没有批准增长 \(k\) 的局部 single-current IIC 结论。

## 5. 稀有 first moment 的正确归一化

先取非零有限支撑 \(f\ge0\)，全部支撑在 \(\Lambda_N^c\)，并设
\[
Y=\sum_xf_x\sigma_x,\qquad
v_f=\mathbb EY^2\le1,\qquad
c_u=\mathbb E[\sigma_uY].
\]
任一非零 \(f_p>0\) 与连接的铁磁格点模型中的 \(G_{up}>0\) 保证 \(c_u>0\)。这个正值无需关于 \(N\) 的统一下界。

令
\(H_u(t)=\mathbb E[\sigma_u\sinh(tY)]\)。
GKS 使全部 odd Taylor 系数非负，所以
\[
H_u(t)\ge t c_u>0\qquad(t>0).
\tag{ET17}
\]

带标记 \(\sigma_u\) 的普通 Wick 上界中，它必须与 \(2m+1\) 个 \(Y\) 标签之一配对，余下标签两两配对。对正系数求和给
\[
0\le\mathbb E[\sigma_uY^{2m+1}]
\le (2m+1)!!\,c_u v_f^m
\le(2m+1)!!\,c_u .
\tag{ET18}
\]
组合数是
\((2m+1)(2m-1)!!=(2m+1)!!\)，没有额外一个阶数因子。重复远端标签并不损害普通 Wick 上界。本式是相对于同一个 first moment 的界，保证之后没有“绝对误差除以稀有小磁化”的漏洞。

对某个有序远端标签列表，按 \(\sigma_x^2=1\) 模二约去重复标签。原长度 \(2m+1\) 为奇数，故留下的源数始终是一个正奇数
\(1\le k\le2m+1\)；全部 surviving ports 仍在远端，且不含根。
对这个具体源集合应用 (ET15) 的第一项，然后以非负的系数乘积求和，得到
\[
\begin{aligned}
\left|
\mathbb E[\sigma_vY^{2m+1}]
-\mathbb E[\sigma_uY^{2m+1}]
\right|
\le C_\kappa\big[
(2m+1)d+(2m+1)^2\varepsilon
\big]\mathbb E[\sigma_uY^{2m+1}]
\end{aligned}
\tag{ET19}
\]
其中要求
\(C_\kappa(2m+1)^2\varepsilon\le1/2\)。
这核准 R24，包括碰撞列表和所有阶数常数。没有用固定 \(k\) 的最终 \(C_k\) 定理代替这次重新追踪。

## 6. 完整实倾斜的重求和

取 \(J=\lceil\log N\rceil\)、\(0<t\le Z<\infty\)，置
\(\lambda=t^2/2\)。由 (ET16)，所有 \(m\le J\) 最终同时满足 (ET19) 的条件。

由于
\[
\frac{(2m+1)!!}{(2m+1)!}=\frac1{2^m m!},
\]
低阶误差除以 \(t c_u\) 后，被以下完整非负级数控制：
\[
C e^\lambda\left[
(1+2\lambda)d+
(1+8\lambda+4\lambda^2)\varepsilon
\right].
\tag{ET20}
\]
本次逐项核算了两个系数：
\[
\sum_{m\ge0}(2m+1)\frac{\lambda^m}{m!}
=e^\lambda(1+2\lambda),
\]
\[
\sum_{m\ge0}(2m+1)^2\frac{\lambda^m}{m!}
=e^\lambda(1+8\lambda+4\lambda^2).
\]
因此 R25 无误。

由 (ET1) 对非负 \(f\) 求和，
\(c_v/c_u\le1+\eta\)。
对高阶部分分别用两根的 (ET18)，差的绝对值除以 \(t c_u\) 后至多
\[
(2+\eta)\sum_{m>J}\frac{\lambda^m}{m!}
\le
(2+\eta)e^\lambda
\frac{\lambda^{J+1}}{(J+1)!}.
\tag{ET21}
\]
末式可用
\((J+1+\ell)!\ge(J+1)!\ell!\) 直接证明。
对 \(\lambda\le Z^2/2\) 一致，\(J=\lceil\log N\rceil\) 使该尾远小于 \(1/\log N\)。常数可依赖固定 \(Z\)，无需 \(t\) 离零。

再用 (ET17) 的真实分母 \(H_u(t)\ge t c_u\)，得到
\[
\left|\frac{H_v(t)}{H_u(t)}-1\right|
\le C_{a,Z}/\log N.
\tag{ET22}
\]
零场翻转使 \(\mathbb E[\sigma_u e^{tY}]=H_u(t)\)、
\(M_f(t)=\mathbb Ee^{tY}\) 为偶函数，且
\[
\frac{m_v(t;f)}{m_u(t;f)}
=\frac{H_v(t)/M_f(t)}{H_u(t)/M_f(t)}
=\frac{H_v(t)}{H_u(t)} .
\tag{ET23}
\]
完整 tilted normalizer 准确抵消；没有截去它的高阶源项，也没有改换 current source ensemble。\(H_u\) 为奇函数，负 \(t\) 的比值与正 \(t\) 相同。

§§5–6 没有使用 Gaussian 场假设、DSS Loewner 上界、Lee–Yang 乘积或被撤回的 actual-spectator 余项。普通 Wick、正源和 (ET19) 已足够。

## 7. 粗糙 \(\ell^1\) 源及退化情形

### 7.1 没有统一 \(\ell^1\) 大小前提

令 \(f\ge0\)、\(f\in\ell^1\)、\(f\ne0\)，满足被审 R20。
取保持远端支撑的有限非负截断 \(f^{(L)}\uparrow f\)。
因为 \(G_{xy}\ge0\)，
\[
\mathbb E[(Y^{(L)})^2]\le\mathbb EY^2\le1.
\]
每个截断均可使用相同常数、相同 \(N\) 阈值的 (ET22)。

固定 \(N,f\) 时，
\[
\sup_\sigma|Y^{(L)}-Y|
\le\|f^{(L)}-f\|_1\longrightarrow0.
\]
因此对固定紧 \(t\) 区间，所有指数矩与 \(c_u^{(L)}\) 收敛。
非零截断最终满足 \(c_u^{(L)}>0\)，且极限 \(c_u>0\)。
即使只逐个固定 \(t\ne0\) 传递，也已保留“对所有 \(t\)”的相同一致上界；不需要未经证明的 supremum 与极限交换。

还可直接包含 \(t=0\)：将
\[
\frac{H_u(t)}t
=
\mathbb E\left[
\sigma_uY\,
\frac{\sinh(tY)}{tY}
\right]
\]
在 \(t=0\) 连续定义，\(\sinh z/z\) 在零点取一。
固定该 \(f\) 后 \(|Y^{(L)}|\le\|f\|_1\)，上述表达式在 \(|t|\le Z\) 上一致收敛，且对正 \(t\) 至少为 \(c_u^{(L)}\)。
因此 normalized 比值也可在这个区间内一致传递。此处使用的确定性界只用于固定 \(f\) 的极限步骤；定理常数没有依赖 \(\|f\|_1\)，源随 \(N\) 改变时也无需它一致有界。

### 7.2 \(t=0\)、\(f=0\)、单 port 与相同根

- **\(t=0\)。** 实际零场磁化均为零，原比值是 \(0/0\)。被审稿明确采用线性响应延拓：
  \[
  \left.\frac{m_v(t;f)}{m_u(t;f)}\right|_{t=0}
  :=\frac{c_v}{c_u}.
  \]
  因 \(c_u>0\)，这是两侧 \(t\to0\) 的实际极限，且由 (ET1) 直接满足所需上界。
- **\(f=0\)。** 已被 R20 的“非零源”排除；这时线性响应也为零，不能继续定义同一个比值。本次批准不包含人为赋值的 \(f=0\) 比值。对任意小但非零源，证明仍一致有效。
- **\(k=1\)。** \(K_x=\Omega_x=\widehat K_W=1\)，\(e_x=\beta_x=0\)，所有新的 ratio 公式退回 pair ratio。尤其 \(Y=c\sigma_p\) 时
  \(H_u(t)=G_{up}\sinh(tc)\)，倾斜比准确等于 \(G_{vp}/G_{up}\)，提供完整解析校准。
- **\(u=v\)。** 比值恒为一，误差为零。有限源证明中为便利而假定不同根，不影响定理 supremum 包含此退化情形。

所以 (R21) 所声明的全部非零 \(t\) 范围与其明确的 \(t=0\) 延拓均通过。源必须非零、非负且远端；本稿没有给任意 signed source 的替代证明。

## 8. 最终批准及保留边界

本次批准的可复用链为
\[
\text{明确 pair／bridge 输入}
\ \Longrightarrow\
\text{全源正混合及 }C(kd+k^2\varepsilon)\text{ 预算}
\ \Longrightarrow\
\text{粗糙非负远端 }\ell^1\text{ 源的完整实倾斜比}.
\]
它在 \(0<a<1/36\)、固定有限 \(Z\)、\(\mathbb EY^2\le1\) 的范围内给实际离散倾斜磁化比的 \(C_{a,Z}/\log N\) 上界。常数对允许的源位置、形状、直径、大小及粗糙程度一致。

需要保留的边界为：

1. 历史的 (ET1)–(ET3) 自身全长证明不因本次复核而获得新的无范围批准；本次确实追踪了它们进入新推论时的量词和全部源数常数。
2. 增长源数结论涉及 spin ratio、归一化 multiplicity 和 joint exterior record；没有移植为增长源数的局部 IIC 或内外独立性。
3. 该逆对数上界没有可积尺度 primitive，也没有非 Gaussian 严格幅度、固定纯幂规范或特殊共形生成元。
4. 非零源和 \(t=0\) 的线性响应约定必须随定理一起使用，不能丢掉。

无需对被审稿 §§4–5 提出数学修订。主稿保持只读；本独审没有编辑同行单元，也没有以数值检查或文件 hash 代替上述推导。
