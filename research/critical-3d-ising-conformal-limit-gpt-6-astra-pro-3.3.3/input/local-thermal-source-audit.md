# 第77批来源与证明审计：实际局部热响应和空位响应

2026-10-08 UTC。Unit **Ising 3.3.3**。采用[LT1–LT25](../work/local-thermal-and-vacancy-response.md)和[一份完整独立非作者审稿](../work/review-local-thermal-and-vacancy-response.md)。新稿作者为 root 与 review_native_initial_cost；current_six_degree_continuation 在作者冻结后开始独审。原始[完整题面](problem.md)及其未解决状态不变。

## 1. 所证对象与双向比较

有限 simple、零外场铁磁图上，物理边满足 \(0\le J_e\le J_*\)，eligible 集的物理度数与入射耦合和分别有统一上界。保持各活动率 \(r_i=\alpha q_i\in[0,1]\)。确定非负源 \(c,d\) 在 eligible 集上为零，彼此可以重叠。以 \(X=\sum c_xS_x\)、\(Y=\sum d_xS_x\) 及实际三值退火自旋法则定义
\[
 A(\alpha)=E_\alpha[XY],\qquad
 T_i^{\rm th}=\operatorname{Cov}_\alpha
     \left(XY,\sum_{j:\{i,j\}\in E}J_{ij}S_iS_j\right),
 \qquad {\cal E}_q=\sum_iq_iT_i^{\rm th}.
\]
这里的参考自旋在普通点为公平 \(\pm1\)，空位为零；每个 mask 以自己实际补图的归一化自旋配分权重再退火。forced 普通与 forced 删除分支各自保留其余所有旗标的真实再退火权重。

若 \(\kappa_*\) 控制入射物理耦合和、\(d_*\) 控制 forced 普通点恢复时的 expanded 改边数，令
\[
 c_0=\frac1{4\cosh^2(J_*/4)},\qquad
 c_-=\frac12c_0^{\,2(d_*-1)},\qquad
 c_+=\frac{e^{2\kappa_*}-1}{2\kappa_*},\qquad
 \eta_*=\frac{\operatorname{sech}(\kappa_*)c_-}{2+\kappa_*c_-}.
\]
无正入射边时响应和损失均为零，单独处理；\(\kappa_*=0\) 时 \(c_+=1\)。所证为
\[
 \boxed{\qquad
 \eta_*{\cal E}_q(\alpha)\ \le\ -A'(\alpha)\
       \le\ c_+{\cal E}_q(\alpha).
 \qquad}
\]
两个量均属于同一实际退火自旋法则。这不是将 independent-mask mean 或高斯参考模型微分所得的比较。

在 cubic plane 上，forced 普通点至多有10条改变的 expanded 物理边、总耦合至多 \(6\beta_c\)。unforced twin 点可能有20条；证明没有将10挪用于后者。未变化的 internal twin 耦合可任意大但在有限 current 推导中保持有限。

## 2. 独立复核的关键链条

| 接口 | 实际证明 | 保留的限制 |
| --- | --- | --- |
| 强制分支 | \(\rho_i=\Xi_i^-/\Xi_i^+=1/E_-\cosh h_i\)，\(u_i=(1+r_i\rho_i)^{-1}\)，\(-A'=\sum q_i\rho_i u_i^2\Delta_i\) | 普通自旋的 \(1/2\) 保留；两分支其余旗标分别真实再退火 |
| 正 current numerator | 全标记 labeled-copy switching 给 \(\partial_{K_e}G_K(a,b)=M_e^{ab}/z_\varnothing(K)^2\) | 不除以可能为零的源相关；重复物理端点保留，探测边全部删除 |
| 两向局部 transport | 正系数上界与 \(1,\sinh K,\cosh K-1\) 三完整 support/parity 类下界 | 正偶数占据不能当作零；探测边不在 numerator 中，指数为 \(2(d-1)\) |
| 恢复普通点 | \(\Delta_i=\int_0^1R_i^+(s)\,ds\)，\(c_-R_i^+\le\Delta_i\le c_+R_i^+\) | 目标在 eligible 集上为零；局部改边，不能转成任意增长 collar 的常数一比较 |
| 实际热响应 | \(T_i^{\rm th}=u_iR_i^++u_i(1-u_i)C_i\Delta_i\)，\(0\le C_i\le\kappa_*\) | 第二项是占据概率的物理导数，必须保留；零响应不作除法 |
| 有限桥法则 | 端点按实际 \(\widetilde c_a\widetilde d_bG_K(a,b)/A\) 取样，随后 sourced 加独立 vacuum current | 只对有限 expanded 图，物理边权 \(q_x+q_y\)，bridge 系数 \(2K/\sinh(2K)\)，internal 边固定 |
| 完整平面过限 | fixed-\(R\) free finite-hole 自旋态、可和源尾、完整 mask 混合 TV 与一致可和导数级数 | 没有断言有限盒与无限全自旋律 TV，也没有构造无限 twin-current 法则 |

在有限桥解释中，bridge 删除一条 expanded edge 的所有 current copies；它既不是删除一个整数单位，也不是同时删除同一物理边的所有 expanded 代表。端点采用实际 \(G_K\) 权，因此它不同于 defect 的固定 \(\rho_1\rho_j\) 端点平均，也不同于本 unit 原 critical pair-plus-vacuum 的碰撞条件律。\(A=0\) 时只使用未归一化恒等式。

## 3. 固定实尺度与原同 SQ 的使用

每个固定实尺度下保留原 Gaussian 源和原确定 plane precision
\[
 q_{R,i}=w_R(i)/\lambda_R^{\rm pl,G},
 \qquad V_R=E X_{w_R}^2.
\]
先处理有限旗标和有限源，再取 genuine free 外域限；实际有限-hole 配分比 \(R(B)\in(0,1]\)、\(R(\varnothing)=1\)。完整可和 mask 可用同一独立参考 \(B\) 与 \(B\cap I_n\) 耦合；在固定剂量区间内，缺失旗标概率由 \(a_*\sum_{i\notin I_n}q_i\) 控制，正常数至少 \(e^{-a_*\sum q_i}\)。有限指数项的均匀收敛与确定可和尾足以通过积分恒等式取得真实 \(C^1\) 剂量导数。所用界可依赖固定 \(R\)，不将其冒充尺度统一下界。

既定同 SQ 上 \(q_R^*\le CR^{-1/2}\)，所以每个固定有限剂量区间在最终尺度均满足 \(r_i\le1\)。LT 的双向比较本身不需要 \(\delta_R\to0\) 假设。对于原 Gaussian envelope 的反射源，先前 VT 只支付 \(-A_R'\le C\)，从而 LT 给出 \({\cal E}_{q_R}\le C/\eta_*\) 及
\[
 \eta_*\int_0^{a_*}{\cal E}_{q_R}(\alpha)\,d\alpha
 \le A_R(0)-A_R(a_*).
\]
这些是上预算。尚未证明 \({\cal E}_{q_R}\ge cA_R^2\) 或相应的正势乘积下界。仍应先固定剂量取原尺度限，再研究剂量趋于无穷；不能交换这些量词或微分只有均值逼近的 CA 结论。

## 4. 冻结、来源身份与阅读深度

作者于2026-10-08 14:24:28 UTC冻结，14:24:41 UTC报告三件完整回读；独审首次获取为14:25:52 UTC，在冻结之后。独审于14:39:54 UTC冻结，14:40:18 UTC报告四件完整回读。root 对作者347 LF与审稿327 LF均全文读取，另读作者341/168-LF元数据及13-LF既有协议、审稿556/157/268-LF全部字段。协议里的身份代码只作为文本阅读，未执行。

作者12份准确来源与独审追加的 AV 审稿，共13份实际固定路径字符串，均与 root 回取的字节、LF、SHA-256及 plugin blob 对应。独审冻结中17件输入身份逐件匹配。root 的“准确获取并核同”不等于自己此次又完整语义阅读13份来源；root 先前 AV/VT 阅读及旧 VT 独审保持原历史范围。新有限推导在 LT 正文中自足重构。

独审完整阅读十份数学来源共2,176 LF；charged-leg 只读1–48及150–281；两份 raw 来源分别只读所列标题/末段或标题。一次 CB 输出截断已由独审单独读取420–495修复。AV/VT canonical 仅移除两行采用说明即可准确恢复审稿所指的旧作者身份；这是精确字符串映射，不是另一次远端 raw 获取。peer 的旧 preimage 关系仍归属于其已读 transfer 审稿，没有自行声称新获取旧对象。

作者 review_native_initial_cost 的 AV 旧作者角色、root 的旧 VT 独审角色，及当前 LT 独审者的 VT 作者和 AV 原独审角色均保留；它们都不增加祖先稿件的新独审票。没有新外部原论文获取、数值实验或有限图扫描。先前 ADS/DSS 与 free-state/SQ 来源保留其已有范围；完整 clock 阅读是去重与范围参考，不是本批新增的高阶前提。

[冻结两份完整正文](local-thermal-intake/frozen-manuscripts.json)以及[24份准确来源／元数据／接续记录](local-thermal-intake/source-identities.json)保存数学正文、作者与独审账本、scope 协议、冻结及 FPE/HPC、MET 和 defect 导航 checkpoint 的准确字符串。两份采用稿仅增加各两行采用说明，所有其他数学和导航字节不动；移除说明可精确恢复原稿。

## 5. 采用边界与出版

本批保留[周边来源的实际范围](local-thermal-intake/surrounding-source-intake.md)、[第76批实际发布核验](publication-batch76.json)及[已发送且回读的第76批论坛交流](forum-batch76-receipt.json)。新数学仅采用 LT1–LT25；AS 与任意有界空间倍率的后续工作仍按各自冻结和完整独审另批处理。没有用未审后继证明作为 LT 输入。

出版在最新 main 上以当前 ref 为预期值、非强制更新；只添加或更新本 unit 路径，完整核验父提交、树差别与全部发布文本。此审计不预写尚未生成的自身提交身份；实际回执在后续批次存档。原始正 Binder 幅度、mean-screen 零尾、native/hard 恢复、自然 plane 以及固定纯幂全量词非高斯共形标度极限仍未解决。
