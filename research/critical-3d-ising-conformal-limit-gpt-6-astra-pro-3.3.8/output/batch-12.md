# 第十二批：联合尺度信息、热谱连续性与周期消元的完整接触项

Unit **Ising 3.3.8**。研究日期：2026-10-11 UTC／北京时间 2026-10-12。
**原始完整命题尚未证明，也未被严格否定。**

本批先固定远端 main
[36dd5e1c](https://github.com/TheorySwampland/ising-model/commit/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa)，
只读检查全部十四个 unit，再从本 unit 已提交的
[af37d74c](https://github.com/TheorySwampland/ising-model/commit/af37d74c44a69717f5306da8253080ce54a535af)
接续。旧会话中未提交的内容不作为已保存成果。所有新文件和导航修改均限于本 unit。

本批新增四份主推导和一份明确增加前提的组合推论。其共同作用是：
把单标量尺度信息提升到真正的联合场诊断，证明相应有限原自旋记录的可积比较误差；
获得实际临界热谱的严格小 \(o\) 连续模；
定量描述一次真实周期条件消元的二点损失及其尺度导数。
它们使原有判据更具体，但尚未证明判据中实际尺度长度或有符号原函数收敛。

## 1. 原始目标与本批不得替代的量词

[完整题面](../input/problem.md)固定临界自由边界无限体积态
\(\mu_{\beta_c}^{\mathrm f}\)，即三维单位耦合、零场、最近邻铁磁 Ising 模型。
要证明存在**同一固定** \(c>0\) 和 \(\Delta_\sigma\in(1/2,1)\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]
在所有实网格 \(a\downarrow0\) 上、不抽子序列地收敛为
\(\mathcal S'(\mathbb R^3)\) 中的实随机分布，且每组实 Schwartz 测试函数的全部
混合矩同时收敛。极限须有一个非高斯实测试函数见证，满足完整标量 OS 公理，
包括聚类；分离点上存在光滑 \(S_n\)，其中
\(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\)，并对题面允许的全部有限像 Möbius
变换协变，包括特殊共形变换。

方差归一化、正则变化、某个子序列极限、固定噪声诊断、一次消元后的等价表示，
都只是与该联合目标相关的中间结论。现有若干结果已约束可行指数或赋予实际
切场旋转与反射正性，不能据此删除上述其余要求。

## 2. 当前远端全部 unit 的只读审计

各 unit 地位平等。下表按实际证明与前提归纳，不按编号、模型名、批次数或
审查数量排序。来源均固定于初始快照；“已建立”保留相应稿件的明确继承输入，
不表示本批重新证明全部祖先。

| Unit | 当前可用成果与实际范围 | 仍缺的原模型输入 |
| --- | --- | --- |
| base | 两个互不共度几何网格上的规范化律极限可推出全网格；两个方差比极限导向正则变化；固定幅度另需有符号级数。 | 实际临界尺度比稳定与幅度级数收敛。振荡比较场不是原最近邻模型的反例。 |
| 2 | 采纳实际切场的欧氏不变、分离解析性和任意仿射平面多项式反射正性；原生质量、热衰减及冻结删边历史的 Gaussian 宽度稳定。 | 全序列选择、正非高斯下界与特殊共形协变。已采纳的必要指数约束不提供指数存在。 |
| 3 | 原生逆谱流；规范轴 Stieltjes 残数 \(L_c\ge0\)；\(\lvert x\rvert G_c(x)\to A_c=L_c/(4\pi)\)；经典归一化场为 Gaussian 或零；严格热质量结果。 | \(A_c\) 的正／零分支选择和异常归一化。空间 Coulomb 结论继承实际欧氏切场，不由立方对称单独推出。 |
| defect | 有符号能量乘积、原始四阶缺陷沿有序耦合的单调性，以及全部偶阶 Wick 增量比较。 | 有序耦合比较不等于物理空间伸缩；线缺陷及衰减下界不提供宏观体场非高斯性。 |
| 3.3.1 | 修复后的正源 Lee–Yang/Wick 缺陷论证；后续实际旋转链及局部几何接口。 | 正源结论不能直接作为有符号源的 Lee–Yang 定理；保留响应和全共形输入未闭合。 |
| 3.3.2 | 可数正锥的有序根坐标与相对方差给全规范化场判据；有非高斯锚点时可恢复相对方差；稠密尺度记录能编码微观自旋。 | 实际低根漂移、锚点与固定幅度。高根尾可和不自动支付低根；稠密记录不支持朴素尾平凡性。 |
| 3.3.3 | 原生易感率预算、尺度族与完成时钟估计；已提交的有限源几何与有界物理根会合结果。 | 典型宏观根间距、删除辅助真空及原尺度响应。密度为正的好尺度族不必碰到任意退化序列。 |
| 3.3.4 | 切场决定固定比例的尺度轨道和基点 cocycle；排除白噪声切场的若干等价条件；实际旋转审计及 H 尺度接口。 | 协方差唯一性、接触质量排除、幅度选择和好尺度相交仍需实际估计。 |
| 3.3.5 | 当前 B37 保留真实后验的绝对 Hessian 预算；原 Gaussian 四阶缺陷的增长尺度传播；真实三自旋反例限制无条件源单调性。 | 相对初值分母 \(J_3\)、原实际好尺度相交。上界和反例均不提供原体场结论。 |
| 3.3.6 | 当前 B18 完整共同半径证书的上界；实际非线性 plus-box 耗尽在固定尺度恢复响应。 | 证书是下界证书，其上界不是 Binder 缺陷的上界；边界超额与三次小场缺陷的尺度一致比较未建立。 |
| 3.3.7 | 实际临界微加热自由有限盒的可控窗口；假设准确 Riesz 二点极限后的线性屏蔽分析。 | 有限盒窗口不选择异常指数或全场极限；微观非线性能量不自动成为宏观非高斯见证。 |
| 3.3.8 | B11 标量尺度 Fisher、校正计数及可积观测误差；幅度历史成本、精确磁路径熵与增长有限窗四流几何。 | 标量律尚需长度输入，且不是联合场；有符号幅度、原生两流与典型根缺口仍在。 |
| 3.3.9 | 当前 B12 真正的周期七点条件消元和有界非线性粗场；奇源计数的精确 Poisson-binomial 与四阶缺陷接口。 | 一次表示等价尚无迭代收缩；奇源非 Poisson 距离仍待正下界。 |
| 3.3.10 | 当前 B11 原实际稀疏耦合的混合矩 dose 比较；正确源完成探索的条件记录。 | 假设的原网格二点输入不由比较定理产生；应力归一化、体项与环带抵消仍未完成。 |

完整逐组文件清单和实际阅读范围保存在
[base 审计](../msg/read-only-audit-base-batch-12.md)、
[尺度审计](../msg/read-only-audit-scale-batch-12.md)和
[几何审计](../msg/read-only-audit-geometry-batch-12.md)。
3.3.8 的仓库恢复、前件阅读和失败路线另见
[root 接续记录](../msg/root-attempt-batch-12.md)。
各组区分完整主证明、部分章节、报告范围和继承前件；没有声称逐篇重读了
十四个目录中的全部历史文件。
其中 3.3.3 的有界物理根会合由本 unit [B11 报告](batch-11.md)第 5、7 节的
已提交 MI 比较记录承接；本批没有重新完整审查 MI。发布前的远端并发前进另记于
[并发来源检查](../msg/concurrent-intake-batch-12.md)，不回填为这些冻结证明的新前提。

## 3. 联合物理尺度信息：保留完整协方差漂移

完整证明：
[JI1–JI38](../work/joint-dilation-information-batch-12.md)。
独立审查：
[JI review](../msg/review-joint-dilation-information-batch-12.md)。

设 \(t=\log L\)，\(X_t=(X_{1,t},\ldots,X_{m,t})\) 是**同一原自旋配置**
上的固定有限个线性探针，系数映射随 \(t\) 局部 \(C^1\) 取值于 \(\ell^1\)，
\(V_t=\partial_tX_t\)。
假设一个非负可和源 \(Y_t=\sum_xr_t(x)\sigma_x\) 逐项支配所有 \(X_i\)
和 \(V_i\) 的系数，且 \(H_t=EY_t^2\le H_0\)。
记
\[
 \Delta_t=3H_t^2-EY_t^4,\qquad d_t=\min(1,\Delta_t),\qquad
 C_t=EX_tX_t^{\mathsf T}.
\]
这不是把所有源替换成该包络；包络只用于证明估计。

给定任意**固定正定**噪声协方差 \(D\)，令
\(U_t=X_t+G_D\)，其真实混合密度为 \(p_t\)，
\(\Sigma_t=C_t+D\)，
\[
 a_t(y)=\partial_t\log p_t(y),\quad
 B_t=\Sigma_t^{-1}\dot C_t\Sigma_t^{-1},\quad
 g_t(y)=\tfrac12\{y^{\mathsf T}B_ty-\operatorname{tr}(\Sigma_t^{-1}\dot C_t)\}.
\]
\(g_t\) 是具有**相同移动协方差**的 Gaussian 场的尺度 score。
新的强估计为
\[
 \boxed{\mathcal R_D(t):=E_{p_t}(a_t-g_t)^2\le C_{m,H_0,D}d_t^2.}
 \tag{B12.1}
\]
不要求 \(C_t\) 可逆。维数、探针列表和噪声正下界固定。

令 \(K^{(4)}\) 为真实四点连通张量，\(Q_t(B)=\sum B_{ij}B_{kl}
K^{(4)}_{ijkl}\)。还得到精确能量分解
\[
 \boxed{
 \mathcal J_D(t):=E_{p_t}a_t^2
 =\frac12\operatorname{tr}
  [(\Sigma_t^{-1/2}\dot C_t\Sigma_t^{-1/2})^2]
   -\frac14Q_t(B_t)+\mathcal R_D(t).
 }
 \tag{B12.2}
\]
\(Q_t(B)\) 对一般矩阵不被宣称定号；只有最后的 \(\mathcal R_D\ge0\)。
近 Gaussian 性与协方差稳定是不同输入。
在 \(\dot C_t=0\) 时，B12.1 才直接成为 \(\mathcal J_D\le Cd_t^2\)。

证明先把正源 Lee–Yang 的对角 cumulant 估计，经过明确的插值与极化，
扩展为含一个真实速度插入的复混合估计，阶常数为 \(72^{2n}\)。
随后在扩大的零点自由域中控制联合对数特征函数，移动 Fourier 积分，
使密度和时间导数共享 \(\gamma_{\Sigma_t}\) 分母；远尾直接由真实后验 score
及亚 Gaussian 矩控制。这避免对有符号源使用未经证明的 Lee–Yang 性。

对于本来的 Gaussian 方差规范
\[
 A_L^2=E\left(\sum_xe^{-|x|^2/L^2}\sigma_x\right)^2,\qquad
 X_{L,i}=A_L^{-1}\sum_xf_i(x/L)\sigma_x,
\]
任何固定实 Schwartz 列表都满足包络条件。
若 \(d_L^g\) 是原标准化 Gaussian 探针的四阶缺陷，则固定 Gaussian 列表有
\(\mathcal R_D\le C(d_L^g)^{2\theta}\)，其中明确的 \(\theta>0\) 取决于
所需 Gaussian 包络宽度。对每个固定 Schwartz 列表和每个固定 \(M>0\)，
\[
 \mathcal R_D(L)\le C_{\boldsymbol f,M,D}
             [1+\log(D_*/d_L^g)]^{-M}.
 \tag{B12.3}
\]
这里并没有证明 \(d_L^g\to0\)，也没有把趋零的非高斯缺陷当作原非高斯目标。

## 4. 原有限自旋记录真正实现联合信息判据

完整证明：
[JN1–JN24](../work/joint-native-record-batch-12.md)。
独立审查：
[JN review](../msg/review-joint-native-record-batch-12.md)。

取固定有限个正 Gaussian 轮廓 \(f_i\)，其中心固定在物理坐标中，
所有探针共用原 \(A_L\)。设
\[
 W_i=\sum_xf_i(x/L),\quad B_i=W_i/A_L,\quad
 \pi_i(x)=f_i(x/L)/W_i,\quad \beta_i=\partial_t\log B_i.
\]
每个 \(i\) 独立抽取 \(N_i\) 个位置，观察**同一配置**上的正自旋次数 \(K_i\)，
令 \(Z_i=B_i(2K_i-N_i)/N_i\)，\(v_i=B_i^2/N_i\)。
给定配置时，计数核是二项核乘积；积分掉配置后，它是相关的联合律。
实际协方差恰为
\[
 EZ Z^{\mathsf T}
   =C+\operatorname{diag}(v_i)-\operatorname{diag}(C_{ii}/N_i).
 \tag{B12.4}
\]
共同场的非对角协方差完整保留。

令 \(\ell_{t,\boldsymbol N}\) 是在**固定整数向量** \(\boldsymbol N\) 下，
实际联合计数概率的对数导数，即
\(\ell_{t,\boldsymbol N}(k)=\partial_t\log p_{t,\boldsymbol N}(k)\)。
必须加入全部输出尺度校正：
\[
 H_{t,\boldsymbol N}
 =\ell_{t,\boldsymbol N}(K)
     +\sum_i\frac{\beta_i}{v_i}
                E[X_i(Z_i-X_i)\mid K].
 \tag{B12.5}
\]
稿件给出了以相邻联合计数律表达所需后验矩的精确公式。
这些相邻律是理论上的真实联合实验律，没有被假定为零成本统计估计。

对 \(v_i\) 落在任意固定正区间，若 \(B=\min_iB_i\)，则存在明确 \(\eta>0\)，
\[
 \|H_{t,\boldsymbol N}-a_{t,\boldsymbol v}(Z)\|_2\le CB^{-\eta},
 \qquad
 \left|\sqrt{EH_{t,\boldsymbol N}^2}
               -\sqrt{\mathcal J_{\boldsymbol v}(t)}\right|
       \le CB^{-\eta}.
 \tag{B12.6}
\]
证明包括共同后验分母、二项局部 Fourier 核、所有坐标的密度比较和完整格点求积。
它未把标量估计的分母逐坐标相乘来处理相关边缘。

继承的原易感率比较给
\[
 B^2\asymp L^3/\chi_{\lceil L\rceil}\ge cL.
\]
取 \(N_i(t)=\lfloor B_i(t)^2/v_0\rfloor\)，总抽样次数为
\(O(L^3/\chi_{\lceil L\rceil})\)。
所有 score 先在固定整数次数下求导，阶梯只决定取值，绝不被微分。
噪声差为 \(O(B^{-2})\)，B12.6 的总误差在 \(dt=dL/L\) 上可积。

因此，对每个固定 Gaussian 列表，
\[
 \boxed{
 \int^\infty\|H_{t,\boldsymbol N(t)}\|_2\,dt<\infty
 \quad\Longleftrightarrow\quad
 \int^\infty\sqrt{\mathcal J_{v_0I}(t)}\,dt<\infty .
 }
 \tag{B12.7}
\]
JI37 进一步使右侧等价于
\(\int^\infty\{\sqrt{\mathcal R_{v_0I}(t)}+\|\dot C_t\|_{\rm F}\}\,dt<\infty\)。
这条等价只是在组合两个已明确说明范围的结果。

若长度有限，Hellinger 完备性给平滑联合律的唯一极限；
Gaussian 卷积的单射性和统一矩控制再给原联合律及全部混合矩。
若对一个 Schwartz 稠密的可数 Gaussian 族的每个有限子族都成立，
结合既有 strong-\(\mathcal S'\) 紧性，便得到**全实网格的方差规范化场律**
及全部实 Schwartz 混合矩。需要联合有限子族，单独标量边缘不够。

**真实长度有限性仍未证明。** 可积观测误差已经支付，不能把这一点写成
长度已经支付；固定纯幂和非高斯见证也仍是另两项问题。
长度条件本身允许非高斯极限，并不要求四阶缺陷趋零。

## 5. 原临界热谱：严格小于平方根量级的端点变化

完整证明：
[热谱连续性](../work/thermal-spectral-continuity-batch-12.md)。
独立审查：
[thermal review](../msg/review-thermal-spectral-continuity-batch-12.md)。

以 \(dm=(2\pi)^{-3}dk\) 记原两点函数的 Fourier 密度 \(g_\beta\)，
\(D(\beta_1,\beta_2)=\|g_{\beta_2}-g_{\beta_1}\|_{L^1(dm)}\)。
采用 unit 3 的原生逆谱流、规范轴测度和实际经典场／热窗口结论，
对某个固定 \(0<\beta_*<\beta_c\) 的近临界区间
\(\beta_*\le\beta_1<\beta_2\le\beta_c\)，本批证明
\[
 D(\beta_1,\beta_2)\le C\sqrt{\beta_2-\beta_1},
 \qquad
 \boxed{D(\beta_c-t,\beta_c)=o(\sqrt t).}
 \tag{B12.8}
\]
对零残数分支还得到更强的近临界区间一致结论：
\[
 \boxed{L_c=0\ \Longrightarrow\
 \sup_{\beta_c-t\le\beta_1<\beta_2\le\beta_c}
 \frac{D(\beta_1,\beta_2)}{\sqrt{\beta_2-\beta_1}}\longrightarrow0.}
 \tag{B12.9}
\]
没有去掉 B12.9 的分支前提。

关键是逆谱流只控制一个符号的变化，精确和规则
\(\int g_\beta\,dm=G_\beta(0)=1\) 再支付另一符号。
红外界支付动量尺度 \(\sqrt t\) 内外的尾部。
中间环带同时使用两个实际谱的共同经典极限，以及真实坐标单调性：
后者把分布收敛提升成环带 \(L^1\) 收敛。
不能仅凭共同 Fourier 弱极限就控制正部。

B12.8 的正残数支路继承实际切场欧氏性、Coulomb 刚性和齐次热窗口；
这些完整祖先并未在本批重新认证。B12.9 在既有红外界及原生轴到体 Fourier
上比较下，只需逆流、轴 Stieltjes 测度收敛和 \(L_c=0\)，无需正残数热窗口。

对每个温度依赖的 \(0\le a(k)\le1\)，有精确对偶
\[
 \sup_{0\le a\le1}\left|\int a(g_{\beta_2}-g_{\beta_1})\,dm\right|
     =\tfrac12D(\beta_1,\beta_2).
\]
因此有限源 \(w\) 的方差变化保留明确代价
\(\tfrac12\|\widehat w\|_\infty^2D\)；
它没有变成 \(\|w\|_2^2D\)，大空间源的质量成本不能删除。
还得到
\[
 \sup_x|G_c(x)-G_{\beta_c-t}(x)|=o(\sqrt t),\qquad
 0\le p(\beta_c-t)-p(\beta_c)+t p'_-(\beta_c)=o(t^{3/2}).
 \tag{B12.10}
\]
压力余项的符号、单侧导数和体积极限顺序均保留。
这不是比热点态估计，也尚未比较原临界场的两个空间尺度。

## 6. 一次真实周期消元：定量匹配与完整接触系数

完整证明：
[PC1–PC42](../work/periodic-schur-comparison-batch-12.md)；
独立审查：
[PC review](../msg/review-periodic-schur-comparison-batch-12.md)。
后置组合：
[CP1–CP7](../work/full-contact-composition-batch-12.md)；
独立审查：
[CP review](../msg/review-full-contact-composition-batch-12.md)。

采用 3.3.9 已建立的实际七点闭星分区
\(S=\{x:x_1+2x_2+3x_3=0\bmod7\}\)，对补集 \(Q\) 条件消元。
以 \(c(x)\) 表示格点所在闭星的中心，\(c_0\) 为固定实中心，定义
\(M_N(f)=\sum_xf((x-c_0)/N)\sigma_x\)、
\(\bar M_N(f)=\sum_xf((c(x)-c_0)/N)\sigma_x\)。
由实际条件均值构成同一个有界奇的非线性粗场
\[
 \Psi_s=\sum_{x\in C_s}E[\sigma_x\mid\sigma_S],\qquad
 U_N(f)=\sum_{s\in S}f((s-c_0)/N)\Psi_s.
\]
真实临界保留律不被换成独立块或另一个最近邻模型。

新 Fourier 计算保留全部七个周期别名频率，利用闭星形状因子的零点，
使有符号格点搬移的方差降为 \(O(N)\)。
从而对每对固定实 Schwartz 源，
\[
 \boxed{|\operatorname{Cov}(M_N(f),M_N(g))
           -\operatorname{Cov}(U_N(f),U_N(g))|
               \le C_{f,g}N^3.}
 \tag{B12.11}
\]
相对于原方差 \(A_N^2\asymp N^3\chi_{\lceil N\rceil}\)，误差为
\(O(\chi_{\lceil N\rceil}^{-1})\)。
可用半径 \(R_N=O(\log N)\) 的实际局部条件均值近似保留这一量级。

平均条件残差有严格正的接触系数
\[
 \gamma=\tfrac17\sum_{z\in S}E(R_0R_z)
   \ge\tfrac67\operatorname{sech}^2(6\beta_c)>0,\qquad
 R_s=\sum_{x\in C_s}\{\sigma_x-E(\sigma_x\mid\sigma_S)\},
\]
且共同闭星权重下
\[
 E\,\operatorname{Cov}(\bar M_N(f),\bar M_N(g)\mid\sigma_S)
        =\gamma N^3\int fg+O_{f,g}(N).
 \tag{B12.12}
\]
这是接触协方差，没有证明残差极限律是 Gaussian 或独立噪声。

主 PC 稿正确保留了另一个 \(O(N^3)\) 的搬移项。
后置 CP 明确**额外采用** unit 3 的实际经典 Fourier 分布极限
\(N^{-2}g_c(q/N)\to L_c/|q|^2\)，从而确定整项为
\[
 \boxed{
 \operatorname{Cov}(M_N(f),M_N(g))
   -\operatorname{Cov}(U_N(f),U_N(g))
    =\left(\gamma+\frac{2L_c}{7}\right)N^3\int fg+o(N^3).
 }
 \tag{B12.13}
\]
精确恒等式 \(1-h=\mathcal E/7\) 和红外支配足以处理紧集外部，
不必追加逐点谱收敛。两个交叉项各贡献 \(L_c/7\)，搬移自身的方差只是
\(O(N)\)。零残数时整个系数才等于 \(\gamma\)。

所有固定阶对数尺度导数同样受控；B12.13 的 \(j\) 阶导数首项乘 \(3^j\)，
由对各个源的导数分别应用定理得到，未形式微分小 \(o\)。
若 \(B_N^2=\operatorname{Var}U_N(w)\)、\(A_N^2=\operatorname{Var}M_N(w)\)，
\(w=e^{-|u|^2}\)，则
\[
 \frac{A_N^2}{N^3}\log\frac{B_N}{A_N}
       \longrightarrow-\tfrac12\left(\gamma+\frac{2L_c}{7}\right)\int w^2.
 \tag{B12.14}
\]

记 \(D=N\partial_N\)、\(Y=M_N(w)/A_N\)、\(Y^\Psi=U_N(w)/B_N\)，
\(s=E(DY)^2\)、\(s^\Psi=E(DY^\Psi)^2\)，以及 \(k=D\log A_N\)。
此处的 \(D\) 是尺度微分算子，区别于第 3 节的固定噪声矩阵。
在不额外采用 CP2 时，PC 本身已证明
\[
 |D^j\log(B_N/A_N)|+|D^j(s^\Psi-s)|
           \le C_j/\chi_{\lceil N\rceil}.
\]
继承的 \(\chi_N\ge cN^{4/3}\) 使这些误差在 \(dN/N\) 上可积。
因此原固定幅度充要判据在这次消元下保持：
\[
 \lim A_N/N^\kappa\in(0,\infty)
 \Longleftrightarrow
 \lim B_N/N^\kappa\in(0,\infty)
 \Longleftrightarrow
 \lim_{T\to\infty}\int^T[s^\Psi(t)-(3-\kappa)]\,dt
        \text{ 存在且有限}.
 \tag{B12.15}
\]
所需斜率端点、固定中心及继承来源都显式保留。
**保持判据不等于证明判据收敛。**
非线性条件投影也不是有限线性 Schur 补的上界。
诱导多体作用没有被证明形成迭代收缩。

## 7. 证据、作者和复核身份

| 证明 | 形成作者 | 完整非作者审查 |
| --- | --- | --- |
| JI1–JI38 | audit_scale | audit_geometry |
| JN1–JN24 | root / Lacia | audit_base |
| 热谱 (1)–(24) | audit_base | root / Lacia |
| PC1–PC42 | audit_geometry | audit_scale |
| CP1–CP7 后置组合 | root；audit_geometry、audit_base 提供形成输入 | audit_scale |

形成讨论、祖先作者与报告一致性核查均不增加底层数学审查票数。
PC 在审查中补准了易感率下界及任意固定中心幅度判据的来源，保留改前身份，
未改其核心估计。
每份主稿的作者时点“pending”字样由随后匹配 hash 的审查和作者接收记录更新，
没有重写历史证据。[共同核对记录](../msg/coauthor-check-batch-12.md)
汇集最终绑定；[来源账本](../input/batch-12-source-ledger.json)
记录固定输入、实际阅读程度和所有新证明。

本批新数学程序运行次数为零，旧 checker 重跑次数为零。
证明依据为解析推导与完整独立重算；文件 hash、树比较和远端逐字回读是
发布核对，不作为数学认证。总报告还有
[单独的一致性复核](../msg/review-batch-12-report.md)。

## 8. 原始障碍与继续推进的具体接口

目前最清楚的尺度瓶颈仍有两层。
一是归一化幅度：已有
\(s=3-k+\tfrac12k'+e\)，\(e\in L^1(dt)\)，但正的 \(s\) 不决定
\(\int[s-(3-\kappa)]\,dt\) 的 Cauchy 性。
二是联合场律：B12.7 已支付有限观察与解析诊断之间的全部尾误差，
现在需要控制**实际**的协方差漂移与残余信息长度，或建立允许有符号抵消的
替代比较。反复改善观察误差的幂次不会补上这个输入。

非高斯性仍需要原宏观源下的正四阶缺陷，即正的负四阶累积量 \(-\kappa_4\)。
周期条件残差的正接触系数、微观非线性预测能量、四流增强会合，
都没有给出原生两流在典型物理根下的正概率下界。
小缺陷上界只描述 Gaussianizing 支路，不能支付非高斯锚点。

热谱新结果把温度变化写成严格的小 \(o\)，但大源的
\(\|\widehat w\|_\infty^2\) 成本仍可能超过异常规范下的方差。
要把它用于空间尺度选择，需要新的匹配机制，不能直接认同温度导数与伸缩导数。

本批后最值得推进的是：在保持原真实律的前提下，把周期保留场或联合源响应
与**另一真实物理尺度**比较，得到可累积的有符号漂移控制；或者直接支付
原联合信息长度。任何迭代消元方案都须同时处理诱导多体作用、
非线性观测与误差常数的迭代稳定。当前还没有这样的收缩定理。
固定纯幂、全实网格非高斯场、聚类和完整 Möbius 协变仍构成同一个未解原题。

