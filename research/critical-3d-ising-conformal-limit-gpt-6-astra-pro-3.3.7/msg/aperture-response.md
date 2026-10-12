# aperture-response：batch 012 形成交接与冻结身份

日期：**2026-10-12 UTC**。形成作者：/root/aperture012。完整原三维最近邻临界非 Gaussian 共形极限仍为 **OPEN**。本交接没有自行授予 PASS；等待未贡献证明形成的 root 对最终冻结正文进行完整独审。

## 1. 冻结对象与边界

本分支仅新增 work/aperture-response.md 与 msg/aperture-response.md（本文件）。没有创建校准 Python/JSON，没有修改旧文件、其他 unit、共享汇总、Git 或 Forum。源 head 由 root 固定为 **f6a7a55ef8675b83486f9123b1b1ed530279616f**；本地无 .git，本分支没有重新运行 Git，也没有把 root 提供的 273 叶逐字节核对冒充自己的独立远端核对。

**待审正文最终身份：**

| 对象 | 字节数 | LF | CR | SHA-256 | Git blob SHA-1（按对象格式计算，不调用 Git） |
|---|---:|---:|---:|---|---|
| work/aperture-response.md | 32384 | 448 | 0 | 26cf8ceaf01961fc95b5e28c2ba08f720e3931e455fbe578fd98b6ab3e07331a | f543fe7e8768325c8f50864c4f9aa7ed6dd97078 |

本交接自身的最终字节、行数及双 hash，由冻结后的只读元数据调用输出给 root，不在文件中写入自指 hash。正文此后若有任何修改，必须重新给出身份并交非贡献者审查新的完整字节。

## 2. 真正新增的原模型命题

### 整块重采样与实际 connected bulk 响应

对确定孔集 \(A\subset P\)，只观测 \(K=P\setminus A\)。AR8 精确给出

\[
 E\operatorname{Cov}(U,\theta V\mid\sigma_K)
 =\langle(I-Q_A)M_U,(I-Q_A)M_V\rangle .
\]

这把整块实际平面条件重采样的损失接到原最近邻 bulk 的条件连通响应。AR9 的真实副本平方位移多一个因子二。AR10 给减去平面可测观测后的版本；这种混合源不能称为纯 bulk 源。

AR12 给开一个新孔口后的精确增量：

\[
 \mathcal C_{A\cup\{z\}}(U,V)-\mathcal C_A(U,V)
 =E\frac{r_z(U)r_z(V)}{v_z},
 \qquad v_z\ge\operatorname{sech}^2(6\beta_c).
\]

\(r_z\) 同时是原有孔 Gibbs 核的真实局部场导数。所有孔集、开孔顺序与分块可依赖 \(a\)，但预先确定，不允许观察当前自旋后选择。本稿没有从逐孔正增量推导次模性、超模性或独立性。

### 真实有孔 NN 图的分歧簇表示与无限体积合法性

给定已钉平面模式，两个条件独立原模型副本的共同场相同。有限图中再给定分歧集与相同自旋后，分歧方向是耦合 \(2\beta_c\) 的零场自由 Ising。以 \(p_*=1-e^{-4\beta_c}\) 打开两个副本中同时相等且属于同一分歧方向的边，AR18/AR21 给出

\[
 \operatorname{Cov}_{\nu_A^\eta}(\sigma_x,\sigma_y)
 =2\mathbb P_A^\eta(x\leftrightarrow y).
\]

共同 signed 场与跨分歧边的抵消逐项证明。一般 duplication 图形表示的历史归属是 CMR，不主张其一般定理的新颖性。

两处无限体积风险已经支付：

- AR7 用 DSS 在原删点图移去共同 signed 场，再以 GKS 添回边，得到任意边界影响被完整原盒 \(2m_\Lambda^+(x)\) 控制；原临界连续性给唯一有孔条件 Gibbs 核。
- AR19 对有向分歧出盒事件作第一副本递增、第二副本递减的比较；加减边界下有向出盒概率是磁化差的一半，两个方向合起来给上界 \(2m_\Lambda^+(x)\)。实际图没有无限开簇，完整连接概率由盒内连接一致逼近。先固定 \(a\) 完成无限体积，再取网格极限。

没有假定随机分歧子图在 \(2\beta_c\) 的无限自由态唯一；没有把两份无条件副本再条件为在 \(K\) 上相等，错换成先抽一次原平面边缘法再抽两份条件副本。

### 孔口归一化的几何容量

AR22 是上下 bulk 簇质量乘积的均值。原 NN 路径跨过平面且避开 \(K\)，所以实际跨面簇必经过孔 \(A\)。AR23 把每个跨面簇的贡献按真实孔口数 \(|C\cap A|\) 均分，防止多孔口簇被面积重复计数。

AR24 将新增孔口增量写成较少观测条件图中“bulk 至孔口平均簇质量”的平方，不能与 AR22 的“质量乘积均值”互换。AR25 给减去绝对可和平面线性源的簇电荷版本，可取 NC 的 \(Z_a\)；单簇项可以有负号，总响应正性来自反射条件结构。

以上都是原模型的精确有限/无限图恒等式，第 2--6 节不使用 H2。

### 两条已支付的新尺度后果

第一条来自保留形状的原半空间孔磁化势 \(V_{a,F}(A)\)。AR27 无须 H2：

\[
 \operatorname{Cap}_{a,f}(A)\le V_{a,F}(A)^2.
\]

对有限 \(A\)，正场单点 tilt、DSS covariance domination 与 SI17 的 bulk 包络在 H2 下给

\[
 V_{a,F}(A)\le C_fa^\Delta\sum_{z\in A}(1+|az|)^{-2\Delta}
 \le C_f|A|a^\Delta.
\]

故一次整块擦除任意 \(k_a=o(a^{-\Delta})\) 个平面自旋，\(M_a\) 的损失趋零。再用 \(\varepsilon_a=\|L_a-Z_a\|_2\to0\) 而不给速率，AR36 对 \(N_a\) 得到同样结论。孔内格点数可以趋于无穷，但不控制固定宏观圆孔。

第二条针对许多不相交小块的整块实际条件热浴。AR30 由原有限能量直接给密度比成本 \(e^{12\beta_c|A|}\)，没有假定实际平面法是产品法或二维 NN 法。令 \(\gamma=\min(2\Delta-1,2-2\Delta)>0\)。AR33 控制 \(W_a=M_a-Z_a\) 的分块能量，通过 \(L^2\) 收缩，若

\[
 t_ae^{12\beta_ck_a}a^\gamma\to0,
\]

则 AR34 给

\[
 \langle N_a,P_{t_a}^{\mathscr A_a}N_a\rangle
 \longrightarrow R_\Delta(f)>0\qquad(f\ne0).
\]

允许每块 \(k_a\le b\log(1/a)\)、\(b<\gamma/(12\beta_c)\)，每块时钟速率一。**没有证明**增长块的 \(\mathcal E_{\mathscr A_a}(N_a)\to0\)：直接比较会遭遇未支付的 \(e^{12\beta_ck_a}\varepsilon_a^2\)。这里的时间只是辅助平面平衡重采样时间。

## 3. 明确保留的失败候选与缺口

- 删点后忽略共同 signed 场会更换问题；只有注明的 DSS 上界才能移去它。
- 有孔核的局部弱极限本身不能推出完整连接极限；AR19 专门支付此步，但没有产生宏观幂次逃逸估计。
- 孔磁化势尚未被 Newton 容量、电阻网络或已证表面指数控制。面积上界对 \(O(a^{-2})\) 点的固定宏观孔不闭合。
- 一次大孔稳定性不能对许多孔直接相加为谱估计；已支付的增长块窗口只来自明确的指数面积成本。
- 正穿孔二点容量与正非线性余量，尚不推出原 bulk connected 四点的严格极限下界。仍缺四源连通转移与防止宏观碎裂/抵消的估计。
- 集体小孔稳定性仍可属于微观慢信息，尚未逼近为固定有限 smooth trace 的固定函数。旧 NC 的 Gaussian 分支量词不能扩展到随 \(a\) 改变的 decoder。

本稿不排除 Gaussian 分支，更不解决全实网格固定纯幂归一化、全部 Schwartz 混合矩、完整 OS/clustering、分离点光滑或完整 Möbius/SCT 协变。下一步具体对象是 AR26 的真实孔磁化势、AR23 的孔口归一化簇质量及 AR25 的屏蔽后簇电荷；不把所需加强写成已成立的通用可观测性假设。

## 4. 本地完整阅读账本

以下文件均为本分支实际完整读取，且均为 CR 0。本表不新增未读取祖先的审查票。

| 文件 | 字节 / LF | SHA-256 | Git blob SHA-1 |
|---|---|---|---|
| /tmp/ising337-batch012-current-AGENTS.md | 817 / 30 | 49ff520dbef71839bf31dc590e8e94e1795d5ef27eb247341e09a6d159f16e25 | 0f0b092d419aeb62b1cccce22a8c66929b38e05a |
| ENTRY.md | 5979 / 67 | 0f48c60de105a45a31f733a54a65ca5700bff9055fb0b71f6dab12701e1a1ce8 | 347462557b94dbc2fe74460f361b75fd25f2c179 |
| input/problem.md | 2354 / 18 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 | 30a1064c0386821a8a3653fa52eb0e8791b92a76 |
| input/README.md | 1567 / 19 | 3fd0386de280cd236b310f326a26727039022d01bfb79aaa0a317d03d51ae76d | 02994cf624af7409a69c93abdee6c6632034bc06 |
| work/surface-influence.md | 25961 / 322 | cfd136a6ccbb2139cb4f11c1e441de726d205e89eef0512a1da185874e17794b | 7be21d4a949b699b20478e2002b7da42b05fa3c2 |
| work/review-surface-influence.md | 10949 / 155 | a2f521b92aed8f3e168e70d1bcad0ac498f12e16a5dfc40585353996633954e0 | 5c73c79851172bd94b9c7669234adc48bd81302b |
| msg/review-surface-influence.md | 3283 / 39 | d48f2f9afec927f63d1d5f1b774c972854636d4237984c565b925f38280a8cf1 | 2a727ff8eb40a8835605a2b02ec1cbb1f9f763b6 |
| work/nonlinear-channel.md | 33012 / 634 | b1900b8670f9261e2fb0ab09d4a1435ea88205d2767199b35debb97e78b136f7 | 835dfc13605f2354484e61d7594826e51b418dac |
| work/review-nonlinear-channel.md | 25210 / 352 | 7ac1d87e5405676fe96bef4b734ec73a9a04007fe455423eb7dce8c454851091 | edd32c7f6ef1a8af0e22f2321dc1fcbccc385696 |
| msg/review-nonlinear-channel.md | 12624 / 156 | ee2ccb318507f12d02346931599a55b931ed1a148fc874256b8c00a591dc56d8 | 8b63f6ff5521146a4635f83bee08984698a67069 |

SI 全文及完整 review 的采用范围：原临界 plus 磁化消失、signed DSS 边界比较、原无限半空间核/条件独立、H2 下 bulk 幂包络与离面源 SI17、实际逐点全差 SI1。NC 全文及完整 review 的采用范围：全部平面单自旋闭线性投影、\(R_\Delta(f)>0\)、显式 \(Z_a\) 与无速率 \(\varepsilon_a\to0\)、闭投影形式、Gaussian 分支固定 smooth trace 与固定测试函数的准确量词。没有重新审查 LS/BS/IF 的全部祖先。

首次组合读取误试仓库根 input/problem.md 与 input/README.md，路径不存在；随即改为 own prefix 的正确路径并全文读取。首次 SI 大输出截断，可见前段覆盖至 LF239 之后，随后补读 LF240--322，最终全覆盖，不把截断回执计为全文阅读。NC 正文分 LF1--180、181--380、381--634 读完，NC review 分 LF1--180、181--352 读完。其余上述短文件全文读取。没有读取 AGENTS2。

## 5. 外部原始来源与精确阅读范围

### CMR

L. Chayes, J. Machta, O. Redner, *Graphical Representations for Ising Systems in External Fields*, Journal of Statistical Physics **93**, 17--32 (1998)。

- 原作者 PDF：<https://www.math.ucla.edu/~lchayes/lchayes_website_folder/old_publications_folder/cmr_ising.pdf>。
- 实际读取原 PDF renderer 全部文本 LF0--506，含 light-blue 建图、Theorem 2/3 与证明。
- 网页 screenshot 返回文字占位，未冒充图像阅读。随后下载原 PDF，Poppler 渲染 PDF pp.11--14，实际查看对应**印刷 pp.27--30** 四页原图；完整核清 Theorem 2、证明、p.28 相关函数 remark，以及 Theorem 3 至式 (21) 的全部证明。
- 来源缓存 /tmp/ising337-batch012-cmr_ising.pdf，806356 字节，SHA-256 5fd8cb1fb07d661509a0f88bec874896cca6f75a8d8bbb08f5de0144fb335819，blob 8c3aa520bdc43575af84bf4b557906306f04b819。二进制 PDF 换行字节数不作为阅读范围。
- 四张实际原图：/tmp/ising337-batch012-cmr-page-11.png 至 -14.png。

**来源自身归一化风险：** CMR 印刷 p.28 的 remark 原图写 “half the probability”，但其前面副本代数对 \(\pm1\) 自旋给 covariance 等于 light-blue connection probability 的二倍。正文 AR18 逐步重建、对角 \(x=y\) 与原 NN 三点链均解析核清，采用系数 **2**。不要将有向出盒概率等于加减磁化差的 **1/2** 与此协方差 **2** 混淆。root 也已独立读取四页原图并报告核清一致；这不计入作者自己的阅读次数。

形成归属：AR8 整块孔候选、AR12 逐孔回归和 AR16 条件分歧图在搜索 CMR 前独立形成；一般 duplication 不主张新颖性。AR19 后来的有向 no-escape 比较受 CMR Theorem 3 启发，在原有孔 signed 场模型中完整重建并支付统一临界出盒界。

### DSS 与临界连续性

J. Ding, J. Song, R. Sun, *A New Correlation Inequality for Ising Models with External Fields*，原 PDF <https://arxiv.org/pdf/2107.09243>，本次实际版本 v3，2022-03-28。

新鲜核读有限图/外场规范、Theorem 1.1、Corollary 1.3、Remarks 1.2/1.4（renderer LF38--141）；工具输出还实际读至 LF406，含后续引言与 §2 开头。**未**新读完整双归纳证明；完整定理的采用范围由已全文读取的 SI 及正式独审绑定。本稿新证明的是任意孔图的延拓、实际无限连接和孔势上界。

Aizenman--Duminil-Copin--Sidoravicius 的原模型临界连续性按已完整读过的 SI 与正式独审继承，本分支没有重新读其完整随机流证明，没有新增来源审查票。

## 6. 执行、校准及排版记录

**数学程序 0；旧 checker 重跑 0；模拟 0。** 没有创建 check/aperture_response.py 或 .json。三点链配分函数、连接概率因子二、有限产品参考比较和各个 \(a\) 幂次均解析核查。没有额外数值门槛，也没有用小模型计算支持无限尺度结论。

全部 Python 均采用授权命令：

    uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python

实际 runtime 为 Python 3.12.14。至本交接冻结，Python 调用合计 **3 次**：一次纯文本作者排版修复；两次只读元数据/文本结构检查。没有数学程序执行，没有创建持久 Python 源文件；旧 bytecode 保留。

初次正文 patch 的普通 JavaScript 字符串吞掉部分行内数学定界符反斜杠。一次受限 Python 文本修复补齐 196 对行内定界符，并修复 AR3/AR6 的漏斜杠及明确孔集非自适应量词。随后全文回读，使用 raw patch 精确修复剩余簇质量定义、AR37 的 qquad、两个多余斜杠闭符、AR5 的 tag 位置和三点域花括号等。最新正文结构检查为 display 48 对、inline 204 对，裸 quad / qquad 与多余双反斜杠闭符均为 0，异常控制字符为空。这些仅核排版，不充当数学审查。

交接首次写入工具调用因模板字符串分隔冲突，在 JavaScript 解析阶段失败，未执行 patch、未写文件；随后改用无分隔冲突文本完成。此失败不涉及 Python 或数学执行。

原始来源工具调用为 5 次：搜索一次、CMR open 一次、CMR open 加 screenshot 一次、screenshot 诊断一次、DSS open 一次。CMR 原 PDF 下载 1 次成功；Poppler 渲染调用 1 次，生成 4 页；4 页均实际看图。读取 PDF skill 的源阅读工作流，没有创建用户 PDF 成品。网页 screenshot 文字占位不计图像验证。

正文在最终小 patch 前已按 LF1--160、161--320、321--448 完整回读；最终 patch 后又回读 LF1--130 与 LF230--448，覆盖全部改动。本交接写入后全文回读，再执行最终只读身份核对。

## 7. 审查交接

root 没有提供本稿证明公式，没有参与 AR 命题形成。其形成期间安排、进度询问和最后定界符/量词编辑意见，不构成数学形成贡献。作者请求 root 以非贡献者完整审查；截至本交接形成，root 已报告完成一轮全文数学重建与 CMR 原图核对，但正式 review 须绑定本交接的最终正文身份，本文件不替代 review。

优先核清：AR7 移去 signed 场之后才添边；AR19 有向出盒单调性及不同系数；AR21 完整连接极限；AR23 对无限孔但有限簇的合法归一化；AR29 有正底场时单点 tilt 的分母；AR30 实际孔边缘法的条件 odds；AR34 以收缩绕开无速率 \(\varepsilon_a\)。没有请求无具体风险的旧数值重跑。

本主稿与交接冻结后，作者可按 root 后续安排独立审查其他已冻结分支；冻结前未阅读或参与 thermal-score 的证明形成。
