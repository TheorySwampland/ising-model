# 远端读取与原始目标

日期：2026-10-06。读取的远端 main：`f0b3f4bdf6165b10c6b543626709258e0f2dc13d`；完整递归树：`4e0dc824e1da55224921cec50116590e36c91b5d`。GitHub API 返回的递归树未截断。该提交有三个研究单元：

| 单元 | 入口与题面 | 本轮读取用途 |
|---|---|---|
| `critical-3d-ising-conformal-limit` | `ENTRY.md`、`input/problem.md`、上游 manifest | 固定原题；追踪直接 Ward、共形响应、反射与算符局域性路线 |
| `critical-3d-ising-conformal-limit-2` | `ENTRY.md`、`input/problem.md`、`output/status.md` | 核对同一题面、现有算符与尺度约化 |
| `critical-3d-ising-conformal-limit-gpt-6-astra-pro` | `ENTRY.md`、`input/problem.md`、`output/status.md`、`input/research-plan.json` | 分离 O1–O5；阅读所有归一化切线的转动证明及来源警示 |

全部既有 unit 地位平等、只读。此清单表示读取范围，不表示三个档案的全部证明均已重新认证。后续实际采用的推导逐项列明直接依赖。

## 原始联合命题

精确模型为零磁场、单位最近邻耦合、三维立方格、临界逆温下自由边界盒测度的无限体积极限。必须同时证明：

* O1：存在固定 `c>0` 和 `1/2<Delta_sigma<1`，只使用该纯幂归一化。
* O2：网格趋零时在强 Schwartz 对偶中的全序列分布收敛，且所有实 Schwartz 混合矩收敛。
* O3：所构造的同一极限场非高斯。
* O4：该场满足题面列出的全部 OS 公理，包括欧氏不变性、反射正性与聚类。
* O5：分离点光滑、两点函数单位 Riesz 归一化，对所有题面允许的 Möbius 变换协变。

已有的依赖尺度归一化切线、单独的转动对称性或条件 Ward 推论不自动完成这一联合命题。

## 初始审查发现

* pro 的 `axial-cone-tangent-rotation.md` 在第 2–6 节给出从坐标/对角反射到所有切线转动不变性的完整长证明；本轮已经通读其谱锥、接触项处理、谱截断和角向 Fourier 阶段。若在新定理中使用，仍须明确引用其全部输入；本 unit 的初始算符约化不依赖该长定理。
* 旧 unit 已经构造实际 Ising 的 spin-flip Ward score，并证明未作宏观投影的热浴负范数路线失败；重复该 score 的定义不是新进展。
* 旧 unit 已将特殊共形响应写成带符号的格点耦合响应。现有绝对值上界尚不能给出保持非高斯四点缺陷的抵消。
* CJN 的辅助式 (43) 有记录的反例；这不等于反驳其主断言 (7)。本 unit 不把有证明缺口的耦合单调性作为已确立输入。

## 提交边界

仅新增或修改本 unit 路径。直接 Git 克隆因执行环境无 GitHub 凭证失败；已认证 GitHub 连接可正常使用，因此采用基于最新父提交和原树的批量 Git 数据提交，非强制更新 main。每批写入前后核对并行提交及改动路径。
