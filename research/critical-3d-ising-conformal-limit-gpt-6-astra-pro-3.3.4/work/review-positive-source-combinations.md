# OP 的共同 Binder 指数与正源解析余项：限定第二位非作者复核

2026-10-08 UTC，Ising 3.3.4，第十三批。复核者：posterior13。新组合作者为 cumulants13；复核者未参与 OP14—OP19 或 OP27—OP32 的构造。root 已先行独立重算，本稿提供第二位非作者的限定审核。

**判定：OP §§4、6 的新组合通过。** \(\theta_m\) 的严格范围、插值指数、固定 m 的递推量词，以及正源的归一化零点半径、Taylor 余项、固定源极限均正确。没有发现需要修正的数学错误。这个判定不另行认证整条 FO／RH 历史证明，也不把正锥标量不等式提升成 labelled tensor 不等式。

## ROP1. 精确对象与审核范围

被审稿为 [fixed-odd-positive-source-audit.md](fixed-odd-positive-source-audit.md)，31717 字节／394 LF，SHA256 bff3395a9092b6df6f73ed7cc7a3d7d62de184e78d68b655004f59ecfb8b29e5，Git blob e5e536b6dbc6c1cd04536f0403010415a3d68a77。

本次完整读过该稿全部 394 行，独立证明核查集中于：

- §4：OP14—OP19 以及两个低次数 base 的衔接；
- §6：OP27—OP32、归一化形式及固定有限／可和 source 极限；
- §§3、5：读全，用于核对这些新组合调用的量与假设；不声称替代作者对全部 FO／RH 原稿的独立审查；
- §7：核对 positive-cone 和固定次数的能力边界，确认其没有把并行的完整后验 OU 方法否定掉。

另直接读取 own-unit [BQ](binder-sensitive-full-quintic-response.md) 的第 268—306 行和第 550—581 行，即 BQ21—BQ23、BQ41 及相邻适用边界；当前源 blob 为 e924da41d2f4e0a1f485041a6b4169311b9685c2，与本批固定树相符。这里只重建 BQ41 的 scalar coefficient／mass 代入，不重做先前 BQ 全篇审查。

FO 的 fractional-diagram、rooted integrability、contact／Appell／Schur 递推，以及 RH 的正 Herglotz residue 表示、去一重 pole 因子后的正系数 identity，是 OP 在前面完整重述并明确来源的输入。原 Shlosman pure zero-field Ursell sign 保持先前的来源地位；本稿没有重新打开或宣称全文审核 Shlosman、CJN 的 induction proof 或原 Lee—Yang 文献。新结论与输入的分界在下文逐项标明。

## ROP2. 同源质量与严格图积分阈值

固定 \(m\ge2\)，以 OP 中同一非负磁源和同一归一化记
\[
V=EX^2,\quad D=-\kappa_4(X),\quad
\delta=D/(2V^2),\qquad
Ee^{zX}=\prod_j(1+b_jz^2).
\]
已有 scalar product 的二阶／四阶系数给
\[
\sum_jb_j=V/2,\qquad \sum_jb_j^2=D/12.
\]
原 pure-spin sign 允许在每个 formal tensor 项上取绝对值后再做正 source contraction。故 logarithmic coefficient 与 \(\ell^p\) 单调性给
\[
T_m=\frac{(2m)!}{m}\sum_jb_j^m
\le\frac{(2m)!}{m}(D/12)^{m/2}.
\]
这正是 BQ41。OP10 的 source fold 归一化为
\(W^{m-1}/\lambda^m\)，而其他 \(2m-1\) 个 \(\mu=w/W\) 变量的总分母为 \(W^{2m-1}\)，所以
\[
\int a_m\,d\mu^{2m-1}
=\frac{T_m}{W^m\lambda^m}
\le C_m\delta^{m/2},
\]
其中使用的正是原 \(V\asymp W\lambda\)。没有更换任何 source leg，也没有对 projected residual 使用 pure-spin sign。

接着核对 OP17 的允许增幂。FO fractional 图对每个 formal vertex 的 weighted degree 至多二，每条边的 exponent 至多 \(2-2/(m+1)\)。将整个图升至 \(1+\theta\) 次幂时：

1. 两顶点子图的严格积分条件恰为
   \[
   \frac{2m}{m+1}(1+\theta)<2
   \quad\Longleftrightarrow\quad \theta<1/m.
   \]
2. 有 a 个顶点、\(a\ge3\) 的子图，其内部 exponent 至多 a；空间 margin 至少
   \[
   3(a-1)-\frac32a(1+\theta)
   =\frac32[(1-\theta)a-2].
   \]
   最小 a 为三。\(m\ge4\)、\(\theta<1/m\le1/4<1/3\) 保证所有这些 margin 严格正。
3. 删除 source vertex 只减少其余图的 exponents，不损失严格性。有限匹配族升幂的常数允许依赖 \(m,\theta\)。

所以，在 FO 已证明的 rooted integration 准则下，
\[
\int a_m^{2+2\theta}\,d\mu^{2m-1}\le C_{m,\theta}
\]
具有所需、明确依赖次数的常数。

## ROP3. \(\theta_m\)、共同 \(\gamma\) 与完整固定次数递推

置 \(p=2+2\theta\)。Hölder 插值的两个幂是
\((p-2)/(p-1)\) 与 \(1/(p-1)\)，因此
\[
\int a_m^2
\le\left(\int a_m\right)^{(p-2)/(p-1)}
\left(\int a_m^p\right)^{1/(p-1)}
\le C_{m,\theta}\delta^{m\theta/(1+2\theta)}.
\]
取
\[
\theta_m=\frac{\gamma}{m-2\gamma}
\]
时，分母为正，所得指数精确为 \(\gamma\)。严格条件化为
\[
\theta_m<1/m
\quad\Longleftrightarrow\quad
\gamma<\frac{m}{m+2}.
\]
\(m\ge4\) 时右端最小值在 \(m=4\)，等于 \(2/3\)。因此每个固定 \(0<\gamma<2/3\) 同时适用于所有固定 m；图积分常数不在 m 上一致。OP 没有把这两个量词混淆。

\(m=2,3\) 用已证明的完整 cubic／quintic base：
\(\delta^{2/3}\le\delta^\gamma\) 对 \(0<\delta\le1\) 成立。后续每一步只把原 source square budget 的 Binder 因子替换成 \(\delta^\gamma\)；contact 项、完整 lower-degree response 和 bad-mask 成本保持原 FO 形式。以 \(d=2m-1\) 记，源项除以 \(\alpha^3V\) 后的
\(\alpha^{d-3}\delta^\gamma\) 在固定小强度区间被常数倍 \(\delta^\gamma\) 控制；几何项用
\[
\lambda/W\le C/R,\qquad R/W\le C/R^2
\]
得到所述 \(O_{m,\gamma}(R^{-1})\)。完整低次层的递推系数仍只被吸收到 \(C_{m,\gamma}\)，未声称其随 m 可求和。

因此 OP14 作为“每个固定 m、每个固定 \(\gamma<2/3\)、全部小正强度、同一 SQ 序列”的结论成立。端点 \(\gamma=2/3\) 在 \(m=4\) 使 pair exponent 恰为二，原 strict-integrability 证明不能取得它。OP 的端点排除是必要的证明范围说明。

## ROP4. 正 residue 的四点预算与半径

采用 OP22—24 中已经明确范围的 RH 表示：
\[
m_Z(z)=\sum_{t>0}\rho_t\frac{z}{z^2+t^2},
\quad \rho_t\ge0,\quad
c=\sum_t\rho_t/t^2,\quad d/6=\sum_t\rho_t/t^4,
\]
\[
M(z)=\prod_\ell(1+z^2/y_\ell^2),\qquad
\sum_\ell y_\ell^{-4}=D_H/12.
\]
pole 只能落在 M 的 zero 上；重复 zero 的多重性已由 RH 的 simple-pole／cancellation 论证处理，不能再次给 residue 和式乘多重性。

设 \(B_H=\sup_\ell y_\ell^{-2}\)，则
\[
B_H\le\sqrt{D_H/12},\qquad
d/6=\sum_t(\rho_t/t^2)t^{-2}
\le B_Hc.
\]
所以
\[
0\le d\le6cB_H\le\sqrt{3D_H}\,c.
\]
这重新确认了 OP27—28 的常数六与 \(\sqrt3\)。若没有 poles，RH 表示中已证明线性 Herglotz 项为零，所以 \(m_Z=c=d=0\)；该退化情形没有遗漏。

方差归一化 \(\widehat H=H/\sqrt{V_H}\) 改变 zero 位置为
\(\widehat y_\ell=\sqrt{V_H}y_\ell\)，因此
\[
\widehat B_H=B_H/V_H\le
\sqrt{D_H/(12V_H^2)}
=\sqrt{\delta_H/6}=:b_\delta.
\]
这里四次根半径为 \((6/\delta_H)^{1/4}\)，不是平方根半径。\(Z\) 未同时归一化时，prefactor 保留
\(\widehat c=E[Z\widehat H]\)；Cauchy—Schwarz 给
\(\widehat c\le\sqrt{EZ^2}\)。OP31 正确保留了这个根的规范。

## ROP5. Taylor 余项、entire numerator 与固定源极限

在 \(B_H|z|^2<1\) 中，
\[
[z^{2r-1}]m_Z=(-1)^{r-1}\sum_t\rho_tt^{-2r}.
\]
对 \(r\ge2\)，每个 \(t^{-2}\le B_H\)，于是系数绝对值至多
\((d/6)B_H^{r-2}\)。保留至次数 \(2K-1\) 后，首个余项为 r=K+1，幂为 \(B_H^{K-1}z^{2K+1}\)，故
\[
|m_Z-T_Km_Z|
\le\frac d6\,
\frac{B_H^{K-1}|z|^{2K+1}}{1-B_H|z|^2}.
\]
该式也正确覆盖 K=1。将 \(d/6\le cB_H\) 与上一节规范代入，就得到 OP31 的
\[
|\widehat m_Z-T_K\widehat m_Z|
\le\widehat c\,
\frac{b_\delta^K|z|^{2K+1}}{1-b_\delta|z|^2}.
\]
K 的依赖完全显示为几何幂；在固定 complex disk 上取 K=1，非线性响应为 \(O(\sqrt{\delta_H})\)，其 prefactor 仍由实际 root variance 控制。

OP25 先乘 M，再去掉每个 pole 对应的一重因子 \(M_t\)，给
\[
czM-N_Z=z^3\sum_t(\rho_t/t^4)M_t.
\]
由于 \(M_t\) 的系数非负且逐系数不超过 M，
\[
|M_t(z)|\le M_t(|z|)\le M(|z|)
\le\exp(V_H|z|^2/2).
\]
求正 residue 和得到 OP32 的 entire bound。degree \(2K-1\) 之后的首项对应指数 j=K−1，故其 exponential-series tail 起点也正确。这是一个重复同一正方向的 scalar series；不存在将其 factorial 解释为 labelled spatial tensor 数量的步骤。

最后，固定有限支撑 Z、H 时，MGF 与 numerator 受确定的 source \(\ell^1\) 界控制，free-box 极限局部一致。非负可和 source 再由确定尾截断得到同样局部一致收敛。为传 OP30，可以先把 \(B_H\) 换成 \(\sqrt{D_H/12}\)；在严格位于最终保证半径内的任意 compact disk 上，有限近似的有效 disks 最终包含它。Hurwitz 和 \(M(0)=1\) 排除极限分母在该域产生零点，固定阶 Taylor 系数及右侧矩常数均收敛。无须声称 Herglotz pole measures 收敛。

## ROP6. 判定的准确边界

OP 新组合是可复用的加强：固定奇次数可共用任何 \(\gamma<2/3\)，正 source 重复方向可获得完整解析余项。但其共同指数不带来次数一致的 Schur 常数，正方向标量不等式也不能自动 polarization 成 labelled tensor 界。一个在正锥上非负的多项式仍可含负混合系数，例如 \((x-y)^2\)；Gaussian 数据的 signed coordinate direction 还会改变 source variance 与 defect 的控制量。

这些限制不妨碍另行证明原 full Gaussian 残余的 OU 尾。两条证明使用的对象与范数不同，应该在各自已证范围内并列采用。没有任何一条本稿所审上界提供原临界非线性增益的独立正下界。

本稿采用解析重建，没有新数值模型或图遍历测试。原 OP 和全部 peer 文件均未修改。**限定第二位非作者复核通过；全体 primary 历史证明和所有其他 OP 节的整体新认证不在本次判定内。**
