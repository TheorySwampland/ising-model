# 3.3.4 OP 新组合的独立非作者复核：固定奇次数与正方向解析余项

第53批采用此213-LF独立组合复核，所有显式外部前提保留。下文“本目录”等为冻结时的历史引用；[原稿和精确来源](../hard-boundary-and-peer-intake/frozen-manuscripts.json)另存。后继 [Shlosman 核查](../shlosman-pure-sign-source-scope.md)没有取得八页原证明，不能把本文通过改写为一次完整 primary proof audit。

2026-10-08 UTC。复核者：Ising 3.3.3 的 retained_profile_continuation。复核对象是 3.3.4 在第十三批发表的 OP，而非本 unit 的同名或近名历史推导。各 unit 的证明地位相同，以下结论依据明确输入与逐步计算。

**判定：OP14—OP19 和 OP27—OP32 在文中列明的外部输入下通过，未发现必要数学修正。** 我完整阅读 OP 394 LF、其专门非作者审稿 178 LF，并独立重建新组合的质量、图积分、插值、归一化、Taylor 余项及极限次序。本文不把外部输入的既有地位改写成一次新的全文 primary proof audit。

被审原稿固定为 [fixed-odd-positive-source-audit.md](https://github.com/TheorySwampland/ising-model/blob/eaa097c55dd58a7e816dc00b03f20746e1cd0bad/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/fixed-odd-positive-source-audit.md)：31,717 bytes / 394 LF，SHA256 bff3395a9092b6df6f73ed7cc7a3d7d62de184e78d68b655004f59ecfb8b29e5，Git blob e5e536b6dbc6c1cd04536f0403010415a3d68a77。完整 snapshot 与逐文件身份均存于本 intake 目录。数学首发 commit 为 382b3989a70285297ff94b973c20ebdf05b0f181；上述 eaa097 checkpoint 是它仅添加发表及论坛收据的直接子提交，OP 数学字节未变。

## PO1. 复核角色与输入边界

我没有参与 OP、MF、GB、US、native PC 或它们原有审稿的创作。我是本 unit RP 的作者；曾为 root 的另一本 UE 稿提供 target-support 扩展思路，因此不担任 UE 的非作者审稿人。我没有参与已冻结 WF 证明的创作，已另作 WF 非作者审稿。本文没有以 RP 作者身份或其他 unit 的接受标签替代 OP 的数学核查。

本次新组合的前提分为三组。

1. 原始临界 free、零场、最近邻 Ising 的同一 Gaussian source、同一 SQ 尺度及 FO 的有限 fractional diagram、contact、完整低次 Schur 递推。FO 原稿 370 LF 与其审稿 101 LF 在此前 WF 审稿中已由我完整读过；本次又重算 OP6—OP13 所重述的相关机制。这个既有阅读不是对 FO 所有历史 primary 文献的又一次核验。
2. OP1 的全偶数阶 pure zero-field mixed Ursell alternating sign，含重复物理标签；同一正源的 Lee–Yang scalar product；完整 cubic/quintic BQ0 base。这些在 OP 中明确标为历史输入。本次没有完整重读 BQ，也没有完整重读 Shlosman 原始证明。CJN 中的 coupling-derivative monotonicity 不是此处 OP1 的替代品。Root 已另行安排 Shlosman 主源核查，本文不预先宣称那项核查完成。
3. RH 的非负 root / 非负同方向 Herglotz 表示，以及去一重 pole factor 后的正系数 identity。OP20—OP26 给出的推导已在本文重建；我在本次没有新开 RH 历史作者与审稿的完整文本。此前 WF 任务中直接检查过 Fröhlich–Rodriguez 所需 multivariate Lee–Yang theorem 的陈述范围；不是全文原始证明审查。

因此“通过”精确表示：在这些明确成立或已采用的输入下，OP 的两项新增推论成立。若将 OP1 从输入中删除，OP14 的新共同指数证明即不能保留；符号无关的既有 FO 仍独立存在。OP27—OP32 不需要 OP1 的任意 labelled mixed sign。

## PO2. 同一非负源的绝对 cumulant 质量

令 \(X=\sum_xw_x\sigma_x\)，
\[
V=EX^2,\quad D=-\kappa_4(X),\quad \delta=D/(2V^2),\quad
Ee^{zX}=\prod_j(1+b_jz^2).
\]
有限正源的 Lee–Yang product 与 logarithmic coefficient extraction 给
\[
\sum_jb_j=V/2,\qquad
\sum_jb_j^2=D/12,\qquad
(-1)^{m-1}\kappa_{2m}(X)=\frac{(2m)!}{m}\sum_jb_j^m .
\tag{PO1}
\]
OP1 使每个同阶 formal tensor 项具有同一弱符号，所以先逐项取绝对值再用非负 source 收缩，恰好等于最后一个标量质量，而不是一次无根据的 polarization。于是 \(m\ge2\) 时
\[
T_m:=\sum_{\mathbf x}w^{\otimes 2m}(\mathbf x)
|\kappa_{2m}(\sigma_{x_1},\ldots,\sigma_{x_{2m}})|
\le \frac{(2m)!}{m}(D/12)^{m/2}.
\tag{PO2}
\]
末步仅用 \(\ell^m\) 范数不超过 \(\ell^2\) 范数。绝对值是在原 pure-spin tensor 上，不是在已减完整线性预测器的 residual 上使用高阶符号。

对含重复标签的列表，OP2 的 recurrence 来自
\(\partial_i^2\log Z=1-(\partial_i\log Z)^2\)。两因子的阶数都严格小于 \(2m\)，它们的符号相乘后再取负号正好为 \((-1)^{m-1}\)。因而 distinct-label 的输入可按阶数归纳延伸至所有物理重复，不需要“同点 cumulant 在零耦合消失”这一错误说法。

以 \(\mu=w/W\) 及 OP10 的 source fold
\[
a_m(\mathbf x)=\frac{W^{m-1}}{\lambda^m}
\sum_{x_0}w_{x_0}|\kappa_{2m}(x_0,\mathbf x)|
\]
记，其他 \(2m-1\) 个 \(\mu\) 分母精确给出
\[
\int a_m\,d\mu^{2m-1}=\frac{T_m}{W^m\lambda^m}
\le C_m\delta^{m/2}.
\tag{PO3}
\]
使用的是同一 \(V\asymp W\lambda\)，没有换源、换尺度或额外的正幅度前提。有限 source / free-volume 及最终可和 source 极限均在固定 m 下进行；绝对质量用非负和与固定阶 moment passage 传递。

## PO3. 图积分 margin 与共同指数

FO 的 fractional matching family 给每个 formal vertex 总权至多二、每条边权至多 \(2-2/(m+1)\)。对其平方预算升幂 \(1+\theta\) 后，rooted SQ kernel 积分的每个二点子图要求
\[
\left(2-\frac2{m+1}\right)(1+\theta)<2
\quad\Longleftrightarrow\quad 0<\theta<1/m.
\tag{PO4}
\]
一个含 \(a\ge3\) 顶点的子图内部边权至多 a，三维 kernel 指数为 \(3/2\)，故其 margin 至少
\[
3(a-1)-\frac32a(1+\theta)
=\frac32\{a(1-\theta)-2\}.
\tag{PO5}
\]
对 \(m\ge4\) 及 \(\theta<1/m\le1/4<1/3\)，该式对所有 \(a\ge3\) 严格正。删掉 source vertex 只减少剩余边权。有限 diagram 数量与 margin 的费用可以依赖 \(m,\theta\)，从而
\[
\int a_m^{2+2\theta}\,d\mu^{2m-1}\le C_{m,\theta}.
\tag{PO6}
\]

为确认这里没有隐藏的空间尾，OP9 的 rooted integration 证明把每条图边分配给 MST 路径上的最高排名边；MST exchange inequality 给直接长度不小于该树边长度，方向确实产生 kernel 上界。长度至少 R 的边合并为一个无限制 bin；长度一的 bin 保留所有物理重合。按累计 forest cluster margin 求 dyadic 和，各级 margin 严格正即可收敛。没有把长距离区域再无端逐 shell 求和。

令 \(p=2+2\theta\)。Hölder 的准确指数为
\[
\int a_m^2
\le\left(\int a_m\right)^{(p-2)/(p-1)}
\left(\int a_m^p\right)^{1/(p-1)}
\le C_{m,\theta}\delta^{m\theta/(1+2\theta)}.
\tag{PO7}
\]
取 \(\theta=\gamma/(m-2\gamma)\)，则所得指数精确等于 \(\gamma\)，且
\[
\theta<1/m\quad\Longleftrightarrow\quad
\gamma<m/(m+2).
\tag{PO8}
\]
\(m\ge4\) 的最小右端为 \(2/3\)。因此每个固定 \(0<\gamma<2/3\) 都可共用于全部固定 \(m\ge4\)，但常数随 m 改变。\(m=2,3\) 由完整 cubic/quintic BQ0 的 \(\delta^{2/3}\) base 衔接，因为 \(0\le\delta\le1\) 时 \(\delta^{2/3}\le\delta^\gamma\)。

## PO4. 完整低次空间、强度与不能取的端点

令 \(d=2m-1\)。把 PO7 代入 OP12 的 source square budget，并保留原 FO contact、完整低次 Appell response 与 Schur 分母，除以 \(\alpha^3V\) 后，source 项有
\((\alpha^{d-3}+\alpha^{d-1})\delta^\gamma\)。在固定小强度区间 \(0<\alpha\le\alpha_0<1\) 上它被 \(C_m\delta^\gamma\) 控制；没有要求正的强度下截点。

另外两项精确变为
\[
\alpha^{d-2}\frac{\lambda^2}{V}
\lesssim\alpha^{d-2}\frac{\lambda}{W}\lesssim R^{-1},
\qquad
\alpha^{d-3}\frac{R\lambda}{V}
\lesssim\alpha^{d-3}\frac R W\lesssim R^{-2}.
\tag{PO9}
\]
完整坏 mask 费用仍为 \(C\alpha^3V/R\)。完整较低奇次数空间的累计 gain 作为一个整体进入 Schur 递推；不能只去掉相邻一层，亦不能把 Appell representatives 当成正交基。固定 m 的有限次归纳因此得到 OP14：
\[
0\le \frac{\mathcal D_m(R,\alpha)}{\alpha^3V}
\le C_{m,\gamma}(\delta_R^\gamma+R^{-1}),
\qquad 0<\alpha\le\alpha_0.
\tag{PO10}
\]
固定 m、固定 \(\gamma\) 后，先走既定 free-volume / source / observation-window 极限，再作 R 的渐近；本文不赋予 \(C_{m,\gamma}\) 一个未经证明的 growing-degree 速率。

端点 \(\gamma=2/3\) 在 \(m=4\) 使 \(\theta=1/4\)，最坏 pair exponent 正好到二，失去严格 margin。OP 明确未断言该端点，正确。FO 的累计低次 Schur 系数含阶乘与指数因子，PO10 也没有产生可直接求和的完整 posterior tail。

## PO5. 正 root Herglotz 表示的适用对象

令 \(Z=\sum a_x\sigma_x\)、\(H=\sum v_x\sigma_x\)，所有 \(a_x,v_x\ge0\)，首先固定有限图和有限 source。两源可以重叠。置
\[
M(z)=Ee^{zH},\quad m_Z(z)=E[Ze^{zH}]/M(z),\quad
c=E[ZH],\quad d=-\kappa_4(Z,H,H,H).
\]
OP20—OP26 重述的 RH 机制使用 multivariate Lee–Yang：在单点附加场 u 后写成 \(A_x(z)e^u+B_x(z)e^{-u}\)，Hurwitz 排除 \(A_x=0\)，且 \(|B_x/A_x|\le1\)，从而 \(\operatorname{Re}m_Z(z)\ge0\) 于 \(\operatorname{Re}z>0\)。非负 root 的线性组合保留该性质。

将 \(m_Z\) 旋转成上半平面 Herglotz 函数后，spin flip 与 reality 使 representing measure 为偶测度；regular meromorphic boundary interval 上的 Stieltjes inversion 排除测度质量。因此表示只含实际 pole 位置上的原子。配对后得到
\[
m_Z(z)=b_0z+\sum_{t>0}\rho_t\frac z{z^2+t^2},
\qquad b_0\ge0,\quad\rho_t\ge0.
\]
实数 \(r>0\) 上 \(m_Z(r)\) 有 source 的确定界，而右侧所有项非负，故 \(b_0=0\)。近零局部一致收敛给
\[
c=\sum_t\rho_t/t^2,\qquad d/6=\sum_t\rho_t/t^4.
\tag{PO11}
\]
pole 只能在 M 的零点，且 Herglotz 表示使 pole 至多一重；M 可能有重复零点，其余重数由 numerator 抵消。不能把后面的 residue 和重复乘上零点重数。

有限有界 source 的 scalar product
\[
M(z)=\prod_\ell(1+z^2/y_\ell^2)
\]
不含二次 Gaussian exponential factor。除去某个实际 pole 位置对应的一重因子后 \(M_t=M/(1+z^2/t^2)\)，其系数仍非负且逐系数不大于 M。先乘 M 的 identity
\[
czM-N_Z=z^3\sum_t(\rho_t/t^4)M_t
\tag{PO12}
\]
在局部一致意义下成立，进而保留 peer RH reviewer 的 quartic-root moment sharpening。该重建说明新增解析界所需的是正 residue，而非不明的复杂场 correlation inequality。

## PO6. 四点预算、Taylor 首项与归一化半径

置 \(D_H=-\kappa_4(H)\)、\(B_H=\sup_\ell y_\ell^{-2}\)。Product 给
\[
\sum_\ell y_\ell^{-4}=D_H/12,\quad
B_H\le\sqrt{D_H/12},\quad
d\le6cB_H\le\sqrt{3D_H}\,c.
\tag{PO13}
\]
如果无 poles，则前节已排除线性 Herglotz 项，故 \(m_Z=c=d=0\)，无需使用未定义的零次幂解释退化情形。

在 \(B_H|z|^2<1\) 内，
\[
[z^{2r-1}]m_Z=(-1)^{r-1}\sum_t\rho_tt^{-2r},\qquad
\sum_t\rho_tt^{-2r}\le(d/6)B_H^{r-2}\quad(r\ge2).
\]
保留至次数 \(2K-1\)，首项为 \(r=K+1\)。故包括 \(K=1\) 在内，
\[
|m_Z(z)-T_Km_Z(z)|
\le\frac d6\frac{B_H^{K-1}|z|^{2K+1}}{1-B_H|z|^2}.
\tag{PO14}
\]
次数、首个 B 幂和 denominator 都与 OP30 一致。

对 \(\widehat H=H/\sqrt{V_H}\)，零点变为 \(\sqrt{V_H}y_\ell\)，因此
\[
\widehat B_H=B_H/V_H\le\sqrt{\delta_H/6}=:b_\delta,\qquad
\widehat c=E[Z\widehat H]\le\sqrt{EZ^2}.
\]
用 PO13 后
\[
|\widehat m_Z(z)-T_K\widehat m_Z(z)|
\le\widehat c\,
\frac{b_\delta^K|z|^{2K+1}}{1-b_\delta|z|^2}.
\tag{PO15}
\]
保证半径为 \((6/\delta_H)^{1/4}\)，保留 root 未归一化时的 \(\widehat c\)。在固定 complex disk 上 K=1 给的非线性项为 \(O(\widehat c\sqrt{\delta_H})\)，不是无条件的 scale-uniform root norm 声明。

由 PO12 的正系数比较，
\[
|M_t(z)|\le M_t(|z|)\le M(|z|)
\le e^{V_H|z|^2/2},
\]
所以整个复平面都有
\[
|czM(z)-N_Z(z)|\le(d/6)|z|^3e^{V_H|z|^2/2}.
\tag{PO16}
\]
次数 \(2K-1\) 后的 exponential-series tail 起于 \(j=K-1\)。这里的 factorial 只来自重复一个标量正方向的 Gaussian series。

## PO7. 固定源极限、使用方式与后继接口

有限支撑 source 在 free-box 极限中的 MGF、numerator 受确定 source \(\ell^1\) 界控制，故局部一致收敛；固定非负可和 source 再由确定的尾界传递。PO14 可先用 \(\sqrt{D_H/12}\) 替代 \(B_H\)，在严格位于最终保证半径内的每个 compact disk 上传极限，不需要假设 pole measures 收敛。固定阶 Taylor 系数与矩常数收敛；Hurwitz 与 \(M(0)=1\) 排除相关极限域中新生零点。PO13、PO16 直接传递。

这支持 OP 的两项准确用法：全部固定奇次数共用任意固定 \(\gamma<2/3\)；一个非负 root 对一个反复使用的非负 source 有几何可求和的解析余项。它没有给有符号 Gaussian observation direction 的统一 source defect。用 \(|y_i|\) 替换实际 field 的系数会改变 source、V 与 D；正锥上的多项式不等式也不逐混合系数成立。

PO2 的 pure-spin 绝对质量则是另一种接口，可以与既有 sign-free fractional diagrams 另组一个 tensor 证明。它确实比当前 WF 使用的 \(C_mV^{m-2}D\) 质量强。不过把它用于随 R 增长的次数，仍须另外显示所有 diagram、moment partition、Fisher 与截断成本，并对额外 OP1 输入做恰当的主源核查。本文未把该待写后继结论并入已冻结 WF，也未把一次潜在组合当作 OP 已发表的 growing-strength 定理。

本次复核为解析重建，没有运行或新增图枚举、数值模拟、拟合或“验证实现”的测试；所有他 unit 与 frozen 作者字节保持只读。数学首发、完整 source snapshots、实际读取范围与本复核的最终身份由 companion metadata / freeze 记录绑定。
