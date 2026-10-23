# Navigation Development

`navigation/dev/` 生成 `navigation/index/` 与 `navigation/artifact/`：把各研究单元已有的结果与缺口整理成可追溯的 Finding DAG，研究会话从导览出发，经前沿找到结果、适用条件与依赖，再回到原文。导航不是权威来源；完整陈述、证明和检查记录留在 `research/`。

研究会话由根 `AGENTS.md` 直接路由到 [INDEX.md](../index/INDEX.md)；本文件面向维护导航的会话。

## Layout

本目录中 `generic/` 是通用部分，不含 Ising 的内容；其余是本仓库的特化与数据。

| 路径 | 职责 | 维护者 |
| --- | --- | --- |
| [generic/workflow/build-dag.md](generic/workflow/build-dag.md) | 从已有材料形成 Finding DAG 的流程与判断规则 | 架构者 |
| [generic/schema/topic.schema.json](generic/schema/topic.schema.json) | 主题数据的字段约束 | 架构者 |
| [generic/template/](generic/template/) | 主题数据与配置的填写示例 | 架构者 |
| [generic/script/build.py](generic/script/build.py) | 校验、反向链接与生成 | 架构者 |
| [config/ising.yaml](config/ising.yaml) | 本仓库的路径配置 | 架构者 |
| [config/component.yaml](config/component.yaml) | 题面的组成部分，导览与前沿的固定骨架 | 架构者 |
| [START.md](START.md) | 补全 Finding DAG 的执行入口 | 架构者 |
| [input/topic/](input/topic/) | 按主题存放的结果与缺口，唯一手工维护的导航数据 | 执行者 |
| [work/](work/) | 执行者的工作记录 | 执行者 |
| [TODO.state.md](TODO.state.md) | 导航的待办 | 架构者 |
| [../index/](../index/) | 导览、前沿、主题页和 `graph.json` | 脚本生成 |
| [../artifact/](../artifact/) | 按主题展开的依赖图 | 脚本生成 |

## Routing

* 补全 Finding DAG：读 [START.md](START.md)。
* 修改流程、schema、模板或脚本：先读 [TODO](TODO.state.md)，改动同步到 `START.md` 与本文件。

## Use

在仓库根目录运行：

```sh
uv run navigation/dev/generic/script/build.py --config navigation/dev/config/ising.yaml
uv run navigation/dev/generic/script/build.py --config navigation/dev/config/ising.yaml --check
uv run navigation/dev/generic/script/build.py --config navigation/dev/config/ising.yaml --report
```

修改数据后重新生成，不直接编辑 `navigation/index/` 与 `navigation/artifact/`。用法见 `--help`。
