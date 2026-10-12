# 原完整根电流律的第四占据矩：保留有符号删域项的有限证明

Ising 3.3.9；2026-10-12 UTC。作者：/root/source_split_review。**完整作者候选已冻结，0 独审票，等待指定非作者、非盲完整审查。** QTM 的三阶主稿／冻结／完整独审／实际作者接收保持原字节。本稿是此后独立的新推导，不采用一般 Ursell 耦合单调性；CJN 的来源风险和旧全阶尝试另列。

对原 ALB 的 sourced-plus-vacuum 完整根分量律，本稿给一般有限模型的 \(ES_C^4\le224\)，因而给三阶占据量的真实统一可积性。证明的额外步骤是准确估计第三次场 Laplacian 中两类可能带负号的删域项。它没有解决一般全阶递推或任一正参数的 \(Ee^{\lambda S_C}\)，也未支付完整共同输出 Gram 预算。原三维非 Gaussian 共形全标度极限仍 OPEN。

## 1. 原有限合同及已经闭合的输入

给定任意有限 loopless 图 \(\Lambda\)，自由边界、零外场、有限非负 pair 耦合 \(J_e\)。原源、二点函数和率满足
\[
X=\sum_xw_x\sigma_x,\qquad w_x\ge0,\qquad
G_{ij}=E_0\sigma_i\sigma_j,\qquad F=Gw,\qquad
q_i\ge0,\qquad q_iF_i\le w_i,\qquad
\rho=\|\sqrt QG\sqrt Q\|_{\rm op}\le1 .
\tag{QFM1}
\]
所有根只要求 \(F_k>0\)，允许 \(q_k=0\)。在原完整源端点混合中，端点 \(x\) 的概率是 \(w_xG_{xk}/F_k\)，随后取独立的边界为 \((x\triangle k,\varnothing)\) 的两条完整整数 current。令 \(C\) 为其正支持联合中包含根的完整分量，保留重复物理标记、真空通道、偶数正占据和内部支路。其律及量为
\[
Q_k(C)=\frac1{F_k}\sum_xw_xW_{xk}(C)
 \left[\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)}\right]^2,
\qquad S=S_C=\sum_{i\in C}q_i .
\tag{QFM2}
\]
这里 \(Z_U(h)\) 为 spin partition 除以 \(2^{|U|}\)，\(Z_\varnothing=1\)；\(W_{xk}(C)\) 是原两条 current 在 \(C\) 内完整连通、边界分别为 \(x\triangle k,\varnothing\) 的权。特别是 \(W_{kk}(\{k\})=1\)。零扇区在未归一化和中处置，不除以其零 partition。

令
\[
s_i=\sqrt{q_i}\sigma_i,\quad A=\sqrt QG\sqrt Q,\quad
f_i=E_0Xs_i=\sqrt{q_i}F_i,\quad
v_i=E_0\sigma_ks_i=\sqrt{q_i}G_{ki},\quad
\theta_r=\frac{v^{\mathsf T}A^rf}{F_k}.
\tag{QFM3}
\]
原逐项适配给 \(Af\le f\)、\(v^{\mathsf T}f\le F_k\)，所以每个整数 \(r\ge0\) 都有 \(0\le\theta_r\le1\)。不把 \(\sigma_k\) 乘 \(\sqrt{q_k}\)，故零根率没有退化除法。无正源的正耦合连通块在原概率下不能被根分量进入，且在 \(f,v\) 及相应删域差中贡献零；其原观察率不被任意移除。

本稿的精确较强结果是
\[
\boxed{\quad
E_{Q_k}[S_C^4+6\tau_C^2]\le200\theta_3+24E_{Q_k}\tau_C,
\qquad
E_{Q_k}S_C^4\le200\theta_3+24\le224,
\quad}
\tag{QFM4}
\]
其中 \(\tau_C=\operatorname{tr}B_C^2\)，
\(B_C=A-\bar A_C\)，\(\bar A_C\) 为补域零延拓后的加权 covariance。\(B_C\) 并不要求 PSD。

已闭合 QTM 的有限 ghost-current 重建和恒定自旋平方 cancellation 给以下输入。取物理场 \(h_i=\sqrt{q_i}z_i\)，令
\[
H_C(z)=R_C(z)^2,\qquad
R_C(z)=
\frac{Z_{\Lambda\setminus C}(h)/Z_\Lambda(h)}
     {Z_{\Lambda\setminus C}(0)/Z_\Lambda(0)},\qquad
d_{C,i}(z)=E_hs_i-\widetilde E_{\Lambda\setminus C,h}s_i .
\]
原概率及原 \(F_k\) 不随 \(z\) 改变。对有限实场有
\[
\begin{aligned}
\operatorname{Cov}_h(X,\sigma_k)&=F_kE_{Q_k}H_C(z),\\
F_kE_{Q_k}\!\left[H_C(z)(S_C-\|d_C(z)\|^2)\right]
&=\Phi_k(z):=\sum_m
\operatorname{Cov}_h(\sigma_k,s_m)\operatorname{Cov}_h(X,s_m).
\end{aligned}
\tag{QFM5}
\]
这是 QTM5–7／RP8 的原 law 输入，不是新 FK 或其他源先验。QTM 主稿的完整证明、指定非作者独审及本人实际接收已精确绑定于 §8。本稿只取有限阶场导数，有限图的分量集合有限，微分通过分量和合法；不假定一致的复場解析半径。

## 2. 重复钉点与需要保留的符号

对每个补域，把被删除加权 spin 解释为恒等于零的 observable。定义对称的有序 tensors
\[
\begin{aligned}
P_{abcd}&=-\kappa_{4,0}(s_a,s_b,s_c,s_d),&
\bar P_{abcd}&=-\widetilde\kappa_{4,0}(s_a,s_b,s_c,s_d),\\
D_{abcd}&=P_{abcd}-\bar P_{abcd},&
D^{(6)}_{abcdef}
&=\kappa_{6,0}(s_a,\ldots,s_f)
 -\widetilde\kappa_{6,0}(s_a,\ldots,s_f),\\
E_{ab}&=\sum_jD_{abjj},&
T&=\operatorname{tr}E,\qquad
U=\sum_{a,b}B_{ab}E_{ab},\qquad
R=\sum_{a,b}(B^2)_{ab}E_{ab}.
\end{aligned}
\tag{QFM6}
\]
所有指标都作有序求和，包括所有重复。补域矩阵记为 \(\bar A\)，本节省略 \(C\) 下标。

零场二点 GKS 自由域比较给 \(0\le\bar A\le A\) 逐项，故 \(0\le B\le A\) 逐项且 \(B_{ii}=q_i\mathbf1_C(i)\)。已经由原 component identity 重建的第四固定配对界为 \(0\le P_{abcd}\le2A_{ac}A_{bd}\)，任意选配对均可，补域同理。恒定自旋平方直接给
\[
D_{abjj}=2(A_{aj}A_{bj}-\bar A_{aj}\bar A_{bj})\ge0 .
\tag{QFM7}
\]
所以 \(E,T,U,R\ge0\) 逐项或作为所定义标量。一般全异 \(D_{abcd}\) 的符号在本稿中不假定；后面的 \(D\) 范数平方当然非负，但不允许把它的每个条目当作非负数。

QTM 的有限重复六阶恒等式仍适用。置 \(Y_1=s_u,Y_2=s_i,Y_3=Y_4=s_l\)，重复对为 \(s_j,s_j\)，得到准确的
\[
\kappa_6(s_u,s_i,s_j,s_j,s_l,s_l)
=4A_{uj}A_{jl}A_{il}
 +4A_{ij}A_{jl}A_{ul}
 +4A_{jl}P_{uijl}.
\tag{QFM8}
\]
该式即在 \(\partial_j^2K+(\partial_jK)^2=q_j\) 上作四个独立 occurrence 标签微分；零场只有 \(1+3\) 与 \(3+1\) 分配存留，物理标签相等不减重数。补域 \(s_j^2=q_j\mathbf1_{\{j\notin C\}}\) 仍是常数，因此完全同样成立。特别是
\[
T_6:=\sum_{i,j,l}D^{(6)}_{iijjll}
=16\operatorname{tr}(A^3-\bar A^3)\ge0 .
\tag{QFM9}
\]
这里三条 entrywise 非负矩阵边的单项乘积有单调性；没有从一般六阶耦合单调性推出这个受限迹符号。

## 3. 第三次 Laplacian 的完整有限 jet

以下 \(z\mapsto iz\) 只记号化每个有限 Taylor jet 的交替号。没有使用虚场概率，也不将这些有限 jets 求成全实负时间 heat 积分。设
\[
\widehat H(z)=H_C(iz),\qquad
g(z)=d_C(iz)/i,\qquad \widehat L(z)=S+\sum_u g_u(z)^2,\qquad
\Delta=\sum_i\partial_{z_i}^2 .
\]
在零处，\(\widehat H,\widehat L\) 偶、\(g\) 奇。令 \(\ell=\log\widehat H\)，则
\[
\ell_{ab}=2B_{ab},\quad
\ell_{abcd}=2D_{abcd},\quad
\ell_{abcdef}=2D^{(6)}_{abcdef},\qquad
g_{u,a}=B_{ua},\quad
g_{u,abc}=D_{uabc},\quad
g_{u,abcde}=D^{(6)}_{uabcde}.
\tag{QFM10}
\]
这些都只是同一有限 partition ratio 的导数；本稿在此没有给 \(D,D^{(6)}\) 添加未证符号。

记 \(\tau=\operatorname{tr}B^2\)。对 \(\widehat H=e^\ell\) 分别按偶块划分 \(2\)、\(4\)、\(6\) 个带标签方向，得到
\[
\begin{aligned}
\Delta\widehat H&=2S,&
\Delta^2\widehat H&=2T+4S^2+8\tau,\\
\Delta^3\widehat H
&=2T_6+12ST+48U+8S^3+48S\tau+64\operatorname{tr}B^3.
\end{aligned}
\tag{QFM11}
\]
在最后一行，六阶块给 \(2T_6\)。\(4+2\) 的十五个划分中，三种把整个 trace pair 留在二阶块，十二种拆开两个 trace pairs，分别给 \(12ST\) 和 \(48U\)。\(2+2+2\) 的十五个配对按三个环型给 \(8S^3+48S\tau+64\operatorname{tr}B^3\)。这里 trace pair 指此次求和的 occurrence 对，不是把物理重复标签剔除。

令 \(J_g=\sum_ug_u^2\)，并另定义两个可能带符号的标量
\[
V=\sum_{u,i,j,l}B_{ui}D^{(6)}_{uijjll},\qquad
J=\sum_{u,i,j,l}B_{ij}B_{ul}D_{uijl}.
\]
直接对平方作有序 Leibniz 展开给
\[
\Delta J_g=2\tau,\qquad
\Delta^2J_g=8U,\qquad
\Delta^3J_g=12V+8\|D\|_{\rm HS}^2+12\|E\|_{\rm HS}^2 .
\tag{QFM12}
\]
六个方向的 \(1+5\) 和 \(5+1\) 共十二项给 \(12V\)。\(3+3\) 的二十项中，八项将三个 trace pairs 全部分开，给 \(8\|D\|^2\)；另十二项将一对分开、另两对分别留在两因子，给 \(12\|E\|^2\)。即使 \(D\) 有负条目，后两组仍是真正的平方和。

对两个偶函数 \(a,b\)，零处第三次 Laplacian 的乘积规则是
\[
\Delta^3(ab)=a\Delta^3b+b\Delta^3a
 +3(\Delta a)(\Delta^2b)+3(\Delta^2a)(\Delta b)
 +12\sum_{ij}a_{ij}(\Delta b)_{ij}
 +12\sum_{ij}(\Delta a)_{ij}b_{ij}.
\tag{QFM13}
\]
这来自把六个带标签方向分配到两偶因子；分配 \(2+4\) 时，二阶块或为完整 trace pair（三种），或拆开两个 trace pairs（十二种）；\(4+2\) 同理。取 \(a=\widehat H,b=J_g\)，用 \(J_g(0)=0,\widehat H(0)=1\)。两个 Hessian 收缩分别为
\[
12\sum_{ij}\widehat H_{ij}(\Delta J_g)_{ij}=96R+96J,
\quad
12\sum_{ij}(\Delta\widehat H)_{ij}(J_g)_{ij}
=48R+96S\operatorname{tr}B^3+192\operatorname{tr}B^4.
\]
例如
\((\Delta J_g)_{ij}=2\sum_u[B_{ui}E_{uj}+B_{uj}E_{ui}
 +2\sum_lB_{ul}D_{uijl}]\)，
\((\Delta\widehat H)_{ij}=2E_{ij}+4SB_{ij}+8(B^2)_{ij}\)；
这些式子逐项核准刚才的四个系数。

加上 \(S\Delta^3\widehat H\)，得到全部第三次迹，而非仅其最高次数项：
\[
\begin{aligned}
\mathcal D_C:=\Delta^3(\widehat H\widehat L)(0)
={}&8S^4+72S^2\tau+160S\operatorname{tr}B^3
 +48\tau^2+192\operatorname{tr}B^4\\
&+12S^2T+2ST_6+96SU+12T\tau+144R\\
&+8\|D\|_{\rm HS}^2+12\|E\|_{\rm HS}^2
 +12V+96J.
\end{aligned}
\tag{QFM14}
\]
前两行及第三行的两个范数项均非负。矩阵迹的符号来自有序非负条目的环乘积，不需要 PSD 删域序。只有 \(V,J\) 暂不丢弃，下一节准确支付其负部。

作为有限手算检查，一根自旋、\(w=q=1\) 时 \(\widehat H\widehat L=\sec^4z\)，其六阶导数为1504。此时 \(B=S=\tau=1\)、\(D=E=T=U=R=J=2\)、\(T_6=V=16\)；QFM14 的全部条目相加为1504。这个核对不替代上面的任意标签分配证明。

## 4. 两个有符号项的准确费用

由 \(D=P-\bar P\)、两域 \(P,\bar P\ge0\)，并在补域第四 tensor 中选择交叉配对，
\[
\begin{aligned}
J
&\ge-\sum_{u,i,j,l}B_{ij}B_{ul}\bar P_{uijl}\\
&\ge-2\sum_{u,i,j,l}B_{ij}B_{ul}\bar A_{ui}\bar A_{jl}
=-2\operatorname{tr}(B\bar A B\bar A)\ge-2\tau.
\end{aligned}
\tag{QFM15}
\]
最后一步不假定 \(B\bar A\) 对称：令 \(M=B\bar A\)，则
\(\operatorname{tr}M^2=\sum_{ij}M_{ij}M_{ji}\le\sum_{ij}M_{ij}^2\)；
而 \(\|B\bar A\|_{\rm HS}^2\le\|\bar A\|_{\rm op}^2\|B\|_{\rm HS}^2\le\tau\)。
这里 \(\|\bar A\|_{\rm op}\le\|A\|_{\rm op}\le1\) 来自对称非负矩阵的逐项谱半径比较：对任意实向量先取逐坐标绝对值，再用 \(0\le\bar A\le A\)。这一用法需要保留 QFM1 的原谱约束。

QFM8 的前两项在删域差中逐项非负。第三项的负部可保留补域因子，再使用另一固定配对：
\[
\begin{aligned}
V
&\ge-4\sum_{u,i,j,l}B_{ui}\bar A_{jl}\bar P_{uijl}\\
&\ge-8\sum_{u,i,j,l}B_{ui}\bar A_{jl}\bar A_{ul}\bar A_{ij}\\
&=-8\operatorname{tr}(B\bar A^3)
\ge-8\operatorname{tr}(BA^3).
\end{aligned}
\tag{QFM16}
\]
所有用于扩大负部的矩阵条目非负，且 \(\bar A^3\le A^3\) 逐项。该式没有证明 \(V\) 自身非负。

原 component response QFM5 的两次导数给
\[
E_{Q_k}B_{ij}
=\frac{-\kappa_4(X,\sigma_k,s_i,s_j)}{2F_k}
\le\frac{f_iv_j}{F_k},\qquad
E_{Q_k}\operatorname{tr}(BA^3)\le\theta_3 .
\tag{QFM17}
\]
第一个界在第四 tensor 中选择配对 \((X,s_i),(\sigma_k,s_j)\)，亦可交换 \(i,j\)。零通道依旧由未归一化式处理。第二个界逐项求和后恰为 \(v^{\mathsf T}A^3f/F_k\)，不会产生 \(F_k^{-1}\) 未付常数或独立的体积迹。

由 QFM14–16，只丢掉已证明非负的项，可得逐分量的
\[
\mathcal D_C\ge8S_C^4+48\tau_C^2
-96\operatorname{tr}(B_CA^3)-192\tau_C.
\tag{QFM18}
\]
到此仍未对右侧 \(-\Delta^3\Phi_k(0)\) 作上界；下一节给它的完整、无 CJN 的有限收缩。

## 5. 四条观察指标边的收缩

这一节的图是**tensor 指标收缩多重图**，不是原 Ising 图或 current 支持图。内部每条边携带一个求和观察指标，两个半边各提供同一个加权 spin \(s_i\)；允许自环及平行边。恰有两个外部叶端点，分别标记未加权根 \(\sigma_k\) 与原源 \(X\)。每个内部结点是一份偶 cumulant，次数为其总度；每个结点至多有一个外部端点。所有出现的位置视为独立 occurrence 标签，即使实际物理指标相等。

对一份次数 \(2r\ge4\) 的 cumulant，定义其带号量
\(U_{2r}=(-1)^{r-1}\kappa_{2r}\)；此处记号本身不宣称高阶 \(U_{2r}\ge0\)。如果选中的两个 occurrence 都是同一个 \(s_j\)，恒定平方式给准确恒等式
\[
U_{2r}(s_j,s_j,L)
=\sum_{\substack{I\subseteq L\\|I|\ \mathrm{odd}}}
U_{|I|+1}(s_j,I)\,
U_{2r-|I|-1}(s_j,L\setminus I).
\tag{QFM19}
\]
为证，给剩余 \(2r-2\) 个奇 observable 独立的方向参数，对
\(\partial_j^2K+(\partial_jK)^2=q_j\) 微分。零场只留下奇数个方向分配到每个一阶导数因子的项；乘以 \((-1)^{r-1}\) 后每项符号恰如上式。若 \(q_j=0\)，全部有关项都为零。剩余列表可以含 \(X\) 或 \(\sigma_k\)，也可以继续重复。它是恒等式，不是一般不同物理钉点的耦合导数符号。

四阶的任意选对 \(a,b\)、另两个 occurrence \(c,d\) 满足
\[
0\le U_4(a,b,c,d)
\le U_2(a,c)U_2(b,d)+U_2(a,d)U_2(b,c).
\tag{QFM20}
\]
已付固定配对界分别给左侧不超过右侧两项各自的二倍；用 \(2\min(x,y)\le x+y\) 即得此式。非负源展开后同样成立。它只涉及第四 cumulant，不扩张为未付的高阶固定匹配或一般 selected-pair 不等式。

**保持连接的选对事实。** 一个连通有限多重图有两个一度外叶，其他结点度数均为正偶数。任何度至少为四的内部结点 \(a\)，要么带自环，要么有两条 incident 内边，其在删去 \(a\) 后的另一端仍位于同一连通分量。否则无自环且每个剩余分量只由一条边附着于 \(a\)。在每个这样的分量中，握手奇偶式要求奇数个外叶，至少一个；而这会要求至少 \(\deg(a)\ge4\) 个外叶，矛盾。选中的两条半边不可能是仅连接外叶的边，因为单个外叶在删去 \(a\) 后不能另接第二条边。

把所选两半边分别放到两个新结点、其余半边任意分配，只要每个新结点度数为偶且至少二，则每个分裂图仍连通：自环成为连接新结点的一条边；另一情形由原来避开 \(a\) 的外部路径把两个新结点连接。其他分量至少附着于其中一个新结点，故没有游离环或脱落分量。
\[
\text{每次以上分裂保持两外端点及全部内部边，并将 }
\sum_a\frac{\deg(a)-2}{2}\ \text{减少一。}
\tag{QFM21}
\]

现在仅考虑恰有四条内部边的这些图。若某结点度数至少六且没有自环，因为它至多有一个外部端点，至少五条不同内部边必须 incident 于它；这与内部边总数四矛盾。因此每个高于四阶的结点必带自环，可用 QFM19 作**恒等**分裂。每个分裂图依然只有四条内部边，每个结点仍至多含一个外部端点。

一直进行到所有结点度数不超过四。此时每份 \(U_2,U_4\) 都非负；对任何四阶结点使用 QFM21 的连接选对，再用 QFM20 分裂。所有乘在这个不等式旁的因子也非负。这个过程严格降低 QFM21 的非负整数，故必终止。最终所有内部结点度数二，整个图连通且只有两个外叶，所以是从原根到原源的一条链；没有独立闭环。全部四个观察指标求和恰给
\(v^{\mathsf T}A^3f\)。

为了保留准确系数，令
\[
c_2=1,\qquad c_4=2,\qquad c_6=16,\qquad c_8=272.
\]
它们满足对 \(r=2,3,4\) 的有限递推
\[
c_{2r}=\sum_{\substack{0\le j\le2r-2\\j\ {\rm odd}}}
\binom{2r-2}{j}c_{j+1}c_{2r-j-1}.
\]
两阶基值是一根方差一 spin；其余值也可逐次直接由此递推算出，无需全阶定理。每次自环分裂后所有分支的 scalar 权和恰恢复旧 \(c_{2r}\)；四阶不等式的两个分支权和为 \(2=c_4\)。故对上述任一四内边图 \(\mathcal G\)，其完整收缩 \(\mathcal T(\mathcal G)\) 满足
\[
0\le\mathcal T(\mathcal G)
\le\left(\prod_{a\ {\rm internal}}c_{\deg(a)}\right)
v^{\mathsf T}A^3f .
\tag{QFM22}
\]
这也可视作对 QFM21 整数的归纳：高阶阶段只有等式，直到剩下 \(U_2,U_4\) 才使用不等式，因此未提前乘上未知符号的高阶 tensor。有限求和使每次展开与重组均合法；实际不同边指标碰巧相等只保留更多真实重复，不改变 occurrence 计数或任何等式。

对 \(-\Delta^3\Phi_k(0)\)，先将六个微分方向分别分配到两份 covariance。只有大小为 \(0,2,4,6\) 的分配存留，因每份奇阶零场 cumulant 为零。三次 Laplacian 的三条成对指标边，加上原 dot product 指标 \(m\) 的一条边，共四条内部边。原 \(m\) 边使两结点图连通。两份偶 cumulant 的符号积为负，前面的负号准确消去它。

| 分配到第一 covariance 的方向数 | occurrence 分配数 | 两个次数 | 每个收缩的 scalar 系数 |
|---:|---:|---:|---:|
| 0 | 1 | \(2,8\) | \(1\cdot272\) |
| 2 | 15 | \(4,6\) | \(2\cdot16\) |
| 4 | 15 | \(6,4\) | \(16\cdot2\) |
| 6 | 1 | \(8,2\) | \(272\cdot1\) |

总常数因而是
\[
272+15\cdot32+15\cdot32+272=1504.
\tag{QFM23}
\]
应用 QFM22 得完整右侧预算
\[
0\le-\Delta^3\Phi_k(0)\le1504\,v^{\mathsf T}A^3f
=1504F_k\theta_3 .
\tag{QFM24}
\]
两端均为原根／原源，未以较大范数替换 \(F_k\)，未加入额外 replica，也未推断一般任意内边数的 contraction 结论。

## 6. 第四矩、三阶 UI 与原删域平方费用

QFM5 的有限第三次场迹给
\(-\Delta^3\Phi_k(0)=F_kE_{Q_k}\mathcal D_C\)。
QFM17–18 及 QFM24 相加并只除以原 \(8F_k>0\)，得
\[
\boxed{\quad
E[S^4+6\tau^2]\le200\theta_3+24E\tau.
\quad}
\tag{QFM25}
\]
系数200为 \((1504+96)/8\)，系数24为 \(192/8\)。将左侧 \(\tau\) 项完成平方，得到
\[
\boxed{\quad
E[S^4+6(\tau-2)^2]\le200\theta_3+24,
\qquad ES^4\le224 .
\quad}
\tag{QFM26}
\]
完成平方使用的是恒等式 \(6\tau^2-24\tau=6(\tau-2)^2-24\)，不是关于随机 \(\tau\) 的点态小值假设。这证明 QFM4，包括所有零率或 source-free 块边界。常数224未声称最优；已闭合 WPT 的四阶极限24仅给一般最优常数至少24。

新真实尾部后果是对 \(R>0\)
\[
\begin{aligned}
Q_k(S_C\ge R)&\le
\min\{1,R^{-1},2R^{-2},14R^{-3},224R^{-4}\},\\
E[S_C^3\mathbf1_{\{S_C>R\}}]&\le224/R,\\
ES_C^p&\le14^{\,4-p}224^{\,p-3}\qquad(3\le p\le4),\\
E[S_C^p\mathbf1_{\{S_C>R\}}]&\le224R^{p-4}\qquad(0<p<4).
\end{aligned}
\tag{QFM27}
\]
第一行的前三个非平凡旧常数及第三行的14均沿用原 QTM／RP 已闭合范围，不重新记作新结果。第二行跨全部合法有限模型趋零，故确实给原三阶占据量 UI。它不给四阶自身 UI，也不进行任何尚未建立的无限 current law 交换。

原 RP8 的一次迹已有精确 \(E[S^2+\tau]=2\theta_1\le2\)。代回 QFM25 还给
\[
E[S^4+6\tau^2+24S^2]\le200\theta_3+48\theta_1\le248,
\qquad E\tau^2\le124/3 .
\tag{QFM28}
\]
这是相同原 \(Q_k\) 的删域 Hilbert–Schmidt 四次费用。没有把它转移成 Gram 加权 \(\Pi_0\)、逐个 component 的点态费用或实际共同输出的 \(P^{-3}\) 预算。

## 7. 全阶尝试的失败点及严格边界

本稿形成前先读了 EH 的全阶 selected-pair 形式。曾考虑的一般路线是：在任意高阶结点用保持连接的选对不断分裂，最终只剩原根到原源的一条链。若额外引入各阶的 selected-pair cumulant 上界和全阶删域正性，会遇到形式候选常数 \(2^{-(n-1)}(\sec^4)^{(2n-2)}(0)\)。这仍是带未付假设的探索记录；本稿没有核准这项条件化的一般递推，也没有把该形式列为已证结论。

旧仓库 audit 及官方 BCS arXiv:2609.25348v1 Appendix A 给 CJN v2 一个辅助受限 partition 断言的反例，明确没有反驳最终 Ursell 单调性。实际的 CJN 证明补充或独立替代没有在本任务中核准；故本稿不从其 Theorem 1 直接拿一般所需符号。只看重复标签被允许的定理声明，不能支付这项具体来源缺口。

QFM22 的四内边限制是实质性的。五条内部边可以全部平行，连接两个各自带一个外部端点的六阶结点；图连通、无自环、恰有两外叶且内部度都偶。重复自旋平方式此时不能按抽象图保证选出一条自环；QFM20 也只适用于四阶。这个图仅指出本有限算法的适用边界，不是原五阶占据矩、真正高阶 cumulant 或指数可积性的反例。

左侧第三次迹也只在 QFM14 所列两种可能带负号的项上使用了 QFM15–16。没有证明后继更多次迹只出现这些费用，更没有把这次有限数值常数冒充全阶递推。

旧 single-spin-energy-zero-radius.md 证明的零半径是实际观察时间能量的普通 Taylor 半径；旧 polynomial-cumulant-hierarchy.md 的发散例子则针对一项全阶上界级数。二者均提醒不能用形式展开代替真实正时间积分或 UI，但没有否定本原 \(Q_k\) 的正指数矩。WPT 已排除 \(\lambda\ge1\) 的统一 \(Ee^{\lambda S}\)；本稿没有重做该路径族，也未关闭 \(0<\lambda<1\)。

## 8. 精确来源、形成与冻结范围

**已实际闭合的直接新输入 QTM 链。** 本作者在 QTM 完整主稿形成之后收到 root 的完整指定非作者、非盲审票，亲自一次无截断读取全部240 LF，再形成并全文回读实际作者接收。四个保护对象如下，本稿不改其字节：

| 对象 | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| weighted-current-third-moment.md | 29,924 / 446 | 37cdc5f14a86a0e1ad866f43e321bb73a9e2dc68534e111660db81b21c93052c | d2c2d13b9574f837e7350e869320bfdd1e511b44 |
| weighted-current-third-moment-author-freeze.json | 9,120 / 166 | 45e4117ed706ed1a5b7eab777db59929481b5cb31d8a55626ff9c0abcf2800de | 7c097fdb17801b8f475dbbe68586c9654bc9f690 |
| weighted-current-third-moment-review.md | 18,723 / 240 | 0fbc12e303b1ac567ef94f9cf36a4e5c40fa6360bcaabd99c4b47dde4e253db3 | d250e1d21f5105cfa13088205fc750c2783a40de |
| weighted-current-third-moment-acceptance.md | 9,883 / 84 | 8c2e3f4750837e65a84919e0e502462bf4071e2f50bf70eac4fe88acadedeee3 | 4ed7b59f5d5b1e4e9725e43ba892fb92c4e6be71 |

QTM 的有限 QTM5–10、重复六阶 identity 与旧 RP8 低矩是本稿采用输入。原 ALB main／独审／实际接收的既有全文范围继续按 QTM source record 复用；RP、GM、HM 主稿的本人完整先行阅读也保持其实际记录，不称本阶段重新读了全部祖先或补齐未读 review／reception。HM 的一般全异四针 CJN 前提不是 QTM 或本稿的依赖。

**本阶段实际来源 intake 与查重。**

| 文件或主源 | 实际阅读与使用边界 |
|---|---|
| peer_joint_upstream/zero-field-eighth-tensor.md | 全文486 LF，21,914 B，SHA256 4c0c774435c52fea4ba395f43b58e69c9639867e08aeb82aff9c6a5dd547ad79，Git dc1eb4acf6a9715b2d8f721e7e39cac27e3e42ab。作者 advance_zero_field_hierarchy 与3.3.5 root；其 E15 的 selected-pair 形式是本阶段的明确先行启发。本人没有读其完整独审／接收，不采用其有额外 CJN 前提的 tensor bounds。 |
| peer_joint_upstream/single-spin-energy-zero-radius.md | 全文288 LF，10,760 B，SHA256 e1a06221aa7752708704abb50fcf24344bc7bafc26698753f2f03aa0c6fb4e19，Git72fb1cc00b14c9fed10a4a90585cd2440f03936b。完整读其 Laplace、Taylor 及余项证明，只作方法边界，不作本第四矩前提。 |
| occupation-reference-polynomial-cumulant-hierarchy.md | 全文177 LF，Git91906e3e5f53b6bd8615eb2c141473d483b4d10c。有限 degree 与发散 majorant／真实信息的区别；本稿不采用其不同法则的预算。 |
| occupation-reference-cumulant-monotonicity-audit.md | 全文72 LF，Git91cb708419e5b4b7b8a2ce66a79022783cfa0ce6。精确来源风险导航；未运行其程序，也不把它的旧审查当成本稿新票。 |
| occupation-reference-static-exponential-covariance-deletion-tails.md | 仅 LF1–120，Gitb46d023fd437fdfb7aa6296ef3307d62131252c1。指定 Gaussian-source/SQ 类的删域平方 \(\Gamma\) 尾合同，不是一般原根 \(S_C\)。未读部分不采用。 |
| occupation-reference-source-cumulant-repeated-indices.md | 全文88 LF，Git143e1beeae1e1694131c982a31696cbaabc4e0e1。不同 source／overlap tensor 的重复索引费用，不作本稿前提。 |
| [CJN arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2) | 本阶段实际读取 rendered0–189、235–345、575–768，覆盖 model、全阶声明、Prop2 受限式和完整 §4 重复标签讨论。没有完整读其 §§2–3 组合证明，不声称全篇重审，不采用一般耦合单调性。 |
| [BCS arXiv:2609.25348v1 Appendix A](https://arxiv.org/html/2609.25348v1#A1) | 实际完整读 rendered465–524 的附录，并对照 CJN 原定义；其辅助反例与最终命题未被反驳的区别已核清。本稿不采用其 planar gap 定理、条件树界或未读主体。 |

固定 main604f48fa9ea582e9ca6f7bfa635d894f74d118e9 的 batch24-work-title-inventory.json 只作 parent 提供的直接 work 名称／blob 导航；没有把248条名称当成正文阅读或全仓首次性证明。先前 proper-four-mark Q、MCE 等 intake 仍是不同量的限定来源，不借它们迁移原概率。

**本稿冻结前的后续任务与新来源。** QFM1–28 的完整证明文字已经写成后，root 请求先审其另行冻结的 CTP 应用；本作者暂停 QFM，作为非盲依赖作者、CTP 新应用形成非贡献者完成那张应用票，再按指示读取新增 DL。此顺序没有使 CTP 的票成为 QFM 的审票。恢复后全文回读本稿的 1–180、181–360 及 361 LF 至文末，再完成本段来源补充、§7 未证一般路线的措辞收紧和冻结状态回读；DL 未提供新的 QFM1–28 公式或修补。

DL 来源是固定 33001d7c06465afb1673ad18b630f437c10499d0 下 3.3.2/work/sixth-cumulant-complete-deletion-loss-budget.md：主稿 27,024 B /440 LF，SHA256 b4a20af2e1ee43ee497a6ab079219308ab35942d8bae5e81093649be530d20c1，Git 77b0a145a133f2b2e9c3c5d2c8269356c4e2b13e；其 batch112-report.md 7,821 B /129 LF，SHA256 034701214209dc3d49f89691bb1392cc180bc02e3640c1eea77a201fb3e0962b，Git 39bd480d2b205aa4e5af1b5dfbda9a2a9c074ca8。两件均已全文读，其548 LF审票仅 metadata、未读正文；SB等祖先未因这次 intake 获得新阅读或采用。记录者明确承认 DL 的同一完整 ratio／四次 field jet／重复标签，以及同源 pair law 下的平方 variance-loss 和第四-deficit-loss 预算；它不是本稿原适配 q 占据量的第四矩。DL 的全异第四删域正性输入没有进入本稿。完整实际交叠及 QTM 先冻结、后获读 DL 的有限时间关系见 weighted-current-third-moment-postfreeze-dl-intake.md，9,269 B /74 LF，SHA256 9e5e73b719f5208fe99dac3dda8c7d97143d65c58a50932688909f0aaaa97fee，Git d5d027526402277bfb65559c7bd8de4005e2749b；不声称两边形成时间或全球优先性。

**真实形成角色。** 本稿的新第三次迹、两项负部费用、四内边收缩和224后果由 /root/source_split_review 独立形成。root 分配后继目标、提供来源导航并收取范围摘要；未提供这些新公式、推导或修补，也没有编辑本稿。repeated_sector_bounds 仅互报已读源和其另一 Gram 路线范围，没有参与本稿形成。本稿没有其他数学 helper；旧任务的辅助代数参与不转为这次贡献或票数。

QTM 独审到达时本作者暂停后继研究，完成其真实全文接收后恢复本稿；没有借这个顺序让旧审票覆盖本新结果。新 QFM 必须另行完整非作者审查后才采用。任何后继包装、root 作者接收或来源阅读均不增加新独审票。

**程序与原目标。** 本新推导不执行数学程序、模拟、浮点扫描、枚举、CAS 或旧 checker；只有管理性的 uv Python 用于读取／校验文本身份。单自旋1504是上面的手算系数核对，不是程序证书。没有数学程序禁令被虚构为仓库规则。AGENTS 的已完整读不变 blob 是0f0b092d419aeb62b1cccce22a8c66929b38e05a，AGENTS2 未读；原 input／ENTRY 合同继续遵守。

所有新文件只在本 scratch 写入，原冻结主稿、来源缓存、自己的已发布 snapshot、其他 unit、共享文件及 remote 不修改。原固定纯幂、全实尺度唯一场、全部实 Schwartz 混合矩、非 Gaussian 振幅、OS／聚类、光滑分离核和有限像 Möbius／SCT 共变合取保持 OPEN。本稿已完成作者全文回读并精确冻结；尚无新独审票，须由指定非作者全文审查后，再由实际作者本人全文接收该票，方可采用。
