# TG 独立审查交接

Unit Ising 3.3.7，batch010。2026-10-09 UTC。审查者 deletion_prediction010。

**裁定：PASS；没有要求作者修改。** 完整独立重建保存在 work/review-thermal-geometry.md。通过的是冻结 TG-A/B/C/D 及明确有限范围内的 Fisher 身份、边界三角式与条件场接口；完整原题仍 OPEN。

## 1. 冻结审查正文

| 文件 | bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| work/review-thermal-geometry.md | 13067 / 226 / 0 | 6226eb8b27055409eb45158a4f8a20c707eeb3c8471c00a8671e6da2d46ce452 | ebf35c6f7f7a96f9bc0d9be23a2b27a02e1cc1fe |

正文已全文回读；随后只作两个审查正文自身的明晰化编辑：注明对角化的标准 Gaussian 变量、把线性源求和明确连到配对证明。编辑未改变作者主稿或任何数学结论。本交接自身身份由最终外部冻结回执与 root 收到的消息保存，不作自哈希。

## 2. 被审作者包身份

| 文件 | bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| work/thermal-geometry.md | 25565 / 425 / 0 | 49603eba88b1edb5fd940c194dc008e0278b50793bbbc7ad81aba12b8e744bb4 | cad1cff7bacbfdcd507762a877721fff029dbc47 |
| msg/thermal-geometry.md | 9781 / 143 / 0 | 7e082a541226d6693412bbf2925ed565af570fdbff40041cb9a0ec2cefbbb8b3 | c7c77eaa8b6cc8c590669b79394ace35d6098448 |
| check/thermal_geometry.py | 15056 / 441 / 0 | 3b6b55f3b64582c52e8e8dd8ca36b1531f16c443d727ce8151caa2c006c5845a | 8386524a75f3eb3f896feba4eac5fa274e74de36 |
| check/thermal_geometry.json | 17751 / 842 / 0 | 96a9b7615c2e205a162cb8d2824b4de375ecd33adea8c3d158ec25bed0666fa4 | c9dd10a05ebc8b0e15a60003d6e8cb384825c359 |

四件均全文读完。实际身份在 2026-10-09T12:46:51.729564+00:00 核算并保存于 /tmp/deletion010-thermal-review-input-identities.json。没有编辑这四件文件。

## 3. 独立性及逐项结论

审查者未参与 TG 核心形成；没有向作者提供行列式证明、温度预算或审查前的修补。root 的 TW 应用由本审查者另审，两份记录不能重复计算为同一命题的两张独立票。本审查也不因为 TG 作者另外审查 DP 而降低证明标准。

已独立重建：

1. 固定总流的带标签交换及连通并集界；重复顶点由自旋平方与完整配对子族降阶处理。
2. \(R\) 逐项非负时能量各次幂的单项式系数正性。\(R,K\) 可不定，不要求二次型逐配置非负。
3. \(sb<1\) 支付 Gaussian 绝对指数级数；保留全部负特征值。两端均值完全相等，中心化后的常数为 \(T/4\)。
4. 正向 \(\chi^2(\mu_s\Vert\mu_0)\) 必须取两倍倾斜；Hellinger 按 \(H^2=1-\mathrm{affinity}\) 记，常数 \(1/8\) 及 TV 常数均正确。
5. 带符号源使用共同正包络与高矩展开，方差误差 \(\sqrt2\,\epsilon\)、四阶误差 \(\sqrt{105}\,\epsilon\)，再支付重新标准化。
6. 原最近邻自由盒的 \(b\le474C_{\rm IR}L^2\)、\(T\le51516C_{\rm IR}^2L^4\) 与 \(103032\) 指数系数；终点可以在 \(\beta_c\) 上侧。
7. 有限 Fisher 评分、平方根密度长度的 \(1/(2\sqrt2)\)、真实无限态的边界三角式及热浴并集界。
8. 仅以半正定代替逐项非负的两自旋反例、单边负特征值和 rank-one 发散端点均手工核定。

正文给出完整推导，不只列结论。

## 4. 来源的准确读取范围

本次任务开头已完整读 repo AGENTS.md、unit ENTRY.md、input/problem.md、input/README.md。没有读 AGENTS2。目标身份与作者交接所列相同。

Gaussian 配对的本 unit 旧来源只读取：

| 文件 | 实际范围 | 完整文件 SHA256 / blob |
|---|---|---|
| work/gaussian-wells.md | 第 6 节 LF393–470 完整 | 459be61e0e2f40f336b33d3c2c27769931d805f5c7c00ab7c66a3927a2c9f71f / 7c07936884c3886826403f28cd5f2f535b5981fd |
| msg/review-gaussian-wells.md | 第 5 节 LF143–183 完整 | bb7a5a6cdaa4d1805aca61851c1ac58ab1e0b72111415f511c71e05d432e334e / 13d8598daf0bb4cee40c4475c28afe0da84b30fd |

没有借用这两件未读部分的相稳定性结论，没有重新认证其全部祖先。TG 的配对证明在本次正文内已独立完整重建。

直接网页来源：

- Duminil-Copin–Panis，https://arxiv.org/html/2404.05700v2 ：实际核对版本、模型定义、原自由态及 (1.6) 上下文；仅采用经典原最近邻临界红外点态界。检索回执 turn381view0，实际所用行 33–65。
- Crooks，https://arxiv.org/html/0706.0559v2 ：§II (1)–(12) 全部相关文本，回执 turn382view0，行 44–101；只给 Fisher/热力学长度的标准归属，正文直接重证所用有限身份。
- ADC v4 与 peer 339 的 sliding-IR/内立方体 MMS 推导在 TW 审查内完整核对，也独立支持本稿所用点态上界；实际范围见 msg/review-thermal-window.md。

Hsu–Kakade–Zhang、Adamczak 等仅是作者的背景/弃用记录，本审查没有重新读取或采用其定理。径向主稿也不是本审查证明的前提。TG 作者形成后发现与 peer FT/TS 重复的候选只作归属说明，本审查没有以其消息或未读祖先作为数学依据。

## 5. 程序与执行回执

审查者没有数学执行，也没有重跑任何旧程序。只全文读新 checker 和 JSON，核对源码哈希、输入模型、计算路线与实际覆盖范围。

归档记录是一次新运行：Python 3.12.14，2026-10-09T12:42:08.156844+00:00 至 12:42:08.343575+00:00，六个有限例，2038 项 exact assertions，PASS。源码 SHA256 在回执中与当前文件一致。

所核新运行覆盖真实有限 NN 自旋律的能量矩、Gaussian trace/Wick 两种计算、正向似然、双温度 \(\chi^2\)、半温度亲和度平方、有理数距离上界、负特征值及外范围反例。weighted/diagonal 与零插入的似然明确未检查。程序并不检查无限态、原临界指数或全部 Schwartz 场；TG-C 一般命题与边界命题由本次解析审查负责。

作者的首次 apply_patch 被整体拒绝而未写文件这一编辑失败已如实留在作者交接。本审查不把作者归档回执说成本人的独立重跑；也没有新数学程序失败。审查正文的校准已足够，无具体残余风险要求增加测试。

## 6. 下游采用及未解决内容

可直接采用的是有限原图的上侧配置似然和源矩预算。不能无条件采用固定上侧温度先取无限体积的增长源结论，不能对 \(g\le F\) 任意微分，也不能把 \(R\ge0\) 逐项条件换成半正定。

原题固定纯幂、非 Gaussian 幅度、完整 OS/聚类、强 \(\mathcal S'\) 全序列极限及 Möbius 协变仍待新输入。TW 另行支付其临界边界和全场尾部成本。
