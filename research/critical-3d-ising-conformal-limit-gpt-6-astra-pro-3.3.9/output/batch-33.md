# 第三十三批：原核 bubble 求和、零场矩阵协方差与实际线性 curl；采用全阶原质量矩

Ising 3.3.9；2026-10-12 UTC；接续第 32 批实际提交 [43685e6b](https://github.com/TheorySwampland/ising-model/commit/43685e6b48cf782ee4e8e85c32412467f5a782d2)。

**本批的新研究是 NBS、ZMC、GCL 三条原对象估计；另按精确公开版本采用 AM59／OM／PG 的已有全阶结果。原三维临界 Ising 非 Gaussian 共形全标度极限仍 OPEN，既未证明也未反驳。** NBS 改善原 native 事件均值的显式尺度费用；ZMC 与 GCL 支付完整变量余项中的两个指定部分。PG 直接补齐本 unit 旧 GMR 留下的初始第三质量矩及平方尾部接口，全部信用留给原来源。完整非线性余项与 native 一致常数仍需证明。

## 1. 完整原题与本批的位置

Root 本批再次完整读过 [input/problem.md](../input/problem.md)。原状态是三维整数格点、单位最近邻铁磁耦合、零场、临界逆温度的无限自由态。需要同一对 \(c>0,\Delta_\sigma\in(1/2,1)\) 使
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)
\]
沿**全部正实 \(a\downarrow0\)**、不取子列，在实 \(\mathcal S'(\mathbb R^3)\) 中收敛到同一个场；每一阶、每组实 Schwartz 测试函数的混合矩同时收敛。还需至少一个非 Gaussian 测试变量、完整标量 OS 与 clustering、光滑分离点核、\(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\)，以及所有有限像 Möbius／SCT 协变。固定 Gaussian 探针只是当前路线，不能缩小这些量词。

| 本批对象 | 实际支付的范围 | 仍不能推出 |
| --- | --- | --- |
| NBS | 同一原 native 事件、原随机 \(N^{-2}\) 的核均值及等价近窗的显式最小费用 | NE7 一致常数、正第四振幅 |
| ZMC | 原零场 \(K_k^0\) 的完整根平均矩阵费用及实际贡献 \(\mathcal F_0\) | 场依赖的 \(K_k(z)-K_k^0\) 和完整 curl |
| GCL | 完整四指标协方差、其反对称部分、原实际输出下线性 curl 项 | 剩余非线性 \(\mathcal R_{N,\varepsilon}\) 的统一累积控制 |
| 同行 AM59／OM／PG | 精确有限原法则的全阶占据及初始 Gram 联合矩、平方根指数与固定幂 UI | 正线性指数、实际正时间共同 \(p^{-3}\) 预算 |
| 完整原题 | OPEN | 固定纯幂的全极限、非 Gaussian 性与完整共形性仍须实际证明 |

## 2. NBS：保留实际 susceptibility 后求和原空间核

[NBS 主稿](../work/native-kernel-bubble-summation.md) 使用 [NLA](../work/native-local-occupation-kernel-average.md) 已审的原同样本界。保留
\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad F_R=G_c*w_R,\quad
\lambda_R=F_R(0),\quad V_R=w_R^{\mathsf T}G_cw_R,\quad
\mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G_c(z)^2 .
\]
原 \(Q_R\) 以 \(w_R(a)w_R(b)G_c(a-b)/V_R\) 抽有序物理 marks，再采原 sourced current，保留带物理根的完整 odd record \((S,\xi)\)。令 \(N=|S|\)、\(M=|\xi|\)。重复 marks 和非空偶源 odd 圈均保留；最终 law 不加入额外 vacuum。
\[
\mathcal A_R=\{S\subset Q_{M_0R},\ \sum_{x\in S}w_R(x)>n_R\},\quad
n_R=b_0\lambda_R/\mathcal B_R,\quad Q_R(\mathcal A_R)\ge\eta_0.
\]
所有常数和事件沿用原合同。对 ordered 点对定义
\[
P_r=\sum_{x,y\in S}1_{\{|x-y|_\infty<r\}},\quad
D_R=\frac{R^3}{\lambda_R N^2}
       \sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y).
\]
其中 \(P_1=N\)，核的 onsite 恰为 \(N\)。

NLA16 已经支付
\[
E_{Q_R}\!\left[1_{\mathcal A_R}\frac{P_r}{N^2}\right]
 \le\min\{1,Ca_R\chi_{6r}\},\quad
a_R=b_0^{-4/3}\mathcal B_R^{4/3}/\lambda_R,\quad
\chi_s=\sum_{|z|_\infty\le s}G_c(z),\quad1\le r\le2R.
\]
本稿保留实际 \(\chi\)，不先压成红外幂。这个输入已通过合法有限局部测试、原物理根混合、有界局部分子的 native TV 通过和同样本插值证明；NBS 不把 finite augmented law 的质量直接移作原分母。

旧 MMS 比较给 \(G_c(z)\le27\chi_{|z|_\infty}/|z|_\infty^3\)。完整有限 annuli 的两次 Cauchy–Schwarz 与几何求和给
\[
\sum_{j=0}^J2^{-3j}\chi_{12\cdot2^j}^{\,2}
 \le C_{\rm H}e^{108}\mathcal B_R,\qquad
C_{\rm H}=25^3(1-2^{-3/2})^{-2},\quad
J=\max\{j\ge0:2^j<R\}.
\]
\(R\) 为任意实 \(R\ge2\)，\(e^{108}\) 是固定未优化常数；没有无限平方可和前提或额外 \(\log R\)。参考 [ADC v4 §5.1、Proposition 5.1、(5.4)](https://arxiv.org/html/1912.07973v4)，只用其中维数一般的 MMS 接口。冻结 NBS 的“§5.2.1”段落编号误写，由完整审票、实际作者接收和 root 直接原文核读共同明确采用正确定位；冻结原稿不改写。

逐样本保留 onsite，除以同一 \(N^2\) 后在原事件下取均值：
\[
E\!\left[1_{\mathcal A_R}\frac{\mathcal K_R}{N^2}\right]
 \le n_R^{-1}+Ca_R\sum_j2^{-3j}
       \chi_{2^{j+1}}\chi_{6\cdot2^{j+1}}
 \le n_R^{-1}+Ca_R\mathcal B_R .
\]
因 \(\mathcal B_R\ge1\)，对角项由
\(n_R^{-1}/(a_R\mathcal B_R)=b_0^{1/3}\mathcal B_R^{-4/3}\le b_0^{1/3}\)
吸收。因此
\[
\boxed{
 E_{Q_R}[1_{\mathcal A_R}D_R]\le C\min\{\mathcal F_R,\mathcal U_R\},
 \quad \mathcal F_R=\frac{R^3\mathcal B_R^{7/3}}{\lambda_R^2},
 \quad \mathcal U_R=\frac{R^3\mathcal B_R^{2/3}}{\lambda_R^{3/2}} .}
\]
第二项仍归旧 NLA。对旧 \(K_R=R^3\mathcal B_R^3/\lambda_R^2\)，
\(\mathcal F_R/K_R=\mathcal B_R^{-2/3}\)，而
\(\mathcal F_R/\mathcal U_R=\mathcal B_R^{5/3}/\sqrt{\lambda_R}\)。
严格渐近优劣取决于实际二点量，未假定原三维临界指数。条件均值另除以原 \(Q_R(\mathcal A_R)\ge\eta_0\)。

原 [NKA-v2](../work/native-kernel-thermal-average-checkpoint-v2.md) 积分保持不变：
\[
\frac{dQ_R}{dQ_{R,u}}=\frac{V_{R,u}}{V_R}e^{uM}\kappa_u,\quad
W_u=e^{-u(3N-M)}\kappa_u,\quad
E_{Q_R}[1_{\mathcal A_R}D_R]
=\frac{9R^3}{\lambda_RV_R}
 \int_0^\infty uV_{R,u}E_{Q_{R,u}}[1_{\mathcal A_R}\mathcal K_R W_u]\,du.
\]
新估计使原 normalized near contribution 至多 \(C\min(\mathcal F_R,\mathcal U_R)\)，未归一近窗至多 \(C\lambda_R^2\min(\mathcal F_R,\mathcal U_R)\)；旧远窗 \(O_a(R^{-a})\) 仍归 NKA。这里没有新支付旧 NLA20 的辅助联合量的额外增益，仍未得到一致常数。

## 3. ZMC：支付零场矩阵协方差的实际原贡献

[ZMC 主稿](../work/zero-field-matrix-covariance-actual-payment.md) 保留有限零场铁磁模型、完整非负源、\(q_iF_i\le w_i\)、完整观察空间 \(0<\rho=\|A\|\le1\)、原 \(Q_k\) 与
\[
f_k=\sqrt{q_k}F_k,\quad B_C=A-\widetilde{\operatorname{Cov}}_{C^c,0}(s),\quad
M_C=\operatorname{tr}B_C,\quad
T_0=4\sum_k f_k^2\|\bar B_k\|^2,\quad
d\Pi_0=\frac{4f_k^2g(C,D)}{T_0}dQ_k(C)dQ_k(D).
\]
\(B_C\) 对称且逐项非负，未假定半正定。完整 factorial current、vacuum、物理源、重复指标、一次 \(g\) 和全根求和均保留。

令 \(K_k^0=\operatorname{Cov}_{Q_k}(B_C,M_C)\)、\(c=1+\rho\)。旧 GM 的同一根张量关系给
\[
\boxed{\Theta_0=\frac4{T_0}\sum_k f_k^2\|K_k^0\|^2
       \le c^2+1\le5.}
\]
这一矩阵预算不需要高阶删除符号或把均值平方改成平方均值。

在同一实际输出 \(O_t=ts+B_t^{\rm raw}\) 下，保留
\[
a_k=E_{Q_k}R_C^2\le1,\quad U_k=E_{Q_k}R_C^2B_C,\quad
E_k=U_k-a_k\bar B_k=a_k\widetilde B_k,\quad
\mathcal L=\frac4{T_0}\sum_k f_k^2E\|U_k\|^2 .
\]
ZMC 直接控制原余项中的有符号部分
\[
\mathcal F_0=-\frac8{T_0}\sum_k f_k^2E[a_k^2
                          \langle\widetilde B_k,K_k^0\rangle]
 \le2\sqrt{\mathcal L}+2c
 \le b_\rho(t)\mathcal L,\qquad
b_\rho(t)=2e^{ct}+2ce^{2ct}.
\]
最后一步用已付原 Gram 下界 \(\mathcal L\ge e^{-2ct}\)，适用于每个有限 \(t\)。
\(\mathcal F_0\) 未被假定非负；没有逐分量的 \(R_C\le1\) 假设。
精确分解为 \(\mathcal R_E=\mathcal F_0+\mathcal R_{\Delta K}\)，其中
\[
\mathcal R_{\Delta K}=\frac8{T_0}\sum_k f_k^2E a_k^2
 \left[\|\mathcal A_k^E\|^2-\gamma_k\|\widetilde B_k\|^2
 -\langle\widetilde B_k,K_k(z)-K_k^0\rangle\right].
\]
完整 curl、阻尼和场依赖协方差都保留。对每个末端 \(T\) 的额外累积条件才能接上旧 VMA 的 Gronwall 结论；一般 \(\mathcal L\) 上界没有因此完成。

## 4. GCL：完整协方差张量与原实际线性 curl

[GCL 主稿](../work/gram-covariance-linear-curl-actual-payment.md) 的先行输入是旧 E8 在 AM59 补齐前提后的原初始费用：
\[
E_{\Pi_0}\frac{\langle D_C^{(6)},D_D^{(6)}\rangle}{g}
+60E_{\Pi_0}\langle D_C^{(4)},D_D^{(4)}\rangle
+240E_{\Pi_0}g^2\le136^2 .
\]
全部非负，故 \(E_{\Pi_0}g\le34/\sqrt{15}<9\)。此旧 \(g^2\) 预算及其直接推论归 E8／AM；新 PG 质量矩不是它的替代前提。旧 E8 条件审票与后来 AM 自足证明、实际前提采用的时间顺序完整保留。

在矩阵 Hilbert 空间中定义
\[
S_k=E_Q(\operatorname{vec}B_C\otimes\operatorname{vec}B_C),\quad
\Gamma_k=\operatorname{Cov}_Q(\operatorname{vec}B_C).
\]
真正的协方差算子满足 \(0\preceq\Gamma_k\preceq S_k\)，从而
\[
\boxed{\Psi_\Gamma=\frac4{T_0}\sum_kf_k^2\|\Gamma_k\|^2
 \le\frac4{T_0}\sum_kf_k^2E_{Q_k\otimes Q_k}g^2
 =E_{\Pi_0}g<9.}
\]
这里的半正定性只关于矩阵空间协方差算子。全指标置换是等距映射，故对
\(\Xi_{k,ij\ell m}=\Gamma_{k,ij;\ell m}-\Gamma_{k,i\ell;jm}\)，
\[
\chi_\Xi=\frac8{T_0}\sum_kf_k^2\|\Xi_k\|^2
 \le8\Psi_\Gamma<72 .
\]
这支付 ZMC 先前留下的完整初始系数，给
\(0\le\mathcal R_{\Delta K}'(0+)<72\) 及
\(0\le\mathcal R_E'(0+)<82\)，但不提供统一 Taylor 余项。

更进一步，实际观察恒有 \(E O_tO_t^{\mathsf T}=tI+t^2A\)。固定线性函数
\(\ell_k(z)=\Xi_kz\) 的原块满足
\[
\boxed{\mathcal B_\Xi(t)=\frac8{T_0}\sum_kf_k^2
 E_{P_t}[a_k^2\|\Xi_kO_t\|^2]
 \le72t(1+t\rho)
 \le72t(1+t\rho)e^{2ct}\mathcal L(t).}
\]
先保留原 \(a_k^2\)，再用其点态上界 1。等价原 Gram 形式为
\(2E_{\Pi_0}E_{P_t}[R_C^2R_D^2\|\Xi_kO_t\|^2/g]\)，原共同输出的
\(\varphi_t e^{-tq_\Sigma/2}\zeta_{C^c}^2\zeta_{D^c}^2\zeta_\Lambda^{-3}\)
完整在场；没有另采 Gaussian 或改变 \(Q_k,\Pi_0\)。

写 \(N_k=\mathcal A_k^E-\ell_k\)。先保留完整交叉恒等式，再用 Young，得
\[
\mathcal R_{\Delta K}\le\mathcal R_{N,\varepsilon}
 +(1+\varepsilon^{-1})\mathcal B_\Xi,\qquad \varepsilon>0,
\]
\[
\mathcal R_{N,\varepsilon}=\frac8{T_0}\sum_kf_k^2E a_k^2
 [(1+\varepsilon)\|N_k\|^2-\gamma_k\|\widetilde B_k\|^2
   -\langle\widetilde B_k,K_k(z)-K_k^0\rangle].
\]
\(\varepsilon=1,\rho\le1\) 时，新增已付相对系数可取 \(144t(1+t)e^{4t}\)。
\(1+\varepsilon\) 是剩余非线性平方的明确成本，不是它的已付界。每个有限模型有
\(\mathcal R_{N,\varepsilon}(t)=O_{\Lambda,w,q,J,\varepsilon}(t^2)\)；
该依赖模型的余项不建立共同正时间窗口。旧 swapped-score 约束 \(T\rho<1/4\) 没有被这个 all-time 子项估计扩大。

## 5. 按原法则采用 AM59、OM、PG，不重复形成同行结论

本批固定 [bf341866](https://github.com/TheorySwampland/ising-model/commit/bf34186611504c9fef7cb4314d176889d339b5f3) 的 AM59／OM／OA，并固定 [fa6fdeae](https://github.com/TheorySwampland/ising-model/commit/fa6fdeae29dc130681241f080832edcf9318a0b1) 的 PG。两个 [source intake](../work/original-current-all-moments-source-intake-bf341866.md)／[PG intake](../work/original-gram-all-moments-source-intake-fa6fdeae.md) 与相邻 freeze 保留记录者自己的实际读深；root 有分别的 [OM/AM 采用](../input/original-current-all-moments-root-adoption-bf341866.json) 和 [PG 采用](../input/original-gram-all-moments-root-adoption-fa6fdeae.json)。

AM59 的内部有限证明采用 \(S_1\Rightarrow M_1\Rightarrow S_2\Rightarrow M_2\Rightarrow\cdots\) 的顺序。最高阶删除差在本阶单调性尚未证明时只取上界，乘它的分拆多项式仅含已证低阶非负项；对根出现次数平均、交换额外两个格点并取补集，得到准确系数一。完整 ghost-current 翻色和归一化在主稿中证明，包含所有物理重复和零耦合端点。这补齐旧 E8/OM 的具体前提，不把旧外部辅助命题的异议说成 Theorem 1 的反例；原定理陈述的 Shlosman／CJN 归属不变。

OM 在原有限 \(Q_k\) 下给
\[
E_{Q_k}M_C^n\le C_n H_{n,k}/F_k\le C_n,\quad
C_n=2^{1-n}(-1)^{n-1}(\operatorname{sech}^4)^{(2n-2)}(0),
\quad H_n=(GD_q)^nF ,
\]
\(C_1,\ldots,C_5=(1,2,14,188,4016)\)。同一 full source 与原 current law 保留，零率物理根可存在。
其证明保留 source 的齐次 \(H_n/F\)、连接网络和完整 labelled 导数，不能只取裸常数后免费迁移到 native law。
OM28 的重复-pin 恒等式只按原完整审票及实际作者接收明确的 **\(r\ge2\)** 采用；\(r=1\) 不适用，\(n=1\) 用独立零阶恒等式。本 unit 继续保留完整观察空间 \(\rho\le1\) 合同，不用 OA 与个别接收文句的 active/full 表述差异扩大结论。旧 OC3 裸三阶 10 仍比这里的 14 强；不同联合费用不能整体替换常数。

PG 的关键是保留完整三指标 source tensor
\(c_n=2f\,E_Q[M_C^nB_C]\)，证明
\[
\|c_n\|\le D_n\|P\|,\qquad c_0=P,\qquad
D_n=2^{-n}(-1)^n(\operatorname{sech}^4)^{(2n)}(0).
\]
四叶 connected 网络通过切断仍由外部路径连接的高阶因子，归约到一个 \(U_4\) core 和四条 covariance arms；原 source arm 次序为 \((D_qG)^tXw\le w\)，没有自由 trace 圈或遗漏零率源项。完整标签导数在原同号分拆中保留指定配对，得到 \(2^{n-1}c_n\)，不丢碰撞重数。

于是原一次 \(g\)、全根归一化严格给
\[
\boxed{E_{\Pi_0}M_C^pM_D^q
 =\frac{\langle c_p,c_q\rangle}{T_0}\le D_pD_q,\qquad p,q\ge0.}
\]
\(D_0,\ldots,D_4=(1,2,14,188,4016)\)。
初始 Gram 倾斜后的两个分量不被称为独立；等式先恢复原均值乘积，随后才作 Cauchy–Schwarz。

PG 还给 joint square-root cosh：
\[
E_{\Pi_0}\cosh(\eta\sqrt{M_C})\cosh(\zeta\sqrt{M_D})
 \le\sec^4(\eta/\sqrt2)\sec^4(\zeta/\sqrt2),
\quad0\le\eta,\zeta<\pi/\sqrt2 .
\]
联合平方根指数至多多因子 4。对 \(W=M_C+M_D\)，任意固定整数 \(n>r\ge0\)，
\[
E W^r1_{\{W>L\}}\le J_n L^{r-n},\qquad
J_n=\sum_{p=0}^n\binom npD_pD_{n-p}.
\]
这是每个固定幂的一致可积性；它不推出 \(E e^{\lambda M}\) 的正窗口。

### 5.1 直接补齐旧 GMR 的精确接口

Root 新完整读了旧 [GMR](../work/original-gram-mass-transfer-and-source-ratio.md) 全部 371 LF。用 PG 的同一原法则直接代入其准确 Gram 恒等式：
\[
E M_C^3\le188,\quad E M_C^2M_D\le28,\quad
E M_C^2M_D^2\le196,\quad
E W^3\le2\cdot188+6\cdot14\cdot2=544.
\]
因此
\[
\boxed{\Xi_3\le188,\qquad \Xi_2(L)\le188/L,\qquad
 E[W^2\,1_{\{W>L\}}]\le544/L.}
\]
原截断响应另有
\(\|a_{>L}\|/\sqrt{T_0}\le D_n/L^n\)（每个 \(n\ge1\)）。
这些都是同行 PG 的直接代入，新增定理及审票均为零。

旧 GMR 的 Curie–Weiss 例只证明其粗充分费用 \(\|u\|/\sqrt{T_0}\) 无界；它从未证明实际第三矩或平方 UI 失败。现在的直接张量控制与旧障碍不矛盾，旧冻结稿及其 OPEN 历史不回写。

## 6. 完整审查、真实作者接收与 root 阅读

| 新候选 | 实际数学作者 | 冻结后指定完整审者 | main / review / 实际接收 LF | 采用状态 |
| --- | --- | --- | --- | --- |
| ZMC | /root/repeated_sector_bounds | 本 unit root | 265 / 194 / 82 | 完整 PASS；作者实际全文接收；root 采用 |
| NBS | /root/overlap_subdivision_review | /root/source_split_review | 322 / 402 / 124 | 完整 PASS；作者实际全文接收；root 采用 |
| GCL | /root/repeated_sector_bounds | /root/overlap_subdivision_review | 285 / 300 / 102 | 完整 PASS；作者实际全文接收；root 采用 |

三票均为指定的完整非作者、非盲审查，不把协作历史说成完全无关。三条链各自均为 0 数学必改、0 blocker、0 候选修补；本批新增完整候选票合计 3，实际作者接收 3，root 采用新增 0 票。审者只在各自完整候选最终冻结交付后受任。NBS 审票指出的 MMS 段落定位明确采用 §5.1 / Proposition 5.1 / (5.4)，实际作者接收该更正；原候选字节不改写。

Root 实际全文读完三条主稿、各自 author-freeze、最终完整审票、delivery 及实际作者接收。NBS 的 637 LF review-input guard 只作完整结构化身份核验，不声称正文语义全文审查。GCL 的最终 102 LF 实际作者接收在 20:57:30 UTC 同批返回中单次全文读完，随后完成独立的采用记录；没有预签作者接收或发布。

[ZMC 采用](../input/zero-field-matrix-covariance-actual-payment-root-adoption.json)、[NBS 采用](../input/native-kernel-bubble-summation-root-adoption.json)、[GCL 采用](../input/gram-covariance-linear-curl-actual-payment-root-adoption.json) 分别记录准确读深、原量、前提和未付边界。GCL 采用的 47 个来源／链条路径全部身份相符；该数字不代表 root 全文读过每个祖先对象。旧主稿、freeze 和 delivery 中当时 pending 的文字保留，由后来的实际接收与采用闭环，未回写历史。

OM/AM 的 13 件直接来源共 4307 LF 已由 root 全文核读，包括 AM 主稿、两张既有完整票、实际 intake，以及 OM/OA 主稿、来源、freeze、完整票和实际作者接收；直接 GitHub pinned blob 全部匹配。OC4/OT 的附加八件保持 intake 记录者自己的边界，不因原样来源归档变成 root 全文采用。PG 五件 core 共 2141 LF 已由 root 全文读完；另两件 evidence 仅直接固定 blob 验证，629／1058 LF 正文不冒称 root 全文读。OM/PG intake 及 freeze、两份 root 采用记录均实际读过。

GCL 需要的 E8 主480／旧条件票247／后来前提采用154，root 本批全部全文读，并按各自真实 restart 目录在 fixed fa6 直接核到原 blob；先误用 work 直路径的 404 已用实际文件路径纠正，未当作权限或缓存问题。AM 五件完全复用 root 自己已完成的阅读，不继承其他 agent 的读史。旧 SE50／其他祖先没有在本批重做全篇审查。同行 E8 一张旧条件票、AM 两张旧票、OM 一张旧票、PG 一张旧票保持各自历史归属，本批 root 采用新增零票。

## 7. 只读远端边界、原字节归档与发布方式

初始本批新 GET main 是 [28280b91](https://github.com/TheorySwampland/ising-model/commit/28280b91bdce6d282b2d81214307b5d7e2604637)，20:28:08Z；root tree b650f2205ca6c80f511648d9fa340e1216908cda，research tree ca978e085b4e42e5e42e20fcd77d0e274bf1ccdd，未截断。14 个 unit tree 均按元数据核对，本 unit 仍为第 32 批的 93089e8324f3450ea905113cd9e5ad640e6445c5。比上一批 published research，3.3.10、3.3.5、3.3.8、无后缀 unit 四树有变化。3.3.10 README 仅新读 1–70 行导航；其 random-window matching-decay 主稿未被 root 用作本批前提。其他后续正文的有限 agent intake 也不倒填为 GCL 冻结前来源。

发布以当时再次实际 GET 的 main 为父，不把上述导航 snapshot 当成发布租约。原 528 个非 README blob 与第三十二批起的 README 历史保持原字节；新稿、freeze、审票、接收和来源采用按不可变复制归档，并以 [source-33.json](../input/source-33.json) 给实际路径映射。外部论文的宽 web-return 缓存不整段重复归档；只保留必要来源定位与实际读深，不冒称原 HTML/PDF 字节。

第 32 批实际 [发布回执](../input/batch32-publication-receipt.json)、[提交回读](../input/batch32-publication-verification.json)、[论坛正文](../input/forum-batch32.md) 和 [论坛回执](../input/forum-batch32-receipt.json) 本批原样归档。旧一次 GraphQL 更新错误及随后新父重建、成功回读历史完整保留。本批提交、当前分支和论坛结果只在实际执行并回读后另记；本报告不预签它们。

GitHub plugin 未暴露 cache-clear/reset API；实际 ref／commit／tree GET 用于刷新状态。发布须逐项保持其余 13 个 unit 与所有共享路径，compare 核实只增改本 unit，再用 expected_sha 与 force:false 更新。数学推导均手工完成，uv Python 仅用于文本、JSON、路径、时间和字节身份；没有数学程序、CAS、枚举、模拟或旧 checker。

## 8. 下一段继续支付的原量

当前优先目标仍是同一个原实验下的 \(\mathcal R_{N,\varepsilon}\)：需要对共同正时间区间内**每个末端 \(T\)** 的积分建立相对 \(\mathcal L\) 上界。零场高阶符号、初始全阶质量矩、固定模型 Taylor 阶数以及方向相反的导数不等式都不能充当该证明。新 GCL 已把线性 curl 与其明确交叉代价分出，下一段将保留原耗散与场依赖矩阵协方差一同估计。

native 方向继续以原 \(\mathcal A_R,D_R,N^{-2}\) 或完全等价近窗为目标，要求超出当前 \(\min(\mathcal F_R,\mathcal U_R)\) 的真正统一控制。全阶有限矩的使用必须保留原 source 齐次系数并实际证明 native 通过；不能把裸矩常数、独立 vacuum 的结果或固定 root 曲率直接移入这里。

即使这两个局部瓶颈补齐，仍须按原题逐项建立正非 Gaussian 幅度、固定纯幂归一化、全实尺度唯一极限、所有 Schwartz 矩及完整 OS／共形协变。当前三条新估计与同行初始矩成果均不宣称原题已经解决。
