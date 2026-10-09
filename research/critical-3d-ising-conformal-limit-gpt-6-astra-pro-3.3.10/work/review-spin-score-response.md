# 非作者独审：原自旋得分、精确 flip divergence 与正局部响应

日期：2026-10-09 UTC。Ising 3.3.10，第八批。  
审阅者：/root/shell_phase；作者：/root/spin_score。  
固定本批基线：6f6cab3242b246bdbd5736f7a11e0d06b87800ae。  
审查主稿：[spin-score-response.md](spin-score-response.md)，SS1–SS38、
SS32a–SS32b、全部证明及未编号范围段落，572 行、20783 字节，
Git blob 841733f05350ab9e1ead31d0ed7c121534111ec4。
作者随后更新批准状态会改变 blob，不改变本次审查的数学正文。

**结论：全文 PASS，无需数学修订。**

本独审批准原模型上的准确零 Gaussian 条件得分、逐点原自旋条件中心化、
未删点相位的 tan 恒等式及三次误差、range-two 得分 covariance、
给定初始得分的非负局部跳跃 rates、固定时间场 martingale 小量，
固定场 cylinders 的 product / chain-rule 缺陷消失，
以及第一 Gaussian source coefficient 与原自旋 contact 的准确重组。
不批准漂移已经实现几何输运、正 dynamics 等同辅助流、有限时间共形
响应消失、非零 Ward 幅度或原题完整标度极限。

## 1. 阅读与独立核验范围

已全文读取当前 SS 主稿及交接所列对象，没有只依据摘要或状态标签。
审稿前已独立推导一站 Bayesian posterior 和正 rates 的符号、因子，
并将该预备推导告知作者；因此这是不同作者的独立计算审查，并非盲审。
主稿的 tan 源恒等式由 root 提出后作者重建，该贡献记录保留。
初次全文审阅对应 blob aa21b9e7b936693bcbfbde7244785e1473181487；
作者随后加入 root 建议的 SS32a–SS32b，本审阅者全文读取这段新证明
及贡献记录，并完成下文额外的逐跳跃复核。旧公式编号和数学正文不变。

实际核对的既有本 unit 接口为：

| 输入 | 此次读取和采用范围 |
|---|---|
| ENTRY.md、input/problem.md、input/README.md、root AGENTS.md | 已全文读；模型、纯幂、全部实网格、非 Gaussian 与全部有限可容许 Möbius 目标不变；未读 AGENTS2 |
| open-estimate.md §13 | 已全文读；保持强 score 范数与弱 Ward 消失的区别 |
| trace-conformal-response.md | CW1–CW11 的实际 tensor / corrected matrix / source 证明，以及 CW12–CW17、CW24–CW28 的原 lift、Gaussian contraction 和 score / source 约定 |
| auxiliary-chain-response.md | AC5–AC15 的原态 lift、条件自旋分布与原有接触公式；当前 \(a_x\) 没有被认作 AC15 的 equation-of-motion observable |
| concurrent conditional-gaussian-ward.md | 此稿只作为主稿的接续链接；SS33 的一次条件 Gaussian 导数在本独审中单独重算，不依赖该并发稿的完整 remainder 定理 |

无新增外部临界输入，也未将辅助表示当成新的 Ising Gibbs 态。此次风险
为有限代数、条件结构、rates 的正性和宏观量词；以下解析核验足够，
没有重跑旧 checker 或做不能证明临界估计的数值试验。

## 2. 零 Gaussian 分量确为同一个实际 score

令 \(m=B\sigma\)、\(n=Km\)、\(d_x=(KB)_{xx}\)，并用原 lift
\(\phi=B\sigma+\xi\)、\(\psi=\sigma+C\xi\)。条件于完整 \(\sigma\)，
\[
\operatorname{Cov}((C\xi)_x,(K\xi)_x)
=(CBK^{\mathsf T})_{xx}=K_{xx}.
\]
因此 \(E[\psi_x(K\phi)_x\mid\sigma]=\sigma_xn_x+K_{xx}\)。
另一项用
\(\operatorname{Cov}(\xi_x,(K\xi)_x)=d_x\) 和一维 Gaussian IBP，
给 \(T_\lambda(m_x)n_x+d_xT_\lambda'(m_x)\)。
全局 \(\sum K_{xx}\) 与 score 中的 \(-\operatorname{Tr}K\)
准确相消，即使暂时不设 trace 为零也成立。这证明 SS3–SS6。

\(B,K\) 分别只含 NN 与 onsite 元素，故 \((KB)_{xz}\) 在
\(|x-z|_1>2\) 时为零；\(a_x\) 的全部原自旋支撑确在 radius-two
邻域，非局域 \(C\) 不再出现。对实际 CW 矩阵，
\[
(MB)_{xx}=\beta\sum_{y\sim x}M_{xy}
          =\tfrac{3\beta}{2}\omega_{a,x},
\]
而 \((DB)_{xx}=\lambda\omega_{a,x}\)，所以 SS7 正确。
\(d_x=O(1)\) 使用的是同一个光滑 corrected row-sum；
单条 off-diagonal 元素仍可能为 \(O(a^{-1})\)。

## 3. 一站 Bayesian 因式与精确条件中心化

固定其余原自旋时 \(h=\beta\sum_{y\sim x}\sigma_y\) 已知，
\(\sigma_x=s\) 的 prior odds 为 \(e^{2h}\)。
\(X\mid s\sim N(h+\lambda s,\lambda)\) 的 likelihood odds 为
\(e^{2(X-h)}\)，故 posterior odds 准确为 \(e^{2X}\)。
因此 \(E[s\mid X]=\tanh X\)，没有遗漏平移 \(h\)。
该一站结论允许所有实 \(h\)，所以随后对 \(h\) 求导合法，
并非只在有限几个邻居和上形式求导。

设 \(T_\pm=T_\lambda(h\pm\lambda)\)、\(t=\tanh h\)。
Bayesian tower identity 给 \(p_+T_++p_-T_-=t\)。
于是二点函数 \(s-T_\lambda(h+\lambda s)\) 在 prior 下中心化，
只能为 \(\eta(s-t)\)。两种符号相减准确确定
\(\eta=1-(T_+-T_-)/2\)，即 SS10–SS11。
对 \(h\) 求导为
\[
T_\lambda'(h+\lambda s)
  =-\eta'(h)(s-t)+\eta(h)(1-t^2).
\]
把 \(n=d s+u\) 代回 \(a=(s-T)n-dT'\)，利用
\(s(s-t)-(1-t^2)=-t(s-t)\)，独立得到
\[
a=\{\eta u+d(\eta'-\eta t)\}(s-t).
\]
因此 SS13 的 \(d\eta'\) 为正号、\(-d\eta t\) 为负号，均正确。
系数 \(q_x\) 对 \(\sigma_x\) 不变，SS14 为准确原 DLR 中心化。

SS15 也成立：
\[
\eta(1-t^2)=E[s(s-T_\lambda(h+\lambda s))]
           =1-E[\tanh^2X]
           =E[\operatorname{sech}^2X]>0.
\]
严格单调的 \(T_\lambda\) 给 \(\eta<1\)，奇函数 \(T_\lambda\)
给 \(\eta\) 偶性。固定 \(\lambda,\beta\) 时紧区间上的正最小值和
固定阶导数界均合法；这不使 \(q_x\) 本身成为正数。

条件中心化等价于 \(p_+a_+=-p_-a_-\)，由此逐点检验
\(\mu[a_xF]=\tfrac12\mu[a_x(F-F^x)]\)。
SS16 的因子 \(1/2\) 没有遗漏。它本身仍是 signed divergence。

## 4. 未删点 tan 恒等式、记录项及 contact covariance

令 \(\theta=b_af_x\)，把其余自旋相位分出。由 \(E_xa_x=0\)，
\[
E_x[a_xe^{i\theta s}]=i\sin\theta\,E_x[sa_x],\qquad
E_x[sa_xe^{i\theta s}]=\cos\theta\,E_x[sa_x].
\]
在固定 \(|\theta|\le\theta_0<\pi/2\) 下可除以 cosine，
得到 SS18 的 **同一个完整 \(\Phi_a\)** 相位。SS19 的删点版本
则使用 \(E_x[sa_x]=q_x(1-t_x^2)\)，无需除 cosine，亦正确。

对任意固定光滑 \(v\)，有限活动 collar 含 \(O(a^{-3})\) 行，
每行 NN 系数和为 \(O(a^{-1})\)，故
\(\sum_{x,y}|K_{xy}|\le Ca^{-4}\)。
\(|m_x|\le\lambda+6\beta\) 及 SS3、SS13 的固定参数导数界给
\(\|a_x\|_\infty+\|q_x\|_\infty\le C\sum_y|K_{xy}|\)。
因此
\(|\tan\theta-\theta|\le C_{\theta_0}|\theta|^3\)
直接给 SS22 的 \(C|b_a|^3a^{-4}\)。
这不需要任何 normalized spin moment 或支持分离。
目标幂为 \(a^{5-3\Delta}\)，确在整个题面区间消失。
onsite \(D\) 部分每行仅 \(O(1)\)，故其单独误差为
\(O(|b_a|^3a^{-3})\)。

SS23 的 record correction 可由逐配置恒等式
\[
e^{i\theta s}(1-is\tan\theta)=1/\cos\theta
\]
与上一节的 \(1/2\) flip divergence 得到。删去 \(x\)-相位后
剩余相位对该 flip 不变，故 correction 准确是
\[
\frac1{2\cos\theta}\,
\mu[a_x(H-H^x)e^{i(\Phi_a-\theta\sigma_x)}].
\]
不能把任意 bounded 原自旋或 retained record 免费加到 SS22。
作者已保留这一边界。

若 \(|x-y|_1>2\)，则 \(a_y\) 不依赖 \(\sigma_x\)，SS14 给
\(\mu[a_xa_y]=0\)。其余只有固定数目邻点，
用 \(2|uv|\le|u|^2+|v|^2\) 与行平方和得
\(\|A_0\|_2^2\le C\sum_x(\sum_y|K_{xy}|)^2\le Ca^{-5}\)。
没有需要未证明的临界聚类；也没有把这个 score 的 contact
covariance 转移成 physical stress 的 covariance 或正幅度。

## 5. 正 rates、初始密度得分与有限时间 martingale

SS25 的非负率可写为
\[
c_x=\tfrac12(1-\sigma_xt_x)(|q_x|-\sigma_xq_x)\ge0.
\]
给定 \(x\) 之外的自旋，\(q_x,t_x\) 均不随该 flip 改变。
DLR 比率 \(\rho_x=(1-\sigma_xt_x)/(1+\sigma_xt_x)\) 因此给
\[
\rho_xc_x(\sigma^x)-c_x(\sigma)
 =(1-\sigma_xt_x)\sigma_xq_x
 =q_x(\sigma_x-t_x)=a_x.
\]
这是 SS27 的正确方向，遂有 \(\mathscr L_\mu^*1=A_0\)，
以及 \(\frac{d}{ds}\mu(P_sF)|_{s=0}=\mu[A_0F]\)。
正率虽只可能沿一个 spin 方向跳跃，也不妨碍有限状态 Markov
演化；不需要链不可约。

所有 active rows 有限、rates 有界且只依赖有限 halo。条件于
active spins 的外部，有限连续时间链存在且无爆炸；按原外部律
混合给实际概率演化。每个原有限条件 spin 配置权严格为正，
所以每个固定 \(a,s\) 的演化律对原律绝对连续。
这里没有使用新的 Gibbs 态或略过一个无限 partition function。

将 rates 分解成
\[
c_x=-a_x/2+\tfrac12|q_x|(1-\sigma_xt_x)
\]
时，第二部分在原 DLR 下逐键满足 detailed balance，故其
初始密度 divergence 为零。该 reversible addition 解释正性
如何得到，但不会把有限 \(P_s\) 变为辅助几何流，也不会给逆群。

场的单次跳跃是 \(-2b_af_x\sigma_x\)，所以 predictable bracket
为 \(4b_a^2\int_0^T\sum_xc_xf_x^2\,dr\)。
\(c_x\le2|q_x|\) 和上述行 \(\ell^1\) 界给逐路径上界
\(C T b_a^2a^{-4}\)。M 从零开始，有限链的 elementary
\(L^2\) maximal inequality 再给相同阶的
\(E\sup_{s\le T}|\mathcal M_s|^2\)。
这个估计对任意初始律成立，因而确实不需要 (M) 或改变后律的
moment / DLR 控制。目标幂 \(a^{2-2\Delta}\) 为正。

最后，直接计算 generator 作用给
\[
\mathscr L\Phi_a(f)
 =b_a\sum_xf_x\sigma_xa_x
       -b_a\sum_xf_x|q_x|(\sigma_x-t_x),
\]
完全一致于 SS32。martingale 小量并没有控制这两个 drift 项。
第二项只在初始原律是条件 contact；\(s>0\) 时不能继续假定
原 DLR 条件律。主稿对此没有作几何或 SCT 升级。

### 5.1 补充批准 SS32a–SS32b 的 cylinder product / chain rule

对同一 \(x\)-jump，两个 field coordinates 的增量乘积准确为
\(4b_a^2(f_p)_x(f_q)_x\)。因此完整 generator 的 product defect
为 SS32a 的 \(\Gamma_a=4b_a^2\sum_xc_x(f_p)_x(f_q)_x\)。
cross entry 可有符号；对角 entry 非负，整个有限 probe 矩阵逐配置
为正半定。主稿没有将 signed cross entry 错称为非负数。

对 \(F\in C_b^2(\mathbb R^r)\)，一个 vector jump 的二阶 Taylor
积分余项绝对值不超过
\[
2b_a^2\sum_{p,q}
\|\partial_p\partial_qF\|_\infty |(f_p)_x(f_q)_x|.
\]
因子二来自 \(4b_a^2\) 与积分 \(\int_0^1(1-t)dt=1/2\)。
非负 rates 允许逐项求和，再用
\(\sum_xc_x\le C_va^{-4}\)，得到 SS32b 的确定性一致上界。
所以两个缺陷在所有 spin configurations 上趋零；沿任意初始律、
固定时间区间积分只多出 \(T\)。Schwartz probes 固定网格绝对可和，
且只有有限 active spins 会跳跃，故这里的 cylinder composition
和 generator 作用都合法。

该结论是一阶链式法则的误差被支付，第一阶 coefficients 仍是完整
\(\mathscr D_p=\mathscr L\Phi_a(f_p)\)。它不控制这些 drifts，
也不给一阶算子的极限或几何识别。新增段落保留了这一准确范围。

## 6. 第一 Gaussian jet 的精确原自旋重组

本独审从 score 本身重算 SS33，而不以并发 Gaussian 稿的结论代入。
在条件 Gaussian 中将 \(\phi\) 平移 \(\varepsilon f\)。
\(\psi\) 的导数为 \(Cf\)，\(K\phi\) 的导数为 \(Kf\)，并且
\[
E[\operatorname{sech}^2\phi_x(K\phi)_x\mid\sigma]
 =T_\lambda'(m_x)n_x+d_xT_\lambda''(m_x).
\]
因此一次导数准确为 SS33 所列
\((Cf-fT')n+(\sigma-T)Kf-dfT''\)。
没有将 covariance direction 错写成 \(Bf\) 或 \(Cf\) 来平移
\(\phi\)；\(\phi\) 的 shift 就是 \(f\)。

SS34 的三个 centered functions 在一站 Bayesian channel 下逐一成立：
\(\varepsilon=\sigma-T\) 是上面的因式；
\[
E[\sigma T]=E[\tanh^2X],\qquad
E[T']=E[\operatorname{sech}^2X]
\]
给 \(E[g]=0\)。
再由
\((\operatorname{sech}^2)'=-2\tanh\,\operatorname{sech}^2\)
得到 \(E[2\sigma T'+T'']=0\)，从而 \(E[r]=0\)。
这些期望均条件于原 \(\sigma_{\ne x}\)。\(u_x,d_x\) 对该
spin 不变，所以 \(\gamma_x=u_xg_x+d_xr_x\) 也中心化。

直接展开 \(\mathcal A_1+\mathscr P_K-(Cf)^{\mathsf T}KB\sigma\)
的第 \(x\) 项，除 \(\varepsilon_x(Kf)_x\) 外为
\[
f_x\{g_xn_x-d_x(\sigma_xT_x'+T_x'')\}
=f_x\{u_xg_x+d_x[
\sigma_x-T_x-2\sigma_xT_x'-T_x'']\}.
\]
这正是 SS35。特别是 \(r_x\) 内的 \(2\sigma_xT_x'\) 因子必要，
作者的公式没有少一次 Gaussian derivative。

对 centered contact \(h_x\)，同一两点条件计算给
\(|\mu[h_xe^{i\Phi_a(f)}]|
\le |b_af_x|\,\|h_x\|_\infty\)。
应用于 \(\varepsilon_x(Kf)_x+f_x\gamma_x\)，并使用
\(\|\gamma_x\|_\infty\le C\sum_y|K_{xy}|\) 与 actual smooth
\((Kf)_x=O(1)\)，即得 SS36 的 \(C|b_a|a^{-4}\)。
其中前一项单独只需 \(C|b_a|a^{-3}\)。
源 jet 中还有一个 \(b_a\)，故最终 contact 误差为
\(O(b_a^2a^{-4})\)，确在 \(\Delta<1\) 时消失。

SS37 的转置方向也正确：
\((Cf)^{\mathsf T}KB\sigma=\sigma^{\mathsf T}BK^{\mathsf T}Cf\)。
为独立核对其符号和 scalar weight，令 \(\alpha=\lambda+6\beta\)。
CW 的光滑源界给 \(Cf=\alpha^{-1}f+O_{\mathcal S}(a^2)\)，
\(M f=A_vf+O_{\mathcal S}(a^2)\)，\(D f=\omega_vf+O_{\mathcal S}(a^4)\)。
再由 \(B=\alpha I+O_{\mathcal S\to\mathcal S}(a^2)\)，得到
\[
BK^{\mathsf T}Cf
=-A_vf-\kappa\omega_vf+O_{\mathcal S}(a^2)
=-\{v\cdot\nabla+(3-\Delta)\omega_v\}f+O_{\mathcal S}(a^2).
\]
因此它确实复现既有输运的负号与 \(3-\Delta\) 权重。
这只检查 source convention；不把正确输运恒等式重新标记成
尚未证明的应力 Ward 消失。

## 7. 审查处置与完整题面的边界

批准 SS1–SS38、SS32a–SS32b 和所有范围段落，零数学修订。作者可以更新主稿及交接
状态，并在全文读回本审查后冻结。此审查没有修改作者正文、导航、
其他 unit 或任何并发未提交文件，也未提交或外发论坛消息。

这项成果将实际辅助 score 的一个分量严格投到原自旋，进一步给出
拥有相同初始 density score 的正局部过程及其有限时间小 martingale。
第一 Gaussian sector 的原自旋 contact 重组也已准确处理。
剩余 drift、完整 Ward 对同一个有限非零 \(Z_T\) 的弱消失、
有符号 SCT 连接区，以及完整纯幂非 Gaussian 共形极限仍未证明。
