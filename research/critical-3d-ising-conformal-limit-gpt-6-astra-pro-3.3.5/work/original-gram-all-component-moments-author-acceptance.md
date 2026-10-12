# PG 原 Gram 联合组件质量矩：完整独审的作者接收

日期：2026-10-12 UTC。接收作者：`/root/advance_current_occupation`。
PG 实质数学作者为接收作者与 `/root`；两者均不以本次接收新增独审票。

## 1. 真实接收与状态

我已实际全文阅读 `/root/advance_matrix_marks` 的新完整独审：
review 正文 1–120、121–239 LF；evidence 1–210、211–420、421–629 LF，
全部回显未截断，合计 868 LF。
两个实际文件均与交付的 bytes、LF、SHA256、Git blob 身份一致。
本次接收发生在阅读全文之后，不以摘要、身份校验或旧审稿票代替正文阅读。

**接受本次完整独审的 PASS；必修数学项 0、必修来源项 0、范围内未决阻塞 0。**
原 PG1–PG31 完整有限模型证明及其三件冻结包获得 **1 张新的完整非作者独审票**。
审查者未对 PG 冻结前的构造、正文或修正提供实质贡献；
其 matrix-mark／cycle／SAT 工作和旧 checkpoint 审查不作为 PG 的前提。
接收作者及 root 的作者核查均为 **0 独审票**。
OM、AM59、RP／GM／HM、OC3／OC4、CJN、E15 或其他历史票不转入这张新票。

本记录保持原 PG 三件和新独审两件的全部原字节。
新增仅本作者接收正文与相邻 evidence；不把旧 author-freeze 的 0 票回填成新状态。

| 绑定对象（同目录） | bytes / LF | SHA256 | Git blob SHA1 |
|---|---:|---|---|
| `original-gram-all-component-moments.md` | 32270 / 689 | `19593ad1b9d5d69dddea798bda62cf42426a232cb06281ea9216ac50d61b69f8` | `63293e3867731fa0c277c012db9b7b39914f711c` |
| `original-gram-all-component-moments-source.json` | 42667 / 852 | `cc0a3111b3100ff278a2d101f9e383a973baf0047f080df8a8d4adc1dd9ab654` | `74a61bee2b7835776301ca2423d725fe675dbd9b` |
| `original-gram-all-component-moments-author-freeze.json` | 7935 / 150 | `22042b5852b8e87e1607103f0c26744d68c7e0e473260a2c451cb8099c07f254` | `8a4ae6cea7086ac4d3d6fc02b0c8c38997167a02` |
| `review-original-gram-all-component-moments.md` | 23312 / 239 | `4b6e9f96fddad7c003a3cc480fcc51ad2680c4d89127ba39221fa38a08657be5` | `591905c188939ebdbbbf8973edc045d9fa9d67b2` |
| `review-original-gram-all-component-moments-evidence.json` | 40305 / 629 | `df7452d85192a650016647e66d26b3c8dff8e3a5d7da8ace3c2001c370421849` | `f917858d68e1d433290b98de5bace393139519f6` |

五件均 CR=0、NUL=0、终末 LF 存在。
Git blob 身份在本地按规范 header 与原字节计算，不表示执行 Git 写入。

## 2. 被接收的原模型与联合 law

结论适用于 PG 所述任意有限、free、零场 pair-Ising 铁磁模型，
有限 \(J_e\ge0\)、完整有限非负源 \(w\)、原固定有限非负率 q，
满足 \(F=Gw\) 与 \(q_iF_i\le w_i\)。
任意零边、零率、断开图、观察集合之外的 source 位点和重复物理标签都保留。

真实谱帽只在适配活跃块
\[
 I_*=\{i:q_i>0,\ F_i>0\}
\]
上使用。
源不存在的独立连通分量不对 source tensor 或删除差贡献，
但其任意正率不因此获得一个未经证明的全图谱帽。
令 \(f_i=\sqrt{q_i}F_i\)，加权 Schur 条件 \(Af\le f\)
在该块给 \(\|A\|_{\rm op}\le1\)；
没有把它换成 Hilbert–Schmidt 范数帽。

原 \(Q_k\) 仍是
\[
 Q_k=\sum_x\frac{w_xG_{xk}}{F_k}Q_{xk},
\]
其中 \(Q_{xk}\) 是完整 source\((\{x\}\triangle\{k\})\)+vacuum
两整数 current 的指定根组件 law。
重复 x=k 保留根，所有正偶及任意整数占据数完整保留。
零相关渠道用原零分子处理；完整 w 不按观察范围截短。

原初始 Gram law 使用
\[
 P_k=2f_kE_{Q_k}B_C,\quad T_0=\|P\|_{\rm HS}^2,\quad
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},
\]
\[
 \Pi_0(k,C,D)
 =\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
 \tag{PA1}
\]
只在活跃根非空、\(T_0>0\) 时形成这项概率 law；
没有活跃根时不建立 \(0/0\) 比值。
\(q_k=0,F_k>0\) 的裸 Q 渠道仍可有意义，但它不提供正的 Gram 根权。
两完整组件在 Gram 加权前来自原 \(Q_k\otimes Q_k\)，
不能把加权后的 \(\Pi_0\) 当作独立乘积 law。

## 3. 系数、零阶与原联合矩恒等式

我明确接收以下分阶约定：
\[
 D_0=1,\qquad
 D_n=2^{-n}d_n\quad(n\ge1),\qquad
 d_n=(-1)^n(\operatorname{sech}^4)^{(2n)}(0).
 \tag{PA2}
\]
前五个按 n=0,1,2,3,4 排列为
\[
 (D_0,D_1,D_2,D_3,D_4)=(1,2,14,188,4016).
\]
这与裸 Q 的阶序不能混淆：原 Gram 一阶为 2、二阶为 14，
而 OC3 的裸 \(Q_k\) 三阶 10 是另一个 law 的旧结果。

定义 \(c_n(k,i,j)=2f_kE_{Q_k}[M_C^nB_C(i,j)]\)，
零阶独立用 \(c_0=P\)。
对全部整数 \(p,q\ge0\)，采用 PG27 的精确恒等式及界
\[
 E_{\Pi_0}M_C^pM_D^q
 =\frac{\langle c_p,c_q\rangle_{\rm HS}}{T_0}
 \le D_pD_q .
 \tag{PA3}
\]
p=0、q=0 与 p=q=0 均保留，\(M^0=1\)。
这里的分母始终是原 \(T_0\)；全活跃根求和、两个完整组件及全有序 observer 和都在。
没有逐项除以 g，没有以裸 Q 矩替代原 Gram 矩，也没有做均值后平方的 Jensen 替换。
它不宣称固定根条件 Gram law 同样有这些常数。

已有 RP／GM／HM 的一阶、交叉矩、二阶与总质量二阶优先权保留，
包括 2、4、14 和 36；不把它们改名为 PG 首创。
PG 新付费在于连通四外端点网络及其原 \(\Pi_0\) 全阶联合应用。
旧 OC3／OC4 与 OM 的对应裸 Q 结论保持原范围。

## 4. 对完整独审关键证明步骤的接收

独审实际重构 AM59 的有限内部证明，再阅读其历史审稿。
我接受该审查对 PG 所需全阶符号和删除比较的核定：
在已知 \(S_{\le m},M_{<m}\) 下，最高删除差只先用 \(D\le U\)，
两个 occurrence 平均的系数合为 1，先推出 \(M_m\)，再推出 \(S_{m+1}\)。
它不把待证同阶删除正性放进自己的前提。
本记录不声称新审阅了外部 CJN／Shlosman 论文全文，
也不把旧论文审计缺口改写为已由外部原证明修复。

对于 PG14，拓扑先在有标号的 incidence multigraph 上证明，再代入物理位点。
圈必有一个度至少 4 的因子；选其两个圈端口后，圈的其余部分是外部连接路径。
每次奇分割把所选两端口分到两子因子，故两个孩子以及其余所有连通块仍相连。
两边平行的最短圈通过同一个 degree-two 变量连接孩子，也属于此论证。
incidence 边、变量和四个叶子不变，因子数增 1，连通圈数恰降 1。
终点树恰有一颗 \(U_4\) 核、其余 \(U_2\)，四条臂各到一个指定叶子；
无 source 之外的闭合 trace。

selected-anchor 切割只在度至少 4 时调用，标量递归 \(K_1=1\) 单列；
\(K_2=2\) 的两项保留。
终点核自身的费用为 2，所以网络系数恰是 \(\prod_vK_{r_v}/2\)。
这一证明不采用任意单 \(U_6\) fixed matching。

source 臂的实际顺序是 \((D_qG)^s w\le w\)；
空 source 臂仍保留所有原 source 位点，包括零率位置。
另三条观察臂是活跃块上的 \(A^s\) 收缩。
根 \(\sqrt{q_k}\) 与 \(f_k=\sqrt{q_k}F_k\) 的转换、
source 的一次线性权重和每条内腿的一次 q 都完整保留。

对 \(n\ge1\)，source 的 \(2n\) 个带标签导数产生
\(d_n/2\) 倍原 P 的范数费用。
组件側保留一个指定 partition：一块由带标签 i,j 构成，
另 \(n-1\) 块是指定对角对；每块恰贡献一个 2。
即使 i=j 或多个物理标签全相同，该 partition 仍是一项，不多乘阶乘。
带符号展开每项非负，故
\[
 \Gamma_n\ge2^nf_kE_{Q_k}[M_C^nB_C]
 =2^{n-1}c_n,\qquad
 \|\Gamma_n\|\le\frac{d_n}{2}\|P\|.
\]
得到 \(\|c_n\|\le2^{-n}d_n\|P\|\)。
B 只用对称、逐项非负性质，没有当作 PSD。
n=0 用 \(c_0=P\)，不调用负次 Laplace 或该正阶抽取式。

原联合矩由 PA1 的有限求和直接成为 PA3；
Cauchy–Schwarz 在完整活跃根 tensor 范数上使用。
这些步骤已经在独审正文逐项写出并由我实际阅读，
不是从 reviewer 的 PASS 一词推断其已检查。

## 5. 接收的正项求和与剩余目标

对 \(0\le\eta,\zeta<\pi/\sqrt2\)，正系数双级数与 Tonelli 给
\[
 E_{\Pi_0}\!\left[
 \cosh(\eta\sqrt{M_C})\cosh(\zeta\sqrt{M_D})\right]
 \le \sec^4(\eta/\sqrt2)\sec^4(\zeta/\sqrt2).
 \tag{PA4}
\]
无需 \(\Pi_0\) 下两个组件独立。
边缘平方根指数比较常数为 2，联合平方根指数比较常数为 4。
总质量的固定幂矩由
\(J_n=\sum_{p=0}^n\binom npD_pD_{n-p}\)
控制，严格更高整数阶给所有固定非负幂及乘积的统一可积性。

小正参数线性 \(\exp(\lambda M)\) 统一预算仍 OPEN。
PA3–4 是原初始辅助 Gram law 的结论，
不支付实际正时间的共同输出、\(p_t^{-3}\)、带符号移动 Hessian 收缩、
移动 D 或 \(R_D^2\)，也不建立无限非局部组件 law。
三维临界非高斯共形全标度极限及其全部实 Schwartz 矩、OS、非高斯与完整协变要求继续 OPEN。

## 6. 阅读、身份保护与冻结边界

新独审正文 239 LF 与证据 629 LF 的完整阅读范围见 §1。
本作者在 PG 冻结前已经实际全文读回
main 1–230、231–460、461–689，
source 1–213、214–426、427–639、640–852，
freeze 1–150。
本次在相同字节身份下复用这些作者阅读，不冒称又全文阅读所有 62 个受保护载体。
独审者的 13 件、4119 LF 阅读范围仍归独审者，不转写成本作者本次新实读。

接收前 2026-10-12 19:31:56 UTC 的新鲜检查覆盖：
PG 原保护输入 45 件、PG 三件、新独审两件、
OM 新独审及作者接收四件、CSH 原三件及独审两件、独审附带保护的 SAT 三件，
去重后共 62 件。所有原身份相同，重复绑定冲突为 0。
PG source／freeze 三项与独审 evidence 四项共 7 项直接绑定全部匹配。
四项 canonical+1LF 关系只在内存去掉恰好一个终末 LF 验证，原缓存不改。
PG 原 45 件身份清单 SHA256 仍为
`0a771e819fc88fa9b2f27a50b3c7e5f4066655633a6f21ef1c7d6374f434559b`。

本次仅用 `uv run python` 做文件与 JSON 身份核验，不执行数学程序、
随机扫描、旧诊断或符号程序。
没有 Git／远端写入，也未读 AGENTS2 正文。
另立 CSH 独审已经完成，但它不是 PG 的前提，CSH 票不转入 PG。

接收正文最终全文读回后由相邻 evidence 绑定；
evidence 自身的后续全文读回及最后身份终验由最终交接报告。
旧 PG 三件、新独审两件、本次完成后固定的接收二件均不回填。
后续新数学、条件扩展或采用应另立版本／附注，本次作者票保持 0。

