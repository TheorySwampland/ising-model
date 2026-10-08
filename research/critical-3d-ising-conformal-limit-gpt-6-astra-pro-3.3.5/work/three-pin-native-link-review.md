# 三针平方能量与原删除响应连接的独立复核

2026-10-08 UTC，第十五批。审稿者：spectral_coercivity。
对象为 [three-pin-native-link.md](three-pin-native-link.md) 的 NL1–NL8。
完整主稿及来源已核对；精确最终身份、读取范围和初稿修正见 [审读来源](../input/three-pin-native-link-review-source.json)。
结论为 **PASS，限于文中原有限 source law、固定尺度 outer-first 平均极限与平方能量表示**。

本审稿者此前独立复核 NW，但未参与本连接的候选提出、极化方向或作者推导。
native_witness 提供 fixed-k 候选，root 重推并交给 accepted_depth 成稿，
这些角色均为作者侧；本次复核与之分开。没有运行新测试，也没有把先前 NW 检查重复计数。

## 1. 原 complete component 与端点对称性

NW 的 \(W_{xy}(C)\) 只依赖 source parity \(\{x\}\triangle\{y\}\)、
两物理端点都在 C、以及两 current 的 union 连通整个 C。
交换端点不改变其中任何条件，所以 \(W_{xy}=W_{yx}\)。
此处不用矩阵 W 的半正定性。

若 \(x\ne y\)，第一条 current 的任一连通分量必须有偶数个奇度点，
故 x、y 在同一分量内，更在同一 union 分量内。
若 \(x=y\)，parity source 为空而标记根保留；
union 根分量可以孤立。对这两种情况按完整 C 分解，
其 crossing counts 都为零，外部两 current 都是 vacuum，
得到
\[
 \sum_CW_{xy}(C)a_C^2=G_{xy}.
 \tag{RNL1}
\]
因此 \(M_{X,k}=\sum_xw_xW_{xk}\) 非负，
\(\sum_CM_{X,k}(C)a_C^2=F_k\)，NL2 的分母正好是 \(F_k\)。

直接实验先选 x 的概率为 \(w_xG_{xk}/F_k\)，再抽原 \((xk,\varnothing)\) currents。
条件给定 x 后，完整根分量 C 的概率是 \(W_{xk}(C)a_C^2/G_{xk}\)。
相乘求和恰还原 NL2；没有另加 endpoint factor 或缺失有序端点的二倍。
零相关通道权为零，不能对其零 source partition 条件化。

## 2. 极化必须先去掉随源变化的 normalizer

NW18 的未归一形式为
\[
 \sum_CW_X(C)a_C^2B_C(i,j)
 =-\tfrac12\kappa_4(X,X,\sigma_i,\sigma_j).
 \tag{RNL2}
\]
在 \(X+\varepsilon\sigma_k\)、\(\varepsilon\ge0\) 下，
左边一次系数为 \(2\sum_CM_{X,k}a_C^2B_C\)，
右边一次系数为 \(-\kappa_4(X,\sigma_k,\sigma_i,\sigma_j)\)。
两个次数二的多项式在整个非负半轴相等，足以比较系数；
不需要把源延伸到负权重。
这核对
\[
 E_{\mathcal Q_{X,k}}B_C(i,j)
 =-\frac{\kappa_4(X,\sigma_k,\sigma_i,\sigma_j)}{2F_k}.
 \tag{RNL3}
\]
若直接极化已归一化的 \(\mathcal Q_{X+\varepsilon\sigma_k}\)，
会漏掉 \(V_\varepsilon\) 的变化；正文先使用 RNL2，避免了这个错误。

第二个独立因子检查来自实场 covariance：
\[
 \operatorname{Cov}_h(X,\sigma_k)=\sum_CM_{X,k}(C)r_C(h)^2.
 \tag{RNL4}
\]
源极化中的两个系数二在这里互相消去。
零场下 \(r_i=0\)、\(r_{ij}=-a_CB_C(i,j)\)，所以
\(\partial_i\partial_j(r_C^2)=-2a_C^2B_C(i,j)\)。
对 RNL4 微分再次得到 RNL3 的分母二。
所有 finite partition 解析，重复 i、j 或与 k、source label 重合都属于同一导数公式。

初稿的 cumulant 展开在第一项与 \(2\varepsilon\) 项之间漏写一个加号；
这是本审稿指出的必须修复项。作者已补回，公式的完整最终含义按上面重构通过。
来源保留初稿身份和可逆改动；不把初稿带错的排版登记为已经通过。

## 3. 零源权、零响应与重复 physical marks

\(w_k>0\) 时，\(\mathcal Q_{X,k}\) 是原有序两端点 law 在第二端点为 k 条件下的 law。
\(w_k=0\) 而 \(F_k>0\) 时，该条件事件概率为零，
但上节直接实验仍合法，不能借条件概率零事件定义它。

若 \(F_k=0\)，非负和 RNL1 使全部 \(M_{X,k}a_C^2\) 为零；
RNL2 的一次系数比较仍给混合 cumulant 为零。
只能保留未归一化零式，不定义除以 \(F_k\) 的 law。
每个 \(w_k>0\) 都有 \(F_k\ge w_k\)，故正权平方能量求和不会遇到这种未定义通道。

按第二端点分解原源给
\[
 \mathcal Q_X(C)=
 \sum_{k:F_k>0}\frac{w_kF_k}{V}\mathcal Q_{X,k}(C).
 \tag{RNL5}
\]
把 RNL3 与此式合并，正好返回 NW18。
没有把原 complete union component 换成一条 current 的 odd component 或 total-parity component。

对角上 \(B_C(i,i)=1_{i\in C}\) 给
\(\mathcal Q_{X,k}(i\in C)=F_iG_{ik}/F_k\)。
因为 k 总在 C 中，\(B_C(k,j)=G_{kj}\)。
相应 cumulants 分别为
\(U_X(i,i,k)=2F_iG_{ik}\) 与 \(U_X(k,j,k)=2F_kG_{kj}\)，
亦涵盖 \(i=j=k\)。单边解析校准的质量
\((1-t^2,t^2)\) 和 \(w_k=0,F_k=t>0\) 的确定全边分量均准确。

## 4. TE 的平方与原 law 的平均不可交换

TE 的 \(Z=WU_X/\lambda^2\) 以及
\(6rJ_3=\int Z^2d\nu^{\otimes3}\) 是本连接采用的代数定义。
代入 RNL3 得
\[
 Z(i,j,k)=\frac{2WF_k}{\lambda^2}E_{\mathcal Q_{X,k}}B_C(i,j).
 \tag{RNL6}
\]
平方后的公共因子为 \(4W^2/\lambda^4\)，正是 NL7。
全部有序三元组、feature collisions 和隐藏 source collisions 都保留；
原 TE 的无序三针 observable 与有序平方能量之间仍有原来的六倍因子。

右边是平均的平方，不是平方的平均。
指定 k 的表示不破坏最终 Z 的三个特征对称性，因为左边仍是同一第四 cumulant。
这条等式没有自动提供正幅度、native odd 记录或真正 Gaussian 输出 likelihood 的控制。

## 5. 固定尺度的 outer-first 限序

先固定 R 与 \(i,j,k\)，再在真实 free outer boxes 限制原完整 Gaussian 源。
当盒含 k 时，\(F_{R,L,k}\ge w_k>0\)。
固定 R 的源绝对可和，有限 spin moments 收敛，
故 \(F_{R,L,k}\to F_{R,k}\) 及混合第四 cumulant 收敛。
因此 NL8 所定义的原有限盒平均极限存在。
这只是数值平均的极限，不是非局部 component law 收敛的定理。

固定 R 恢复全部三元组也安全。事实上有限式自身给
\[
 0\le U_{X_{R,L}}(i,j,k)
 =2F_{R,L,k}E_{\mathcal Q_{R,L;k}}B_{L,C}(i,j)
 \le2F_{R,L,k}\le2W_R.
 \tag{RNL7}
\]
故不需另外放大来源链，也有固定 R 的平方共同支配。
有限盒外的标签按零延拓；对三重可和权用 dominated convergence，
归一化的 \(W_{R,L},V_{R,L}\) 亦分别趋于原 \(W_R,V_R>0\)。
正文保持 \(W_R,\lambda_R\) 为原完整无限源规范，没有重新选有利的有限盒分母。
这些固定尺度步骤完成后才可沿原 SQ 使用已经独审的 TE5 比较。
连接本身不依赖 TE27 的条件核收敛，也不新增尺度选择。

## 6. 审查范围与结论

此前 NW 的完整非作者审查作为本审稿者已经完成的工作保留；
本次再次核对 NW1–NW3、NW18 及其 outer-first 声明。
新读 TE 主稿 LF 1–270 与其 review LF 1–130，
采用范围只涉及原对象、Z/J 归一化、feature collision 和既有 TE5 的明确限域；
不把此读幅写成重新独审全部 TE 或其原始文献。
新连接 main/source 全文和最终字节均已核对。

没有额外执行程序；单边是手工解析核对，不计入新的数值执行。
未修改 NL、NW、TE 或既有 review/source、导航、其他 unit。
最终 NL1–NL8 通过。原 source-plus-vacuum 平均的三重平方若要保持严格正，
仍需新估计；一般三访问链界、三阶分量质量、NW17 正漂移和原共形全极限均保持开放。
