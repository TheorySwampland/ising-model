# 检查说明

本目录保存与证明中具体代数风险对应的精确检查。所有脚本只使用 Python 标准库；使用仓库规定的 `uv run` 执行。

在本单元目录运行：

```bash
uv run python check/even_fusion.py
uv run python check/scale_transfer.py
uv run python check/contact_normalization.py
uv run python check/shared_boundary.py
uv run python check/even_response.py
```

| 脚本 | 验证对象 | 保存结果 |
| --- | --- | --- |
| even_fusion.py | 两个多项式恒等式；120 个有限图；48 个尖锐四环；15 个细分矩形；3 个随机流支撑实例；96 个非负场图与 3 个强场尖锐例 | even_fusion_result.json |
| scale_transfer.py | 24,010 个源点比较、22,834 个有定义的归一化比较、24,010 个相关函数种子比较；链相遇和二阶矩；星图反例；另以不同枚举实现独立复核 48 个融合图与 3 个矩形 | scale-transfer-result.json |
| contact_normalization.py | 4 个平移不变有限周期模型中 4,514 个四元组；端点原子、接触求和及重合点等号；四块见证系数 | contact_normalization_result.json |
| shared_boundary.py | 5 组有理耦合；独立计算四自旋真条件二阶矩、六自旋普通复制值、负边界校准后的完整边缘与复制值；含严格反例及零参数等号 | shared_boundary_result.json |
| even_response.py | 144 个一般图、36 个真实反射图、五点混号链、两独立边与 4 个独立多块例；实际边界分组、准确损失分解、平方三角界与反射恒等式 | even_response_result.json |

边耦合通过有理 `tanh K` 指定，自旋权重以 `1+tanh(K) sigma_x sigma_y` 表示。除展示用小数外，判定都用整数、多项式或有理数。Harnack 与插边定理各有独立于其随机流/重加权证明的自旋枚举检验；它们对所有图的结论仍由证明给出。

`batch-1-manifest.json`、`batch-2-manifest.json`、`batch-3-manifest.json` 与 `batch-4-manifest.json` 记录相应自然研究批次的文件 SHA-256 和校验范围。它们是特定批次快照，后续状态文档可继续演进。固定窗口的量词反例与偶 Markov 实现另外有完整代数推导及独立复核，见 [review-annulus-transfer.md](../work/review-annulus-transfer.md)。

第三批的块方差、全矩、Schwinger 正则性与 Hilbert 空间紧性由所附解析证明及独立复核核验，没有新增不能解决具体风险的枚举测试。其非零子序列构造没有被扩大为题面固定纯幂的全序列极限或共形定理。有限检查不作无穷尺度认证。

第四批的五个主题分别有完整解析证明与独立复核：共同实际尺度的跨块相关、所有 Schwartz 聚类、精确尺度轨道、二点核和接触预算、真实偶边界响应。谱的正二次对象、位移测度的体积因子、固定支持与增长条件域的次序、Gram 比较的方向，以及单个 tangent 与全协方差唯一的不同指数范围都在复核中逐项检查。

新增 `even_response.py` 精确检查的是 186 个有限模型中的已证恒等式与不等式。结果中的 `unproved_candidates` 另列一般区域两项强化的有限观察；没有把未出现违例当作定理。指数尾积分、临界磁化输入、无限半空间核与任意尺度结论不由该脚本认证。独立复核另用链的边变量重建显式例子，无需再次运行相同枚举器。
