# QRC 接续：原查询恢复、已支付清除与正响应缺口

**Unit：Ising 3.3.3。日期：2026-10-12 UTC。原始问题：OPEN。**

本批次把原来需要正下界的根响应，精确分成了“在同一个实际剩余电流上恢复查询边所产生的有符号物理方差差”和“删除终端完整分量的清除损失”。后者已由原四阶缺损支付，恢复差的负部也同时受到控制。因而在所声明的缺损趋零家族中，足够的原根响应由恢复差的正部决定；这个正部的宏观正下界仍未证明。

**接收已完成：完整非作者审查通过，原作者实际接受，root 直接接收与冻结完成；发布与读回结果另见实际回执。**

完整正文、全部形成记录、完整非作者审查和实际处置均保留原字节。入口为[本批完整包](../input/original-query-restoration-and-paid-terminal-clearing/index.md)、[QRC 正文](../input/original-query-restoration-and-paid-terminal-clearing/qrc-author/query-restoration-variance-and-paid-terminal-clearing.md)及[完整独审](../input/original-query-restoration-and-paid-terminal-clearing/qrc-review/complete-independent-review.md)。后到的 F5/FQE、QF45 和 WD 各按自己的确切概率律、假设和来源角色接收，不据 unit 名称排序，也不把它们的已有审查票转成本 unit 的新票。

## 1. 原目标及本批解决的局部问题

[原任务](../ENTRY.md)要求处理临界自由、零场、最近邻三维 Ising 的同一个体场：固定正的纯幂归一化，维数处于指定区间，全部正实网格的唯一广义随机场极限和全部实 Schwartz 混合矩收敛，且同一极限非高斯，并满足所要求的 OS、聚类、光滑分离关联及完整允许的共形协变。有限图上的恒等式、一个尺度家族的响应或某个测试的非零极限，都不自动完成这个联合命题。

此前 GEO 批次已经定位了原池几何中的若干不能单独承载持续贡献的部分。本批进一步问：若从删除查询边后的原残余分量中寻找响应，把这些分量接回去以后到底增加了什么？QRC 回答了这个问题的精确核分解与误差预算，并证明“取所有初始终端分量响应的最大值”这个看似较强的证书仍不足够。它没有将下界证书的局限误报为整个响应的上界。

## 2. 同一原实验中的恢复恒等式

沿用 QRC1–6 的原实验：两个独立的有序源先验、原有源加真空整数流、普通同步 NS 完成、实际粗奇偶记录和完整整数观测记录。令 \(F\) 为实际查询边，\(H=G\setminus F\) 保留所有顶点，\(m\) 为同一次实现的真实剩余双电流。实际正查询块为 \(T\)，完整原根 \(K\) 正好是 \(H\) 上所有与 \(T\) 相交的完整原分量之并。

令 \(\mathsf A_L(n)\) 表示原分量着色、原等色增广和首自旋核中的第一副本磁化二阶矩；所有比较均除以原始 \(V\)，删边图不重新归一化。定义
\[
C_{\rm res}=\frac{\mathsf A_G(N)-\mathsf A_H(m)}{V},
\qquad
D_H(m,T)=
\frac{\mathsf A_H(m)-\mathsf A_{H\setminus K}(m|_{H\setminus K})}{V}.
\]
完整分量删除使 \(D_H(m,T)\ge0\)。每条查询边都触及已暴露根核，因此 \(G\setminus K=H\setminus K\)，给出 QRC10：
\[
\boxed{r_K^G=C_{\rm res}+D_H(m,T).}
\]
这里没有抽取一个新的剩余电流，也没有把删边图上的新自旋作为实际输出。一般的原分量融合不能保证未加符号的方差增加，所以 \(C_{\rm res}\) 必须保留符号。

## 3. 清除预算、恢复正部和可观测能量

选择 \(j\) 严格限定为 RPF 已证明粗奇偶可测的实际 whole-chi 或投影 minimum-hit 完成，可再乘同一信息域中的 \([0,1]\) 掩码，并满足 \(0\le j\le B\)。不是任意看到了全部整数或未暴露未来的有界选择。记
\[
Z=j\,\frac{W_E}{\lambda_R},\quad
p=\tanh^2\beta_c,\quad m_j=E_Pj,\quad
\mathcal C_\pm=E_P[Z(C_{\rm res})_\pm],\quad
\mathcal R=E_P[Zr_K^G].
\]
在所采用的完整临界 Gaussian 源中，QRC14、17 给出
\[
\varepsilon_T:=E_P[ZD_H(m,T)]
\le\frac{\sqrt2 B}{p}\sqrt{\delta_R},
\qquad
\mathcal C_-\le\varepsilon_T,\qquad
\boxed{\mathcal C_+\le\mathcal R\le\mathcal C_++\varepsilon_T.}
\]
证明先在固定粗记录和真实 padding 下平均实际残余真空流，再平均 padding，最后对所得的 \([0,1]\) 命中函数使用 Cauchy。逐实现的 \(D_H\) 并没有被假设为至多 \(1\)。一般有限图保留实际 \(E_PW_E^2/\lambda^2\)，不套用临界 Gaussian 的专门常数。

已有原池比较因此保持同样的概率律和观测，得到 QRC19、21：
\[
\mathcal J\ge p^2\mathcal R\ge p^2\mathcal C_+,
\qquad
\mathscr E_{\rm nat,pool}\ge
\frac{\alpha^2p^2\mathcal C_+^2}
{m_j+2B\alpha/p+2B\alpha^2/p^2}.
\]
后一式来自实际正查询块的原高斯统计，分子是 \(p^2\)。质量、强度和尺度的成本都显式保留；零质量不形成归一化条件概率，零强度使下界为零。

这确实提供一个具体的足够目标：
\[
\liminf E_P\!\left[
j\,\frac{W_E}{\lambda_R}
\left(\frac{\mathsf A_G(N)-\mathsf A_{G\setminus F}(m)}{V_R}\right)_+
\right]>0
\]
须在所需同一原选择家族上证明。QRC 没有支付这个前提，也没有证明某个缺损趋零家族存在。若 \(B\) 随尺度变化，清除误差消失需要 \(B_R\sqrt{\delta_R}\to0\)；固定 \(B\) 的条件不能无代价移植。

## 4. 两个经过证明的方向限制

**初始最大值仍由清除预算控制。** QRC24–26 允许从任意一个接触 \(T\) 的初始残余分量出发，沿真实正查询图逐步恢复，并得到最终根响应至少为这些初始响应的最大值。恢复过程中其他分量的系数可能变化，所以不能把初始响应直接相加。

若 \(M_E\) 为接触整个原池 \(E\) 的初始残余分量系数最大值，QRC27–28 进一步证明
\[
0\le E_P[ZM_E]\le
\frac{\sqrt2B}{p^{3/2}}\sqrt{\delta_R}.
\]
该指定下界证书在固定 \(B\) 的缺损趋零家族中消失。由恢复本身生成的响应不在这个最大值里；此式不对 \(\mathcal J\)、\(\mathcal R\)、\(\mathcal C_+\) 或最优原池预测能量给上界。

**恢复方差可以真正为负。** QRC29–32 给出有限简单自由图、统一正耦合、预先固定的普通查询顺序、真实正概率整数记录，以及严格正源系数，使
\[
\mathsf A_G(N;w)-\mathsf A_H(0;w)\le-127/1024<0.
\]
原生成先验和独立目标先验均有正质量。该例否定的是这类有限普通记录上的无符号恢复单调性；它没有宣称所需保留 IRM 密度在此记录上为正，更不是临界最近邻 \(\mathbb Z^3\) 的反例。

## 5. 后到来源如何改变可用工具

### F5/FQE：原池矩已加强，小量上界仍有额外输入

本批保存 [F5 正文](../input/original-query-restoration-and-paid-terminal-clearing/peer331-f5-fqe-source/sources/f5-main.md)、[FQE 正文](../input/original-query-restoration-and-paid-terminal-clearing/peer331-f5-fqe-source/sources/fqe-main.md)、各完整审查及实际作者接受；接收深度见 [root 来源接收](../input/original-query-restoration-and-paid-terminal-clearing/peer331-f5-fqe-root/root-reception.md)。

F5 保留有限自适应步骤的显式谱范数条件和真实有限归一化，再在原临界全源、原完整根/池中支付一致五阶矩。其四阶尾部与一致可积性可用；五阶一致可积、指数矩和免费逆质量成本并未随之得到。源绑定中的原文与有限相对链接映射均保留，15 对原/目标体的逐字可逆关系已独立核对。

FQE 在原完整观测中允许较一般的预颜色 \(j\in L^q\)，\(q>5/3\)，并使用
\[
p_q=\frac{10q}{3q-5}.
\]
例如 \(q=2\) 时需 \(p_q=20\)。其上界的小量参数是
\[
s_R=\delta_R+\operatorname{Var}_{B_R}\rho_R,
\]
而不只是 \(\delta_R\)。原池五阶矩支付了相应原尾部，附着密度仍有真实的 \(L^2\) 与质量成本。因此仅凭四阶缺损趋零，尚不能宣称这项完整观测上界也趋零。本批接收来源本身不增加独立审稿票；来源接收报告中的跨文接口仍保留其零新增审查票的范围。

### QF45：真空标签的修正秩有用，但物理核接口未建立

[QF45 完整来源接收](../input/original-query-restoration-and-paid-terminal-clearing/peer338-qf45-root/root-reception.md)保留真实真空 HT 标签律及独立新 FK 样本的线性纤维界。其有效秩是 \(n-k-(c_H-1)\)，不能漏掉确定性删边图分量数带来的修正。该来源已明确保留宏观代价振幅的缺口。

QF45 与 QRC 各自的“真实”指各自定义的实验。前者的真空标签加独立新 FK 样本，没有被证明等同于后者所选双电流记录后的原物理输出。没有免费更换条件核，也没有用标签事件的正概率代替带源权响应的正尺度振幅。

### WD：精确识别完整原池的弱剂量系数

[WD 全文与原整审、实际作者接受](../input/original-query-restoration-and-paid-terminal-clearing/peer336-wd-root/root-reception.md)在一个固定原 IRM 走廊上，把实际原池高斯能量的弱剂量系数识别为
\[
\mathcal H=\int\sum_{z,t\in E}
\frac{w_z w_t}{\lambda_R^2}
\left(\frac{E[jU\sigma_z^1\sigma_t^2\mid\beta]}{E[j\mid\beta]}\right)^2
E[j\mid\beta]\,dP^\beta .
\]
选择固定于剂量参数之前，且隐藏选择必须留在条件分子内。其显式多项式误差由分别固定阶的矩支付，不要求从多项式矩推出指数矩；它同时给出实际可观测的有界二次型符号测试。

WD 还把 \(\mathcal H\) 分成旧标量 \(\mathcal J^2/m_j\)、记录间标量方差及一个正交矩阵平方范数。其已证明的标量消失结论只覆盖前两个部分，完整条件矩阵的宏观正质量仍未证明。这里按来源的精确范围接收；新形成、尚未审查的矩阵强化不混入本批 QRC 的已审结论。

## 6. 接收、限序和继续推进

QRC 唯一新证明作者为本会话 /root/positive_response_recovery，完整非作者审查人为 /root/blc_adoption_recovery。其先冻结纯旧来源准备，再收到完整候选；完整 QRC1–33、全部未编号论证、十组请求和完整后到 VB 比较均已审查，必改、阻塞、未解决数学异议和候选修补均为零。root 的接收和发表不构成第二张审稿票。其他 unit 文中相同的 /root 名称属于那些来源会话，不据名称继承作者或审稿角色。

临界通行依赖明确的完整分量合同：保留内部整数及完整零边界，先固定有限删边图、源标记和实尺度，完成外体积、完整分量和全可和源的恢复，再让尺度在全部正实数中变化。局部有限边收敛单独不够。固定删边集的双真空零边界条件有正概率；对有限颜色约束的条件化也保留其实际正概率，未偷换成无成本的大规模条件化。

本轮已有准备同时推进两条尚未完成的新工作：原恢复正部的宏观正质量，以及真实完整增广记录后颜色条件律能否支付额外方差。形成记录和后到来源接触保存在各自新目录，未当作已审成果；它们也不追溯改写本次 QRC 冻结。下一步要支付的是同一原实验中的尺度不等式，随后仍要解决原题的固定纯幂、唯一全网格场律及完整共形/OS 等其余要求。

发布以最新远端 main 为父提交并再次核对本 unit 树。其他十三个 unit 和共享文件只读保留；旧后台是否彻底停止仍 UNKNOWN，未确认的旧续接没有被计入成果。所有收到的 helper 均仅保存为惰性文本。执行限于 root 自行编写并完整阅读的文件、JSON、字节身份和可逆文本装配；没有运行数学程序。完整发布结果、实际逐文件读回及远端树保持情况由随后生成的真实回执记录，不在这里预写成功。
