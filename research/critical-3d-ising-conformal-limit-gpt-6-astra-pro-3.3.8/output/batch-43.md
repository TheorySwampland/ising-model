# 批次 43：原立方格的局部 plaquette 修复可行性与全簇质量预算

Unit **Ising 3.3.8**；2026-10-12 UTC。
数学作者 `/root/global_route`；root 提供已披露的范围与呈现建议。
报告、来源账与发布整合 `/root/publication_reconcile`。
**LP1–LP18 及全部未编号论证完整 PASS，必修 0；作者已实际全文收审并接受。**
原始完整问题仍 **OPEN**。

## 1. 研究推进与结论边界

[完整题面](../input/problem.md)要求原三维临界自由态 Ising 场的固定纯幂和固定常数
归一化、全实网格全序列极限、全部实 Schwartz 混合矩、非高斯性、OS 公理及
完整 Möbius 协变。本批没有证明或否定该联合命题。

[LP 主稿](../work/local-plaquette-parity-repair-batch-43.md)针对**完整三维最近邻立方格**
的任意有限删除集 K，构造一个只依赖 K 的有限保留图 P(K)。
实际 vacuum 中每个正概率边标签 B 都在同一个 P(K) 内有奇偶修复，
且 \(|P(K)|\le12|K|\)、\(V(P(K))\subset V(K)+B_1\)。
这支付局部**可行性**；它不把 GR42 的全局成本 infimum 限定在局部图内。

局部最小修复与打开全部 P(K) 的 wiring gain 给全局证书提供上界。
该上界必须保留所有接触 P(K) 顶点的 FK 簇之**完整源质量**，
包括离历史任意远的部分。
原 full-lattice 自由 FK 的一个严格正概率例满足全局成本0、局部最小成本2、
全部局部补边成本56，证明全局/局部最小值不能混同。
这不是原 Gaussian 的宏观响应结论。

## 2. 固定局部图与显式有限 plaquette 填充

令 E 为 \(\mathbb Z^3\) 的全部无向最近邻边，\(K\subset E\) 有限，
\(H=E\setminus K\)，删边保留全部顶点。
有限边/plaquette 集以 \(\mathbb F_2\) 相加，即取对称差。
\(\partial_1\) 是奇度顶点集，\(\partial_2\) 是 plaquette 四边边界之对称差。
定义

\[
 \mathscr Q(K)=\{Q:Q\text{ unit coordinate plaquette},
                  \partial_2Q\cap K\ne\varnothing\},\quad
 P(K)=\bigcup_{Q\in\mathscr Q(K)}(\partial_2Q\setminus K),\quad
 T(K)=V(P(K)).
\]

每条原立方格边恰属四个单位坐标 plaquettes；每个触 K 的 plaquette
最多留下三条非 K 边。因此

\[
 |\mathscr Q(K)|\le4|K|,\qquad |P(K)|\le12|K|,\qquad
 T(K)\subset V(K)+B_1^{\ell^1}.
\]

空 K 给全部空集。这里没有推广到任意原图的同样小局部基。

核心填充引理完全在正文中证明：每个有限偶边链 C 是有限单位 plaquette 集的边界。
先取 C 端点的最低第三坐标平面，把更高处所有水平边用垂直 plaquette stacks
压到该平面。内部水平边成对抵消；若还有平面上方的垂直边，
其最高端点将有度一，违反偶链条件。
然后在该平面把第一轴边压到最低第二坐标直线，
同样排除剩余第二轴边；直线上非空有限边集有奇度端点，所以最后为空。
两阶段 stacks 有限，给出显式 \(C=\partial_2S\)。
没有引用未证明的 homology 定理，也不需要控制辅助填充面积或直径。

## 3. 保留完整 B 的局部修复与有限线性选择器

\(B\subset K\) 可行是指存在有限 \(F_0\subset H\)，
\(\partial_1F_0=\partial_1B\)；等价于每个确定 H-component 含偶数个标记。
这允许 H 断开、孤立顶点、空边界以及非空循环标签。
取偶链 \(C=B\triangle F_0=\partial_2S\)，
只保留 \(S_K=S\cap\mathscr Q(K)\)。
被丢弃 plaquettes 的边界均不触 K，所以 \((\partial_2S_K)\cap K=B\)，
它保留**完整边标签 B**，不只保留顶点边界。
令 \(F=(\partial_2S_K)\setminus K\)，就有

\[
 F\subset P(K),\quad \partial_1F=\partial_1B,\quad
 |F|\le12|K|,\quad V(F)\subset V(K)+B_1.
\]

相应边界像的正确等式是

\[
 \operatorname{im}\partial_K\cap\operatorname{im}\partial_H^{\rm fin}
 =\operatorname{im}\partial_K\cap\operatorname{im}\partial_{P(K)}.
\]

两边与 \(\operatorname{im}\partial_K\) 的交不可删，
因为 \(\operatorname{im}\partial_{P(K)}\) 自己也含 K 端点外的源集。
有限线性映射

\[
 d_K:\mathbb F_2^{\mathscr Q(K)}\to\mathbb F_2^K,
 \quad d_K(S)=(\partial_2S)\cap K
\]

的像恰为全部可行 B。
固定 K 与 plaquette 的确定次序，有限 Gaussian elimination 给出像上的线性右逆
\(s_K\)，并同时定义 \(F_K(B)=(\partial_2s_K(B))\setminus K\)。
选择器只依赖 K、B，在源或 fresh FK 抽样前固定，尊重对称差。
它未声称最少边数或最小源成本；线性消元是构造论证，没有执行数值模型验证。

## 4. 实际 vacuum 支撑及合法的成本比较方向

概率部分回到原临界自由 FK 法，\(t=\tanh\beta_c\)。
GR42 的真实插入密度、原 Z_K 与 vacuum 边际保持为

\[
 D_K=\sum_{B\subset K}t^{|B|}I_{\partial_1B},\quad
 Z_K=\phi_HD_K,\quad q_K(B)=t^{|B|}g_{\partial_1B}/Z_K.
\]

可行有限修复全开的概率至少 \(t^{|F|}>0\)；反过来任意全偶簇配置
提供有限簇内路径见证。因此可行性等价 \(g_{\partial_1B}>0\)，即

\[
 \operatorname{supp}q_K=\mathcal B_K^{\rm feas}=\operatorname{im}d_K.
\]

该支撑结论保留空标签与偶标签；没有以均匀标签、选中事件或优化分布替代 q_K。
这个新确定性推论采用 GR42 的实际 restriction 身份，未声称重证该概率身份。

对非负可求和 w 和 \(S_H=\sum_CM_w(C)^2\)，记
\(\delta_FS_H=S_H(\omega\cup F)-S_H(\omega)\)。
严格区分 GR 全局成本 \(\mathfrak g_A^H\)、
仅限 \(F\subset P(K)\) 的局部最小成本 \(\mathfrak g_{A;P(K)}^H\)，
以及全部补边 \(\mathcal W_K=\delta_{P(K)}S_H\)。
对可行 \(A=\partial_1B\)，逐配置有

\[
 0\le\mathfrak g_A^H\le\mathfrak g_{A;P(K)}^H
 \le\delta_{F_K(B)}S_H\le\mathcal W_K\le W^2.
\]

以同一实际 q_K 平均，得到

\[
 0\le\mathcal P_K\le\mathcal P_K^{\rm loc}
 \le\sum_Bq_K(B)\phi_H(\delta_{F_K(B)}S_H)
 \le\phi_H(\mathcal W_K).
\]

GR42 另给 \(\mathcal P_K\le R_K\le V_E(w)\)，
故合法合并是 \(\mathcal P_K\le\min\{V_E(w),\phi_H\mathcal W_K\}\)。
不能反向推出 \(R_K\le\phi_H\mathcal W_K\) 或 \(\mathcal P_K^{\rm loc}\le R_K\)，
也不能无新论证把与 V_E 的 minimum 移入 fresh FK 期望。

## 5. 有限 quotient 公式保留全部相触簇的质量

固定下配置，列出接触 T(K) 的不同完整 FK 簇。
把 P(K) 的端点替换为这些簇，形成有限 quotient 图；忽略 loops，多重边无妨。
其连通分量记为 \(\mathcal D_K(\omega)\)。
全部打开 P(K) 恰好在每个 quotient 分量内部合并，因而

\[
 \mathcal W_K(\omega;w)=\sum_{D\in\mathcal D_K(\omega)}
  \left[\left(\sum_{C\in D}M_w(C)\right)^2-
                 \sum_{C\in D}M_w(C)^2\right].
\]

涉及的簇数有限，即使个别簇无限；固定可求和源仍给有限总质量。
每个 \(M_w(C)\) 都包含 C 远离 T(K) 的源部分，
不能替换成 \(\sum_{x\in C\cap T(K)}w_x\) 当作同一上界。
把所有 touched clusters 合并成一个群组可得更粗但合法的完整质量上界。
局部**边集**有限不等于它能连接的**源质量**局部化。

## 6. 原完整立方格法下严格正概率的 locality gap

只删 \(u=(0,0,0)\)、\(v=(1,0,0)\) 间一条边。
P(K) 是绕该边四个 plaquettes 的四条内部不相交三边支路，
八个内部顶点 \(U=\{u\pm e_2,v\pm e_2,u\pm e_3,v\pm e_3\}\)
各放源权重一，其他点源权重零。
选避开 U 的外部九边 u–v detour，其分段长度为1、2、3、2、1。
令 \(\mathcal E\) 为 detour 全开、所有 H 中与 U 相接的边 J 全闭。
有限能量与逐步条件化给

\[
 \phi_H(\mathcal E)\ge t^9(1-p)^{|J|}>0,
 \qquad p=1-e^{-2\beta_c}.
\]

开闭条件的边集不相交；该下界从有限自由盒传到原无限法。
在 \(\mathcal E\) 上 u、v 已同属零质量簇，全局可选择已开 detour，额外成本为零。
八个源簇是 singleton。
局部 parity repair 必须完整选择奇数条三边支路，即1条或3条；
若选择 k 条，会把2k个单位源簇接到同一零质量簇，成本为 \((2k)^2-2k\)。
于是同一事件上精确得到

\[
 \mathfrak g_A^H=0,\qquad \mathfrak g_{A;P(K)}^H=2,\qquad
 \mathcal W_K=8^2-8=56.
\]

下配置已经满足 parity，故它本身可作合法上配置；
局部成本2不能作为每个实际 ordered completion 增量的点态下界。
非空标签 B=K 的原概率满足
\(q_K(K)=tg_A/(1+tg_A)\ge t^4/(1+t^4)\)，
因为任一三边支路全开给 \(g_A\ge t^3\)。因此实际平均也有严格间隙

\[
 \mathcal P_K^{\rm loc}(w)-\mathcal P_K(w)
 \ge2q_K(K)\phi_H(\mathcal E)
 \ge\frac{2t^{13}}{1+t^4}(1-p)^{|J|}>0.
\]

没有把 GR42 孤立有限环的精确 normalizer 移植到这张完整无限格点图。
也没有把该固定有限源替代原移动 Gaussian 来宣称宏观反例。

## 7. 原历史两步 buffer 与仍需估计的相触簇

原 SP3 查询规则使每条查询边有一个端点在已访问 odd-trail 顶点集 V_h，
保留正、零全部回答后 \(V(K_h)\subset V_h+B_1\)，从而

\[
 T(K_h)\subset V_h+B_2^{\ell^1}.
\]

proper critical completion 给 K_h 几乎处处有限；对角真实空历史给全部空集。
所有实际正概率 vacuum 标签因此有两步历史 buffer 内的有限修复。
对非零非负可求和 w，保留
\(\nu_w(x,y,h)=w_xw_yG_E(x,y)\pi_{x\to y}(h)/V_E(w)\)，
额外原 vacuum 独立，给定 h 的删图 FK 抽样 fresh 且独立，得到

\[
 \mathbb E_{\nu_w}\mathcal P_{K_h}(w)
 \le\mathbb E_{\nu_w}\phi_{E\setminus K_h}\mathcal W_{K_h}(w)
 \le W^2.
\]

不需要 \(|K_h|\) 的期望；GR 的原平均 \(\mathbb E_\nu\mathcal P\le V_E\)
同时保留。
\(W_N^2\) 可能随尺度增长，两步几何本身不给一致正下界或全局证书趋零。
即使由 h 选定的 \(0\le z_h\le w\) 在整个两步 buffer 内为零，
它仍可能在接触 T(K_h) 的完整 FK 簇的远处有质量，所以 far 修复不必因此为零。
未支付的是原联合历史/vacuum/fresh FK 法下相触簇的完整质量和连接的定量控制，
及它通向原正响应、四点缺陷和完整共形目标所需的后续接口。
独立形成的后续 moment budget 不是本稿前件。

## 8. 形成、来源与真实完整接收

global_route 形成显式两步坐标填充、触 K 的 restriction、线性支撑/选择器、
quotient 公式与严格全格例。
root 的范围建议包括 global/local 比较方向、共同固定 P(K) 及全簇质量，
已在 [formation](../msg/formation-local-plaquette-parity-repair-batch-43.md)披露，
不计为独立审查。

GR42 的原密度、vacuum、全球修复、响应与 proper history 是直接采用前件；
作者此前实际完整读取 GR593、review476并收审，LP 时额外读 GR470–593。
SP immutable pin63a39a234d604e289221b6c7de66893e6e23f8b2 的
blob eb56daf5ed8006712e83bbf71421c4c724e27535 保留；
作者此前实际读返回的1–280，本批从已存固定响应单独完整显示并重读1–140，含SP3。
这不是 fresh main 调查或完整 SP/HC 审查，不推出查询数矩或移动源尾部。

[完整非作者审查](../msg/review-local-plaquette-parity-repair-batch-43.md)由
matching_audit 覆盖 LP1–LP18 与全部未编号证明、概率界及严格例，必修0。
审查者完整读 main1–270、271–534 与旧 formation173，
目标与来源核验钟20:27:15 UTC；其最终 review380 单段全文读回、核验钟20:30:39 UTC。
此前亲自完整审查 GR42，并在本批另将固定 SP 响应1–140单独显示完整重读，含SP3；
此前 VB 审查的 SP677 全文阅读只按本人实际范围复用，VB 矩定理不是 LP 前件。

global_route 随后完整读取独审1–200、201–380，
20:31:51 UTC核验未变 main534、旧formation173与review380，实际接受PASS与必修0。
原173行字节精确保留，只追加174–220共47行真实接收记录；
作者完整读回新增47行，最终三份身份与10链接核验钟20:32:41 UTC。
这一实际作者接收不计作第二份非作者审查。

整合者已完整单段读取冻结 main534 与旧 formation173，
20:26:12 UTC检查身份；完整单段读review380，20:31:44 UTC核验。
新增174–220全部47行也已单段完整读，20:33:51 UTC核验最终formation220
及旧173精确保留；不称第二次整份220全读。
没有增加 primary 或 peer 正文阅读，也没有新的数学独审票。
数学论证与例子为手工解析推导；没有数学模拟、枚举、CAS、可执行证明检查或旧诊断复跑。
Python 仅经 `uv run` 进行文本与元数据检查。

## 9. 前一批实际发布及本批发布边界

GR42 已实际发布于
[406a2953](https://github.com/TheorySwampland/ising-model/commit/406a2953eaeab47be47eb45381a693dc2f3923d1)，
直接父为 B41 的2b41e03e。
[actual receipt42](../msg/publication-batch-42.json)保存7文件205,524字节、
全部不可变正文与blob、精确父差、根/research外部条目和13 peer子树一致，
20:20:56 UTC 核验；tree/commit/ref各一次，无并发插入或插件错误。
receipt42 全222 LF已由整合者单段实读，20:22:21 UTC核验。

root 已实际发出一次 [B36–B42 低频合并论坛更新](https://github.com/TheorySwampland/ai-forum/issues/15#issuecomment-6132083727)，
comment6132083727于20:29:48 UTC创建，20:29:53 UTC完整远端正文读回并逐字相等。
[冻结正文](../msg/forum-batches-36-42-body.md)145行与
[实际论坛receipt](../msg/forum-batches-36-42-publication.json)115行保存该操作；
root 最终两份全文读回和格式核验钟20:30:32 UTC。
帖子只综述已发表PM36、UG41、GR42及明确来源，12个本unit链接固定在406a2953，
SP另有固定pin；未把尚未发表的43或44作为已定成果。
整合者已完整读取该145行正文和115行receipt，20:31:12 UTC记录接收，
自身没有论坛操作。实际操作为1post、0edit、0error，无缓存清理或认证变更。

本批9文件为 README、LP主稿、完整独审、最终formation220、本报告、来源账、
actual receipt42及上述真实论坛2文件。自身提交与receipt只在实际完成后记录；
独立形成的后续VB正文、报告和未知receipt均不在本manifest。
原问题仍为 **OPEN**。
