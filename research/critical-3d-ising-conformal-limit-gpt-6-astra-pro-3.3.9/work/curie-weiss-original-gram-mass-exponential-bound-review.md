# CGE：原 Curie–Weiss Gram 质量指数矩的完整指定审查

Unit **Ising 3.3.9**；2026-10-12 UTC。指定完整审者：**/root/repeated_sector_bounds**。数学作者：**/root/source_split_review**。本票为一张**非作者、非盲完整审查**，覆盖冻结 CGE-author-v1 的 CGE1–29、全部未编号证明、来源／形成／范围文字及作者 freeze，不是局部公式检查或包装回执。

审者在正式冻结身份交付前没有打开 CGE 主稿、作者 freeze 或其形成 checkpoint，也没有提供 CGE 公式、证明步骤或修补。两人此前仅互报研究方向、KH/RP/OGM 等旧来源的实际读深和避免重叠的范围；审者还发送了自己的已冻结 CIG 的限定摘要，CGE 作者明确报告该稿没有使用这个摘要形成证明。正式指定后，审者首次读取本票所绑定的 CGE 正文。审者是同 unit 的 APM、OGM、CBG、CIG 等结果作者，曾与本稿作者交换旧来源范围；root 同时审查审者的 CIG。这些合作关系如实披露，本票不称为与整条来源链无关系或盲审的复证。

## 1. 精确对象、实际全文阅读和结论

| 审查对象 | Bytes / LF / CR | SHA256 | Git blob |
| --- | ---: | --- | --- |
| curie-weiss-original-gram-mass-exponential-bound.md | 31,388 / 518 / 0 | cf753d42722a2f5c6416ca053a647cf4eee1b4633904de366786cc0fa954a726 | a06298faf4e068ee72e43cc67cc532f8966310bb |
| curie-weiss-original-gram-mass-exponential-bound-author-freeze.json | 18,660 / 286 / 0 | c05e36f72e26ebc995a80dfe0b9fa41fef820658f2352c235eff4a3fe42e4a95 | fed98664676d4ca0cfd1446a024ee729414c4cfa |

本人实际全文读取主稿 **1–180、181–360、361–518**，以及 freeze **1–150、151–286**。各段返回完整，没有未补回的截断。随后亲自全文读取直接 GMR 主稿／freeze／完整审票／实际作者接收和比较用 GCV 主稿，具体范围见第 12 节。作者或 root 的阅读不计为本审者的阅读。

**结论：PASS，覆盖 CGE1–29 及全部未编号论证和范围。没有必须修改项、数学修补或阻塞项。** 通过的内容严格是：

- 每个有限 canonical CW 实例中，真实完整 current 生成函数、连通系数、原一次 Gram 密度及一维质量边际的准确公式；
- 每个固定 \(0<\beta<1\) 下，原 \(\Pi_0\) 大小对的 TV 极限、全部固定正阶质量矩和每个 \(0\le\lambda<1\) 的实际指数矩收敛；
- 一条确定性选出的近临界有限实例族，其真实原质量 \(W\) 有 \(\sup E e^{W/2}\le5\)、Gamma 极限及显式平方尾，而旧充分源比至少为 \(62m\)。

这不是全部 \(N,\beta\) 同时的统一估计，也不是一般有限铁磁模型、正时间实际 Gram \(\mathcal L(t)\)、固定三维临界模型或原非 Gaussian 共形标度极限的证明。作者自读、旧 GMR 票、来源身份核验及本票未来采用不增加 CGE 的票数。

## 2. CGE1–4：真正有限适配实例和完整原 law

令每边 \(J=\beta/N\)，\(w_i=1\)，\(\chi_N=E M_N^2/N\)。交换对称性给
\[
 G=(1-r_N)I+r_N\mathbf1\mathbf1^{\mathsf T},
 \qquad \chi_N=1+(N-1)r_N,\qquad F_i=\chi_N.
\]
非负相关和协方差正性使 \(\chi_N\) 是 \(G\) 的最大特征值，其余特征值为 \(1-r_N\in[0,\chi_N]\)。因此原 canonical 率 \(q=1/\chi_N\) 在每个有限实例精确满足
\[
 qF_i=w_i=1,\qquad \|qG\|_{\mathrm{op}}=1,\qquad
 f=\sqrt{\chi_N}\mathbf1,\qquad Af=f.
\]
没有先取极限再修正观察率，也没有删掉任何正源或观察坐标。

本人从 factorial current 总权重建 CGE4。原端点概率为 \(G_{xk}/\chi_N\)，有源与真空 current 分别按
\(Z^{x\triangle k}=G_{xk}Z_N(\beta)\) 和
\(Z^\varnothing=Z_N(\beta)\) 归一化。因此整个原记录 \((x,n_1,n_2)\) 的权重恰为
\[
 \frac{\omega_J(n_1)\omega_J(n_2)}
      {\chi_N Z_N(\beta)^2}.
\]
当 \(x=k\) 时第一份奇源为空，但物理根和该端点扇区保留。所有偶数正计数、环、支路、第二份全域 vacuum 及根分量外的 current 都在。这个分母是 \(\Theta_N(\beta)=\chi_N Z_N(\beta)^2\)，不是 \(Z_N^2\) 或一个无端点偏置的真空分母。

CGE2 沿用 GMR/RP 的原响应
\[
 a_{kij}=2\sqrt{\chi_N}\,E_{Q_k}B_{C,ij},
 \quad T_0=\sum_{kij}a_{kij}^2,\quad
 \Pi_0(k,C,D)=\frac{4\chi_N}{T_0}Q_k(C)Q_k(D)
             \langle B_C,B_D\rangle.
\]
其中 \(g=\langle B_C,B_D\rangle\) 只出现一次。由
\(B_C(i,i)=q1_{\{i\in C\}}\) 及共同物理根，
\(g(C,D)\ge q^2>0\)。全部三元观察指标有序且包含重复，\(T_0>0\) 在每个 \(N\ge3,\beta>0\) 的实例成立。\(B_C\) 只使用对称性和逐项非负性，没有被假设为 PSD。质量始终是
\[
 W=S_C+S_D=q(|C|+|D|).
\]

## 3. CGE5–9：全部整数计数的真实指数支付

记 \(\mathcal L=\sum_e(n_{1,e}+n_{2,e})\)。在原记录的每项 factorial 权上乘 \(e^{s\mathcal L}\)，只把其耦合的数值变为 \(Je^s\)。对全部原端点与两 current 求和，分子精确为
\[
 \sum_x Z^{x\triangle k}(\beta e^s)Z^\varnothing(\beta e^s)
 =\chi_N(\beta e^s)Z_N(\beta e^s)^2.
\]
这验证 CGE5，有限 \(N,s\) 下不要求 \(\beta e^s<1\)。改变耦合只用于评价该生成函数的数值；最终 \(q,C,T_0,\Pi_0,W\) 都属于原 \(\beta\) 模型。

每个连通根分量至少有 \(|C|-1\) 条正边，每条正边在两色总整数计数中至少贡献一，分量外计数非负。所以
\[
 |C|\le1+\mathcal L,\qquad
 E_{Q_k}e^{s|C|}
 \le e^s\frac{\Theta_N(\beta e^s)}{\Theta_N(\beta)}
 \quad(s\ge0).
\]
这是完整联合分量的界，不是只计算 native 奇边或预先剥去 vacuum 的界。

对独立公平自旋及 \(Y_N=M_N/\sqrt N\)，本人重新核对所需配对计数。每个存留的 \(2j\)-元组都有至少一个相等标签配对，而每个配对有 \(N^j\) 个赋值，故
\(E Y_N^{2j}\le(2j-1)!!\)。恰有 \(j\) 个不同标签、各出现两次的元组只有一个兼容配对，给下界
\((2j-1)!!(N)_j/N^j\)。这里没有再乘或除一个 \(j!\)。

因此对 \(0\le b<1\) 和 \(j=0,1,2\)，正项级数有统一可和主控
\[
 \frac{(b/2)^r}{r!}(2r+2j-1)!!,
 \qquad
 A_{N,j}(b)\longrightarrow
 (2j-1)!!(1-b)^{-j-1/2}.
\]
该和等于辅助标准 Gaussian 的实际可积矩
\(E[Z^{2j}e^{bZ^2/2}]\)。这是可和支配过限，不是形式展开或先假设 CW Gaussian 极限。若 \(b_N\to b<1\)，固定 \(b_*<1\) 包住其尾段给同一支配，移动参数版本也成立。

有限 Hamiltonian 恒等式
\(\sum_{i<j}(b/N)\sigma_i\sigma_j=bY_N^2/2-b/2\)
给 CGE7 的全部因子：
\[
 Z_N(b)=e^{-b/2}A_{N,0}(b),\quad
 \chi_N=A_{N,1}/A_{N,0},\quad
 \Theta_N=e^{-b}A_{N,0}A_{N,1}.
\]
Jensen 给 \(Z_N\ge1\)，非负相关给 \(\chi_N\ge1\)。又 \(A_{N,0}\ge1\)，所以
\[
 1\le\chi_N(\beta)\le (1-\beta)^{-3/2}=C_\beta,
 \qquad
 E_{Q_k}e^{s|C|}
 \le \frac{e^s}{(1-\beta e^s)^2}
\]
在明确条件 \(\beta e^s<1\) 下对全部有限 \(N\ge3\) 成立。以上核实 CGE5–9，包含根分母和固定参数与有限实例的区别。

## 4. CGE10–13：连通系数、路径最低项与真实大小极限

固定每边耦合 \(J\)，对 \(m\) 点完整图按根的完整两色联合分量拆解。选其 \(\ell-1\) 个非根顶点有 \(\binom{m-1}{\ell-1}\) 种。跨分量边两色均为零，内部连通记录的总权为 \(\mathcal C_\ell(J)\)，外部两 current 均无奇源、总权为 \(\mathcal Z_{m-\ell}(J)^2\)。因此
\[
 \widehat\chi_m(J)\mathcal Z_m(J)^2
 =\sum_{\ell=1}^m\binom{m-1}{\ell-1}
        \mathcal C_\ell(J)\mathcal Z_{m-\ell}(J)^2.
\]
正性来自原非负 current 和；不是从递归减法臆断。端点 \(x\) 必在根分量内：两个不同奇源不能被分到不同联合分量；重复端点已是根。对固定根，这同时验证 CGE11 的准确大小律和“给定大小后在含根集合上均匀”。

补图保留原每边 \(\beta/N\)，其 effective CW 参数为 \(\beta(N-m)/N\)。没有把它重置为原 \(\beta\)，更没有改成新的观察率。\(n=0\) 使用 \(\mathcal Z_0=1\)，\(m=1\) 使用 \(\mathcal C_1=1\)，都在准确公式内。

本人独立重建 CGE12 的最低系数：

- 对 \(m>1\)，总计数的最小可能值是 \(m-1\)。
- 达到等号时，支持是一棵树且每条边总计数一；真空色的奇边子图在树上有空边界，只能为空。
- sourced 色因此占据整棵树。重复端点的空奇源不能出现于这个非空最低阶扇区；不同端点时只有两个奇度顶点。
- 非路径树至少有三个叶子，故此树必须是以 \(k,x\) 为端点的 Hamiltonian 路径。固定根起步的其余顶点排列数是 \((m-1)!\)，没有方向二倍因子。

所有端点扇区的 source parity 互不混淆；同一有源 current 只可能对应一个 \(x\)。有限边集的全两色 factorial 绝对和给解析支配。因此
\[
 \mathcal C_m(J)=(m-1)!J^{m-1}+O_m(J^m)
\]
对固定 \(m\) 严格成立。高阶项保留原偶计数、环、额外支路和重复端点，并没有把有限 \(N\) 的取样分量换成路径。

写 \(p=1-\beta\)。固定 \(m,\beta\) 后，
\(\binom{N-1}{m-1}\mathcal C_m(\beta/N)\to\beta^{m-1}\)，
\(\chi_N^{-1}\to p\)，而准确补图与全图 partition ratio 趋一。故
\[
 p_{N,\beta}(m)\to p\beta^{m-1}.
\]
极限的总概率为一，有限区间截断便给 TV 收敛。CGE9 是另一个真实指数主控；CGE13 没有仅用 TV 交换无界矩。这里全部限制“固定 \(m\)”和“固定 \(\beta<1\)”都必要且保留。

## 5. CGE14–17：全部重复标签和真实 Gram 密度

本人按零均值四阶 cumulant 定义核对全部三元观察类别：

| 观察三元组 | 原未加率 cumulant | 有序重数 |
| --- | --- | ---: |
| 三者相同 | \(-2\chi_N\) | \(N\) |
| 恰两者相同 | \(-2\chi_Nr_N\) | \(3N(N-1)\) |
| 三者全异 | \(\gamma_N\) | \(N(N-1)(N-2)\) |

重数相加恰为 \(N^3\)。对三个观察坐标求和等于 \(\kappa_N=\kappa_4(M_N)\)，于是
\[
 \gamma_N=
 \frac{\kappa_N/N+6\chi_N^2-4\chi_N}{(N-1)(N-2)}.
\]
每个 tensor 平方带 \(q^3=\chi_N^{-3}\)，故 CGE14 中 \(T_0\) 的三项以及首项 \(4N/\chi_N\) 完全正确。没有删去三重对角或将 \(M_N\) 再归一化。

把各 cumulant 除回原恒等式 \(2\sqrt{\chi_N}E B_C\)，得到 CGE15 的三类平均条目：根对角 \(q\)，其余重复类别 \(qr_N\)，三者全异 \(qd_N\)，其中 \(d_N=-\gamma_N/(2\chi_N)\ge0\)。后一个非负性来自已采用原 current 删除差，未使用一般高阶外场单调性。

对每对真实组件，所有非对角删域条目在 \([0,qr_N]\)，而对角内积就是 \(q^2|C\cap D|\)。所以
\[
 1\le H(C,D):=\frac{g(C,D)}{q^2}
 \le |C\cap D|+N(N-1)r_N^2.
\]
根对角给下界一。对原比较乘积 law
\(P_N=N^{-1}Q_k\otimes Q_k\) 平均，准确得到
\[
 D_N=E_{P_N}H
 =\frac{\chi_N T_0}{4N}
 =1+3(N-1)r_N^2+(N-1)(N-2)d_N^2.
\]
其中 \(3(N-1)\) 来自固定根的 \(N-1\) 个非根对角和 \(2(N-1)\) 个根行列条目。以真实 \(P_N\) 作参考，原 \(\Pi_0\) 的密度精确为 \(H/D_N\)。

固定 \(\beta\) 时 \(\chi_N\) 有界，\((N-1)r_N^2\to0\)。CGE8 的实际第四矩极限给 \(\kappa_N/N^2\to0\)，所以 \(N\gamma_N\to0\)，继而最后的 \(d_N^2\) 项也趋零。因此 \(D_N\to1\)。若 \(D_N>1\)，可严格写成
\[
 \Pi_0=D_N^{-1}P_N+
 (1-D_N^{-1})\,\frac{H-1}{D_N-1}P_N.
\]
第二项所乘的是概率密度；若 \(D_N=1\) 则两 law 相同。这给通常 supremum-over-events TV 下的
\(\|\Pi_0-P_N\|_{\mathrm{TV}}\le1-D_N^{-1}\to0\)。

这是同一有限样本空间上的准确密度比较。共同根和原 \(T_0\) 对角主项是证明核心，不能在比较前删掉。CGE16 的旧充分源比也精确为
\[
 \mathfrak R=248\sqrt{N\chi_N/T_0}
             =124\chi_N/\sqrt{D_N}.
\]
这里 \(u=248f\) 和这一费用的身份属于旧 GMR，非 CGE 新成果。

## 6. CGE18–20：原单侧大小边际的一维公式

固定 \(C\ni k\)、\(|C|=m\)，置 \(n=N-m\)。本人把
\(q^{-2}\langle B_C,E B_D\rangle\) 分成四个完整有序条目组：

| 条目组 | 对 \(\psi_N(m)\) 的贡献 |
| --- | --- |
| \(i=j=k\) | \(1\) |
| 非根已删对角 | \((m-1)r_N\) |
| 根的两向非对角行列 | \(2(N-1)r_N^2\) |
| 非根有序非对角 | \(d_N[(N-1)(N-2)r_N-n(n-1)r_n(J)]\) |

最后一组中，补图保留的有序对正好是 \(n(n-1)\)，其 correlation 是同一每边 \(J=\beta/N\) 的 \(r_n(J)\)。\(n=0,1\) 时这整个被乘项为零，无需为不存在的非对角定义一个伪 correlation。原 \(q\) 没有随补图改动。

这验证 CGE18。由于交换对称，\(\psi_N(m)\) 不依赖具体含根集合；再对 \(D\) 和根平均，得到
\[
 \Pi_0(|C|=m)=p_{N,\beta}(m)\psi_N(m)/D_N,\qquad
 \sum_m p_{N,\beta}(m)\psi_N(m)=D_N.
\]
因此 CGE20 的三阶与平方尾公式保留一次原 Gram 投影和正确的 \(\chi_N^3\)、\(\chi_N^2\) 质量因子。已闭合 GMR11–13 的双侧对称阈值比较给其对 \(W^3\) 有界性和 \(W^2\) UI 的准确接口。CGE没有把这个全有限精确表达式自动宣布为全部 \(N,\beta\) 的共同尾界，也没有使用补图 susceptibility 的未证凸性。

## 7. CGE21–22：支付真实密度后的有限指数界

固定 \(\beta<1\)，由 \(r_N=(\chi_N-1)/(N-1)\)，
\[
 K_N=N(N-1)r_N^2
 =\frac N{N-1}(\chi_N-1)^2
 \le2(C_\beta-1)^2=K_\beta.
\]
用 \(D_N\ge1\)、\(H\le |C|+K_N\)，在原同根乘积参考下精确支付密度：
\[
 E_{\Pi_0}e^{\lambda W}
 \le E_{Q_k}[(|C|+K_N)e^{a_N|C|}]
       E_{Q_k}e^{a_N|C|},\qquad a_N=\lambda/\chi_N.
\]
最后一次乘积分解仅作用于原同根的两个 \(Q_k\)，没有宣称 Gram 加权后组件独立。它们的大小 law 与根无关，所以对原均匀根平均无额外费用。

当 \(a_N<s<-\log\beta\) 时，最大化
\(xe^{-(s-a_N)x}\) 在 \(x\ge0\) 上给
\([e(s-a_N)]^{-1}\)。两处指数矩都用 CGE9 的参数 \(s\) 控制，即
\[
 E_{\Pi_0}e^{\lambda W}
 \le
 \left(K_\beta+\frac1{e(s-\lambda/\chi_N)}\right)
       \frac{e^{2s}}{(1-\beta e^s)^4}.
\]
这确认 CGE22 的常数、第四次幂和严格参数间隙。条件不满足的单个有限 \(N\) 不被纳入这条数值公式；它仍有 \(W\le2N/\chi_N\)，所以每个指数矩有限。正文明确保留这一有限初段的处理。

## 8. CGE23–25：固定参数的实际 UI 和全部矩过限

固定 \(\beta\)，写 \(p=1-\beta\)。对于 \(0\le\lambda<1\)，
\(\lambda p<-\log\beta\)；选择
\(\lambda p<a<s<-\log\beta\)，由 \(\lambda/\chi_N\to\lambda p\)，充分大的 \(N\) 有统一正间隙 \(s-a_N>s-a\)。CGE22 给该尾段一致界，余下有限多个 \(N\) 用有限支撑处理。因此
\(\sup_{N\ge3}E_{\Pi_0^{N,\beta}}e^{\lambda W}<\infty\)，但常数可依赖 \(\beta,\lambda\)。

大小对先在 \(P_N\) 下是 \(p_{N,\beta}^{\otimes2}\)，其与 geometric 乘积的 TV 误差至多两倍单侧误差。再加 CGE17 的真实密度误差，得到原 \(\Pi_0\) 大小对的 TV 极限。质量 \(W=(|C|+|D|)/\chi_N\) 的尺度随 \(N\) 变化，因此正文只主张其弱收敛，正确地没有声称这些变动格点质量 law 的 TV 收敛。

对指数函数必须另付 UI。对于 \(0<\lambda<1\)，先选 \(\lambda<\lambda'<1\)，用上述实际 bound 控制一个严格高于一的幂：
\[
 E(e^{\lambda W})^{1+\epsilon}
 =E e^{(1+\epsilon)\lambda W}\le C
 \quad\text{when }(1+\epsilon)\lambda<\lambda'.
\]
这证明 \(e^{\lambda W}\) 在原 \(\Pi_0\) 下 UI。对于每个实数 \(r>0\)，参数 \(1/2\) 的指数界和
\(\sup_{x>L}x^re^{-x/2}\to0\) 给真实 \(W^r\) 的 UI。不是由 TV 或同参数指数有界性单独推出无界函数期望收敛。

于是原指数矩极限是
\[
 F_\beta(\lambda)
 =\left(\frac{p e^{\lambda p}}
               {1-\beta e^{\lambda p}}\right)^2.
\]
因
\(e^{-\lambda p}-\beta\ge1-\lambda p-(1-p)=p(1-\lambda)>0\)，
\(F_\beta(\lambda)\le(1-\lambda)^{-2}\)，确认 CGE24。这个统一数值只约束固定 \(\beta\) 的极限，没有被倒推为全部有限 \(N,\beta\) 的共同界。

独立 \(\operatorname{Geom}_+(p)\) 的前三矩为
\[
 EG=p^{-1},\qquad EG^2=(1+\beta)p^{-2},\qquad
 EG^3=(1+4\beta+\beta^2)p^{-3}.
\]
因此
\[
 p^3E(G_1+G_2)^3
 =2(1+4\beta+\beta^2)+6(1+\beta)
 =8+14\beta+2\beta^2.
\]
UI 已在原密度下支付，故这确为 CGE25 的真实 Gram 三阶极限，而不是只在参考乘积 law 下的计算。

## 9. CGE26–29：确定性近临界族、指数期望和平方尾

对每个整数 \(m\ge2\)，先固定 \(\beta_m=1-1/m\)。此前各项固定参数收敛分别给下列性质的最终整数区间：大小对 TV 误差小于 \(1/m\)，\(|\chi_N-m|<1/m\)，真实 \(E e^{W/2}\) 与 \(F_{\beta_m}(1/2)\) 的差小于 \(1/m\)，以及旧 \(\mathfrak R\ge62m\)。最后一项用 \(\mathfrak R\to124m\)。

取这几个阈值的最大值并要求 \(N_m>N_{m-1}\)，得到先于任何样本选定的有限递增序列。没有依 current、组件或实际观测输出选维数。作者没有主张已付近临界统一速率或指定 \(N_m\) 的增长率；存在性的确定性对角选择足够且合法。

对 \(G_m\sim\operatorname{Geom}_+(1/m)\)，
\[
 P(G_m/m>x)=(1-1/m)^{\lfloor mx\rfloor}\to e^{-x}
 \quad(x\ge0).
\]
独立两份的和因此趋 \(\operatorname{Gamma}(2,1)\)。CGE26 的真实大小对 TV 控制和 \(\chi_{N_m}/m\to1\) 把这一极限传回原质量 \(W_m\)，验证 CGE27。共同根、可能的其它交叠和所有重复 tensor 条目始终在有限原 law 内。

由于 \(F_{\beta_m}(1/2)\le4\)，CGE26 中**实际指数期望接近**这条条件直接给
\[
 E_{\Pi_0^{(m)}}e^{W_m/2}<4+1/m\le4.5<5.
\]
此外 \(F_{\beta_m}(1/2)\to4\)，再由实际期望误差趋零得到
\(E_{\Pi_0^{(m)}}e^{W_m/2}\to4\)。这一步依靠明示的期望条件，不是仅由弱收敛和同参数有界指数矩推得。

统一指数界使每个固定 \(r>0\) 的 \(W_m^r\) UI；结合 Gamma 弱极限，
\[
 E W_m^r\to\int_0^\infty x^{r+1}e^{-x}\,dx
 =\Gamma(r+2).
\]
特别地三阶矩趋 \(24\)，同时旧 \(\mathfrak R\ge62m\to\infty\)。对于 \(L\ge4\)，函数 \(x^2e^{-x/2}\) 在 \(x\ge L\) 非增，故
\[
 \sup_m E[W_m^2\,1_{\{W_m>L\}}]
 \le L^2e^{-L/2}\sup_m E e^{W_m/2}
 \le5L^2e^{-L/2}\to0.
\]
每侧质量不超过 \(W_m\)，所以其平方尾也被同一界控制。这核实 CGE28–29 的全部严格实阶、指数和尾断言。

作者没有从该选择推断 \(\lambda>1/2\) 上的指数 UI，也没有将 \(\lambda=1\) 宣布为 sharp 阈值。旧 WPT 的路径根律阈值与这里原 Gram law 的 Gamma 极限不同，未发生换律。

## 10. CGE 的增量和不能反推的内容

旧 GMR 已证明一个充分源比可以无界，但明确没有证明真实 Gram 第三矩发散或平方质量非 UI。CGE26–29 选择同一类严格 finite canonical 实例，同时支付真实质量指数矩，并保持该充分源比的发散。因此它确实堵住“由旧充分上界发散推出真实矩坏行为”的推理。

CGE5–6 的 total-count ratio 和 CGE18–20 的精确质量边际对每个有限实例成立；CGE22 的数值界保留明确间隙条件；CGE23–25 是固定 \(\beta\) 的 theorem；CGE26–29 是从其确定性对角选出的子族。以上层级不能合并成全部参数的统一指数定理。

本稿没有控制一般有限图的原 \(\Pi_0\) 三阶矩、平方 UI 或指数矩。它没有估计正时间同一实际输出下的
\(E_{\Pi_0}E_{P_t}R_C^2R_D^2\)，也没有控制 moving posterior tensor。完整图增长的度数和 \(\beta/N\) 耦合不能迁移成固定最近邻三维临界 Gaussian 源的原无穷体积、原 \(\lambda_R\) 或 all-real-Schwartz 结论。原非 Gaussian 共形标度极限继续 **OPEN**。

## 11. 完整覆盖与所需修订

| CGE 范围 | 本票核查的位置与对象 |
| --- | --- |
| 1–4 | 第 2 节：全正原源／率、每点适配、谱等号、全部原 current 和原根分母。 |
| 5–9 | 第 3 节：总整数计数、真实生成函数、有限支配和固定参数矩。 |
| 10–13 | 第 4 节：精确连通递归、完整补图、最低 Hamiltonian-path 重数与 TV。 |
| 14–17 | 第 5 节：全部观察重复、原 \(T_0\)、正根对角和准确 \(H/D_N\) 密度。 |
| 18–20 | 第 6 节：全部有序条目的 \(\psi_N\)、原单侧边际与投影尾。 |
| 21–25 | 第 7–8 节：保留真实密度的指数支付、更高参数 UI、全实正阶矩和极限常数。 |
| 26–29 | 第 9 节：确定性维数选择、实际指数期望条件、Gamma 极限、平方尾和旧费用发散。 |
| 全部未编号证明、§8–9 和 freeze | 本票逐段读取，有限／固定参数／选择族边界、来源与真实形成角色全部保留。 |

**Required revisions：0。数学 blocker：0。已实施或要求的候选正文修补：0。** 审者没有重写公式、补造前提或默默缩窄一个原本过强的 theorem。本文对 TV 使用通常事件 supremum 约定；正文的实际概率推前和密度比较在该标准约定下成立。这只是明确本票所用记号，不是修补请求。

## 12. 本审者的来源阅读和身份核对范围

下列是本人实际完成的阅读，不是 CGE 作者、root 或旧审者的阅读借用：

| 来源对象 | 本人实际范围 | 本次用途 |
| --- | --- | --- |
| GMR main，371 LF | 完整 1–190、191–371 | 核原 current／Gram 及 GMR11–13 接口；独立重建 operative CW 重复标签与正项极限。 |
| GMR author freeze，339 LF | 完整 1–175、176–339 | 核实际来源、历史角色和 guard 对象范围。 |
| GMR complete review，284 LF | 完整 1–145、146–284 | 核已闭合直接前提的完整票及其明确边界；不作第二张 GMR 票。 |
| GMR actual acceptance，81 LF | 完整 1–81 | 核作者实际接收的精确对象与范围；不移用其作者的祖先阅读。 |
| GCV main，236 LF | 完整 1–120、121–236 | 核旧 CW spin 方法和不同 colored-FK law 的先行归属；不采用其外部随机图证明。 |
| RP main／review | 先前 TCP/CBG 的个人完整阅读保持；CIG 形成时另读主稿 68–136 | 与本次独立重建的原 Gram 和密度合同一致；未新增 RP 票。 |
| KH main／review | 先前 APM 去重中的个人完整阅读保持；CIG 形成时另读 main 175–283 | 保留质量与逐 pair 后验核的区别。当前 CGE 所列 KH cache 只核同 blob 身份，不冒称新全文阅读。 |

GMR 四件的当前精确身份为：

| 对象 | Bytes / LF / CR | SHA256 | Git blob |
| --- | ---: | --- | --- |
| original-gram-mass-transfer-and-source-ratio.md | 24,101 / 371 / 0 | 7cca44f2d04f41cdefb1d3133806b16c6c10228eeb9381c32a81225e616aff7e | 6006694882a25fe14d5e4143d47b60e77251f276 |
| original-gram-mass-transfer-and-source-ratio-author-freeze.json | 18,660 / 339 / 0 | b71158d05ba3e57d3811290ff9b1c27705d0a12c0f75cbfa3bb31a4683439a4f | bfdddba3e47adf2f25dddfeeb1384be9b5d923f7 |
| original-gram-mass-transfer-and-source-ratio-review.md | 19,617 / 284 / 0 | ae3cb85eb53adfcdfb2fbce813851305787bcbcd9e4fd7a655fb367df1124e30 | 6c9b903ba4eeb867b60e7527fcd7fc85bc71b346 |
| original-gram-mass-transfer-and-source-ratio-acceptance.md | 8,678 / 81 / 0 | 0d048109550e12bd078910dc9d5a029ef66d9cb099177d0b9188729e6cf6f613 | 3d25d12f4d2badbeaca37f856d0691d195be9882 |

GCV 的逐字节 cache 是 gram-mass-reference-curie-weiss-colored-gap.md，22,626 B / 236 LF / 0 CR，SHA256 92dbc0c1068422b86f88f540e52ef34f979054deddf0e798526b896ec59272b2，Git blob 0c4761b4d7522d223a55bf22239ac72d1452e5c8。它的 \(q\) 是两物理 replica 的 overlap，不是本稿观察率 \(q_i\)；其外部 Erdős–Rényi theorem 和 CFK 组件 law 没有被引入 CGE。本人没有在本票新读 GCV 的完整审票／接收或其外部随机图来源，本次全读主稿只用于确认比较范围和归属，不是对其全链的新独审。

GMR 的 QFM／ALB 前提按已经闭合的直接输入范围采用。本票没有重开全部祖先证明，也没有为 QFM、ALB、GMR 另加票。CGE 新的 current 计数、大小渐近、原 Gram 密度和指数 UI 在上文均已从明确有限式重建；一般 CJN、HM 高阶场导数或五内边收缩没有进入这个推导。

CGE 对旧 GM/HM/DC 一二阶结果保留其明示前提，没有把这些旧结论重算为新发现。本票未新读其完整正文／审票／接受，只核 CGE 和已全读 GMR 链中对其使用的限定语。WPT 及 NSM/QFM guard 对象、旧 dedup note、标题 inventory 和未冻旧探索也只作身份／范围核对，不是本票新增全文阅读。MCE 正文没有被本审者打开或采用；来源线索的存在不是一项已付数学输入，也不支持排除全库其它先行成果。

本人递归核对 CGE freeze 与其 GMR 直接 ledger 实际绑定的条目，共 **33 个唯一文件路径**，其 bytes/LF/CR、SHA256、Git blob 均匹配；该总数包含身份 ledger、自身主稿和只作 guard 的对象，不能被解释成 33 篇全文审查。此身份核对完成于 2026-10-12 15:49:23 UTC 前。候选和所有旧冻结对象未被编辑。

## 13. 执行、最终票面和实际作者接收

数学审查为有限解析重建、手工计数和明确的支配／UI 过限。没有运行模拟、枚举、数值矩积分、CAS 或数学 checker，也未执行收到的数学程序。Python 只用于读取文本身份、计数和 JSON/hash 核对。没有新子代理参与本票，没有修改候选、peer、repo snapshot 或 remote。

**本票最终数学判断为完整 PASS：一张指定非作者、非盲 CGE 票；0 required、0 blocker、0 mathematical repair。** 作者本人须亲自全文读完这份精确最终审票后，另写实际接受或异议记录；不能用该句、摘要或身份核验代替全文读取。审者将在交付前实际全文自读本票，并把最终 bytes/LF/CR、SHA256、Git blob 另行交付；这句不预先声称一个尚未完成的回读。
