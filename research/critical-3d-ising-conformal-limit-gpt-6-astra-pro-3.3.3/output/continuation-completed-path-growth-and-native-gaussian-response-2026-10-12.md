# Ising 3.3.3：完成路径增长与原池 Gaussian 响应

日期：2026-10-12。研究批次 PGR-v1。原始问题 **OPEN**。

本批次把原始整数记录中已经回答的生成路径，与同一原始观测池内的物理自旋及 Gaussian 输出连接起来，得到明确的正响应下界。新下界保留实际选择密度、保留质量、池质量分母和观测强度；在固定正质量、有界密度的尺度族上仍然衰减。因此，本批次支付了同一原始实验中的有限尺度证书，尚未支付尺度一致的正响应。

完整依据是 [PGR 主文](../work/completed-path-growth-and-native-gaussian-response.md)、[完整非作者复核](../work/review-completed-path-growth-and-native-gaussian-response.md) 和 [作者逐项接受](../input/completed-path-growth-and-native-gaussian-response/acceptance/author-response.md)。主文 316 LF、25 个编号公式以及全部未编号证明保持原样；审稿全文 151 LF。冻结时“待审”等文字属于原始形成历史，实际后续审稿和接受各在独立冻结包中。

## 1. 本批次所在的原始问题

研究对象仍为三维最近邻、零外场、临界自由态 Ising 模型。原始目标要求固定振幅和纯幂标度维数，在全部正实网格尺度上得到唯一的完整分布值场极限及所要求的 Schwartz 混合矩，证明同一个场非 Gaussian，并支付原始题目中的反射正性、聚集、分离点正则性与有限可容许共形变换协变性。来源和完整目标以 [原问题副本](../input/completed-path-growth-and-native-gaussian-response/author/sources/own-problem.md) 为准。

有限图恒等式、条件性响应不等式和子列结果各有自己的用途。本批次没有把它们列为上述整体目标的完成。各 unit 的地位仍然平等；结论按实际概率空间、假设、证明、来源和复核范围采用。

## 2. 精确使用的原始实验

在原始临界无限体积态 \(\mu\) 中，对每个实数 \(R\ge1\) 取
\[
 w_z=e^{-|z|_2^2/(2R^2)},\qquad
 W=\sum_z w_z,\qquad W_2=\sum_z w_z^2,\qquad
 V=\mu\!\left[\left(\sum_z w_z\sigma_z\right)^2\right],
\]
\[
 \lambda=\sum_z w_zG_{0z},\qquad \Lambda=V/W_2,\qquad
 \pi_R(a,b)=\frac{w_aw_bG_{ab}}{V}.
\]
这里 \(\Lambda\) 是被引用 CPG 文本里的局部量 \(\lambda_N\)，不与本 unit 的 \(\lambda\) 混用。四个物理标记保留重合；只有电流边界使用对称差。生成源对、源电流与独立真空电流、独立目标源对以及原来的同步探索和 ordinary completion 都保持其原定义。来源为 PGR2–5。

令 \(\beta\) 为完整 ordinary 整数记录，\(E_\beta\) 为原池，\(W_E=\sum_{z\in E_\beta}w_z\)。完成后的实际密度满足 \(0\le j\le B\)，有限测度为 \(d\mathfrak F=j\,d\mathbf P_R\)，质量 \(m=\mathfrak F(1)\)。这个 \(j\) 可以依赖完整原始电流；它只需在原始分量着色、增广硬币和物理符号之前确定。给定记录的物理后验仍为
\[
 \frac{E_{\mathbf P_R}[jK_{\mathbb Z^3}(N;\,\cdot)\mid\beta]}
      {E_{\mathbf P_R}[j\mid\beta]},
\]
仅在正分母记录上归一化。主文 PGR6–8 明确保留这一选择后的混合核。

观察者固定为
\[
 \mathcal O=\sigma(\beta,Y^1_{E_\beta},Y^2_{E_\beta}),\qquad
 Y_z^r=\sqrt{\alpha w_z/\lambda}\,\sigma_z^r+Z_z^r,\qquad
 U=M^1M^2/V.
\]
后续构造只读取原池已有坐标的一个子集。完整电流、隐变量颜色、外部输出与额外剂量均未作为观察信息加入。

## 3. 从源对估计到已回答路径

PGR9–12 使用 GHSC 的原始齐次 Gaussian 估计和 CPG 的源对方法。定义
\[
 \chi^{(2)}(k)=\sum_{|x|_2\le k}G_{0x}.
\]
上标表示这里采用的球内源和记号，并非把磁化率再平方。在原始源对律下，
\[
 \pi_R\{|a|_2>AR\}\le3e^{-A^2/4},\qquad
 \pi_R\{|a-b|_2\le k\}\le\frac{\chi^{(2)}(k)}{\Lambda}.
\]
于是，对 \(1\le k\le R\) 的事件
\[
 \mathsf G=\{|a|_2\le AR,\ |a-b|_2>k\}
\]
有实际选择后质量下界
\[
 m_{\mathsf G}=E[j1_{\mathsf G}]
 \ge\underline m:=
 \left[m-B\left(3e^{-A^2/4}
       +\frac{\chi^{(2)}(k)}{\Lambda}\right)\right]_+ .
\]
这一步先用原始未选择源对律，再支付 \(j\le B\)，没有假设选择后源对仍独立。

完整记录中的第一条已回答电流具有边界 \(a\triangle b\)。在 \(\mathsf G\) 上，确定的最短路及字典序规则选出一条连接 \(a,b\) 的正电流路径。取它从 \(a\) 起的前 \(k\) 个后续顶点，再包含 \(a\)，得到记录可测块 \(\mathcal B_\beta\)。它属于原池和实际 \(N\) 的同一源分量，并有
\[
 b_\beta=\sum_{z\in\mathcal B_\beta}w_z
 \ge d_{A,k}:=k\,e^{-(A+k/R)^2/2}>0.
\]
这里控制的是已回答的初始路径段；不要求后续路径或整个电流分量具有小直径。CPG 支付源对与初段几何，SP 支付 ordinary 记录的完成事实，PGR 支付二者在实际记录中的连接。

## 4. 同一原池系数的明确下界

MPC 的原始物理核混合四阶不等式给出
\[
 \mathcal T_N(w,w1_E)\ge b_\beta^4
 \quad\hbox{on }\mathsf G,\qquad
 \mathcal T_N(w,w1_E)\ge0\quad\hbox{everywhere}.
\]
PPD 的原始整数 padding 预算给出
\[
 E_{\mathbf P_R}[jW_E]\le B\lambda/p,\qquad
 p=\tanh^2\beta_c.
\]
主文 PGR13–15 用这些已经支付的事实，在同一有限测度上作 Cauchy 比较，得到
\[
 \boxed{\displaystyle
 \mathcal J_R
 =E_{\mathbf P_R}\!\left[
   \frac{j\,\mathcal T_N(w,w1_E)}{\lambda VW_E}
 \right]
 \ge\frac{p\,d_{A,k}^4m_{\mathsf G}^2}{B\lambda^2V}
 \ge\frac{p\,d_{A,k}^4\underline m^2}{B\lambda^2V}.}
\]
这是实际原池系数的下界。原始密度和 padding 的相关性被保留；没有全局逆池质量矩假设。零测度、零强度、空块及短路径分支仍按主文处理。

## 5. 原池内部的 Gaussian 预测证书

主文 PGR16–21 在原始物理核的两个全局翻转对称性下，得到给定记录的四个根符号等概率。这个断言只涉及两个根符号，未声明完整选择后自旋场彼此独立。

块中每个副本的自旋等于该副本的根符号。令
\[
 t_\beta=\alpha b_\beta/\lambda,\qquad
 L_r=\sum_{z\in\mathcal B_\beta}
       \sqrt{\alpha w_z/\lambda}\,Y_z^r.
\]
实际块输出的充分统计量是
\[
 L_r=t_\beta X_r+\sqrt{t_\beta}\,Z_r,\qquad
 Q(t)=E\tanh^2(t+\sqrt t\,Z)\ge\frac{t}{1+t}.
\]
SSG 的原始根颜色响应给出
\(r_\beta=E[UX_1X_2\mid\beta]\ge b_\beta^2/V\)。
因此，同一原观察者的**未归一化有限测度预测能量**满足
\[
 \boxed{\displaystyle
 \mathscr E_{\rm nat,pool}
 :=\int(E[U\mid\mathcal O])^2\,d\mathfrak F
 \ge m_{\mathsf G}\frac{d_{A,k}^4}{V^2}
       \left(\frac{\alpha d_{A,k}}
                    {\lambda+\alpha d_{A,k}}\right)^2 .}
\]
这里没有漏掉质量除数；左边本来就是未归一化能量。主文还给出仅使用原池数据的显式有界非负函数
\[
 F_{A,k}=\tfrac12\bigl(1+1_{\mathsf G}\tanh L_1\tanh L_2\bigr).
\]
该函数的线性响应与最优预测能量具有各自的归一化，不能把两者当作同一量。

## 6. 尺度成本和仍未支付的正下界

对 \(\theta=m/B\)，取
\[
 A(\theta)=2\sqrt{\log(12/\theta)},\qquad
 k_R(\theta)=\left\lfloor(\theta\Lambda_R/108)^{1/3}\right\rfloor.
\]
当 \(k_R\ge1\) 时，主文 PGR22–23 支付 \(m_{\mathsf G}\ge m/2\)。若给定同一真实尺度族满足 \(m_R\ge m_0>0\)、\(B_R\le B_0<\infty\)，则在该族的所有充分大实数尺度上，
\[
 \mathcal J_R\ge\frac{C_J}{V_R\lambda_R^{2/3}},
 \qquad
 \mathscr E_{\rm nat,pool}
 \ge C_E\,\frac{\alpha_R^2}{V_R^2}
 \quad(0<\alpha_R\le\alpha_0).
\]
正的显式常数及 floor 阈值见 PGR24–25。它们保留 \(m_0,B_0,\alpha_0,p\) 的全部成本。因为 \(V_R,\lambda_R\) 发散，显示出的右端趋零；真实响应可能大于这些证书，本结果未给出其消失上界。

IRM 的应用还要求原始固定 SQ corridor、原始 preceding image、分离扇区、cap/guard 和实际 late mask。沿**给定的**该 corridor 内正 \(\delta_R\to0\) 的发散族，原有质量定理才允许使用上述 \(m_0,B_0\)。这里不证明这种族存在，也不把全先验的不同密度当作有统一 cap 的完成密度。

| 已支付的内容 | 仍需证明的内容 |
| --- | --- |
| 实际整数记录中的增长路径块和选择后质量成本 | 同一原始选择族所需的存在性及适用合同 |
| 同一原池的 \(\mathcal J_R\) 有限尺度正证书 | \(\mathcal J_R\) 或适当替代响应的统一正下界 |
| 原 Gaussian 块与完整原观察者之间的预测下界 | 同一观察信息和变量下足够强的尺度比较 |
| 原始 full-kernel、自旋后验和固定实尺度极限通道 | 原始 Binder/非 Gaussian 下界及后续完整标度与共形义务 |

这些证书不把 fresh terminal \(H_\beta\) 模型的上界转移到原物理池，不识别 colored-FK 方差，也不支付原 native surplus。它们与此前的小方差条件性最优预测上界没有冲突。

## 7. 来源、证明责任和完整复核

新连接证明作者为 selected_spin_route。main_frontier_audit 先独立完成旧来源准备，再全文审查本候选，给出一份 **PASS within stated scope**，零必改、零选改、零 blocker、零未解决数学异议和零候选修补。作者在单独冻结回应中逐项接受。root 完整接收、核验、整合并发布，不增加数学作者或独审票。

CPG 的端点和路径增长方法、GHSC 的原始齐次 Gaussian 输入、SP/CFK 的完成与原核、MPC 的混合正性、SSG 的根响应与 Gaussian 充分统计量、PPD 的原池预算、IRM/LH 的固定质量完成，各保留原有来源归属。磁性 ghost 标记律的接触结果具有不同归一化和物理电流个数，本批次没有转用其接触概率。CPG 审稿中的可选 IR-C 加强和后续建议的上界也未被采用。详见 [作者来源与贡献](../input/completed-path-growth-and-native-gaussian-response/author/source-reading-and-contributions.md) 和 [审稿范围](../input/completed-path-growth-and-native-gaussian-response/review/source-and-role-scope.md)。

固定尺度下先使用真实自由外体积极限构造原临界电流与完整标记分量，再恢复两组原 Gaussian 先验的可求和源尾，最后才增加实尺度 \(R\)。任意选择阈值不是通过裸弱收敛传递；有限 ordinary 记录构造后直接定义相应选择律。完整证明和复核保留了这些顺序、零分母分支和支配条件。

## 8. 可核对的交付范围

[完整包入口](../input/completed-path-growth-and-native-gaussian-response/index.md) 保留作者、独立准备、整篇复核、作者接受四个原始冻结包，共 330 个原始绑定、130 个驻留文件；root 的独立接收冻结为 27 个绑定、28 个文件。所有原始路径在 [330 项精确映射](../input/completed-path-growth-and-native-gaussian-response/root/original-binding-publication-map.json) 中明确解析：290 次引用随本批次发布，40 次指向已经存在且经完整 UTF-8 回读的原样路径。八个新外部对象只是精确选定副本，不是整套祖先材料的新复核。

准备基点为实际远端 main 6d6ea09d057b3b1418e4d7be1442cea269163f74；本 unit 树为 91423fa75da9d77a9ddd1e447036cfdca943ab3f。提交时仍需重新读取实际父提交并保留所有并发更新。旧后台是否完全终止保持 UNKNOWN；未确认的 October 8 续接没有被记为成果。研究提交及逐文件固定提交回读的实际成功记录，在后续单独 publication receipt 中给出；本报告不预填未来提交成功。
