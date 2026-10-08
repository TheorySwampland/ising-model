# 单自旋 current 归一化：精确复核

本目录保存第63批采用的原作者 checker 和原精确输出。完整证明见 [N1–N12](../../work/one-spin-current-normalizer-audit.md)，独立审核见 [审稿](../../work/review-one-spin-current-normalizer-audit.md)，来源和版本见 [来源说明](../../input/normalizer-source-audit.md)。

一个物理自旋、两个 ghost 平行边，\(h=\frac12\log3\)、\(g=\frac12\log2\)。使用 Fraction 及完整偶/奇生成函数，没有 current 占用截断或参数扫描。原作者执行一次，独审在新目录复制 checker 后执行一次，输出与本目录 exact-output.json 完全相等。

## 重跑

请只把 check-one-spin-exact.py 复制到一个新的临时目录，再从那个目录运行：

~~~bash
uv run --no-project python check-one-spin-exact.py
~~~

程序会把结果写到其自身所在目录的 exact-output.json。将新结果与本目录保存的原 exact-output.json 作字节比较即可。

本目录 frozen.json 是本次发布新建的保护标记，防止误在已发布目录内重写结果。它不是旧作者或审稿冻结文件的复制、替代或新时间戳；两份原冻结完整保留在 [来源档案](../../input/normalizer-intake/source-identities.json)。

数值展示的是特定辅助等式的失败；原 DSS 不等式仍成立，不能据此宣称原定理或整篇论文被否定。
