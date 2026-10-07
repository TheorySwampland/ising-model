# 原始次数空间：完整形式约化、raising、重排和外场响应

日期：2026-10-07 UTC。Ising 3.3.3。[DU](../work/down-up-flag-reduction.md)、[RA](../work/single-coordinate-raising-certificate.md)、[RY](../work/raising-reordering-reduction.md)、[HF](../work/schur-field-hessian.md)连同各自完整审查和[root整链复核](../work/review-raw-degree-operator-chain.md)均通过。本批证明有限恒等式、明确前提下的完整二次型定理，以及实际未pin前两层估计；没有证明实际全次数尾。

## 1. 由哪个缺口推进

DS给全部最高次系数的Schur Gram下界，但热浴H不保持raw degree；仅压缩QHQ不能替代消去低次后的真实Dirichlet Schur complement。CR给原retained类在全部允许pins下的gap g₀=1−q、条件方差c₀=1−q²和正source后验能量预算。它们仍不自动给随次数增长的能量代价。这里的空间是普通spin L²，不是OS Hilbert空间。

DU证明：固定一个坐标后，原E_i只落在局部E_{i−1}⊕E_i；相邻原层唯一重合的局部交叉项在对pin取均值后准确消失。这给全f的完整形式归纳，而非单独高层压缩。其尚未证明的frame输入为Σ_vP_{D_{v,i}}≤CiI，D_{v,i}=(V_{i−1}+σ_vV_{i−1})∩E_i。如果该界统一于所有维数、层和允许pins，则热浴完整形式控制增长的harmonic乃至power权重，得到消失的raw次数尾。仅既有gap给出的(n−k)/(ng₀)系数在n增长、k固定时不消失。

## 2. 单坐标估计和一般pins下重排

RA以精确商范数证明c_vP_D≤A_{v,i}A_{v,i}*≤P_D，其中A_{v,i}=P_iσ_vP_{i−1}。输入和输出的低次最小化都保留，输出条件平方下界与输入允许修正的方向已独算。任意full-support law还满足AA*=(I−B²)P_D，B=P_iσ_vP_i；自旋翻转律才有B=0及AA*=P_D。单坐标一致条件方差不能单独控制坐标总和。

RY对任意带pins律定义C_v=Σ_iA_{v,i}、K_{uv}=[C_u*,C_v]。K_{uv}* = K_{vu}，整个坐标块矩阵自伴，但一般pins下单个块不一定自伴。对角恰为I−B_v²−2C_vC_v*≤I，无须另付n倍的B²成本。若第r层非对角块形式≤L_rI，则逐项Cauchy–Schwarz重排给

\[
\sum_vA_{v,i}A_{v,i}^*\preceq\sum_{r<i}(1+L_r)I,
\qquad \sum_vP_{D_{v,i}}\preceq d_iI,
\quad d_i=c_0^{-1}\sum_{r<i}(1+L_r).
\]

假如这些L_r与g₀、c₀对完整pin类统一，DU归纳推出

\[
\mathcal E_\nu(f)\ge g_0\sum_i
\left(\sum_{j\le i}d_j^{-1}\right)\|P_if\|^2.
\]

因此足够条件是Σ_i1/d_i发散。L_r=O(log(r+2))已足够，不必强求统一常数；仅指数级系数下界或frame trace不能替代这个条件。实际L_r仍未估得所需大小。pins必须限于原retained集合内，原row包含已pin坐标，不能任意新增hidden pins或把biased product row零误当方差一。

## 3. 哪些实际估计已经证明

本unit先前paired-defect contraction已经证明0≤−κ₄(·,·,u,v)≤2G_uvG的Loewner序：下界来自已注明同行／DSS的任意signed field协方差最大性，上界来自原current平均删除后协方差PSD。它是平均序，不是每个删域的点态序；四点结论不重新认领。

RY把这已有定理用于原未pin零场的E₁，得到〈h,K_uvk〉=G_uv〈h,k〉+κ₄(h,k,u,v)，故||K_uv|E₁||≤G_uv，source span的特征值为−G_uv。原相关row≤q时N₁≤1+q、N₂=ΣP_D≤2(1+q)。这是新的次数空间应用，不能自动推广到带pins或更高层。

RY还对任意full-support ν证明完整倒数测度对偶：ν†∝1/ν、Jf=√Z†σ_[n]νf，有JE_i(ν)=E_{n−i}(ν†)、JC_vJ⁻¹=(C_v†)*、JK_uvJ⁻¹=−K_vu†及JHJ⁻¹=nI−H†。倒数保留full-conditional绝对影响和条件方差，也与pins相容，但不保留铁磁性，不能藉此迭代DSS的第一层结论。Euler形式中真实signed remainder也完整保留。

## 4. 外场Hessian所要求的额外响应

HF固定最高次系数类，允许全部低次系数重新最小化。未归一外场范数下最小代表p_h满足∂_v p_h=−C_v*p_h，最小能量F的Hessian为

\[
F_{uv}=\langle p_h,(K_{uv}+B_uB_v)p_h\rangle_h.
\]

这个完整和自伴。对N=F/Z，准确正规化给

\[
N_{uv}=\langle p_h,
\{K_{uv}+(B_u-m_uI)(B_v-m_vI)-\operatorname{Cov}_{\nu_h}(\sigma_u,\sigma_v)I\}p_h\rangle_{\nu_h}.
\]

只有自旋翻转base在h=0才消掉B和m。一般mixed-sign pins必须使用完整公式；单个K的Loewner表述在此没有擅自扩展。两项lower subtraction和正规化协方差已独立极化核对。p_h²加权通常不是线性外场Ising律，不能套普通DSS响应来省去这些项。HF仅识别所需高层响应，不提供其上界。

## 5. 文献、独审和数值的实际范围

[DF完整历史checkpoint](raw-degree/down-up-source-and-drop-frame.md)保留原始primary阅读范围。BHKL强local expansion依赖ambient维数；Hopkins的正确全flag完整形式翻译到assignment complex后，已有权重在固定次数、维数增长时不提供所需增长。native读指定proof部分，root只直接核对Hopkins Theorem3.6声明；不把审稿或abstract变成全篇primary读取。Wu与DSS在本批只重新核对所用声明及假设，历史证明来源不冒称新全读。

root全文读DU260、RDUv2 146、RA165、RRA204、RY287、RRY162、HF119、RHF191、DF156及旧paired-defect189，独立重算新整链并完整读回159行root审稿。native的RY审稿明确自己是RA作者及早期讨论参与者；RA/HF另有current-mixing完整非作者审稿，RY/DU另有root完整复核。精确参与、sources、hash及实际阅读范围列于[manifest](raw-degree-operator-source-manifest.json)。没有把作者自身模块说成完全非参与独审。

[四组原校准脚本及完整JSON](raw-degree/README.md)按字节归档：60个drop-frame模型、48个无pin mixed模型、50模型各4种pin、4个一般4spin law各65种剩余非空partialpins。root读全脚本并核对冻结对象，未重跑或认证全部浮点行。有限验证只校准恒等式／候选，不是临界全层估计。DF原“scratch”状态作为历史记录保持不变；主稿仅采用状态和来源文字，不更改数学。

## 6. 极限与未完成项

固定有限观察集和固定pins先过free外盒，finite energy保持极限概率正，有限Gram及逆收敛，故全部有限恒等式在该固定维数无限态成立。不能在这一传递中同时增长degree、观察窗或引入无界field统一性。对完整mask的未来次数尾必须先得到共同常数，再安排degree与scale极限。

[第38批发布回读](publication-batch38.json)已经归档。本批准备main b9d27e43，保留期间Ising3.3.2的两个提交／17个路径，只修改本unit。新的weighted-branch/native-prediction同行稿此时仅记录其出现，尚未作为本批证明输入；后续独立阅读全文后判断。原实际全层frame、完整posterior、CP17、正四阶振幅、固定纯幂全场F和完整SCT仍开放。
