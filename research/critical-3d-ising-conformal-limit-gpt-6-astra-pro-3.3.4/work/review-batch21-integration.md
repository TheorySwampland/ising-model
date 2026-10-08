# 第二十一批集成核对：原法则组合、转录、来源与六导航

审查者：audit_response。日期：2026-10-08 UTC。unit 仍为 Ising 3.3.4。

结论：本稿列出的集成范围 PASS。报告 B21.17–18 的组合在原 response／first-separation cut law 下成立；三个主稿的结论、条件、独立审稿角色和计算次数在报告及六导航中准确转录。一次导航中的四源归一化措辞已经收紧，最终身份见下表。本稿不证明原临界统一正四阶幅度，不对 SL、LL 重新增加一张完整独审票，也不把审查者自己撰写的 AR 算作非作者审查。

本稿只核对发表前的固定文件包。实际提交成功、最终 main、全树读回和 expected-head 保护由后续 publication receipt 记录；尚未生成的 manifest 是最终装配文件，不在此预报其 hash 或发表 commit。

## 1. 审查角色与实际阅读范围

本批三个主稿已有各自一次完整非作者审查：

| 主稿 | 本批作者／共研角色 | 完整非作者审查 | 本次集成核对角色 |
|---|---|---|---|
| SL：source-prior-localization-batch21.md | audit_native | Lacia／root | 全文阅读主稿与完整 review，核报告转录及与 HR 的新组合；不再增加独审票 |
| LL：linear-overlap-scale-completion-batch21.md | audit_scale；Lacia 参与闭算子和完整残差部分 | audit_native；其上游 LO 作者参与范围在原 review 中披露 | 全文阅读主稿与完整 review，核量词、转录与剩余缺口；不再增加独审票 |
| AR：allocation-reveal-recovery-batch21.md | audit_response；Lacia 提供实际 dimers 校准 | audit_scale | 审查者是作者，只核转录、冻结身份、review 范围和结果记录，不给 AR 非作者票 |

本次逐字阅读 output/batch-21.md 全部 §§1–7、input/remote-main-intake-batch21.md 全文、input/batch21-source.json 的全部 24 项与文献范围说明、三份新主稿、三份完整非作者 review。导航只重新阅读本批全部实际增改段落，历史正文通过原字节逆变换保护；没有重做全部历史证明。

新组合另作解析重构。为此重新完整阅读同行 HR 的 ns-extinction-component-clock.md（HR1–23 及来源边界），重新阅读本 unit SRB 的首次分离账户和 full-G 强化 SRB14–20、固定 R 通过及其归功部分。SRB 全文及原依赖曾于第二十批完成非作者审查；本次没有把该既有审查重新计数。HR、SRB 的实际源身份列于 §7。

AR 写作阶段读取了 peer query-bridge 的条件揭示和望远镜恒等式、CC 的实际 source-color 身份；更早批次对其正文的完整阅读仍仅按原记录保存。本次集成没有独立重跑 AR 数学程序。audit_scale 的完整 review 及原 stdout 则已全文读回：其一次临时副本重放与最终作者结果逐字节相同。本次不代替 reviewer 声称目睹所有作者草稿执行。

源索引中 24 个条目的 path／ref／blob／byte size 都与固定远端树逐项比对，24 份已取得的原始文件又独立重算 Git blob 和 SHA-256。此为来源身份核验，不等于本审查者本轮全文复核了其中全部 24 份证明。特别是新 PR／FA／AC 及其独审的本轮全文采用由 root／native 完成；我核对其角色记录、集成转述和原字节身份，不将他们的正文阅读冒充为自己的新证明审查。外部文献链接亦只按实际贡献者的阅读范围登记，本次没有另作文献穷尽检索。

## 2. B21.17：clock 与 SL 保留事件可在同一原法则下相交

沿用 SL 的原未归一首次分离响应测度
\[
 \mathcal K(f)=\frac1V E_\mu
  \sum_{x,y:s<\infty}w_xw_y\,r_s^{xy}f,
 \qquad
 m_{\rm resp}=\mathcal K(1)=2-2\delta+l,\quad0\le l\le\delta .
 \tag{I21.1}
\]
这里是原 Gaussian 源、原记录和原目标对上的测度；其中 \(\mu\) 是该 NS 记录使用的原法则。本节没有把它换成 AR 的 allocation posterior，也没有用 SL 的标记 prior 替换条件记录核。

SL 在同一 H-envelope 族上给初始四标记的定位、密度比控制，以及大放大／小 \(g_sb\) 的响应质量下界。其最初的四源支配是未归一的
\[
 \mathcal K_{\rm marks}\le\chi_4,\qquad
 c:=\chi_4(1)=3-2\delta.
 \tag{I21.2}
\]
若均归一化，必须写成
\[
 \overline{\mathcal K}_{\rm marks}
 \le\frac{c}{m_{\rm resp}}\,\bar\chi_4 .
\]
不能抹去 \(c/m_{\rm resp}\)。本稿据此提出了 status §91 的唯一措辞修正；修正后的导航保留该常数。

对第 \(k\) 次查询的 origin \(z_k\)，HR 使用的可预测 clock 为
\[
 T_{R,k+1}=\sum_{j=0}^{k}w_R(z_j).
 \tag{I21.3}
\]
它包含当前 origin，但不需要知道该次查询的奇偶结果。取
\(\Psi_k=1_{\{T_{R,k+1}>s\lambda_R\}}\)
合法进入 HR 的 pre-query first-kill identity。HR22 给
\[
 E_\mu\sum_k\frac{L_{1,k}}V
    1_{\{T_{R,k+1}>s\lambda_R\}}
 \le l+\min\{24/s,576/s^2\}.
 \tag{I21.4}
\]
这里 \(L_{1,k}\) 就是原 response 测度在该查询的目标和；SRB 的 first-separation 账户给与 I21.1 相同的目标权重。故左边正是 \(\mathcal K\) 对相应 clock 坏事件的质量，而非另一种重采样实验中的概率。

于是把任何 SL18 保留事件 \(E_{\rm SL}\) 与
\(\{T_{R,s+1}\le s_0\lambda_R\}\)
相交，新增的归一损失至多
\[
 \overline{\mathcal K}
 \bigl(E_{\rm SL}\cap\{T_{R,s+1}>s_0\lambda_R\}\bigr)
 \le
 \frac{l+\min\{24/s_0,576/s_0^2\}}{m_{\rm resp}} .
 \tag{I21.5}
\]
在 I21.5 中，first-separation 的时刻记号与正数阈值 \(s_0\) 已分开；报告 B21.17 用 \(s\) 表示阈值，数值一致。

HR 的碰撞部分仅按总质量 \(l\) 支付，不能将其替换为未经证明的无界 clock 二阶矩。报告保留了这项。高放大筛选可以在已有 SL 事件上事后相交；clock 的可预测性仍来自 I21.3，并不要求整个高放大筛选事件先验可预测。过程中没有 first-kill 之后的 terminal graph 替换。

假设存在同一 H 族上的 \(\delta_R\to0\) 分支，先选择固定而足够大的 \(M,s_0\) 和固定而足够小的宏观分离参数，再沿该分支令尺度增长。因 \(m_{\rm resp}\to2\)、\(l\le\delta_R\)，SL 的定位损失与 I21.5 可以同时小；保留响应质量具有固定正下界。之后才使用诸如 \(A_R=\delta_R^{-1/2}\)、\(\eta_R=\delta_R^{1/2}\) 的筛选，使源比放大变大、\(g_sb\) 变小。这样“clock 为 \(O(\lambda_R)\)”和“晚期高放大”可以同存。此为假设分支上的条件定位，未证明该分支存在，也没有从响应质量推出普通历史概率的统一正下界。

## 3. B21.18：cut account 的 Hölder 下界及其量词

令 \(b(x,y)=G_G(x,y)>0\) 为原 full-G 两点函数。在同一原记录／目标空间定义
\[
 \mathcal L(f)=\frac1V E_\mu
   \sum_{x,y:s<\infty}w_xw_y\,b(x,y)\,f .
 \tag{I21.6}
\]
SRB 的 full-G 首次分离账户逐记录有
\(\sum_{x,y:s<\infty}w_xw_yb(x,y)\le V\ell\)。
取平均给
\[
 \mathcal L(1)\le l\le\delta.
 \tag{I21.7}
\]
此处保留的是原 full-G 相关；不把删边后的终态两点函数代入 \(b\)。

在每个原先可行且被首次分离的目标／记录上，
\[
 a_s=\frac{r_s^{xy}}{b(x,y)}>0,\qquad
 d\mathcal K=a_s\,d\mathcal L.
 \tag{I21.8}
\]
分母严格正，源比在可行的查询前记录上有限。固定 R 的原无穷源接口按既有 SRB 通过，未在此引入随 R 一致的密度上界。I21.8 是相同空间上的精确换密度关系；不是将初始 \(\pi\) 与 \(\rho\otimes\rho\) 的密度比重新用一次。

若 \(p>1\)、\(\delta>0\)、\(\mathcal K(E)>0\)，则 \(\mathcal L(E)>0\)，且 Hölder 给
\[
 \mathcal K(E)
 =\int_E a_s\,d\mathcal L
 \le
 \left(\int_E a_s^p\,d\mathcal L\right)^{1/p}
 \mathcal L(E)^{(p-1)/p}.
\]
因此
\[
 \int_E a_s^p\,d\mathcal L
 \ge\frac{\mathcal K(E)^p}{\mathcal L(E)^{p-1}}
 \ge\mathcal K(E)^p\delta^{1-p}.
 \tag{I21.9}
\]
若左边无穷大，此界仍成立；无需预先假设 \(p\) 阶可积性。若 \(\mathcal K(E)=0\)，只保留非负的平凡结论，不书写 \(0/0\)。若 \(\delta=0\)，先由 \(\mathcal L=0\) 与 I21.8 得 \(\mathcal K=0\)，不能直接代入负幂。报告 B21.18 已逐一保留这些边界。

I21.5 的事件若有 \(\mathcal K(E)\ge\kappa_0>0\)，则在假设的小亏损分支上 I21.9 迫使该真实 late-history 放大矩至少按 \(\delta^{1-p}\) 发散。这是一个尚待支付的明确矩预算；本批没有上界与之矛盾。初始标记密度在该区域已经上下有界，既有 PR／P25 初始矩不能自动给 I21.9 所需的后期矩上界。

故新组合只准确定位下一步缺口，不构成统一正幅度证明。即使以后在 H/SQ 族上排除这一分支，全实尺度、固定纯幂和唯一全场极限的额外量词仍须另证。

## 4. 三份主稿与报告的转录核对

### 4.1 SL 的条件与原法则

报告保留 SL 的同一 H-envelope 族限制、原 Gaussian 源和原 response 测度。初始 pair-prior 密度的反向矩与四标记密度的 \(q<2\) 矩分开；没有把端点 \(q=2\) 误写为统一有界。四标记定位损失保留 \((\epsilon+R^{-1})^3\) 及 \(1/m_{\rm resp}\)，重复标记由坏事件实际覆盖，并未静默删去。

SL 的固定标记 pairing kernels 以同一无源／四源 raw current 权来比较，共同质量由原全连通项给出。小亏损条件分支上的 TV 分离属于可见完整 current 和标记的 ancillary 实验，报告未把它变成 q-only sign decoder 的可恢复性下界。初始有界 prior 与晚期 \(r_s/b\) 高放大同时出现，正是剩余难点；不是已有初始 Hölder 的矛盾。

### 4.2 LL 的全实尺度和闭算子

报告准确区分 LL 的全部实 \(R\ge2\) 与 SL 的 H 族。有限能量先给原自旋 Gram 的 \(G\succeq\kappa_\beta I\)，再借真实 output 的 Schur product 得 \(B_K\succeq\kappa_\beta I\)；逐项 \(G_{uv}^2\le B_{uv}\) 没有被冒充为矩阵序。固定 R 的闭映射和 Friedrichs 算子提供 \(\Theta_\infty^{\rm lin}=\langle k,B_F^{-1}k\rangle\)，不要求无限 \(B\) 是有界算子，也不调用无界的 \(G^{-1}\)。

有限候选的残差保留完整 \(k-Ba\)，故窗外噪声抵消没有被忽略。尾界是固定源、有限支持候选的解析界，不是临界矩 numerical oracle 或统一有限体积收敛率。真实 cube 的 \(\Theta_{\rm cube}\asymp\chi_R^2/(R^3b_R)\)、\(b_R\le C\sqrt{\chi_R}\) 与既有严格 susceptibility 增长给 \(R\Theta_{\rm cube}\to\infty\)，仍允许 \(\Theta_{\rm cube}\to0\)。

LO 的充分证书在报告中正确化为
\[
 \Theta_\infty^{\rm lin}\ge\frac13+\eta
 \quad\Longrightarrow\quad
 \delta_R\ge\frac{9\eta}{4+3\eta}.
\]
没有取得所需的统一 \(\eta>0\)。仅保留两点 Gram 的证书至多 \(1/3\)，因而“完整变分空间已经建立”不能被读成“已跨过门槛”。

### 4.3 AR 的转录和严格作用范围

AR 本人的作者转录核对确认 B21.14 保留了实际 posterior 密度 \(m_t\) 及非负 normalization square。该 square 不是 even density 方差增量；所有 q-only 函数的 \(\Theta_K^{\rm all}\) 与 LL 的线性量明确分开。SL 的 \(m_{\rm resp}\) 与 AR 的 \(m=(f+g)/2\) 也明确区分。

四顶点实际 \(2J\) history 的数值 \(6912/1732373\)、中心源严格正 \(\epsilon\) 时的 \(O(\epsilon^2)\) 成本以及正恢复极限准确转录。它排除固定图／耦合下对全部严格正源成立的统一点态成本比较；不排除原临界 Gaussian 源的平均预算。diluted block-event 家族逐处标为非物理，不能当作三维临界反例。四个实际 dimers 的 \(4/21-3/16=1/336\) 只否定普遍系数一猜测，未否定更大常数、趋零模量或已证 LO 上界。

AR 的非作者独立证明及计算认可来自 audit_scale 的完整 review，本节不构成自己的独审。

## 5. 原始目标、同行采用和未读边界

本批 intake 和报告保留完整原题义务：固定常数 \(c>0\)、固定 \(\Delta\in(1/2,1)\)、全实 mesh 的非零非高斯随机分布极限、全部 Schwartz 混合矩、题定标量 OS 与聚类、分离点平滑结构、固定纯幂二点函数，以及包括特殊共形变换的完整 Möbius 协变；或者对这一确切模型与量词给严格否定。没有把“得到一个方差规范子序列”替换为原题。

已证明的实际方差规范非零子序列、全矩、OS、聚类与解析结构按各自来源继续保留，没有又列成全局未证。同行已支付的一般有限 Harnack／corner 机制和固定源完整 allocation completion 也不再误列为开放缺口。尚未取得的是统一正四阶幅度、固定纯幂全实 mesh 唯一非高斯场以及完整 Möbius 所需的其余原生控制。

13 个现有 unit 地位相等。intake 的全树计数和继承审读表是固定快照的 inventory 与已读范围；不意味着本批全文重审 13 个 unit 的全部证明。PR／FA 的独立 probe 和 generating root 被严格分开；AC 的实际 cubic rare conditional record 只判定相应逐记录或条件估计失败，没有升级为 annealed critical counterexample。对未新读的同级正文没有形成额外采用。

## 6. 计算次数、导航保护与保存检查

唯一新数学程序是 AR checker。作者共调用四次草稿程序：早期 reveal-only 一次通过，两个中间版本在错误硬编码分数处失败，最终冻结版本唯一一次通过。中间程序原字节未保存，不虚构它们的可重现身份。audit_scale 对最终代码在临时副本独立重放一次，最终完整 result byte-match；另有独立 agreement-domain 方差的有理数校准。正式主稿、check README、研究日志和报告对此一致。

最终覆盖的 6,776 个 physical replica atoms、64 个 reveal orders、988 个 reveal nodes、3 个真实局部源选择、4 个 dimers 的 256 个原 spin atoms，以及比较实验的 48 个阶乘矩检查和 1,158 个 finite-energy 检查均正确转录。64 个 orders 与 228 个零成本正恢复节点含非物理实验，导航没有把它们全称为真实模型或临界反例。程序只导入冻结 RL 的 spin_law，不执行旧 RL main。SL、LL、新组合与本集成审查没有新增数学程序或重跑旧数学检查。

固定基线为 main dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef，tree 487c33ff33e4b396047ca1400705222cbec38764。对该树的本 unit 391 个旧叶核验结果为：六个指定导航修改；382 个已物化旧非导航文件保持原字节；另三个旧叶未在本地物化，保持远端 base tree 的原叶，未作为删除。此处最后一项是保存策略与固定树存在性核准，最终提交仍须由 root 的全树读回确认。

六导航实际变化已完整阅读：ENTRY 最前新入口及 batch20 历史标记；README 当前 batch21 节及旧标题；input README 新接续节及旧标题；status 新首段、旧入口标记与末 §§91–94；research-log 最末 batch21 记录；check README 新 batch21 节及旧标题。将这些变更逆变换后，六份原文件的 bytes／Git blob／SHA-256 均与 guard 及 immutable intake 对应；没有重写旧证明。status §91 后续只改上述 \(c/m_{\rm resp}\) 归一化措辞，最终 hash 单独核准。

读取的 24 项源索引都与 immutable tree 的路径、blob 和原字节长度对应，原字节 SHA-256 也逐项匹配。报告及新增导航的 60 个本批相对链接中，其余目标均已存在；本稿写入前尚未存在的目标仅是本稿自身和将由 root 最后装配的 batch21-manifest.json。本稿不把待生成 manifest 的存在性预报为已核准。数学程序执行与这些 hash／diff／链接检查分别登记。

审查期间 root 另报更晚 main 的刷新和同级新增路径；其后续只读 intake 不作为本稿新数学前提，本稿身份表固定在实际审过的当前包及 dcf15 基线。发布前保存全部晚到同级改动的责任由后续 expected-head 操作和 receipt 承担，不在本稿中虚构最终 head。

## 7. 本次固定文件身份

下列路径均相对本 unit。Git blob 按原始字节独立重算；SHA-256 用于本次冻结核对。正文和身份表一起冻结后由 manifest 外部绑定本稿，避免自引用 hash。

| 文件 | bytes | Git blob | SHA-256 |
|---|---:|---|---|
| output/batch-21.md | 15779 | 260906197cc937e217bcbcffaffdc3932213eaea | 7091f17c87a3a57e99b24cf7187e83fdd43ab3125df3cb6d4fb99ff23915e545 |
| input/remote-main-intake-batch21.md | 9953 | b8cd00d3e467f97e1961b8e735d5484248e15259 | c4c47bb5d43003b42d26f089c4ff5d289b58cc921a9fb81951b73aa3f7bbfb9e |
| input/batch21-source.json | 19125 | d294a018f8f26b7f525899c4ae7271fade7743f8 | 8322633ab4d42bc1059de661ffc296cd329029d8e9faf94dd0a6fc3ea294fc5c |
| work/source-prior-localization-batch21.md | 22807 | db2694e4501e952f2ca0040b5a9801267053cbd4 | 5e9c90bb3e6d58fd3e76e1b45ace3b028603f59f6a26406e391f4601239a2616 |
| work/review-source-prior-localization-batch21.md | 14354 | 7ca00e9444124ba0230a46c8c49071e2e08c01dd | 42296705b7f3bc1a369649052b9959252e33d788a5dd7bab6707bb5493486304 |
| work/linear-overlap-scale-completion-batch21.md | 20610 | 38bd2833d7c73464b29fa5d781a334158da68918 | db06502f10ede22bdc02f384cabb9129e4dd9356d28236c7498ca85955d5aed4 |
| work/review-linear-overlap-scale-completion-batch21.md | 16951 | 3c003d9d914d22edbe0939009f69a89ed93de372 | b2529cb3f1d1af6c8f54d2e42e662648188717ca78740ad16510dc02d87e3c2c |
| work/allocation-reveal-recovery-batch21.md | 24171 | bb3f1240b91b5e6a17f3b00e199d1f230017edd5 | 69b542f986e2c77a89ecf0bb82f6fb3cbde8827bc75443971d3b01566e9f3bdc |
| work/review-allocation-reveal-recovery-batch21.md | 20177 | efd2620724cf233bd5b7faaddd7de56580d35a03 | 31f3298589230f9b1197cb0e42186f8cfd261c7f711e3c14e028de9f4411d59f |
| check/allocation_reveal_recovery_batch21.py | 9950 | 2c47bfc65caeb5af73e6c6bcceab16a79e7f0f03 | 7b746ee92b876c0bf535411d9bd526c087a67297e81b42a577d4c6c907fcc54c |
| check/allocation_reveal_recovery_batch21_result.json | 13717 | 5132aed2a4087120bba981ec5b5af833c6e15827 | 882296def5e0873e229bb639dfa1929ba48f584e6c23596b2f8785c93c99bd49 |
| check/allocation_reveal_recovery_batch21_independent_stdout.json | 390 | baf82a7601b9bda234331e782d49f20be1b87546 | c81e2a6a17b81792bd93af11960b3b05da76f4d70689e6868262d577863dbdb2 |

六导航的最终身份如下；原 blob 已与固定 dcf15 树逐项核准：

| 导航 | 原 Git blob | 最终 bytes | 最终 Git blob | 最终 SHA-256 |
|---|---|---:|---|---|
| ENTRY.md | 03e89d4a574b1cf925fca022a7bf7d9c29231a99 | 10507 | 86904d61e63e0c375e8c67ff80c146d83ca0180b | 786560257439e330fe990b4aba798f27e58381dd1a09348917a09c58d7af0dd4 |
| README.md | ac94fe1605d579bd04af14e0e76a5bb3c9846340 | 55224 | fba5157d270657961a233afb9159878eaeb6b646 | c6be6864b5458c5b206f8661b03eaa485ddf9352b3a51ea59f902c9bb76aeabc |
| input/README.md | f6ad34cadf5021710524c58279716e64950fd2f2 | 24542 | ac21d229c53ab94553a6e6d5ac97c2288935cc21 | 97119b7fae9c93d31eb76004bb73c294010a363edffcdac8fc2ce2fc29c12898 |
| output/status.md | 7d5fc23dbf7d86e36847b10d9fb678c0bdd9cab4 | 173935 | 490df0781afc30f337f53f023f7d5118d6d38fb4 | 8155ce4bca98de2d917433c074b9fe0d91a7f03e176eeb2ffbe4f5165b436401 |
| work/research-log.md | 2d1893d6715fe564fc4f85114762baf195111603 | 123397 | baf07ca3c0ff08abb9cce0fec43b51de60f4395e | 66c4982dcc78ae4bcbc65f7f5a53b3c46480b382b023644e348e1eca201b54c7 |
| check/README.md | 315135b76916f3130b4626aaec3fe901d881a515 | 45978 | 7696c68e566c5e7b9b2bbdebe17de6686091a256 | 2b7d79e7a848e669337b102a1a978b42b2cb3384376427055131d4d72ea8e170 |

直接用于 I21.1–9 组合的既有来源均在固定 dcf15 树中：

| 实际来源与本轮读取范围 | Git blob | SHA-256 |
|---|---|---|
| 同行 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-extinction-component-clock.md；22,002 B；本轮全文 HR1–23 与来源边界 | 5d28d74fb425c7f056fcde63767651c15899e00b | 2398a9fd2c8494251fcaf12338528e18045481334e16302ce5c9f1871d120f99 |
| 本 unit work/source-ratio-budget-batch20.md；本轮 SRB14–20、固定 R 通过及归功范围，既有全文独审不重复计票 | be0db6d13c9b29e838c6ff83a3b2705187bcb5b6 | 10b176a4038dd0bd489ce5354674aa338b29e440bf2b864a51200257d5f77523 |

其余精确来源路径、不可变 ref、blob、字节长度和各贡献者实际阅读范围由已绑定的 input/batch21-source.json 保存。本稿承认三份既有完整非作者 review 的结果，只增加报告 B21.17–18 的独立组合核对及集成／保存核验；不借角色叠加掩盖尚缺的实际临界平均估计。
