# 原 native 内部路径族的核预算：形成 checkpoint

2026-10-13 UTC。独立形成者 /root/overlap_subdivision_review。此新节点在 NNK 最终完整审票的实际作者接收与 TPL 接收回读闭合之后形成；旧 native-separated-mark-path-budget-forming-checkpoint.md 保留原字节。本件当前是形成记录，不预签未来完整候选、独审或出版；没有未来审者被指定，也没有向潜在审者发送本推导。

## 1. 保留的原对象和选择

原 Q_w 是 NNK4 的有序物理 prior 加一条 sourced current 的完整 odd 边际；S 为原完整源组件，N=|S|。同一事件 A 强制 S subset Omega、N>n，源0<w<=1在Omega有w>=m>0。K是确定PSD且逐项非负的有限核。原临界应用仍用完整G_c上控原硬截断核，并保留全部ordered/on-site、原Gaussian、原N^-2和先固定实R通过有限盒的限序。

这里不再尝试对任意固定几何路径做全部奇偶翻转后迁移原分母。只在原 odd 图确实包含一条给定简单有向a–b路径gamma时，删除该路径的全部边。残余eta'=eta minus gamma是偶图且不含gamma边，原S恰为所有接触gamma的完整eta'组件之并。该操作是一一对应于“不含gamma”的零源奇图；精确权乘tau^gamma，不存在逆tau因子。

## 2. 已手工闭合的有限步骤

设不同触及组件为C_j，N=sum_j |C_j|。Hilbert-space Cauchy–Schwarz给
\[
\mathscr K(S)\le N\sum_j\frac{\mathscr K(C_j)}{|C_j|}.
\]
令
\[
\Psi_n(C)=\frac{\mathscr K(C)}{|C|\max(n,|C|)}.
\]
保留原N>n且N>=|C_j|后，
\[
\mathbf1_A\mathscr K(S)/N^2
\le\sum_{v\in V(\gamma)}
 \mathbf1_{\{C_v\subset\Omega\}}\Psi_n(C_v).
\]
同组件在右边重复出现只增加非负量，不需乘路径长度的第二份合并常数。

给确定的有限有向简单路径族Gamma（每条路径的两个物理端点由其方向确定），E_Gamma表示原完整odd图包含至少一条匹配其实际有序marks的Gamma路径。对非负量做合法union上界，并分别删除路径：
\[
E_{Q_w}[\mathbf1_A\mathbf1_{E_\Gamma}\mathscr K(S)/N^2]
\le\frac1{V_w}E_{\mu_0}\sum_{v\in\Omega}
 L_\Gamma(v)\mathbf1_{\{C_v\subset\Omega\}}\Psi_n(C_v),
\]
其中
\[
L_\Gamma(v)=\sum_{\gamma\in\Gamma:\ v\in V(\gamma)}
 w_{a(\gamma)}w_{b(\gamma)}\tau^\gamma .
\]
此处先保留“eta'不含gamma”的指示；在精确共同零源mu_0下改写后才丢弃该指示。原S与eta'组件并的恒等式仅在保留指示的项上使用。丢弃指示后的右边是上界，并未声称路径条件下的残余law无条件等于mu_0。

若对v in Omega有确定L_Gamma(v)<=A_Gamma w_v^2，则按完整零源组件做同一次根和。W_2(C)<=|C|，而sum_{v in C}w_v^2 sum_{y in C}K_vy>=m^2 mathscr K(C)，给
\[
\sum_v w_v^2\mathbf1_{C_v\subset\Omega}\Psi_n(C_v)
\le\frac1{m^2n}\sum_{v,y\in\Omega}w_v^2K_{vy}\mathbf1_{v\leftrightarrow y}.
\]
只在此最后非负分子添加vacuum并用旧G_H(v,y)^2，得到有限预算A_Gamma/(m^2 n V_w)乘上述确定G^2核和。整个证明没有将原N换成辅助正组件质量。

## 3. 已选的可付原分支

在三维原格点上，对每个有序a!=b取先第一坐标、再第二坐标、最后第三坐标的单调最短路径gamma(a,b)。它可连接任意分离marks，不要求邻接。长度ell的位移至多8 binomial(ell+2,2)种；每种位移的路径在固定v处至多ell+1种平移。因此tau_c<1给路径根负载的R无关有限常数
\[
\sum_{\ell\ge1}8(\ell+1){\ell+2\choose2}\tau_c^\ell<\infty.
\]
用w_aw_b<=1<=m_0^{-2}w_v^2即可满足上一节条件。由原n_R与NNK中的Gaussian/bubble/三次核界，得到该实际内部坐标路径分支的原核均值至多C R^{-1/3}(1+log R)，原onsite至多C R^{-1/3}。这是一项原非负部分的支付，不是原总均值。

该分支的实际概率也至多C_tau W_{2,R}/V_R<=C/lambda_R：固定marks时删除路径给tau^gamma P_{H\gamma}(empty)/P_H(empty)<=tau^gamma，再按位移及Cauchy–Schwarz求和。因而本节点不会把此分支说成A_R上的正概率载体。一般原odd图未必含这条规定的坐标路径；若Gamma取全部简单路径，原本未付的临界路径负载仍然未付。此有限预算没有绕过那个问题。

## 4. 形成、来源与下一项

本段实际全文重新读旧形成节点41LF和已闭合NNK主稿313LF；此前刚实际读NNK最终票179LF、delivery120LF并完成本人93LF接收。对NCP/NRK/NOM/NSM/NMT五旧主稿仅做有限关键词检索，不称重新全读。原源法则、经典分子switching、全实Gaussian下界和完整记录通过保留NNK/NRK既有归属；路径删除本身是基本奇偶展开，未声称全球新方法。新增拟整理范围是带原逆质量的路径根负载预算及其明确可付的原分支。

还须在正式完整稿中逐项写出路径族重复/空族/有限范围、K零范数、原A可测性、每个条件指示的删除顺序、临界R通过和与NNK重合sector的分离。当前没有一般分离marks的一致核均值、原NE7或正第四振幅。未用数学程序、模拟、枚举、CAS或收到的helper；uv仅作文本与身份。旧冻结对象、repo/remote/peer/shared和AGENTS均不改，AGENTS2未读。

