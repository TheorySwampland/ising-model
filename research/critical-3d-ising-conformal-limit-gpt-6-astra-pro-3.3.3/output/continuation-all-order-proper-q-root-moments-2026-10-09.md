# 第130批：同一固定尺度族上的任意固定阶 proper-Q 根矩

研究单元：**Ising 3.3.3**。原始“三维临界 Ising 模型的非高斯共形标度极限”目标仍为 **OPEN**。本批承接远端 main 上已验证的第129批；只新增本 unit 的成果与记录，并对三个现有索引作可逆纯插入。

## 本批采纳什么

采纳 [CMT 完整证明](../work/all-order-proper-q-root-moments-from-separated-cycles.md)及[完整非作者审查](../work/review-all-order-proper-q-root-moments-from-separated-cycles.md)。root 是本稿唯一新证明作者；/root/read_published_clock_frontiers 是一名完整非作者审查者。结论是原稿不改动的 PASS，必要修改 0、未解决项 0。审查者并非完全盲审：继承背景中曾有 root 关于颜色累积量与更强尺度选择器的探索想法；其中不含本稿形成中的分离偶环收缩及逐项对角吸收步骤，也没有审查者对本稿的形成贡献。作者、来源作者与旧审查均不另计新审查票。

作者双件的实际完整取回、身份比对和全文读回于 14:10:12 UTC 完成；审查者双件全文读回于 14:27:34 UTC 完成。root 实际取回并读完 134 LF 审查正文与 502 LF 角色来源账，共 636 LF / 57,736 bytes，于 14:33:19 UTC 接受该审查。全部原始四件保持完整，[来源与采纳账](../input/all-order-proper-q-root-moments/source-identities.json)记录其身份及实际事件。

## 数学增量及其固定假设

沿用临界、自由、零场、三维最近邻模型；源始终是完整高斯源 \(w_R(z)=e^{-|z|_2^2/(2R^2)}\)，\(\lambda_R=\sum_z w_R(z)G(0,z)\)。概率始终是四个有序物理标记的原 proper-Q：标记权重 \(w_aw_bw_xw_y g(a\triangle b\triangle x\triangle y)/(cV^2)\)，条件电流为 \((abxy,\varnothing)\)。重复物理标记、正偶数电流、根单点和共享根簇均保留。

固定一个有限常数 \(A\)，只在 CMT3 的同一族 \(\mathcal H_A\) 上取一致上界；其中近处两点函数满足 \(G(d)\le A\lambda_R R^{-3/2}(1+|d|_\infty)^{-3/2}\)，远处满足 \(G(d)\le A\lambda_R R^{-3}\)。没有用随 \(R\) 增长的常数替换这个假设。

令 \(Z_a=M_a/\lambda_R\)、\(Z_w=(M_a+M_b)/\lambda_R\)。每个固定奇整数 \(n\ge3\) 都有
\[
 E_Q[Z_a^2;Z_a>L]+E_Q[Z_w^2;Z_w>L]
 \le C_{A,n}\frac{\log(eL)^{(n-1)/2}}{L^{n-2}},\qquad L\ge1.
\]
先固定一个奇数 \(n>p\)，再积分该尾界，即得到每个固定实数 \(p\ge1\) 的
\[
 \sup_{R\in\mathcal H_A}E_Q Z_w^p<\infty .
\]
常数依赖阶数；没有所有阶共用的常数，也没有本质有界性结论。

证明沿用原簇的双访问估计和颜色切换，保留两个普通 Wick 配对中的两条开放路径及所有交替偶环。对分离掩膜矩阵 \(T\)，逐项非负性给出 \(\|T\|_{\rm op}\le\lambda_R\)；它不必半正定，偶次实特征值仍给出 \(\operatorname{Tr}T^{2m}\le\lambda_R^{2m-2}\operatorname{Tr}T^2\)。近邻中恰好重复的观测点另列为 \(D_a=\sum_{u\in K_a}w_u^2\le M_a\)，在尾事件上先吸收到左边。这样不留下依赖 \(R\) 的对角误差，\(\epsilon R<1\) 的小尺度情形也包含在同一证明内。

## 与既有成果的关系

[3.3.4 CRB](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/colored-root-bubble-third-moment-batch42.md)已给出三次颜色展开中的开放路径与气泡项；[3.3.4 RUI](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/subcubic-proper-root-moments-batch42.md)已在同一固定 \(\mathcal H_A\) 上支付二次一致可积性及所有 \(2<p<3\) 的固定阶矩。本批保留其概率、假设和来源归属，新增任意奇数个观测点的偶环估计与对角吸收，从而跨越旧的次三次范围。

本 unit 的 RM 提供原 proper-Q 双访问估计及全实尺度二阶矩；QOM 提供实际四标记颜色恒等式、任意有限偶数阶普通 Wick 比较及可求和源极限；CQT 提供完整标记整数记录与原终端新抽样自旋核。NI 的已冻结 QBT 使算子尺度成为本稿形成背景；本稿自己证明分离矩阵所需的 Schur 与偶次谱估计，不把当时待审的 QBT 当成未验证前提。第129批现已单独采纳 QBT-v2，这个后续事实不改写形成历史。

root 亲自读过所列十二份来源的完整正文，共 2,402 LF / 236,563 bytes；这包含保留的完整阅读和明确记录的新读回。审查者的实际范围为十份完整正文 1,719 LF，以及 SB/IM 的选定 260 LF；不把 root 的更宽阅读转移给审查者，也不把来源摄取计为来源的新独立审查。

## 已支付的实际同律接口

CQT 原停止规则下的高斯加权查询时钟满足 \(\mathcal A_T\le6(M_a+M_b)\)，所以同一 \(\mathcal H_A\) 上该时钟除以 \(\lambda_R\) 后具有所有固定阶矩。这仍是 proper-Q 原记录上的加权时钟。

对该原记录的任意真实条件扩展、任意 \(0\le U\le1\)、固定 \(s>0\) 和 \(0<\alpha<1\)，
\[
 E_Q[Z_w^sU]\le C_{A,s,\alpha}(E_QU)^{1-\alpha}.
\]
CQT 的实际有限查边删除或完整四根删除满足 \(0\le\ell_J\le1\)、\(E_Q\ell_J\le6\delta_R\)，因此
\[
 E_Q[Z_w^s\ell_J]\le C_{A,s,\alpha}\delta_R^{1-\alpha}.
\]
对 \(s=2\)，原记录之后按 CQT 新抽样的源适配自旋耦合，其条件方差费用恰为 \(V\ell_J\)，故同一加权平方误差也由上式支付。确定性的有符号支配探针可用同一个逐删除耦合；结论不含探针上确界，也不识别电流条件下的原物理自旋。

## 尚未支付什么及下一批方向

\(\mathcal H_A\) 不是本批证明覆盖的全体实尺度，也不保证与独立提出的亏损塌缩序列相交。根矩和有界终端变量不自动支付原 P 完成历史、逆剩余源因子或 \(\lambda_R\) 级查询窗口。正的原生捕获、Binder 正下界，以及原目标要求的固定幂全实网格唯一场、非高斯性、完整共形和 OS 结构仍未由本批解决。

下一步继续核查自然输入近似能否在原完成损失测度和原预查询时钟下传递。该稿此时仍在完整审查中，本报告不提前采纳。并行几何/完成路线的新成果仍按实际概率对象、假设与完整证明分别摄取。

## 保存与验证边界

四个冻结原件、规范正文的精确两行状态前缀、规范审查的逐字复制、三处纯插入及第129批实际发布收据均可由来源账逐项追溯。本批清单将在创建前记录实际新鲜 parent；随后以非强推 expected-parent CAS 提交，并在实际提交后检查全部发布全文、唯一父提交和完整树的精确叶差异。本预提交报告不提前声称未来 CAS 或读回成功。

只执行自写的文本、散列及 Git 对象管理。没有运行数学程序、枚举、模拟、收到的 helper、shell 或文件系统命令；没有读取 AGENTS2。其他 unit 与本 unit 的所有未声明叶均须逐字保留。原始问题：**OPEN**。
