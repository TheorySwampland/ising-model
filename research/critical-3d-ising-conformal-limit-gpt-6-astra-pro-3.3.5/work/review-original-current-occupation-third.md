# 完整独立复审：原 source-current 根组件的三阶占据矩

Ising **3.3.5**；2026-10-12 UTC。指定非作者审者：/root/review_current_occupation。

**结论：PASS，限于冻结稿明确的一般有限零场自由 pair-ferromagnet 类及原根律。必改数学问题 0，未解审查阻塞 0，冻结候选修补 0。** 我完整审查 OC1–OC21、全部未编号推导、两项手工例子、来源与适用范围。可采用的新增结论是原 \(Q_k\) 下的精确三阶恒等式、非负余项的链上界，以及含两项非负费用的统一常数 10。原三维非 Gaussian 共形全标度极限仍 **OPEN**。

## 1. 精确对象、角色和实际读取

被审三件位于 /workspace/scratch/d781838df207/occupation_research/，均保持收到时的冻结字节：

| 对象 | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| original-current-occupation-third.md | 19087 / 460 | 409433df1d2de0710927286dc5b8c28466b5394079f18c0b272c8b274ccc56e5 | 7ec8c671b0f17e7db7ef75e7a545709ae01dec80 |
| original-current-occupation-third-source.json | 13391 / 307 | 338518f27713952c2b7622fcee67c353a68e27fa65333931b7b488318cc2d198 | f7110909cc2d29122bb314dc301235075d653ae7 |
| original-current-occupation-third-author-freeze.json | 2340 / 62 | 489c28c8fc21b4c362d990faa15a6e06441852a7a5869bc1d4241bd9aa37752f | 2f9e6443b05a30476d6269b435a420518aa8d128 |

作者是 /root/advance_current_occupation。我在三件冻结后才介入，没有提供形成前的构造、计算、证明步骤或文字，没有编辑候选；审查是非作者、非盲的独立复审。当前 /root 只分配任务、协调和接收，不能由此另计一票。冻结件中 pending、零票和待作者全文读回的历史文字，由后续 freeze、本文及实际作者接收补充，不回写。

我亲自完成了下列无截断读取；“完整”不是根据作者或旧审者的声明推定：

| 对象 | 本次实际完整或限定读取范围 | 当前用途 |
|---|---|---|
| OC 主稿 | LF 1–165、166–330、331–460，完整 460 LF | 本票全部 OC1–21 和未编号内容 |
| OC source / freeze | 各一次完整输出，307 / 62 LF | 形成、来源、冻结绑定与角色 |
| RP 主稿 | LF 1–140、141–267，完整 267 LF | 原完整 current 根律、原协方差接口、RP1、RP7、RP8 |
| HM 主稿 | LF 1–140、141–280、281–387，完整 387 LF | 重复自旋、fixed matching、HM7 的纯代数及旧 Gram 范围 |
| DC 主稿 | 一次完整输出，154 LF | DC4 的全部代数项与旧费用范围 |
| peer WPT 主稿 | LF 1–160、161–320、321–440，完整 440 LF | OC21 下常数与阈值／优先范围核对 |
| peer WPT review / acceptance | 各一次完整输出，132 / 78 LF | 对应已完成审查、实际作者接收与角色 |
| 根 AGENTS | 一次完整输出，31 LF | exploration 规则、uv、只读边界；没有读取 AGENTS2 |
| own input/problem.md | 一次完整输出，20 LF | 完整原题、Precision A 与 Scope |
| own ENTRY.md | LF 1–62，无截断重新显示 | 单元、权限、研究目标与接续入口 |
| own input/README.md | LF 280–295，无截断重新显示 | 题档来源的 Authority / Snapshot 段 |
| own input/batch38-source.json | LF 160–225 | RP/HM/DC 固定 commit/blob 与末 LF 来源 |

最初对 ENTRY 和 input/README 的大段导航输出被截断；不将它们计为两份导航全文阅读。用于判断的上述限定段已单独完整显示。没有新读旧 RP/HM/DC 审票，也没有把旧票转成当前票；没有新读全部 NW/NL、GM、CJN、ALB、DG/CR/current-overlap 或 ADC 的祖先正文。对旧原协方差与 current switching 接口的采用范围在第 3 节明确，新增 OC 计算在本文独立重建。

### 1.1 旧接口的准确身份

三份文件均在 own research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/；本地工作区路径前缀为 /workspace/scratch/d781838df207/ising-model/。source 记录的 canonical snapshot 均为 66db65ab170ca7b90a0975f4200100c215edb10d。

| 对象及字节版本 | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| RP 本地完整缓存 | 15924 / 267 | 1db743cfe0728db9cf90b8f0cd2cf3f209285f8293bb4f354144a8b7dfab4522 | 27a05bdaafafd6ee72c9e401e6d8c465f30edc1a |
| RP canonical | 15923 / 266 | 58a07c1d99e17b5ab0afa396c79b827fa08987cefa3ac94c9b82f77ca62c5bcf | 016dbf0d0bddadbda6910aa0f24852657732f497 |
| HM 本地完整缓存 | 22821 / 387 | d7a71b2a3102f71951d36e4a98ddbf3a19491a22ceafd5bafba2ff9e815c1f77 | 62d40b0fb9e688a1088861c6a9c3a39023459ce7 |
| HM canonical | 22820 / 386 | 235f38c338d7d2c5541ec207c3c319a1dca5421d1fc7835a31ff3f3a9e5db5fa | e49e6d0194262ef4b723a353cd68af2b90aeeeb9 |
| DC 本地完整缓存 | 9802 / 154 | ba60668197bb01a5d7296dec1db29d944b7eb3fabd23807cbdb331e4670fd129 | 5be051823c055845dfde726d6a2f99f5968196ac |
| DC canonical | 9801 / 153 | e11771d63b5d502a4e991028a33268e1ad06250091d52770a6f098c48e4891fb | bc23af8ab7624d2dcd305065830ca404554a6f73 |

我从实际字节重算，逐项确认只删除各缓存最后一个 LF 就得到 source 给定的 canonical 四项身份；没有实际删除或修改缓存。旧文件分别为 root-pair-posterior-budget.md、gram-component-second-moment.md、gram-deletion-covariance-fee.md。旧接口被核对后按当前用途复用，不产生它们的新完整审票。

own 完整原题的当前本地身份为 2305 B / 20 LF，SHA256 8c3ee8807f1bc07ca1e65bb12d6164369ae87946d41243e0ae56a62e9630cd2f，Git blob 6ea591be991a23159781de1a2ecdda2912ed3514。移除仅一个末 LF 的字节身份为 2304 B / 19 LF，SHA256 31ea07693014d989d8c1ad32ee69fce36a0a9407e9978ec1e393ff2d59848a4b，Git blob a7f72f81c2525372171d0ae3b6470d77a32bf8c6。它与 README 引述的最初兄弟单元源题档 blob 394eb642294ab182b7ed544644fef22d957211ee 是不同身份记录，不能混用。

## 2. 模型、根与零权边界

OC1 的合同是任意有限 loopless 图、有限 \(J_e\ge0\)、零场自由 pair-Ising、完整 \(X=\sum_xw_x\sigma_x\)、\(w\ge0\)、\(F=Gw\) 及原率 \(q_iF_i\le w_i\)。没有固定度数、树结构、总率上界或观测数上界。

对每个 \(F_k>0\)，OC6 恰是原端点混合 \(w_xG_{xk}/F_k\)，继而取一份 sources \(\{x\}\triangle\{k\}\) current 与一份 vacuum current 的完整正并集根组件。全部非负整数计数保留；偶计数只要为正也参与连通。\(x=k\) 时 parity source 消失，根的物理标记仍在，特别是 \(W_{kk}(\{k\})=1\)。零 \(G_{xk}\) 通道保持零未归一化质量，没有单独除以零。

\(G_{ij}>0\) 恰在严格正耦合连通块内：正路径给高温展开中的一个正项；不同块在零场因子化。正 \(Q_k\) 组件只能留在根所在、含正源的耦合块，故组件内所有 \(F_i>0\)。其他无源块可能有任意大的有限率，但从未被删，所有 \(B_C\) 行列和相关源累积量在这些块为零。不同块的交叉行列也为零。因此全顶点求和的写法合法，未暗中对全矩阵 \(A\) 宣称 \(\|A\|\le1\)。

零场时完整与生存自旋的平方都为一，所以 \(B_{ii}=q_i\mathbf1_{\{i\in C\}}\)，于是 \(M=\operatorname{tr}B\)。\(B\) 对称且逐条目非负，\(\tau=\operatorname{tr}B^2=\sum_{ij}B_{ij}^2\)。这不是删除协方差的 PSD 序。

根自旋一直是未加权的 \(\sigma_k\)，只有被场微分的坐标采用 \(s_i=\sqrt{q_i}\sigma_i\)。从未除以 \(\sqrt{q_k}\)，因此 \(q_k=0,F_k>0\) 已由证明直接覆盖；若 \(w_k=0<F_k\)，适配本来就强制 \(q_k=0\)。若相关块全部率为零，则 \(M,B,U,H_{n,k}\) 全为零。\(F_k=0\) 时不构造归一化 \(Q_k\)，与稿件排除范围一致。

在 source-active weighted block 上 \(f_i=\sqrt{q_i}F_i>0\) 且 \(Af\le f\)。按对称性将
\(2|v_iv_j|\le v_i^2f_j/f_i+v_j^2f_i/f_j\) 求和，确得 \(\|A\|_{\rm op}\le1\)。OC3 的上界推导没有使用它，只使用第 6 节的逐条目迭代。

## 3. 原分量恒等式与未加权 RP8

RP 完整正文中的已付原协方差接口是
\[
\operatorname{Cov}_h(X,\sigma_k)
=\sum_C\Bigl(\sum_xw_xW_{xk}(C)\Bigr)
\left(\frac{Z_{\Lambda\setminus C}(h)}{Z_\Lambda(h)}\right)^2
=F_kE_{Q_k}R_C(h)^2.
\tag{R1}
\]
其模型和归一化与 OC6 逐项相同。我另外核对如下 current 含义：以 ghost 表示外场，在固定总多重图上用通常换色 bijection 切换 \((x,g),(k,g)\) 两源；协方差分子恰留下 \((x,k),\varnothing\) 通道中根不连到 ghost 的部分。固定其完整根组件 \(C\) 后，跨边的两份计数都为零，内部权重是原 \(W_{xk}(C)\)，外部两份无源和各为 \(Z_{\Lambda\setminus C}(h)\)。因此没有多余顶点因子。重复 \(x=k\) 使用仍被标记的根执行同一事件分解。先在非负外场作非负换色计数，再以有限分区的解析恒等式延至任意实有符号场；实场 \(Z>0\)。这核清了旧接口的完整整数 law 和 arbitrary-real-field 范围，不是 current 支撑的 FKG 或 BK。

令 \(M_{X,k}(C)=\sum_xw_xW_{xk}(C)\)、\(r_C(h)=Z_{\Lambda\setminus C}(h)/Z_\Lambda(h)\)、\(\delta_i=m_i-\widetilde m_i\)，以及 \(K_h=\operatorname{Cov}_h(X,\sigma_k)\)。从 R1 得
\[
\partial_iK_h=-2\sum_C M_{X,k}(C)r_C(h)^2\delta_i,\qquad
\partial_i^2K_h=\sum_C M_{X,k}(C)r_C(h)^2(-2B_{C,h}(i,i)+4\delta_i^2).
\]
在同一联合 log generating function \(\mathcal K\) 中，对自旋恒等式
\(\partial_i^2\mathcal K+(\partial_i\mathcal K)^2=1\) 再作 \(X,\sigma_k\) 两个独立标签导数，得到
\[
\kappa_{4,h}(X,\sigma_k,\sigma_i,\sigma_i)
=-2\operatorname{Cov}_h(X,\sigma_i)\operatorname{Cov}_h(\sigma_k,\sigma_i)
-2m_i\kappa_{3,h}(X,\sigma_k,\sigma_i).
\]
这在重合物理标签时仍成立。代入前两式，并用
\[
B_{C,h}(i,i)=\mathbf1_{\{i\in C\}}-m_i^2+\widetilde m_i^2,\qquad
B_{C,h}(i,i)-2\delta_i^2+2m_i\delta_i
=\mathbf1_{\{i\in C\}}-\delta_i^2
\]
可直接恢复 RP8。乘 \(q_i\) 后求和，得到 OC7
\[
F_kE_{Q_k}[H(M-\|d\|^2)]=c(z)^{\mathsf T}r(z).
\]
所以即使不通过旧 NW15 的极化表述，未加权根、固定零场 \(F_k,Q_k,q\) 和 score 平方的准确位置也都核对一致。没有把 \(F_k\) 当成场依赖 normalizer 微分。有限个顶点子集使所有有限阶导数与组件期望的交换合法。

零场原 RP1 由 R1 作两次场导数得到
\(-\kappa_4(u,v,i,j)=2G_{uv}E_{Q_{uv}}(G-\widetilde G)_{ij}\)。
所用 domain comparison 是旧的零场 ferromagnetic 二点单调性：把所有接触 \(C\) 的耦合降至零，保留诱导补域，得
\(0\le G-\widetilde G\le G\) 逐条目。于是对任意选定 matching 都有 OC9。没有使用更高累积量符号或任意场的删除协方差符号。非负 \(w\) 保证一个 full-source 槽按线性仍满足对应 matching 界；零通道按未归一化 current 和处理。

在零场将 OC7 取值并取一次 Laplacian，还独立恢复旧 RP7 的准确等式
\[
F_kEM=H_{1,k},\qquad
F_kE(M^2+\tau)=2H_{2,k}.
\]
后式使用 \(\Delta(HL)=-2(M^2+\tau)\) 与
\(\Delta(c^{\mathsf T}r)=-4b^{\mathsf T}Af\)。OC5 因而是准确复用的旧结果，不是当前新增的一二阶定理。

## 4. 重复自旋与组件四场导数

### 4.1 OC10–11 不需要 CJN

对 \(s_t^2=q_t\) 作四个独立辅助标签导数。零场 spin flip 使 log generating function 的奇阶累积量消失，乘积 \((\partial_tK)^2\) 中只剩 \(1+3\) 与 \(3+1\) 分配，每个单标签选择出现两次。因此
\[
\kappa_6(Y_1,Y_2,Y_3,Y_4,s_t,s_t)
=2\sum_{\nu=1}^4
\operatorname{Cov}(Y_\nu,s_t)
[-\kappa_4(Y_1,\ldots,\widehat Y_\nu,\ldots,Y_4,s_t)].
\]
这是 OC10；重复 \(Y_\nu\)、\(t\) 与其他物理标签重合、\(q_t=0\) 都合法。它是自旋平方的精确恒等式，没有采用六阶符号定理。

同样的两标签版本给
\(\kappa_4(s_a,s_b,s_t,s_t)=-2A_{at}A_{bt}\)。
对零延拓补域以 \(T=A-B\) 重复此计算，即使 \(t\) 已删，补域该观测恒等为零，仍给 \(-2T_{at}T_{bt}\)。故
\[
D_{abtt}=2(A_{at}A_{bt}-T_{at}T_{bt}),\qquad
D^{\rm tr}=2(A^2-T^2)=2(AB+BA-B^2).
\tag{R2}
\]
这是非交换矩阵的准确展开，未将 \(AB+BA\) 错写为 \(2AB\)；只有取迹时才利用循环性。四份同一被删自旋给 \(D_{iiii}=2q_i^2\)，没有把独立自旋的自身四累积量设零。

HM6/DC 中对所有四点 \(D\ge0\) 的 CJN 前提，在 OC 证明中没有被调用。R2 的重复迹已经足够，不需要新四点删除单调性，也不需要全六点或更高的符号。

### 4.2 OC12 的完整标记计数

我从 \(\phi=\log R\)、\(H=e^{2\phi}\)、\(L=M-\sum_ud_u^2\) 重新求导。零场
\(\phi_{ab}=-B_{ab}\)、\(\phi_{abcd}=D_{abcd}\)、
\(d_{u,a}=B_{ua}\)、\(d_{u,abc}=-D_{uabc}\)，从而
\[
H_{ab}=-2B_{ab},\quad
H_{abcd}=2D_{abcd}
+4(B_{ab}B_{cd}+B_{ac}B_{bd}+B_{ad}B_{bc}),
\]
\[
L_{ab}=-2(B^2)_{ab},\quad
L_{abcd}=2\sum_u(B_{ua}D_{ubcd}+B_{ub}D_{uacd}
+B_{uc}D_{uabd}+B_{ud}D_{uabc}).
\]
这些公式与已全文读到的 HM7/DC4 纯代数一致；我没有套用它们后续的正项丢弃。

对四个独立导数 occurrence \(i,i,j,j\)，\(H,L\) 均为偶函数，只有下列三组：

| Leibniz 组 | 对全部有序 \(i,j\) 求和后的准确值 |
|---|---|
| \(H^{(4)}L\) | \(4M^3+8M\tau+2M\operatorname{tr}D^{\rm tr}\) |
| \(HL^{(4)}\) | \(8\operatorname{tr}(BD^{\rm tr})\) |
| 全六项 \(H''L''\) | \(8M\tau+16\operatorname{tr}B^3\) |

末行具体为
\(H_{ii}L_{jj}+H_{jj}L_{ii}+4H_{ij}L_{ij}\)，不是只计两个不同物理指标的公式。故 \(i=j\) 时同样是六个分配。中行用四阶累积量的全对称性把两类迹各收四份，总计八份。

代入 R2 的两个迹
\[
\operatorname{tr}D^{\rm tr}=4\operatorname{tr}(AB)-2\tau,\qquad
\operatorname{tr}(BD^{\rm tr})=4\operatorname{tr}(AB^2)-2\operatorname{tr}B^3
\]
得到
\[
\Delta^2(HL)
=4M^3+12M\tau+8M\operatorname{tr}(AB)+32\operatorname{tr}(AB^2).
\tag{R3}
\]
原来 \(16\operatorname{tr}B^3\) 与 \(8(-2\operatorname{tr}B^3)\) 精确抵消；不是用正负性丢掉它。OC12 的系数全部正确，且不以 \(B\succeq0\) 为前提。

## 5. 完整源侧与 OC16 的二场消去

令 \(a_{mij},p_{mij},v,v^k,W_k,U_k\) 与 OC8/13 完全相同。源与根的两个向量分别是 \(f_i=\sqrt{q_i}F_i\)、\(b_i=\sqrt{q_i}G_{ki}\)，后者没有额外 \(\sqrt{q_k}\)。

重复两点公式先给
\(\Delta r=-2Af\)、\(\Delta c=-2Ab\)。
对 \(\Delta^2r_m=\sum_{ij}\kappa_6(X,s_m,s_i,s_i,s_j,s_j)\)，在 OC10 中以 \(s_j,s_j\) 为重复对：

- 单独选择 \(X\) 的项，利用 \(-\kappa_4(s_m,s_i,s_i,s_j)=2A_{mi}A_{ij}\)，求和后给 \(4(A^2f)_m\)。
- 单独选择 \(s_m\) 的项，利用 \(-\kappa_4(X,s_i,s_i,s_j)=2f_iA_{ij}\)，再给 \(4(A^2f)_m\)。
- 两个独立标签 \(s_i\) 的项相加，给 \(4\sum_{ij}A_{ij}a_{mij}=4v_m\)。

因此 OC14 的 \(\Delta^2r=8A^2f+4v\) 正确；替换为未加权根给 \(\Delta^2c=8A^2b+4v^k\)。

\(c,r\) 的一阶和三阶导数在零场消失。完整的四阶乘积公式为
\[
\Delta^2(c^{\mathsf T}r)
=(\Delta^2c)^{\mathsf T}f+b^{\mathsf T}\Delta^2r
+2(\Delta c)^{\mathsf T}(\Delta r)
+4\sum_{ij}(\partial_{ij}c)^{\mathsf T}(\partial_{ij}r).
\]
前三组纯链系数依次为 \(8,8,8\)；由于
\(\partial_{ij}c_m=-p_{mij}\)、\(\partial_{ij}r_m=-a_{mij}\)，最后一项是 \(4U_k\)，所以
\[
\Delta^2S_k=24H_{3,k}+4b^{\mathsf T}v+4W_k+4U_k.
\tag{R4}
\]
所有源系数仍包含在同一个完整 \(X\) 中，没有替代源或额外源范数。

另外，从同一个 OC7 作两个场导数，有
\[
2F_kE[MB+B^2]_{ij}
=\sum_mb_ma_{mij}+\sum_mf_mp_{mij}.
\]
乘 \(A_{ij}\) 并对所有有序标签求和，精确给
\[
b^{\mathsf T}v+W_k
=2F_kE[M\operatorname{tr}(AB)+\operatorname{tr}(AB^2)].
\tag{R5}
\]
这是 OC16，没有先估计任何一边。以 \(F_kE R3=R4\)，除四再减 R5，\(M\operatorname{tr}(AB)\) 全部消去，\(\operatorname{tr}(AB^2)\) 从八份剩六份，得到
\[
F_kE[M^3+3M\tau+6\operatorname{tr}(AB^2)]
=6H_{3,k}+U_k.
\tag{R6}
\]
该结果是 OC3 的等式本体；没有未付 Hamiltonian-chain 假设。

## 6. 两个 matching、适配迭代和边界例

OC17 所需的两个 matching 不能互换成任意粗范数界。我逐项核对为
\[
0\le p_{mij}\le2b_iA_{mj}
\quad\text{使用 }(k,i)\mid(m,j),\qquad
0\le a_{mij}\le2f_mA_{ij}
\quad\text{使用 }(X,m)\mid(i,j).
\]
非负源线性及 fixed-matching 四点界支付后一项。相乘求和确为
\[
0\le U_k\le4\sum_{mij}b_iA_{ij}A_{jm}f_m
=4b^{\mathsf T}A^2f=4H_{3,k}.
\]
把加权槽完全展开即得 OC13 的 \(q_mq_iq_j\)；没有遗漏或重复一个 \(\sqrt q\)。

一般 \(H_{n,k}=b^{\mathsf T}A^{n-1}f=[(GD_q)^nF]_k\)。原适配 \(D_qF\le w\) 给
\(GD_qF\le Gw=F\)；\(GD_q\) 逐条目非负，故逐次相乘得到 \(0\le H_{n,k}\le F_k\)。无源块即使率大，\(F\) 在该块为零，迭代也没有问题。

\(M,\tau\ge0\)，且
\(\operatorname{tr}(AB^2)=\sum_{ij\ell}A_{ij}B_{j\ell}B_{\ell i}\ge0\)。
使用 R6、\(U_k\le4H_{3,k}\)、\(H_{3,k}\le F_k\)，得到冻结稿的完整结论
\[
E_{Q_k}[M^3+3M\tau+6\operatorname{tr}(AB^2)]\le10,\qquad E_{Q_k}M^3\le10.
\]
上界在 \(F_k\) 任意小但正时仍成立，只有最终除以这个原 normalizer。

两项手工例子的归一化亦准确。单个有源孤立自旋有 \(A=B=q\)、\(M=q\)、\(\tau=q^2\)、\(U=4F_kq^3\)，两边都为 \(10F_kq^3\)，且 \(q=1\) 适配。因而“含费用”的统一常数 10 确实可达。其裸三阶矩只有一，不能用它证明裸三阶上界 10 最优。

在一条正边、\(G_{01}=u>0\)、\(w=(0,1)\)、\(q=(0,1)\)、\(k=0\) 时，\(F=(u,1)\)。源电流强制原边，完整 \(C=\{0,1\}\)，加权 \(A=B=\operatorname{diag}(0,1)\)。于是 \(M=1\)、\(\tau=1\)、\(\operatorname{tr}(AB^2)=1\)、\(H_{3,0}=u\)；重复自旋给 \(p_{111}=2u,a_{111}=2\)，故 \(U_0=4u\)。这在真正的零率根上达到同一保留费用，未改动任何率或源做极限。

## 7. 尾界、UI 与 peer WPT 的严格用途

OC20 是对非负 \(M\) 的直接 Markov 与幂比较：对 \(L>0\)，
\[
Q_k(M\ge L)\le\min(1,10L^{-3}),\qquad
E[M^p\mathbf1_{\{M>L\}}]\le10L^{p-3}\quad(0<p<3).
\]
取 \(p=2\) 得正文 \(10/L\)。这在全有限类上支付每个 \(M^p,p<3\) 的一致可积性；不能由此独自推出 \(M^3\) 的 UI、矩极限或某一极限 law。没有把有限三阶界当作一个正参数指数矩。

### 7.1 固定 peer 三件

实际读的是 occupation_research/peer_inputs/ 的三份原样缓存。source 所记录的仓库为 TheorySwampland/ising-model，固定 ref 为 4df1a13a71a6d8f7d496d51d2186f4be167560b3，路径属于平等只读的 Ising 3.3.9/work/：

| 对象 | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| weighted-current-path-threshold.md | 24731 / 440 | 276aa5e2bf9af95fc2a3dff41fbd3ab5e776e18880a4b1e0c1e757c31d6d75b4 | 7a86ec21b99b3ad9908685f18a752106fcceb916 |
| weighted-current-path-threshold-review.md | 13622 / 132 | e7b8a8758c9f6883a841988b95474d49a385efbc783d6f02838f30293f6bf700 | 97467949f68098a05b26b06f9c111551e3747f9a |
| weighted-current-path-threshold-acceptance.md | 9378 / 78 | 250bbeaa3357514aac66728e06a18f0d28efe0f85ceb354ab6fe0a2124cd65cd | 0459279a3f6d0b7cbe42a0325540608ba86d5f3e |

本次没有声称重新从远端抓取；我完整读取缓存正文，并从字节核对它们与交办、OC source 及彼此绑定的身份一致。peer 数学作者为其 /root/source_split_review；peer 原完整独审者为其任务中的 /root，并有作者实际接收。本票不改变那张票，也不因三件全文阅读向 peer 添加一张新的审票。

### 7.2 所需下常数的重建

固定一个 \(0<t<1\)，取边数 \(N\) 的自由路径、完整正源 \(w_i=t^{N-i}\)、\(p=t^2\)、\(a_i=\sum_{d=0}^ip^d\)。独立键变量给 \(G_{ij}=t^{|i-j|}\)，按源端点位于 \(i\) 左右分拆精确给
\[
F_i=w_i(N-i+a_i),\qquad q_i=(N-i+a_i)^{-1},\qquad q_iF_i=w_i.
\]
正向量 \(\sqrt{D_q}F\) 是 \(A\) 的特征值一向量，加权 Schur 上界给 \(\|A\|=1\)；每个有限根 \(0\) 有 \(F_0=(N+1)t^N>0\)。所以该族属于 OC 的有限类，尽管根权可随 \(N\) 变小。

原端点权 \(w_xG_{x0}=t^N\) 恰均匀。树上 parity 固定每边奇偶，源路径必在完整并集中；其外两份偶 current 同时为零的概率是 \(\cosh^{-2}J\)，并集占据概率为 \(p\)，相互独立。故
\[
C=\{0,\ldots,L_N\},\quad L_N=\min(N,X_{\rm end}+R),\quad
P(R=r)=(1-p)p^r,
\]
\[
P(L_N=\ell)=\frac{1-p^{\ell+1}}{N+1}\ (\ell<N),\qquad
P(L_N=N)=\frac{a_N}{N+1}.
\]
终端使用几何尾而不是几何质量，重复端点零保留原根。两式求和为一，并给 \(P(L_N\ge i)=(N-i+a_i)/(N+1)\)。因此 peer 的原 law 与本稿 \(Q_0\) 完全对应，未删掉 vacuum 延长。

令 \(c=(1-p)^{-1}\)，\(s_N(\ell)=\sum_{i\le\ell}q_i\)。\(1\le a_i\le c\) 及下降函数的积分比较给，\(r=N-\ell\ge1\) 时，
\[
\log\frac{N+1+c}{r+c}\le s_N(N-r)\le\log\frac{N+1}{r}.
\]
终端 \(r=0\) 另用
\(\log((N+1+c)/c)\le s_N(N)\le1+\log(N+1)\)，没有在零端点套发散积分。以固定 \(U\sim{\rm Unif}[0,1)\) 与独立有限 \(R\) 耦合
\(X_{{\rm end},N}=\lfloor(N+1)U\rfloor\)，可得 \(M_N\to-\log(1-U)\) 几乎处处。

peer 没有止于弱收敛：对任意固定 \(0<\theta<1\)，非终端各概率至多 \(1/(N+1)\)，终端至多 \(c/(N+1)\)，从而
\[
Ee^{\theta M_N}
\le(N+1)^{\theta-1}\sum_{r=1}^Nr^{-\theta}
+ce^\theta(N+1)^{\theta-1}
\le\frac1{1-\theta}+ce^\theta.
\]
该有限界给每个固定幂的真实 UI，因此 \(EM_N^3\to\Gamma(4)=6\)。它的常数依赖固定路径参数，不是全图类指数上界。下常数已经支付，OC21 准确得到
\[
6\le\sup_{\text{OC 有限类}}E_{Q_k}M^3\le10.
\]

我也核对了用于范围说明的 WPT24–29：\(\lambda=1\) 的和式给 \(\log(N+1)+O_t(1)\)；每个 \(\lambda>1\) 的终端质量与幂和给 \((N+1)^{\lambda-1}\) 双边阶。固定 \(t=1/2\) 即足以排除全类每个 \(\lambda\ge1\) 的统一指数矩。WPT22 的三阶极限及 WPT29 的必要常数方向正确；它们没有证明任何全类上界 6、全阶阶乘递推或 \(0<\lambda<1\) 的全类统一指数矩。

该 peer 在 OC3/4 的上界证明中完全未用。先有路径下常数和阈值归属 WPT，新的三阶 rootwise 上界归 OC 作者；本票不做穷尽文献优先性判断，也不认证 WPT 作者导航浮点程序的数值输出。

## 8. 逐项覆盖与完整原题边界

| 冻结稿覆盖 | 本票核查位置与结论 |
|---|---|
| OC1–2、§§1–2 未编号模型／law／边界 | 第 2–3 节：原 full source、完整整数 current、零延拓、重复端点、零率根及无源块；PASS |
| OC3–4 | 第 4–6 节重建 exact identity、余项与统一 10；PASS |
| OC5 | 第 3 节恢复旧一二阶精确关系和适配界，归属保持；PASS |
| OC6–9 | 第 3 节原归一化、arbitrary-real-field RP8、固定 matching、零通道；PASS |
| OC10–12 与全部导数计数 | 第 4 节重复自旋、非交换 \(D^{\rm tr}\)、所有 Leibniz 项和 \(\operatorname{tr}B^3\) 精确取消；PASS |
| OC13–16 与 source 未编号推导 | 第 5 节完整 \(q\) 权、两类向量、三组 8、\(4U\) 与二场消去；PASS |
| OC17–19 与两个手算例子 | 第 6 节匹配索引、全原源、entrywise 迭代、非负费用与可达性含义；PASS |
| OC20–21、§6 范围比较 | 第 7 节 \(p<3\) UI、peer 精确路径下常数、指数与原 Gram 限制；PASS |
| §7、source 与 freeze | 第 1、9 节实际来源、形成角色、历史状态与执行边界；PASS within the recorded scope |

完整 own input/problem.md 要求同一个三维最近邻临界自由态在全部 \(a\downarrow0\) 上的纯幂全 law、全部实 Schwartz 混合矩、未知 \(\Delta_\sigma\in(1/2,1)\) 与规范常数、非 Gaussian 性、OS 各项与 clustering、分离点光滑核、规范二点函数和所有指定有限域 Möbius 变换的协变，包括特殊共形变换。OC 的一般有限图占据量估计没有支付这些合取目标中的完整极限桥。题面、模型、精度与 OPEN 状态没有改变。

此外，裸 \(Q_k\) 三阶矩没有支付原 \(\Pi_0\) 的 Gram 加权、逆 \(g(C,D)\)、一次共同实际输出的 \(p_C^2p_D^2/p^3\)，或随场移动的 Hessian/score 收缩。没有从此推出正时间原第四张量相对预算。旧 HM/DC 费用和当前根矩分别保留自己的法则与量词。

## 9. 检验方法、辅助核查及最终处置

全部新数学核查为手工有限分区、重复自旋导数、标记 occurrence 计数、矩阵迹、固定 matching、概率律与解析尾估计。没有运行数学程序、枚举、模拟、CAS、符号验证器或旧测试，也没有执行收到的程序。Python 仅通过 uv run 用于字节身份、JSON 解析和本票证据保存，不参与数学证明。

冻结后的 /root/review_current_occupation/audit_oc3_coefficients 辅助只读检查覆盖 OC §§3–5 的局部 OC10–17 代数，允许将 OC7 当作给定接口；它不覆盖原 law、全部来源或全候选，不写文件，不构成完整独审票，不参与作者形成。本票所有主稿、所用来源和上述推导由我本人完整核读与重建；辅助意见仅作敏感系数的额外交叉检查，其具体完成结论载于伴随 evidence。

本任务只新建本文与 review-original-current-occupation-third-evidence.json。冻结三件、旧前提、peer 缓存、其他 unit、AGENTS 和远端不作修改；没有 GitHub 或论坛写入。行政哈希不会被当成正文阅读或新数学票。

**最终数学处置为 PASS，0 必改修正。** OC 的新独立完整审票只有本人这一张；作者自读、当前 root 协调／接收、旧 RP/HM/DC 票、peer WPT 票和辅助局部检查均不另加当前票。作者实际接收应全文阅读本票并绑定真实身份，不能由本审者代写或假定已经发生。

最终交接的实际全文读回范围、本文身份、全部已读输入的再校验及冻结绑定一致性，由同目录 review-original-current-occupation-third-evidence.json 记录。它绑定完成后的具体字节；不以一个中途 PASS 摘要替代本文全文审查或最终读回。
