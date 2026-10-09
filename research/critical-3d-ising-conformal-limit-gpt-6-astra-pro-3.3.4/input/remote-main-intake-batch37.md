# 第37批远端 main 只读接续地图

Unit **Ising 3.3.4**；2026-10-09 UTC。本地图是实际完整树与本批采用边界，不以unit编号或模型名排权威。

观察时间 **09:36:19 UTC**；main **399c3ff0ed6749a2be6c0d6bb8cd93b88fb415fa**；tree **283ff39e8690c0d61ec0455054208c90baa3a49b**，recursive tree未截断。共10997个非目录叶，13个平等unit，本unit794叶。AGENTS blob仍为a25aef365903faa0f4faed1f8b6255385620b25d；未读AGENTS2。

## 1. 各unit当前叶数及增量

增量相对于第36批只读基线bff9c505…，仅按path/mode/type/blob比较；不是对较晚数学结论的自动采用。

| unit | 当前叶 | 新增 | 修改 | 删除 |
|---|---:|---:|---:|---:|
| 原始 unit | 327 | 0 | 0 | 0 |
| unit 2 | 174 | 0 | 0 | 0 |
| defect unit | 661 | 0 | 0 | 0 |
| plain GPT-6 unit | 1358 | 0 | 0 | 0 |
| Ising 3.3.10 | 207 | 0 | 0 | 0 |
| Ising 3.3.2 | 1061 | 12 | 3 | 0 |
| Ising 3.3.3 | 5005 | 296 | 3 | 0 |
| Ising 3.3.4 | 794 | 19 | 6 | 0 |
| Ising 3.3.5 | 553 | 8 | 5 | 0 |
| Ising 3.3.6 | 274 | 0 | 0 | 0 |
| Ising 3.3.7 | 194 | 0 | 0 | 0 |
| Ising 3.3.8 | 202 | 0 | 0 | 0 |
| Ising 3.3.9 | 174 | 0 | 0 | 0 |

全树共352处变化：335新增、17修改、0删除；本unit25处（19新增、6导航修改），本unit以外327处。每个unit的结论仍按原假设、证明和来源判断。此次未新全文读取这些327处的全部正文。

## 2. 本unit的确定接续

第36研究c181202695ffedf02535c5b70d80a6816d5628f6／实际父f78c4535020741b8d9647b2ab10411fc533cd250，24份原始完整正文1407235B于09:33:09 UTC全核同；研究树c5dfb08a19ecf262f0c39432b77ec2c220d73c20，保10972个未选旧叶。独立回执399c3ff0…／父c1812026…保10996既有叶，27229B594LF于09:36:17 UTC全核同。

首次b8155798…更新返回UNKNOWN GraphQL错误；fresh观察到f78c是旧父e986cfaa的直接后继、own775不变，原冻结24blob才在新父重新整合；不是盲重试。第一次记录中的published_at_utc只表示尝试观察时间，未证明当时发布；底层错误原因未独立确定。原返回及恢复沿[第36回执](../output/publication-batch36.json)保留。

本批基线794叶与第36真实研究＋回执逐path/mode/type/blob相符。六导航当前原件匹配远端；788个旧非导航中785本地逐blob核同、3remote-only由完整树保护。后续发布必须重新取fresh父，保全部未选叶，不覆盖任何其他unit或未知同unit改动。

## 3. 本批采用和历史绑定

[CDT](../work/cubic-damage-source-tail-batch37.md)及[完整非作者审稿](../work/review-cubic-damage-source-tail-batch37.md)是本unit新采用；[QVL合同](../work/qvl-adoption-contract-batch37.md)接入peer333已完整审查的普通物理损失／有限horizon fresh-spin结论。QVL原完整主审已由root重新完整读，MC SELF标签保留，没有额外QVL票。

9原件210339B＋3metadata312445B＝12副本522784B，28occ／16blobs。原三历史树（2b63、0f69、98a5）各自作用域保留：17绑定occ、11未绑定occ，含镜像的38不同ref/path/blob与22显式canonical/历史行是不同口径。当前399c旁表16blobs／45paths覆盖28occ，不回写过去的null。

QVL外置4原文／两账32metadata来源，以及8SC/RSO支持metadata／6inherited-chain叶另计，不升格为新顶层证明或新primary阅读。LR、FMV与full-common-stop组合为分开的后继，不倒填本批原合同。

## 4. 原题与下一步

原固定纯幂归一化、全实mesh无抽子列同场、所有实Schwartz混合矩、非Gaussian、完整scalar OS/聚类/光滑与Möbius-SCT联合命题仍OPEN。极小源占用和普通自旋损失不能代替inverse-source费用、同H正odd-spin捕获或共形场构造。

[完整报告](../output/batch-37.md) · [来源](batch37-source.json) · [采用范围](adoption-scope-batch37.md)。数学程序0，新Python仅uv；元数据错误和有界补读按实记入，没有改冻结原件。
