# 单条源 current 完整正支持分量：新 peer 来源的有限去重

## 判断

在下列确切已读来源中，没有找到已发表的 `S^+=C_a(n_1)`（仅第一条 sourced integer current 的完整 positive-support 分量）版本的 native/full collision 定理，也没有找到该分量原 G 预测能量平均 `<=2delta-delta^2` 的正式结论。

这是对指定 P24、peer 3.3.2 batch71 新主稿和导航的有限判断，不是全仓库或文献优先权声明。未重新搜索 peer 3.3.5 capacity 来源；那部分由 foundation_audit 单独核对。旧 NA 为 odd record 的信息由该 agent 提供，此次不冒称重新读了 NA。

## 固定来源

* P24：commit `fbfd8407420b319049dca8f346adb6244d1c6339`，tree `32a5db89ba7aff65cc780f9dee402ee1b57c8ecd`。
* peer 3.3.2 batch71：commit `359d99043bb3ad67532980c6340bf7f456bea352`，tree `60c50f9765435921f65387b90a2a4e5570054eeb`。

两组来源此前本轮接入已经按固定 tree 完整获取和哈希验证；下表主稿和 P24 两份导航均已全文阅读。本次重定位了定义、公式与边界，另作七个指定文本的定向字符串筛查，见 `targeted-pattern-screen.json`。字符串筛查没有代替语义判断，也没有扩大检索范围。

## 按定义排除相近但不同的结论

| 来源 | 实际定义与关键式号/行 | 为什么不是 S^+ 版本 |
|---|---|---|
| P24 HR `ns-extinction-component-clock.md`，blob `5d28d74fb425c7f056fcde63767651c15899e00b` | HR3–HR4（28–46）是 `(abxy,empty)` 两色 changed-current，sector 使用完整 **positive union**；60–109 的 canonical decorated component 保留两条内部 integer currents，HR6 accepted packing 和 HR8/HR9 边缘为原 `Q_aug` 与 `V_(G\C)/V`。 | “single-source shadow/replay”（92行）表示一对 physical labels 的 source-plus-vacuum NS replay，不表示只抽一条 current。C 并非 `C_a(n1)`。HR72 中“first current / full positive support”只是同一 union component 内的颜色交换，不是新的单色分量定义。 |
| P24 HR12、HR22（129–134、223–247） | 合法 replay capture 上界 `E q<=delta/[tanh²J(1-delta)]`；原响应 selected-query Gaussian clock tail。 | capture 在 replay 的实际残图 H_beta/active pool 上，且为不同法则；不是原 G 上观察 S^+ 的预测能量。 |
| P24 QH `ns-extinction-query-horizon.md`，blob `8f7e27a10a849f86b5114e1ab324b4561f67bd7d` | QH4–QH5、QH10 采用 `Q_aug` complete union 的 containment 与一访；QH19–QH20（185–211）普通 tau 由产生原记录的**同一 sourced-plus-vacuum 两current** complete component 包含。 | 查询寿命可以由更大 union 分量控制，不等于证明单条 current 分量的碰撞或预测上界。 |
| P24 FB `ns-terminal-fragment-budget.md`，blob `da92054148c9065e5cd74b0fa9d2248794f2ebdc` | FB1–FB5 的 C 是实际终态删边图 H_beta 的整个连通分量；FB7/FB9 是 residual capture 与普通 covariance loss 的单预算；FB9c 为固定 `rho_G=wF_G/V` 测试下 `delta>=p E A_beta²`。 | 这里的 C 不是任何 integer-current 支撑分量；fixed test marginal 也不是生成记录的 physical mark 分布。FB13 中 `b_(C_infty)=1` 是残余方差比的保守系数，不是 single-current component factorization 的 crossing 参数 b=1。 |
| peer332 HS `fixed-scale-high-strength-sharpness.md`，blob `25543be43fbbd29d8a17bf9744efb66c078028c9` | HS1–HS3，尤其29–37：有序 pair 权 `w_aw_bG_ab/V`，一条 sourced current 加独立 vacuum，C 是二者完整 positive-union component；HS17 `u=L+d`。 | 全体积 Gaussian observer 的强度端点及该 union 上的阻尼似然恒等式，不给 native/full 碰撞或原 G 观察 S^+ 的预测定理。199行显式排除 native lower information floor 等。 |
| peer332 QH `uniform-high-strength-original-bulk-endpoint.md`，blob `f09fdd467ed6c6d47f227d68d70141f049fb203f` | QH1–QH3，尤其31–38，仍定义 source-plus-vacuum union；QH5/QH18 为同一全体积 Gaussian 观察的统一强度端点；228行保留 component-law/观察范围。 | 未更换为单条 current positive component，也没有 `2delta-delta²` 预测预算。 |

P24 frontier（blob `e82be4febf172bfbde9c7933dc6c4dbcf594613a`）与 output（blob `c27007321d28ffd31329ee22fde9f7d43e4185e0`）完整导航对上述法则和未付项的描述一致，没有另外登记 S^+ 定理。peer332 ENTRY 最新 batch71 段（1–59，blob `a6d4f20eb7737f982ba971e7422bd68e597e3bf4`）亦仍是 full-bulk source-plus-vacuum positive-union 与 native gap 的边界记录。

## 来源 lead 与不应误认的重叠

1. **P21 EJ** `exchangeable-source-shadow-bound.md` 是 HR6、HR8 真实 accepted decorated packing 与单块边缘的直接旧来源；HR明确该包保留两条 currents。若新 S^+ 稿件采用相同一般分量因子分解框架，可保留其机制归属，再单独说明单色组件、跨界零current与外部因子的改变。此次没有新读 EJ，不能声称其中不存在任何更一般抽象命题。
2. **MS/AS** `original-component-mass-spectral-mixture.md`、`all-strength-native-gain-and-mass-resolvent.md` 是 peer332 HS/QH 已采用的 union/full-output 祖先。它们的旧完整记录与观察恒等式可作为来源，不能仅凭“original component”标题认定已经处理 S^+。此次只核对本轮 HS/QH 对它们的确切采用，未重新全文重读祖先。
3. **FB 的 b=1 不同义。** FB13 给无限终态 residual component 取 `b=1`，意思只是 `v_C<=nu_C`。这不能充当新单色 current 支撑因子分解中 crossing 因子为1的旧证明。
4. **同色不是单current。** HR/ES 的“同色 source”指四个插入全部放在第一色，第二条 vacuum current 仍存在且进入 positive union。新稿应明确移除第二色支撑参与的定义变化，避免只换 S 的符号。

此定向核对支持继续把 S^+ 的确切法则和拟议 `2delta-delta²` 上界作为待独立推导对象；它不认证仓库首创，也不替代其完整证明与审稿。

只写本 scratch intake，未修改任何 unit、远端或旧记录。
