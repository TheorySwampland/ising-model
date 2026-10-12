# Positive kernel 作者交接

Ising **3.3.7**，batch **013**，2026-10-12 UTC。作者：positive_kernel013。**作者冻结 v1；未自签独立 PASS。完整原题 OPEN。**

## 1. 冻结交付与审查安排

唯一主稿为 [work/positive-kernel.md](../work/positive-kernel.md)，十三节、PK1–PK50、PK-A 至 PK-F 六项命题／定理。冻结身份为：

| 对象 | bytes | LF | CR | SHA256 | 普通 Git blob SHA1 |
| --- | ---: | ---: | ---: | --- | --- |
| work/positive-kernel.md v1 | 35888 | 605 | 0 | 19dbc0d738cb83221d864d0d72de4a7b1bb6dbddd0719b392ffcd09feb962548 | bd7ecb55c8e1e88e30d93ef7287000d8c5630828 |

本交接的最终身份在其写入后的工具回执与发给 root 的冻结消息中记录；不在文件内嵌自身哈希，避免自指。主稿此后若有审查要求的修改，应另记版本与差异，不能沿用此身份。

本作者只写本 unit 的 work/positive-kernel.md 和 msg/positive-kernel.md；另有 §6 列出的两个 /tmp 原文工作文件。没有写根目录、共享文件、其他 unit 或任何旧作者／review 稿。没有 Git 命令或 GitHub／Forum 发布。

Root 提供的 intake 为 remote main **63a39a234d604e289221b6c7de66893e6e23f8b2**、本 unit tree **64be9426de70f020347ce52de34104570dd235ef**、**294 叶**。这是采用的批次入口，由 root 提供；本作者没有把并发中更晚的目录状态冒充这个 intake。

## 2. 候选形成、转折和贡献边界

任务下达后，先全文读取 local AGENTS.md、unit ENTRY.md、input/problem.md、input/README.md，并全文读取 root 保存的 remote guide／inputs JSON。两个 guide 是兼容措辞版本，均只读保留；没有读 AGENTS2。

初始独立候选是 Gaussian／Mehler 核的正因子非唯一性：二阶 Gram 只决定 Hilbert 几何，尝试在潜变量空间作等距扰动，寻找不改变二阶 Gram 而改变高阶法则的正条件核。发送给 root 的首个候选消息明确把“一对 Gaussian 条件 iid 的混合表示是否唯一”列为待证问题，倾向检验反例，没有预设刚性成立。

这个反例候选没有完成。具体障碍是：Gaussian 核在无界尾部没有统一正下界，紧区域内或有限秩上的小有符号扰动不保证所有实参数下的正概率核。没有为它运行有限枚举，也没有把尚未检查的正性声称为有效反例。

实际检索先发现 Newman 的四点刚性／条件无限可分性版本及二点猜想，再发现 Zheng–Zhou 原始预印本 arXiv:2606.25976v1 对二点猜想的解答。成功下载其官方 HTML，完整读了四节全部证明。其核心局部化等式
\[
 \widehat{\nu_A}(t)=E[\mathbf1_A|\widehat{\mathsf M}(t)|^2]\ge0
\]
说明真实正条件 law 比一个抽象 Gram 分解强得多。本作者随后停止非唯一反例方向，转而完整支付原 Ising 随机条件核的紧性、聚点识别与指数目标传递。

**归属。** Zheng–Zhou 的一般 Gaussian 条件核刚性与 Hardy 局部化机制是外部已发表预印本结果，本稿明确归属，不算 unit 原创。主稿 §5–8 的网格随机核传递、实际条件均值对紧参数磁源族的渐近充分性及双向 Markov TV 试验识别由本作者形成。

Root 收到候选后自行完整读了 Zheng–Zhou，并自行查核 Hardy／Cramér 来源；这些独立阅读没有被记作本作者的原文阅读。主稿 §1–8 的初版已经写入之后，root 另提出“能否同时识别与固定有限 smooth trace 的联合极限”的范围问题，没有给推导。本作者随后补读完整 BS／LS 作者稿及 review，独立形成主稿 §9 的联合特征函数证明及余量独立性推论。此提问来源在主稿和本交接均明确保留。完整包的非贡献者独审资格应按这个实际形成范围另行安排；作者自查和本票都不代替完整独审。

## 3. 可采用的最强命题与准确量词

### 3.1 抽象条件概率核刚性

若随机概率测度 \(\mathsf M\) 的条件 iid 两页混合为 covariance
\(\left(\begin{smallmatrix}V&C\\C&V\end{smallmatrix}\right)\) 的 centered Gaussian pair，则
\[
 \mathsf M=N(G,V-C)\quad\text{a.s.},\qquad G\sim N(0,C).
\]
允许奇异矩阵。证明先对条件差分 law 作事件局部化，利用实空间与 Fourier 空间同时被匹配 Gaussian 支配，应用 Hardy；之后 Cramér 分解及可数投影识别向量 law。完整推导在 PK-A–PK-C。

### 3.2 原网格随机条件核

在原 **H2＋G** 下，对任意固定有限个实、光滑、紧支撑且严格离面上半源，令
\(\mathsf M_a=\mathcal L(\mathbf U_a\mid\mathcal B)\)。实际无限平面条件 iid 给
\[
 E\mathsf M_a^{\otimes2}=\mathcal L(\mathbf U_a,\theta\mathbf U_a).
\]
G 支付右边的 Gaussian 极限。平均边缘紧性经 PK24–PK25 的紧集／Markov 构造升级为随机概率测度的法律紧性，再由刚性唯一识别所有聚点。因此
\[
 \mathsf M_a\Rightarrow N(G,V-C)
\]
沿**全部实 \(a\downarrow0\)** 成立。辅助子列只是识别聚点的证明方法，没有把全网格结论改成择子列。

### 3.3 实际有限源 likelihood 与 score

RO 的任意固定强度指数包络单独支付无界指数目标。对每个固定 \(k\)、\(0<T<\infty\)，
\[
 (\Lambda_{a,u})_{u\in[-T,T]^r}
 \Rightarrow
 (e^{u^{\mathsf T}G-\frac12u^{\mathsf T}Cu})_{u\in[-T,T]^r}
\]
于 \(C^k\)；任意固定阶、固定参数的 likelihood 混合矩趋于
\[
 \exp\!\left(\sum_{i<j}u_i^{\mathsf T}Cu_j\right).
\]
先证明法则，再传矩，没有从 lognormal 矩单独反推法则。

原同一 \((E,\pi)\) 空间还满足，对全部有限 \(p\ge1\)
\[
 E_\pi\sup_{u\in[-T,T]^r}
 |\Lambda_{a,u}-e^{u^{\mathsf T}m_a-\frac12u^{\mathsf T}Cu}|^p\to0,
 \quad m_a=E[\mathbf U_a\mid\mathcal B].
\]
因此实际非线性条件均值向量对固定有限磁源族渐近充分；相应紧参数试验与 \(N(Cu,C)\) Gaussian shift 的双向 Markov TV 缺陷趋零。共同核服务整个参数立方体，不依赖 \(u\)；核可依赖 \(a,T\)。

### 3.4 固定 smooth trace 与旧正余量的分布

实际 \(Y_a=(T_a(h_1),\ldots,T_a(h_m))\) 平面可测。BS4 给 \((\mathbf U_a,Y_a)\) 的联合 Gaussian 极限。对任意随机核／trace 聚点，恒等式
\[
 E[\widehat{\mathsf M_a}(t)e^{iv^{\mathsf T}Y_a}]
 =E[e^{it^{\mathsf T}\mathbf U_a+iv^{\mathsf T}Y_a}]
\]
和已识别的条件 Gaussian 噪声使其联合特征函数唯一。于是 \((m_a,Y_a)\) 联合 Gaussian 收敛，反射均值 covariance 为 \(C\)，与 trace 的 cross covariance 等于原 bulk／trace covariance。

采用 LS 的显式投影 \(Z_a(f)=T_a(p_f)\)、已付多项式尾和 \(L^2\) 最优性，旧
\[
 N_a=m_a-P_{\mathcal L}\mathbf U_a
\]
趋于 \(N\sim N(0,R)\)，且 \(N\) 与每个固定有限 Gaussian trace 向量独立。这里 \(R=C-L\) 是旧 LS 余量；若源线性独立，旧 strict signed 定理给 \(R\succ0\)。新的增量是**分布及独立性识别**，不是重证旧正余量。

## 4. 证明检查清单与明确剩余缺口

建议非贡献者审查逐项检查以下实际证明位置：

1. PK14–PK15：Fourier 非负性来自条件自卷积，不是“正测度的 Fourier 变换天然非负”。
2. PK16–PK19：条件均值存在、矩阵 \(0\preceq C\preceq V\)、零条件方差和共同零集均已处理。
3. PK24–PK26：随机测度紧性使用平均边缘紧性；\(m\mapsto m^{\otimes2}\) 的连续性只先作用于有界连续测试。
4. PK29–PK31：cutoff 先固定再去掉，指数尾控制覆盖参数导数和任意固定 \(L^p\)；没有将指数函数直接作为弱测度测试。
5. PK35–PK36：原概率空间上的近似先由连续映射给概率收敛，再以高矩升级为 \(L^p\)。
6. PK40：实际零源 posterior 核的恢复密度为条件 likelihood，TV 因子为 \(1/2\)，条件收缩付两次误差。
7. PK41–PK43：共同基准耦合给两向、参数无关的核；只需要弱收敛与指数一致可积，不需要原 score 法的 TV 收敛。
8. PK47：trace 可测性支付联合特征函数等式，除去的是确定非零 Gaussian 因子。
9. PK48–PK50：先以 BS22 去掉 \(p_f\) 的紧截断，再用已审 LS36 的 \(L^2\) 近似；只声明最优投影残差的 law 与二矩，不自动声称其所有高矩。

没有任何新估计排除 G。PK39 所用的 \(m_a\) 是完整微观平面的可变非线性统计量，尚未证明能由固定有限光滑 trace 加固定正噪声得到，因此与 RO29 的恢复正缺陷相容。PK50 反而明确了旧缺陷在 G 分支中可由独立 Gaussian 响应承载。

没有证明对任意抽象“正、归一化、解析”likelihood 的 Gram 刚性；主稿还用了真正的共同条件矩母函数／概率核结构。没有增加条件无限可分性或四页 Gaussian 假设。没有原条件 law 的网格收敛率，没有对角观察恢复率，没有无限源参数族的试验定理。

完整原题的 H2、固定纯幂强 \(\mathcal S'\) 全实网格场律、全部 Schwartz 混合矩、非 Gaussian、OS／聚类、分离点光滑性以及完整有限像 Möbius／SCT 均保持 **OPEN**。

## 5. 仓库实际读取及普通 blob 身份

以下所有行按读取文件的原 UTF-8 字节直接计算。普通 blob 是
\(\mathrm{SHA1}(\texttt{blob }\Vert\mathrm{decimal}(|b|)\Vert\texttt{NUL}\Vert b)\)，未调用 Git。

| 本地只读输入 | bytes / LF / CR | SHA256 | 普通 blob |
| --- | --- | --- | --- |
| 根 AGENTS.md | 998 / 31 / 0 | 800d88d9bd8e3b3763e1a6ab16c66efe6aec7b87a923f0382622a5b39a8b0f43 | 7420ad91d0284bae8b03d6ade14b414c04de92a6 |
| ENTRY.md | 5979 / 67 / 0 | 0f48c60de105a45a31f733a54a65ca5700bff9055fb0b71f6dab12701e1a1ce8 | 347462557b94dbc2fe74460f361b75fd25f2c179 |
| input/problem.md | 2354 / 18 / 0 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 | 30a1064c0386821a8a3653fa52eb0e8791b92a76 |
| input/README.md | 1567 / 19 / 0 | 3fd0386de280cd236b310f326a26727039022d01bfb79aaa0a317d03d51ae76d | 02994cf624af7409a69c93abdee6c6632034bc06 |
| work/recovery-obstruction.md | 32670 / 602 / 0 | dcfef3e9944b2c26d2af620de03d4d247f5af26f0a53bc15f1d0110ff59bbc10 | a7580a807418bf1527201e280ba9179c1637d3f7 |
| work/review-recovery-obstruction.md | 21343 / 352 / 0 | 1444d82a17c3528c1666fd109219f340a34ea47e46b66e4b9a9ece9219ac2cb7 | 6be3237288e3dc376e3a8265070f58a4c9702399 |
| work/information-flow.md | 12473 / 159 / 0 | 6297624f8f8a45a6cef0ebcf642ee2eb132f8da2e3ed48fae54f75de584361ae | aa38b75deb4bfb22ef40f08631ab311bac009acb |
| work/review-linear-screening.md | 19940 / 325 / 0 | 5c497a86ebe5909e8f027897d638d3b5b0f834e09ea7b5203e7441649b174eca | 4a8fdb22872e26d593208c3f983fbf2d0e1bc1c4 |
| work/boundary-screening.md | 28267 / 359 / 0 | 2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2 | 3add37a3caf73287c6cd0a1f293e3382412204d6 |
| work/review-boundary-screening.md | 9796 / 107 / 0 | 1187d324829da4922f114a13f3980483a10e531b59a3fdbaa8d9e9621c581aff | ab372cbba364da1d1064ab5fc91ca874175e9196 |
| work/linear-screening.md | 26713 / 483 / 0 | 9aa370fcbf174892058b41223413fcf587b4ffeffb76ef80769e2ac2efd562c5 | 9dbe56fbf0fde5fbff8b3551bb11c09a4d7d6f53 |

上述十一份本地输入均全文读取。RO 与 RO-review 初次合并工具输出发生截断，随后重复获取，并用 RO-review LF100–270 与 LF70–110 的短块补足省略区；没有把截断输出当成完整阅读。BS 与 BS-review 的完整联合输出无截断，LS 作者稿全文输出无截断。

root 的 remote guide／inputs JSON 原文为 /tmp/ising337-batch013-inputs.json：

| 对象 | bytes / LF / CR | SHA256 | 普通 blob |
| --- | --- | --- | --- |
| remote 输入 JSON 原文件 | 12507 / 34 / 0 | 8aaa93e40edc457df629a5bbcc75938ad403dbf15e7327218c4722fb6d5bc722 | d5f07526013f410907e612e1aff06131b60ee61f |
| 从 JSON 解出的 remote AGENTS.md | 817 / 30 / 0 | 49ff520dbef71839bf31dc590e8e94e1795d5ef27eb247341e09a6d159f16e25 | 0f0b092d419aeb62b1cccce22a8c66929b38e05a |

JSON 的四个 content 字段均全文读过，并按其实际 UTF-8 内容重算普通 blob，四项均吻合 connector 已给身份。remote ENTRY、problem、README 的身份与上表本地对应项完全相同。只有 guide 的兼容措辞版本不同；两个版本都保留。没有写回或“统一”它们。

本次没有全文重新读取 DSS、ADS、ADC、plane-rank 的历史原始长证明，也未声称重审它们。实际采用的是表列 RO、IF、BS、LS 明确导出的定理与其完整 review；源祖先及适用范围按主稿 §13 如实区分。其他 unit 本批未新增读取，更没有写入。

## 6. 外部来源与完整获取范围

### 6.1 真正进入证明的 primary source

**Zheng–Zhou, Gaussian rigidity for infinite exchangeable sequences, arXiv:2606.25976v1.**

- [官方版本记录](https://arxiv.org/abs/2606.25976)；[实际下载的官方 HTML](https://arxiv.org/html/2606.25976v1)。
- 完整阅读标题、摘要、§1–4 全文、Theorems 1.1／2.1／4.1、Corollary 2.3、Lemmas 2.4／3.1／3.4／4.2、Propositions 3.2／3.3、全部证明和参考文献。
- 下载使用普通 curl，一次成功。web open 的 arXiv 访问失败没有被当作原文阅读。
- 抽取使用 Python 标准库 HTMLParser，替换每个 math 节点为官方 alttext；未用另一份博客的“解析摘要”替代公式。

| 临时来源工作文件 | bytes / LF / CR | SHA256 | 普通 blob |
| --- | --- | --- | --- |
| /tmp/ising337-positive-kernel-zheng-zhou.html | 241770 / 1349 / 0 | 4851bd6bf4a87909034fdbba5d47db30ccca002f3a607920d2b63233ddba7900 | 443dfb497da98d26ac7fa348c6a18065e661a15f |
| /tmp/ising337-positive-kernel-zheng-zhou.txt | 25723 / 370 / 0 | 596683cf2f6f5ca04c7913cd5d658e28b0da3d19ec67a66d31fc23c50ef73847 | 73cf7181d152baf091d7b91b9768e2dfd562e72a |

**Hardy 1933，Theorem 2；Cramér 1936，Gaussian 分解。**

- [Hardy 原出版 DOI](https://doi.org/10.1112/jlms/s1-8.3.227)：本次搜索核对原题名、作者、卷页和 DOI；出版页面 open 返回 403。准确 Fourier 约定、临界缩放及 finite-measure corollary 全文读于 ZZ §2.1。未声称作者本人读了 Hardy 原扫描全文。
- [Cramér 原出版 DOI](https://doi.org/10.1007/BF01180430)、[EuDML 原目录](https://eudml.org/doc/168674)：搜索核对原文身份；目录 open 返回 403。实际用到的 iid 差分特例及退化说明完整读于 ZZ Proposition 3.3。未声称本人重新审完 1936 年原证明。
- Root 后来告知其独立核对了 Hardy 原 PDF OCR 与现代精确公式；这个消息只记录为他自己的阅读，不扩张本作者的实际阅读范围。

### 6.2 候选转折而未被采用的材料

Newman, arXiv:2606.18654 的公开原文页面返回了其论文全文的文本页面，本次实际查看了摘要和开头至 Theorems 1.4／1.5、Example 1.6 起始说明，并未读完其全部证明，也没有采用该论文的四点／无限可分性定理。作者主页的新闻条目用于核对来源身份，不作数学前提。

搜索还返回百科、MathOverflow、ResearchGate 元数据、自动摘要及聚合站点。除作为定位原论文的导航外，没有把这些二手条目作为技术证明依据。没有引用其未经核对的结论，例如自动摘要对“二点不足”的错误式概括。

## 7. 失败、工具访问与执行次数

### 7.1 数学执行账本

| 项目 | 次数 | 说明 |
| --- | ---: | --- |
| 新数学程序 | 0 | 全部命题解析推导 |
| 新 checker | 0 | 未编写数学检验脚本 |
| 旧 checker 重跑 | 0 | 未运行任何历史图形／枚举 checker |
| 模拟 | 0 | 未作 Monte Carlo |
| exact finite calibration | 0 | 未以有限模型替代一般正性证明 |

### 7.2 来源与元数据执行账本

按作者交接冻结回执计，包括本文件写入后紧接的一次最终身份读取：

| 操作 | 次数 | 成败／范围 |
| --- | ---: | --- |
| exec_command | 20 | 文件读取、curl、文本抽取、元数据；其中 rg 无匹配退出 1 一次、bs4 依赖缺失退出 1 一次 |
| Python 进程 | 4 | bs4 抽取失败 1；标准库抽取成功 1；原字节／标签元数据成功 1；最终冻结身份读取 1 |
| curl HTTP 获取 | 1 | 官方 ZZ HTML，一次成功，241770 bytes |
| web_run 调用 | 9 | 共 14 项搜索 query、15 项 open |
| web open | 15 | 成功返回页面 3，失败 12；详见下表 |
| 工具注册表定向发现 | 1 | 仅查可用 fetch／search／download 名称及简短说明，未使用其他 app |
| apply_patch | 4 | 主稿创建；joint trace 扩展；作者文字／符号自查修订；本交接创建 |

所有 Python 都使用
uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python
运行；没有直接调用另一解释器、安装依赖或进行数学数值计算。标签检查只确认 PK1–PK50 各出现一次、显示公式开闭数一致，是文档元数据 QA，不是数学证明测试。

**明确失败记录：**

| 事件 | 返回 | 后续处置 |
| --- | --- | --- |
| 两个长 RO 文件的合并显示 | 部分输出截断 | 重取全文并用短 LF 段补读，最终完整覆盖 |
| 首次 HTML 提取 import bs4 | ModuleNotFoundError: No module named bs4 | 未安装包；改用 Python 标准库 HTMLParser，一次成功 |
| rg --files 查两个预定新文件名 | 退出 1，无匹配 | 确认此前不存在，随后创建；不是数学失败 |
| web open arxiv.org/abs/2606.18654 | DisabledError | 未当作已读；查看公开原文页面开头仅作候选记录 |
| web open arxiv.org/html/2606.25976v1 | DisabledError | 改用普通 curl 获取同一官方版本成功 |
| web open arxiv.org/pdf/2606.25976 | DisabledError | 未获取该 PDF |
| web open arxiv.org/abs/2606.25976 | DisabledError | 官方搜索记录可定位；全文用 HTML |
| web open export.arxiv.org/pdf/2606.25976 | not accessible | 未读取 |
| web open arxiv.org/html/2606.25976v2 | DisabledError | 未读取 v2；采用明确实际获取的 v1 |
| web open ar5iv.labs.arxiv.org/html/2606.25976 | not accessible | 未读取 |
| web open arxiv.org/html/2606.25976 | DisabledError | 未将无版本地址当成另一个已读版本 |
| web open export.arxiv.org/abs/2606.25976 | not accessible | 未读取 |
| web open arxiv.org/pdf/2606.25976v1 | DisabledError | 未读取 |
| web open londmathsoc.onlinelibrary.wiley.com/doi/10.1112/jlms/s1-8.3.227 | 403 Forbidden | 仅保留原论文身份与 ZZ 内精确陈述的读取范围 |
| web open eudml.org/doc/168674 | 403 Forbidden | 仅保留原论文身份与 ZZ 内调用的读取范围 |

web 搜索与打开的会话回执分组为 turn440 至 turn448；主稿采用的官方原文另有上表 SHA256／普通 blob 作为更强的可复现身份。没有将抓取失败算作已读全文，也没有要求外部作者发送文件或向任何人发送消息。

## 8. 后续工作与最终作者处置

冻结 v1 已发送 root，等待完整非贡献者审查。作者的自查已明确处理随机测度紧性、全实网格量词、无界指数与参数导数、奇异 covariance、共同基准耦合、固定 trace 联合识别及 polynomial-tail cutoff；这些自查不构成独立 PASS。

最有信息量的后续原模型问题是：能否对同一 \(\mathsf M_a\) 建立与 PK33 冲突的条件 cumulant／条件方差波动下界，或证明原有限源响应在指定光滑观察类中可恢复。仅有正响应能量、热浴慢谱或现在已识别的独立 Gaussian 余量都尚未完成这一步。

**完整原题 OPEN。没有发布，没有扩大模型或缩小题面量词。**
