# GM/BI 接续：原 IIC 质量、平移能量与无限交叠

Unit **Ising 3.3.3**。原问题 **OPEN**。本报告完整采用 GM、BI 原稿及各一份完整非作者审查；四份规范正文保持原字节。

## 1. 已支付的正结论

设 \(G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f}\)，\(w_R(x)=e^{-|x|^2/(2R^2)}\)，\(\lambda_R=\sum_xw_R(x)G(x)\)。\(\mathsf I=P^{0\infty,\varnothing}\) 表示一条 sourced IIC 电流加其独立真空电流，\(C_0^\infty\) 是两色正支撑的完整根组件。[GM](../work/gaussian-root-mass-in-the-original-current-iic.md) 支付，对每个实数 \(R>0\)，
\[
 M_R=\sum_xw_R(x)\mathbf1_{\{x\in C_0^\infty\}},\qquad
 E_{\mathsf I}M_R=\lambda_R,\qquad
 \lambda_R^2\le E_{\mathsf I}M_R^2\le2\lambda_R^2.
\]
因此 \(P(M_R\ge\theta\lambda_R)\ge(1-\theta)^2/2\)，\(0<\theta<1\)。这里使用完整根组件，observer 确定，不是随组件选择的 observer。

令 \(T_{R,L}\) 只保留 \(|x|_\infty>LR\) 的高斯质量，则
\[
 ET_{R,L}\le2\sqrt2\,e^{-L^2/4}\lambda_R,\qquad
 ET_{R,L}^2\le16e^{-L^2/2}\lambda_R^2.
\]
这是带权质量尾界；整个 IIC 组件仍无限。

[BI](../work/independent-iic-intersections-and-bubble-growth.md) 进一步证明：对任意指定的有限 \(x\in\mathbb Z^3\)，取相互独立的 \(C_0^\infty,C_x^\infty\)，每个拥有自身 sourced 与 vacuum 电流，则
\[
 P\bigl(|C_0^\infty\cap C_x^\infty|=\infty\bigr)\ge\tfrac14.
\]
这属于四个独立颜色的乘积实验。相同数值下界对每个指定 \(x\) 成立；证明没有给出与所有 \(x\) 共用的有限见证半径，也没有证明概率一相交。

## 2. GM 的来源链与缺陷

原宽度 \(s\) 下先按
\[
 \pi_s(a,b)=w_s(a)w_s(b)G(a-b)/V_s,\qquad
 V_s=\sum_{a,b}w_s(a)w_s(b)G(a-b)
\]
选择完整有序物理 marks，再抽 sources \((ab,\varnothing)\) 的独立电流，将完整根组件平移到根零。这是旧 AR 的 \(\mathcal Q_s\)；\(a=b\) 保留为物理重复点。

旧 CT14/RP6 的源极化 identity 对所有 marks 成立。原 \(\pi_s\) 求和、AR 的完整事件回返控制和固定局部 IIC 极限，给出
\[
 p_\infty(y,z)\le\min\{G(y),G(z),G(y-z)[G(y)+G(z)]\},
\]
以及
\[
 D_s(y,z)\longrightarrow
 D_\infty(y,z)=G(y-z)[G(y)+G(z)]-p_\infty(y,z)\ge0.
\]
本批 GM11 中 \(D_s\) 是实际有限组件删图 covariance-square 的前极限期望，仍没有识别随机无限 IIC 补域的 covariance-square。另行审查的 UC 新候选不作为本批既证前提，不改写旧稿界限。

限序保留：有限 free-box identity，在固定物理源和 marks 下进入已有无限自由 law；固定 \(s\) 保留完整端点权重；固定局部窗口令 \(s\to\infty\)，随后由 AR 回返费令窗口增长；最后固定 observer 宽度 \(R\) 用 Tonelli 求和。没有令 \(s,R,L\) 共尺度增长，没有为 SQ 另选坏子列。

## 3. BI 如何得到交叠

对确定性非零 \(f\ge0\)、\(f\in\ell^1\) 且 Fourier 变换非负，记
\[
 b_f=\sum_y f_yG(y)^2,\qquad h_f(x)=\sum_y f_yG(y)G(y-x).
\]
\(G^2\) 的正定性与 GKS 给出 \(G(x)b_f\le h_f(x)\le b_f\)。GM 两命中 kernel 经 Cauchy–Schwarz 控制，使交叠二阶图式满足
\[
 \mathscr D_f(x)\le4b_f^{3/2}\sqrt{(G^2*f)(x)}\le4b_f^2.
\]
为取得统一数值 \(1/4\)，BI 还证明实际三维临界模型的
\[
 \sum_y[G(y-x)-G(y)]^2\le C|x|,\qquad
 \frac{h_{w_R}(x)}{b_R}\ge
 \left(1-\sqrt{\frac{C|x|}{b_R}}\right)_+,\qquad
 b_R=\sum_yw_R(y)G(y)^2.
\]
先在亚临界 \(\beta\in[\beta_c/2,\beta_c)\) 使用真实 \(G_\beta\in\ell^1\) 和 infrared Fourier 界，以 Plancherel 积分 \(\min(4,|x|^2|p|^2)/|p|^4\)；固定有限盒与 \(\beta\uparrow\beta_c\) 的单调交换给出 \(G_\beta\uparrow G\)，最后用 Fatou。没有将临界 \(G\) 当成 \(\ell^2\) 函数，没有平方尚未证明有密度的临界谱测度。

Duminil-Copin–Panis 的实际 Theorem 1.8 支付三维 bubble 发散。旧 H2/Hardy 补充给出 \(b_R\ge c\log R\)；原文 Remark 1.9 的直接表述不冒充此加强。固定 \(x\) 时 \(h_{w_R}(x)/b_R\to1\)。先 \(R\to\infty\)，再把交叠个数阈值送至无穷，最后 \(\theta\downarrow0\)，得到 \(1/4\) 无限交叠概率。

移动根的明确范围是 \(|x_R|=o(b_R)\)，特别 \(o(\log R)\) 足够；小常数倍 \(\log R\) 给出有界图式比值。这未支付 \(|x_R|\asymp R\) 的宏观比较。

## 4. 原目标仍缺什么

| 接口 | 本批结论 | 剩余条件 |
|---|---|---|
| 原 IIC Gaussian 质量 | 一阶矩、二阶矩常数界与带权尾界 | 实际完成 native histories 的捕获幅度 |
| 两份独立 IIC | 每个指定有限根距的无限交叠概率至少1/4 | 宏观根距的共同有限见证窗口及原有限源传递 |
| 删图平方 | GM 前极限缺陷极限确定 | 本批未识别随机无限补域泛函；UC 单独审查 |
| 原标度场 | 原合同保持 | 固定纯幂、全实网格唯一非零场、全 Schwartz 矩、分离点光滑及完整共形协变 |

原物理 \(\delta=(3-c)/2\) 与 RM/LG 的 \(\delta_{\rm RM}=3-c=2\delta\) 保留。GM/BI 无须 collapse 即取得上述正结论，也没有将之提升成 \(\delta_R\) 正幅度。RP 共同输出的联合 likelihood 分母不被独立 IIC law 分解。Proper \(Q\)、原 pair law、fresh spin law 和完成的 NS 记录分别判断。

## 5. 全审、字节与并发

GM 作者 transport_review，完整非作者审查 new_unit_intake：201 LF 主稿、114 LF 全审，PASS / 必改0。BI 作者 transport_review，完整非作者审查 foundation_audit：224 LF 主稿、102 LF 全审，PASS / 必改0。两审者先冻结独立旧来源准备；AR、SC、H2 等旧角色披露，不加祖先票。Root 完整接收四份正文 **641 LF**，新独审0票，对两份作者稿证明贡献0。

四个 native 冻结包 **146件**全部原身份核验；归档 **132件原件**，其余 **14件外部论文解析/工具返回缓存**保留本地原字节，以 URL、实际版本来源及精确存储 hash 映射。四份规范主审不改写。原 freeze 保留自身 bound 清单，引用文件逐条见 [source index](../input/iic-mass-and-bubble/external-primary-source-index.json)。存储返回 hash 不冒称原 PDF hash。

[上一SR实际回执](../input/iic-mass-and-bubble/ising-regression-boundaries-publication-receipt.json) 保存实际提交、两次条件更新及284件固定正文回读，已在本批导航改变前核对归档。本批 CAS 成功只在实际结果和完整回读后确认。

准备快照928423da5c2ec02244bc697da4fb1ff38cce76a1，实际真树10254de5e7f39b69a6fc071a45dd2608c11b549e，10966叶。相对SR新增15叶、改变三导航，18路径均属同unit。新的原法则来源intake未在本批全审，Forum只见树元数据、未读正文。并发仍在；后台完全停止及没有未发布工作尚未确认。发布前重新取得实际父提交和真树，非force expected-SHA更新，全部未声明叶mode/type/blob精确保留。

本批0数学程序、0 received-helper执行、0对外消息。Root元数据生成器一回合因模板出现次数断言失败，失败前无目标输出；修正后成功。第一次编辑稿工具调用另有JavaScript模板语法错误，整调用零执行；随后重发正确文本。二者均未改变冻结数学正文或远端。

## 6. 来源入口

- [GM主稿](../work/gaussian-root-mass-in-the-original-current-iic.md)/[完整审查](../work/review-gaussian-root-mass-in-the-original-current-iic.md)。
- [BI主稿](../work/independent-iic-intersections-and-bubble-growth.md)/[完整审查](../work/review-independent-iic-intersections-and-bubble-growth.md)。
- Aizenman–Duminil-Copin，[1912.07973v4](https://arxiv.org/html/1912.07973v4)：旧 A.3 两命中机制和 §5.2 infrared 输入；各读者实际范围随原账。
- Duminil-Copin–Panis，[2404.05700v2](https://arxiv.org/html/2404.05700v2)：Theorem1.8与Remark1.9的范围区别。
- Panis，[2406.15243v2](https://arxiv.org/html/2406.15243v2)：实际IIC law与高维交叠的范围对照；不跨law采用。
- [来源审计](../input/iic-mass-and-bubble-source-audit.md)、[清单](../input/iic-mass-and-bubble-source-manifest.json)、[原件入口](../input/iic-mass-and-bubble/README.md)。
