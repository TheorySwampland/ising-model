# 检查说明

本目录保存与证明中具体代数风险对应的精确检查。所有脚本只使用 Python 标准库；使用仓库规定的 `uv run` 执行。

在本单元目录运行：

```bash
uv run python check/even_fusion.py
uv run python check/scale_transfer.py
uv run python check/contact_normalization.py
uv run python check/shared_boundary.py
uv run python check/even_response.py
uv run python check/reflection_deficit.py
uv run python check/boundary_quadratic.py
```

| 脚本 | 验证对象 | 保存结果 |
| --- | --- | --- |
| even_fusion.py | 两个多项式恒等式；120 个有限图；48 个尖锐四环；15 个细分矩形；3 个随机流支撑实例；96 个非负场图与 3 个强场尖锐例 | even_fusion_result.json |
| scale_transfer.py | 24,010 个源点比较、22,834 个有定义的归一化比较、24,010 个相关函数种子比较；链相遇和二阶矩；星图反例；另以不同枚举实现独立复核 48 个融合图与 3 个矩形 | scale-transfer-result.json |
| contact_normalization.py | 4 个平移不变有限周期模型中 4,514 个四元组；端点原子、接触求和及重合点等号；四块见证系数 | contact_normalization_result.json |
| shared_boundary.py | 5 组有理耦合；独立计算四自旋真条件二阶矩、六自旋普通复制值、负边界校准后的完整边缘与复制值；含严格反例及零参数等号 | shared_boundary_result.json |
| even_response.py | 144 个一般图、36 个真实反射图、五点混号链、两独立边与 4 个独立多块例；实际边界分组、准确损失分解、平方三角界与反射恒等式 | even_response_result.json |
| reflection_deficit.py | 5 个完整矩形负主子式；6 个带符号秩一公式；5 个连通边界链；20 个正锥反射化实例 | reflection_deficit_result.json |
| boundary_quadratic.py | 64 组路径系数；18 组双端树；9 组有序树；54 组可消元环图；6 组复制倾斜；9 组匹配因子；有符号反例 | boundary_quadratic_result.json |

边耦合通过有理 `tanh K` 指定，自旋权重以 `1+tanh(K) sigma_x sigma_y` 表示。除展示用小数外，判定都用整数、多项式或有理数。Harnack 与插边定理各有独立于其随机流/重加权证明的自旋枚举检验；它们对所有图的结论仍由证明给出。

`batch-1-manifest.json`、`batch-2-manifest.json`、`batch-3-manifest.json`、`batch-4-manifest.json` 与 `batch-5-manifest.json` 记录相应自然研究批次的文件 SHA-256 和校验范围。它们是特定批次快照，后续状态文档可继续演进。固定窗口的量词反例与偶 Markov 实现另外有完整代数推导及独立复核，见 [review-annulus-transfer.md](../work/review-annulus-transfer.md)。

第三批的块方差、全矩、Schwinger 正则性与 Hilbert 空间紧性由所附解析证明及独立复核核验，没有新增不能解决具体风险的枚举测试。其非零子序列构造没有被扩大为题面固定纯幂的全序列极限或共形定理。有限检查不作无穷尺度认证。

第四批的五个主题分别有完整解析证明与独立复核：共同实际尺度的跨块相关、所有 Schwartz 聚类、精确尺度轨道、二点核和接触预算、真实偶边界响应。谱的正二次对象、位移测度的体积因子、固定支持与增长条件域的次序、Gram 比较的方向，以及单个 tangent 与全协方差唯一的不同指数范围都在复核中逐项检查。

新增 `even_response.py` 精确检查的是 186 个有限模型中的已证恒等式与不等式。结果中的 `unproved_candidates` 另列一般区域两项强化的有限观察；没有把未出现违例当作定理。指数尾积分、临界磁化输入、无限半空间核与任意尺度结论不由该脚本认证。独立复核另用链的边变量重建显式例子，无需再次运行相同枚举器。

第五批的四个主题分别有完整主证明与独立复核：原生反射谱和离零二点光滑性、偶阶 Schwinger 正测度和无奇异接触的第四缺陷、固定正半空间非高斯判据、实际边界的双端消元与复制代价。谱的 shifted Hankel 指标、对角偶截面、先物理格点极限再差商极限、Wick 测度张量的标签分离、开集 Portmanteau 方向、固定探针的紧集量词都由解析审查核验。

本批两个新检查均已通过。边界检查由独立审查者重跑，结果字节完全复现；另实际枚举一个七自旋副本图，逐边界核准倾斜密度。反射检查的完整 \(3\times4\) 矩形在 \(\tanh K=1/2\) 处另由直接 Fraction 自旋求和独立重建，与作者 Walsh 算法得到相同的三个矩阵条目和负行列式。相应图与数值保存在 [边界复核](../work/review-boundary-quadratic.md) 和 [反射复核](../work/review-reflection-deficit.md)。

boundary_quadratic_result.json 的 196 个双边界有环观察与上述已证检查分开，其中 64 个不属于已证消元类别。零违例仅是有限观察，没有证明任意两边界图的比较。真实三维立方体的表面积指数下界、连续场紧性、四点密度、固定 \(h_*\) 判据及任何严格临界振幅不由这些枚举认证。

第五批没有重跑前四批已经闭合的旧检查。批次快照记录当前证明、来源固定版本、独立审查与文件哈希，排除生成的缓存文件；后续状态文档可以继续演进。


第六批全部新增结论由解析证明和独立复核核验：

| 主题 | 主稿/重构 | 独立审查 |
| --- | --- | --- |
| 原生谱锥、连续旋转、全部分离点解析 | rotation-audit.md；固定提交 peer 三稿逐步重构 | 非作者完整重构后由根任务全文复核，关键步骤记录在该稿 |
| Gaussian 配对接触与正则协方差正定性 | contact-removal.md | review-contact-removal.md |
| 预定正几何与紧支撑检测 | compact-detector.md | review-compact-detector.md |
| 有限平滑包、signed response、广义 Gram | smooth-packet.md | review-smooth-packet.md |
| 实际 overlap 随机域 Gibbs 唯一性 | critical-deficit.md | review-critical-deficit.md |

本批检验重点包括双侧 Cauchy 延拓、投影 ties 的解析传播、插入算子域与尾常数、准确接触层、薄平面带 L1 控制、全局 Q4 接口、limsup/liminf 量词、共同 s/δ 的响应消去和随机域极限顺序。原计划没有新有限计算；提交前发现 literal ADC 全阶上界的具体冲突后，新增下面两项必要的精确失败核算。没有重跑旧测试；书面无限估计仍由解析论证核验。

[batch-6-manifest.json](batch-6-manifest.json) 记录所有当前研究文件的 SHA-256 与 Git blob（快照自身除外）、固定 peer 和文献版本、复核范围及本地链接检查。状态页在本批更新原有旋转/高点未解说明，历史日志仍保留当时结论；相关旧主稿增加后继指针。实际严格临界四点、固定纯幂归一化和完整共形极限仍未认证。


提交前纠错记录：[gaussian_detection_repair.json](gaussian_detection_repair.json) 精确核准十个重复公平自旋的 \(944>630\)，以及有限正耦合十点路径的 \(199139/256>630\) 下界。该检查直接否定此前采用的 arbitrary-finite-graph literal ADC (6.44) 上界。旧第五批 manifest 和 review 保留为历史快照，不能继续据其将此上界视为已证；review 入口已有明确撤回说明。

替代证明见 [gaussian-detection-repair.md](../work/gaussian-detection-repair.md) 和 [独立复核](../work/review-gaussian-detection-repair.md)：weighted Lee–Yang、bounded-source genus-zero 乘积、occupancy 并集界、Gaussian spectator 的 scalar 全阶估计、正 Schwartz 包络及实际极限次序。第四为零 iff Gaussian 和本批检测结论通过这条正确链恢复。旋转、接触及实际 overlap 的主体依赖另作了范围审查。
