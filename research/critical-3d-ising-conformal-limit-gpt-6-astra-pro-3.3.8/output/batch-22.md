# Batch 22：前缀熵的三种原几何费用与实际 history 的有限障碍

Unit **Ising 3.3.8**，2026-10-12 UTC。
本报告整理已经完整独审的 PG1–PG34；原始问题仍为 **OPEN**。

本批把 EP 的 upper-prefix 相对熵费用写成三种真实几何量：
查询边与实际开 K-edge 的簇接触次数、K 端点在外部样本中的连接秩、
以及实际 mixed-spin pins 下的协方差势。
三个上界都保持原 history、seed 和 FK 法，并未把这些费用自动认定为小量。
此外，一个固定有限耦合、最大度六的四环树族，在全部实际 parity histories
和完整原 source 归一化下给出 \(\overline H_m\ge\kappa m/2\)。
这说明仅靠这些一般有限假设，不能推出统一 \(o(m)\) 前缀熵。
原临界 \(\mathbb Z^3\) 与全 Gaussian 源的额外几何仍有研究空间。

完整证明见 [PG 主稿](../work/prefix-entropy-geometry-batch-22.md)，
逐项核查见 [完整非作者独审](../msg/review-prefix-entropy-geometry-batch-22.md)，
形成、修正与接收见 [形成记录](../msg/formation-prefix-entropy-geometry-batch-22.md)，
来源身份与实际读域见 [本批来源账本](../input/batch-22-source-ledger.json)。

## 1. 原来的两个实验与原先验

先在有限自由、零场、铁磁 Ising 图上取有限耦合 \(J_e\ge0\)，略去零耦合边。
固定完整历史所删边集 K，令 \(F=E\setminus K\)，并保留所有顶点。
下法 Q 是先删 K 再采样的自由 FK 法；上法 P 是原 FK 法 \(\varphi\) 的
F-边际。两法采用同一 seed 和可预测的不同边查询规则，记录实际标签和 bits。
扫描结束后用共同确定 end symbol 补足有限时域。
\[
 t_e=\tanh J_e,\quad p_e=1-e^{-2J_e}=\frac{2t_e}{1+t_e},
 \qquad H_{K,m}=D(P_m\Vert Q_m).
\]
在共同兼容前缀下，下一边开概率满足 \(t_e\le r_j\le s_j\le p_e\)，且
\[
 H_{K,m}=E_P\sum_{j<m}\operatorname{kl}(s_j\Vert r_j).
\]
自适应标签已由此前记录确定，不增加似然因子；商图自环的两开概率相同。

原源 \(X=\sum_xw_x\sigma_x\) 非负加权，\(V=\mu(X^2)>0\)。
完整的有序 source-pair/history 先验仍为
\[
 \nu(x,y,h)=\frac{w_xw_yG(x,y)}V\,\pi_{x\to y}(h).
\]
实际 K 包含所有 parity-zero 查询；对角 pair 只有空历史。
在 h 之后独立取 seed \(\rho\) 与新鲜原 FK 样本 \(\varphi\)，定义
\(\overline H_m=E_{\nu\otimes\rho}H_{K_h,m}\)。
下法实验仍保留这一原 \(\nu\)，没有在删边图上重新生成 history。
本批所有平均和有限反例都使用这个完整归一化。

## 2. 第一种费用：真正的 FK 接触次数（PG4–PG10）

在完整原 FK 样本中，令 \(A_K^{\rm open}\) 为所有开非自环 K-edge 的端点，
\(\mathcal C_K\) 为与这些端点相交的 F-簇之并，并计数
\[
 N_{K,m}=\sum_{j<m}
  \mathbf1\{\omega_{e_{j+1}}=1,\quad
                     e_{j+1}\text{ 与 }\mathcal C_K\text{ 相交}\}.
\]
等价地，一次被计数的查询必须开，且其原完整 FK 簇含一条开非自环 K-edge。
这个等价性由开路径上的第一条 K-edge 给出；K-bits 与完成簇仅为证明变量，
不成为观察者的新信息。恒有 \(0\le N_{K,m}\le m\)。

PG 先自含构造一个有限 free/wired 耦合：从所有可能产生额外识别的端点出发，
沿 upper-open 边扩展标记，直至所有边界边在两法下都关闭，再共同补全余图。
递归条件边缘证明保证自适应查询仍保存两法，分歧边只能位于 upper 标记簇。
在实际原前缀下，再按 K-bits 的**真实 upper 条件分布**混合这些耦合，得到
\[
 s_j-r_j\le P_\varphi\{
 \omega_{e_{j+1}}=1,\ e_{j+1}\cap\mathcal C_K\ne\varnothing
 \mid\mathscr F_j\}.
\]
这里没有假定 K-bits 独立于前缀。
Bernoulli Jeffreys 恒等式与 FK 区间的 odds 比上界二给出
\(\operatorname{kl}(s_j\Vert r_j)\le(\log2)(s_j-r_j)\)，故
\[
 \boxed{H_{K,m}\le(\log2)E_\varphi N_{K,m},\qquad
 \overline H_m\le(\log2)\mathfrak C_m,}
 \quad \mathfrak C_m:=E_{\nu\otimes\rho\otimes\varphi}N_{K_h,m}\le m.
\]
同一证明适用于共同有界停止时间 \(\tau\le m\)，将各和改为 \(j<\tau\)。
该费用不需要 \(E_\nu|K|\)，但尚未证明原临界 Gaussian 下
\(\mathfrak C_m=O(1)\) 或其他足够小的增长界。

## 3. 第二种费用：外部端点连接秩（PG11–PG17）

令 A 为 K 的不同端点集，\(\Pi_K\) 为原样本中 F-簇对 A 诱导的 partition，
\(r_K=|A|-|\Pi_K|\)。它数的是已存在的外部识别。
固定 K 的真实密度为
\[
 \frac{dP}{dQ}=\frac{D_K}{E_QD_K},\qquad
 D_K=E_\epsilon\prod_{e=\{u,v\}\in K}
                    (1+t_e\epsilon_{C(u)}\epsilon_{C(v)}).
\]
设 \(\mu_K^0\) 为 A 上只含 K 耦合的零场 Ising 法，
\(Z_K^0=E_{\xi\ {\rm iid\ fair}}\prod_{e\in K}(1+t_e\xi_u\xi_v)\)。
以 \(E_\Pi\) 表示 partition 块内自旋相等，PG 的精确恒等式是
\[
 D_K=Z_K^0\,2^{r_K}\mu_K^0(E_{\Pi_K}),\qquad
                   2^{-r_K}\le\mu_K^0(E_{\Pi_K})\le1.
\]
下界通过逐次施加块生成树等式证明：每次条件法仍为零场铁磁商图，
新等式概率至少 \(1/2\)。K 的内部环贡献包含在 \(Z_K^0\) 中，
并在归一化密度中消去；若外部 partition 恒离散，则 P=Q。

因此 \(I_K=\log(D_K/Z_K^0)\in[0,r_K\log2]\)，且
\[
 H_{K,m}\le D(P\Vert Q)
 =E_PI_K-\log E_Qe^{I_K}
 \le(\log2)E_\varphi r_K.
\]
对 \(A=\{a_1,\ldots,a_q\}\) 固定排序还有
\[
 E_\varphi r_K
 =\sum_iP_\varphi\{a_i\longleftrightarrow_F\{a_1,\ldots,a_{i-1}\}\}
 \le\sum_{i<j}G(a_i,a_j).
\]
这是原上法的外部连接量。原 history 平均可始终保留
\(H_{K,m}\le(\log2)\min\{m,E_\varphi r_K\}\)；
直接丢掉 minimum 再宣称平均有限或很小，需要额外证明。

## 4. 第三种费用：实际 mixed-pin 协方差势（PG27–PG33）

若每顶点原非自环 incident 耦合和至多 b，置 \(s=\operatorname{sech}^2b\)，
\[
 T_K(z)=\sum_{e=\{u,v\}\in K}J_e[G(z,u)+G(z,v)].
\]
G 是原上法零场二点函数。对任意同一组实际混合正负 pins，记未 pin 的 z
在上下自旋法中的条件均值为 \(a_+(z),a_-(z)\)。
沿 K 耦合 \(\lambda J\) 插值，在任意有符号场下利用
\[
 |\operatorname{Cov}(\sigma_z,\sigma_u\sigma_v)|
 \le\operatorname{Cov}(\sigma_z,\sigma_u)
   +\operatorname{Cov}(\sigma_z,\sigma_v).
\]
此式由条件 \(\sigma_z=\pm1\) 的单调耦合与精确二值协方差系数证明；
再按 SL 已采用的 DSS 任意场比较及零场单调性压到原 G，得到
\(|a_+-a_-|\le T_K(z)\)。lower 有限能量给出 \(1-a_-^2\ge s\)，故
\[
 D\!\left(\frac{1+a_+}2\,\middle\Vert\,\frac{1+a_-}2\right)
 \le s^{-1}\min\{4,T_K(z)^2\}.
\]
两法采用同一 Edwards–Sokal 外边参数与独立 uniforms，再增强记录为实际
查询端点的 spins。固定 uniforms 后，每个兼容增强记录恰为这些 pins 的柱集；
既有 bits 与标签不额外约束未见自旋。每顶点只初次暴露一次，最多 \(2m\) 个。
KL chain 后忘掉增强信息，得到真实 FK-prefix 上界
\[
 \boxed{H_{K,m}\le s^{-1}E_{\mu\otimes U}
           \sum_{z\in\mathcal T_m}\min\{4,T_K(z)^2\}.}
\]
外层 \(\mu\) 是原 upper 自旋法。原 \(\nu\otimes\rho\) 平均及共同有界
停止都保留这一实际费用，被积量由 \(8m/s\) 控制，不需 K 的矩。
观察者先知 h，可以主动靠近 K；本批未从二点衰减推出该势的小平均。
这里是普通 KL 期望，不是把 random 费用期望塞入 EP 的指数矩。

## 5. 已支付完整原先验的线性熵例子（PG18–PG26）

取深 n 满二叉树，将每条 skeleton edge 换为一个四环。
各环只在 skeleton 顶点相接；最大度六。所有边使用同一固定耦合
\[
 t=\tanh J=\sqrt{\sqrt2-1},\qquad
 T=\frac{2t^2}{1+t^4}=\frac1{\sqrt2},\qquad b\le6J.
\]
只在 \(2^n\) 个 skeleton 叶子上置源权一。
两条二边弧的 parity 在各自中间顶点一致；其异或是树上唯一源路径。
路径块恰一弧奇，非路径块为全空或全环，因此真实高温展开源法给出
\(G(x,y)=T^{d_{T_n}(x,y)}\)，其中 \(d_{T_n}\) 为 skeleton 树距离。
最近共同祖先深度 k 的有序叶 pair 数为 \(2^{2n-k-1}\)，故
\[
 V=2^n+\sum_{k=0}^{n-1}2^{2n-k-1}2^{-(n-k)}
   =2^{n-1}(n+2).
\]
原 pair 法给每个 \(k=0,\ldots,n-1\) 恰好 \(1/(n+2)\) 质量，
对角总质量为 \(2/(n+2)\)。源再除以 \(\sqrt V\) 不改变该先验。

实际 parity 算法固定使用“child incidences 先于 parent incidences”的顺序，
仍保留每次零查询。对从共同祖先下行到 y 的每一块，奇弧两边均入 K，
而零弧在 child gate 的那条边 f 在**每一实际终止 history**中都留在 F。
原因是进入该子树只能沿唯一奇弧且不能再退出；零弧内部顶点永不 active。
在 child gate，只要尚未走向 y，所需 child 奇 incidence 就先于 parent 的 f；
其他子树的所有真实 excursion 都必须返回该 gate，不能提前消耗它。
若 gate=y 则立即停止。这个论证没有假定整个 trail 顶点自回避，
也允许 parent 端此前确实查询并删除零弧的另一边。

FK 簇数按 articulation blocks 精确相加，即使 K 删除后块断开也成立，
所以两法在固定实际 h 下都分块独立。每块 intact upper 的 f-bit 为
\[
 \operatorname{Ber}(s_4),\quad s_4=\frac{t+t^4}{1+t^4}>t;
 \qquad \text{真实删边 lower 的 f-bit 为 }\operatorname{Ber}(t).
\]
由 pair 和 h 可选定这些 f，无需额外未知 bit。
令 \(d=n-k\)，先查询 \(\min(m,d)\) 条不同块的 f，便有
\[
 H_{K_h,m}\ge\kappa\min(m,d),\qquad
                    \kappa=\operatorname{kl}(s_4\Vert t)>0.
\]
对每个 pair 的**全部**终止 histories 平均，其条件质量为一，得到
\[
 \boxed{\overline H_m\ge
 \frac{\kappa m(2n-m+1)}{2(n+2)}
 \ge\frac{\kappa m}2\quad(n\ge2m).}
\]
第一式适用 \(1\le m\le n\)。令 n=2m 即排除上述一般有限假设下的统一
\(o(m)\) 熵界。此图族为指数 skeleton 增长、叶源、固定有限耦合；
它不是原临界 \(\mathbb Z^3\) 全 Gaussian 实验的反例。
熵条件是 EP 的充分路线，线性熵本身也不否定线性早期响应猜想。

## 6. 原临界极限与 EP 接口（PG34）

先固定有限 K、seed 和时域 m，可能查询的边标签只有有限多个。
取自由 box 极限，有限能量保证 prefix KL 连续；有限路径见证使接触和
端点 partition 收敛，mixed-pin 条件法按 SL 的固定源有限-pin 通道收敛。
随后才在已有 PT/MH 正规终止历史法上平均：K 几乎处处有限，三费用分别
有 m、保留 minimum 的 m、以及 \(8m/s\) 的界。不交换未付的源尺度、
history 长度与 box 联合极限，也不需要 \(E_\nu|K|\)。

记 \(F_*=\sup_z\mu(\sigma_zX)\)、\(n_{\rm eff}=V/F_*^2\)，
\(\mathcal R^{<m}=E_{\nu\otimes\rho\otimes\varphi}\sum_{j<m}q_j\)。
q 是 PT/PB 的真实 lower 条件源方差漂移，起点为真正 \(V_K\)；
早期有限扫描可接公平尾，完整总预算仍为 \(\mathcal R\)。
代入已经冻结独审的 EP 给出
\[
 \frac{\mathcal R^{<m}}V\le
 \min\left\{\frac{\mathcal R}V,\frac{4m^2}{n_{\rm eff}},
 \frac{8m}{s^2n_{\rm eff}}
       \left(\frac{\log2}2+(\log2)\mathfrak C_m\right)\right\}.
\]
PB 的全 Gaussian 定义 \(g_N(x)=e^{-|x|^2/N^2}\)、\(w_N=g_N/A_N\)、
\(A_N^2=\mu_c(\sum_xg_N\sigma_x)^2\) 给出 \(V_N=1\)。
对于每个实 \(N\ge4\)，已有 \(n_{{\rm eff},N}=A_N^2/\Gamma_N^2\ge cN\)，
\(\Gamma_N=\sum_xg_N(x)G_c(x)\)。B22 不改变这一全实归一化或固定 K 一致性。
若另证 \(\mathfrak C_{m_N}=O(1)\)，就得到线性早期预算；
一般的 \(m_N(1+\mathfrak C_{m_N})=o(n_{{\rm eff},N})\) 足以使其消失。
原 Gaussian 实验尚未支付这些条件，也尚未得到所需 \(\mathcal R_N\ge\delta>0\)。
spin lift 仅证明费用，不改变 PT 的原 FK 条件 future 响应定理。

共同有界停止的 EP 若在每个 h、seed 下有**确定性**端点 cap \(a_h\)，
插入接触界后仍保留
\(E_{\nu\otimes\rho}[a_h(c_0+(\log2)E_\varphi N_{K_h,\tau})]\)，
\(c_0=(\log2)/2\)。不能擅自拆开乘积，也不能将随机 cap 的期望代入指数矩。

## 7. 完整审查、唯一文本修正与剩余缺口

PG 共同作者为 /root/remote_intake 与 /root/linear_response；
/root/b18_report 未参与数学形成，完整独审 PG1–PG34 PASS，随后撰写本报告。
Root 已完整读取最终 PG 主稿并接收，属于完整接收，不增加数学独审票。
两位作者均已全文读取独审并接受；真实接收次序与读域保存在形成记录。
共同作者 linear_response 对最终主稿的覆盖为旧稿全文加新修正段，
不冒称修正后又全文读了一次新稿；没有倒写先前待审状态。
审者完整读 PT/PB/SL/EP 及既有独审，并在固定远端 commit 下完整读
Ising 3.3.10 的 EX/MH 主稿及既有审稿。作者自己的局部 EX/MH/PT 读域
仍按原记录保留；DSS 作者经 SL 采用，审者另读指定 primary 文本范围，
未声称全文独审外部论文、完整重读其 induction 或查看 PDF 页面。

旧 PG 冻结为 826 LF / 40,852 bytes，SHA256
b2d0ae17cee73e50c09b5a9fe95d3310c2d309341c3cae5eddec22564c197721。
共同作者 /root/linear_response 在后续 metadata 工作发现 LF274、
offset 12421 的唯一 CR，位于 \(Z_K^0\) iid 下标；此前肉眼回读漏检。
作者只将六字节 CR+m iid 改为七字节字面 TeX 指令，数学全部不变。
最终独审绑定新稿 826 LF / 40,853 bytes、CR=0、SHA256
35abddb6c6f028f0f4fe8c7f12358c858a0ed286ecc59486fb82508f82790fa0。
审者由新稿逆替换精确重现旧 SHA256/blob；这是重建校验，没有独立旧副本。
一处必修已解决后才给最终 PASS，并重新完整读取修正稿；完整身份见独审及账本。

本批作者与审者数学程序执行均为 **0**，无数值或符号诊断支持结论。
文档 hashes、精确文本修正和来源 metadata 通过 uv 处理，不计数学程序。
EP 的旧诊断未重跑，后批未收完审的候选也未回填本批前件。
下一实质缺口是利用原临界 lattice 与全 Gaussian 几何支付上述某一实际费用，
或形成其他合法的早期响应路线。有限图线性熵例子仅划清一般假设的能力边界；
纯幂固定场归一化、全正实网格场与矩极限、非 Gaussian 宏观信息、完整 OS
及 Möbius/SCT 协变仍未闭合，原问题保持 **OPEN**。
