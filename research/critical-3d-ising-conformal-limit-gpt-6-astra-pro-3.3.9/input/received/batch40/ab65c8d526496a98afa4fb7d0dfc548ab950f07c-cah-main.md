# CAH-author-v1：一般图割集比较与单环任意更新的原命中曲率

主要作者：/root/advance_matrix_marks（MM）。Unit：Ising 3.3.5。日期：2026-10-12 UTC。

**状态：新的完整手工解析作者候选，0张独立数学审查票、0张采用票。** 本稿另立于已冻结 CNH、CSH 与自然第56批。新增步骤是一般图割集命中与常标记的精确正余量，以及单环两条开弧的分类；结合已审 CSH 定理 A，消去 CSH 全命中/B/fixed-D Gram 结论中的邻根更新限制。MCC9 常标记身份、CSH singleton、root 的原 Gram 正锥和 MCC 后配对代数保留原有优先权，不算本稿新发明，也不转移旧审查票。

原3D临界非高斯共形全标度极限继续 **OPEN**。本稿还把 MCC 的有限分数平方到组件质量比较延伸到任意单环更新，保留原 full w、full q、full Π、同一实际输出、N_{CD} 和共同 p_t^{-3}；带 N 的右侧质量尚无统一支付，移动删除矩阵与原实际第四张量预算未由此完成。

## 1. 原对象、场和准确范围

一般图部分令 \(\mathcal H=(V,E,J)\) 为有限简单铁磁图，\(0\le J_e<\infty\)，\(h\in\mathbb R^V\) 的每个坐标有限。所谓连通使用正耦合边；零耦合边不支持正 current。单环部分再要求图恰为至少三点的简单单环且每条边 \(J_e>0\)。不加入强耦合、均匀耦合、均匀场或场同号假设。

所有分区按每个自旋归一化：
\[
 Z_D(h)=2^{-|D|}\sum_{\sigma_D}
 \exp\!\left(\sum_{e\subset D}J_e\sigma_e+\sum_{v\in D}h_v\sigma_v\right),
 \quad Z_\varnothing=1,\quad
 \zeta_D(h)=Z_D(h)/Z_D(0).
 \tag{CAH1}
\]
令 \(G_{xr}=E_0\sigma_x\sigma_r\)。原两份整数 current 的 source 为
\((\{x\}\triangle\{r\},\varnothing)\)，每份权重为 \(\prod_e J_e^{n_e}/n_e!\)。
\(W_{xr}(C)\) 对 C 内 union 连通且覆盖 C 每个顶点的两份 current 求和，两个指定端点都保留在 C 中。特别 \(x=r\) 只消去 parity source，根仍属于原完整组件，\(G_{rr}=1\)、\(W_{rr}(\{r\})=1\)。

保留原 raw 和归一化渠道：
\[
 \widehat Q_{xr}(C)
 =\frac{W_{xr}(C)Z_{V\setminus C}(0)^2}{Z_V(0)^2},
 \qquad Q_{xr}=\widehat Q_{xr}/G_{xr}\quad(G_{xr}>0),
 \qquad R_C(h)=\frac{\zeta_{V\setminus C}(h)}{\zeta_V(h)}.
 \tag{CAH2}
\]
若 \(G_{xr}=0\)，不用 \(Q_{xr}\)；全部 raw 项为0。MCC3–5 的原有限协方差身份为
\[
 \sum_C\widehat Q_{xr}(C)=G_{xr},\qquad
 \sum_C\widehat Q_{xr}(C)R_C(h)^2
   =\operatorname{Cov}_h(\sigma_x,\sigma_r).
 \tag{CAH3}
\]
它在任意有限 signed fields 成立，保留原 exterior 分区平方。此处采用已审 MCC 的原恒等式，不将其重算为新结论。

置 \(m_i=E_h\sigma_i\)、\(m_i^C=\widetilde E_{V\setminus C,h}\sigma_i\)，后者在 C 上零延拓；记 \(\delta_i^C=m_i-m_i^C\)、\(I_i^C=\mathbf1_{i\in C}\)。对固定标记 \(\phi\)，
\[
 U_{xr}^{\phi}=E_{Q_{xr}}[R_C^2\phi(C)],\qquad
 \mathcal G_{xr,i}^{\phi}
 =E_{Q_{xr}}\!\left[R_C^2\phi(C)
       \{I_i^C-(\delta_i^C)^2\}\right].
 \tag{CAH4}
\]
标记、Q、原 q、原 w 都不随物理场求导而改变。由 MCC7–8，固定其余物理场后 U 是 \(m_i\in(-1,1)\) 的精确二次式，且
\[
 \mathcal G_{xr,i}^{\phi}
 =-\tfrac12(1-m_i^2)^2\frac{d^2U_{xr}^{\phi}}{dm_i^2}.
 \tag{CAH5}
\]
因此非负曲率等价于该后验坐标均值下凹性，不是对 \(h_i\) 的普通凹性。

**一般图定理。** 若 P 是 r–i 的顶点割集，准确含义为每个含 r、i 的正边连通顶点集都命中 P，则原 \(\phi_P(C)=\mathbf1_{C\cap P\ne\varnothing}\) 满足
\(\mathcal G_{xr,i}^{\phi_P}\ge\mathcal G_{xr,i}^1\ge0\)，对所有 \(G_{xr}>0\) 渠道和任意有限实场成立。允许割集含端点；P 与端点不交时，这等价于所有正边 r–i 路径都穿过 P。若 r、i 本来不连通，则条件可以为空泛的，结论仍非负。证明见§2–3。

**单环定理。** 在严格正有限耦合单环上，任意 r、x、i 和非空 \(P\subseteq V\)，
\[
 \boxed{\ \mathcal G_{xr,i}^{\phi_P}(h)>0.\ }
 \tag{CAH6}
\]
全部重复标签允许，i 无须邻接 r。常数和各非空命中标记的固定有限非负组合均非负；非零这种表示严格正。原 full w 混合、每个固定 B 条目、同根原支持中 fixed-D 的完整有序 Gram 随后成立，范围仍限单环。空 P 的曲率恰为0。

## 2. 常标记：完整重推 MCC9，并处理全部标签重合

固定 \(h_{V\setminus\{i\}}\)，令 \(p=(1+m_i)/2\)。
对任意标签 a 定义
\[
 \mu_a^\pm=E_h(\sigma_a\mid\sigma_i=\pm1),\qquad
 \Delta_a=\mu_a^+-\mu_a^-.
\]
这两个条件均值不依赖 \(h_i\)。同理
\(c_\pm=\operatorname{Cov}_h(\sigma_x,\sigma_r\mid\sigma_i=\pm1)\)
不依赖 \(h_i\)。条件协方差公式给
\[
 \operatorname{Cov}_h(\sigma_x,\sigma_r)
 =p c_++(1-p)c_-+p(1-p)\Delta_x\Delta_r.
 \tag{CAH7}
\]
CAH3 使 \(U_{xr}^1=\operatorname{Cov}_h(\sigma_x,\sigma_r)/G_{xr}\)。
第一项对 \(m_i\) 仿射，\(p(1-p)=(1-m_i^2)/4\)，故
\[
 \frac{d^2U_{xr}^1}{dm_i^2}
   =-\frac{\Delta_x\Delta_r}{2G_{xr}},\qquad
 \operatorname{Cov}_h(\sigma_a,\sigma_i)
   =\frac{1-m_i^2}{2}\Delta_a.
\]
代入 CAH5，得到准确的既有常标记公式
\[
 \boxed{\ 
 \mathcal G_{xr,i}^{1}
 =\frac{\operatorname{Cov}_h(\sigma_x,\sigma_i)
          \operatorname{Cov}_h(\sigma_r,\sigma_i)}{G_{xr}}
 \ge0.\
 }
 \tag{CAH8}
\]
非负性直接由 CAH3 的正 raw 展开，未另用 signed-field 的新外部相关不等式。

若 a=i，\(\mu_i^\pm=\pm1\)、\(\Delta_i=2\)，其条件协方差为0；所以上述计算仍逐项成立。x=r 时 CAH7 是条件方差公式，分母为 \(G_{rr}=1\)。x=r=i 时得到 \((1-m_i^2)^2\)，与 CAH4 的 \((1-m_i^2)U_{ii}^1\) 完全一致。没有排除任何重复端点。

在一个正边连通分量 K 中，任意 a,b 的有限场协方差严格正：取 K 内 a–b 简单路径作为第一 current 的1占据，第二 current 在 K 的所有正耦合边上各取2、零耦合边取0；若 a=b，第一 current 取0。两份 source 正确，第二份每个顶点的度为偶数，union 连通，权重严格正。K 单点的重复根使用 \(W_{aa}(\{a\})=1\)。CAH3 中该项的外部分区和 R 都严格正。因此若 \(G_{xr}>0\) 且 i 与 r 在同一正边分量，CAH8 严格正。特别正耦合单环上对任意 x,r,i 都严格。

另一个反复使用的恒等式是：若固定 \(\psi\ge0\) 在全部避 i 的原组件上为0，则 \(m_i^C=0\) 在其支持上，
\[
 \mathcal G_{xr,i}^{\psi}
 =(1-m_i^2)E_{Q_{xr}}[R_C^2\psi(C)]\ge0.
 \tag{CAH9}
\]
这是 MCC 的含点支持观察；本稿使用其准确支持条件。

## 3. 一般图割集命中的精确比较

先给一个稍一般的支持引理。设固定 \(0\le\phi\le1\)，并且在所有含 i 的正质量原组件上 \(\phi=1\)。在 i∈C 上，\(\phi-1=0\)；在 i∉C 上，CAH4 的花括号为 \(-(\delta_i^C)^2\)。于是
\[
 \mathcal G_{xr,i}^{\phi}-\mathcal G_{xr,i}^{1}
 =E_{Q_{xr}}\!\left[
   R_C^2(1-\phi(C))(\delta_i^C)^2\right]\ge0.
 \tag{CAH10}
\]
右侧精确保留所有未命中的负支持贡献。这里没有使用“递增标记的逐点顺序必推出曲率顺序”。

对定理中的 r–i 割集 P，每个原 C 连通且含 r；若还含 i，则必命中 P。因此 \(\phi_P\) 满足上面的条件，给
\[
 \boxed{\ 
 \mathcal G_{xr,i}^{\phi_P}
 =\frac{\operatorname{Cov}_h(\sigma_x,\sigma_i)
          \operatorname{Cov}_h(\sigma_r,\sigma_i)}{G_{xr}}
  +E_{Q_{xr}}\!\left[
      R_C^2\mathbf1_{C\cap P=\varnothing}(\delta_i^C)^2\right]
 \ge0.\
 }
 \tag{CAH11}
\]
这证明一般图定理。若 i 与 r 在同一正边分量，第一项严格正；若不在，分区因子化使对应协方差与 \(\delta_i^C\) 都为0，结论恰为0。P 含 r 时标记恒1；P 含 i 时只要 C 含 i 就必命中，CAH11 同样成立。它适用于固定割集及其非负组合，不推出一般图每个 hitting、更不推出任意递增全标记。

## 4. 单环任意更新：两条开弧的分类

本节分类所用的 singleton 输入只有已审 **CSH 定理 A / CSH3**：
在同样的正耦合有限单环和任意有限实场上，任意 x,r,i,j（包括全部重合）有
\(\mathcal G_{xr,i}^{\mathbf1_{j\in C}}>0\)。
本稿使用其完整任意 source 版本，未重新证明弧传递矩阵，也不把 CSH 邻根定理 B 当作任意更新的前提。

先处置 i=r。所有原组件都含 i，故 CAH9 对任意非负标记成立。非空 P 下，取前节构造在全环的两份 current，给 \(Q_{xr}(V)>0\)；因此 \(\phi_P(V)=1\)、\(R_V>0\)、\(1-m_r^2>0\) 使曲率严格正。若 x=i，所有原组件也含 i，完全相同的支持证明适用，不管 i 是否为根。

以下假定 i≠r。沿环从 r 到 i 的两条简单路径分别记为 L、R；删去两端点，得不交的开弧 \(L^\circ,R^\circ\)，其并为 \(V\setminus\{r,i\}\)。若 r、i 相邻，其中一条开弧为空；不引入任何零长度传递矩阵。

若 P 含 r，标记恒1，由 CAH8 严格正。若 P 含 i，由 CAH11 严格正。因此只需考虑非空 \(P\subseteq L^\circ\cup R^\circ\)。

**情形一：P 在两条开弧中都非空。** 每条 r–i 简单路径恰为 L 或 R，故都命中 P。任意连通 C 含 r、i 时含一条这样的路径，所以 P 是 r–i 割集。CAH11 立即给
\(\mathcal G_{xr,i}^{\phi_P}\ge\mathcal G_{xr,i}^1>0\)。

**情形二：P 完全落在一条开弧。** 设 \(P\subseteq L^\circ\)，取沿 L 从 r 出发遇到的第一个 P 顶点 j。任意避 i 的原 C 是删 i 后路径中的连通顶点区间，且含 r（同时必须含 x）。在 L 这一侧，它与从 r 出发的开弧相交于一个前缀。因此对全部避 i 的原组件，
\[
 \mathbf1_{C\cap P\ne\varnothing}=\mathbf1_{j\in C}.
 \tag{CAH12}
\]
一方面 j∈P，所以在全部 C 上
\(\psi(C)=\phi_P(C)-\mathbf1_{j\in C}\ge0\)；
另一方面 CAH12 使 \(\psi=0\) 在全部避 i 支持上。由 CAH9 和 CSH3，
\[
 \boxed{\ 
 \mathcal G_{xr,i}^{\phi_P}
 =\mathcal G_{xr,i}^{\mathbf1_{j\in C}}
 +(1-m_i^2)E_{Q_{xr}}[R_C^2\psi(C)]
 \ge\mathcal G_{xr,i}^{\mathbf1_{j\in C}}>0.\
 }
 \tag{CAH13}
\]
若 P 在 \(R^\circ\)，完全交换 L、R。两种情形穷尽所有非空 P，证明 CAH6。

此证明不要求整个避 i 区间族全序。只落一侧时用该侧前缀；横跨两侧时用割集和常标记支付。没有将两个 singleton 的 OR 展成带负交项的公式，也没有擅自把 singleton 非负性当成任意并集闭包。

| 退化配置 | 本稿的实际处置 |
|---|---|
| P=∅ | 标记及曲率均为0。 |
| i=r 或 i=x | 所有渠道组件含 i，用 CAH9；全环正质量给非空命中的严格性。 |
| x=r | 原重复根仍在 C；CAH8 使用条件方差，CAH12 只用根连通性；CSH3 输入明确包括此渠道。 |
| P 含 r 或 x | 标记在该渠道恒1，CAH8 适用；即使不单列 x∈P，前述分类也保持正确。 |
| P 含 i、特别 P={i} | CAH11 或直接含 i 支持；不作“删掉 i 后最近点”的空集合选择。 |
| 最近点 j=x 或其他标签重合 | CSH3 的对应已审重复标签结论适用；不存在漏掉该 source 的求和。 |
| r、i 相邻，一条开弧为空 | 非空 P 只能落另一侧或含端点，前述情形直接覆盖。 |

## 5. 原 full-source 混合与固定 coverage 正锥

固定原 \(w\ge0\)，\(F=Gw\)。若 \(F_r>0\)，原根 law 恰为
\[
 Q_r(C)=\sum_{x:G_{xr}>0}
     \frac{w_xG_{xr}}{F_r}Q_{xr}(C)
       =\frac1{F_r}\sum_xw_x\widehat Q_{xr}(C).
 \tag{CAH14}
\]
这些系数固定、非负且和为1。没有重新选 source，没有把 q 代作 w，也没有删去 \(x=r\)。同一 h 下的 R、m、删域均值和标记不随 source 指标改变，故
\[
 \mathcal G_{r,i}^{\phi}
 =\sum_{x:G_{xr}>0}\frac{w_xG_{xr}}{F_r}
           \mathcal G_{xr,i}^{\phi}.
 \tag{CAH15}
\]
一般图割集定理以及单环全部命中结论各自在其原范围传给此混合。正耦合单环上只要 \(F_r>0\)，非空命中严格正。

对
\(\phi(C)=a_0+\sum_{\varnothing\ne P\subseteq V}a_P\phi_P(C)\)，
固定 \(a_0,a_P\ge0\)，CAH8、CAH6 和线性给所有更新的非负曲率；若至少一个系数严格正，则严格。系数个数有限。这里只证明这个 coverage 正锥，不称其含所有递增标记，也不称它在乘法下闭合。

## 6. 原 B 和 fixed-D 完整有序 Gram

保持原固定有限非负率 q，零场相关矩阵 G 以及原删除零延拓。令
\(b_C(u,v)=G_{uv}-\widetilde G^{V\setminus C}_{uv}\)，
\(B_C(u,v)=\sqrt{q_uq_v}\,b_C(u,v)\)。
本节先在正耦合单环上。删根 r 后 T 是一条路径，而每个原 C 都含 r。

对 u,v≠r，记 \(P_{uv}\) 为 T 中含两端点的唯一路径，
\(\rho_{uv}=\prod_{e\in P_{uv}}\tanh J_e\)；u=v 时路径只有该点，空边积为1。零场森林的两点相关是唯一路径上的 tanh 乘积：可先对路径外叶子逐个求和消去 cosh 因子，再在路径上求和；不同森林分量各自零均值，相关为0。因此
\[
 \widetilde G^{V\setminus C}_{uv}
   =\rho_{uv}\mathbf1_{C\cap P_{uv}=\varnothing},\qquad
 b_C(u,v)=(G_{uv}-\rho_{uv})+\rho_{uv}\phi_{P_{uv}}(C).
 \tag{CAH16}
\]
若 u=r 或 v=r，删域条目恒0，所以 \(b_C(u,v)=G_{uv}\) 是常数。

非根 u≠v 的环上另一条路径通过 r，令其 tanh 积为 \(\tau_{uv}\)。环的高温展开只有空偶子图和全环偶子图；两点奇源子图只有这两条路径，因而
\[
 G_{uv}=\frac{\rho_{uv}+\tau_{uv}}{1+\rho_{uv}\tau_{uv}},
 \qquad
 G_{uv}-\rho_{uv}
 =\frac{\tau_{uv}(1-\rho_{uv}^2)}{1+\rho_{uv}\tau_{uv}}\ge0.
 \tag{CAH17}
\]
u=v 时两者均为1，根行列 G 非负。故 CAH16 的常数和命中系数非负；固定 B 条目属于§5的同一正锥。对任意更新 i、原渠道及 full w 混合，其曲率非负；若 \(q_uq_v>0\)，则严格。非根条目用 \(\rho_{uv}>0\) 与非空路径命中严格性，根条目用 \(G_{ru}>0\) 与 CAH8。

固定同根原支持中的 \(D\ni r\)，原 Gram 为
\[
 g_r(C,D)=\langle B_C,B_D\rangle_{\rm HS}
 =\sum_{u,v\in V}q_uq_v\,b_D(u,v)b_C(u,v).
 \tag{CAH18}
\]
CAH16–17 同样使 \(b_D(u,v)\ge0\)。因此对 C 的这一个固定 mark 是非负 coverage 组合，所有更新曲率非负。所有根行列、对角、重复标签和两种非对角次序都在原全序和中；没有三角求和替代，也无需 B 为 PSD。若 \(q_r>0\)，rr 项为 \(q_r^2\) 倍常标记，给严格正。该严格性不意味着对全场一致的正下界。

这一正锥表示和完整 fixed-D Gram 归约继承 root 已披露的作者侧贡献；新变化仅为 CAH6 对全部单环更新适用。一般图割集定理本身不使一般图 B/g 落入此锥。

## 7. 原 Π 双和：固定场的分数平方由质量支付

本节只在单环结论的范围，不借用 MCC 的三角块全标记定理或 TG domination。设原
\[
 I=\{i:q_i>0\},\quad
 d_C(h)_i=\sqrt{q_i}\,\delta_i^C(h),\quad
 M_C=\sum_iq_iI_i^C=\operatorname{tr}B_C,\quad
 f_r=\sqrt{q_r}F_r.
 \tag{CAH19}
\]
d 的欧氏范数已经包含一次 q 权重，后文不再在该范数外重复乘 q。

对每个 i、fixed D，以 \(\phi(C)=g_r(C,D)\) 代入已证曲率，先乘 q_i 再求和，得到
\[
 E_{Q_r}[R_C^2g_r(C,D)\|d_C\|_2^2]
 \le E_{Q_r}[R_C^2g_r(C,D)M_C].
 \tag{CAH20}
\]
这在原组件平均后成立，不是逐 C 的分数界。D 在使用曲率时固定，\(R_D^2\) 尚未放入 mark。

令
\[
 T_0=4\sum_r f_r^2\|E_{Q_r}B_C\|_{\rm HS}^2,\qquad
 \Pi_0(r,C,D)=\frac{4f_r^2}{T_0}Q_r(C)Q_r(D)g_r(C,D).
 \tag{CAH21}
\]
根和仅取 \(q_r>0,F_r>0\) 的原非零项。它就是 MCC31/RP 的原 Gram law；不除以单项 g，不改 source-column law。若有这样的根，\(B_C(r,r)=q_r\) 使 T_0>0；否则不形成 Π 或 T_0^{-1} 比值。所有观察标签仍使用完整原 I，全部有序 r,u,v 和重复标签均保留。

现在才将 CAH20 乘 \(Q_r(D)R_D(h)^2\)，求 D 和，再乘原根权 \(4f_r^2/T_0\) 求 r 和。记 \(S_{CD}(h)=R_C(h)^2R_D(h)^2\)，得到
\[
 E_{\Pi_0}[S_{CD}\|d_C\|_2^2]
 \le E_{\Pi_0}[S_{CD}M_C].
\]
交换两个原组件标签再相加，给
\[
 \boxed{\ 
 E_{\Pi_0}[S_{CD}(\|d_C\|_2^2+\|d_D\|_2^2)]
 \le E_{\Pi_0}[S_{CD}(M_C+M_D)].\
 }
 \tag{CAH22}
\]
C、D 以及全部分数用同一 h。乘 \(R_D^2\) 是对已经成立的固定场不等式乘非负数，未对含 \(R_D^2\) 的标记求导。步骤严格依照 MCC32–33；新结论是它现在可用于任意单环更新，配对代数优先权仍归 MCC。

若定义固定零场矩阵的似然张量
\(\mathfrak A_r(z)=2f_rE_{Q_r}[R_C(\sqrt q\,z)^2B_C]\)，
由 \(\partial_{z_i}R_C^2=-2R_C^2d_C(i)\)，直接展开原组件均值的平方，得
\[
 \frac{\|\nabla_z\mathfrak A(z)\|_{\rm HS}^2}{T_0}
 =4E_{\Pi_0}[S_{CD}\langle d_C,d_D\rangle]
 \le2E_{\Pi_0}[S_{CD}(M_C+M_D)].
 \tag{CAH23}
\]
HS 范数遍历全部原 r,u,v 和导数 i；用 \(2\langle d_C,d_D\rangle\le\|d_C\|^2+\|d_D\|^2\) 后才用 CAH22。首项非负来自整个范数平方，而非每个内积非负。没有 Jensen 替换组件均值平方。这是 MCC36 的首段代数，不继承其另外依赖 TG/DC 的数值尾界。

## 8. 同一实际输出及共同 p_t^{-3} 原样保留

取一个原零场 Ising 样本 \(\sigma\)，以及独立标准 Brownian 噪声 \(B_t^{\rm raw}\) 于完整 \(\mathbb R^I\)。令
\[
 O_t=t(\sqrt q\,\sigma)+B_t^{\rm raw},\qquad
 h(t)=\sqrt q\,O_t,\qquad q_\Sigma=\sum_{i\in I}q_i.
\]
等价地 \(h_i(t)=tq_i\sigma_i+\sqrt{tq_i}Z_i\) 使用同一个原样本。\(t>0\) 的实际密度和原删域零信号密度为
\[
 p_t(z)=\varphi_t(z)e^{-tq_\Sigma/2}\zeta_V(\sqrt q\,z),
 \quad
 p^0_{C,t}(z)=\varphi_t(z)e^{-t(q_\Sigma-M_C)/2}
                    \zeta_{V\setminus C}(\sqrt q\,z).
 \tag{CAH24}
\]
两者都在完整观察空间 \(\mathbb R^I\)，被删坐标仅信号为0，噪声仍在。原恒等式（MCC37–38）为
\[
 p_t(z)S_{CD}(\sqrt q\,z)
 =e^{-t(M_C+M_D)}
     \frac{(p^0_{C,t}(z))^2(p^0_{D,t}(z))^2}{p_t(z)^3}.
 \tag{CAH25}
\]
共同三次分母没有抵消为分别归一化的两个单组件 law。

保留
\[
 N_{CD}(t)=E_{P_t}S_{CD}(h(t))>0,\qquad
 \nu_{CD,t}(dz)=\frac{p_t(z)S_{CD}(\sqrt q\,z)}{N_{CD}(t)}\,dz,
 \quad K(t)=E_{\Pi_0}[N_{CD}(t)(M_C+M_D)].
 \tag{CAH26}
\]
这些有限模型积分有限：零场翻转对称给 \(\zeta_V(h)\ge1\)，外部分区比不超过 \(\exp(\sum_j|h_j|)\)；d 和 M 在固定有限 q 下有界，实际场为有限 Gaussian 混合。因此正项 Tonelli 以及带符号内积的绝对可积求和均合法。

对 CAH22–23 按这个同一实际输出积分，准确得到
\[
 \boxed{\ 
 E_{\Pi_0}\!\left[
 N_{CD}(t)E_{\nu_{CD,t}}
       (\|d_C\|_2^2+\|d_D\|_2^2)\right]\le K(t),\qquad
 \frac{E_{P_t}\|\nabla_z\mathfrak A(O_t)\|_{\rm HS}^2}{T_0}
 \le2K(t).\
 }
 \tag{CAH27}
\]
t=0 时按原退化输出理解，R=1、d=0、梯度为0，不需要正密度形式的 \(\nu_{CD,0}\)。

**K(t) 尚未得到原要求的统一上界或小时间阶。** 不把它换为 \(E_{\Pi_0}(M_C+M_D)\)，不删 N，不声称逐 pair 的 normalized expectation 已被支付。PG 的零场全矩、MCC 三角块的 TG/DC 尾界、SAT 单钟界都不是这个替换的依据。CAH27 是保留原共同分母的有限 score-to-mass 比较，未完成一般图或原3D actual relative fourth-tensor 上界。

\(\mathfrak A\) 只含固定 B_C(0)。移动删除协方差差以及原第四张量中的矩阵导数项没有被 CAH23 控制；全标记曲率、全局固定标记 domination、带 moving matrix 的原配对核也未因此证明。

## 9. 零耦合、零渠道与源空独立分量

允许同一单环拓扑的部分 \(J_e\downarrow0\) 时，CAH6、coverage、B/g 和有限 score-to-mass 结论只声称非负连续延伸。给定极限 \(G_{xr}>0\)，原渠道有限和连续；若 G_{xr}=0，全部 raw 项为0，不形成 normalized channel。source 混合在极限 \(F_r>0\) 时直接使用
\[
 \mathcal G_{r,i}^{\phi}
 =\frac1{F_rZ_V(h)^2}
  \sum_xw_x\sum_C W_{xr}(C)\phi(C)Z_{V\setminus C}(h)^2
     \{I_i^C-(\delta_i^C)^2\}.
 \tag{CAH28}
\]
所有有限分区严格正；current 级数在有界耦合邻域被
\(\exp(2\sum_e J_e)\) 支配，组件数有限，因而可取极限。B/g 也连续；不在消失耦合上沿用 CSH 中含 \(O_A^2/E_A\) 的除法，不声称严格性保留。

为避免根 source 消失时出现 0/0，定义
\(\widehat Q_r(C)=\sum_xw_x\widehat Q_{xr}(C)\)，其总质量为 F_r。CAH21 的原系数可先写成
\[
 f_r^2 Q_r(C)Q_r(D)
   =q_r\widehat Q_r(C)\widehat Q_r(D),\qquad
 T_0=4\sum_rq_r\left\|\sum_C\widehat Q_r(C)B_C\right\|_{\rm HS}^2.
 \tag{CAH29}
\]
右式在 F_r=0 时原样为0。只要极限 T_0>0，原 Π 及上述有限不等式连续；T_0=0 时不归一化。实际积分的连续延伸由§8的 Gaussian 支配同样成立，无需新的数学程序。

原 q 固定，q_i=0 的观察分数、B 对应行列与求和费用为0，不重新赋权。在零边断开的源空分量上，原 F=0，因此没有非零源根项；对其他根的组件，该分量的分区在 R 中抵消，对应 d 与 B 行列为0。该分量的全部观察和噪声仍留在原实验及 CAH24 的全空间中。这里没有给源空块额外强加谱帽，也不需要新的 operator cap。上游给定的 qF≤w 及任何已有谱假设原样保留，本稿符号证明不调整它们且不依赖额外小 q 条件。

## 10. 证明依赖、实际阅读、归属和待审范围

MCC3–9 提供原 current 协方差和坐标曲率身份、常标记公式；§2把最后一个公式按条件均值完整重推并保留全部重复标签。CSH 定理 A 是本稿唯一采用的任意场 singleton 结果；其弧规范化、原整数占据、各 source/重复分子和严格 cavity 内点支付已经在其原独审中完整审核，本稿不把该旧票转成本稿票。§4的割集/单侧最近点分类为新的证明拼接，不使用 CSH 邻根定理 B 去证明自身推广。

root 已有的 Gram 正锥归约继续属于作者侧贡献；root 本轮提出非邻根 OR 研究方向、手工核对割集比较的符号与分类，并要求保留全部重复和零渠道，这也是作者侧反馈，0独审票。MCC32–33、36首段、37–38 的后配对与同一实际密度代数归原 MCC；root 本轮核定 CAH20 的“先 i/q、后 D/R_D²、再原根权”次序及未付 K(t) 边界，亦为作者侧0票。MM 的新增贡献是 CAH10–13 及其在单环全更新原 B/g、分数到质量接口中的适用域。

本轮实际新读取 MCC 的1–180和358–506，共329个不同 LF；CSH 的1–62和364–434，共133个不同 LF。正文数学输入新读合计462LF。此前本连续会话已实际全文读 MCC629以及 CSH434/source276/freeze217/独审438/独审证据1349，且已完成 CSH 作者接收124/315的全文读回。本轮对这些旧证明、来源与保护对象只做已注明重读或身份核查，不声称重新全文阅读所有祖先。TMC 只作已冻结 scope 边界记录，非本稿证明前提，未新读其全文。

来源的精确路径/字节/SHA256/Git 另见同名 source.json。旧 TMC 的一般图 all-mark 曲率障碍不被撤销；全局固定标记 domination D 是另一个尚待证明的命题。任意图的非割 hitting、一般图 B/g、任意标记产品、循环块在割点处的 gluing、实际 K(t) 的一致预算、移动 Hessian/第四张量、无限体积与原3D全尺度识别均未付。

本次只在新的 matrix_mark_research/cycle_arbitrary_update_followup/ 写本稿、来源和作者冻结三件。第56批及 CNH/CSH/MCC/TMC 原字节保持不变。没有数学程序、数值扫描、有限枚举、符号运算、旧诊断复跑或外部论文新阅读；所有 Python 仅通过 uv run 处理身份和 JSON。未读 AGENTS2，未改其他 unit 或远端。保存后须实际全文作者读回并核冻结身份；本候选仍为0独审票、0采用票，等待自己的完整独立非作者复审。
