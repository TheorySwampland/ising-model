# P21 整合结构与范围核查

2026-10-08 UTC；终稿观察时间约 14:47–14:49 UTC。Ising 3.3.1。

**结论：通过本次整合结构／范围核查，包含协调者已落地的两项量词澄清。** 这不是 EJ/SR/SP 的新增独立数学审稿，也不证明原始正捕获均值或 O1–O5。本文作者是 `p21_retention`，为 SR、SP 的作者，并参与 EJ 的局部 trace 接口核查；这些贡献身份不能转换成非作者独审身份。

## 1. 执行与实际阅读边界

本人只读 repository，未运行整合脚本，未修改任何 unit 或远端。唯一新写作是这份 scratch 核查报告。根代理负责运行整合、执行既有结构门禁、处理远端父树和发布。

先审阅 `prepare_p21_integration.py`，再核对已生成文件。首轮脚本输出略有截断，随后完整补读 180–285 行，覆盖被截断的新 claims 与 plan 变更部分；脚本 396 LF 的内容已全部实际读到。脚本审阅与根的运行在时间上接续交错：在收到根“已成功一次运行”通知后，本人明确转入生成后检查；本文不把生成后发现的问题描述成脚本运行前已经通过的审批。

实际范围如下：

- 完整读过生成脚本中的四份 source、六条新 claim、四条新 record、ENTRY 新段、handoff Markdown／JSON 模板及其保留断言；没有执行该脚本。
- 生成后完整读取 `output/ns-single-stop-continuation-2026-10-08.md` 的 99 LF 和相应 JSON 的 208 LF；后者已包含根执行的 consistency 结果。
- 完整读取四份生成 source JSON：EJ 162 LF、SR 154 LF、SP 147 LF、frontier 153 LF。根补齐量词后，EJ source 全文再次读取。
- 完整读取 ENTRY 的新 P21 段及更新后的首段，并读取新旧 ENTRY 的完整差分。未把未变化的全部旧导航段称作本次新的语义全文审计。
- 阅读实际 plan 的六条新 claims、四条新 records、current route，以及脚本中新增 warnings、coverage、O3 gap 与 continuation 指针的完整文本；以解析后的对象相等比较严格检查旧 claims／records／sources／supplement 的保留。没有重新审阅旧 165 条 claim 所依赖的全部数学证明。
- 本人在作者阶段已完整读 SR/SP。此次完整读最终 EJ 的 1–483 LF，目的是对齐 summary 的对象、量词与旧结果归属，没有新增数学推导或独立审稿身份。三篇最终正文及独审的目标文件均与冻结 scratch 输入逐字相等。
- 阅读 `p21-math-review-identities.json` 中 reviewer 身份、独审角色、最终三稿全文范围、verdict、开放义务与阅读限制；核对其三稿和审稿本体身份。没有把这种身份核对称作本人重新完整阅读该 239 LF 数学审稿正文。根与真正非作者审稿人的完整阅读另有记录。
- 对 source047b 读取新旧 JSON 的完整差分、重定位记录与完整字节逆转结果；对保存的历史正文和 `p21-boundary-step-current.md` 做完整字节差分，仅语义阅读新增导航段。此处不宣称新全文重审 boundary-step 的历史数学正文。
- 未重跑旧诊断、未运行新增 finite current 诊断、未重跑 consistency 门禁，也未重新取远端 checkpoint。本文记录的这些既有执行结果均按执行者归属。

脚本观察身份：41,307 B / 396 LF，SHA256 `5ccce7be08da213d1589527438288deab36a193e6236334af9829d7802fd5248`，Git blob `25194e873eceac1ce77247cc77796d1c822b7caa`。根在运行后对生成文本所作的量词修订，以后述实际生成文件为准，不能再由初始脚本模板替代。

## 2. 已发现并解决的两处导航量词省略

初次生成的 ENTRY 用 “same single-shadow score” 表述 EJ 的带绝对常数下界，没有就地写单位范围；SR 的简述也仅写 “weights selected before the second actual stop” 和 “w-dominated”。在全文证明中这些假设均存在，但单独阅读导航时容易扩大适用范围。

本人将两点发送给根。根只修改生成的导航／登记，不修改已冻结的三篇证明或数学审稿。生成后已实际复读确认：

1. ENTRY 明写同一 `0<=f<=1`、`m=E_mu f`。EJ source 的 scope/result、对应的两条新 claim 和 EJ 新 record scope 同步显写该范围；source／claim 也显写 `b=E_mu f^2`。因此下界不是任意有界但未归一化的 score 结论，更不是两个不同事件或依赖另一记录的 score 的乘积定理。
2. ENTRY 明写 SR 的有限非负 probes 来自第一记录、在第二次实际 stop 前选择；bulk probe 明写 `0<=f<=c_f w`，相应常数为 `c_f delta^(3/4)`。SR source 本就写出有限、第一记录、非负、实际 H1 能量及原始 V。没有将该定理变成任意 signed probe、两次记录全部读完后的 optimizer 或自身第一次删除的 adaptive 保留定理。

handoff 正文的数学式和相邻文字已经保留这些要求。其 SR “非负 a,b” 按链接的 SR15 有限支撑范围解释；固定尺度完整 Gaussian target 的恢复不把任意无限能量 probe 自动纳入定理。

## 3. 三组结果与原始目标的范围一致性

### 3.1 SP 只给单向充分条件

source、claim、ENTRY、handoff 和 active-route 文本一致保留：

\[
\delta=E_\mu\ell_\beta+
E_{\mu,\xi}\mathscr P_{H_\beta,w}(T)/V+
E_{\mu,\xi}\mathscr S_{H_\beta,w}(T)/V,
\qquad
\delta\ge pE_\mu q_\beta .
\]

这里 law 是原单 ordered pair 的 sourced-plus-vacuum 同步两色停止法，目标系数是原非负 \(w\)，\(V\) 是原图方差，\(H_\beta\) 是自己的实际查询删边图。没有用完整图 kernel 替换自己的 residual kernel，没有重加第三个 current，也没有切换到 collision 条件 law。

独立一侧 padding 的常数是 \(p\)，不是双端口比较的 \(p^2\)。被观测且与完整目标重叠的孤立自旋贡献 \(\sum w_z^2/V\) 保留；handoff 主显示式省略的是一个明确非负加项，并紧接着指出 SP18 保留该项，不构成错误等式。

所需新输入写为尺度一致的正 \(E_\mu q_\beta\)，或合法记录可测、非负、实际 \(D_\beta\) 支撑 trial ratio 的正均值。零 trial ratio 取零。正文明确拒绝用每个固定有限尺度的严格正值替代一致下界，也明确没有证明这个下界。

没有反向 \(\delta\le C E_\mu q\)。query loss、isolated contribution、nonlinear／positive-linear gap 和 HP slack 可承载缺陷；因此不能从本批文字读出“捕获与正 Binder 等价”。plan 中关于充分 trial 的说法是对该 sufficient input 的具体实现，不是从正 \(\delta\) 推回捕获。

半方差与双侧同时好作为下一必要前提已经让位给 SP 的更短充分条件；这并未关闭任何原始义务。所有文本保留 all-real-scale、完整 field／moments 与 selected-class 之间的剩余转移。

### 3.2 SR 的真实条件化和原始归一化保留

摘要正确保留 \(V_{H_1}(w)/V\) acceptance、第一残图上的第二停止法和 Far subprobability。没有将第二法替换为原图独立样本，或删除 acceptance 后仍宣称是原 Q。

\(\sqrt\delta\) 界按两个第一记录有限非负 probes 的 \(H_1\) 能量归一化；\(\delta^{3/4}\) 界对第一记录 \(0\le f\le c_fw\) 保留分母 \(\sqrt{V_{H_1}(a)V_{\rm original}}\)。source 和 claim 明确 raw fourth-deficit comparison 的范围，不把它升级为 normalized Binder 单调性、一般 CJN7 或 realized covariance Loewner 次序。

### 3.3 EJ 的旧输入与新用途不混淆

EJ3–7 的 accepted complete-component packings、\(V^k\) 归一化及 \(\binom{k}{2}\delta\) 质量界被明确归于已有 many-source／FC7／RC 结果。EJ6 是利用 B2/B4 exchange 重构同一旧界，没有新优先权或常数改进声明。

新 same-score 用途与原 NS shadow 转移使用同一 \([0,1]\) score、原 physical nonmeeting submeasure 和单次 near-cost 扣除。任意固定 \(k\) 下界与优化后的 \(\delta^{1/3}\) 版本分别按最终 EJ20a/b 使用；报告“保留 score 方差”与 EJ8、EJ20a 的显示式一致。

完整分量的低能量共同事件仍带 EJ11–14 的额外窗口、二阶矩与 bubble／G-energy 假设。没有将这些结果自动赋给较小的 stopped active pool 或其实际删边 covariance。

## 4. 来源与审阅角色

四 source 的 adopted scope 与最终稿一致。尤其：

- 原 NS 算法／cylinder／padding 和既有 fixed-source passage 被分开陈述；没有把本批身份核对或局部旧稿读取扩大为所有历史 localization primary 论文的新全文重审。
- SP 所用 HP 输入明确是 12–14 的 prediction/slack 与 15b 的 clearing。作者的阅读截至 15c，其他参与者的更广阅读按姓名记录；overlap 与 repeated physical labels 明确包含。
- DSS source 保留 primary URL、版本及有限 mixed-sign-field Corollary 1.3 的具体采用范围。根和非作者 reviewer 的新打开范围没有被写成全文重读主定理证明；本作者也未被错误记为本批重新打开其全文。
- fourth clock 的 96a3713 精确有限证明采用，与 general CJN7、normalized Binder 和 signed arbitrary-probe 次序分开。
- bounded peer intake 的 22 个完整 fetch 与实际阅读类别明确区别。本文未重新阅读这 22 个对象的全部语义内容，故其 10／2／3／3／4 分类按既有 ledger 和审阅归属保留。
- `p21_peer_intake` 的完整非作者数学审稿单列；根、energy、retention 的数学重构是公开归属的贡献者交叉核查。frontier 的 energy 范围核查也明确为贡献者角色。本文进一步的整合核查不增加第二份独立数学审稿。

三篇作者稿保留 scratch／pending 的历史措辞，新的 source publication boundary 明确由随后完整非作者审稿解决审稿阶段，而不回写 frozen payload。此种“历史字节＋当前登记”的关系没有被误写为已经发布。

## 5. 旧研究登记的严格保留

本人用只读解析对象比较核查了三个根保存的 baseline。结果如下：

| 对象 | 实际核查结果 |
|---|---|
| 旧 claims | 当前前 165 项逐对象等于旧 165 项；新增 6 项；总数 171 |
| 旧 records | 当前从第 5 项开始逐对象等于旧 73 项；前置 4 项；总数 77 |
| 基础 sources 数组 | 57 项完整对象、顺序均相等 |
| claim_supplement | 整个对象相等，包括 44 claims、3 sources、5 unresolved identifiers 和原 scope |
| 旧 warnings | 当前去掉新增前 4 项后，与旧数组相等 |
| obligations | O1、O2、O4、O5 完整对象不变；O3 只有 gap 增加保留旧全文的后缀 |
| obligation statuses | 五项仍全部为 open |
| coverage | 旧全文为新文本的完整前缀，后接 P21 scope |
| challenger、parked | 与旧 current_route 对应对象完全相等 |
| ENTRY | 完整差分仅为首段 P20/P21 导航替换、新增 P21 段和 P20 标题改为历史 foundation |

plan 改变的顶层字段只有 `claims`、四个 continuation 指针、`coverage`、`current_route`、`obligations`、`records`、`warnings`。没有通过删掉旧 claim 或旧来源来消除既有缺口，也没有新增第二条 active route。

baseline 身份：

| 文件 | B / LF | SHA256 | Git blob |
|---|---:|---|---|
| p21-base-plan.json | 288543 / 4367 | d9913e3b79640c0a3f0d52a78674712d4f01fcad3cb4f6343e79d667731d8e10 | 6f4a9ce99a5abf02553cb6995cf3b62f0345b1c2 |
| p21-base-entry.md | 38108 / 133 | 477f03ec162fb21f97c3d92e482152b55e0760d0f503853696b90120c5f0cd6a | 9d5bfb17c6dc71db8829b33f34f354f099f31362 |
| p21-base-source047b.json | 12785 / 157 | 55ed59eabcc55aff0767fa8250be1b6c0fff710287d671513276a9114a95c4af | ebe797761f5ccec7a04fac389e2aab4e8fc995c1 |

## 6. source047b 唯一 locator 重定位

新旧 `input/sources/defect-047b-scope-audit.json` 只有 `internal_inputs[8]` 对象变化：

- `path` 从 peer 的 `work/boundary-step-response.md` 改为 own 的 `input/peer-audits/p21-boundary-step-historical.md.txt`；
- 添加 `historical_locator` 与 `locator_relocation` 元数据；
- 原 bytes、Git blob、SHA256、047b commit、不可变 URL 和 used／阅读范围文字均未变；
- 除去这两项新元数据并还原 path，按原 JSON 格式序列化后，逐字恢复 12,785 B 的旧 source 文件。

历史 archive 为 18,876 B / 357 LF，SHA256 `f95426a8a7ff8bb1df94c842805894c95b50fa218429b4e96d070ef7fb4b7cd3`，Git blob `f7745797f6bedbd3261a267c09e5415edb12da13`。

用于比较的新对象是根提供的 scratch `p21-boundary-step-current.md`，不是假定本地 peer 工作副本已经随远端更新。其 19,427 B / 359 LF、SHA256 `244b3acddc6d021ef3f17a3b42e40bfb01495afb8ff0ba0dfa513298d0426d79`、Git blob `8e8097d3584b351a2798604052453f9f831e6017` 与根保留的 a90af initial tree 对应路径一致。完整差分只多一个 physical-color transport 的导航段和空行，共 551 B / 2 LF。原数学正文未变，新增指向的 theorem 没有仅因 relocation 就被本批采用。

这些比较证明的是本次精确历史来源保留，没有写入任何其他 unit，也不代表本文审查了导航所指新证明。

## 7. 已读生成对象与冻结输入身份

全部 16 个 `p21-integration-frozen-inputs.json` copy 条目，均核对目标 bytes 与 scratch bytes 完全相等，并重算 B、LF、SHA256、Git blob 与冻结值一致。三篇证明和数学审稿的恒定身份为：

| 对象 | B / LF | SHA256 | Git blob |
|---|---:|---|---|
| EJ proof | 28188 / 483 | cac9be5c50e34c3bf5f7ceb97e2458c25734246e20205dedb7191b8e91f44171 | c65a2d48a1e56d2252b37fa60226bcbedddd4bf8 |
| SR proof | 25461 / 347 | 34e90088be8bdf536d5dde0035ceddd0b5e8c7e2a840dbe1eb06d92c6d6c3064 | ecea14ace7b36ac56cc5f0fa2f58147839f3c5be |
| SP proof | 19713 / 278 | b9022b9495f303ae29723f05b786a289a2e71f83c9c8601c136f0eef0bc9c0d9 | 53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5 |
| Whole nonauthor review | 31503 / 239 | 3c762ed43d1efee6b93876aec5909fa616685676751ddf94aeb5e0039e157960 | fed141c144440dab2c29f080e5b66b1e5bd5b086 |

以下是本次实际阅读和结构比较时的生成对象身份。路径相对本 unit。它们绑定本次观察版本；后续若只追加本报告身份或实际发布回执，新的字节身份应另记，不能倒称本文读过那些尚未产生的内容。

| 文件 | B / LF | SHA256 | Git blob |
|---|---:|---|---|
| ENTRY.md | 40600 / 143 | ece77bbef4dc61eb4ce08f066bdd2ddd4455a1bff15a7315597a2be92c6e331c | 373ff77781a137e51408291956100c5cf28e4799 |
| input/research-plan.json | 300782 / 4509 | 811cf76654219b28677a5893f118d4de4c673def2579bf36067d8443568f385e | 38e7c989a4b3be0362b445050c3f2938b0971b4e |
| input/sources/exchangeable-source-shadow-bound.json | 10758 / 162 | 48c5e9c4101d54782aab461eeba5bd08edca0f95eeb401e5ac28a9631f0db587 | b3a92479ead8f4bfbb77097c6bc7d156aa264df7 |
| input/sources/ns-sequential-stopping-retention.json | 9855 / 154 | f7684857c897e1fed0534c0bed8b0f98e5b4634d638b1849006ea74094527ff7 | 4876e1d81269830004114c1db021f69a4b304c1a |
| input/sources/single-stop-prediction-budget.json | 10004 / 147 | a01039de8f9ba3e265fd7967217ac68dc8a3442eaffc3a9faca332a8d834ae56 | 01e2a4e5da92c6e9f6c3e8ee762f39aa2f7349bc |
| input/sources/frontier-p21-incremental-intake.json | 8701 / 153 | e49ec2946ce0c2b07cc9b9c1a94a445b23105e7b00dae33f2b30e9f2f7fd96f8 | cf6dd404ea698a546d82181ed12df45d6e057101 |
| input/sources/defect-047b-scope-audit.json | 13424 / 165 | 8d2162bbeec9f627dd286b9f3e31c9e5613192b25c9faaed35d4ce0dd04792a9 | 64989326ff2d66cc27f57b21e4d1dc6bc14d4ace |
| output/ns-single-stop-continuation-2026-10-08.md | 7712 / 99 | b1a09d6760073a4b249978e909097a349457f5c67486e4c44a597a63b0848d49 | 5a7b558f318b7477c66255769ab0e0664d6f3bd0 |
| output/ns-single-stop-continuation-2026-10-08.json | 8740 / 208 | 029003740aef9ddf1475c2d8417d529695215f94b2a824623e56a7890a3760f2 | fc10db5227e98ec6b9c60c9461b742009295cfbf |

## 8. prepared 状态与最终范围结论

本次读取的机器回执仍为 `prepared_not_published`，Markdown 也明确只是内容提交前的准备版本。没有 main 已移动、真实内容 commit 已产生、最终父树已保全或不可变远端读回已成功的陈述。原始问题 hash 未变，O1–O5 仍 open。

根提供的两 fixture exact diagnostic 明确不是临界耦合或渐近证据，执行者、193 raw／43 parity／61 padding records、52 个孤立正贡献记录与既有结果一致。首次 exploratory import 触发历史 runner、但旧结果 blob 完全相同的执行历史也有公开记录；本文未重新执行它。机器回执已有的 consistency PASS 只被读取，未被本文重新认证为数学定理。

在本次观察的 `p21-content-manifest.json` 中，改动清单为 28 项，23 新增、5 更新，所有路径都在允许的 Ising 3.3.1 prefix；该清单没有删除项或 prefix 外修改。本文读取这一有限清单，没有重复根负责的完整门禁或远端父树核对。本文自身随后纳入归档会产生新的清单身份与计数，应按真实后续操作另记。

**没有未解决的整合范围阻断。** 已发现的两项量词省略均在实际生成文件中解决；旧数学对象、旧出处与新结果边界保留。仍然缺少的是原始单次停止法、实际 \(H_\beta\) 下尺度一致的正捕获输入，以及原始三维非高斯共形标度极限的其余全部义务。本文通过的是这份已读准备版本的结构与陈述范围。

