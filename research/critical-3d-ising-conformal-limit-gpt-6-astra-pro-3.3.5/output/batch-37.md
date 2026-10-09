# 第37批：真实观察下的非孤立 Hessian 支付与全时间源序边界

2026-10-09 UTC。研究 unit：**Ising 3.3.5**。本报告由 root 编写；数学贡献与完整非作者审查分别记录，不把作者之间的核算计作独立审查票。

本报告已通过完整采纳审查；NH 与 AO 各有一份完整非作者数学 PASS，最终来源、冻结复制和导航另行核验。

## 1. 原始目标与本批推进

原始题目仍是 [固定三维临界最近邻 Ising 模型的完整命题](../input/problem.md)：在零场临界自由态下，证明存在固定的 \(\Delta_\sigma\in(1/2,1)\) 与 \(c>0\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
在 \(a\downarrow0\) 时不抽子列地依分布收敛于 \(\mathcal S'(\mathbb R^3)\) 中的实随机分布，并且对任意有限组实 Schwartz 函数有全部联合矩收敛。极限须非高斯，满足全部列明的标量 Osterwalder–Schrader 公理；非重合点的光滑 \(n\) 点函数须有标准二点归一化及所有允许定义域上的 Möbius 共形协变性，包含特殊共形变换。固定纯幂、全网格极限、非高斯性和完整共形群均是待证结论。

本批采纳两个冻结数学包，新增内容和边界如下。

| 数学包 | 经过证明的推进 | 适用范围与尚未覆盖的量 |
| --- | --- | --- |
| NH6–8、25–26 | 非孤立根实际漂移的梯度上界，及保留原分量均值后平方的 Hessian 时间积分 | 正时间、原实际观察；上界为 \(a_k^2=F_k^2p_k^2\) 的倍数，尚未相对于初始完整张量能量 \(T_0\) |
| NH28–30 | 完整四阶张量的绝对时间积分，及原固定实尺度的完整高斯观察穷竭 | 保留原 \(q,w,V\)，无统一尺度收敛速度 |
| NH31–32 | PM 指定移动源的绝对四阶预算，常数与观察维数无关 | 用两个端点及凸性；小时间上界趋于 \(4\)，未付出 \(J_3(R)\) 因子 |
| AO1–20 | 固定三自旋模型中的真实观察反例：全时间源系数序不能推出平均四阶平方能量序 | 同一原适配 \(w,q,V\) 和同一实际输出法；被比较的截短源未另行适配，时间随参数增大 |

完整证明分别为 [NH 正文](../work/nonisolated-root-hessian-payment.md)、[NH 独立审稿](../work/review-nonisolated-root-hessian-payment.md)、[AO 正文](../work/actual-source-order-obstruction.md)、[AO 独立审稿](../work/review-actual-source-order-obstruction.md)。本报告不替代其假设、重复指标约定和来源边界。

## 2. 全源、原观察和可使用的算子上界

有限零场铁磁成对 Ising 模型上保留
\[
 X=\sum_{x\in\Lambda}w_x\sigma_x,\quad w_x\ge0,\qquad
 F_i=E_0X\sigma_i,\quad V=E_0X^2>0,\qquad
 q_iF_i\le\alpha w_i .
\]
未观察点仍在全源中，只令其 \(q_i=0\)。源活跃观察块上
\[
 s_i=\sqrt{q_i}\sigma_i,\qquad
 \rho=\|(\sqrt{q_iq_j}G_{ij})\|_{\rm op}\le\alpha,\qquad
 0\preceq\operatorname{Cov}_h(s)\preceq\rho I .
\]
最后一个界来自既有 DSS 逐项控制、FKG 非负性和绝对向量估计；没有采用 \(\operatorname{Cov}_h(s)\preceq\operatorname{Cov}_0(s)\) 的 Loewner 比较。源自由独立分量的输出保留在记录中，其一源张量坐标为零。

观察始终是同一原自旋样本及独立 Brownian 噪声：
\[
 dO_i(u)=s_i\,du+dB_i(u),\qquad h_i(u)=\sqrt{q_i}O_i(u),\qquad
 z=O,\quad \mathcal L=\tfrac12\Delta_z+E_hs\cdot\nabla_z .
\]
后验为原模型在 \(h(u)\) 的倾斜法；没有换成新的独立场、独立端点或观察集上的自由 Ising 模型。

## 3. 非孤立根的 Hessian 时间积分

沿用原 sourced-plus-vacuum 完整根分量法 \(Q_k\)。两物理端点保持标记，即使奇偶源相消。令
\[
 \phi_k(C)=\mathbf1_{\{C\ne\{k\}\}},\quad p_k=E_{Q_k}\phi_k,\quad
 R_C(h)=\frac{Z_{\Lambda\setminus C}(h)/Z_\Lambda(h)}
 {Z_{\Lambda\setminus C}(0)/Z_\Lambda(0)} .
\]
分区函数使用每点归一化自旋求和。以 \(r=Z_{\Lambda\setminus\{k\}}/Z_\Lambda\) 记单点删除比值，则
\[
 A_k=\operatorname{Cov}_h(X,\sigma_k)-w_kr^2
 =F_kE_{Q_k}[R_C^2\phi_k],\qquad
 a_k=A_k(0)=F_kp_k,\qquad 0\le A_k\le a_kv_k\le a_k,\qquad v_k=1-\langle\sigma_k\rangle_h^2 .
\]
既有 MS/RM 给出 \(\mathcal LA_k=-K_k\)。本批新的全实场估计为
\[
 \boxed{\ \|\nabla_zK_k(h)\|_2\le13\alpha\sqrt\rho\,a_k.\ }       \tag{37.1}
\]
令
\[
 \psi_b(T)=\int_0^T(1-e^{-bu})\,du,\quad b_k=\alpha+q_k,\qquad
 m_k(T)=\min\{1-e^{-b_kT},\,4\rho\psi_{b_k}(T)\}.
\]
对每个有限 \(T\ge0\)，
\[
 \boxed{\ E_{\rm actual}\int_0^T\|\nabla_z^2A_k(h(u))\|_{\rm HS}^2\,du
 \le a_k^2\{4\rho(1-e^{-b_kT})
       +26\alpha\sqrt{\rho Tm_k(T)}+2\rho m_k(T)\}.\ }             \tag{37.2}
\]
\(\psi_0=0\)，零源及零渠道按正文中的未除法形式处理。

### 3.1 保住非孤立质量的两坐标恒等式

在删除根的自旋法 \(\nu\) 与原法的其余自旋边缘 \(\pi\) 之间，
\[
 d\pi=r\cosh H_k\,d\nu,\qquad
 Z=(\tanh H_k,\operatorname{sech}H_k),\qquad
 \pi Z=(m,r),\quad |Z|^2=1 .
\]
这里 \(m=\langle\sigma_k\rangle_h\)，不与时间预算 \(m_k(T)\) 混同。于是
\[
 d=\operatorname{Var}_\pi Z_1+\operatorname{Var}_\pi Z_2
   =1-m^2-r^2 .
\]
把 \(A=D+E\) 分为 \(D=w_kd\) 与
\(E=\operatorname{Cov}_h(X-w_k\sigma_k,\sigma_k)\)。根协方差行和单点似然差行共同组成
\[
 W=\|\operatorname{Cov}(\sigma_k,s_{\ne k})\|^2
    +\|r(E_\nu s_{\ne k}-E_\pi s_{\ne k})\|^2\le\rho d .
\]
DSS 的全实场算子控制给单方向次高斯四矩上界 \(16\rho^2\)。由此直接控制两行的 Jacobian：根外梯度系数为 \(8\)，根方向为 \(5\)，合并为不超过 \(10\) 的系数。再利用正函数上帽及对数 Hessian 下界得到 \(D\) 的梯度界，导出
\(\|\nabla K_D\|\le13\rho^{3/2}D(0)\)。
\(K_E\) 的正协方差乘积表示另给
\(\|\nabla K_E\|\le4\alpha\sqrt{\rho/e}\,E(0)\)。
两者相加得到 (37.1)，全过程保留 \(D(0)+E(0)=a_k\)。没有假设辅助单自旋源在原速率下适配，也没有遗留 \(\sqrt{w_ka_k}\) 项。

### 3.2 正确的 Bochner 符号与均值后平方

令 \(g=\nabla A_k\)、\(H=\nabla^2A_k\)、\(C_h=\operatorname{Cov}_h(s)\)。必须微分精确等式 \(\mathcal LA_k=-K_k\)，得到
\[
 \frac d{du}E\|g\|^2
 =E\{\|H\|_{\rm HS}^2-2g\cdot\nabla K_k-2g^{\mathsf T}C_hg\},
 \qquad g(0)=0 .
\]
既有 RM 的端点及积分梯度界、(37.1) 和时间 Cauchy–Schwarz 给出 (37.2)。以删除后的量在被删除点补零，并记
\[
 \mathsf B_C(h)=\operatorname{Cov}_h(s)
             -\operatorname{Cov}_{\Lambda\setminus C,h}(s),\qquad
 d_C(h)=E_{\Lambda\setminus C,h}s-E_hs ,
\]
精确导数是
\[
 \nabla_z^2A_k
 =-2F_kE_{Q_k}[R_C^2\phi_k
              \{\mathsf B_C-2d_Cd_C^{\mathsf T}\}].              \tag{37.3}
\]
因此该原均值的 HS 平方时间积分至多为 (37.2) 大括号的 \(p_k^2/4\) 倍。原 \(Q_k\) 期望仍在平方内部；混合场下没有给 \(\mathsf B_C\) 加上符号或半正定假设。在原适配 \(\alpha=1\) 下，大括号可简化为 \(8T+52T^{3/2}+8T^2\)。Hessian 积分保留自然的线性小时间项。

## 4. 完整四阶绝对支付与固定实尺度穷竭

另保留完整根协方差 \(c_k=\operatorname{Cov}_h(X,\sigma_k)\)，不减去单点分量。其原漂移为
\[
 \mathcal Lc_k=-J_k,\qquad J_k=\sum_iq_i c_i C_{ki},\qquad
 0\le J_k\le\alpha c_k\le\alpha F_k,\qquad
 \|\nabla J_k\|\le\sqrt2\,\alpha\sqrt\rho\,F_k .
\]
同一 Bochner 论证给 NH28 的完整四阶积分。对原高斯全源、原 \(q_R=w_R/\lambda_R\) 和原 \(V_R\)，
\(\sum_kq_kF_k^2\le V_R\)，因而
\[
 \frac1{V_R}E_{\rm actual}\int_0^T
          \sum_kq_k\|\nabla_z^2A_k(h(u))\|_{\rm HS}^2\,du
 \le8T+52T^{3/2}+8T^2,                                        \tag{37.4}
\]
\[
 \boxed{\ \frac1{V_R}E_{\rm actual}\int_0^T
       \|\kappa_{4,h(u)}(X_R,s^{\otimes3})\|_{\rm HS}^2\,du
 \le4T+4T^{3/2}+4T^2.\ }                                      \tag{37.5}
\]
所有张量和均为完整有序指标和，允许重复物理位置。

这些结论在每个固定真实 \(R\ge1\) 通过真正自由盒及观察窗口穷竭成立。自由盒仍用原无限态给出的 \(\lambda_R,q_R\)；采用已有 FE/ID 的有限孔删除、原可和源混合和共同 Wiener 终端似然。先识别有限坐标中的原根均值，再对其平方用 Fatou，随后扩大有限坐标、根集合和观察窗口。没有把分量均值换成分量平方的期望，没有改变当前根法，也没有假设统一尺度速度或新无限维 SDE。

## 5. PM 指定移动源的绝对预算

在 PM 的同一有限原观察实验和原适配 \(q_iF_i\le w_i\) 下，取 \(0<T<1\)，
\[
 A_0=E_0ss^{\mathsf T},\quad f=E_0Xs,\quad
 b_T=(I+TA_0)^{-1}f,\quad
 Y_0=X-Tb_T^{\mathsf T}s,\quad
 Y_u=(1-u/T)Y_0+(u/T)X .
\]
源自由块上 \(b_T=0\)。分组 Neumann 论证给 \(0\le b_T\le f\)，所以两个非负源端点满足
\[
 (1-T)w\le w^{Y_0}\le w,\qquad F^{Y_0}\le F,\qquad
 q_iF_i^{Y_0}\le\gamma w_i^{Y_0},\quad \gamma=(1-T)^{-1}.
\]
对两个端点各用 NH 的完整协方差伴随估计，再用源线性和平方凸性。定义
\(\Phi_\eta(T)=4\eta T+4\eta^{3/2}T^{3/2}+4\eta T^2\)，则
\[
 \boxed{\ \overline Q_4(T)
 :=\frac1{2VT^3}\int_0^T u^2
 E_{\rm actual}\|\kappa_{4,h(u)}(Y_u,s^{\otimes3})\|_{\rm HS}^2\,du
 \le2\{(\gamma+1)(1+T)+(\gamma^{3/2}+1)\sqrt T\}.\ }              \tag{37.6}
\]
分母始终是原 \(V\)，输出法和速率也没有更换。对每个固定 \(R,T,I\) 先过自由盒，再取观察窗口的 \(\liminf\)；没有额外断言预算本身收敛或交换窗口与积分。任意 \(T\le\tau<1\) 上的绝对常数与观察维数无关，但右侧在 \(T\downarrow0\) 时趋于 \(4\)。它没有给出所需的 \(C J_3(R)\) 相对预算，因而不能消去 CV 中的加性 \(2t\)。

## 6. 真正实际输出下，全时间源序不成立

AO 固定原模型和全部观察后，定义
\[
 \Gamma_{xy}(t)=E_{\rm actual}\sum_{i,j,k}q_iq_jq_k\,
 \kappa_{4,h(t)}(\sigma_x,\sigma_i,\sigma_j,\sigma_k)
 \kappa_{4,h(t)}(\sigma_y,\sigma_i,\sigma_j,\sigma_k),\qquad
 \mathcal T_t(b)=b^{\mathsf T}\Gamma(t)b .
\]
\(\Gamma\) 是 Gram 矩阵，故半正定；半正定性不保证每个非对角元非负，也不保证
\(0\le a\le w\Rightarrow\mathcal T_t(a)\le\mathcal T_t(w)\)。

固定三角形
\[
 \mu(\sigma)\propto
 e^{J\sigma_1\sigma_2+H\sigma_0(\sigma_1+\sigma_2)},\qquad
 \tanh J=\tfrac12,\quad\tanh H=\tfrac25 .
\]
取 \(0<\varepsilon<24/25\)，
\[
 w=(1,\varepsilon,\varepsilon/3),\qquad
 a=(1,\varepsilon,0),\qquad
 \lambda=\max_iF_i=1+\frac{20}{27}\varepsilon,\qquad q=w/\lambda ,
\]
\[
 V=1+\frac{40}{27}\varepsilon+\frac{41}{27}\varepsilon^2 .
\]
原 \(w,q\) 适配且每个 \(q_i>0\)。截短源 \(a\) 不在同一 \(q\) 下单独适配：
\(q_2F^a_2=q_2(5/9+11\varepsilon/18)>0=a_2\)。
反例仅需要原源适配，绝未隐藏第二个适配假设。

### 6.1 强根钉住的精确弱对张量

取 \(t_\varepsilon=10\log(1/\varepsilon)\)，用同一原自旋和三个独立高斯终端噪声实现真正的实际法。有限分区增量似然证明，完整 Brownian 路径与终端数据给相同后验。此时强渠道使 \(\sigma_0h_0\to+\infty\)，两个弱场趋于零；两种强根符号的四阶 cumulant 相同。

条件于 \(\sigma_0=+1\)，弱对满足
\[
 m=\tfrac59,\quad E\sigma_1\sigma_2=\tfrac{11}{18},\quad
 v=\tfrac{56}{81},\quad c=\tfrac{49}{162}.
\]
四阶值为
\[
 A=\kappa_4(1,1,1,1)=-\tfrac{224}{2187},\quad
 B=\kappa_4(1,1,1,2)=-\tfrac{98}{2187},\quad
 C=\kappa_4(1,1,2,2)=\tfrac{833}{4374}.
\]
有序三指标类型 \(111,112,122,222\) 的重数是 \(1,3,3,1\)。记 \(r=1/3\)、\(D=4374\)，其两个相关 Gram 极限为
\[
 \gamma=AB(1+r^3)+3BC(r+r^2)
       =-\frac{3419024}{27D^2},\qquad
 \beta=B^2+3rC^2+3r^2B^2+r^3A^2
       =\frac{20318683}{27D^2},
\]
\[
 2r\gamma+r^2\beta=-\frac{195461}{243D^2}<0.                    \tag{37.7}
\]

### 6.2 全部强渠道项与源方向的严格余项

含指定强根位置的任何四阶 cumulant 绝对值至多 \(14v_0\)，包括重复根位置。原实际法中
\[
 E_{\rm actual}v_0\le\varepsilon^{5/\lambda}.
\]
这是用单独强渠道的 MMSE 上界推导出的真实输出期望控制。全部含强根的 \(19\) 个有序观察三元组总贡献至多
\(3724\varepsilon^{5/\lambda}\)；除以 \(q_1^3\) 后趋于零。另有
\[
 |\Gamma_{02}(t_\varepsilon)|
 \le196\Bigl(\sum_iq_i\Bigr)^3\varepsilon^{5/\lambda},
\]
故 \(\Gamma_{02}/(\varepsilon q_1^3)\to0\)，因
\(5/\lambda-3\to2\) 及 \(5/\lambda-4\to1\)。

在差 \(\mathcal T(w)-\mathcal T(a)\) 中，源 \(0\) 的平方、源 \(0,1\) 交叉项和源 \(1\) 的平方精确相消；不是声称它们分别可忽略。因此
\[
 \boxed{\ \frac{\mathcal T_{t_\varepsilon}(w)
                 -\mathcal T_{t_\varepsilon}(a)}
                 {\varepsilon^2q_1^3}
 \longrightarrow-\frac{195461}{243\cdot4374^2}<0.\ }            \tag{37.8}
\]
这否定未加时间限制的源系数单调推理。它不否定预先固定的小时间区间中的另一命题，不比较 \(\mathcal T(t)/T_0\)，不等同于 PM 的特定 \(Y_u\) 家族，也不构成原 \(\mathbb Z^3\) 目标的反例。NH 的端点适配与凸性证明仍然有效。

## 7. 来源、审查、版本和并发边界

NH 的正文、source、freeze、完整审稿、审稿来源分别为 \(470,443,358,206,1445\) LF；AO 对应为 \(263,158,166,144,552\) LF。每包只有 gram_pair_review40 的一票完整非作者数学审查。root、complex_strip_author 及其子代理 /root/complex_strip_author/same_component_moment_check41 的推导和核算均属于作者工作。root 已完整亲读两包最终审稿及来源，并分别形成 \(179\) LF 与 \(170\) LF 的接收记录；当前路径及嵌套来源身份全部匹配。来源文件中的历史 pending、早稿身份和读取失败保留原样，后续接收记录只陈述新的状态。

本批以上一已实际发布的第36批为基线：提交 0c7f9cd6f8fe60090d97f31fb9605d104a560dd3，自有树 3d9603437b9c98be05df24b1c4ec04ea22b01b8f，共 \(577\) blobs、\(6\) 子目录、\(583\) 条完整树项。root 已完整读取其 \(343\) LF 发布回读，核对全部树项及 \(13\) 件不可变 raw 内容。第36批发生过一次未保留精确退出码/错误文本的进程名读取失败，后来用 /proc 的 PID 与 comm 读取及重新读取远端修复；该实际失败历史已留在第36批发布记录，不能写成零失败。

第37批初始只读核对在 12:40:27 UTC 观察到同一 main、自有树全 \(583\) 项一致，记录 \(13\) 个同等地位 unit 的目录元数据和 \(17\) 个 PID/进程名条目。这是新的树与并发迹象核对，不声称新读完其他 unit 的证明正文。旧会话后台是否完全停止、旧未发布工作是否恢复仍为 UNKNOWN；观察到树一致并不证明后台终止。

本报告第一次草稿构造因 JavaScript 原始字符串模板中未转义的 Markdown 反引号而在解析阶段失败；执行体未运行，未写任何文件。随后以只读检查确认预期草稿路径不存在，再安全重建。该事件留在第37批作者历史中，不与早期 NH 冻结构造失败或第36批进程读取失败混合。

计划发布范围为本 unit 内四份原文/审稿的字节相同复制、本报告、报告审查、合并来源、来源绑定审计，以及五份必要导航。共 \(8\) 个新增文件和 \(5\) 个导航修改，预期 \(13\) 条 changed paths，完整自有树为 \(585\) blobs、\(6\) 子目录、\(591\) 条树项；其余 \(572\) 个既有非导航 blobs 不变。实际发布前重新读取 main 与完整自有树，按最新父提交制作只含本 unit 路径的候选树，使用带 expected parent 的非强制更新，发布后回读完整树及所有 changed raw 内容。其他 unit、根级指南、人工状态文件和所有既有冻结内容保持原有身份。

## 8. 下一条真正需要补齐的桥梁

对原归一化，初始完整四阶能量是 \(T_0=6V_RJ_3(R)\)。本批支付的
\(\sum_kq_ka_k^2\) 或 \(\sum_kq_kF_k^2\) 尚未控制为 \(C T_0\)，所以绝对 Hessian 积分和 (37.6) 不能自动转成 RP/PF/PM/CV 所需的相对预算。下一步必须在原源、原速率、实际后验和均值后平方的结构中，控制正时间的完整张量或原联合似然；AO 排除了一个无条件全时间源序捷径。

后续另一个发展编号50的零场高阶能量工作不属于本批采纳范围，不作为上述任何证明的前提。即使将来通过独立审查，初始导数也仍须另证尺度一致的正时间余项。跨过这一预算桥梁以后，原题的正幅度、固定纯幂、全网格及全部矩极限、OS 公理、非高斯性和特殊共形协变性仍须分别完成，不能由本批局部成果替代。

原问题仍 OPEN。本报告及两组采纳边界已由非作者 gram_pair_review40 完整审查并给出 PASS；第一阶段审稿为18022 bytes／148 LF，SHA256 6d7715c1e56470b5c387531efb5decb1afe975c97e58439630bbfb9940067b1d。最终来源、复制和导航另行核验；报告各阶段不增加 NH、AO 或祖先的数学票，实际发布以其后独立读回记录为准。
