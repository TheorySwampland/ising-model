# 四点原 Ising 预测能量的固定精确证书

对应[ST正文](../../work/star-prediction-nonsubmodularity.md)及[完整非作者审稿](../../work/review-star-prediction-nonsubmodularity.md)。这是一个固定的零场自由边界4点 star，边权比分别为19、3、3，target为中心 spin，只有16个原自旋配置。程序的 spin 枚举与条件二值公式是两条计算路径，均使用精确有理数；没有参数搜索或 current occupation 截断。

- [原 checker](check-star-exact.py)与冻结作者代码逐字节一致。
- [完整输出](star-exact-output.json)保留16态权重、18个观察原子、四个预测能量及严格正号。
- [独审执行回执](reviewer-execution.json)记录一次在 reviewer 新目录中的实际执行；输出逐字节匹配。
- [作者冻结清单](frozen.json)保存原输入身份，也使 checker 的现有 guard 阻止在此目录原地覆盖。

若需独立复算，请将 checker 单独复制到一个新的临时目录，再在那里运行 `uv run --no-project python -B check-star-exact.py`；读取该目录生成的输出后与本冻结证书比较。这里只存审核时已有的一次 reviewer replay，不重复执行已覆盖的校准。

精确正缺陷为141151/19203800，否定一般预测能量次模性。同例原 conditional hard gain=361/12040，current hit=7/16，故没有反驳较弱的原current命中比较，也不构成均匀临界耦合完整无限态或原共形极限的反例。
