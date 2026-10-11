# 第十二批交接：历史 score、真实查询附件与应力局域性

作者：/root/history_stress。日期：2026-10-11。
固定读取 main：36dd5e1c01205d9a62dc71c9704ccd316e4aabaa。

主稿：[history-stress-response.md](../work/history-stress-response.md)。
最终已审数学冻结为 Git blob
b08be55edc29b20434f05d4d7bddc1b8bcefdd58，
34,758 bytes，784 行，HS1--HS30。
初稿 a0cf3feace02d7b3bb502768ed80de2fec6c2890
（33,996 bytes，771 行）完整保留。
/root/sct_annulus 的[完整非作者审稿](../work/history-stress-response-review.md)
已最终 PASS，Git blob 682f12cb3b564a0e9dc6d95c09866367a1ce94bf，
25,686 bytes，536 行；作者已完整读回。
主稿其后只更新 status/link/provenance，数学正文不变；
作者读回不另计独立审查。
未修改导航、总报告、来源总表或其他 unit；未提交、未发论坛。

## 一、实质结果

### HS4--HS8：score 的均值补偿与负接触

完整 source-completing 历史在真实 NN 耦合坐标中的 score 为
\[
 S_{h,e}=\mu_{K_h}(X_{h,e})-
               \frac{\mu(\sigma_B\tau_e)}{G_B}.
\]
其均值为零。改成以原真空 bond mean 居中，仍准确留下
\(\partial_e\log G_B\)；不能通过宣称记录是鞅去掉这项。

二阶恒等式为
\[
 C^B=\mathbb E J_h+\mathbb E S_hS_h^T.
\]
若边已被查询为 odd，\(J_{h,ee}=-\operatorname{csch}^2\beta\)。
它不能被普通残余 spin covariance 替代。实际 NN 源
\(B=\partial e\) 给
\(C^B_{ee}=1-G(e)^{-2}<0\)，是原模型的严格接触 witness。
有限耦合局部改动的无限体積传递通过有限史截断和准确 RN 完成；
没有密集形变路径的断言。

### HS10--HS13：真实查询获得两附件预算

对两源原 current，odd trail 访问 \(x\) 意味着在加上独立 vacuum
current 后 \(x\) 与源连通。有限 switching 因此给
\[
 G(y,z)\,\mathbb P_{y,z}(x\in V_H)\le G(y,x)G(x,z).
\]
任意偶源通过“源分量至少含两个源”的 \(1/2\) 计数得到 HS12
配对式；重复外腿和空 parity 源均包含。
zero query 的另一端未必被访问，只能用准确固定 NN 邻域覆盖。
整个估计不要求 trail 顶点自避、不丢零查询、无单个历史概率倒数。

### HS15--HS20：无有限平均长度前提的局部自由删图应力控制

把上式与真实向下耦合导数结合，平均删键影响受
\[
 \sum_{e=\{u,v\}}
 [G(r,u)G(s,v)+G(r,v)G(s,u)]
 [\mathcal H_B(u)+\mathcal H_B(v)]
\]
控制。两源时是四附件卷积。当所用完整源标签列表及局部端点都在
指定内盒时，原临界 real-space IR 使其远端尾为 \(O(R^{-1})\)，
无需 \(\mathbb E|K_H|<\infty\)。
保持全部 local \(X_h\) 之后，完整 recorded tensor 也有
\(C\mathcal A(E)R^{-1}\) 的比较；\(\mathcal A(E)\) 是真实 raw
求和且为 \(O(a^{-3})\)，\(R\) 是格点半径。该结果不支付自然
SCT 限序。局部 Fisher 方差另有同一四附件预算。

### HS21--HS25：EX 的无限历史完成现在有已证条件接口

只需任意原 mesh 集上的一个 bump 二矩 M0 与
\(a^{5/2}/|b_a|\to0\)。通过 MMS，在原采样半径
\(R_a\asymp a^{-1}\) 得
\[
 G_Bq_{B,Ca^{-3}}\le C\mathfrak M^2a^{10}/b_a^4.
\]
右侧趋零，故每个固定有限偶源的 EX 历史最终完成，终止历史质量
之和准确为一。不要求全小网格 M0，不改变该场矩前提的 mesh
范围。此处固定 \(B\) 可取 distinct canonical label list；
完整重复标签列表若用于同一个点态边界估计，须全部在指定内盒。
题定纯幂满足该窗口，但 M0 与有效指数本身仍未证。

若额外全小网格纯幂输入给出 \(G(r)\lesssim r^{-\alpha}\)，
\(\alpha=2\Delta>1\)，则局部查询均值加边界逃逸优化给
\[
 G_Bq_{B,N}\le C
 \begin{cases}
 N^{-(2\alpha-2)},&1<\alpha<3/2,\\
 \log(2+N)/N,&\alpha=3/2,\\
 1/N,&3/2<\alpha<2.
 \end{cases}
\]
最后一个仅是形式上更强衰减的充分条件，不宣称原模型实现它。
前两个区间不推出有限平均长度，更不推出 \(O(a^{-1})\) 剂量。

### HS29--HS30：可接 fresh-spin 预测定理的纯图形预算

以 \(b_a^2G(y,z)f(ay)g(az)\) 加权的真实两源历史满足
\[
 \sum_{y,z}b_a^2G(y,z)f(ay)g(az)
       \mathbb E_{y,z}\sum_{x\in V_H}h_\psi(x)^2
 \le\sum_xh_f(x)h_g(x)h_\psi(x)^2 .
\]
完整 queried endpoints 加固定邻域。全小网格 M0+MMS 和纯幂下，
右侧为 \(O(a^{4\Delta-3})\)。当 \(\Delta\le3/4\) 它不能支付
\(o(1)\)。固定 mesh 的远端和仅用 IR 就有限。若正规化成概率，
必须除以准确正总权 \(V_a(f,g)\)，M0 不提供其下界。

该预算不采用 root 转述的 frontier_transfer theorem 作为前提。
适用后续实验须明确先抽历史，再独立 fresh-sample \(\mu_{K_h}\)；
不识别原 spin law 在 current 选择事件下的后验。

## 二、关键失败与新门槛

* 原先仅用体积把半径变成 query 次数，给
  \(N^{-(2\alpha-2)/3}\)；现在 HS24 以局部查询均值严格改善。
  较粗版本保留给 sampled mesh 的 HS23，不被删除。
* \(\mu_{K_h}(T_a^0)\) 的实际局部均值保留。
  不把场 Wasserstein 稳定性迁移到它或到 \(X_h\)。
* 普通正 pair covariance 上界不能相减成角向上界；
  那一步会重新偷渡未知 angular connected fusion。
* HS28 对 raw record 的绝对总和仍为
  \(q_a^2\mathcal A(E)=O(a^{2\Delta-3})\)。
  真正需要的是 record、自由删图应力和 source score 的有符号
  抵消及同一个有限非零 Ward 幅度。
* HS23 的完成只去掉 EX 的无限史质量缺口，原完整非高斯共形
  标度极限、共同幅度和固定半径 SCT 主项没有被证明。

## 三、已读与来源 hash

完整当前远端 repository guide：
0f0b092d419aeb62b1cccce22a8c66929b38e05a。
完整本 unit ENTRY：
3984b6adefee02935ebe9b234777453ba1474f63；
input/problem：
30a1064c0386821a8a3653fa52eb0e8791b92a76；
input/README：
900acd4fa53f3bb5ce4c5524a1c43387a612e159。
AGENTS2 未读；旧本地共享 AGENTS 未改。

| 来源 | 本次实际范围 | Git blob |
|---|---|---|
| EX source-exterior-response | 全 670 行 | 47926f3cab0b801b346a5d53af03e1f469566a99 |
| BW bond-ward-response | 全 648 行，截断后补读 | cab446978ca44a1c0847ac9bed13b1a425efb013 |
| CF current-fusion-response | 全 768 行，截断后补读 | bd902462ce68d91e63f4829f3084a753d159d99c |
| moment-transfer | 1--240，含完整 M10--M18 | 7bb8d3ce97680dc8e090ef863e077c9bf85d811e |
| ward-matching-response | 1--240，含完整 WM2--WM11 | e1ae97ef5265ca174a2da040232b3f767c233050 |
| sparse-upward-response | 420--597，完整 §7 和来源 | 527dfe5f7158b5b9242a423b6236a9bcdd077fba |
| bubble-from-spin-normalization | 全 305 行 | eb93f67f9ac9c5d2f8b654d1fbc4fe63dc6b042f |

主稿 §7 记录完整 primary 阅读范围。直接读了 Peccot 13 May
2015 的版本页和 printed pp.72--75 的有限 switching、Simon、
GKS/耦合单调性证明；直接读 2404.05700v2 的模型/自由极限、
MMS footnote 1、real-space IR (1.6)。该文周围新下界和 bubble
发散 statement 只作来源筛查，未未经全文证明核查采用。

HS 是独立推导；root 的交流只提供研究任务和后接接口背景。
非作者审查指出点态远端证明的假设原先只包含 parity set，
不足以保证完整重复标签列表都远离边界。作者按要求修正 HS18、
HS19、HS22、HS24 的全标签范围，并补 HS27 的固定偶数声明；
共七个局部 diff，显示公式和固定 \(B\) 完成性结论未变。
作者后来为 GR 的独立审查完整读取了 FT 和 M1--M18；
这没有使 FT 成为 HS 前提，也不是 HS 的另一张独立审查票。
没有新数值试验，没有重跑旧 checker。冻结前只核对本稿 HS1--HS30
编号连续、显示数学括号成对、控制字符与链接目标。
