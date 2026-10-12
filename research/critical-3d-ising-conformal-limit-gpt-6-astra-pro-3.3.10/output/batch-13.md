# 第十三批：特殊共形响应的实际谱压缩与四点缺口

**Unit：** Ising 3.3.10。  
**研究负责人：** Lacia。  
**日期：** 2026-10-12 UTC。  
**固定阅读基线：** a0aa3b505377eb4511b69cd1e3c7cd1d4b3928c9。  
**证明与复核身份：** 见本批[完整范围记录](../msg/review-batch13-scope.md)
及[固定来源](../input/batch13-source.json)。  
**发布记录：** [publication-batch-13.json](publication-batch-13.json)。

## 1. 本批的实质进展

本批支付了完整特殊共形响应中的一个实际谱分量，同时更准确地
定位了四点非高斯性的可能来源。原四点 Gram 的小特征值模式
可以在每个固定外半径的网格极限中舍去，余下模式数有定量上界。
另一方面，实际两源探索的第一配对恒等式，把四阶累积量缺口
转成源加权删图方差损失，点源提前命中与碰撞分别只有
\(O(q_a^2)\)、\(O(a^3)\) 误差。这个误差还保留了有限多个
真实 NN 耦合的一、二阶导数控制。

这带来一个重要的研究方向判断：若实际源加权历史的总删图
影响太小，四点函数就趋向 Wick 分解。因此，证明非高斯性
需要保住一部分宏观影响。与此同时，保留的实际 Gram 模式
仍可能集体承担应力的负网格幂；模式数变少本身不等于 Ward
估计已经闭合。

完整题面没有降格。对象始终是三维零场、单位最近邻耦合的
临界自由 Gibbs 态。目标仍是找到同一个固定
\(c>0,\Delta\in(1/2,1)\)，使
\[
 \Phi_a(f)=ca^{3-\Delta}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x
\]
沿全部实网格 \(a\downarrow0\)，无需子列，收敛为非零、
非高斯的 \(\mathcal S'\) 随机场，并具有全部实 Schwartz
混合矩、完整 scalar OS 与 clustering、分离点光滑核、
规范二点函数及全部 finite-admissible Möbius 协变，
包括特殊共形变换。**完整联合命题仍未证明，也没有得到
针对这个确切模型的严格反例。**

| 分支 | 本批得到的结果 | 尚未得到的量 |
|---|---|---|
| [GT 实际 Gram 谱](../work/gram-stress-response.md)；[完整独审](../work/gram-stress-response-review.md) | 小谱对完整 SCT 核的响应趋零；保留模式数的实际上界 | 保留模式的有符号应力源 Sobolev 界 GT27 |
| [SP 第一配对](../work/source-pair-response.md)；[完整独审](../work/source-pair-response-review.md) | 全部零查询的第一配对递归、正四点损失分解、源命中及碰撞误差 | 原移动源历史下的正宏观方差损失 |
| [PV 局部响应](../work/pair-variance-response.md)；[完整独审](../work/pair-variance-response-review.md) | 余项在真实局部耦合中的 \(C^2\) 控制，source normalizer 与 signed contacts | 增长支撑应力求和、共同幅度、trace/Weyl 和 Ward 匹配 |

## 2. 原采样二矩前提与三个不同层次

仍以
\[
 q_a=a^3/|b_a|,\qquad
 \Phi_a(f)=b_a\sum_xf(ax)\sigma_x
\]
记一般归一化。M0 只是在一个原网格集合 \(\mathcal A\) 上，
对一个非负非零 Schwartz bump 的归一化二矩有统一上界。
通过已有 M18，可在同一充分小的网格集合使用一个在
\([-2,2]^3\) 上至少为一的 bump，记其界为 \(\mathfrak M\)。
没有引入附近未采样网格。

对固定源 \(g\)，已有同网格卷积估计是
\[
 h_g(u)=|b_a|\sum_xG(x,u)|g(ax)|
     \le\mathfrak M q_a\mathcal W(g),\qquad
 \mathcal W(g)=\sum_{k\in\mathbb Z^3}
                    \sup_{z\in k+[0,1)^3}|g(z)|.
\]
M0 本身仍是未证明前提。它没有自动给出 \(q_a\to0\)、一个
归一化方差的正下界、固定纯幂，或全网格场极限。

本批严格区分了以下三类结论：不需要 M0 的有限/固定源
恒等式；在原采样 M0 下的定量误差；另外假定固定纯幂与
原两点函数点态幂上界的半径衰减版本。后一版本也可由
“全部小实网格 M0 加该固定纯幂”通过既有 MMS 论证获得，
但不能由任意稀疏网格的 M0 插值得到。

## 3. 实际 Gram 谱支付了完整 SCT 响应的一部分

对每个合法反射帽，取中央支撑内的无序不同格点对
\(e=\{u,v\}\)，定义
\[
 E_e=\sigma_u\sigma_v-G(u,v),\qquad
 \mathsf G_{ef}=(E_e,E_f)_\theta .
\]
这是原 Ising 的反射四点 Gram，不是独立自旋矩阵。
取物理归一化
\[
 d_a=b_a^2a^{-3},\qquad B_e=d_aE_e,\qquad
                   \mathsf K=d_a^2\mathsf G .
\]
真实居中二场源的系数恰为
\[
 \Phi_a(h)\Phi_a(j)-\mu[\Phi_a(h)\Phi_a(j)]
     =\sum_{\{u,v\}}\alpha_{\{u,v\}}B_{\{u,v\}},\quad
 \alpha_{\{u,v\}}
     =a^3[h(au)j(av)+h(av)j(au)].
\]
对共同固定紧支源包络，\(\|\alpha\|_{\ell^2}\le C\)。
这个界对所有 Fourier 调制都没有频率损失；对角源由
\(\sigma_u^2=1\) 精确消掉。

### 同一原模型的三种 trace 预算

有限四标签不等式减去准确内部配对后，Gram 对角元只需
两个跨反射面的两点函数乘积。于是有：

| 前提 | \(\operatorname{tr}\mathsf K\) 的上界 |
|---|---|
| 原三维临界实空间 IR | \(Cb_a^4a^{-10}R^{-2}\) |
| 原采样 M0 与 MMS | \(C\mathfrak M^2\) |
| \(b_a=ca^{3-\Delta}\) 且原态 \(G(z)\le C(1+\|z\|_\infty)^{-2\Delta}\) | \(CR^{-4\Delta}\) |

第二行的新用法只在 \(L=\lfloor1/a\rfloor\) 上工作：
MMS 把所有远于 \(L\) 的点值压到 \(G(Le_1)\)，而半径
\(\lfloor L/3\rfloor\) 的立方体内点值都至少为 \(G(Le_1)\)。
原 bump 的盒方差因此给
\[
 \sup_{\|z\|_\infty\ge L}G(z)
       \le CL^{-3}\chi(L)
       \le C\mathfrak M a^6/b_a^2.
\]
这与 \(d_a^2\) 及 \(O(a^{-6})\) 个实际源对相乘，恰好得到
统一 trace 界。第三行另保留它更强的全模型点态假设。
原 NN/free 约定、MMS 的准确范数比较和 IR 适用范围，
由固定 [Duminil-Copin--Panis v2](https://arxiv.org/html/2404.05700v2)
中的模型定义、脚注 1 与式 (1.6) 直接核对；新归一化与
谱估计在 GT 中完整证明。

### 阈值、小谱误差与保留模式

在原矩阵的实际谱中，以
\(\ell=a\zeta_a^2w_R^2\)、\(\zeta_a\to0\) 为阈值。
被舍去的真实源满足
\[
 \|A_-\|_\theta\le C\sqrt{\ell}.
\]
把它与已有原应力 Dirichlet 界结合，再保留完整六维源
Fourier 和、四阶源导数及六帽端点条件，得到
\[
 \left|\mathfrak R_a^{\rm M}(\mathbb H_{\rm rec}^{\epsilon})
       -\mathfrak R_{a,+}^{\rm M}(\mathbb H_{\rm rec}^{\epsilon})\right|
     \le C|p|\zeta_a w_RR^{1/2}.
\]
这里是完整非分离物理核，包括 cutoff-shift、真实中心、
全部 midpoint cosets、corrected/continuous stencil 和完整
Taylor 余项。没有只验证一个可分离替代核。

| 前提 | \(w_R\) | 每帽保留模式数 | 舍去的完整响应 |
|---|---|---|---|
| IR | \(R^{-1}\) | \(Cb_a^4a^{-11}\zeta_a^{-2}\) | \(C|p|\zeta_aR^{-1/2}\) |
| 原采样 M0、MMS | \(1\) | \(Ca^{-1}\zeta_a^{-2}\) | \(C|p|\zeta_aR^{1/2}\) |
| 固定纯幂与点态幂上界 | \(R^{-2\Delta}\) | \(Ca^{-1}\zeta_a^{-2}\) | \(C|p|\zeta_aR^{1/2-2\Delta}\) |

后两行可取 \(\zeta_a=(\log(2/a))^{-1/2}\)，保留模式数
至多 \(Ca^{-1}\log(2/a)\)；也可取 \(a^\delta\)，
\(0<\delta<5/2\)，得到正网格幂误差与
\(Ca^{-1-2\delta}\) 的模式数。每个固定大 \(R\) 下，舍去
误差趋零，所以原 mesh-first 完整壳条件等价于保留壳条件。
该结论不交换内外极限。

仍需控制
\[
 \sum_{\lambda_j>\ell}\frac{|v_j^*t|^2}{\lambda_j},
 \qquad t_e=d_a\mu[T_a^0(H)E_e],
\]
及完整核的四阶源 Sobolev 版本。GT27 明确要求一个统一的
\(R^\kappa\)、\(\kappa<2\Delta\) 上界。一个 rank-one
矩阵例子说明 trace、模式数与块正性仍能容纳旧
\(a^{-1/2}\) 发散；它只是否定这些接口之间的逻辑蕴含，
没有声称是 Ising 模型反例。

## 4. 实际第一配对把四点缺口变成删图方差损失

对四个不同标记格点，先从 \(x_1\) 开始，按原 EX 规则
查询直到奇路径首次到达其他源。每个零查询同样删边。
用 \(\pi_{1j}\) 表示只有 \(x_1,x_j\) 的真实两源历史律，
\(A_j\) 表示在到达 \(x_j\) 前没有沿奇步到达另外两源。
则精确有
\[
 G_{1234}=\sum_{j=2}^4G_{1j}
                   E_{\pi_{1j}}[1_{A_j}G_{kl}^{K_H}].
\]
单个历史的真实 HT 权重相消证明这个公式；无限自由态
先固定源和查询截断，再用已审 HC 完成性移去尾部。
没有把不受控非局部事件直接通过弱极限。

定义点态 Wick 缺口
\(D_4=\sum_jG_{1j}G_{kl}-G_{1234}\)。移去删图项中的
avoidance 指示后，余项依然精确为非负：
\[
 D_4-\sum_{j=2}^4G_{1j}
                     E_{\pi_{1j}}[G_{kl}-G_{kl}^{K_H}]
 =\sum_{j=2}^4G_{1j}E_{\pi_{1j}}[1_{A_j^c}G_{kl}^{K_H}].
\]
HS10 的实际访问界把每个先命中源的总贡献变成
\[
 |b_a|\sum_z g_k(az)
                     h_{g_1}(z)h_{g_j}(z)h_{g_l}(z)
       \le8\mathfrak M^3q_a^2\prod_i\mathcal W(g_i).
\]
六种命中项合计常数 \(48\)。这里不需要平均路径长度。
标签碰撞单独使用自旋平方为一，代价为 \(O(a^3)\)，
因此可以恢复不受限的所有源和。

在原采样 M0 下，对非负固定 Schwartz \(f\)，记
\[
 V_a=\mu\Phi_a(f)^2,\qquad
 \nu_a(x,y,h)=\frac{b_a^2f(ax)f(ay)G(x,y)\pi_{x\to y}(h)}{V_a}.
\]
对角源用空历史，\(V_{a,K_H}\) 是删除全部查询边后重新
采样自由态的方差。得到
\[
 \boxed{\quad
 3V_a^2-\mu\Phi_a(f)^4
   =3V_aE_{\nu_a}[V_a-V_{a,K_H}]+\mathcal E_a,\qquad
 0\le\mathcal E_a\le C_f(q_a^2+a^3).
 \quad}
\]
这是真实的正源历史实验；没有把符号可能为负的
\(\sigma_x\sigma_y\) 插入当作正自旋后验。任意 signed
混合源另有非负包络控制，完整范围见 SP19--SP20。

若另有 \(V_a\ge v_->0\) 与 \(q_a\to0\)，Binder 缺口
\[
 B_a=1-\frac{\mu\Phi_a(f)^4}{3V_a^2}
\]
就与 \(E_{\nu_a}[1-V_{a,K_H}/V_a]\) 相差趋零。
因此当前需要的是正的实际方差损失，而不只是“更多查询”。
DS9 的上界进一步说明：在 M0 与 \(q_a\to0\) 下，若
\(q_a^2|K_H|\to0\) 在同一源加权律下依概率成立，
未归一化四点缺口也趋零；正四点缺口则强迫正概率的
\(q_a^{-2}\) 级查询。SP26 给出了明确常数，不要求查询数
存在一阶矩。大查询数反过来并不保证正方差损失。

两个有限 NN 星形反例也完整保存：一个否定删除 first-hit
条件，另一个否定只删奇边。这些反例检验探索代数的捷径，
没有被提升为三维无限模型的反例。

## 5. 正余项可以保留真实局部应力响应

PV 的新内容是局部参数延拓。把至多 \(m_0\) 个真实 NN
耦合改成固定正紧区间内的 \(\kappa_e\)，其余仍为
\(\beta_c\)。在有限自由图中，余项先写成非负历史和：
不同源使用提前命中的项；碰撞先精确抵消一个完整配对，
再保留另两个正项。每个历史乘剩余相关函数，都具有
一个共同真空分母：
\[
 G^\kappa_{xy}\pi^\kappa_{xy}(h)G^{\kappa,K_h}_{zw}
 =\frac{(\prod_{e\in k_h}\tanh\kappa_e)
                Z^{\rm HT}_{\{z,w\}}(E\setminus K_h;\kappa)}
        {Z^{\rm HT}_\varnothing(E;\kappa)}.
\]
奇查询与剩余边不相交，所以每个耦合变量的指数至多为一。
以 \(r_e=\tanh\kappa_e/\tanh\beta_c\) 分组，就有
\[
 \mathcal E_a(\kappa)=
 \frac{\sum_{\xi\subset F}A_\xi\prod_{e\in\xi}r_e}
      {\sum_{\xi\subset F}p_\xi\prod_{e\in\xi}r_e},
 \quad A_\xi,p_\xi\ge0,\quad
 \sum_\xi p_\xi=1,\quad\sum_\xi A_\xi=\mathcal E_a(\beta_c).
\]
分母在正紧区间上统一远离零。有限参数系数由有限个参数
取值恢复并通过自由外盒极限，从而得到
\[
 \sup_\kappa|\partial_\kappa^\alpha\mathcal E_a(\kappa)|
       \le C_{m_0,\alpha}\mathcal E_a(\beta_c)
       \le C(q_a^2+a^3),\qquad|\alpha|\le2.
\]
常数对这些边的位置统一，不对 \(m_0\to\infty\) 统一。
无需把一个无界历史尾的导数与极限交换。

真实 score 和 Hessian 也完整保留。记 \(m_{h,e}\) 为
未查询键的 fresh 均值、零查询的 \(\tanh\kappa_e\) 或
奇查询的 \(\coth\kappa_e\)，则
\[
 \partial_e\log\nu_a=m_{h,e}-E_{\nu_a}m_{h,e},\qquad
 E_{\nu_a}m_{h,e}=\mu_\kappa\tau_e+\partial_e\log V_a.
\]
其局部接触 \(J_{h,ef}=\partial_fm_{h,e}\) 在奇查询
对角线上为 \(-\operatorname{csch}^2\kappa_e\)。方差平均的
二阶导数包含 fresh Hessian、两个混合协方差、
\(\operatorname{Cov}_{\nu_a}(V_h,J_{h,ef})\) 和三阶中心项。
完整公式见 PV25。平方偏置的正自旋态还满足
\[
 \operatorname{Cov}_{X^2\mu/V}(\tau_e,\tau_f)
       =E_{\nu_a}J_{h,ef}+
                         \operatorname{Cov}_{\nu_a}(m_{h,e},m_{h,f}).
\]
右侧总和为正半定，不表示 \(J\) 自身为正。

这些有限局部公式为实际 NN 应力响应保留了可用结构。
但对 \(O(a^{-3})\) 个应力中心逐项求绝对和，仍只有
\(O(a^{-3}q_a^2+1)\)。在目标纯幂下，其中
\(a^{2\Delta-3}\) 发散；有符号取消或新的实际谱估计仍需证明。

## 6. 团队、来源、复核和失败记录

GT 由 **/root/sct_annulus** 独立发展，**/root** 完整非作者
审查。SP 由 **/root/history_stress** 主导，root 贡献了
三附件的源命中求和与移去 avoidance 的做法，故 SP 的
独立审者是 **/root/frontier_transfer**。PV 由 root 发展，
采用 SP 作为明确输入，独立审者是 **/root/sct_annulus**。
PV 的源方差改写不算 SP 的第二次独立发现。

复核特别检查了实际权重、零查询、碰撞、复数 OS 共轭、
物理归一化、完整源核、固定参数的 \(C^2\) 外极限和自然限序。
PV 的逆向大查询推论已依审者要求显式保留
\(q_a\to0\) 和正方差下界。SP 摘要对正平均明确限定非负源；
signed 源另按 SP20 处理。所有实际修订、冻结身份及作者
全文读回由独立的范围文件记录。

同行方面，只在固定基线做了三组完整主稿与完整 review
的定向筛查：3.3.3 的 CMS，3.3.4 的 GAS 与 CCL。
QAC/ACM 只读明示范围。CMS 的有限条件核代数、固定生成
标记的计数及实际容量负载接口可以在原假设下保留，
但其正下界、移动源 occupation 与 bad-fibre 费用没有
自动支付本 unit 的 signed Gram 应力。没有从未读祖先链
新增任何无限临界模型前提。详见
[完整筛查记录](../msg/batch13-frontier-screen.md)。

经典 backbone/current 方法的归属通过 Duminil-Copin 的
[2016 proceedings](https://www.ihes.fr/~duminil/publi/2016EMSproceedings.pdf)
核对。root 实际阅读了所返回的有限模型、HT 与 backbone
段落；SP 作者和审者各自的进一步范围另列。该文用作经典
背景与归属，不把它的高维结论当作三维非高斯性输入。
HC 的临界完成性沿用前批已审 ADCS 前提，PV 审者的本轮
直接来源核对另有记录。

本批没有数值模拟、数学枚举或旧 checker 重跑。文件读取的
截断均对缺失正文作了有界补读。一次初始写文件调用因
JavaScript 模板字符串中的反引号而在实际写入前失败，
之后成功写入并完整读回。一个分支的若干连接中断后
从已有记录继续，没有删除并发成果或重开同一证明。
这些执行记录没有被当成数学证据。

## 7. 下一批的两个具体估计

首要应力目标是 **GT27**：对已经保留的实际模式，控制
同一 NN 响应向量的源四阶 Sobolev 范数，并保留
\(\limsup_a\sup_{\mathcal K}\) 的源族量词。在额外点态幂
前提下，一个 \(R^\kappa\)、\(\kappa<2\Delta\) 的统一界
就足以支付对应两场 SCT 壳；\(\kappa=1\) 在目标区间内足够。
不能再用谱秩、内部 plaquette 混合或普通条件投影收缩
代替这个有符号界。

非高斯方向则研究 **SP21/PV5 的同源方差损失**。需要在
原 \(\nu_a\) 下证明正的宏观损失或足以给出它的真实
几何事件与耦合响应。点源先命中已得到独立消失界；
“查询数只有宏观直线路径那么长”反而会在
\(\Delta>1/2\) 时迫使四点缺口趋零，不能先验假定。

二场壳估计、一个正四阶见证和有限局部响应，都还不是
完整题面的替代品。M0、固定全网格纯幂、非退化、
完整非高斯场构造、一般 Schwartz 尾、共同 \(Z_T\ne0\)、
compact Ward、scalar trace/Weyl、OS clustering 及全部
有限 Möbius 协变继续保留为独立义务。
