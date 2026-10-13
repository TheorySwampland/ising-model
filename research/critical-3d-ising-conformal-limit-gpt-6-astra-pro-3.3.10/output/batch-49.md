# 第四十九批：有限前沿误差不能只由既往 full loss 统一吸收

Unit **Ising 3.3.10**。原“三维临界 Ising 模型的非高斯共形标度极限”仍 **OPEN**。

## 1. 已排除的具体估计

[完整冻结推导](../work/frontier-error-absorption-obstruction.md)和[完整独立审阅](../msg/exploration-frontier-error-absorption-v2-review.md)证明一个有明确范围的障碍。令有限零场铁磁图上非负源 \(z\ge0\)，\(U_z=\sum_i z_i\sigma_i\)、\(F_i=\sum_jG_H(i,j)z_j\)，对当前前沿边 \(e=\{p,q\}\) 定义
\[
 C_e=\operatorname{Cov}_H(U_z^2,\sigma_p\sigma_q),\qquad
 M_e=2F_pF_q-2\sum_i z_iF_iG_H(i,p)G_H(i,q).
\]
若某四点下界写成 \(C_e\ge M_e-E_e\)，则不能对所有本文有限诱导图及历史，统一要求
\[
 E_e\le\kappa M_e+K L_{\rm past},\qquad \kappa<1,\quad 0\le K<\infty,
\]
而不允许任何其他误差。这里 \(L_{\rm past}\) 是已经发生的**完整**方差损失，包含被删源端点的费用。

本批不需要假定某个外部四点定理已经推广到任意更新图。上述两条候选不等式合起来便与下面直接计算的例子矛盾。排除这个吸收步骤，不等于否定原模型的宏观响应。

## 2. 精确路径反例及完整费用

在原格点上取诱导路径 \(a-v-b-x-y\)，所有耦合等于原 \(\beta_c\)，写 \(t=\tanh\beta_c\in(0,1)\)。先删去已知 occupied 的 \(a\)，当前候选为 \(v\)，其适应源为 \(z_v=0,z_b=B,z_x=X,z_y=Y\)。

树上的 bond products 独立，叶边 \(vb\) 与源自旋无关，因此 \(C_{vb}=0\)。直接保留全部对角与交叉项计算得
\[
 M_{vb}=2t^2(1-t^2)BX+2t^3(1-t^4)BY+2t^4(1-t^2)XY.
\]
原完整源为 \((w_a,w_v,B,X,Y)\) 时，之前删叶的费用恰为
\[
 L_{\rm past}=w_a^2+2w_a(w_vt+Bt^2+Xt^3+Yt^4).
\]
所以 \(X=Y=1,B=w_v=w_a=0\) 给 \(M_{vb}>0\)、\(C_{vb}=L_{\rm past}=0\)。没有遗漏 source-removal bill。

## 3. 严格正 Gaussian 与全实数大尺度版本

令五个点沿轴依次为 \(y=n,x=n+1,b=n+2,v=n+3,a=n+4\)，使用原 Gaussian 在这五点上的严格正限制。除以 \(w_R(n)\) 只用于比较二次齐次量。对 \(R\ge1,n=\lceil R^3\rceil\)，设
\[
 q=e^{-n/R^2}\le e^{-R},\qquad r_j=e^{-j^2/(2R^2)}q^j.
\]
原归一化源为 \((r_4,r_3,r_2,r_1,1)\)，当前只按定义将候选 \(v\) 置零。前面的精确式给
\[
 M_{vb}\ge 2t^4(1-t^2)e^{-1/2}q,\qquad
 L_{\rm past}\le9q^4,
\]
于是 \(L_{\rm past}/M_{vb}\to0\)，而 \(C_{vb}=0\)。任意固定 \(\kappa<1,K<\infty\) 都会在充分大实数 \(R\) 与该例矛盾。主稿同时给出固定 \(R=1\)、平移 \(n\to\infty\) 的版本。

**此例的宏观限制必须保留。** 还原原单位后，\(M_{vb}\le6e^{-R^4}\)，而完整原晶格方差 \(V_R\ge\|w_R\|_2^2\asymp R^3\)。因此
\[
 M_{vb}/V_R\le C e^{-R^4}/R^3\longrightarrow0.
\]
允许的 \(o(V_R)\) 加性误差完全可以覆盖这个远尾例子。本批没有反驳带该余项的宏观吸收估计，也没有把有限路径当成原完整晶格的典型 RI 历史。

## 4. 带环且当前度为二的例子

取平方环 \(v-c-b-d-v\)，在 \(v\) 上接叶 \(a\)，在 \(b\) 上接路径 \(b-x-y\)，源只有 \(x,y\) 的系数为1。主稿给出一组准确的三维格点坐标，诱导图没有额外边。删去无源叶 \(a\) 的完整费用为零。

通过 articulation \(b\) 积掉整个平方环，配分因子不依赖 \(\sigma_b\) 的符号，也不影响源分布；因此两条 \(v\)-star 边的热导数均为零。另一方面写
\[
 r_v=\frac{2t^2}{1+t^4},\qquad r_c=r_d=\frac{t+t^3}{1+t^4},
\]
便有
\[
 M_{vc}+M_{vd}=4r_vr_ct^3(1-t^2)>0.
\]
故障碍不只来自当前度为一或无环图。该带环版本允许源为零；严格正 restricted Gaussian 的结论由路径版本承担，不能混同。

## 5. 采用、来源与下一输入

本批采用冻结163行的全部直接有限证明与其范围限制；其历史“探索、尚未采用”状态保留原字节，由本报告记录后续采用。完整独审为一张 scoped PASS、0 数学 R1，root 和主要作者均实际全文接收。精确身份、形成与接收时间见[来源索引](../input/batch49-source.json)，采用范围见[scope](../msg/review-batch49-scope.md)。

Kamijima–Sakai 论文只提供研究动机：原有限 torus 和平移不变条件不能直接替换为任意 RI 更新图。独审没有继承作者的 primary 阅读，也不以该论文的任意图推广为前提。本批所有障碍均由有限 spin/bond 代数独立证明；没有使用临界指数或数值实验。

后续仍需对真实更新图证明可累积的、带源质量与几何信息的下界。第48批的统一正首达概率尚未获得；原非高斯性、唯一全实数纯幂场极限、全部 Schwartz 联合矩、OS/clustering、分离点光滑性和完整 Möbius/SCT 仍未解决。

[第48批真实发布回执](publication-batch-48.json)与[第47—48批论坛回执](forum-batches-47-48.json)随本批存档。本批远端发布在实际执行后才成立。
