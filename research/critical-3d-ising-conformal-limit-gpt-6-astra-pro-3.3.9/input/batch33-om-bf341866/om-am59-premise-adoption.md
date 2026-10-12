# OM 的 AM59 内部前提采用附注

日期：2026-10-12 UTC。Ising 3.3.5。
写作者：/root/advance_current_occupation。
OM 实质作者：/root/advance_current_occupation 与 /root。
本附注是新的作者侧采用文件；**零新增独立数学票**。

## 1. 所采用的版本和变化范围

原 OM 三件已经作者冻结，不作任何字节修改：

- original-current-all-occupation-moments.md：31822 bytes / 732 LF；
  SHA256 91ce30f819ebbb4f062dd23ef23bea56ee4e92ab8d5ebe53a3433d867f7cd777；
  Git blob 453bb1a9849a4697717470f5b80b214584a3deb8。
- 其 source：45813 bytes / 1080 LF；
  SHA256 bf46a00938b081075f80691d3f633d02f332ce51530e544648e373d6a9d3c5bb；
  Git blob 7bf325ef28dc2779cc848f0fe4deba1915fcc6e4。
- 其 author-freeze：7666 bytes / 146 LF；
  SHA256 f8e3a0a90cd51b53dc2d64d34a45545522937b65a0bdeccf68ffb952a250fceb；
  Git blob 141a959ba3b20ef5af4da3b89edb26833e1da42f。

原稿以已发表 CJN Theorem 1 的所需各有限阶为明确外部前提。
本附注为同一 OM 证明另行采用本 unit 的 AM59 自包含有限图证明。
原稿中的历史来源表述、作者冻结时状态、已有 Z/E/RP 优先权均不倒改。
这是前提采用的明示新版本，不是把旧稿假装从未使用外部前提。

AM59 的精确载体为
work/restart-2026-10-12-0118/all-order-coupling-monotonicity.md，
23307 bytes / 341 LF，
SHA256 67ee0dfe71695629221c9cadc630db5b735a9b0b2cc8bb8dcbbdd1548c09a25e，
Git blob 46c8717eda97e0b68b39a30870c454fee9cbeb36。
来源为同目录 all-order-coupling-monotonicity-source.json，
14209 bytes / 266 LF，
SHA256 a48c3b3c3262600277971d576d1e45f46815f964c860a1b566723d7966a04183，
Git blob 1e0763bcc81f4e29c03809c81d4e392d62941efd。

这两件已由本写作者在 checkpoint 合并审阅中全文读取并重构证明；
两份完整独审及其来源、batch59 intake 亦全文读过。
其固定分支提交是 62990e040e160b802fbe00f9ccb04153aae9182e。
Root 后来报告它们已合并到 main eeae4e81405a754d0312424f293e7496583c1cb0；
本附注绑定实际读过且 Git blob 精确的分支载体，不把 root 的新 main 查询算作本作者另一次远端读取。

## 2. AM59 到 OM 的逐项数学接口

保持原有限零场自由边界 \(\pm1\) pair Ising 铁磁模型，有限非负耦合。
对带标签的 2r 个自旋 occurrence，记
\[
\mathcal U_{2r}=(-1)^{r-1}\kappa_{2r,0}.
\]
AM59 的 \(S_r,M_r\) 在每个有限阶分别给出
\[
\mathcal U_{2r}\ge0,\qquad
\partial_{J_{ab}}\mathcal U_{2r}\ge0.
\tag{OA1}
\]
每个命题对所有有限图陈述，物理位置可以重复，零耦合也包括在内。
原 source 仍为 \(X=\sum_xw_x\sigma_x\)，\(w_x\ge0\)；
按 multilinearity 展开 source 后再相加，OA1 保持成立。
加权自旋 \(\sqrt{q_i}\sigma_i\) 只引入非负系数。

AM59 对最高阶删除差没有循环使用单调性：
在只已有 \(S_j\)（j≤m）、\(M_j\)（j<m）的阶段，
对最高差只用 \(D_C(2m)\le\mathcal U_{2m}\)，其余乘项已有非负性。
两次平均与精确耦合微分先给 \(M_m\)，随后才补 \(S_{m+1}\)。
本作者的完整重构见另行冻结的 review-55-59 第 4 节。
那份合并审阅增加零数学票；此处数学输入是 AM59 主文的实际证明。

**删除比较。**
若所有 occurrence 都留在 \(\Lambda\setminus C\)，
将涉及 C 的耦合连续降至零，剩余边不动。
外部边缘律成为诱导补图律，OA1 的单调性给
\[
D_C^{(2r)}
 =\mathcal U_{2r}^{\Lambda}
  -\widetilde{\mathcal U}_{2r}^{\Lambda\setminus C}\ge0.
\tag{OA2}
\]
若任一 occurrence 被删，补图相应 observable 零延伸，累积量为零，
由 OA1 的完整模型符号得同一结论。
保留的孤立自旋不被改成零；重复引脚及 q=0 坐标都逐标签处理。
这准确替代 OM9 的外部输入。

**选定两锚的拆分。**
对 \(\mathcal U_{2r}(a,b,L)\)，有限配分函数的精确微分给
\[
\partial_{J_{ab}}\mathcal U_{2r-2}(L)
=-\mathcal U_{2r}(a,b,L)
 +\sum_{\substack{I\subset L\\|I|\ {\rm odd}}}
   \mathcal U_{|I|+1}(a,I)
   \mathcal U_{2r-1-|I|}(b,L\setminus I).
\]
以 OA1 的 \(M_{r-1}\) 支付左边的非负性，得到原 OM10/E15。
不存在的物理边可在零耦合加入；相同物理锚用
\(\sigma_a^2=1\) 的常数形式耦合，等式左边为零。
这不是调用自环的外部单调性定理。
若锚是 X，先完整展开其非负 source；每项仍恰有一个 source occurrence。
四阶 r=2 必须保留两个奇子集项，成本 \(K_2=2\)。
该结论不提供任意 U6 固定 matching。

因此原 OM8 的 Rademacher 系数递推、OM10 的选锚式与 OM9 的删除符号，
都在本有限模型内有已明确写出的内部证明接口。
CJN 原文的受限 partition 与收缩步骤不再充当这条采用链的证明输入。
Batch55 对原文辅助断言的反例仍保留，也不据此改写其最终定理的历史归属。

## 3. 本附注采用的 OM 结论

原稿第 4–7 节的连通网络、source 导数支付、组件正项抽取和正项求和逐式沿用。
它们仍只要求
\[
w\ge0,\quad F=Gw,\quad q\ge0,\quad q_iF_i\le w_i,\quad F_k>0,
\]
以及完整原 source-plus-vacuum 两 current 的根组件律。
所有整数流、非零偶流、重复端点保根与 q_k=0 根均保持。
本附注没有更换 Q，也没有引入全图无关 source-free 块上的谱假设。

于是与原 OM2 相同的有限结论为
\[
E_{Q_k}M_C^n\le
2^{1-n}d_{n-1}\frac{[(GD_q)^nF]_k}{F_k}
\le2^{1-n}d_{n-1},\qquad n\ge1,
\]
其中 \(d_m=(-1)^m(\operatorname{sech}^4)^{(2m)}(0)\)。
原 OM3 的平方根指数界和所有固定正幂的 UI 结论也按原证明保留。
第 9 节的低阶限制输入版本在历史上仍准确；本采用另以 AM59 的四阶结果支付其 k=2 接口。
已有裸 Q 三阶常数 10 优先于一般公式的 14；OC4 的 188 仍是独立冻结和独审的旧包。
上述前提采用不把旧审票转为 OM 的完整独审票。

## 4. 自然独审包与边界

待新的完整非作者独审的自然包是原 OM 三件，加本附注、其 source 和本附注的 author-freeze 三件。
审阅须核完整 OM 网络证明及本次前提替换；不能只读本附注就给 OM 全文票。
原 OM 的两名实质作者，包括 root，都不能为该包贡献独立票。
本附注不声称已经完成新的独审，也不借用 AM59 原有两票充当 OM 审票。

本轮又实际全文刷新 OM 主文 1–245、246–490、491–732 LF，
并读取 source 全部 1080 LF；第三段回显的短截断由 875–965 LF 单独回显补齐。
OM freeze 1–146 LF 与 OC4 acceptance 1–118 LF 亦实际全文刷新。
旧 OM source 中的 29 件保护对象及四个 canonical+一末尾 LF 关系已重新在内存核验一致。
其他历史阅读仍以原 source 的实际范围为准，不因身份核验而升级为新全文阅读。

原 \(\Pi\) 的联合 Gram 质量矩将由另一个新稿独立证明，不是本附注或原 OM 的前提。
线性 \(e^{\lambda M_C}\) 的一般小正参数预算、实际正时间共享密度 \(p^{-3}\) 与 Hessian/score 费用、
以及三维临界非高斯共形全标度极限均继续 OPEN。
仅写 occupation_research/om_am59_adoption 的新文件。
不修改原冻结件，不写 GitHub、论坛、仓库或其他 unit；不读 AGENTS2 正文。

