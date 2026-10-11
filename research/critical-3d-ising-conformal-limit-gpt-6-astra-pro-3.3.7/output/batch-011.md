# 第十一批：平面慢模与无限体积温度窗口

Unit：**Ising 3.3.7**。日期：2026-10-11 UTC。

**完整目标仍 OPEN。** 本批没有构造三维临界 Ising 的非高斯共形场。新增内容是一个落在原模型上的条件边界影响定理、它所确定的非线性慢谱，以及一个保留实际外部环境的无限上侧 Gibbs 态比较。三个主稿及其独立审查均已冻结，SI、NC、TL 全文独审 PASS，零项作者必修修正；实际采用范围以下方审查表、来源账本和批次审计绑定。

## 1. 本批成果及其精确前提

本批入口快照为 main 提交 10ca00b79a25321da9d5e850f9a72963e11e7dde。完整读取当前根指南、ENTRY、input/problem、input/README；全部 252 个既有本 unit 文件的字节身份匹配远端，旧未提交缓存保留。入口与前批成果没有被新路线改写。

| 结果 | 已支付内容 | 必须保留的范围 |
|---|---|---|
| [SI：平均平面翻转影响](../work/surface-influence.md) | \(E_\pi\sum_z\lvert D_zM_a(f)\rvert^2\le C_fa^{2\Delta-1}\to0\)，并有全切向尾和平均响应的两侧尺度界 | 原临界模型；未证 H2；固定实紧支撑光滑源，离平面有固定正距离；实际平面分布平均 |
| [NC：非线性慢谱](../work/nonlinear-channel.md) | \(\mathcal E_P(N_a)\to0\)，而 \(\|N_a\|_2^2\to R_\Delta(f)>0\)；\(t_a=o(a^{-\gamma})\) 保留全部余量记忆，\(\gamma=\min(2\Delta-1,2-2\Delta)\) | 原平面边缘法的单位单点条件重采样；采用 H2、LS、SI；没有 LS36 的收敛速率假设 |
| [NC：两个解析校准](../work/nonlinear-channel.md#5-一个真实最近邻有限域三次通道经过-clt-后仍然隐藏) | 精确/渐近三次余量可同时具有正范数、Gaussian 光滑极限和不可见性；CW 加强还使热浴能量趋零 | 14 顶点例是真实最近邻诱导自由域，但副本不连通、宏观高度趋零；CW 例是均值场几何；均无原 H2 |
| [TL：任意边界条件似然](../work/thermal-localization.md) | \(\sup_\eta\chi^2(\gamma_{R,\beta_c+\delta}^\eta\Vert\gamma_{R,\beta_c}^\eta)\le e^{72\delta^2S_R}-1\)，适用 \(0\le\delta\sqrt{S_R}\le1/100\) | 原最近邻盒，所有混合正负外边界；\(S_R\) 为真实临界自由盒总磁化二阶矩；不需要 H2 |
| [TL：先取无限体积的场比较](../work/thermal-localization.md#7-整个场律混合矩及整个变换) | 任意上侧无限 Gibbs 态与原临界场在全部 Schwartz 混合矩、整个变换及强 \(\mathcal S'\) 法则上的比较 | \(R_N/N\to\infty\)、\(\delta_N\sqrt{S_{R_N}}\to0\)、\((N^3/\Gamma_N)a_{\lfloor R_N/2\rfloor}\to0\)；实际临界正边界模量不能删去 |

H2 指原模型在同一固定 \(c>0,\Delta\in(1/2,1)\) 下，对全部实小网格和全部实紧支撑光滑测试对，协方差收敛到精确规范的 Riesz 核。它是原题仍未证明的一部分。SI/NC 不以 Gaussianity 为前提；只有关于极限 trace 不可见性的额外条件分支假设 Gaussian bulk 法则。

## 2. 真正取得尺度增益的边界机制

令
\[
 P=\{0\}\times\mathbb Z^2,\quad
 U_a(f)=ca^{3-\Delta}\sum_xf(ax)\sigma_x,\quad
 M_a(f)=E[U_a(f)\mid\sigma_P],
\]
并以 \(D_z\) 表示固定平面自旋 \(z\) 为正与为负的**全差**。其余全部平面数据保持不动。

单独用 DSS 任意 signed 场比较，最多得到
\[
 \sup_\tau D_zM_a(F)
 \le C_Fa^\Delta(1+|az|)^{-2\Delta},
 \qquad F\ge0.
\]
直接平方再加总，只给 \(O(a^{2\Delta-2})\)，在目标区间不趋零。本批没有继续在这个不足的界上叠加形式操作。

新的信息来自原模型的实际平面分布 \(\pi\)。设 \(v_z=(1,z)\)，\(\theta\) 为平面反射。整个上、下半空间给定完整平面后的条件乘积已经支付，因此
\[
 \begin{aligned}
 J_a(F,z)
 &:=E_\pi\operatorname{Cov}(U_a(F),\sigma_{v_z}\mid\sigma_P)\\
 &=E_\mu[U_a(F)(\sigma_{v_z}-\sigma_{\theta v_z})]\\
 &=ca^{3-\Delta}\sum_xF(ax)
     [G(x-v_z)-G(x-\theta v_z)].
 \end{aligned}
\]
原模型条件核中的平均协方差具有这个镜像差；自由半空间协方差不能与它互换。

单个场的精确 tilt 代数给
\[
 k_-J_a(F,z)\le E_\pi D_zM_a(F)\le k_+J_a(F,z),\qquad
 k_\pm=e^{\pm2\beta_c}\sinh(2\beta_c).
\]
所有其他底面场可以有任意符号。主稿先构造唯一的 canonical 半空间核，再证明局部 tilt 确实得到指定的新核；没有在无限零概率边界事件上形式除概率。

由于 \(F\) 固定且离面，两个法向位移可以转到光滑源上：
\[
 J_a(F,z)=ca^{3-\Delta}\sum_{n,w}
 [F(a(n+1),aw)-F(a(n-1),aw)]G(n,w-z).
\]
方括号除以 \(a\) 是一致有界、共同紧支撑且仍离面的函数族。BS 已审的幂包络遂给
\[
 E_\pi D_zM_a(F)\le C_Fa^{\Delta+1}(1+|az|)^{-2\Delta}.
\]
额外一个网格因子来自源差分，完全不需要对未知的格点二点渐近式求导。

最大值乘均值并对二维平面求和，得到
\[
 \boxed{\ E_\pi\sum_z|D_zM_a(f)|^2\le C_fa^{2\Delta-1}\to0.\ }
\]
signed \(f\) 用固定正平滑包络 \(F\ge|f|\) 处理。全平面尾为
\[
 E_\pi\sum_{|az|>R}|D_zM_a(f)|^2
 \le C_fa^{2\Delta-1}(1+R)^{2-4\Delta}.
\]
这里 \(4\Delta>2\) 支付二维尾可积性，\(2\Delta-1>0\) 支付衰减。全部实网格量词保留。

对固定非零 \(F\ge0\)、\(az_a\to r\)，平均条件协方差还有精确极限
\[
 a^{-\Delta-1}J_a(F,z_a)\to
 \frac{4\Delta}{c}\int
 \frac{tF(t,w)}
 {(t^2+|w-r|^2)^{\Delta+1}}\,dt\,dw>0.
\]
有限翻转本身只得到 \(k_\pm\) 的两侧包络，没有声称其精确系数收敛。

## 3. 正非线性余量位于慢谱

沿用已经独审的 LS，记
\[
 L_a=P_{\mathcal L}U_a,\qquad
 N_a=M_a-L_a,\qquad
 \mathcal L=\overline{\operatorname{span}}\{\sigma_{(0,z)}:z\in\mathbb Z^2\}.
\]
对每个非零固定严格上半源，
\[
 \|N_a\|_2^2\to R_\Delta(f)>0.
\]
该严格正数是前批结果，本批没有将其重报为新发现。

本批在原平面边缘法上构造闭形式
\[
 \mathcal E_P(F)=\sum_zE_\pi\operatorname{Var}(F\mid\tau_{\ne z}),
 \qquad P_t=e^{-tA_P}.
\]
每站点采用速率一的条件重采样，bulk 已按原平衡态积分出去。这个半群不是原三维全自旋 Glauber 半群，也没有被解释为 Euclidean 法向演化。

SI 使 \(\mathcal E_P(M_a)=O(a^{2\Delta-1})\)。显式 LS 线性解码器 \(Z_a\) 有
\[
 \mathcal E_P(Z_a)=O(a^{2-2\Delta}),\qquad
 \varepsilon_a=\|L_a-Z_a\|_2\to0.
\]
不能仅凭后一条 \(L^2\) 收敛推形式能量收敛。root 提供的棋盘条件方差引理补齐了这一步：令 \(\kappa=\operatorname{sech}^2(6\beta_c)>0\)，对所有 \(F\in\mathcal L\)，
\[
 \mathcal E_P(F)\le\frac2\kappa\|F\|_2^2.
\]
证明在有限同色平面点之外条件化全部三维自旋，利用原最近邻图的独立集和有限能量，再由闭性延拓。

对 \(W_a=M_a-Z_a\)、\(\gamma=\min(2\Delta-1,2-2\Delta)>0\)，于是
\[
 \mathcal E_P(W_a)\le C_fa^\gamma,\qquad
 \mathcal E_P(N_a)^{1/2}
 \le C_fa^{\gamma/2}+\sqrt{2/\kappa}\,\varepsilon_a\to0.
\]
谱投影和半群均为 \(L^2\) 收缩，所以
\[
 \|\Pi_{[\lambda_a,\infty)}N_a\|_2
 \le\varepsilon_a+\sqrt{C_fa^\gamma/\lambda_a},
\]
并且
\[
 \langle N_a,(I-P_t)N_a\rangle^{1/2}
 \le\varepsilon_a+\sqrt{C_ft a^\gamma}.
\]
故只要 \(t_a a^\gamma\to0\)，
\[
 \boxed{\ \langle N_a,P_{t_a}N_a\rangle\to R_\Delta(f)>0.\ }
\]
这不要求 \(t_a\varepsilon_a^2\to0\)，没有给 LS36 虚构速率。

同时，奇函数非线性子空间
\(\mathcal H_{\rm odd}\cap\mathcal L^\perp\)
上的 Rayleigh 商没有统一正下界。该断言排除了常数函数的平凡零能量，不假设此子空间在 \(A_P\) 下不变。

## 4. 为何慢性仍未排除 Gaussian 分支

若额外假设 bulk 极限 Gaussian，已审 LS46 给
\[
 E[N_a H(T_a(h_1),\ldots,T_a(h_k))]\to0
\]
对每个固定有限光滑 trace 向量及固定有界连续或多项式 \(H\) 成立。NC 说明这部分不可见信息可以很慢，不能预设它逃向热浴的高谱。

本批用两个完整解析模型检验了这一接口。

**14 顶点最近邻域。** 两个中心各经四条两步路径连向四个平面端点；消去中间点后得到 \(K_{2,4}\)，有效耦合满足 \(\tanh J=\tanh^2\beta\)。其条件均值
\[
 m=\tanh(JS)=a_JS+d_JT,\qquad
 d_J=-\frac{\tanh^3(2J)}{4(1+\tanh^2(2J))}<0
\]
具有严格三次残差。独立副本的归一化和有联合 Gaussian bulk/trace 极限，完整线性预测已由 smooth trace 实现，三次余量仍保持正方差且不可见。单调性、低单点影响和固定时噪声稳定性都成立。但它是断开的有限域序列，物理高度趋零、协方差为二维白噪声型，没有原 H2。

**四组 CW 边界。** 每组 \(r\) 个自旋，组内耦合 \(K/r\)、\(K>1\)，两中心到边界的耦合 \(J/r\)。每行耦合和一致有界。二项熵证明磁化集中到 \(\pm m_K\)；中心引入的有界连续 tilt 得到全支撑的 16 相位分布。其完整线性预测余量满足
\[
 \operatorname{Var}(n_r)\to v>0,\qquad
 \mathcal E_r(n_r)=O(r^{-1}),
\]
还可以被三次自旋多项式在 \(L^2\) 中逼近。任意增长的组大小与独立副本阵列给 Gaussian 光滑极限，连四个组别的 trace 都看不到该余量，单位时钟下 \(t_r=o(r)\) 仍保留记忆。这个加强是均值场几何，不能当作原最近邻模型的反例。

这两个失败证书使下一步的需求更明确：必须用原三维空间几何约束慢的非线性边界信息。一般单调性、有限微观次数、Gaussian CLT 或小 Dirichlet 能量均不足以支付所需的观察代数极限。

## 5. 任意 signed 边界下的温度信息成本

TL 的新机制来自有限图 FKG 与 DSS。若 \(F\) 的单坐标全振幅至多 \(2\ell_x\)，取 \(L=\sum_x\ell_x\sigma_x\)，则 \(L+F,L-F\) 都递增。于是
\[
 \operatorname{Var}_h(F)\le\operatorname{Var}_h(L)
 \le\ell^{\mathsf T}G_0\ell.
\]
最后一步只在 \(\ell\ge0\) 的包络上使用 DSS 逐项协方差比较；它不是任意带符号向量的 Loewner 次序。所有外场 \(h\) 可以混合正负。

对真实最近邻盒能量，包括全部跨边界边，每个 \(\ell_x\le6\)。把 TG 的正温度比较仅用在零场自由族，支付任意场似然需要的整个两倍温度路径，然后积分真实 Fisher 信息。设
\[
 S_R=\mu_{\Lambda_R,\beta_c}^{\mathrm f}
 \left(\sum_{x\in\Lambda_R}\sigma_x\right)^2.
\]
得到
\[
 \boxed{\ \sup_\eta
 \chi^2(\gamma_{R,\beta_c+\delta}^\eta
          \Vert\gamma_{R,\beta_c}^\eta)
 \le e^{72\delta^2S_R}-1,\quad
 0\le\delta\sqrt{S_R}\le1/100.\ }
\]
相应两个方向相对熵均不超过 \(36\delta^2S_R\)。红外界给 \(S_R\le2133C_{\rm IR}R^5\)，故 \(\delta R^{5/2}\to0\) 是充分热条件。这里的 \(5/2\) 是证明预算，不是热临界指数。

如果 \(\nu\) 已是 \(\beta_c+\delta\) 的无限 Gibbs 态，必须保留其真实外侧分布 \(\pi_\nu\)，并定义
\[
 \lambda_{R,\nu}=\int\gamma_{R,\beta_c}^\eta\,\pi_\nu(d\eta).
\]
同环境混合与数据处理给相同 \(\chi^2\) 预算。随后临界正负边界共同耦合支付
\[
 \operatorname{TV}(\nu|_S,\mu_c|_S)
 \le\tfrac12\sqrt{e^{72\delta^2S_R}-1}
 +\sum_{x\in S}\mu^+_{\Lambda_R,\beta_c}(\sigma_x).
\]
温度成本为零也不能删除边界成本。单个有正边界的内部自旋在 \(\delta=0\) 已能检验这个错误替换。

## 6. 完整 Schwartz 场窗口

取固定非负非零紧支撑光滑参考源 \(\psi\)，令
\[
 \Gamma_N^2=E_{\mu_c}\left(\sum_x\psi(x/N)\sigma_x\right)^2,\qquad
 a_r=\mu^+_{\Lambda_r,\beta_c}(\sigma_0).
\]
\(N\) 为全部充分大实数。对原态和任意上侧无限 Gibbs 态，都以相同 \(\Gamma_N\) 规范，得到场 \(X_N,Z_N\)。

设整数 \(R\ge8N\)，
\[
 \varepsilon=\sqrt{e^{72\delta^2S_R}-1},\qquad
 \kappa_N=\frac{N^3}{\Gamma_N}a_{\lfloor R/2\rfloor}.
\]
在 \(\delta\sqrt{S_R}\le1/100\)、\(\varepsilon,\kappa_N\le1\) 时，TL 给：

- 对 \(\mathcal H_s=\{T:(1+|u|^2)^{-2}T\in H^{-s}\}\)、\(s>3/2\)，有界 Lipschitz 测试的误差至多
  \[
  \varepsilon\|F\|_\infty+C_s(\kappa_N+N/R)\operatorname{Lip}(F).
  \]
- 对全部固定阶 \(k\)、全部实 Schwartz \(f_i\)、任意固定 \(m>3\)，混合矩误差至多
  \[
   C_{k,m}\big[\varepsilon+\kappa_N^{1/3}+(N/R)^{m-3}\big]
   \prod_i p_m(f_i).
  \]
- 在所有平移块上重用同一个 DLR 预算，得到真正无限态的统一 Schwartz 尾和 \(C\sqrt p\) 高矩；不要求上侧态平移不变，也不假设其二点由临界二点支配。
- 更弱加权 Sobolev 空间的紧嵌入支付强 \(\mathcal S'\) 场律接口；固定有限探针的 entire 变换及固定阶导数也在复紧集上一致接近。

因此
\[
 R_N/N\to\infty,\qquad
 \delta_N\sqrt{S_{R_N}}\to0,\qquad
 \kappa_N\to0
\]
足以转移整个场极限及全部固定实 Schwartz 混合矩。如果一侧在题面同一固定 \(c,\Delta\) 下有正且有限的参考源方差极限，纯幂规范也双向继承。同一个极限的 OS、非高斯性或 Möbius 性质可以继承，但 TL 不自行证明它们。

窗口非空：临界磁化连续性给 \(a_r\downarrow0\)，可选
\[
 R_N=\min\{R\in\mathbb N:R\ge\lceil N^2+8N\rceil,\
                 a_{\lfloor R/2\rfloor}\le N^{-2}\}.
\]
GKS 的对角项给 \(\Gamma_N\ge c_\psi N^{3/2}\)，故 \(\kappa_N=O(N^{-1/2})\)。再取
\(\delta_N\le N^{-1}R_N^{-5/2}\)
即可。这个全实尺度构造不需要子列，但没有 \(R_N\) 的已知多项式上界，不能报告无条件 \(N^{-q}\) 温度宽度。

## 7. 来源、检查和独立审查

核心外部输入为 DSS 的任意 signed 场比较、ADS 的原三维最近邻临界磁化连续性，以及本 unit 已审 BS、LS、TG、TW。DSS 原始 §2 主证明与 Corollary 1.3 的完整证明本批实际读取；ADS 本批核对定义、主定理与最近邻三维适用范围，没有宣称新审全部随机流长证明。各人的真实读取范围和失败访问分别记录，摘要或检索命中不变成已采用的定理。

三个同伴 README 在固定版本只读行 1–55 作方向定位；没有采用其中尚未完整核读的新定理。其他 unit 保持只读。

| 新稿 | 形成归属 | 独审 | 当前处置 |
|---|---|---|---|
| SI | surface_influence011 | root | PASS；零项必修修正 |
| NC | nonlinear_channel011；root 提供棋盘引理 | thermal_localization011 | PASS；零项必修修正 |
| TL | thermal_localization011 | surface_influence011 | PASS；零项必修修正 |

正式审查分别为 [SI](../work/review-surface-influence.md)、[NC](../work/review-nonlinear-channel.md)、[TL](../work/review-thermal-localization.md)。作者冻结的“待审”头部保留历史形成时点；最终状态由真实独审和本批账本绑定。root 对 NC 的组装阅读不是独立票。

本批只新执行 [thermal_localization.py](../check/thermal_localization.py) 一次，完整 [JSON](../check/thermal_localization.json) 保存 **40146 个 exact assertions，PASS**。其中多数是逐配置支持与振幅断言；不是同等数量的一般定理。检查范围包括混合正负场、双倍场/边倾斜、条件似然、同环境混合和 ghost 精确分解。SI 与 NC 没有新数学程序；旧 checker 无重跑，模拟为零。root 完整读取该新代码与 JSON，未再执行。

[形成记录](../msg/batch011-formation.md)、[来源账本](../input/source-011.json)、[文件清单](manifest-011.json) 与 [综合审计](../msg/batch011-review.md) 保存准确归属、字节和失败信息。发布结果由另行生成的收据记录，不从本报告的本地存在推断远端已发布。

## 8. 下一项需要的新证据

优先问题是原三维几何下的**非线性慢信息可观测性**。目标应落到具体的固定光滑 trace 近似或真实 bulk connected 四点下界，而不能只假设“低能量即紧”。NC 的均值场校准已否定后一种普遍论证，原模型 NC5 也排除了简单移除线性空间后的统一正谱隙。

温度支线则留下两个可独立推进的量：任意实际边界下能量评分方差能否优于当前 \(O(R^5)\) 包络，以及 \(a_r\) 在真实场规范下能否在可控制的 \(R/N\) 上足够小。任何加强都可直接复用 TL 的似然、Schwartz 尾和强拓扑接口，无须重做已经支付的比较。

原题剩余要求仍完整保留：H2 与固定指数/振幅的存在、无子列全实网格原场法则及全部混合矩、严格非 Gaussian、完整 OS 与聚类、分离点光滑 Schwinger 核、完整有限像 Möbius（特别 SCT）协变。本批的新命题缩小了边界与温度接口的缺口，没有把它们算作整个问题的解。

