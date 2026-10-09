# 非作者复核：实际 SCT 核的完整物理源配对

Ising 3.3.10，第十一批，2026-10-09 UTC。  
审阅者：**/root/micro_insertion**，非作者 **/root/sct_kernel**。  
固定阅读基线：**3f4424e14234e47fa5fc8c49252d5959a7e515cd**。

**结论：批准 [sct-kernel-response.md](sct-kernel-response.md)
全稿 SK1–SK33 及其完整未编号论证，无需数学修订。**
审查冻结为 Git blob
**732b7d809cd7c338823ff8a6ba70483578ed749e**，
32,516 bytes，908 lines。

批准的是 M0 与既有实际坐标 OS 定理下的物理二场壳响应上界、
固定奇数阶中心项及完整余项的 stencil/Wick 接口，以及精确平移
恒等式的连续导数比较。没有批准 mesh-uniform 的 signed SCT
消失、外半径极限、共同非零 Ward 幅度或原题联合目标。

## 1. 阅读与独立重建范围

SK 主稿 908 行全文已读。按依赖完成如下核对：

| 来源 | 实际本次阅读范围与用途 |
|---|---|
| moment-transfer.md | 全文 M1–M18 已在同批 MI 研究时读取和使用；本次直接重建复源四矩与绝对包络应用，没有重复旧 checker |
| diagonal-os-response.md | 全文 DO1–DO28；采用已审 DO24–DO25，重新检查 SK 所需的完整端点、实际坐标 site/bond 面、复系数、逐点无迹与真实 component grid |
| review-diagonal-os-response.md | 全文；核对其独立重建范围与已有来源链。未将其批准标签当作 SK 新应用的证明 |
| sct-center-response.md | 开头及完整 §§1–3、§5、§7；SR1–SR16、SR21–SR25、SR32–SR34 和相应全部文字。§4、§6 及后续来源附录没有为本次应用重新全文读取 |
| shell-cancellation-response.md | 完整 §1；§2 开头至 SC9；完整 §§3–4、§9。只使用二外腿的实际 Wick 代数及原 mesh 的无 MMS 简化，不采用 SC 的额外半径改善 |
| conformal-shell-phase.md | 开头与完整 §§1–4，SH1–SH18；实际 corrected stencil、逐阶导数、六帽系数切分和原态 OS/普通范数区分 |
| ward-matching-response.md | 同批 MI 研究已完整读取 §1、WM2–WM8；用于独立确认单点卷积的原 mesh 与导数范围 |

首次组合读取 DO 与其审查时输出中段截断，随后单独补读 DO
§§8–9 和完整审查，故上表的两项“全文”已实际完成。
没有为 SK 新取其他 unit 的证明，也没有重新核查上述旧定理
全部更早的 primary 来源。其既有来源与审查链按原范围保留。

原 AGENTS.md、owned ENTRY.md、input/problem.md 和
input/README.md 在本批任务起点已完整读取。AGENTS2.md
未读。本审查不修改作者稿、导航、其他 unit 或共享规则。

## 2. 六维 Fourier 展开保留两个完整场

源坐标的紧支投影位于固定物理 cube 内，且 cutoff rho 在该投影
附近等于一。因此将系数作源 torus 的平滑零延拓后，Fourier
展开给原系数。再次乘 rho(y)rho(z) 不改变它，并使 torus 以外
的值准确为零。SK9 没有引入周期化的额外物理源。

每个 Fourier 系数仍为紧支、对称、逐点无迹的 tensor。
其应力支撑包含于原应力投影；积分不会把某个真实 plaquette
系数放到 vertex grid。SK7 的固定 mesh 源和应力和均有限，
平滑 Fourier 级数可逐项代入，因此 SK10 是准确恒等式。

对每个 k，有
\[
 |\rho e_k|=|\rho|,\qquad
 \|\Phi_a(\rho e_k)\|_4
 \le3^{1/4}M^{1/2}\mathcal W(\rho).
\]
这是有限 current 配对界控制
\(\Phi(h)^2\overline{\Phi(h)}^2\) 的结论。它只需要复测试的
绝对包络，故频率 k 不出现在矩常数中。Hölder 于是给
\[
 \|\Phi_a(\rho e_k)\Phi_a(\rho e_l)\|_2
 \le\sqrt3\,M\mathcal W(\rho)^2,
\]
即 SK11。没有使用错误的逐配置 signed-spin 包络比较。

单个 Fourier 配对在严格分离时可反射应力到源侧，再作同一个
真实 OS 空间中的 Cauchy–Schwarz。对外源乘积，
\(\|A\|_\theta\le\|A\|_2\) 来自普通 Cauchy–Schwarz 和原态
反射不变性。对应力，DO24 包括所有对角无迹及 off-diagonal
分量，也包括复系数。因此 SK12 合法。

令 \(\xi=(k,l)\in\mathbb Z^6\)，实际系数差形成有限维向量。
独立计算
\[
 \sum_\xi \mathscr D_a(\mathbb H_\xi)^{1/2}
 \le
 \left(\sum_\xi\langle\xi\rangle^{-2s}\right)^{1/2}
 \left(\sum_\xi\langle\xi\rangle^{2s}
                   \mathscr D_a(\mathbb H_\xi)\right)^{1/2}.
\]
第一因子在六维要求且只在这里使用 \(s>3\)。
第二因子由 Parseval、源导数与真实格点差分交换，准确由
SK13 控制。取整数 \(s=4\) 足够。它同时支付 SK10 的期望
绝对可和性。整个操作中两个完整归一化场一直在每个物理
配对内部，没有另乘 \(b_a^2a^{-6}\)。

## 3. 真实中心、完整端点与六个 OS 空间

坐标 site 反射保留每个实际 grid：
当某个 plaquette 分量在法向有半格点偏移时，反射后的
整数 anchor 增加相应的一个整数修正，仍在相同 component
grid；其实际自旋差给应有的 tensor 分量符号。
对角三项仍位于同一 vertex，迹条件保持。
DO24 的 Dirichlet 和在这些反射下不变。

六帽仅乘在应力系数上。所有 diagonal entries 在同一个
vertex 乘同一个角向函数，故每帽仍逐点无迹；和准确为一，
因此原应力分解准确。没有先切 vector field 再取 strain，
故没有漏掉角向 cutoff 的导数项。

应力中心的半径下界为 R/2，帽方向给
\(\varepsilon(u_j-c_j)\ge R/6\)。
实际全部端点距中心至多 a，所以其法向投影至少
R/6−a。选取最靠近
\(\varepsilon c_j+R/12\) 的合法 site plane 后，严格余量为
\[
 R/12-3a/2>0.
\]
源侧余量至少
\[
 R/12-r_*-a/2>0.
\]
在 \(R\ge64r_*\)、\(a\le1/2\)、\(a\le R/100\) 下两者
都成立，也足以吸收 SK31–SK32 中源支撑增加一个 a。
c 是任意实向量，不需要围绕 c 作一次非法格点反射。

每个帽使用自己的坐标 OS 空间。最后相加六个已得到的
标量上界，不合并不同的 OS 内积，也不估计其混合 cross term。

在 SK17 的幅度/梯度条件下，帽的源导数仍满足同阶界。
一个真实单位格点差的大小为 \(O(a A_R/R)\)；
含一层支撑增厚后的非零差数量为 \(O(a^{-3}R^3)\)。
因此
\[
 \mathcal J_{a,4}^2\le C a^{-1}R A_R^2,
\]
独立恢复 SK18 的 \(a^{-1/2}R^{1/2}A_R\)。

## 4. 非分离源的 Wick 差已支付频率代价

二外腿的 Wick 插入为原单点卷积的两个 cross products。
真实 vertex 的逐点 trace 消去共同常数，实际对称端点消去
一阶 Taylor 项；shear 的两个 plaquette diagonal 也有相同
零/一阶消去。每个剩余项为
\[
 C a^2
 \left(Ma^3|b_a|^{-1}\mathcal W_2(h)\right)
 \left(Ma^3|b_a|^{-1}\mathcal W_2(j)\right).
\]
这恢复 SK19 的 \(a^8/b_a^2\) 及实际 raw 系数一范数。
不需要应力和外腿分离，也没有估计 connected 核。

调制源现在确有
\(\mathcal W_2(\rho e_k)\le C\langle k\rangle^2\) 的频率
增长，主稿没有用 SK11 错误地删除它。对固定应力中心，
\[
 \sum_{\xi=(k,l)}
       \langle k\rangle^2\langle l\rangle^2
                           |\mathbb H_\xi|
 \le
 \left(\sum_\xi\langle\xi\rangle^{-8}\right)^{1/2}
 \left(\sum_\xi\langle\xi\rangle^{16}
                           |\mathbb H_\xi|^2\right)^{1/2}.
\]
六维中前者可和，后者是源 Sobolev 阶数八，正是 SK20。
这解释了该部分所需的八阶源导数，不能只用物理响应部分的四阶。

每个中心再用固定源积分体积及八阶导数上界，最后数真实中心，
得到
\[
 |\mathfrak R_a^{\rm W}(\mathbb H)|
       \le C(a^5/b_a^2)R^3A_R.
\]
因此 SK21 的非分离 Wick 删除代价充分。任意高 Fourier
频率都已包含在绝对可和估计内，没有暗加 mesh Nyquist 截断。

## 5. 源中点投影、奇数阶与完整余项

对物理源坐标 y,z，
\[
 m=(y+z)/2,\quad d=m-c,\quad w=u-m
\]
给
\[
 \mathbb H_{\rm rec}(u;y,z)
 =\tfrac12f(y)g(z)
       [F_R(u-c)-F_R(u-y-z+c)].
\]
格点反演 \(u\mapsto y+z-u\) 在取样
\(y=av,z=aw\) 后是合法的整数反演，保留实际 component
grid 与 full/connected/Wick 三种核。再用 F_R 的奇性，
上式准确给原共同中心壳的期望，而非逐源对的近似。

Taylor 的单参数余项为
\[
 \frac1{2(2N)!}\int_0^1(1-t)^{2N}
 \big[(d\cdot\nabla)^{2N+1}F_R(w+td)
     +(d\cdot\nabla)^{2N+1}F_R(w-td)\big]dt .
\]
其系数与两项同号都正确。保留阶次为
1,3,...,2N−1，余项为 2N+1 阶。没有把源对重心换成
共同 c，也没有把 ordered pair sum 除以二。

源导数作用于 f,g、线性 d 或平移后的应力参数。
它即使消掉全部 d 因子，也不会降低已经施于 F_R 的
导数阶数；作用在参数上则增加导数，只改善 R 次数。
因此每个固定源导数阶都保留 SK25 的尺度：
recentered 为 1，阶 \(2k+1\) 为 \(R^{-2k}\)，余项为
\(R^{-2N}\)，各自空间梯度再多一个 \(R^{-1}\)。
四阶和八阶要求都被覆盖。

所有出现的应力平移中心距 c 至多 \(2r_0\)；
corrected profile 的支撑仅增加 a/2。由规定的 R 下界，
其系数统一落在 R/2 至 3R 的环带，完整端点由上一节支付。
故 SK26 与 SK27 的两组物理/Wick 次数分别为
\[
 a^{-1/2}R^{1/2-2k},\qquad
 (a^5/b_a^2)R^{3-2k},
\]
余项将 k 换成 N。
第一项是完整 SR25 kernel sum 的上界，没有变成逐 r 的绝对值和。

SH10 的真实 stencil 差为
\(\partial^\gamma(F_R^a-F_R^0)
 =O(|p|a^2R^{-1-|\gamma|})\)。
一次 recentering 导数带来 \(a^2R^{-2}\)；
第 \(2k+1\) 阶带来 \(a^2R^{-2k-2}\)；
余项带来 \(a^2R^{-2N-2}\)。
代入上面两个已证接口，准确得到 SK28 和 SK29：
\[
 a^{3/2}R^{-2k-3/2},
 \qquad
 (a^7/b_a^2)R^{1-2k},
\]
其中 recentered 对应 k=0，余项对应 k=N。
物理比较对所有所列 R 一致；分离后的 Wick 及 connected
比较只在固定 R 的 mesh 极限中消失。主稿明确保留这一区分。

## 6. 第一项中的两个环带响应

两个 strain 算子都是平移不变线性算子，故与物理导数交换。
直接微分 \(\chi_RK_p\) 给
\[
 (d\cdot\nabla)F_R^\epsilon
 =\mathcal E^\epsilon(\chi_R L_{p,d})
       +\mathcal E^\epsilon(W_{R,p,d}).
\]
这里 d 在该算子恒等式中为常量，随后才代入源对的 d。
每个 vector field 大小 \(O(|p||d|R)\)，其 strain 大小
\(O(|p||d|)\)，真实 stencil 差为 \(O(|p||d|a^2R^{-2})\)。
第一项在内部是 affine similarity，第二项在内部为零，
故两者均有正确环带支撑。源导数后依然满足各自的 k=0 界。
SK30 因此可以逐项成立，不依靠两个未知响应互相抵消。

对于 \(p=d=e_1,w=re_2\)，直接微分 W 给
\[
 \mathcal C(W)_{11}
       =-\frac{2r}{3R}\chi'(r/R).
\]
该项是实际非零系数；主稿只将它作为不能代数删除的 witness，
没有将其非零升级为 Ising 期望非零。

## 7. 精确平移与连续导数误差

整数平移保持所有实际 grids，给
\[
 \mathcal A_a(H(\cdot-h);f,g)
       =\mathcal A_a(H;f(\cdot+h),g(\cdot+h)).
\]
取 \(h=\pm ae_j\) 后相减，profile 一侧与外源一侧符号相反。
又因
\[
 \frac{f_+g_+-f_-g_-}{2a}
        =(D_a^{\rm c}f)(C_a^{\rm c}g)
          +(C_a^{\rm c}f)(D_a^{\rm c}g),
\]
准确得到 SK31 的三个正号与零右端。没有省略 product rule
中的平均算子。

对 SCT profile，
\[
 D_a^{\rm c}H-\partial_jH
       =O(|p|a^2R^{-2}),\qquad
 \nabla(D_a^{\rm c}H-\partial_jH)
       =O(|p|a^2R^{-3}),
\]
因此其物理响应误差为
\(O(|p|a^{3/2}R^{-3/2})\)。
源误差的四矩范数为 O(a²)，原未投影壳的 OS 范数是
\(O(|p|a^{-1/2}R^{3/2})\)，所以它们给
\(O(|p|a^{3/2}R^{3/2})\)。二者相加正是 SK32。
所有 derivative bounds 对 mesh-dependent 的 corrected
profile 也统一成立；没有对参数 a 作求导。

乘固定 d_j 并求和，再代入上一节的准确分解给 SK33。
此处 d 是固定平移方向，不是 SR25 中随源对变化的重心。
SK33 因而是独立的共同中心兼容关系。它保留
cutoff-shift 和两个 source-translated SCT 配对，不能只从
cutoff similarity 的一个假定结论删除剩余项。

## 8. 最终范围与处置

SK1 的 \(a^{-1/2}R^{1/2}\) 已是对整个实际二场响应的
R 次数改善。它在固定 R 仍随 mesh 发散，故不构成
mesh-uniform 的 signed SCT 估计。
同样，任意固定 N 的余项
\(a^{-1/2}R^{1/2-2N}\) 不能通过增加固定 N 支付
先 mesh、后 R 的自然限序。主稿没有替换此限序。

一般 Schwartz 源还需要统一尾部估计；高外腿数虽然允许
更多维 Fourier 展开，但不具有这里两源中点的同一反演。
这些范围在正文和结论中一致。没有将原 M0、scalar trace、
非零幅度或六变量同块响应设为额外已证输入。

本次全文非作者解析复核无数学修订。作者可以更新状态和
handoff，链接本审查。审阅者未运行任何数值 checker，
未修改主稿、导航或并发成果，未提交或发布论坛。
