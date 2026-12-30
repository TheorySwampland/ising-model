# 第二十批：真实完整源记录的微观分离与有界支撑手术

**Ising 3.3.9；2026-10-12 UTC。** 接续 [第十九批](batch-19.md)，其已发布提交为 [983a0b5c](https://github.com/TheorySwampland/ising-model/commit/983a0b5c643b87ebea267ec9cd70759581e3c169)。本批采用 [SSS1–SSS23 完整证明](../work/source-separation-surgery.md)、[完整指定非作者审查](../work/source-separation-review.md) 与 [实际作者接收](../work/source-separation-acceptance.md)。全部新断言均已 PASS，无须数学修订。**原始三维临界非高斯共形标度极限仍为 OPEN，未被否定。**

本批直接在原临界态、完整 Gaussian 源与实际 response-root Palm law 上证明：可以把正接触幅度及其场积分等价地归约到全部源位置彼此相隔一个增长的晶格距离的子事件，误差显式趋零。另一个有限路径手术保留每一条原正边，以有界测度成本改变源 parity，得到根附近及接触组件内近邻源的更细上界。两项结果均保留完整 ghost count；它们不要求先截成四源或改用独立点过程。

这里的增长距离仍是连续极限中的微观尺度。原模型的非消失接触、非高斯正幅度及完整场极限均未因此得到。没有数学程序、模拟、枚举或数值搜索；精确字节与来源列于 [source-20.json](../input/source-20.json)。

## 1. 模型、完整计数和接触事件始终不变

使用原题指定的 \(\mathbb Z^3\) 最近邻临界零场自由无限态，所有物理边耦合均为同一个 \(\beta_c>0\)。对每个固定实 \(N\ge1\)、\(u>0\)，令

\[
w_N(x)=e^{-|x|_2^2/(2N^2)},\qquad
M_N=\sum_xw_N(x)\sigma_x,\qquad V_N=EM_N^2,
\]

\[
a=\frac{u}{\sqrt{V_N}},\qquad
L_N(u)=Ee^{aM_N},\qquad
W_{j,N}=\sum_xw_N(x)^j,\qquad
\lambda_N=\frac{V_N}{W_{2,N}},\qquad
F_N(r)=\sum_yw_N(y)G(r,y).
\]

\(G(r,y)=E\sigma_r\sigma_y\)，一般有限偶集合 \(B\) 的自旋相关记为 \(G(B)=E\prod_{x\in B}\sigma_x\)。\(\lambda_N\) 的分母是平方源和 \(W_{2,N}\)。Gaussian 源、原方差 \(V_N\) 与外场参数均没有改变。这里的辅助 \(a=u/\sqrt{V_N}\) 是源级数参数；它不应与原题最终标度场的网格参数混为一谈。

已接受 CTR3 给出实际完整记录的概率律：

\[
\boxed{
\widehat Q_{N,u}(J=j,X=x,dn)
=\frac{a^j}{(j-1)!\,uL_N'(u)}
\prod_{i=1}^jw_N(x_i)\,G(S(x))P_0^{S(x)}(dn),
\qquad j\ge2\ \text{even}.
}
\]

\(P_0^B\) 是 CC 已构造的原无限 fixed-source 完整 current law。\({J}\) 包括重新接回的 marked occurrence，根为 \(r=X_1\)，\(S(x)\) 是完整 tuple 的 parity set。删除 marked occurrence 后，residual 奇源集合为 \(A=S(x)\triangle\{r\}\)；物理 integer current \(n\) 不变。完整正支撑保留每个正偶计数。令 \(C_r(n)\) 为其根组件，定义

\[
H=\{|A\cap C_r(n)|\ge3\},\qquad
q_N(u)=\widehat Q_{N,u}(H),\qquad
D=\{\exists i<j:X_i=X_j\}.
\]

接触必有 \(J\ge4\)。本批估计覆盖这个事件中的全部偶数 \(J\)，没有忽略高计数尾。实际分母始终是 \(uL_N'(u)\)，不是未标记 \(L_N(u)\)，也不是改变 source prior 后的归一化。

下文使用已接受的

\[
F_N(r)\le F_N(0),\quad
V_N\ge F_N(0)W_{2,N},\quad
W_{1,N}\le16N^3,\quad W_{2,N}\ge\pi^{3/2}N^3,
\]

\[
uL_N'(u)\ge u^2,\qquad
1\le\lambda_N\longrightarrow\infty
\quad\text{沿全部实 }N\to\infty.
\]

最后的发散来自既有 CPG18：Gaussian 包络把原临界 susceptibility divergence 转为 \(\lambda_N\ge F_N(0)\to\infty\)。本批未新增临界指数或定量 susceptibility 下界作为前提。

## 2. 覆盖完整记录全部源对的显式估计

对整数 \(h\ge0\)，令

\[
\mathcal N_h=\{\exists i<j\le J:|X_i-X_j|_1\le h\},\qquad
q_{N,h}^{\rm sep}(u)=\widehat Q_{N,u}(H\cap\mathcal N_h^c).
\]

该子事件要求完整记录内任意两个源位置的 \(\ell^1\) 距离都严格大于 \(h\)，包括那些不在接触组件中的源。\(h=0\) 恰好排除所有重复位置；\(h>0\) 同时排除重复与近邻。

写

\[
B_1(h)=\{d\in\mathbb Z^3:|d|_1\le h\},\qquad
v_h=|B_1(h)|,\qquad
\chi_1(h)=\sum_{d\in B_1(h)}G(0,d),\qquad x=u^2/2.
\]

SSS17 的精确上界是

\[
\boxed{
0\le q_N(u)-q_{N,h}^{\rm sep}(u)
\le\bigl[(1+x)e^x-1\bigr]\frac{\chi_1(h)}{\lambda_N}
+2x(x+2)e^x\frac{v_h}{W_{2,N}}.
}
\]

证明在同一个实际 Palm law 中把接触近邻事件上界为 \(J\ge4\) 时的 unordered close-pair count，再对物理 current 求和。它没有假设源点彼此独立，也没有调用另一种 Poisson-pair current。

对 \(j=2k\) 个 formal slots 内指定的一对近邻，重复标签 Wick 上界有两类配对。

| Wick 配对类 | 配对数 | 完整源收缩 |
| --- | ---: | --- |
| 两个近邻 slot 互相配对 | \((j-3)!!\) | \(A_hV_N^{k-1}\)，其中 \(A_h=\sum_{\lvert p-q\rvert_1\le h}w_pw_qG(p,q)\) |
| 两个近邻 slot 分别配向其他 slot | \((j-2)(j-3)!!\) | \(B_hV_N^{k-2}\)，其中 \(B_h=\sum_{\lvert p-q\rvert_1\le h}w_pw_qF_N(p)F_N(q)\) |

即使物理位置重合，formal slots 仍分别计数。乘上 \(\binom j2\) 个近邻对并保留实际 marked factorial，系数恰为

\[
\frac{\binom{2k}{2}(2k-3)!!}{(2k-1)!}
=\frac{k}{2^{k-1}(k-1)!}.
\]

全部 \(k\ge2\) 级数除以下界分母 \(u^2\) 后，分别得到上式的 \((1+x)e^x-1\) 与 \(2x(x+2)e^x\)。第一项的减一来自先排除 \(J=2\)；若不先排除，就会丢失用于小场及积分的 \(u^2\) 因子。空间上则由

\[
\sum_pw_N(p)w_N(p+d)\le W_{2,N}
\]

得到 \(A_h\le W_{2,N}\chi_1(h)\)、\(B_h\le F_N(0)^2W_{2,N}v_h\)。所有原分母都在相同 law 内支付。

因此，对任意固定 \(U>0\)，取

\[
C_U=e^{U^2/2}(2+U^2/2),
\]

即可统一写为 SSS20：

\[
\boxed{
q_N(u)-q_{N,h}^{\rm sep}(u)
\le C_Uu^2\left[
\frac{\chi_1(h)}{\lambda_N}
+\frac{v_h}{W_{2,N}}\right],
\qquad0<u\le U.
}
\]

这已经是完整记录的加法误差估计；不需要先以 RSC 删除重复记录。RSC 对重复接触的更细、接触敏感估计继续保留，并未被这个一般 near-pair 上界替代。

## 3. 增长但微观的全记录分离半径

选择

\[
h_N=\lfloor\lambda_N^{1/6}\rfloor,\qquad C_G=\frac{256}{\pi^3}.
\]

仅用 \(G(0,d)\le1\) 和三维 site counting，

\[
\chi_1(h_N)\le v_{h_N}\le27\sqrt{\lambda_N}.
\]

同时原完整 Gaussian 源给出

\[
\frac{\lambda_N}{W_{2,N}}
=\frac{V_N}{W_{2,N}^2}
\le\frac{W_{1,N}^2}{W_{2,N}^2}\le C_G.
\]

SSS22–SSS23 因而得到

\[
\boxed{
0\le q_N(u)-q_{N,h_N}^{\rm sep}(u)
\le 27C_U(1+C_G)\frac{u^2}{\sqrt{\lambda_N}},
\qquad0<u\le U,
}
\]

\[
\boxed{
0\le\int_0^U
\bigl(q_N(u)-q_{N,h_N}^{\rm sep}(u)\bigr)\frac{du}{u}
\le\frac{27C_U(1+C_G)U^2}{2\sqrt{\lambda_N}}
\longrightarrow0.
}
\]

\(h_N\) 与 \(u\) 无关，故在同一尺度的场积分中可以固定它。全部积分下端由显式 \(u^2\) 支付；这是对原真实接触概率的积分，没有更换测度。

由于 \(\lambda_N\to\infty\)，分离半径沿全部实尺度满足 \(h_N\to\infty\)。但

\[
\lambda_N\le\frac{256}{\pi^{3/2}}N^3,\qquad
\frac{h_N}{N}
\le\left(\frac{256}{\pi^{3/2}}\right)^{1/6}N^{-1/2}
\longrightarrow0.
\]

因此本批支付的是晶格单位下的增长分离。它没有给出比例于 \(N\) 的固定宏观间隔，也没有给出临界幂律指数。无需假设 \(\lambda_N\) 单调；其沿全部实尺度发散已经足够。

这些差界使正的 bounded-field 接触幅度及正的 \(\int q_N\,du/u\) 幅度，在原事件与全记录分离子事件之间有相同的正性判定。**它尚未证明其中任何正幅度。** 对稀有接触，不能据加法趋零就断言分离比例趋一。由该界得到相对结论的一个充分输入是

\[
\frac{q_N(u_N)\sqrt{\lambda_N}}{u_N^2}\longrightarrow\infty,
\qquad0<u_N\le U.
\]

这不是本批证明的前提，也不是被断言为相对保留的必要条件。

## 4. 有界路径手术：完整正支撑保留与源测度比较

SSS 另行构造一个能控制根附近近邻源的有限路径核。先在有限自由 pair-Ising 图 \(H_0\) 上，取一条连接 \(r,z\) 的固定 simple path \(P\)，其边耦合 \(J_e>0\)。保留路径外的每个整数计数；在路径每条边上，按旧 parity 独立重采样：

- 旧 even 计数改为 odd-positive 计数，以 \(J_e^{2k+1}/((2k+1)!\sinh J_e)\) 为概率。
- 旧 odd 计数改为 strictly positive even 计数，以 \(J_e^{2k}/((2k)!(\cosh J_e-1))\)、\(k\ge1\) 为概率。

记该核为 \(K_P\)。它翻转路径 parity，得到

\[
\partial n'=\partial n\triangle\{r\}\triangle\{z\},\qquad
\operatorname{supp}_+(n')
=\operatorname{supp}_+(n)\cup P.
\]

每条原正边都保留，包括原正偶边；这不是逐边计数必须增加的断言。对共同 vacuum partition 归一化的有限源测度

\[
\mu_{H_0}^S=G_{H_0}(S)P_{H_0,0}^S,
\]

得到精确意义明确的测度支配

\[
\boxed{
(K_P)_*\mu_{H_0}^S
\le
\left(\prod_{e\in P}\coth(J_e/2)\right)
\mu_{H_0}^{S\triangle\{r\}\triangle\{z\}}.
}
\]

证明先固定路径外计数，再完整求和旧路径 magnitudes。even-to-odd 比值为 \(\coth J_e\)，odd-to-positive-even 比值为 \(\coth(J_e/2)\)，前者不超过后者。故成本不含原计数 \(n_e\) 的无界因子。此式比较的是 \(G(S)P^S\) 的有限测度，绝不能丢掉各自的 \(G(S)\) 后把它当成相同归一化的概率律比较。

原模型中取

\[
\kappa=\coth(\beta_c/2)>1.
\]

这里 \(\kappa\) 只表示每条手术边的成本；不是 DCR 的首场接触系数。有限路径成本成为 \(\kappa^{|P|}\)。

## 5. 原无限模型中的极限成本已支付

SSS7 首先固定有限 source set \(S\)、路径 \(P\) 和端点，再令自由外盒增加。已接受 CC §6 给出实际 fixed-source current 的有限坐标计数律及其局部 total-variation 收敛，相关固定源自旋因子也收敛。

对任意有界非负的输出 cylinder function，应用 \(K_P\) 后只依赖其原有限坐标与路径上的有限坐标，仍然有界。核转移概率不依赖外盒，故有限图测度支配先传到所有 cylinder events。两个极限都是有限测度，再以 monotone class 延拓到完整 countable-product sigma-field，得到

\[
\boxed{
(K_P)_*\bigl(G(S)P_0^S\bigr)
\le\kappa^{|P|}
G(S\triangle\{r\}\triangle\{z\})
P_0^{S\triangle\{r\}\triangle\{z\}}.
}
\]

因此后续对完整物理组件的非局部接触应用是已支付的测度结论，未把全局事件当成 weak cylinder limit 的连续事件。核本身只改有限多个计数，其支撑包含关系在同一实际无限 current 上逐样本成立。这里没有声称整个无限 current 的 total-variation 收敛，也没有替换成双 current 或未经证明的 support FKG。

RSC 的一次命中不等式在另一处提供现成输入：有限图先用额外 vacuum 做上界并 switching，固定有限连接 witness 后先过外盒，再增加 witnesses，才得到原 single-current 的

\[
G(T)P_0^T(y\in C_r)
\le G(r,y)G(T\triangle\{r\}\triangle\{y\}).
\]

核的全测度延拓与一次命中的有限 witness 次序各有明确用途，不能互相省略。所有源级数都在固定 \(N,u\) 的已构造 summable-field Palm law 中展开，之后用非负项的 Tonelli 和完整 Wick 上界支付收缩；没有 source 跟随外盒同时移动的极限交换。

## 6. 接触保持只用于全异记录

在 \(D^c\) 上，marked root \(r\) 恰出现一次，因此 \(r\notin A\)。另一个 occurrence \(z\ne r\) 满足 \(z\in A\)。把这个 occurrence 从 \(z\) 移至 \(r\)，并在连接路径上应用 \(K_P\)，则

\[
A'=(A\setminus\{z\})\cup\{r\}.
\]

新的根组件 \(C'_r\) 包含原根组件以及 \(r,z\)，所以

\[
|A'\cap C'_r|=|A\cap C'_r|
\ge|A\cap C_r|.
\]

原接触保持；原本分开的组件可能合并，不影响这个方向。即使 \(z\) 原本在别的组件，这个根到 \(z\) 的手术仍然成立。

全异条件不可擅自删除。主稿给出的三点路径中，根在中点 \(r\)，两条物理边都是计数一，residual occurrence 分别在 \(z,r,y\)。此时完整记录的根重复，原 residual 三奇点均在根组件。把 \(z\) 的 occurrence 移至 \(r\) 并翻转该边到正偶计数后，支撑虽保留，residual 奇源只剩 \(\{y\}\)，接触消失。这是关于该手术适用条件的有限 parity 障碍，没有否定原极限问题。

## 7. 根附近与接触组件内近邻源的更细成本

对固定 \(d\ne0\)，取从 \(r\) 到 \(r+d\) 的确定路径，长度为 \(|d|_1\)。令

\[
K_d=\sum_{i=2}^J1_{\{X_i=r+d\}}.
\]

SSS9 和 SSS12 分别得到

\[
\boxed{
E_{\widehat Q}[1_H1_{D^c}K_d]
\le\kappa^{|d|_1}
\frac{u^2e^{u^2/2}}{2W_{2,N}},
}
\]

\[
\boxed{
E_{\widehat Q}[J1_H1_{D^c}K_d]
\le\kappa^{|d|_1}
\frac{u^2(u^2+4)e^{u^2/2}}{2W_{2,N}}.
}
\]

这里根与所选 occurrence 的源权重仍是 \(w_N(r)w_N(r+d)\)，并未偷换成 \(w_N(r)^2\)，也没有使用不成立的逐点 Gaussian ratio 上界。选定 residual slot 后，\((J-1)!\) 正确变成 \((J-2)!\)。令 \(\ell=J-2\)，RSC 一次命中加 Wick 的完整收缩系数为

\[
\frac{\ell(\ell-1)!!}{2}F_N(r)^2V_N^{\ell/2-1}.
\]

全部偶 \(\ell\ge2\) 的级数是 \(a^2e^{u^2/2}/2\)。额外乘 \(J=\ell+2\) 后，其完整级数多出 \(u^2+4\)，而不是把 \(J\) 用某个固定数代替。最后

\[
\sum_rw_N(r)w_N(r+d)F_N(r)^2
\le F_N(0)^2W_{2,N}
\]

由 Gaussian \(\ell^2\) 平移比较支付。所以这些上界在固定有限路径长度上以 \(u^2N^{-3}\) 起始。

令

\[
\mathcal N_h^C=
\{\exists i<j:X_i,X_j\in C_r,\ |X_i-X_j|_1\le h\},\qquad
\Sigma_\kappa(h)=\sum_{0<|d|_1\le h}\kappa^{|d|_1}.
\]

根附近 union bound 不要求对方原先在接触组件内：

\[
\widehat Q(H\cap D^c,\ \exists i>1:0<|X_i-r|_1\le h)
\le\frac{u^2e^{u^2/2}}{2W_{2,N}}\Sigma_\kappa(h).
\]

进一步，对原接触组件内所有源对，

\[
\boxed{
\widehat Q(H\cap D^c\cap\mathcal N_h^C)
\le
\frac{u^2(u^2+4)e^{u^2/2}}{4W_{2,N}}\Sigma_\kappa(h).
}
\]

第二式使用固定 \(J\) 的完整 tuple 密度对称性：该证明把 mark 限定换到同一接触组件中的另一个源，从而保留 \(|S\cap C_r|-1\) 和接触。先数 ordered close pairs，再除以二；对可能成为新根的 \(J\) 个 slots 求和，正好需要上一式已经支付的 \(J\)-weighted 级数。没有把根换到无关组件后仍假定接触成立。它也没有以此推得完整记录组件外全部源对的相同 \(N^{-3}\) 上界。

## 8. 两个分离半径的用途不同

对任意固定

\[
0<c_{\log}<\frac{3}{\log\kappa},\qquad
h_N^{\log}=\lfloor c_{\log}\log N\rfloor,
\]

由 \(\Sigma_\kappa(h)\le(2h+1)^3\kappa^h\)，上述根／组件界均为

\[
O_{\beta_c,c_{\log},U}
\left(u^2(\log N)^3N^{-3+c_{\log}\log\kappa}\right)
=o_U(u^2),\qquad0<u\le U.
\]

与第十九批 RSC 的原实际碰撞剥离结合，就能在不消失幅度的研究中同时要求完整记录全异、接触组件内任意两个源位置相距大于 \(h_N^{\log}\)。RSC 的重复误差和这里的近邻误差分别支付；它们也都可积于 \(du/u\)。

| 半径 | 控制的实际子事件 | 误差机制 | 未取得的结论 |
| --- | --- | --- | --- |
| \(h_N=\lfloor\lambda_N^{1/6}\rfloor\) | 完整记录内每一对 occurrence，包括无关组件内的源 | 直接 all-count Wick，两类配对，\(O_U(u^2/\sqrt{\lambda_N})\) | 正幅度、比例于 \(N\) 的间隔、任意稀有接触的相对保留 |
| \(h_N^{\log}=\lfloor c_{\log}\log N\rfloor\) | 全异记录中的根附近源；或原接触组件内全部源对 | 保支撑手术的 \(\kappa^h\) 成本，从 \(N^{-3}\) 起始；mark 换位仅在接触组件内 | 用同一 \(N^{-3}\) 界控制无关组件内全部源对 |

这里只采用 \(\lambda_N\to\infty\)，并未额外采用其多项式下界，所以不宣称两个半径的一般大小排序。它们支付的事件及成本不同。可直接用于完整记录的分离结论是第一行；第二行保留与原接触组件几何更紧密、起始尺度更细的手术工具。

当前 CPG 下界为 \(c_Uu^2\lambda_N^{1/3}/V_N\)，它仍可趋零，且不能由这些加法差界推出相对 all-distinct 或相对 separated 保留率趋一。第十九批 DCR 的边界也不变：在一般有限图族中，弥散源与非高斯标量极限不足以强迫这项 single-current 接触。因此，本批把正接触这一充分路线的源几何整理清楚，没有把它升级为原非高斯性的必要条件。

## 9. 完整审查、真实接收与既有成果归属

SSS 主稿作者为 /root/repeated_sector_bounds。Lacia /root 提出了 bounded parity-resampling surgery、deformed-Gaussian contraction 和接触组件范围，并参与复核两个 Wick 配对系数；这些属于形成贡献，不能算本稿独立审查。

指定非作者审者 /root/distinct_contact_route 在作者冻结后完整阅读并独立重建 SSS1–SSS23，审票为非盲审、完整 PASS，无须数学修订。实际原作者已经全文阅读这份完整审票并在独立接收记录中接受全部结论及限制。当前打包者 /root/batch18_prepare 完整读过主稿、指定审票与真实作者接收；这次采用读取不另计独立数学审查。三份冻结文件按原字节采用。

| 文件 | 本批身份 | 版本与状态 |
| --- | --- | --- |
| [source-separation-surgery.md](../work/source-separation-surgery.md) | SSS1–SSS23 原作者主稿 | 24,519 bytes；完整指定非作者 PASS 后已实际接收 |
| [source-separation-review.md](../work/source-separation-review.md) | 指定非作者、非盲审完整审票 | 24,684 bytes；全部 SSS1–SSS23 PASS |
| [source-separation-acceptance.md](../work/source-separation-acceptance.md) | 真实原作者全文接收 | 2,471 bytes；非另一独审 |

三件套的精确 SHA256、Git blob、角色和来源范围收入 [source-20.json](../input/source-20.json)。主稿冻结时的历史 pending-review 状态句不改动；随后接受状态由完整审票、实际接收和外层索引记录。作者临时行政记录与 peer 原文缓存不作为新的研究成果归档。

既有 CTR 的实际完整标记律和 slot 对称性、CC 的 fixed-source 无限构造、OSG 的 formal-slot Wick 与 factorial 级数、RSC 的 one-hit 与 root-hit contraction 均保持原归属。peer 3.3.3 GHSC 仅提供已完整识别的 Gaussian 包络与全源和，不转移其四缺陷 prior；peer 3.3.4 OPRM 的经典 undivided one-hit 及固定 witness 来源经 RSC 保留，不转移其不同 pair prior 或高阶 root moments。CPG18 只提供同一原模型的 \(\lambda_N\) 发散；其可选 infrared 加强未成为本批前提。

新增加的是有界保支撑有限路径测度比较及其实际无限延拓、全异接触下的 displaced-root 收缩、接触组件内已支付 \(J\) 因子的换根计数，以及独立覆盖完整记录的两类 Wick near-pair 求和。旧 parity、Wick、Gaussian envelope 和已接受重复预算不重复计为新发现。所有 unit 地位平等，只按其假设、证明、读过的来源和审查身份使用结果；其他 unit 文件只读。

## 10. 原始目标保持 OPEN，下一缺口仍在不消失幅度与极限结构

[原始完整题面](../input/problem.md) 仍要求：在指定的三维临界自由无限态中，证明存在固定 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\)，使

\[
\Phi_{\varepsilon}(f)
=c\,\varepsilon^{3-\Delta_\sigma}
\sum_{x\in\mathbb Z^3}\sigma_xf(\varepsilon x)
\]

沿全部实 \(\varepsilon\downarrow0\)，不抽取子列地在 \(\mathcal S'(\mathbb R^3)\) 收敛到同一个实随机分布，并使每个阶数、每组实 Schwartz 函数的混合矩均收敛到该场的有限矩。这个实极限场须至少有一个实 Schwartz 评价非高斯，满足完整 scalar OS 公理，包括 regularity、Euclidean invariance、symmetry、reflection positivity 和 clustering。分离点的全部核要光滑，二点归一化为 \(|x-y|^{-2\Delta_\sigma}\)，并对所有有限像的 distinct tuples 满足完整 Möbius 协变，包括特殊共形变换。

本批证明已有或未来的正接触幅度可以在增长微观间隔的完整记录中寻找；并没有建立这种幅度。下一研究缺口是利用原三维模型的几何取得不消失的 single-current 多源连接，支付第十九批的额外 vacuum 连接成本，或构造另一项可独立证明非高斯幅度的实际响应。分离半径在连续尺度趋零，仍不足以替代原题要求的宏观 separated-kernel 控制。

即使日后支付非高斯幅度，固定纯幂、全部实网格的唯一场与全部混合矩极限、同一极限场的 OS／聚类和完整共形协变仍需各自完成。本批不捆绑仍在研究中的 CO1，也不把尚未冻结、指定审查和真实接收的新候选当作隐含前提。
