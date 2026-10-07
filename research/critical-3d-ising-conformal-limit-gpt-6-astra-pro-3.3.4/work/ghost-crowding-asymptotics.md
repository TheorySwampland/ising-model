# 原源 ghost 拥挤概率的一阶振幅与稀事件 Palm 传递

2026-10-07 UTC，第十一批，Ising 3.3.4；作者 root。有限图定理，随后按先外盒后实尺度的顺序用于原临界自由态。不是临界四阶正振幅下界。

本稿将同批 [GG 的完整 Palm 及六阶分解](ghost-critical-geometry.md)、上批 [GI 正活动展开](green-interaction-transfer.md)，与已在 [scale-transfer §5](scale-transfer.md) 采用的 Camia–Jiang–Newman 零场 Ursell 单调性组合。新增的是实际拥挤事件的系数 \(1/3\)、显式相对误差、所有拥挤组件数的阶乘矩上界，以及四腿组件形状的 Palm 传递。主源本次重新打开 Theorem 1、Theorem 2 的加权源说明与重复指标证明段；不声称从头新证该已发表定理。

## 1. 有限模型与真实 ghost 实验

令 \(H\) 为任意有限图，\(k_e\ge0\) 为有限铁磁耦合，原态为自由、零场 Ising。取非零非负源 \(w\)，保持其系数在所有剩余诱导图上不变。记
\[
M=\sum_xw_x\sigma_x,\quad
V=E_HM^2,\quad D=-\kappa_{4,H}(M),\quad
\delta=\frac{D}{2V^2}\in(0,1],\quad t=Vh^2.
\tag{GA1}
\]
孤点重复源已包含，故 \(D>0\)；也可由后文源及耦合单调性比较到独立自旋的 \(2\sum_xw_x^4\)。全文 \(h\ge0\)。\(h=0\) 的计数全为零，需归一的有限场 Palm 律只在 \(h>0\) 定义。

给图添加一个 ghost 顶点，并以 \(hw_x\) 将它接到每个源点，抽两条独立无源电流。删除 ghost 及相邻边后，保留内部两电流并集的每个完整连通分量 \(K\)，包括孤点。这个组件与 ghost 相连的总重数为 \(2r\)，每种颜色的腿数均为偶数。令
\[
C_{2r}=\#\{\hbox{具有恰 }2r\hbox{ 条 ghost 腿的完整组件}\},
\quad C=\sum_{r\ge2}C_{2r},\quad E_{\rm crowd}=\{C\ge1\}.
\tag{GA2}
\]
不同的 \(C_{2r}\) 不被当作独立变量。四腿组件只算一次，腿数按原整数电流的重数计算。

写 \(Z_0(H)=2^{-|H|}Z_{\rm spin}(H)\)，\(\phi_H(h)=E_He^{hM}\)。GI 的内部分量正活动 \(a_r(K)\) 保留全部内部源分配和电流重数；外部真空权给
\[
A_r(H)=\sum_{K\ne\varnothing}
 a_r(K)\frac{Z_0(H\setminus K)^2}{Z_0(H)^2},
\quad A_1=V,\quad A_2=D/6.
\tag{GA3}
\]
这里 \(a_r\) 已抽出 \(h^{2r}\)。\(r\ge2\) 时不能把两颜色强行简化成“一个 sourced 加一个 vacuum”。

令 \(Q_4\) 为零场四腿活动的归一完整组件律：
\[
Q_4(K)=\frac{6a_2(K)Z_0(H\setminus K)^2}{D Z_0(H)^2}.
\tag{GA4}
\]
它不同于普通两腿 \(Q=Q_H^w\)，也不同于独立四端点的条件分布。若 \(D_K=H\setminus K\)，令
\[
J(K)=1-\frac{V_{D_K}}V,\qquad
R_h(K)=\frac{\phi_{D_K}(h)^2}{\phi_H(h)^2}.
\tag{GA5}
\]
\(J\in[0,1]\)。零剩余源时 \(\phi_{D_K}=1,V_{D_K}=0,D(D_K)=0\)，不定义其不存在的归一组件律。

## 2. 使用的六阶输入及其常数

同批 GG 从同一个正活动展开得到
\[
\kappa_6(M)
 =12V^3E_QJ^2+2V\{D-E_QD(D_K)\}
 =15V^3E_QJ^2+\frac{45}{2}A_3(H).
\tag{GA6}
\]
活动交换还给
\[
E_QD(D_K)=D\,E_{Q_4}\frac{V_{D_K}}V.
\tag{GA7}
\]
root 另行核算 GA6：二腿 Palm 的 \(h^4\) 系数给第一式；在 \(\phi_H^2\) 的 \(h^6\) 系数中分别保留三个二腿组件、一个四腿加一个二腿组件、一个六腿组件，得到第二式。具体中间量为
\[
T_3=E_Q\left[\left(\frac{V_{D_K}}V\right)^2
             -\frac{D(D_K)}{2V^2}\right],
\]
\[
[h^6]\phi_H^2=V^3/6-VD/12+\kappa_6/360
=V^3T_3/6+VE_QD(D_K)/6+A_3.
\]
与第一式联立即
\[
D-E_QD(D_K)=\frac32V^2E_QJ^2+\frac{45}{4V}A_3.
\]
因此没有遗漏四加二组件的次序或 \(1/6\) 系数。GG 的正文及独立检查负责完整组合证明；此处写明实际引用的接口。

加权 Lee–Yang 分解给
\[
D=12\sum_j y_j^{-4},\quad
\kappa_6=240\sum_j y_j^{-6}
 \le240(D/12)^{3/2}.
\tag{GA8}
\]
由 GA6 第一式及 GA7，
\[
\boxed{E_{Q_4}J\le c_6\sqrt\delta,\qquad c_6=10/\sqrt6.}
\tag{GA9}
\]
例如 \(\kappa_6\ge2VD\,E_{Q_4}J\)，将 \(D=2\delta V^2\) 代入 GA8，正好得到所示常数。六阶正分解另给
\(E_QJ^2\le(8/(3\sqrt6))\delta^{3/2}\)；本稿的一阶拥挤估计只需要 GA9。

GA8 对一般非负实权成立，不能将 \(w\) 默认为整数。有限源磁化是有界对称随机变量；加权 Lee–Yang 零点位于虚轴，零权点由极限处理；其偶的指数型整函数的成对 Hadamard 分解是
\[
\phi_H(h)=\prod_j(1+h^2/y_j^2).
\tag{GA10}
\]
原点非零，可能的线性整因子由偶性消去；二次整因子与有限磁化的指数型增长不相容。于是 \(\sum y_j^{-2}=V/2<\infty\)，在固定实紧集上可逐项求导。相关加权源的一级定理见 [Camia–Jiang–Newman](https://arxiv.org/html/2207.12247v2) Theorem 2 证明开头及其引用的加权 Lee–Yang 结果；GG 的源表另给产品分解的读取范围。

## 3. 零场未归一缺陷对删域的点态控制

Camia–Jiang–Newman，Theorem 1 对每条铁磁边给
\[
\partial_{k_e}(-\kappa_4(\sigma_{x_1},\ldots,\sigma_{x_4}))\ge0,
\tag{GA11}
\]
允许所有重复指标；同时这些负四阶累积量非负。对任意确定 \(K\subset H\)，先把源系数变成 \(w1_{H\setminus K}\)，因四阶多项式的系数非负，缺陷不会增加。再把跨 \(K\) 与内部 \(K\) 的边耦合降为零。GA11 保证缺陷仍不会增加；被删块源为零、独立自旋因子归一为一，故
\[
\boxed{0\le D(H\setminus K)\le D(H).}
\tag{GA12}
\]
由 GKS 同理有 \(V_{H\setminus K}\le V_H\) 和
\(1\le\phi_{H\setminus K}(h)\le\phi_H(h)\) 对 \(h\ge0\)。

GA12 是未归一 \(D\) 的单调性。它不声称 \(\delta_{H\setminus K}\le\delta_H\)：方差的平方也在变化。旧 scale-transfer 的归一反例及相关失败记录保持有效。之前的实际删除平均收缩可以由此得到一个更强的点态来源，但上批正活动交换提供的独立证明也保持有效；本文不更改那些历史文本。

\(\log(1+x)\le x\) 与 \(\log(1+x)\ge x-x^2/2\) 对所有 \(x\ge0\) 成立。应用于 GA10，
\[
h^2V_H-\frac{h^4D_H}{12}\le
\log\phi_H(h)^2\le h^2V_H.
\tag{GA13}
\]
因此 GA12 给逐组件密度夹逼
\[
\boxed{\quad
e^{-tJ(K)-\delta t^2/6}\le R_h(K)\le1.
\quad}
\tag{GA14}
\]
即使删域的规范后缺陷变大，GA14 仍使用原 \(D,V\)，没有更换基准。

这一输入在初始思考中曾暂缺：只用方差损失小不足以直接比较两个完整磁场配分函数；以零场未归一缺陷的真实单调性补足后才获得 GA14。一次有限模型数值筛查没有发现反例，但不作为证明；正式证据是 GA11–GA13。

## 4. 实际拥挤组件的强度与阶乘矩

标记一个四腿完整组件并对其余图保留全部磁场活动，正的分量展开给任意非负 \(f\)
\[
E_h\sum_{K:\,4\ {\rm legs}}f(K)
 =h^4A_2(H)\,E_{Q_4}[f(K)R_h(K)].
\tag{GA15}
\]
等式中的其余组件可以有任意偶数腿；并未限制成零场或二腿。取
\[
b=\frac{\delta t^2}{3}=\frac{h^4D}{6},\qquad
\theta_h=E_{Q_4}R_h,
\]
便有
\[
E_hC_4=b\theta_h,\quad
e^{-c_6t\sqrt\delta-\delta t^2/6}\le\theta_h\le1.
\tag{GA16}
\]
下界由 GA14、GA9 及 Jensen 给出。它改进上批仅用 \(R_h\ge e^{-t}\) 的固定常数界。

所有拥挤组件总数还可从真实场响应控制。GG 的两腿 Palm 恒等式及 ghost 总次数求导给
\[
E_hC_2=h^2\operatorname{Var}_{H,h}(M),\quad
E_h\sum_{r\ge1}rC_{2r}=hE_{H,h}M.
\]
故
\[
E_h\sum_{r\ge2}rC_{2r}
=hE_hM-h^2\operatorname{Var}_h(M)
=4h^4\sum_j\frac{y_j^{-4}}{(1+h^2/y_j^2)^2}
\le \frac{h^4D}{3}=2b.
\tag{GA17}
\]
于是
\[
E_h C\le b,\qquad P_h(E_{\rm crowd})\le \min(1,b).
\tag{GA18}
\]
这里的 \(1/3\) 只改进拥挤事件概率，不自动改进上批整个 marked-record 对 Poisson 律的 TV 常数。

同一估计适用于每个确定剩余诱导图 \(D'\)，且 GA12 使
\[
E_{h,D'} C\le h^4D(D')/6\le b.
\tag{GA19}
\]
现在按正活动展开依次标记 \(k\) 个不同拥挤组件。固定前 \(k-1\) 个组件后，余下被求和的部分正是同一场 \(h\)、同一源限制的剩余图气体；其期望拥挤数由 GA19 控制。Tonelli 与归纳给
\[
\boxed{\quad E_h(C)_k\le b^k,\qquad k=1,2,\ldots .\quad}
\tag{GA20}
\]
\((C)_k=C(C-1)\cdots(C-k+1)\)。这是一条阶乘矩比较，不假定随机组件独立，也不由它声称完整形状记录为 Poisson 过程。特别地，
\[
P(C\ge k)\le b^k/k!,\qquad
E(1+z)^C\le e^{bz}\quad(z\ge0).
\tag{GA21}
\]
有限图只有有限个内部组件，所以上式生成函数展开无收敛问题；其 bound 同样对所有有限图大小一致。

也可仅对四腿组件作该归纳，得到 \(E(C_4)_2\le b^2\)。没有把四腿 Palm 律换成零场二腿律。

## 5. 真实拥挤概率的首项系数

对任意非负整数 \(n\)，
\(1_{\{n\ge1\}}\ge n-\frac12(n)_2\)。结合 GA16、GA20，
\[
\boxed{
\left[b\,e^{-c_6t\sqrt\delta-\delta t^2/6}-\frac{b^2}{2}\right]_+
 \le P_h(E_{\rm crowd})\le\min(1,b).
}
\tag{GA22}
\]
左侧仅使用 \(\{C_4\ge1\}\subset E_{\rm crowd}\)，所以高腿组件没有被无意删去。以 \(1-e^{-x}\le x\) 展开，得到所有 \(h,\delta\) 都有效的加性估计
\[
\boxed{
0\le \frac{\delta t^2}{3}-P_h(E_{\rm crowd})
\le
\frac{10}{3\sqrt6}\,t^3\delta^{3/2}
+\frac19\,t^4\delta^2.
}
\tag{GA23}
\]
若右端或上界大于一，仍为正确但可能粗的估计。

因此对任意有限图／源序列，只要 \(\delta\to0\) 且 \(t\sqrt\delta\to0\)、\(t>0\)，
\[
\boxed{
P_h(E_{\rm crowd})=
\frac{\delta t^2}{3}\,[1+o(1)].
}
\tag{GA24}
\]
相对误差至多
\((10/\sqrt6)t\sqrt\delta+\delta t^2/3\)。固定 \(t\) 时绝对误差是 \(O_t(\delta^{3/2})\)。也允许 \(t\) 随序列增长，只要 \(t=o(\delta^{-1/2})\)；没有把临界窗口 \(t\asymp\delta^{-1/2}\) 的全部计数律声明为普适 Poisson 极限。

这个首项系数可由 \(n\) 个独立等权自旋核验：\(\delta=1/n\)，\(h^2=t/n\)。单点两 vacuum 的总腿数权是 \(\cosh^2h\)，拥挤概率为
\(1-(1+h^2)/\cosh^2h=h^4/3+O(h^6)\)。\(n\) 个独立组件故给 \(t^2/(3n)+O_t(n^{-2})\)，与 GA24 一致。校准不证明临界正下界。

同一例子还说明，上批**整个记录**的 TV 系数 \(1/2\) 一般不能一并改成 \(1/3\)。按 GI 将拥挤送入墓地，未拥挤时记录均匀排序的二腿组件和原有序端点；独立点的每个端点对是 \((i,i)\)。对 Poisson\((t)\) 个独立均匀点标记，全部标记互异的概率为
\[
q_n(t)=e^{-t}(1+t/n)^n.
\]
在每个互异的 \(m\) 点有序记录上，实际概率与 Poisson 标记概率的密度比为
\(e^t/\cosh^{2n}\sqrt{t/n}\ge1\)；Poisson 的重复标记记录在实际律下为零，而墓地在 Poisson 律下为零。差测度的负部恰是重复标记事件。因此
\[
\boxed{
\|\mathcal R_{n,t}-{\rm Poi}(t,{\rm uniform\ marks})\|_{\rm TV}
=1-q_n(t)=\frac{\delta t^2}{2}+O_t(\delta^2).
}
\tag{GA24a}
\]
这个完全有限的例子保持全部整数重数与真实记录规则，严格区分事件概率的 \(1/3\) 与完整记录距离的 \(1/2\)。它只校准有限图结论，不是对临界三维图的反例。

## 6. 四腿 Palm 形状的传递及异常事件

将 GA15 的强度测度归一成概率
\[
\widehat Q_{4,h}(dK)=\frac{R_h(K)}{\theta_h}\,Q_4(dK).
\tag{GA25}
\]
这是先按四腿组件个数 size-bias、再标记一个四腿组件的 Campbell-Palm 律。它不是未经说明的“给定有拥挤后随便取一个组件”。

因为 \(0<R_h\le1\)，\(R_hQ_4\) 同时被 \(Q_4\) 和 \(\widehat Q_{4,h}\) 支配，公共质量为 \(\theta_h\)。所以
\[
\boxed{
\|\widehat Q_{4,h}-Q_4\|_{\rm TV}
\le1-\theta_h
\le c_6t\sqrt\delta+\delta t^2/6.
}
\tag{GA26}
\]
这是完整四腿组件形状的比较，前提是使用准确四腿 Palm；与普通二腿历史完整形状的 \(W^2\) 代价不矛盾。

还可把真实拥挤事件中“出现至少一个六腿或更多腿组件”的概率估为
\[
P_h\left(\sum_{r\ge3}C_{2r}\ge1\right)
\le \frac13 E_h\sum_{r\ge3}rC_{2r}
\le\frac23\,b(1-\theta_h),
\tag{GA27}
\]
因为 GA17 的左侧减去 \(2EC_4\) 至多 \(2b-2b\theta_h\)。而 GA20 给
\(P(C\ge2)\le b^2/2\)。因此在 \(\delta\to0,t\sqrt\delta\to0\) 时，给定拥挤，以概率 \(1-o(1)\) 出现**恰好一个四腿组件，其余组件只有零腿或二腿**。此结论仅是低强度稀事件的结构；未排除该四腿组件形状在空间尺度上退化，也未给它宏观直径的下界。

## 7. 原完整 Gaussian 源与量词

用于原模型时，对每个固定实 \(N\) 和有限自由盒 \(H\) 取
\(w_N(x)=e^{-|x|^2/(2N^2)}1_H(x)\)，在该有限图中用其实际 \(V_H,D_H\) 定义 \(\delta_H\) 和 \(h_H=\sqrt{t/V_H}\)。先让 \(H\uparrow\mathbb Z^3\)。固定 \(N\) 的完整源属于 \(\ell^1\)，其二、四、六阶矩由外盒自旋矩和源尾控制收敛，所以 \(V_H\to V_N,D_H\to D_N,\delta_H\to\delta_N>0\)。

有限场概率 \(P_{N,H}\) 在本稿不预先被替换为某个未构造的全局无限组件事件。GA22–GA23 对每个 \(H\) 一致，故其上下极限都满足相应原 \(V_N,D_N\) 的界。特别是对任意实 \(N_j\to\infty\)、\(\delta_{N_j}\to0\)、\(t_j>0\)、\(t_j\sqrt{\delta_{N_j}}\to0\)，先取每个固定 \(N_j,t_j\) 的外盒上下极限，再取 \(j\to\infty\)，都有
\[
\frac{\liminf_H P_{N_j,H}}{\delta_{N_j}t_j^2/3}\longrightarrow1,\qquad
\frac{\limsup_H P_{N_j,H}}{\delta_{N_j}t_j^2/3}\longrightarrow1.
\tag{GA28}
\]
点态对 \(H\) 的大小条件允许依赖 \(N_j,t_j\)；没有指定未证的统一盒半径比例。若另外已构造其极限概率，当然可用同一式，但本证明不需要这一额外构造。

固定 \(t>0\) 时，上批 I10.1 已把 \(\delta\) 与拥挤概率作上下常数比较；本批 GA23 确定了小缺陷极限的首项。它仍是一个**校准定理**。证明原临界 \(\liminf_N\delta_N>0\) 需要同一固定 \(t\) 的真实拥挤正概率或另一项未归一正响应；GA23 不提供这个绝对下界。

## 8. 来源、失败记录与复核边界

* GI：上批原 ghost 正活动、\(A_2=D/6\)、完整外部配分因子，保持原数学稿及独审不变。
* GG：同批真实两腿 Palm、GA6–GA9 的六阶分解；root 已重算其必要系数，本稿另须非作者复核。
* [Camia–Jiang–Newman, arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2)：重新读取 Theorem 1（全部重复源）、Theorem 2 的非负实权源说明及 §4 的重复源归纳。零场 pair interaction 条件完全满足；本稿没有把它误用于有符号源或有场 Ursell 单调性。该一级结果早已在本 unit 的 scale-transfer §5/S2 中登记，本文的采用不是新发现或新单调性证明。
* 初始候选“仅凭 \(E_{Q_4}J\) 小就有整个磁场配分函数近似”没有直接采用；GA12–GA14 补足了必要的未归一四阶预算。一个基于 FK martingale coupling 的替代方案未经本稿证明，未作为依据。
* 本文结论不覆盖完整 marked Poisson 记录的改进 TV 常数，不控制普通端点历史的条件几何熵，不从 \(A_3\ge0\) 推断所有高阶活动等于同阶 cumulant，也没有把 \(\delta\to0\) 的条件推演当作原问题的最终结论。


