# 第二十七批：公平低前缀熵规则与共同的完整记录熵

Unit **Ising 3.3.8**；2026-10-12 UTC。
数学作者 **/root/remote_intake**；
完整非作者独审、报告与来源集成 **/root/b18_report**。
原始非高斯共形标度极限问题仍 **OPEN**。

本批在不改变原历史、原 fresh FK 和真正删边下法的条件下，
构造一个由完整历史预定、独立于 N 和请求深度 m、逐配置公平的观察规则。
它的平均前缀熵对全部实数 \(N\ge4\) 一致为 \(O_\beta(1+\log m)\)，
还可按预先指定的任意缓慢发散计数控制。
NG24 的另一合法公平规则则在相应共同增长尺度上具有线性前缀熵。

两种规则的完整外部记录熵仍然相同，原历史平均允许为无穷，
且本批由 NG 推出这个共同值至少为 \(c\sqrt{\Gamma_N}\ge c'N^{2/3}\)。
因此，前缀熵随查询次序改变，最终得到的完整信息没有被删去。
本批没有证明低熵规则会及时捕获与源相关的响应。

## 1. 完整证明、独审与作者接受

[LE 主稿](../work/fair-low-prefix-entropy-batch-27.md)
为691 LF / 29,643 bytes，SHA256
1ce3e016e2b7d00d37f7663bbb330b0be3c02eee89891a453f94641f952d8a04，
Git blob 029c93d69eece20d76e862ad17aab273d5692d41。
[完整非作者独审](../msg/review-fair-low-prefix-entropy-batch-27.md)
466 LF，覆盖 LE1–LE37、未编号 fixed-N 结论、全部证明、
原法、来源、极限与范围：**PASS；必修修改 0 项**。

唯一作者已全文读取审稿并接受，见
[形成与接受记录 §8](../msg/formation-fair-low-prefix-entropy-batch-27.md)。
该记录原199 LF保留，接受后为249 LF；主稿、审稿均未修改。
审者未参与 LE 形成或修复，本批恰有 **1 张完整独审票**。
root此前已全文接收主稿691及交审 formation199；
后续接收范围由[来源账本](../input/batch-27-source-ledger.json)据实记录。
作者接受、root集成、报告编写均不增加独审票。

## 2. 两条原始概率律和 Gaussian 归一化

令 \(\beta=\beta_c\)、\(t=\tanh\beta\)、\(p=2t/(1+t)\)，并令
\[
 g_N(x)=e^{-|x|_2^2/N^2},\quad
 A_N^2=\sum_{x,y}g_N(x)g_N(y)G_c(y-x),\quad
 \Gamma_N=\sum_zg_N(z)G_c(z).
\]
这是全 Gaussian、全部实数 \(N\ge4\) 的实际方差归一化；
\(w_N=g_N/A_N\) 使 \(X_N=\sum_xw_N(x)\sigma_x\) 的方差等于1。
没有在此断言 \(A_N\) 的纯幂渐近。

使用同一个原 ordered source-pair/history 先验
\[
 \nu_N(x,y,h)=\frac{g_N(x)g_N(y)G_c(y-x)}{A_N^2}
                      \pi_{x\to y}(h).
\]
对角空历史、所有零查询及所有真实分支均保留。
已采用的 HC 完成定理保证 terminal mass 为1，实际 \(K_h\) 几乎必然有限；
没有采用 \(E_{\nu_N}|K_h|<\infty\)。
h的简写包含原有序源对，且在抽取 fresh FK 之前已知。

固定 h，令 \(F_h=E\setminus K_h\)。两条外部法为
\[
 \psi_h=\operatorname{Law}_{\varphi}(\omega|_{F_h}),\qquad
 \phi_h=\varphi^{K_h}.
\]
下法真正删除全部 K，保留全部顶点；它不重新抽取一条删边图历史。
相同观察规则保留相同独立种子 \(\theta\sim\rho\)。
设其前 m 个边标签和 bit 的两条律为 \(P_m^{h,\theta},Q_m^{h,\theta}\)，
\[
 H_{h,\theta,m}=D(P_m^{h,\theta}\Vert Q_m^{h,\theta}),\qquad
 \overline H_{N,m}=E_{\nu_N\otimes\rho}H_{h,\theta,m}.
\]
这是实际 upper-to-lower KL；平均始终在原上法和原先验下。
以下 m 为非负整数，m=0 时熵为0；含 \(\log m\) 的结论均取 \(m\ge1\)。

## 3. 一个固定的公平规则

PG32 的已审定空间势与常数为
\[
 T_K(z)=\beta\sum_{\{u,v\}\in K}[G_c(z-u)+G_c(z-v)],
 \qquad s=\operatorname{sech}^2(6\beta)>0.
\]
若 \(\mathcal T_m\) 记录前 m 个查询首次揭示的不同端点，
则普通 Edwards–Sokal 增强记录给出
\[
 H_{h,\theta,m}\le s^{-1}E_{\mu\otimes U}
       \sum_{z\in\mathcal T_m}\min\{4,T_K(z)^2\}.
\]
它使用实际 mixed-spin pins、下方差有限能量下界以及数据处理；
外层是原上 spin 法。没有比较两法下的最优后验平方范数。

预先固定全格边枚举 \(b_1,b_2,\ldots\) 和任意无限递增强制时刻
\(\mathcal C=\{n_1<n_2<\cdots\}\)。令
\(a_{\mathcal C}(m)=\#\{k:n_k\le m\}\)。
在强制时刻查询枚举中第一个不在 K 且尚未查询的边。
其余时刻 j，查询第一个同样 fresh、且两端点均离 K 端点足够远的边。

具体使用原 MMS/infrared 空间界
\(G_c(z)\le C_G/(1+|z|_\infty)\)，要求距离至少
\[
 R_{K,j}=\lceil2\beta C_G|K|j\rceil .
\]
这样每个新端点满足 \(T_K(z)\le1/j\)。
空 K 不施加距离要求，此时两法相同。
有限个球和已查询边只排除有限集合，所以每一步都有可选边；
搜寻已知几何列表不构成额外 FK 观察。

删去 K 后的枚举记为 \(b_\ell^K\)。归纳可知第 k 个强制时刻之后，
其前 k 条边都已查过，因此
\[
                  \tau_{b_\ell^K}\le n_\ell<\infty
\]
在每个配置上成立。整个规则仅依赖 h、固定日历及当前索引，
不依赖 N、请求的 m、种子或 fresh bit，且不重复查询。
任意稀疏无限日历都公平；这里没有定量的及时覆盖保证。

## 4. 实际熵上界及任意缓慢发散日历

每次强制查询至多贡献两个新端点，各自 capped squared potential 至多4；
非强制查询 j 的总贡献至多 \(2/j^2\)。端点只在首次揭示时付费。
于是逐配置、逐有限 K 有
\[
 \sum_{z\in\mathcal T_m}\min\{4,T_K(z)^2\}
 \le8a_{\mathcal C}(m)+2\sum_{j\ge1}j^{-2}
 \le8a_{\mathcal C}(m)+4.
\]
结合 EP 的两种原 KL 界，得到
\[
 H_{h,\theta,m}\le
 \min\{m\log2,\ |K_h|\log(1+t),
                   [8a_{\mathcal C}(m)+4]/s\}.
\]
原 \(\nu_N\otimes\rho\) 平均后因此满足
\[
 \boxed{\quad\overline H^{\mathcal C}_{N,m}
 \le\min\{m\log2,\ [8a_{\mathcal C}(m)+4]/s\}.\quad}
\]
所用费用是每个强制步 \(8/s\)、全部远步合计 \(4/s\)；
形成初期未完成的 \(\log(1/s)\) 端点说法没有进入证明。

取 \(n_k=2^{k-1}\) 即得 \(a_{\mathcal C}(m)=1+\lfloor\log_2m\rfloor\)。
更一般地，对任意预定非减整数函数 \(a(m)\uparrow\infty\)，可取
\[
 n_0=0,\qquad n_k=\min\{n>n_{k-1}:a(n)\ge k\}.
\]
它满足 \(a_{\mathcal C}(m)\le a(m)\)。因此同一个固定规则满足
\(\overline H_{N,m}\le(8a(m)+4)/s\)；若 \(a(m)=o(m)\)，则
\[
             \lim_{m\to\infty}\sup_{N\ge4}
                  \overline H_{N,m}/m=0.
\]
各固定 h、m 先经包含 K 和已选标签的自由盒取极限，
正有限能量保证前缀 KL 连续；再由 \(m\log2\) 的统一 cap 按原历史积分。
不交换增长中的 source、history 与 box 极限，不平均 \(e^{c|K|}\)。

## 5. 与 NG24 的高熵公平规则比较

[NG 主稿](../work/native-gaussian-prefix-entropy-batch-24.md)及其
[完整独审](../msg/review-native-gaussian-prefix-entropy-batch-24.md)
给出另一个由完整 h 预定、独立 N,m 的公平规则。
它先查询沿原源对分离方向选出的保护 plaquette 对边，
之后公平枚举其余外部边。选择极值时使用整个 K，包含零查询。
局部单步 gap 在每个相容前缀上都成立，不筛选有利 FK outcome。

令
\(\delta_\beta=t^4(1-t)(1-p)^{16}/(1+t)\)、\(\kappa=2\delta_\beta^2>0\)。
NG 的实际原法结果为
\[
 \overline H^{\rm high}_{N,m}
 \ge\kappa m\,\nu_N(|x-y|_\infty\ge4m)
 \ge\kappa m[1-C_{\rm NG}m^2/\Gamma_N]_+,\qquad
 \Gamma_N\ge c_\Gamma N^{4/3}.
\]
后一个界采用已署明来源的临界 susceptibility 估计，未假设临界指数存在。
若整数 \(m(N)\to\infty\) 且 \(m(N)^2=o(\Gamma_N)\)，则
\[
 \liminf_{N\to\infty}\frac{\overline H^{\rm high}_{N,m(N)}}{m(N)}
 \ge\kappa,\qquad
 \lim_{N\to\infty}\frac{\overline H^{\rm low}_{N,m(N)}}{m(N)}=0 .
\]
例如 \(m(N)=\lfloor N^\alpha\rfloor\)、\(0<\alpha<2/3\) 可用。
NG 排除的是对所有规则、对增长 N 一致的 \(o(m)\)；
它没有排除本批这个低熵规则，也没有支付响应的下后验差。

## 6. 完整外部记录的共同熵

完整记录保留 h、种子、边标签和全部外部 fresh FK 坐标，
不包含 fresh K bits；历史中的 parity bits 是另一组已保留信息。
固定 K 的下 Edwards–Sokal 着色给出
\[
 B_K(\sigma)=\prod_{\{u,v\}\in K}(1+t\sigma_u\sigma_v),\quad
 D_K=E_{\rm lower}[B_K\mid\omega_{F_h}],\quad C_K=(1+t)^{|K|},
\]
\[
 1\le D_K\le C_K,\qquad
 r_h=\frac{d\psi_h}{d\phi_h}=\frac{D_K}{E_{\phi_h}D_K}
       \in[C_K^{-1},C_K].
\]
有限积展开的每项条件期望为0或1，常数项为1；
恢复 spin 因子及不变的外部 kernel 给出该密度。
固定 K 的局部 spin tilt 先过自由盒极限，再由 cylinder 唯一性得到整条外部律。

前缀密度为 \(E_{\phi_h}[r_h\mid\mathscr F_m]\)。
公平完整记录生成全外部 sigma-field，故 bounded-density 的
\(L^1\) 逼近和 \(u\log u\) 在固定紧区间上的 Lipschitz 性证明
\[
 H_{h,\theta,m}\uparrow
 d_\infty(h):=D(\psi_h\Vert\phi_h)
          \le |K_h|\log(1+t)<\infty .
\]
对一般共同可预测公平规则，保留种子和标签同样能在有限查询时刻恢复每条边；
自适应情况下用生成 sigma-field 的代数逼近，结论相同。
隐藏记录、改用不同规则或未完成观察时，不主张这一等式。

令 \(\mathbb P_N=\nu_N\rho\psi_h\)、\(\mathbb Q_N=\nu_N\rho\phi_h\)。
由 \(r\log r\ge-1/e\) 的负部控制及条件链式法则，
\[
 \mathcal D_N^\infty:=D(\mathbb P_N\Vert\mathbb Q_N)
     =E_{\nu_N}d_\infty(h)\in[0,\infty].
\]
再对非负递增的条件熵使用原历史下的单调收敛，得到
\[
 \boxed{\ \lim_{m\to\infty}\overline H^{\rm low}_{N,m}
       =\lim_{m\to\infty}\overline H^{\rm high}_{N,m}
       =\mathcal D_N^\infty.\ }
\]
此处固定 N，允许共同值无穷，不要求 \(E_{\nu_N}|K_h|\) 有限。
低熵上界本身仍缓慢发散，因而不与该共同完成值冲突。

固定 N 时还有一个适用于任何共同可预测规则、无需公平的结论：
\[
 0\le H_{h,\theta,m}/m
 \le\min\{\log2,\ |K_h|\log(1+t)/m\}\longrightarrow0 .
\]
原固定先验下支配收敛给 \(\overline H_{N,m}=o(m)\)。
这与随 N 一致的结论不同；允许完整熵无限也不妨碍次线性发散。

## 7. 完成熵下界和实际早期响应的上界

固定 N 的完成熵支配 NG 的每一个前缀。取
\[
 C_*=\max\{1,C_{\rm NG}\},\qquad
 m_N=\left\lfloor\frac{\sqrt{\Gamma_N}}{2\sqrt{C_*}}\right\rfloor .
\]
当 \(\Gamma_N\ge16C_*\)，有 \(m_N\ge\sqrt{\Gamma_N}/(4\sqrt{C_*})\)，
且 NG 方括号至少为 \(3/4\)。因此
\[
 \boxed{\ \mathcal D_N^\infty
 \ge\frac{3\kappa}{16\sqrt{C_*}}\sqrt{\Gamma_N}
 \ge\frac{3\kappa\sqrt{c_\Gamma}}{16\sqrt{C_*}}N^{2/3}.\ }
\]
阈值为 \(N\ge\max\{4,(16C_*/c_\Gamma)^{3/4}\}\)。
选择测试前缀 \(m_N\) 没有使观察规则依赖 N；
下界适用于具有上述完整记录条件的所有公平规则。

EP 的原响应仍是
\(q_j=(s_j-r_j)(U_{j,1}-U_{j,0})\)，其中 U 是真正下法的条件 future，
前缀按原上法抽样。取 \(c_0=\tfrac12\log2\)，本批代入 EP5 得到
\[
 \mathcal R_N^{<m,\mathcal C}\le
 \min\left\{\mathcal R_N,\frac{4m^2}{n_{{\rm eff},N}},
 \frac{8m}{s^2 n_{{\rm eff},N}}
       \left(\frac{8a_{\mathcal C}(m)+4}{s}+c_0\right)\right\},
 \qquad n_{{\rm eff},N}\ge cN .
\]
这里 \(n_{{\rm eff},N}=1/\sup_z\mu(\sigma_zX_N)^2\)，
总量和早期量都使用原 source/history 归一化。
二幂日历给 \(O_\beta(m(1+\log m)/N)\) 的早期响应上界。
没有把随机费用的期望塞进 exponential，也没有导出早期响应正下界。

## 8. 剩余缺口、来源与执行

非强制查询可因整个 \(|K_h|\) 而远离 Gaussian 的主要区域；
稀疏强制日历可把相关边推迟到很大的查询索引。
m不计先前 parity-history 工作量、几何搜寻或物理距离。
公平保证最终覆盖，未保证早期 capture，亦未控制剩余 future jump。
下一项实质义务是同时支付低实际熵和指定 source/spatial scale 下的响应覆盖效率。

本批新全文读取及既有读取范围逐人保存在独审、formation与来源账本。
审者新全文读 NG732、其独审305和 susceptibility202；
直读 primary v2 HTML0–158/696、HC55–425；不冒认整篇 primary、
HC 全稿、ADCS 或 DSS 原证明全文，也不把审者读域归给作者。
已审定 PG/EP/PB/NG 是依赖，不另计 LE 票；各 unit 按假设、证明和来源判断。
数学程序、数值实验、诊断重跑和形式化证明器均为 **0**；
uv run 仅用于文件身份、JSON、控制字节和链接等元数据。
上一批 B26 发布回执由实际核验后绑定账本，本批父提交不预填。

原[完整问题](../input/problem.md)仍要求同一个 \(c>0\)、
\(\Delta_\sigma\in(1/2,1)\) 的
\(\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)\)，
沿全部正实 \(a\downarrow0\) 收敛到唯一非高斯 S' 场律且全部实 Schwartz
混合矩收敛，并有完整 OS/聚类、光滑分离核、标准化两点函数和
包括有限像 SCT 在内的全部 Möbius 协变。上述联合要求均未由本批解决。
