# HG 完整独审：冻结交接与执行账

Unit **Ising 3.3.7**，batch **013**。审查者 **/root/positive_kernel013**，日期 **2026-10-12 UTC**。

**处置：PASS v1。数学、来源适用范围及量词必修修订均为 0。** 完整主稿 HG1–HG40、十节、483 LF 与完整作者交接 147 LF 均已阅读并独立重建；没有只按摘要签票。原题完整目标仍 **OPEN**。

## 1. 审票绑定的最终字节

| 对象 | Bytes / LF / CR | SHA-256 | 普通 Git blob |
| --- | ---: | --- | --- |
| 作者 work/hole-geometry.md | 31811 / 483 / 0 | 4452d2e3cd8227e2710da07b0c9ab3cbaf0420c76fed14cb8b06525fa496df01 | ed8563b115039922e829d9720488f083c2011530 |
| 作者 msg/hole-geometry.md | 12629 / 147 / 0 | 2e4d9f1495de94aab42b66009e1f8274db2276e7e17bcac5d4e9e16841b941e5 | fb152cca244fc7b7323b99593bcb0af3eeb7f735 |
| 本票 work/review-hole-geometry.md | 22723 / 294 / 0 | ca86d6764cead71cf102e0d7d3cd73d02e34d04c3e1df7668f9c940ab76fd82f | 0344a88b4c78f76284793eca94f249e3fd50108e |

审票主稿已经全文回读，未需后续修改。本交接自身身份在最后回执交给 root，避免自指哈希。普通 blob 均使用标准公式 SHA1(“blob ” + 十进制字节数 + NUL + 原始字节)，没有执行 Git 命令。

固定 intake main **63a39a234d604e289221b6c7de66893e6e23f8b2**；own tree **64be9426de70f020347ce52de34104570dd235ef**，294 叶。本次没有重新查询远端，也没有发布。

本审查者未参与 HG 的形成；此前是另一支 PK 的作者。HG 作者包在本审查任务开始时已经冻结。root 只给出任务、身份及需重点核验的问题，没有提供本票推导。PK 不作为 HG 前提，不因本票增加对 PK 的自审。

## 2. 已核结论与限定

**无 H2 的结构。** 正场孔势的 GHS 递减增量成立；两孔势的精确分母为 \(1+t^2S_H(r)\)。删去其他全部平面点的比较核是
\[
 \Xi(r)=\tanh\!\left(\beta_c\mathbf1_{|r|_1=1}
          +2\operatorname{arctanh}[t^2S_H(r)]\right).
\]
上下半空间因子必须平方，直接平面边只在最近邻存在。signed 共同钉场通过有限 DSS 移去，再由 AP 的统一核极限识别原条件法，得到实际单点 TV 影响不超过 \(\Xi\)。

若
\(\rho(A)=\sup_{i\in A}\sum_{j\in A\setminus\{i\}}\Xi(j-i)<1\)，
有限条件随机扫描热浴的振幅耦合和谱分解给
\[
 e_A(Y)\le\frac1{1-\rho(A)}\sum_{i\in A}e_{\{i\}}(Y).
\]
时钟规范是每点速率一；常数不含额外孔数。右侧是原平面法下的全其余平面条件单孔成本。

对任何确定无限孔及有限穷竭，先固定剩余平面，用唯一 Gibbs 核推出孔尾平凡，再作反向鞅和 \(L^2\) 收缩，得到 \(Q_{A_n}Y\to Q_AY\)。这将同一行和比较支付到无限孔，不需要 H2 或网格一致的鞅速率。

**H2 下的尺度。** SI 的原态平均单孔增益给 HG24；对 \(N_a=M_a-L_a\)，先用 \(\|L_a-Z_a\|_2=\varepsilon_a\to0\) 作投影收缩，得到 HG25。误差不乘孔数、谱隙因子或负网格幂。

| 几何 | 容量 \(e_A(M_a)\) | 非线性孔损失 \(\|(I-Q_A)N_a\|_2\) |
| --- | --- | --- |
| 固定宏观方块内，\(\ell_a=\lceil La^{-(1-\Delta)}\rceil\) 的方格阵列 | \(O(a)\) | \(\varepsilon_a+O(a^{1/2}+a^{2-2\Delta})\) |
| 整条无限线，固定足够大间距 \(\ell\) | \(O(a^{2\Delta})\) | \(\varepsilon_a+O(a^\Delta+a^{3/2-\Delta})\) |
| 固定最小间距与统一计数增长 \(C_0(1+r/\ell)^s\)，\(s<2\Delta\)，满足 HG35 | \(O(a^{2\Delta+1-s})\) | \(\varepsilon_a+O(a^{\Delta+1/2-s/2}+a^{2-\Delta-s/2})\) |

第一行同时包含 \(\asymp a^{-2\Delta}\) 个孔，行和中的间距常数为 \(L^{-2}\)。第二行实际擦除整条无限集合，不只处理每个固定窗口。第三行同时要求所有中心、所有半径的计数界。所有常数保留固定几何参数依赖，所有尺度结论针对全部充分小实 \(a\)，没有子列替换。

**失败机制。** 原诱导六点自由梯子的实际 \(M=b_\beta(\tau_1+\tau_2)\) 给
\[
 e_{\{1,2\}}(M)-e_{\{1\}}(M)-e_{\{2\}}(M)
 =2b_\beta^2r_\beta(1+r_\beta)>0.
\]
这否定由正场势次模性直接推出预测容量次模的通用推论。其容量比恰为 \((1-r_\beta)^{-1}\)，核清谱隙常数可以取等。本票还解析交叉算出 \(r_\beta=\tanh(\beta+2\operatorname{arctanh}[(\tanh\beta)^3])\)，未运行任何枚举。该有限域不是原无限临界命题的反例。

仍未支付连片宏观孔、真实自由表面可和性、固定 smooth trace 对具体余量的逼近或 connected 四点非退化。bulk 包络的二维和发散不证明实际 \(\sum\Xi\) 发散。原题的模型、\(c,\Delta\) 的存在结论、全实网格场法则、全部 Schwartz 混合矩、非 Gaussian、完整 OS/clustering、分离点光滑及全部有限像 Möbius/SCT 标准未改窄。

## 3. 本次新读的完整仓库来源

| 来源 | Bytes / LF / CR | SHA-256 | 普通 blob |
| --- | ---: | --- | --- |
| work/aperture-response.md | 32384 / 448 / 0 | 26cf8ceaf01961fc95b5e28c2ba08f720e3931e455fbe578fd98b6ab3e07331a | f543fe7e8768325c8f50864c4f9aa7ed6dd97078 |
| work/review-aperture-response.md | 15849 / 193 / 0 | a87fe94847d4c503819351c50810b4a13324818cdc978a73ec73656098777b1e | ff0a926879b1c34f1db86f918ddd685b1a976a09 |
| work/surface-influence.md | 25961 / 322 / 0 | cfd136a6ccbb2139cb4f11c1e441de726d205e89eef0512a1da185874e17794b | 7be21d4a949b699b20478e2002b7da42b05fa3c2 |
| work/review-surface-influence.md | 10949 / 155 / 0 | a2f521b92aed8f3e168e70d1bcad0ac498f12e16a5dfc40585353996633954e0 | 5c73c79851172bd94b9c7669234adc48bd81302b |
| work/nonlinear-channel.md | 33012 / 634 / 0 | b1900b8670f9261e2fb0ab09d4a1435ea88205d2767199b35debb97e78b136f7 | 835dfc13605f2354484e61d7594826e51b418dac |
| work/review-nonlinear-channel.md | 25210 / 352 / 0 | 7ac1d87e5405676fe96bef4b734ec73a9a04007fe455423eb7dce8c454851091 | edd32c7f6ef1a8af0e22f2321dc1fcbccc385696 |

AP 主稿初次显示中段有截断，随后 LF280–390 补齐；AP review 全文可见。SI 的首轮合并工具结果有一项整体未显示，本票未把它算成完整阅读；之后正文 LF1–170、171–322 与单独的 review 全文补足。NC 正文 LF1–317、318–634 与 review 全文均实际读完。

具体采用：AP AR1/AR7 的任意孔条件核、AR8 的实际响应、AR26–AR27 的正孔势上界、AR5/AR36 的 LS/NC 接口；SI4、SI22、SI26–SI27；NC1–NC5 的 \(L_a,N_a,Z_a,p_f,\varepsilon_a\) 定义及其完整原对象。AP 的 CMR 图形表示与 NC 两个有限模型随正文完整读过，但不是 HG 证明前提，不为其祖先新授票。

## 4. 旧阅读与本次只读身份核对

下列原证明/审查在本审查者此前 PK 任务已全文阅读。HG 任务没有再全文读取它们，仅重算身份确认仍是同一旧读取对象；本票按上节 AP/NC/SI 的明确入口采用对应既有结果。

| 旧读取来源 | Bytes / LF / CR | SHA-256 | 普通 blob |
| --- | ---: | --- | --- |
| work/boundary-screening.md | 28267 / 359 / 0 | 2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2 | 3add37a3caf73287c6cd0a1f293e3382412204d6 |
| work/review-boundary-screening.md | 9796 / 107 / 0 | 1187d324829da4922f114a13f3980483a10e531b59a3fdbaa8d9e9621c581aff | ab372cbba364da1d1064ab5fc91ca874175e9196 |
| work/linear-screening.md | 26713 / 483 / 0 | 9aa370fcbf174892058b41223413fcf587b4ffeffb76ef80769e2ac2efd562c5 | 9dbe56fbf0fde5fbff8b3551bb11c09a4d7d6f53 |
| work/review-linear-screening.md | 19940 / 325 / 0 | 5c497a86ebe5909e8f027897d638d3b5b0f834e09ea7b5203e7441649b174eca | 4a8fdb22872e26d593208c3f983fbf2d0e1bc1c4 |
| work/information-flow.md | 12473 / 159 / 0 | 6297624f8f8a45a6cef0ebcf642ee2eb132f8da2e3ed48fae54f75de584361ae | aa38b75deb4bfb22ef40f08631ab311bac009acb |

PK 阶段还全文读过 RO 和 RO review，其阅读账保留在 PK 交接；HG 不采用其恢复障碍定理，没有在此重读或新增票。PK 作者包与 root 的 PK 审票本次只做冻结保护的元数据读取，不冒充本票新读的证明来源。

## 5. 规则与题面：旧已读，本次又全文复读

| 来源 | Bytes / LF / CR | SHA-256 | 普通 blob |
| --- | ---: | --- | --- |
| 本地 AGENTS.md | 998 / 31 / 0 | 800d88d9bd8e3b3763e1a6ab16c66efe6aec7b87a923f0382622a5b39a8b0f43 | 7420ad91d0284bae8b03d6ade14b414c04de92a6 |
| 远端 JSON 中 AGENTS.md 内容 | 817 / 30 / 0 | 49ff520dbef71839bf31dc590e8e94e1795d5ef27eb247341e09a6d159f16e25 | 0f0b092d419aeb62b1cccce22a8c66929b38e05a |
| ENTRY.md | 5979 / 67 / 0 | 0f48c60de105a45a31f733a54a65ca5700bff9055fb0b71f6dab12701e1a1ce8 | 347462557b94dbc2fe74460f361b75fd25f2c179 |
| input/problem.md | 2354 / 18 / 0 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 | 30a1064c0386821a8a3653fa52eb0e8791b92a76 |
| input/README.md | 1567 / 19 / 0 | 3fd0386de280cd236b310f326a26727039022d01bfb79aaa0a317d03d51ae76d | 02994cf624af7409a69c93abdee6c6632034bc06 |
| /tmp/ising337-batch013-inputs.json | 12507 / 34 / 0 | 8aaa93e40edc457df629a5bbcc75938ad403dbf15e7327218c4722fb6d5bc722 | d5f07526013f410907e612e1aff06131b60ee61f |

远端 JSON 的四个 content 逐项按 UTF-8 重算普通 blob，全部与其中声明的 sha 相符；除 guide 措辞版本外，三份 unit 输入与本地逐字节相同。两份 guide 都没有修改；AGENTS2 没有读取。

## 6. 本次实际读取的原始文献

**DSS：** Ding–Song–Sun，[arXiv:2107.09243v3 原 PDF](https://arxiv.org/pdf/2107.09243)。新读模型与场规范、Theorem 1.1、Corollary 1.3、Remarks 1.2/1.4；完整 §2、Lemma 2.1 和 §3 的 Corollary 1.3 两种证明。实际合并覆盖 renderer LF0–1106，包含因工具窗口带出的介绍、Corollary 1.8 证明和 Appendix A 开头；本票不声称全文参考文献或全部附录已读。DSS 没有新下载为本地文件，故没有编造本地原 PDF 的字节身份。

**GHS：** Lebowitz，[作者原 PDF](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf)，CMP 35，87–92 (1974)。renderer LF0–201 全文新读，另实际查看现成的 pp.87–91 五张原页，完整覆盖所用 GHS 证明。原页 (2.1)/(2.10) 的排印不一致已先向 root 报告；按该文自身概率定义恢复归一化后，所用不等式无误，HG 不需修订。

现成 PDF 位于 /tmp/hg013-lebowitz-ghs.pdf：**545349 bytes**，SHA-256 **6a2d4be706b72c7c1a040b27ce95fbc3e65c4fa05cc975909d61801f36e51e20**，普通 blob **71843beba8ed45474f6dd0e95bd4e986db7acb78**。这是作者下载，本审查者只读和重算身份。

| 实际看过的原页图像 | Bytes | SHA-256 | 普通 blob |
| --- | ---: | --- | --- |
| /tmp/hg013-lebowitz-page-1.png，p.87 | 202428 | 2758c946b70aee021372c6fc9579e9921ade39d053d60646bb2c7412f5afe1db | 23a7f46d3978ac05b1773e487c0fa7eae488b086 |
| /tmp/hg013-lebowitz-page-2.png，p.88 | 275762 | c15d719303cb5bba5f802bb86979aa6e75dfc5d418edc1a1848d142df1b67ebe | b31d7221995679211d6b451c1c818f6d83522240 |
| /tmp/hg013-lebowitz-page-3.png，p.89 | 250945 | e5d3f5390675d005e057d6abe92d1674625f514c13bd66f86b768bdc74ec4207 | 2ea0cee4bf3de148f52b0395dfe08d252d60bb89 |
| /tmp/hg013-lebowitz-page-4.png，p.90 | 261227 | a886c43f0edb563dc3ba3b8229f9ea27e6326183f048535bc08f91d12edeec8d | b113c150bbf154496d6116c495679e73ecb3ab31 |
| /tmp/hg013-lebowitz-page-5.png，p.91 | 243986 | b8817d37957c03a94187aafb239c3849af856184c3501ef8837a6847c5a0b3bd | b76f9bc0450e154c5d28e9d8dfa47f0fbfb0550e |

**ADS：** Aizenman–Duminil-Copin–Sidoravicius，[作者原 PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf)。本次新读 renderer LF0–658：模型、C1–C4、Theorem 1.2、§1.4、Corollaries 1.4–1.5 及工具窗口带出的后续开头。采用原三维 NN 临界 plus 磁化消失，没有新审全部 33 页随机流证明，也没有下载新的本地 PDF。

## 7. 本次实际执行账

本账只计 **HG 独审任务开始以后**，不混入此前 PK 的作者研究。

| 类别 | 次数 | 说明 |
| --- | ---: | --- |
| 新数学程序、旧 checker 重跑、模拟、数值校准 | 各 0 | 全部数学检查为解析重建 |
| 只读 exec_command | 17 | 14 次文稿读取，3 次元数据 Python；下列序号逐一对应 |
| Python | 3 | 全部指定 uv/runtime；仅字节、行尾、hash、格式计数 |
| web_run | 6 | 10 次 open，搜索 query 0；全部来源访问成功 |
| view_image | 5 | 读取现成 pp.87–91 图像，均实际查看 |
| 新下载、新 PDF 渲染、网页 screenshot | 各 0 | 没有把其他人的渲染计为自己的执行 |
| apply_patch | 2 | 只新建本票主稿和本交接；没有改作者文件 |
| Git、Forum、外部消息发布 | 各 0 | 仅向 root 作内部审查汇报 |

exec_command 序号：

1. 全文 cat HG 主稿。
2. 全文 cat HG 作者交接。
3. 合并 cat AP 正文与 review；显示中段缺失。
4. 合并 cat SI 正文与 review；编排输出该项未显示，未计作完整阅读。
5. sed AP LF280–390，补足正文缺段。
6. sed SI LF1–170。
7. sed SI LF171–322。
8. 单独 cat SI review 全文。
9. sed NC LF1–317。
10. 单独 cat NC review 全文。
11. sed NC LF318–634。
12. 合并 cat 本地 AGENTS、ENTRY、两份 input、完整固定 intake JSON。
13. 元数据 Python：作者包、全部列明来源、旧读取身份、规则/输入、现成 PDF/图像、PK 冻结保护；核验 HG40 个标签及定界符。没有据此代替证明检查。
14. 全文 cat 本票主稿，完成回读。
15. 元数据 Python：本票主稿冻结身份与定界符。
16. 全文 cat 本交接，完成回读。
17. 最后元数据 Python：两份审查文件的最终身份，复核 HG/PK 冻结保护，交给 root。

三次 Python 均以 uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python 执行。没有数学执行失败。AP/SI 合并输出及一次 DSS/GHS 合并输出的显示缺失，已按上文补读；网页返回成功与“全文已读”明确区分。无 HTTP/工具访问失败、无新下载失败、无写入失败。

第一次来源元数据核对时，HG 主稿恰有 HG1–HG40 共 40 个不同标签，显示定界符 50/50，行内定界符 226/226。本票主稿回读后的显示定界符 25/25、行内 153/153。这些只是格式计数，不是数学测试。

## 8. 冻结保护与最终交接

PK 作者主稿与交接在 HG 审查开始后的元数据核对中分别保持 SHA-256 **19dbc0d738cb83221d864d0d72de4a7b1bb6dbddd0719b392ffcd09feb962548**、**8dba24c630fadf19809406198f635025e9e4f890bbce941b5740ac7717510800**。root 的 PK 审票/交接 SHA-256 分别为 **7c4f71e26eb8f168ba4ef52dad9b94a09379b5a0b415b80953d54b1e4fe3c5db**、**36a5290b674554fdc48c1c630937cb2a9cd45a242a81a9d4fd808c46a709e517**；末次元数据再次保护这四份字节不变。

本次唯一仓库写入是 work/review-hole-geometry.md 和 msg/review-hole-geometry.md。没有修改 HG 作者包、PK 包、旧稿/旧 review、规则、README、source、其他 unit、共享文件或旧缓存。

**最终建议：root 可按本票列明前提采用冻结 HG v1，PASS，无需作者修稿。** 本审查者未参与 HG 形成，完整独审资格与 PK 作者身份分别记录。没有把来源排印注记、元数据检查或完成本票本身称为原题解决；完整原题仍 **OPEN**。
