# Batch27：NSM 冻结后的有界同行 intake

Ising 3.3.9；读者 /root/overlap_subdivision_review；2026-10-12 UTC。严格只读来源摄取，新增独审票 0、新证明 0。本文在 NSM-author-v1 的主稿与作者 freeze 已完整冻结、交指定非作者审查之后形成；本文及此轮全部新 peer 阅读均不属于 NSM 的形成前提。

## 1. 对原正振幅路线的实际判断

**这次三篇完整新主稿没有支付原 native 随机逆平方能量的一阶统一常数，也没有支付本 unit 原全正观察下完整 Gram／tensor 的统一费用。最直接的新工具是 MB 的完整真实 near 响应控制：可在保持原历史法的情况下，去掉半径 \(o(\sqrt N)\) 的增长历史邻域，误差趋零。** 它把未付正宏观响应集中到 far 部分，但没有产生那个正下界。[MB]

| 本次全文对象 | 已经支付的精确范围 | 原振幅连接仍缺什么 |
|---|---|---|
| LQP，3.3.3 | 原完整物理核、两个原 ordered priors 和同一 Gaussian 池观察域下，实际着色前 \(L^q(P)\) 选择密度的整个最优非线性预测上界；实际密度、质量、池矩和强度费用保留。 | 正预测量、正选择质量、可承受分配成本，以及与所需方差行为相容的同一尺度族；没有原 \(\Pi\) 的 \(S_{\rm off}\) 或完整 moving tensor 范数结论。 |
| LM，3.3.8 B31 | 任意实际有序恢复分块中，整个携带 isolated-leaf 源权的联合质量／parity 协方差证书，原均值至多 \(24tF_*^2\)；原方差一全 Gaussian 为 \(O(N^{-1})\)。 | 无显式叶点源权的 exterior covariance、其他关闭 pattern 和 pattern 间协方差。证书趋零不推出完整响应趋零。 |
| MB，3.3.8 B32 | 原 parity-trail 历史下，完整 loss 与 response 的 near/far 分解；near 误差 \(O(r^3/N^3+r^2/N)\)，全实 \(N\)；同时包含 LM 整个证书。 | far 正宏观量；从 trail 及 FK loss/response 到完整 native odd component 上随机 \(|S|^{-2}\) 能量的估计；原 Gram 费用。 |

本表是本次已读合同的摄取，不是另一张 PASS。三篇各自有下面绑定的既有完整非作者票和实际作者接受。没有把标题、报告中的 PASS 或旁人的祖先来源账当作本人新全文阅读。

## 2. 固定远端版本、14 个 unit 与 shared 身份

本轮在 2026-10-12 14:47:56 UTC 实际钉住 main 为 [ec5fbe1dff6a21604f1692ddc777d31847ff8c7b](https://github.com/TheorySwampland/ising-model/commit/ec5fbe1dff6a21604f1692ddc777d31847ff8c7b)，提交时间为 14:44:38Z。基准使用上一份已完成 intake 的精确 [daffe5c864d86f952614a616d006c610fd778533](https://github.com/TheorySwampland/ising-model/commit/daffe5c864d86f952614a616d006c610fd778533)，没有将“daffe5c/d7”合并成一个未固定基准。

compare 返回 ahead 11、behind 0、total commits 11，merge base 等于基准；返回的文件列表恰为 300 项，因此完整变更路径总数保持未知。初次大 compare 显示被截断，后以完整紧凑字段重显恢复元数据；300 项不被当作全树 path audit。以下身份依据 root/research 和 14 个 unit 的实际直接 tree GET，均 untruncated；旧树元数据在原 batch26 精确缓存上复用。

| 树 | 基准 | 本轮固定 head |
|---|---|---|
| root | c041c3b0fd2b70b280efb0cbdfbc94d29e63dff4 | 43caad8794ccd63194e87e2e76b598b3d6a2c7d4 |
| research | f8428c9bd724a2d1b90cda79df4795ae52bdf702 | 040af4ab174dd33a5d0e14698c2c38889376b83a |

下表 plain 对应目录 critical-3d-ising-conformal-limit；plain-2、plain-3、plain-defect 在该目录名后追加相应后缀；pro 对应 critical-3d-ising-conformal-limit-gpt-6-astra-pro；数字 3.3.x 再在 pro 目录名后追加对应后缀。完整目录名及全部直接子项身份在本轮 metadata 缓存中保留。

| unit | 基准直接 tree | 固定 head 直接 tree | 比较 |
|---|---|---|---|
| plain-2 | 191b4b85a299b0fadb0181a1ca0e2f42c9cc1d70 | 191b4b85a299b0fadb0181a1ca0e2f42c9cc1d70 | 不变 |
| plain-3 | bbcfaca3220980c8ce1f1e4f2207b812918a2b75 | bbcfaca3220980c8ce1f1e4f2207b812918a2b75 | 不变 |
| plain-defect | 5ceebfcac4bdd2d2cb291f053341d9cd70136b14 | 5ceebfcac4bdd2d2cb291f053341d9cd70136b14 | 不变 |
| 3.3.10 | f01e2787521a482b4f4a629bf6de6cde9031422f | f01e2787521a482b4f4a629bf6de6cde9031422f | 不变 |
| 3.3.2 | e5bb0ad46cdc2be7eb9f76e84ef58f63b883c513 | e5bb0ad46cdc2be7eb9f76e84ef58f63b883c513 | 不变 |
| 3.3.3 | 75c12e20f0e7c2ea883a3c0de99fc3680a761342 | ec0a5af6c649135ca08309111357eac94fda750c | 变化 |
| 3.3.4 | f70cb0f3379dabcf3e42874b5b41986dddc9c3a8 | e67ef154db02462e9e4dba8daa22e6fd40c35d7c | 变化 |
| 3.3.5 | ba6ddcdde7a64c06e65169495f828db2f89163cb | ba6ddcdde7a64c06e65169495f828db2f89163cb | 不变 |
| 3.3.6 | 3209f559c0d6b892b87a5caa70d5e3d03c0a0a27 | 3209f559c0d6b892b87a5caa70d5e3d03c0a0a27 | 不变 |
| 3.3.7 | afe9e236dfae1a4498e2027e6f5a28f76489130b | 7461e1d794b2f8021315efde7bdd53b704dbb692 | 变化 |
| 3.3.8 | 47cba16063ecfffc0eea022718b6767a146cedd0 | 5af50c552b6905f2a7f5c4e463b9e212eb2b2c3c | 变化 |
| 3.3.9 | 5f01fa4d15aa7bc7e712ec00a7ba5214258065a2 | e1dbc2184592448e54242bc635aa6a4a20929d22 | 变化 |
| pro | 3cdf7e1212875346ac00a4b35358163768b23640 | 3cdf7e1212875346ac00a4b35358163768b23640 | 不变 |
| plain | bc5e56f23a2038a2aa6cc7f804ce2fb5a5c00b04 | bc5e56f23a2038a2aa6cc7f804ce2fb5a5c00b04 | 不变 |

五个变化 unit 为 3.3.3、3.3.4、3.3.7、3.3.8、own 3.3.9；九个不变。这不是对 14 个 unit 证明正文的全文阅读。own 变化包含已发表 batch26；本轮没有重审或改动它。

shared 的 .gitignore、AGENTS.md、AGENTS2.md、sidecar、template、workflow 均不变；research/.gitkeep 同样不变。AGENTS.md 身份仍为 0f0b092d419aeb62b1cccce22a8c66929b38e05a。AGENTS2.md 只比较 tree metadata 中的 blob，正文从未读取。shared 其余精确身份和基准／当前对应保存在 freeze 所绑定的 metadata 中。

三个 targeted work tree 都作了完整直接元数据比较：3.3.3 从 709 到 713 项，仅新增 LQP/PCR 主稿及对应审稿四项；3.3.7 从 87 到 89 项，仅新增 DS 主稿／审稿；3.3.8 从 81 到 84 项，仅新增 IE30、LM31、MB32 主稿。上述 work tree 无删除、无旧项修改。3.3.4 的 work tree 与 README 身份不变，但 ENTRY/input/output 变化；本轮没有扩读其新归档，不据此断言整个 unit 没有其他新证明。

## 3. LQP：完整原池预测的实际 Lq 接口

实际新全文读 [LQP 主稿][LQP] 全部 362 LF、LQP1–34 及未编号文字；连续显示范围为 1–130、131–250、251–362。[报告][LQP-report] 220 LF 与 [索引][LQP-index] 35 LF 先全文导航，随后全文读完整独审 136 LF、逐式／全文覆盖 185 LF、reviewer source scope 61 LF 和作者回应 71 LF。[LQP-review] [LQP-coverage] [LQP-scope] [LQP-acceptance]

### 3.1 法、源、观察者与归一化

有限连通无自环图使用共同有限 \(J>0\)、自由零场铁磁律、非零非负源。两个独立完整有序标记先验均是
\[
 \pi(a,b)=\frac{w_aw_bG(a,b)}V,\qquad
 V=\langle M_w^2\rangle,\qquad
 \delta=\frac{3V^2-\langle M_w^4\rangle}{2V^2}.
\]
原有源加 vacuum 整数 currents、完整普通终止记录 \(\beta\)、全部零查询端点池 \(E\)、真正第二剩余源、proper prospective exclusion 全部保留。着色前完整域 \(\mathscr D\) 包含未读整数与普通未来。原 CFK/SSG 全图颜色、augmentation、第一自旋符号核随后追加。实际 \(j\ge0\) 只对 \(\mathscr D\) 可测，可无界；不能依赖后来颜色、自旋或噪声。

记 \(q>1\) 固定有限、\(v=q/(q-1)\)、\(A_q=\|j\|_{L^q(P)}\)、\(m=E_Pj\)、\(X=W_E/\lambda\)、\(K_r=\|X\|_{L^r(P)}\)。全部范数在同一个未选择原 \(P\) 下。目标和观察域准确为
\[
 U=M_1M_2/V,\quad
 Y_z^i=\sqrt{\alpha w_z/\lambda}\,\sigma_z^i+Z_z^i,\quad
 \mathscr O=\sigma(\beta,Y_E^1,Y_E^2).
\]
令 \(F=j\overline P\)，同噪声扩展保留，则未归一化完整最优能量是
\[
 \mathcal E_j(\alpha)
 =\int\left(E_{F/m}[U\mid\mathscr O]\right)^2dF\quad(m>0).
\]
零质量时仅定义 \(\mathcal E_j=0\)；归一化 \(e_j=\mathcal E_j/m\) 仍须 \(m>0\)。它确实上控所有合法 \(\mathscr O\)-统计量的预测，不只是一个 Rayleigh 试探量。[LQP §§1–2][LQP]

### 3.2 已付上界及费用方向

设 \(\rho=\sum_CW_C^2/V\) 为完整 augmented 组件的归一化平方质量和，\(\upsilon=\operatorname{Var}_{\mathcal B}\rho\)，\(s=\upsilon+\delta\)。源偏置密度 \(\rho\) 只属于所指输出边缘，不能替代完整整数 \(P\) 上的 \(j\)。在 \(\mathscr D\) 上固定 \(j\) 后，后续物理核不变；两种上信息扩张分别在一次 Minkowski 之后使用，没有合并成更强实际观察者。

LQP12、19 精确定义的 \(\Psi_u,D_u,T_q\) 下，
\[
 \mathcal E_j(\alpha)\le\inf_{L>0}
 \left\{\alpha^2L^2A_qD_{2v}\Psi_{2v}(s)^2+
 T_q\!\left(A_q,A_q\min\{1,(K_2/L)^2\}^{1/v}\right)\right\}.
\]
其中
\[
 T_q(A,\epsilon)=16v^2\epsilon
 \left[\log^2(2^{1/v}A/\epsilon)
       +2\log(2^{1/v}A/\epsilon)+2\right],
\]
零参数按原约定。门 \(1_{\{X\le L\}}\) 真正可观察，因而能准确分解同一个预测器的能量。实际尾质量用原 \(P\) 的 Hölder／Markov 支付；尾项没有 \(\alpha^2\) 因子。[LQP15–22][LQP]

临界完整 \(w_R=e^{-|z|^2/(2R^2)}\)、\(\lambda_R=\sum w_RG\) 上，旧原池矩合同给全部实 \(R\ge1\) 的 \(K_2\le\sqrt2/\tanh^2\beta_c\)。所以固定 \(q\)、有界 \(\alpha,K_2,A_q\)、同族 \(s_R\to0\) 时，整个未归一化能量趋零；归一化仍保留 \(A_q/m\)。上述假设没有证明 \(s_R\to0\)，也不制造正预测量。

真正未加门且保留 \(\alpha^2\) 的版本另要求
\[
 r>2v,\qquad p=(1/v-2/r)^{-1}>1,\qquad
 \mathcal E_j\le\alpha^2A_qK_r^2D_{2p}\Psi_{2p}(s)^2.
\]
较弱版本要求 \(1<q\le2,\ r>v\)，只有另一完整未归一化上界，不能填入这个公式。实际附着构造给
\[
 \|j_F\|_{2\ell/(\ell+1)}
 \le\|\xi_R\|_\ell^{1/2}\sqrt{\kappa_f},
 \qquad
 \|j_F\|_2\le\sqrt{\Lambda_R\kappa_f};
\]
有限 cap 本身不支付实际 \(\kappa_f\)。在 \(E_{13/10}\)，\(q=6/5,r=8\) 只适用较弱域，\(q=2,r=8\) 可用保留 cap 的 \(\alpha^2\) 版；另一个 \(E_{7/5},q=6/5,r=14\) 才给不显写 cap 的相应版，实际构造／成本仍在。不得假定两 record families 与另一个 collapse family 相交。[LQP §§5–6][LQP]

### 3.3 对本 unit 的采用边界

这可直接作为以后某个真实着色前选择密度的完整预测上接口，前提是同一个 \(P,j,\mathscr O\)、实际范数／质量／尺度条件都已满足。它不等同于本 unit 原 \(\Pi\)、共同实际 \(P^{-3}\) 下的 Gram 生成量 \(L(t)\)，也未给 \(S_{\rm off}\) 原态费用或全 moving tensor 的统一界。即使取合法特例 \(j=1\)，原 \(\mathscr O\) 仍是完整原池而非全格点观察，且所得仍依赖 \(s\) 的上界，不是正四点幅度下界。

限序先固定物理 marks 和有限源支撑，使用既有完整 current／augmentation 构造过自由盒，再恢复完整可和源及两个原 priors；在固定实 \(R\) 的原 law 上定义 \(j,E,\beta\)、有限 cap 和可选门，然后以固定指数变化全实 \(R\) 或精确 \(E_\eta\)。没有从 cylinder 收敛推全非局部记录，没有交换 infinite cap 或变化 \(q\)。本次没有新全文读取其全部 CFK、P62/P64、PPD、ACW 祖先；这些仅按主稿／完整审票写出的直接合同进入此摄取，不复制审者的十九旧源全文账。

LQP 唯一新证明作者为 peer 的 /root/source_response_route；完整审者 /root/selected_spin_route 披露了旧 SSG/PPD 作者、WPV 合作者关系，但不是 LQP 形成者。作者 71 LF 回应实际接受整篇票、185 LF 覆盖与全部请求。其 parent root 的接收没有另加一票。本 unit 读者同样不加票。

## 4. LM：真正 joint leaf source contribution 仍为小量

[LM][LM] 保留原 \(w\ge0\)、\(F=G*w\)、\(F_*=\sup F\)、\(V=w^{\mathsf T}Gw\)。对有限删边 \(K\)，恢复边时固定同一个只允许使用 \(E\setminus K\) 的源连接目标 \(S^K\)，比较原 full FK 与真正 fresh deleted FK；已恢复到概率法的 \(K\) 边仍不能用于目标路径。当前块 \(B\) 的真实分母为
\[
 Z_{J,B}=\sum_{C\subset B}t^{|C|}\Psi_J(\partial C),\qquad t=\tanh\beta,
\]
包括空边界环权重；实际增量是其归一化 parity covariance 和。

在真实关闭事件使 \(a\) 成为 retained 叶点后，保留整个
\[
 \Lambda=2q_{J,a,z}w_a
 \{tE_L(MJ_A)-t^2(E_LM)(E_LJ_A)\}\ge0.
\]
这里 \(q_{J,a,z}\) 是实际事件概率，\(M\) 只沿 retained 图，\(J_A\) 在当前完整 exterior 图检验转移 parity。LM 的严格源插入身份是
\[
 \sum_{C\subset B}t^{|C|}
 \Psi_L(\partial C\triangle\{a,x\})
 =Z_{L,B}G_{L+B}(a,x),\qquad x\ne a.
\]
在孤立 \(a\) 的 cavity 中，不含 \(a\) 的 \(\partial C\) 项准确为零，允许全和补齐；\(x=z\) 单独保留，\(x=a\) 自始排除，最终给准确的 \(F(a)-w_a\)。真实 partition ratio 不超过一，方向是当前子图单调比较。[LM8–19][LM]

任意有序分块、形状／大小／共享顶点及逐历史最优选择均纳入 \(\mathfrak U_K\)。按块端点计入 \(K\) 边完整支付重数，原
\[
 \nu(x,y,h)=\frac{w_xw_yG(x,y)}V\,\pi_{x\to y}(h)
\]
保留 deterministic-neighbor-order parity trail、所有零查询、对角空历史。旧原 hit 与 active endpoint 的十二个移位源费用给
\[
 0\le\mathfrak L_K\le\mathfrak U_K\le R_K\le V,\qquad
 E_\nu\mathfrak U_{K_H}\le24tF_*^2.
\]
原 \(g_N=e^{-|x|^2/N^2}\)、\(w_N=g_N/A_N\)、\(A_N^2=G(g_N,g_N)\)、\(V_N=1\) 上，每个实 \(N\ge4\) 都有 \(E_{\nu_N}\mathfrak U\le24t/(c_{\rm eff}N)\)。无需历史长度矩或新纯幂假设。[LM20–26][LM]

未付项准确是
\[
 q_{J,a,z}t\,\operatorname{Cov}_L(S_{\rm ext}^K,J_A),
\]
以及其他关闭 pattern 和 pattern 间协方差。它没有源权 \(w_a\)，不能用上述插入和预算直接支付。这里封闭的是一整族具体叶点源证书的上界；不能由 \(\mathfrak U\le R\) 倒推完整 \(R\) 消失，更不推出 Gaussian 性。

实际新读为主稿全部 473 LF（1–240、241–473）、完整审稿 172 LF、formation 全部 219 LF，其中 176–219 是实际作者接收。审稿目标为本轮同一 blob；从当前 formation 前 175 LF 抽出的 bytes/SHA/blob 也实际匹配审稿交审身份。[LM-review] [LM-formation] 唯一作者 peer /root/linear_response；完整审者 peer /root/Lacia 披露旧 PB 合作者及 BH/AP/LP 审者关系而未参与 LM 新形成。作者实际全读该 172 LF 后接受，记录 clock 13:50:47 UTC。本文读其证明／票／接收，不增加独立票；BH/PB/SP/HS/HC 原读账仍属于各原读者。

## 5. MB：可直接沿用的增长 buffer 精确范围

新全文 [MB][MB] 使用同一个原 \(\nu\)，包括对角 pair；但对角历史 \(K_h=V_h=\varnothing\)。非空 \(V_h\) 是实际 odd trail 的完整访问顶点集，root 与终点在内，允许顶点重访；\(V(K_h)\subset V_h+B_1\)，零查询的另一端不必已访问。令
\[
 a_w(z)=w_zF(z),\quad a_*=\sup_z a_w(z),\quad
 D_{h,r}=V_h+B_r,\quad B_r=\{z:|z|_1\le r\}.
\]
原 root 边际 \(\nu(\xi=z)=a_w(z)/V\) 和旧 hit 给
\[
 \nu(x\in D_{H,r})
 \le\min\left\{1,
 \frac{\sum_{z\in x+B_{r-1}}a_w(z)
       +\sum_{z\in x+S_r}F(z)^2}{V}\right\}
 \le\theta_r
 :=\min\{1,(b_{r-1}a_*+s_rF_*^2)/V\},
\]
其中 \(b_r=(4r^3+6r^2+8r+3)/3\)，\(s_r=4r^2+2\) 对整数 \(r\ge1\)；\(b_{-1}=0,s_0=1\)。root 在球内付体积项，否则真实连通 trail 命中球必过球面；因此其余访问费用是表面项。没有 root／访问独立性或随机 buffer 体积矩。[MB2–8][MB]

对固定 \(K\)，真正两个核为
\[
 \ell_K(x,y)=G_E(x,y)-G_{E\setminus K}(x,y),\quad
 \rho_K(x,y)=E_{\varphi_E}1_{\{x\leftrightarrow y\ {\rm using}\ E\setminus K\}}
            -G_{E\setminus K}(x,y).
\]
它们逐项满足 \(0\le\rho_K\le\ell_K\le G_E\)，对角严格零；这不是矩阵半正定比较。只按测试源端点是否在同一个实际 \(D_{H,r}\) 内，将原平均精确分成 near/far，不以删源重新抽历史。于是
\[
 0\le\overline\rho_r^{\rm near}(x,y)
 \le\overline\ell_r^{\rm near}(x,y)
 \le\min(1,2\theta_r)G_E(x,y).
\]
所有抽样前固定实可和测试源 \(u,v\) 有绝对值费用
\[
 |\overline T(u,v)-\overline T_r^{\rm far}(u,v)|
 \le\min(1,2\theta_r)G_E(|u|,|v|),\quad T=\ell,\rho.
\]
只有非负源才能继续用 near 非负性；变化测试源需要显示的包络乘积消失。[MB9–15][MB]

上述同一原方差一全 Gaussian 上，
\[
 a_{*,N}\le(c_GN^3)^{-1},\qquad F_{*,N}^2\le(c_{\rm eff}N)^{-1},
 \qquad c_G=e^{-3/2}(3/4)^3.
\]
所以整个真实 near loss 与 response 均至多
\[
 \min\!\left\{1,\,
 2\left[\frac{b_{r-1}}{c_GN^3}
             +\frac{4r^2+2}{c_{\rm eff}N}\right]\right\}.
\]
确定整数 \(r_N=o(\sqrt N)\) 可增长而误差趋零；每个实 \(N\ge4\) 先成立。LM 的整个 \(\mathfrak U_K\) 被测试端点至少一个在 \(V(K)\) 的同一个真实 response 支付，因此包含于半径一及更大 near 部分。MB 上界本身不需要 LM 的 \(24tF_*^2\) 上界；所用 LM 只是该包含证明。[MB16–20][MB]

这给下一次原历史响应研究一个已经审定、无需重做的定位：采用精确 \(\overline\rho_{r_N}^{\rm far}(w_N,w_N)\)，其与原完整响应的误差已支付。若之后能证明其中的正宏观下界，则也是完整响应下界；目前 MB 没有那个下界。far 的端点簇仍可经过 buffer 内部，不能推出 exterior law 相同、条件独立、FKG 扩张或 Gaussian 性。

实际新读主稿全部 408 LF（1–220、221–408）、完整审稿 194 LF、formation 全部 225 LF，其中 185–225 为实际接受。当前 formation 前 184 LF 的 bytes/SHA/blob 实际匹配审稿交审版本。作者 peer /root/linear_response 全文接收审稿，记录 clock 14:04:04 UTC；审者 peer /root/Lacia 披露 PB 共同作者及 BH/LM 审者关系，不是 MB 新形成者。[MB-review] [MB-formation] 本次没有借此重读或重审全部祖先。

## 6. 与原 native／Gram 合同的严格区别

本 unit 原 native 对象先在每条原 \(\beta_c\) 边上抽有序 pair-source current，保留含原 mark 的完整 odd-edge component \(S\)；原
\[
 D_R(S)=\frac{R^3}{\lambda_R|S|^2}
 \sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y)
\]
保留 ordered pairs、on-site 和随机 \(|S|^{-2}\)。本次仅重读冻结 NSM 主稿 1–105 作对象对照；不改其形成史、不将任何本轮 source 倒填入 NSM。

LM/MB 的全 Gaussian 标记先验可在 \(N=\sqrt2R\) 后与上述 Gaussian 模板对齐：整体乘 \(1/A_N\) 在 ordered prior 中消去。这只是源／先验的代数核对，不能将 \(V_h\) 或删边 response 换为完整 \(S\)。MB 的 coverage 和 near-kernel 上界没有随机 \(|S|^{-2}\)，其核对角又严格为零，不能支付 native on-site 项 \(R^3/(\lambda_R|S|)\)。即使将 trail 与原 current 放在共同空间，文中的上界也没有给所需完整组件点对和／逆质量的联合控制。

同样，LQP 的 \(\rho\mathcal B\) 只是物理输出边缘上的源偏置身份；完整原 \(\Pi\) 的 Gram 费用不能经名称相近的 \(\rho\)、\(j\) 或“完整”二字替换。本文没有打开仍在形成的 cycle 稿，也没有把 TCP 的已冻结范围或旧 \(L(t)\) 证明计成新 peer 全文。

本轮结论限于这三个新完整主稿：未读 DS／IE／PCR 的全文不能被用来声称它们也不可能提供某种新估计；九个 unit tree 不变也不代表本人已全文读过那些 unit。

## 7. 实际读取总账与未采用导航

| 对象 | 本轮实际范围 | 固定 blob |
|---|---|---|
| 3.3.3 README | 请求并读返回的 1–60 前缀；缓存 59 LF；不是全文件 | b2c1bf859372ea5945e4326f03483e0262330b4b（完整远端文件身份） |
| 3.3.7 README | 同上；DS 仅作索引导航，不采用正文定理 | fa44b0387e31700abfd38045754ffaec3ad59d6c |
| 3.3.8 README | 同上；IE30、旧 LP/AP 等仅索引上下文 | fabce4f0b256c2ea26b23610dac523439c302c02 |
| LQP report / index | 全文 220 / 35 LF | 4ea024630777f7b2fe48719f2c649fcfa83eb64d / a6aeeda48b46a61c7dec6631a1e8946f42a0988e |
| LQP main / review | 全文 362 / 136 LF | 07f8ad344029f8f60e2b6ef2ea1a9c7e3e8a3055 / e96e0c1e74d3d579585c9d916c26f50a45021ae0 |
| LQP coverage / reviewer scope | 全文 185 / 61 LF | 7dc6ea57f3d0f34223baa6d38ac3f55868a9f7af / d4a0baeafee5b76f385821d64ebebc6e52cc08de |
| LQP actual author response | 全文 71 LF | 5e29e98b3610423931b0157eb97d290fde09f7a6 |
| LM report | 全文 294 LF | cb8e3ae6147b8573fb14116e23a9282006534e6e |
| LM main / complete review | 全文 473 / 172 LF | 5052565803d1feadba3a68b343dd831978f4c6a5 / 605ef1b48c25e322663cbc4c47ef189f763a4984 |
| LM formation + actual reception | 全文 219 LF；接收 append 176–219 | a6c4ad1764e504bd1ca312e489ccaefa9fdfdf4a |
| MB report | 全文 243 LF | 95d71028c733b7f878183f0303904841f1fc4d20 |
| MB main / complete review | 全文 408 / 194 LF | 6ebf543af7c58663a87b643431afdc22c71e4cc8 / 8c72a1bf9de7e19bb4fdd47cc5cd428957c81b54 |
| MB formation + actual reception | 全文 225 LF；接收 append 185–225 | ab17ec6a05f1116cfbfe78b9663001639e4d8967 |

全部 18 件抓取返回已保存为本地精确缓存，15 件完整文件逐字重算 Git blob 匹配远端 canonical blob；三个 README 只保存返回前缀，与实际返回逐字相同，它们的本地 excerpt blob 与完整远端 blob 分开记录。除了 compare 的初次大显示，以上所列数学正文、审查和接收显示均完整，无缺段。未新读三个 package 的全量 source/freeze 容器、全部老证明、其余 peer 报告或 forum 正文；报告引用不扩张这些读深。

3.3.3 PCR 只有 README 描述和 work 元数据；3.3.7 DS 只有 README 的固定块规格／连续性描述和 work 元数据；3.3.8 IE30 只有 README 描述和 work 元数据。这些不计为正文采用，尤其不把 DS 索引里的 membership FKG 变成一般原 current root-component FKG。

## 8. 交接、保护与原题状态

本次只新建 scratch intake、freeze、精确缓存和元数据。没有改 NSM 两冻结件、NMT 四链、旧 NE、batch26 intake 两件或任何 repo／peer／shared 文件；这些九件旧 scratch 保护对象的身份在文档核验中全部匹配。没有发送外部消息、forum 回复或 remote 写入。所有 Python 都经 uv run，仅做 UTF-8/字节/哈希/范围/身份核验；数学程序、模拟、CAS、图枚举和新证明均为 0。

本次摄取在 NSM 冻结后发生。它不改变 NSM 的作者／独审者关系、来源 cut 或已冻结数学范围。见到尚未交手的 NSM review 文件名时，只向指定审者请求最终身份，未提前打开其形成中正文；正式审票到达后的实际作者接收是另一项独立任务，不由本 intake 代替。

原问题依然要求固定纯幂与固定振幅、全部正实 mesh 的唯一非 Gaussian \(\mathcal S'\) 全场、全部实 Schwartz 混合矩、OS／聚类、分离核光滑性与完整允许的 Möbius／SCT 协变。full Gaussian 是当前路线固定探针，既不是对原题所有 Schwartz 的缩减，也不把实际方差归一化冒认为已证固定纯幂。以上三篇的完整场论价值是更准确的原律上接口与局部贡献定位；原规范化第四振幅的严格正下界仍未支付。

## 不可变来源链接

[LQP]: https://github.com/TheorySwampland/ising-model/blob/ec5fbe1dff6a21604f1692ddc777d31847ff8c7b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/original-lq-selection-and-whole-pool-prediction.md
[LQP-report]: https://github.com/TheorySwampland/ising-model/blob/ec5fbe1dff6a21604f1692ddc777d31847ff8c7b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-original-lq-selection-and-whole-pool-prediction-2026-10-12.md
[LQP-index]: https://github.com/TheorySwampland/ising-model/blob/ec5fbe1dff6a21604f1692ddc777d31847ff8c7b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/original-lq-selection-and-whole-pool-prediction/index.md
[LQP-review]: https://github.com/TheorySwampland/ising-model/blob/ec5fbe1dff6a21604f1692ddc777d31847ff8c7b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-original-lq-selection-and-whole-pool-prediction.md
[LQP-coverage]: https://github.com/TheorySwampland/ising-model/blob/ec5fbe1dff6a21604f1692ddc777d31847ff8c7b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/original-lq-selection-and-whole-pool-prediction/review/formula-and-request-coverage.md
[LQP-scope]: https://github.com/TheorySwampland/ising-model/blob/ec5fbe1dff6a21604f1692ddc777d31847ff8c7b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/original-lq-selection-and-whole-pool-prediction/review/reviewer-source-scope.md
[LQP-acceptance]: https://github.com/TheorySwampland/ising-model/blob/ec5fbe1dff6a21604f1692ddc777d31847ff8c7b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/original-lq-selection-and-whole-pool-prediction/acceptance/author-response.md
[LM]: https://github.com/TheorySwampland/ising-model/blob/ec5fbe1dff6a21604f1692ddc777d31847ff8c7b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/source-insertion-leaf-contribution-batch-31.md
[LM-report]: https://github.com/TheorySwampland/ising-model/blob/ec5fbe1dff6a21604f1692ddc777d31847ff8c7b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/output/batch-31.md
[LM-review]: https://github.com/TheorySwampland/ising-model/blob/ec5fbe1dff6a21604f1692ddc777d31847ff8c7b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-source-insertion-leaf-contribution-batch-31.md
[LM-formation]: https://github.com/TheorySwampland/ising-model/blob/ec5fbe1dff6a21604f1692ddc777d31847ff8c7b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/formation-source-insertion-leaf-contribution-batch-31.md
[MB]: https://github.com/TheorySwampland/ising-model/blob/ec5fbe1dff6a21604f1692ddc777d31847ff8c7b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/mesoscopic-history-buffer-batch-32.md
[MB-report]: https://github.com/TheorySwampland/ising-model/blob/ec5fbe1dff6a21604f1692ddc777d31847ff8c7b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/output/batch-32.md
[MB-review]: https://github.com/TheorySwampland/ising-model/blob/ec5fbe1dff6a21604f1692ddc777d31847ff8c7b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-mesoscopic-history-buffer-batch-32.md
[MB-formation]: https://github.com/TheorySwampland/ising-model/blob/ec5fbe1dff6a21604f1692ddc777d31847ff8c7b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/formation-mesoscopic-history-buffer-batch-32.md
