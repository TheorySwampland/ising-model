# Ising Finding DAG

把本仓库各研究单元已有的结果与缺口整理进 [Build a Finding DAG](generic/workflow/build-dag.md) 定义的 Finding DAG：先登记各研究单元当前的前沿，再补全内部。

## Boundary

只在 `navigation/` 内写入：手工维护 `navigation/dev/input/topic/` 与 `navigation/dev/work/`，`navigation/index/` 与 `navigation/artifact/` 由脚本生成。

这是整理任务：只转述原文中的陈述、已有检查与已有关系，不做新推导、证明审阅、数值实验或形式化。

## Start

读本文件、[Build a Finding DAG](generic/workflow/build-dag.md)、[component.yaml](config/component.yaml) 与 [STATE.md](work/STATE.md)，再运行：

```sh
git status --short
uv run navigation/dev/generic/script/build.py --config navigation/dev/config/ising.yaml --check
```

保留其他会话已有的改动。`navigation/dev/work/` 中仍在使用的脚本只有 `check-candidate.py`。

范围是 `research/` 下的全部研究单元。启动时重新列目录，新出现的研究单元加入 `STATE.md`。

## Pass

### 1. Frontier

逐个研究单元找到它最新的状态段落，只读这一段。最新状态的位置各研究单元不同：`ENTRY.md` 中 `## Resume` 的顶部、按批次追加记录的末段，或 `output/` 中的状态与检查点文件，用入口地图 `navigation/dev/work/map/` 定位。沿这一段的直接链接进入它点名的陈述，读到读取停止条件即止，不再沿那份原稿的链接继续。

登记这一段点名或链接的内容：

* 当前缺口或下一步缺口，作为 `gap`，判断标准见 [Record](generic/workflow/build-dag.md#record)。`component` 按原文自己写明的用途归属；归属不清时只写最直接的一项，并记为未决点。
* 结果与障碍。`navigation/dev/work/` 中已有对应候选时，先接入候选。
* 原文写明的关系，按 [Connect](generic/workflow/build-dag.md#connect) 登记。被改写或宣布补上的旧缺口尚未登记时，先在 `STATE.md` 记下它的原文位置；之后登记旧缺口时，再在新缺口加 `supersedes`，在补上它的结果加 `closes`。

登记过的原文位置写入该研究单元在 `STATE.md` 中的记录，之后读到时并入已有 ID。提前接入的候选记入 `navigation/dev/work/manifest.json` 的 `frontier_integrated`，按检查点写成 `{检查点: {候选 ID: 正式 ID}}`。

### 2. Interior

按 `manifest.json` 的 `expected` 清单整合其余检查点：跳过 `frontier_integrated` 中的候选，并把其余候选中指向它们的 `target_id` 换成正式 ID；整合完一个检查点，把它加入 `integrated`。候选的 `note` 或 `unresolved` 中已写明的取代、撤回、补上与路线排除，改用新关系登记；没写明的，不为此重读原文。之后按 `STATE.md` 的未读范围继续抽取。

### 3. Reconcile

跨批次统一 ID 与主来源，补入原稿明确的跨研究单元采用关系，逐条处理 `--report` 列出的关系。

已登记的条目不符合现行 [Record](generic/workflow/build-dag.md#record) 规则的，这样改写：

* `title` 与 `summary`：打开第一项 `source` 所指段落，按原文语言摘录陈述句后转下一条；摘不出时保留原摘要，并在 `STATE.md` 记下位置。
* `verification.note` 与主题级 `summary`：删去说明导航或整理者未复核的句子；删后只剩复述 `status` 的 `note` 整个删去。
* `id`、`source`、`relation` 与 `verification.status` 保持原样。

候选在接入时按同一规则改写，`navigation/dev/work/` 中的候选 JSON 不回写。

### 4. Deliver

运行 `uv run navigation/dev/generic/script/build.py --config navigation/dev/config/ising.yaml` 与同命令的 `--check`，按 [Finish](generic/workflow/build-dag.md#finish) 交付。

## Continuation

新会话从 `STATE.md` 接续，不重做入口地图。
