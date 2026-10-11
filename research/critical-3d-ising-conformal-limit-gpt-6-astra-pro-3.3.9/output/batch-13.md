# 第十三批：真实线性迹场、周期磁压与奇源组件尺度

**Unit：Ising 3.3.9。日期：2026-10-11 UTC / 2026-10-12 Asia/Shanghai。**

**完整题面仍未解决。本批取得四组可继续使用的原模型估计，其中三组直接作用于真实磁场或实际源电流；正的非高斯幅度仍缺。** 最直接的变化是：上批周期消元后的非线性粗粒化观测，可以在原标度问题中换成实际保留自旋的线性和。由此可以直接使用原 Ising 的 Lee–Yang 结构，而不必为非线性观测另证零点定理。

本批起点、完整题面与并发范围见 [intake](../msg/intake-13.md)。四份正文、作者交接和指定审查均列在第六节；逐项采用范围以冻结稿和相应审票为准。来源与失败记录见 [source-13](../input/source-13.json)。

## 1. 固定线性保留自旋已经足以表示原候选场

记题面规定的原无限临界自由态为 \(\mu_c\)，并沿用上批的固定周期集合
\[
S=\{x\in\mathbb Z^3:x_1+2x_2+3x_3=0\pmod7\}.
\]
它的密度是 \(1/7\)。\(\nu=\mu_c|_S\) 始终指原态的实际边缘律。

对每个实 Schwartz 函数 \(f\) 和所有实数 \(N\ge1\)，定义同一配置上的
\[
M_N(f)=\sum_x f(x/N)\sigma_x,\qquad
A_N(f)=7\sum_{s\in S}f(s/N)\sigma_s.
\]
[TR11](../work/trace-response.md) 给出
\[
\boxed{
\log E_{\mu_c}e^{t(M_N(f)-A_N(f))}
\le \frac C2\,\mathfrak q(f)^2 N^3t^2,\qquad t\in\mathbb R,
}
\]
其中
\[
\mathfrak q(f)=\sup_u(1+\|u\|_\infty)^6
\bigl(|f(u)|+|\nabla f(u)|\bigr).
\]

这是一条完整的指数矩界。证明把零均值周期掩码写成一个有界离散原函数的差分，再用精确乘积公式分出含源导数的余项。原 FSS 指数 Gaussian domination 支付差分项；余项有 \(N^{-1}\) 的源导数，利用原易感率上界及完整 Schwartz 尾，只需要体积阶 \(N^3\) 参数。证明另行支付周期盒到题面指定自由态的识别和固定源尾极限。没有把二点红外界冒充成指数矩控制，也没有在任意不均匀背景场上使用 FSS。

因此，对题面中任意同一个候选 \(c>0\)、\(\Delta\in(1/2,1)\)，令
\[
\Theta_a^{\rm lin}(f)=7c\,a^{3-\Delta}
\sum_{s\in S}f(as)\sigma_s.
\]
所有实 \(a\downarrow0\) 上，每个固定 \(1\le p<\infty\) 都满足
\[
\boxed{
\|\Phi_a(f)-\Theta_a^{\rm lin}(f)\|_p
\le C_{p,c}\mathfrak q(f)a^{3/2-\Delta}\longrightarrow0.
}
\]
在上批已明确构造的固定负阶 Hermite 范数中，还得到
\[
E\|\Phi_a-\Theta_a^{\rm lin}\|_{-8,\mathcal H}^{\,2}
\le C_c a^{3-2\Delta}\longrightarrow0.
\]

所以两族随机分布在 \(S'\) 中的实际耦合差趋零。一方如果已经具有题目要求的全部法则极限和实 Schwartz 混合矩，另一方得到同一极限和同一组矩。这里的观测是固定的 \(7\sigma_s\)，作用半径为零，不需要选择随 \(a\) 增长的粗粒化半径。**此结论尚未证明任意一方存在所要求的极限。**

### 真实 Lee–Yang 与四阶量一起转移

另固定非零非负 Schwartz 探针，记
\[
V_N=E M_N^2\asymp_fN^3\chi_{\lceil N\rceil},\qquad
V_N^S=E A_N^2.
\]
有
\[
\left|\sqrt{V_N^S/V_N}-1\right|
\le C_f\chi_{\lceil N\rceil}^{-1/2}.
\]
实际 \(A_N\) 的生成函数就是原 Ising 系统只在 \(S\) 上加正源的生成函数，因此保留 Lee–Yang 半平面无零点性质。它没有被替换成某个猜测的有效二体模型。

设 \(X_N=M_N/\sqrt{V_N}\)、\(Z_N=A_N/\sqrt{V_N^S}\)。则
\[
\left|(3-EX_N^4)-(3-EZ_N^4)\right|
\le C_f\chi_{\lceil N\rceil}^{-1/2},
\]
且每个固定复域上的生成函数、每个固定阶真实响应也有同阶误差。稳定轮廓上的零点计数可用 Rouché 传递，但需要实际轮廓下界；没有得到无条件的首零位移率或正四阶幅度。

在共同原分母 \(\sqrt{V_N}\) 下，两个有限空间探针的实际压力差为
\[
O_f\!\left(t^2\chi_{\lceil N\rceil}^{-1/2}\right)
\]
且对全部实 \(t\) 成立。误差统一趋零的一个窗口是 \(T_N^4=o(\chi_{\lceil N\rceil})\)。

## 2. 周期磁场保留均匀磁场的主导奇异响应

[PM2](../work/periodic-magnetic-pressure.md) 研究另一个对象：先取热力学极限、每个原格点的压力。令 \(P_\beta(h)\) 为均匀磁场 \(h\) 的压力差，\(P_{\beta,S}(u)\) 为仅在 \(S\) 加场 \(u\) 的压力差。对所有 \(\beta>0\) 和实 \(h\)，
\[
\boxed{
0\le P_{\beta,S}(7h)-P_\beta(h)
\le \frac{3h^2}{7\beta}.
}
\]

其核心甚至是精确有限周期盒不等式。对
\[
r=7\mathbf1_S-1,\qquad H+s r
\]
的二参数场，任意均匀参考场 \(H\) 上都有同一个二次成本。相位商图的 Laplacian 是 \(7I-\mathbf1\mathbf1^\top\)，所以 \(-\Delta r=7r\)。取 \(u=r/7\)、\(A_i=\partial_i^*u\)，则 \(\sum_i\partial_i A_i=r\)，且流的每个原格点平方能量恰为 \(6/7\)。FSS 的 \(1/(2\beta)\) 系数由此给出 \(3/(7\beta)\)。这个最优性只指所用流能量方法，不是实际 Ising 压力差的最优常数断言。

固定周期场的热力学极限和边界无关性由删跨盒边的表面成本支付；原临界自由态的实际迹压力由 DLR 比值识别。证明还用有限 Lee–Yang、解析对数的正规族、凸压力导数和单调耦合，识别了场 \(7h\mathbf1_S\)、\(h>0\) 下的唯一实际 Gibbs 态。

临界易感率发散，加上旧原态 FKG/DLR 压力下界，给出
\[
P_{\beta_c}(h)/h^2\to\infty,\qquad
m_{\beta_c}(h)/h\to\infty.
\]
因此二次单胞成本比临界奇异部分小，且
\[
\boxed{
\frac{P_{\beta_c,S}(7h)}{P_{\beta_c}(h)}\to1,\qquad
\frac{m_{\beta_c,S}(7h)}{m_{\beta_c}(h)}\to1.
}
\]
第二个比值中的分子是周期正场态中 \(S\) 格点的实际自旋均值。它由凸差商和 GHS 凹性推出，未直接微分一个压力误差不等式。

六个非零相位由晶格对称性等价，记它们的共同均值为 \(m_{\beta,Q}\)。还有绝对误差
\[
0\le m_{\beta,S}(7h)-m_{\beta,Q}(7h)\le2h/\beta.
\]
故在临界小场极限中，各相位及全格点平均磁化都保留相同主导响应。无需假设磁指数、正则变化或数值振幅。

另一个独立零场 Fourier 计算只针对**亚临界完整可和易感率**：
\[
0\le7\chi_\beta^S-\chi_\beta\le\frac6{7\beta},
\qquad \beta<\beta_c.
\]
它没有通过两次微分上述压力不等式获得，也没有相减两个临界无穷和。

对固定非零非负紧支撑光滑探针，取 \(h_N=\|f\|_\infty t/\sqrt{V_N}\)，包含源的盒有 \(|B_N|=O_f(N^3)\)，于是
\[
0\le |B_N|\{P_{\beta_c,S}(7h_N)-P_{\beta_c}(h_N)\}
\le C_f t^2/\chi_{\lceil N\rceil}.
\]
这是两项**已取热力学极限的 bulk 压力表达式**的差，窗口为 \(T_N^2=o(\chi_{\lceil N\rceil})\)。它和上一节实际有限空间探针的压力比较不是同一个极限操作。

从场论角度看，这些证明控制了固定晶格周期的振荡部分。低频磁响应的奇异部分被保留下来，但其共同上界仍未知；这正是原非高斯证书仍缺的输入。

## 3. 真实单奇源组件获得独立逃逸尺度

[OSR27](../work/odd-source-response.md) 作用于真实磁场的**完整物理整数电流**，正偶电流边同样保留。源为固定非零非负 Schwartz \(w_N(x)=f(x/N)\)，场始终是
\[
b_x=t w_N(x)/\sqrt{V_N}.
\]

在单源为 \(x\) 的实际电流律 \(\mathbb R_b^{\{x\}}\) 中，令 \(C_x\) 为根所在物理组件。当 \(t>0\)、\(\|b\|_\infty\le1\)，且 \(r\) 为满足 \(1\le r\le N\) 的整数时，对根位于源的某固定正平台内，以及另外一种按 \(b_xm_x\) 加权的真实磁响应根律，均有
\[
\boxed{
P(C_x\subseteq B_r(x))
\le C_f\left[
(1+t^2)\frac{\chi_r}{\chi_{\lceil N\rceil}}
+t^2\frac{(r+1)^3}{N^3}
\right].
}
\]
这给出的是限制在球内的概率上界。它不以正 Binder 幅度或 Gaussian collapse 为假设。

有限图版本必须保留半径 \(L_fN\) 的完整临界核心，内部最近邻耦合均为 \(\beta_c\)；外部形状、深度可以任意，耦合仍在 \([0,\beta_c]\)。旧反射像估计支付一个新的逐点源行捕获：平台上
\[
F_H(x)=\sum_yw_N(y)G_{H,0}(x,y)\ge c_f\chi_{\lceil N\rceil}.
\]
同一证明给有限图源方差保留正比例。任意删边图没有这样的下界，不能直接继承逃逸结论。孤立顶点就是明确反例。

若
\[
\kappa_N=\frac{1+T_N^2}{\chi_{\lceil N\rceil}}\to0,\qquad
r_N=\lfloor\kappa_N^{-1/4}\rfloor,
\]
则 \(r_N\to\infty\)，上述半径与逐点场强条件对全部充分大的实 \(N\) 自动满足，统一对 \(0<t\le T_N\) 有
\[
P(C_x\subseteq B_{r_N}(x))\le C_f\sqrt{\kappa_N}\to0.
\]
这里仍是格点单位的增长尺度，未宣称组件在重标度后的连续空间中具有正直径。

### 真正的根分布及无限电流也已识别

磁响应根律以 \(b_xm_x\) 加权。正确的奇源根律则先按奇点数 \(|A|\) 偏置物理电流，再从其奇点中均匀选根。两者的完整电流与根的总变差距离满足
\[
d_{\rm TV}(\mathsf Q_b^{\rm resp},\mathsf P_b^{\rm odd})
\le \frac{q(b)}{EJ}
\le C_f\kappa_N.
\]
原分母和真实磁化分母都保留了；\(t\downarrow0\) 时相关因子相消，没有 \(q/t\) 的虚假奇异。指定平台根的单源律与真空电流在该根有奇源的条件律，也有同阶比较。

固定 \(N,t\) 下，有限边的实际概率生成函数和可和 ghost 尾构造出原局部磁场的完整无限物理电流。限制组件在固定球内是有限边事件，故上述估计传递到这一实际无限电流。证明未要求整个物理电流在总变差下随外盒收敛，也未对无限组件套用有限组件奇偶求和。

### 为什么还不能推出非高斯

单源组件逃逸，并不保证其中有至少三个 ghost 奇点；真空组件中的四奇点聚集也没有得到正下界。新的近源对预算为
\[
E\mathcal N_r\le C_f\left[
t^2\frac{\chi_{\max(1,r)}}{\chi_{\lceil N\rceil}}
+t^4\min\{(r+1)^3/N^3,1\}
\right].
\]
同一预算对原二点函数构造的 Poisson 成对参照也成立。所以点源稀疏不能单独提供非 Poisson 距离。

新成果给出了寻找多源接触时可以使用的真实电流律、根权重和独立尺度。额外奇源进入这些长组件的条件概率，仍是下一步需要支付的空间相互作用。

## 4. 亚临界热质量受原临界易感率窗口控制

新 peer unit Ising 3 的严格热质量结论促成了一次来源核查。本批没有把其整条 Coulomb／Gaussian rigidity／衰减链作为已经独立核实的输入，而是在原模型中导出了较短的独立比较。完整正文见 [TMI](../work/thermal-mass-input.md)。

令
\[
\varepsilon=\beta_c-\beta,\quad
m_\beta=-\lim_{n\to\infty}\frac1n\log G_\beta(ne_1),\quad
\tau_\beta=2(\cosh m_\beta-1),\quad
\lambda_N=2(1-\cos(1/N)).
\]
则对 \(\beta_c/2\le\beta<\beta_c\)、全部实 \(N\ge1\)，
\[
\boxed{
\frac{\tau_\beta}{\lambda_N+\tau_\beta}
\le6C_*\varepsilon\chi_N^c.
}
\]
特别地，当 \(6C_*\varepsilon\chi_N^c\le1/2\)，
\[
\boxed{
m_\beta^2\le12C_*\varepsilon\frac{\chi_N^c}{N^2}.
}
\]

证明有三个关键接口：正传递矩阵给亚临界轴向 Stieltjes 表示，谱支撑控制 \(\chi_\beta\) 和 \(S_\beta(\lambda)\) 的比值；GKS/Lebowitz 在原无向边规范下给 \(1/\chi_\beta\le6\varepsilon\)；一个 Fourier 非负的 Gaussian 空间窗口，加 ADC 的小动量轴比较，给 \(S_\beta(\lambda_N)\le C_*\chi_N^c\)。所有有限和、温度积分和固定亚临界平面极限均分别支付。

额外结论保留条件：

| 实际临界输入 | 得到的实际热尺度结论 |
|---|---|
| \(\chi_N^c=o(N^2)\) | \(m_\beta^2=o(\beta_c-\beta)\) |
| \(\chi_N^c\le BN^p\) | \(\xi_{\exp}(\beta)\ge c(\beta_c-\beta)^{-1/p}\) |
| 原候选 \(c,\Delta\) 下，一个固定非零非负紧支撑光滑探针的纯幂二阶矩有界 | 上一行成立，\(p=3-2\Delta\) |

最后一行是题目任何解必须满足的额外相容条件；不是本批已经构造了该候选场。

来源核查发现，ADC 原件 (A.21) 打印的任意横向测试 \(\ell^2\) 谱总质量上界与两点测试不相容。其 (5.16) 明确给出正确的等层 covariance 二次型。本稿与独立审查都直接核对了原文和实际页图，并用有限截面 \(T=DBD\)、正确的 \(\ell^1\) 上界和固定亚临界平面总和完成证明。只绕开这一打印质量界；没有否定正谱表示或整篇论文。

热易感率还对应一个温度平均、固定微观键的四阶响应恒等式。这个插入几何与原临界固定光滑探针的四点量不同；热幅度不能直接改写成所需 Binder 下界。

## 5. 本批保留的失败边界与投入调整

本批没有继续重复上批奇点计数与四阶缺陷的等价证书。读取 unit 3.3.2 的实际新主稿后，已有的单源权重、聚集上界和完整组件生成函数都保留其原归属；新的投入转向源组件的独立尺度。

固定常数的 GKS 迹方差比较也不足以识别精确振幅。它作为独立易感率接口保留，主线改由周期差分的指数估计支付精确线性迹场。

周期压力差虽然有比有限空间探针更宽的消失误差窗口，但不能当作同一个有限盒估计，更不能控制两边共同的奇异响应。真实奇源的近对稀疏、组件长径、周期消元的可和有效势，均不自动给正四阶幅度。

Newman 1979 的未完成来源定位，本批有限检索仍未取得新的原始证明；搜索结果和 metadata 不被当作定理。若无新线索，不继续原样重复检索。新近磁化分布文章的假设性讨论或二维严格结果也未被当作三维原模型幅度。

接续优先级由本批证据确定：

1. 在已识别的真实响应／奇源根律上，争取额外奇源进入长物理组件的条件概率下界；保留 source normalizer 和外部图形依赖。
2. 在实际线性迹场 \(7\sigma_s\) 上研究固定规范实磁场的非二次响应，利用上批实际有效势和本批直接 Lee–Yang 接口。需要的是统一正余量，不能只给微观单点 cumulant。
3. 热质量比较作为候选临界方差增长的相容性检验；除非取得新的独立临界输入，不把条件推论包装为无条件严格幅度。

## 6. 成果、指定审查与保存范围

| 分支 | 正文 | 作者交接 | 指定非作者审查 |
|---|---|---|---|
| 线性迹场 TR | [证明](../work/trace-response.md) | [交接](../msg/trace-response.md) | [mass_amplitude 审查](../work/trace-response-review.md) |
| 周期磁压 PM | [证明](../work/periodic-magnetic-pressure.md) | [交接](../msg/periodic-magnetic-pressure.md) | [odd_response 审查](../work/periodic-magnetic-pressure-review.md) |
| 奇源尺度 OSR | [证明](../work/odd-source-response.md) | [交接](../msg/odd-source-response.md) | [trace_response 审查](../work/odd-source-response-review.md) |
| 热质量 TMI | [证明](../work/thermal-mass-input.md) | [交接](../msg/thermal-mass-input.md) | [root 审查](../work/thermal-mass-input-review.md) |

PMP 指定审查要求的一项来源归属澄清已落实：无条件 \(V_N\asymp N^3\chi_N\) 接口明确归到实际已读的 real-response (17)，source-audit 只承担其原态 FKG/DLR 压力界。数学公式未变，初始与最终交接身份均保留。

各分支的数学都是解析推导。**本批数学程序运行次数为零，旧 checker 未重跑。** 文件身份、编码、链接、来源页渲染及提交树核验是相应范围的检查，不作为数学证明票。

旧 233 份非 README 文件冻结保留，旧 README 历史批次段落保留；并发任务的新正文、交接与审查全部纳入本批。其他 unit 和共享文件均只读，提交采用新鲜远端父提交和期望 head 校验，保留其他 unit 的并发成果。实际提交回执另记录最终 commit 和树身份，不将 intake 快照误当最终 parent。

原题的固定指数与常数、全部实尺度场极限和实 Schwartz 混合矩、非高斯见证、完整 OS／聚类、分离点光滑核与完整有限像 Möbius 共变性仍待证明。本批没有缩小其中任何量词。
