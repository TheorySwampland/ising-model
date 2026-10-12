# 第二十三批：单边 cavity 增强与原响应的 N⁻⁵ 下界

Ising **3.3.8**；数学作者 **/root/linear_response**；
报告整理 **/root/remote_intake**；2026-10-12 UTC。

**本批把原临界模型、原完整 Gaussian 源和原 source/history 法下的
有限尺度 outside 响应下界加强为**
\[
 \boxed{\mathcal R_N\ge
 c_1\frac{N^3\Gamma_N}{A_N^4}
 \ge\frac{c_2}{A_N^2}
 \ge c_5N^{-5}>0,\qquad N\ge4\text{ 为任意实数}.}
\]
**该下界仍随尺度趋零，原非高斯共形场命题没有因此解决。**

完整证明为 [CF1–CF39 主稿](../work/cavity-one-query-response-floor-batch-23.md)。
[完整非作者独审](../msg/review-cavity-one-query-response-floor-batch-23.md)
覆盖全部公式、无编号论证、来源与极限，结论 **PASS，必修修改零**。
[最终形成记录](../msg/formation-cavity-response-batch-23.md)第 6 节记录
作者全文收审并接受；主稿形成时的 pending 标题保留为历史文字。
[来源账本](../input/batch-23-source-ledger.json)区分作者、审者与报告者
的实际读域。本报告和来源账不增加主定理独审票。

## 1. 原目标与本批保持的概率对象

[完整原题](../input/problem.md)要求固定临界自由态中存在
\(\Delta_\sigma\in(1/2,1)\) 和同一个 \(c>0\)，使
\(c a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)\) 沿全部正实 \(a\downarrow0\)
无须抽子列收敛于同一 \(\mathcal S'(\mathbb R^3)\) 随机场，并使所有实
Schwartz 混合矩收敛。极限须非高斯、满足完整 OS 公理及聚类，
具有平滑分离点核、规范二点函数，且协变覆盖所有有限像 Möbius 变换，
包括特殊共形变换。指数、固定常数和这整组结论都仍是待证要求。

本批沿用原临界零场、单位最近邻三维模型，写
\[
 t=\tanh\beta_c,\quad p=1-e^{-2\beta_c},\quad
 g_N(x)=e^{-|x|^2/N^2},\quad
 A_N^2=\mu_c\Big(\sum_xg_N(x)\sigma_x\Big)^2,\quad
 w_N=g_N/A_N,\quad
 \Gamma_N=\sum_xg_N(x)G_c(x).
\]
这里 \(V_N=\mu_cX_N^2=1\)，\(A_N\) 是实际方差规范；尚未证明它具有
原题要求的固定纯幂渐近及同一个常数。

一般非负可和源 \(w\) 下的历史法仍为
\[
 \nu(x,y,h)=\frac{w_xw_yG_c(x-y)}V\,\pi_{x\to y}(h).
\]
有序源对包括在记录内，原邻边顺序、所有零查询及对角空历史均保留。
随后使用独立的普通原 FK 样本。对实际有限查询集 \(K_h\)，
\(\psi_K\) 是原样本裁去 \(K\) 后的外部边际，\(\varphi^K\) 是真正
删除 \(K\) 后的新自由 FK 法；两者不是同一个对象。响应为
\[
 R_K=E_{\psi_K}S^K-E_{\varphi^K}S^K,\qquad
 \mathcal R=E_\nu R_{K_h}\in[0,V],
\]
其中 \(S^K\) 只使用外部图的连通性，源权重和顶点全部保留。

## 2. 原一步历史保持不变，局部协方差获得增强

[B21](batch-21.md)已证明：每个起点 \(x\) 只取原空前缀顺序中的第一条
可查询邻边 \(e_x=\{x,y(x)\}\)，其 odd 一次查询恰好立即终止。
该真实原子具有精确权重
\[
 \nu(x,y(x),h_x)
 =\frac{t w_xw_{y(x)}}{V(1+t g_{e_x})},
 \qquad
 g_e=G_c^{\{e\}}(e^-,e^+).
\]
这里不能任取一条邻边；否则此前的零查询会改变 \(K\)。
不同 \(x\) 的有序记录互不相同，即使某些无向边相同也可合法求和。

恢复单边 \(e=\{u,v\}\) 的外部密度给出
\[
 R_{\{e\}}=\frac{t}{1+t g_e}
       \operatorname{Cov}_{\varphi^{\{e\}}}(S^{\{e\}},I_e),
 \qquad I_e=1_{\{u\leftrightarrow v\}\text{ in }E\setminus\{e\}}.
\]
B21 保留的是两个局部端点源系数。本批在此协方差内选择一个与 \(e\)
垂直的邻点 \(z\)，令 \(f=\{u,z\}\)，并考察 \(u\) 处其余四条边全闭。
这些辅助边的关闭不是新增的 parity-history 条件，实际 history 仍然
只有 \(K=\{e\}\)。

先完整证明 FK 的条件协方差不等式
\[
 \operatorname{Cov}(F,G)\ge
 P(\omega_D=a)\operatorname{Cov}(F,G\mid\omega_D=a)\ge0
\]
对递增 \(F,G\) 成立。固定边模式后的法仍为 associated FK；共同 uniform
的 heat-bath 比较证明两个条件期望都随该模式递增，其外层协方差亦非负。
因此保留一个模式时，已支付全协方差分解中每个被省略项的符号。

四边全闭的实际概率至少 \((1-p)^4\)。给定该事件，\(u\) 成为叶顶点，
叶 bit \(B=\omega_f\) 是与外部图独立的 Bernoulli \(t\)。
令 \(H_u\) 为删除 \(u\) 处全部六边、仍保留孤立 \(u\) 的图。
在其外部配置中，\(M_z\) 是 \(z\) 所在簇的源质量，\(J\) 是 \(z\)
与 \(v\) 连通的指示，则准确展开为
\[
 S^{\{e\}}=S_{\rm ext}+w_u^2+2w_uBM_z,\qquad I_e=BJ.
\]
FK association 和避开 \(u\) 的两边绕路给出
\[
 \boxed{R_{\{e\}}\ge
 \kappa_\beta\,w_uF_{H_u}(z;w),\qquad
 \kappa_\beta=\frac{2t^4(1-t)(1-p)^4}{1+t}>0.}
\]
这保留一份局部源系数与一份完整外部簇均值；没有使用 ER/CM 中
已经被否定的“两份完整 cavity 均值乘积”比较。

## 3. 有限局部缺口后的场仍保留原 Gamma 因子

在 \(z+[-2,2]^3\) 的 125 个格点中移去邻点 \(u\)，其余 124 点连通，
并包含全部边界顶点。CF17–CF19 完整重证 ER 的固定 123 边生成树比较。
树全开概率至少 \(t^{123}\)；给定全开，外部边界被完全连接，
支配原模型任意内部配置诱导的边界划分。对盒外顶点 \(a\)，由此得到
\[
 G_{H_u}(z,a)\ge t^{123}G_c(z,a).
\]
比较先在同一个有限自由盒内证明，再固定顶点取自由态极限。
没有假定缺陷图平移不变、仍处临界或具有某个衰减指数。

原态的反演对称性与完整 Gaussian 给出
\[
 A_NF_c(z;w_N)
 =e^{-|z|^2/N^2}
    \sum_a g_N(a)G_c(a)\cosh(2z\cdot a/N^2)
 \ge e^{-|z|^2/N^2}\Gamma_N.
\]
当 \(|u_i|\le N/4\) 且 \(z\) 为上述垂直邻点时，\(|z|^2\le N^2/2\)。
局部树比较只损失至多 125 个源项；另保留 \(z\) 自身源项。
将这两个对同一 \(F_{H_u}\) 的下界作正权组合，恰好消去常数损失，得到
\[
 F_{H_u}(z;w_N)\ge c_H\frac{\Gamma_N}{A_N},\qquad
 c_H=\frac{t^{123}d_0^2}{d_0+125t^{123}}>0,\quad d_0=e^{-1/2}.
\]
这一步覆盖全部实 \(N\ge4\)，包括 \(\Gamma_N\) 较小的尺度；
不依赖 susceptibility 发散或未明确阈值的“大尺度以后”论断。

## 4. 补出 Gaussian 方差的上侧比较，再作原历史平均

沿用 PB/OF 的**完整原临界非负谱密度**，不遗漏零动量原子。
Gaussian Poisson 表达逐项给
\[
 \widehat g_{aN}\le a^3\widehat g_N,\qquad
 \Gamma_{aN}\le a^3\Gamma_N\quad(a\ge1).
\]
对同一谱积分的这一上界是具体 profile 比较，没有假定正则变化。
离散自卷积的精确式及其平移 Gaussian 和估计继而给
\[
 \boxed{c_VN^3\Gamma_N\le A_N^2\le C_VN^3\Gamma_N
       \quad(N\ge4\text{ real}).}
\]
下侧来自已付 PB 比较；上侧由本稿完整补出：
自卷积外层是 \(g_{\sqrt2N}\)，再用上式 \(a=\sqrt2\) 控制。
原完整 infrared 上界另给 \(A_N^2\le C_A N^5\)。
CF25–CF30 列出全部有限常数；这些式子没有定出 \(\Gamma_N\) 的渐近幂。

现在只对中心立方体中的实际一步原子求和。这样的 \(x\) 至少有
\(N^3/64\) 个，源系数与上一节外部场下界共同给
\[
 \nu_N(x,y(x),h_x)R_{\{e_x\}}
 \ge c\,w_N(x)^2w_N(y(x))F_{H_x}(z;w_N)
 \ge c'\frac{\Gamma_N}{A_N^4}.
\]
全部其他原历史的响应非负；四闭事件和固定树已在响应内部支付，
不会再被误加为原子条件。求和后得到
\[
 \mathcal R_N\ge c_1\frac{N^3\Gamma_N}{A_N^4}
 \ge\frac{c_2}{A_N^2}\ge c_5N^{-5}>0.
\]
**中间一步使用 \(A_N^2\le C_VN^3\Gamma_N\) 的上侧，方向不可反转。**
B21 的 \(N^{-7}\) 下界继续有效，两者可以取最大值；
本批未优化常数，也未声称两个显式数值下界在每个尺度有固定大小顺序。

## 5. 同一真实标记法下，C > 20 足以支付相对截断

仍在原 \(\mathbb P_N=\nu_N\otimes\rho\otimes\varphi_c\) 中使用实际
预计响应 \(q_j\) 与 PT 的原上法条件方差 \(B_j\)。
第一次停止为 \(\tau_R=\inf\{j:B_j>R\}\)，保留
\(T_R=\sum_jq_j1_{\{j<\tau_R\}}\)，均值为 \(\mathcal R_{N,R}\)。
已付的绝对损失为
\[
 0\le\mathcal R_N-\mathcal R_{N,R}
 \le\min\{1,\sqrt2(R+4)e^{-R/4}\}.
\]
除以本批已证的真实正分母，任意固定 \(C>20\) 都满足
\[
 \frac{\mathcal R_N-\mathcal R_{N,C\log N}}{\mathcal R_N}
 \le\min\left\{1,\frac{\sqrt2}{c_5}
      (C\log N+4)N^{5-C/4}\right\}\longrightarrow0 .
\]
\(C>20\) 是这条显式界给出的充分条件，不是对所有可能阈值的必要性断言。
给定 \(0<\alpha<1\)，可在所有抽样前固定
\[
 R_N^{(5)}(\alpha)=40\log N+
       8\log\frac{8\sqrt2}{\alpha c_5},
 \qquad
 \mathcal R_{N,R}\ge(1-\alpha)\mathcal R_N>0.
\]

完整 marked-stage 法仍只有一个全局正规化：
\[
 d\widehat{\mathbb P}_N(h,\theta,\omega,\{j\})
 =\frac{q_j}{\mathcal R_N}\,
       \nu_N(dh)\rho(d\theta)\varphi_c(d\omega).
\]
按 RT/OF 已证的累计响应第二次停止，取
\(u_\delta=2\log(4/\delta)\)，\(0<\delta<1\)，在
\(R=R_N^{(5)}(\alpha)\) 下得到
\[
 \begin{aligned}
 \mathcal R_{N,R,u_\delta}
   &\ge(1-\alpha)(1-\delta)\mathcal R_N
    \ge(1-\alpha)(1-\delta)c_5N^{-5},\\
 \|\widehat{\mathbb P}_{N,R,u_\delta}
       -\widehat{\mathbb P}_N\|_{\rm TV}
   &\le\alpha+\delta-\alpha\delta,\\
 T_{R,u_\delta}
   &\le(1+2\log(4/\delta))R_N^{(5)}(\alpha).
 \end{aligned}
\]
这里 TV 使用 sup-event 规范，两次保留法正是完整标记法条件于对应
保留事件。最后越界增量由 path cap 的额外 \(1\) 支付。
固定容差下上限为 \(O(\log N)\)；这不是空间紧性或固定尺度阈值定理。
原 upper 前缀乘积、原 history/seed 因子及正质量标记前缀后的
原条件 FK completion 均按 OF/RT 保留，没有逐 history 单独正规化。

## 6. 证据、真实阅读范围与剩余缺口

主稿 **684 LF / 28,768 bytes**，SHA256
87a6f78f85c3326a80b26c41b7326c8da6167e75bcb42bf37a8ffeb8c0d9a543。
数学作者先全文读取 679-LF 草稿，再完整读取最终澄清补丁；
root 非作者审者全文读取最终 684 LF，独审
**216 LF / 12,220 bytes**，SHA256
ff2709edadd1f6a1eddedab242c2e95aeb405e100f0b9f6aec4ff840b7017b4b。
作者已全文读取该审查并接受，最终 181-LF 形成记录保留先后顺序，
CF 主稿没有审后修改。

报告者本次连续全文读取 CF **1–240、241–480、481–684**、
完整审查 216 LF、最终形成记录 181 LF、B21 报告 192 LF，
另全文核对原题和 B21 来源账；这些是报告与来源摄取，不是新增独审。
作者和审者对 OF、ER、PB、PT/RT 及 SP/MH 的不同读域分别保留，
没有把既有来源或报告阅读提升为新 primary 全文审查。

有限源／固定局部边的每一步先在自由盒中证明，再使用原临界
fixed-history 前件和固定可和源的界去掉源尾；每个实 \(N\) 固定后才
求和中心原子。没有假定 \(E_\nu|K|\) 有界，也没有交换移动历史、
源尺度与体积极限。新数学程序、数值诊断重跑和形式证明器均为零；
uv 仅用于文档身份与格式核对。

后续仍需把原宏观几何转为不随尺度消失的响应，或找到足以给出
非高斯极限和同一场律的其他原生证明。原题的固定纯幂与同一常数、
全正实 mesh 唯一场、全部 Schwartz 混合矩、非高斯证据、完整 OS/聚类、
平滑分离核和全部有限像 Möbius/SCT 仍未支付。
本批没有付小 EP 的实际前缀熵，也不把另批熵几何结果当作 CF 前件。
所有写入仅限本 unit，各 unit 按假设、证明和来源平等引用。
