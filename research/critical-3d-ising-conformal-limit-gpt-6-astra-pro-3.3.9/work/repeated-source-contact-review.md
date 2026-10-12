# RSC1–RSC28：实际磁场 Palm 接触的重复源上界独立审查

**Unit：Ising 3.3.9。**  
**作者：** `/root/repeated_sector_bounds`。  
**指定非作者审查者：** `/root/batch18_prepare`；非盲审。  
**已审完整冻结稿：** `repeated-source-contact-ceiling.md`，21564 bytes。  
**正文 SHA256：** `b690d20a63704dfadb174beeae092687af3672998d384740853f909a2a36eb52`。  
**正文 Git blob：** `b549c52db78c7cbf889357026be168bddc7fe38b`。

## 审票与审查身份

**PASS：RSC1–RSC28 及其全部范围说明无必要数学修订。** 已完整阅读标题、七节正文、28 个编号公式、三个碰撞事件、所有求和与积分、来源表和结尾原题范围，并逐式重建以下论证。未把作者或 root 给出的结论摘要当成证明。

审查者没有参与新稿的形成。收到指定任务后，只读取既有 OSR、CC、CTR、CRB、CPG、GHSC 与 OSG 契约；作者通知正文冻结后才完整读取新稿并开始逐式审查。未向作者提供冻结前推导。原稿和所有旧稿保持字节，未运行数学程序、模拟、数值或符号检查器；文件散列属于出版身份核对。

本审票确认的是三种不同强度的结论：全部四次 occurrence 碰撞接触的 \(u^2/(2W_{2,N})\) 上界；全部计数的 marked-root 重合接触上界；以及 residual 重合的 contact-relative 精确预算。它们正确组合为全异接触归约，未把完整接触概率本身证明为趋零，也未得到正非高斯幅度。

## 1. 原律、标记与归一化：RSC1–RSC6

\(\lambda_N=V_N/W_{2,N}\) 使用平方源和 \(W_{2,N}\)，与部分 peer 文本中 \(F_N(0)\) 或 \(W_{1,N}\) 的归一化不同。\(t_{N,u}=a^2W_{2,N}=u^2/\lambda_N\) 正确。

RSC2 正是 CTR3：vacuum 完整 ghost record 先按总次数 \(J\) 作 Palm 加权，再均匀标记一个 occurrence 并置于第一位。原来的 \(j!\) 因子变成 \((j-1)!\)，而分母仍为

\[
L_N(u)\,u(\log L_N)'(u)=uL_N'(u).
\]

它不是将已经条件化非空的 current 再均匀选根。删去第一标记后，其余 \(J-1\) 次出现为奇数，物理边界为 residual 奇集与根的对称差。完整物理 current 没有改变。

RSC4 的分解是集合恒等式：任意 complete-record 相等对要么位于两次 residual 出现之间，要么包含第一标记。两事件可能相交，后面的证明一直使用 union bound，没有把它们当成互斥类别。

RSC5 直接使用 GHSC 的完整 Gaussian 源：\(F_N(r)\le F_N(0)\)、\(F_N(r)\ge w_rF_N(0)\) 以及 \(W_{2,N}\ge\pi^{3/2}N^3\)。由第二个不等式求和才有 \(V_N\ge F_N(0)W_{2,N}\)；没有替换成有限截源边界律。

对 RSC6，重复标签 Wick 给出 \(EM_N^{2k}\le(2k-1)!!V_N^k\)。在非负偶级数中使用

\[
\frac{2k(2k-1)!!}{(2k)!}
=\frac1{2^{k-1}(k-1)!}
\]

得到上界 \(u^2e^{u^2/2}\)，保留精确二阶项得到下界 \(u^2\)。这是系数论证，不是微分一个点态 MGF 上界。

另外，\(G\ge0\) 与对角 \(G(x,x)=1\) 立即给出 \(V_N\ge W_{2,N}\)，所以后来使用的 \(\lambda_N\ge1\) 也已支付。

## 2. 一般有限 source 的一次命中：RSC7–RSC8

在有限 enclosing graph 上，固定总 current 后的 factorial switching 保持两色分拆权重。把第二色边界从空集切换到 \(B=\{r\}\triangle\{y\}\) 可行，当且仅当每个总支撑组件含偶数个 \(B\) 点。若 \(r\ne y\)，可行性正好是总 current 中 \(r\leftrightarrow y\)；若 \(r=y\)，\(B=\varnothing\)，可行性恒成立。于是

\[
G_H(S)P_{H,0}^{S,\varnothing}(r\leftrightarrow y)
=G_H(r,y)G_H(S\triangle B).
\]

右侧含 \(B\) 源的第二色 current 在有限图中本身连接 \(r,y\)，所以没有漏掉右侧额外连接概率。这也可直接视为 OPRM11 对两点 \(B\) 的实例。各点与 \(S\) 重合均由对称差处理。

单 current 的连接包含于加入独立 vacuum 后的连接，故给出所需上界，而不是把单 current 当作双 current。无额外 source correlation 分母遗失。

无限态 passage 的顺序正确：

1. 固定 \(S,r,y\) 及一组有限 witness edges。
2. 在所有更大自由盒子中，以完整双 current switching 上界该有限边集上的单 current 连接事件。
3. 先让外盒增大。CC 的固定 finite-source 构造具有正的固定源分母与有限边指数矩，给出每个有限整数计数集上的收敛；计数空间可数且已紧，故其局部总变差收敛足以通过任何该有限边集上的正边事件。固定 spin correlations 同时趋向原临界自由态。
4. 最后增加 witness edges。两个固定顶点连通恰由某条有限路径见证，故单 current 内的事件单调增加到 \(y\in C_r\)。

因此 RSC7 针对任意固定有限偶物理源 \(S\) 成立。整个 passage 没有对 moving source 交换外盒极限，没有要求整个 current 总变差收敛，也没有要求两 current 并图的组件有限。\(r=y\) 时两侧均为 \(G(S)\)，稿件正确单独覆盖。

## 3. 四次 occurrence 的穷尽分类及上界：RSC9–RSC11

\(J=4\) 的完整计数分拆只有 \(4\)、\(3+1\)、\(2+2\)、\(2+1+1\) 和 \(1+1+1+1\)。前三种无论标记哪个出现，residual 奇点最多一个。\(2+1+1\) 中标记 singleton 也只剩一个 residual 奇点；只有标记 doubled site 才留下三个互异 residual 奇点。最后一种没有碰撞。因此 RSC10 的穷尽分类正确。

在唯一可能的碰撞接触中，完整记录的 doubled root 为 \(r\)，另外两点为 \(y,z\)，三者互异；物理源恰为 \(\{y,z\}\)。CC 的有限完整单-current 组件结论用于这里：有限组件 parity 迫使 \(y,z\) 连接，故接触等价于 \(r\in C_y\)。该应用没有延伸到独立双 current。

对固定 \(r\) 与 unordered \(\{y,z\}\)，六个 residual orderings 正好消去 \(3!\)。改用 ordered \((y,z)\) 求和就必须除以二，得到 RSC9，而不会再追加一次 marked-root multiplicity；那项已经在 Palm 权重中。

一次命中给出

\[
G(y,z)P_0^{\{y,z\}}(r\in C_y)
\le G(y,r)G(z,r).
\]

此后放开 \(r,y,z\) 的排除条件只增加非负和，完整求和为 \(\sum_rw_r^2F_N(r)^2\)。由 RSC5–RSC6，

\[
I_N(u)\le
\frac{u^2}{2V_N^2}\sum_rw_r^2F_N(r)^2
\le\frac{u^2F_N(0)^2W_{2,N}}{2V_N^2}
\le\frac{u^2}{2W_{2,N}}.
\]

全部系数和 \(N^{-3}\) 转换正确。它是同一个 CPG 子事件的新上界；新旧上界可以同时使用，不需要额外假定 \(W_{2,N}\) 与 \(\lambda_N\) 在每个小尺度的排序。

## 4. 完整物理 current 条件下的 residual 计数：RSC12–RSC17

固定根 \(r\) 和 residual 整数记录 \(k\) 时，\((J-1)!/\prod_zk_z!\) 个 residual orderings 与 RSC2 的分母精确相消，留下

\[
\frac{b_r}{uL_N'(u)}\prod_z\frac{b_z^{k_z}}{k_z!}
G(A\triangle\{r\})P_0^{A\triangle\{r\}}(dn).
\]

没有漏掉或再引入一个 \(J\) 因子。固定 \((r,A,n)\) 后，最后的 correlation 与完整物理 current law 对所有具有该 parity 的 \(k\) 都相同，因此 Bayes 条件化确实给出 RSC13 的逐点独立 parity-Poisson 级数。即使条件化整个无限物理 current，这个因子分解仍成立。它没有推出 \(A\) 或不同组件的独立性。

接触 \(H\) 只依赖 \((r,A,n)\)。在偶级数与奇级数中，分别有

\[
\frac{\sum_{j\ \mathrm{even}}(j)_2b^j/j!}{\cosh b}=b^2,
\qquad
\frac{\sum_{j\ \mathrm{odd}}(j)_2b^j/j!}{\sinh b}=b^2.
\]

这在第二个分子中从 \(j=3\) 开始，仍是 \(b^2\sinh b\)；不能把它误读成只保留一次奇出现。于是 contact-weighted factorial identity RSC14 是精确等式，系数 \(1/2\) 是 unordered residual pair 的定义。

无 residual 重复意味着每个偶位点计数零、每个奇位点计数一，得到 RSC15 的乘积。对于 \(0\le x\le a\)，

\[
e^{-x^2/2}\le \frac1{\cosh x},\frac{x}{\sinh x}
\le e^{-x^2/(6+a^2)}.
\]

左侧来自 \(\sinh x/x\le\cosh x\le e^{x^2/2}\)。右侧来自 \(\cosh x\ge\sinh x/x\ge1+x^2/6\)、\(\log(1+z)\ge z/(1+z)\)，以及 \(x\le a\)。边界 \(x=0\) 连续取值为一；完整 Gaussian 与 \(u>0\) 时实际每个 \(b_x>0\)。

乘积上、下界分别为 \(e^{-t/(6+a^2)}\) 和 \(e^{-t/2}\)，转成碰撞概率时方向正确。对 \(H\) 积分证明 RSC16，末项 \(1-e^{-t/2}\le t/2\) 也与 RSC14 相容。

无限乘积的使用已充分支付。\(A\) 在固定 summable-field law 中几乎处处有限；偶位点的总平均 residual 次数至多 \(\sum_zb_z^2\)，有限多个奇位点有有限平均次数。因此该独立条件 product measure 几乎处处为有限总 count，且 \(\sum_z\log\cosh b_z\le\tfrac12\sum_zb_z^2<\infty\)。有限 parity/count cylinder 的相容式便识别出 RSC12 的完整条件法则。没有把仅局部计数收敛升级成未经证明的整个物理 current 总变差极限。

对 RSC17，\(t=u^2/\lambda_N\le U^2\)，且 \(a^2\le U^2/\pi^{3/2}\)。令 \(c_U=(6+U^2/\pi^{3/2})^{-1}\)，使用

\[
1-e^{-c_Ut}\ge c_Ut e^{-c_Ut}\ge c_Ue^{-c_UU^2}t
\]

正好得到稿件下界常数。此结论为 \((u^2/\lambda_N)q_N\) 级的相对接触成本。它没有证明所有 residual 重复接触都是 \(O_U(u^2N^{-3})\)；那种上界会另需 \(q_N/\lambda_N\) 与 \(N^{-3}\) 的关系。

## 5. marked-root 重合的全部计数收缩：RSC18–RSC24

这是本稿最需要保留接触指标的部分。先核对删除计数：\(k_r\) 对每一个与 marked root 相等的 residual occurrence 作一次标记选择。RSC2 中 residual 槽位对称，固定所选槽位并令其等于 \(r\)，再乘 \(J-1\) 后，分母成为 \((J-2)!\)。删去这次 residual 出现与第一标记后，两次 \(r\) 在 physical boundary 中抵消，剩余 tuple 的偶长度为 \(\ell=J-2\)，parity 为 \(S\)。原接触仍是

\[
|(S\triangle\{r\})\cap C_r(n)|\ge3.
\]

所以 RSC19 的 \(a^2\)、\(w_r^2\)、\(a^\ell/\ell!\) 与同一个 physical-current source \(S\) 全部正确。即使剩余 tuple 仍有 \(r\)，各删除选择仍被原 \(k_r\) 正确计算。\(\ell=0\) 时 residual odd set 只有根，接触为空。

RSC20 的半因子是确定性计数。若 \(r\notin S\)，接触至少需要两个不同的 \(S\) 点在根组件中；若 \(r\in S\)，至少三个 \(S\setminus\{r\}\) 点加上根在组件中。每个 \(S\) 点至少对应一个剩余 formal slot。因此接触时右侧的命中次数至少二，除以二是有效上界；不需要剩余 tuple 互异。

对每个命中槽位应用 RSC7，剩余的第二个 correlation 正好由 \(\ell\) 个 formal spin slots

\[
\sigma_r\prod_{j\ne i}\sigma_{x_j}
\]

表示。对它应用重复标签 Wick，再以与 distinguished formal \(r\) 配对的 \(x_j\) 分组。对每个 \(i\)，有 \(\ell-1\) 个 partner 与 \((\ell-3)!!\) 个剩余 pairing，乘以 \(\ell\) 个 \(i\) 选择，再乘 RSC20 的 \(1/2\)。每个完整 source 收缩产生两个 \(F_N(r)\) 和 \(\ell/2-1\) 个 \(V_N\)，故系数恰为

\[
\frac12\ell(\ell-1)(\ell-3)!!
=\frac{\ell(\ell-1)!!}{2}.
\]

\(\ell=2\) 采用 \((-1)!!=1\)，对应唯一 partner、零个剩余 pairing，正好给出 \(F_N(r)^2\)。槽位与 \(r\) 或其他槽位物理重合时没有先行去重，因此 RSC22 全部重复情形同样覆盖。

令 \(\ell=2k\) 后，独立核对完整级数：

\[
\frac{2k(2k-1)!!}{2(2k)!}
=\frac1{2^k(k-1)!},
\qquad
\sum_{k\ge1}\frac{a^{2k}V_N^{k-1}}{2^k(k-1)!}
=\frac{a^2}{2}e^{u^2/2}.
\]

结合 RSC19 的另一个 \(a^2\)、完整分母下界 \(uL_N'\ge u^2\)，以及 \(\sum_rw_r^2F_N(r)^2\le F_N(0)^2W_{2,N}\)，得到

\[
E[k_r1_H]\le\frac{u^2e^{u^2/2}}{2W_{2,N}}.
\]

再用 \(1_{D_{\rm root}}\le k_r\) 才得到 event bound。没有截断高 \(J\)，也没有高阶尾的额外未支付常数。

RSC24 也直接由相同删除计数得到：去掉 \(H\) 后，所有剩余 tuple/current 的级数恰为 \(L_N(u)\)，所以 \(E k_r=a^2W_{2,N}L_N/(uL_N')\)。固定 \(N\) 下 \(u\downarrow0\) 趋向 \(1/\lambda_N\)。这个检查确认 \(J=2\) diagonal 贡献被接触指标正确排除；RSC18 没有变成所有 root coincidences 的 \(N^{-3}\) 上界。

## 6. 全异接触、相对前提与积分：RSC25–RSC28

\(q_N-q_N^{\rm dis}=\widehat Q(H\cap D)\)。直接对 \(D_{\rm res}\cup D_{\rm root}\) 作 union bound 并分别使用前述结果，得到 RSC25。把 residual 项移到左侧，再与概率非负性结合，就得到 RSC26 的正部形式。没有把重合事件当成独立或互斥。

在 \(0<u\le U\) 上，\(q_N\le1\) 给出

\[
q_N-q_N^{\rm dis}\le
\frac{U^2}{2\lambda_N}
+\frac{U^2e^{U^2/2}}{2W_{2,N}}.
\]

CPG18 的已支付原态结论 \(\lambda_N\to\infty\) 与 \(W_{2,N}\ge\pi^{3/2}N^3\) 使差在全部实尺度上统一趋零。因此正的 bounded-field 接触幅度可等价地在实际全异事件中寻找；这只是两个概率之差趋零的结论。

稿件没有把这个 additive 归约误当作所有稀有接触的 relative 保留。对一条 \(0<u_N\le U\) 序列，若另有

\[
q_N(u_N)W_{2,N}/u_N^2\longrightarrow\infty,
\]

才可将 RSC25 除以 \(q_N(u_N)\) 得到相对损失趋零。稿件特别指出，当前 CPG 的已知下界 \(u^2\lambda_N^{1/3}/V_N\) 相对 \(u^2/W_{2,N}\) 只有 \(\lambda_N^{-2/3}\) 的比例，因而**不能推出该相对前提，也没有给出新的 all-distinct CPG 下界**。这个重要范围已明确保留。

最后，对非负 difference 使用 Tonelli。第一误差积分为 \(U^2/(4\lambda_N)\)；第二个为

\[
\frac1{2W_{2,N}}\int_0^Uu e^{u^2/2}\,du
=\frac{e^{U^2/2}-1}{2W_{2,N}}.
\]

这正是 RSC28。积分没有丢失 \(1/2\)，也不需要先证明 \(q_N\) 的小 \(u\) 正则展开。该式作为非负差的积分直接成立；现有 OIA 契约另保证其原有有限端点接触积分的 finiteness。

## 7. 直接阅读、来源身份与总体限序

本审查的直接阅读记录如下；全文阅读一份来源不表示将其全部结论列为本稿 premise。

| 来源 | 本次实际阅读 | 精确身份与实际使用 |
| --- | --- | --- |
| RSC 冻结新稿 | 全文 RSC1–RSC28、来源表与边界 | 本审票开头的 SHA256 与 Git blob；本次审查对象。 |
| Own `odd-source-response.md` | 全文 | Git blob `b50a61ea386a27f245d00e658379fbb78fa63423`；真实 response-root law、Palm 标记及固定 summable-field/current 构造契约。 |
| Own `component-contact.md` | 全文 | Git blob `346c3ea2404ebf954a6e28aac260766700c41dd2`；尤其 CC35–CC39、固定 finite-source 密度与指数矩、完整单-current 组件有限。 |
| Own `current-center.md` | 全文 | Git blob `ffcb3017dab219b18c9129e8966cbb0f1262a7d4`；CTR1–CTR4、CTR14 及完整 ghost mixture。 |
| Own `odd-source-gas.md` | LF 1–96 与 LF 200–272 | Git blob `49e08922eb59f3782205d2d406f34d19ac55e7ec`；OSG3–OSG6 与 OSG17 的完整重复标签证明。未冒称全文阅读。 |
| CRB 冻结稿 | 全文 | SHA256 `1bcc646f1da68c5429fb5d9a1cdecdcba2b6703f6f4783f72a3e626fa597cacc`；此前实际 Palm 归一化与原接触定义的交叉检查，其新尾界不是 RSC premise。 |
| CPG 冻结稿 | 全文 | SHA256 `934521da870c934cfd7dd45b8bf7a85978e20e9018797361e18037d6c49086b3`；CPG11、CPG18 与 CPG24 的精确对象和范围。 |
| Peer 3.3.3 GHSC | 从固定 29b5113 来源直接 fetch 全文，并核对缓存身份 | Git blob `e6ef035f99f0058436c54cf3563d6a8c9a8a991e`；仅其 GHSC2、GHSC4 与 Gaussian 和的直接证明用于本次。 |
| Peer 3.3.4 OPRM | 作者保存的实际 fetch 原件全文读取，核对 Git blob | Git blob `41e5d8f7738f737a0c23a4773cadcfdc95efb780`，缓存 SHA256 `73dc4f884b1cf06153e8256afe636d809001f9d59a512c8f947e72deb2f27734`；只使用并独立重建 OPRM11 及其 single-observer switching 输入。 |

OPRM 采用的是 sourced-plus-vacuum current，不是本稿真实单-current Palm 源法则；RSC7 先加入 vacuum 作上界，再返回原 single current，因此没有导入 OPRM 的原 pair prior、高阶矩、record-scale 条件或其他 law-specific 结论。OSG 原有 parity 条件化、Wick、GHSC Gaussian 包络和经典 switching 均保留原归属。

所有构造先固定 \(N,u\)。一般有限 source 的 one-hit 先完成固定点位置的外盒及有限 witness passage；然后才进行非负 tuple 和 source 求和。RSC13 的完整 residual 条件乘积来自已构造的实际 factorial mixture。所有 infinite sums 由 Tonelli 与显式 Wick/Gaussian 上界控制，最终才取全部实 \(N\to\infty\)。没有重新审查经典 critical continuity／susceptibility 论文的全部证明，继承范围以已读 CC、CPG 的来源契约为准。

## 8. 采用结论与原题边界

RSC 可以按冻结版本采用。全部主要系数、条件独立、一般 finite-source 一次命中、count removal、Wick 计数和 \(du/u\) 预算均经上述非作者独立核对。原稿保持原字节；当前 PASS 与以后作者／采用者接收记录可写在外层，不需改写冻结时的历史状态。

结果把 actual bounded-field 接触的非消失幅度归约到 actual all-distinct ghost subevent，同时揭示 arbitrary residual pairs 与 marked-root repeats 的不同成本。它没有保证任何宏观幅度，也没有由当前 CPG 的趋零阶下界支付相对全异概率。

原始问题仍需要原 \(\mathbb Z^3\) 临界自由态的固定 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\)、无子列的全部实网格 \(\mathcal S'\) 场收敛、全部实 Schwartz 混合矩、同一非高斯极限场的完整 scalar OS／聚类、分离点光滑核及完整有限像 Möbius／特殊共形协变。这些结论未由本批证明，原题保持 **OPEN，未被否定**。
