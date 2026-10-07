# AI 有限图低分支预算的作者反向复核

日期：2026-10-08（Asia/Shanghai）。这是作者自查，不是作者之外的独立审查。没有重复此前 115941 个 current 奇偶／占据状态的精确枚举，也没有改动冻结主稿的数学结论。

被核正文为 accepted-interaction-response.md，21556 字节，Git blob a47a6371f109c67a4e20d37ed7e4e600166f5905，SHA256 284f5abd20c4bb65c0e72d0d5fbd64f5869bfdc54059aa4cfdcc4f7a05ca6f38。此前 root 指出的 AI22 缺失加号和开头遗漏“简单图”已按其指令修复。

## 1. 全部小图的组合核对

脚本 accepted_graph_audit.py 以标准库整数和 Fraction 实现，命令为 uv run --offline python accepted_graph_audit.py。

穷举所有顶点数不超过六的带标签简单图，共 33867 个。对其中 27476 个连通图核对：

- cycle excess g≤2B+1，B 始终取诱导图中度数至少三的顶点数；
- 以 Kirchhoff 余子式的精确 Bareiss 整数消元求 spanning-tree 数，核对 τ≤binom(n−1+g,g)；
- 对全部 164031 个根作确定 BFS spanning tree，核对树分支数不增加、b_out≤B+1，并核对更精确的恒等式 b_out=B_tree+1_{deg_T(root)=2}。

另以 Prüfer 序列枚举顶点数二至七的全部 18248 棵带标签树，对 126125 个根核对同一个精确根公式与最大度六的叶数界。七顶点树中包括度六星形，补足第一项 n≤6 只能达到度五的边界。

所有整数比较通过。有限检查不证明任意图的恒等式；正文中的度数和及根/非根定义给出一般证明。

## 2. 两种不同构造的生成多项式逐系数比较

选取孤立点、单边、七点路径、三圈和七圈、度六星形、theta 图、lollipop 图、K_(3,3) 与 K_7。

第一种算法按顶点子集和 Prüfer 序列枚举所有单射嵌入树，不要求它是诱导树；循环支撑所选出的 spanning tree 因而也覆盖。对每个根，按树大小 n、根定向后分支数 b_out，以及环境度数指数 E=Σ(d_H(v)−2) 记录整数系数。

第二种算法仅用前向邻点槽位递归。子女使用不同邻槽、排除父槽，但允许更远处顶点碰撞；级数截断到总大小不超过原图顶点数。这样独立生成同一组三变量系数。

每个实际单射嵌入树系数均不超过槽位递归系数。将两者在正文的精确有理 q、u、ζ 处求值后，每个根还都满足

实际嵌入树权重和 ≤ 截断槽位树权重和 ≤ C_root。

因此，此检查分别看到了环境度数负指数（度零、一）、度二边界、根的额外子槽、循环图中的树映射，以及允许碰撞所产生的正过计数。没有把 C_root 的大数值当作逐系数包含关系的替代。

## 3. 长圈的独立封闭 activity 公式

没有枚举 current 状态。对 n 圈、两标记沿一侧距离 d，直接把连通正边支撑分成 n 棵 spanning path 与整个圈。令 s²=t²/(1−t²)，r=1/t，则 d=0 时

W_n(0)=n(s²)^(n−1)+2(s²)^n(1+r^n)；

0<d<n 时

W_n(d)=(s²)^(n−1)[d r^(n−d)+(n−d)r^d]
       +2(s²)^n[r^d+r^(n−d)]。

分别在 t=1/5、9/41、13/50，n=3,...,64 的全部 d 上核对 AI15，共 6231 个精确比较。用 Z_cycle²=(1−t²)^(-n)(1+t^n)² 和精确圈两点函数另核对原均匀源的整圈分量概率满足 AI17。全部通过。

这组检查针对 B=0、g=1 的循环端点情形，和之前的短图 current 状态枚举不是同一次算法。

## 4. 找到的四种错误简化

这些是未被主稿采用的步骤的反例，不是主定理的反例。

1. P_3 根在中点时 B_tree=0，而 b_out=1。根计数中的 +1 必需。
2. K_4 的一棵 Hamilton 路径有 B_tree=0，诱导图 K_4 的 g=3。不能把 excess 界中的诱导分支数 B(K) 改成所选树的分支数。
3. t=13/50 时，度六根的单子女原系数 6t(1−t²)^4 大于一。非根的五槽收缩不能原样用于根；正文只对根使用一次 C_root。
4. 单边有限图 H、K=H 的实际跨边数为零，假装存在 cubic 全 collar 会写出错误的 Z_H≥Z_K cosh(β)^10。若继续代入原 w=(1,1) 的 AI17，则伪上界与实际 Q_H(K)=t 的比为
   2(1−t²)^10/(1+t)，在 t=13/50 严格小于一。

此外，3×3×3 简单周期三维格有 n=27、m=81、B=27、g=55=2B+1，确认 degree-six excess 常数在有限周期图上确可取等号。

## 5. 迁移性

原 accepted_interaction_check.py 只有 Python 标准库依赖，没有读取仓库、同行文件、网络或 cwd。唯一输出路径是 Path(__file__).with_suffix(".json")。

因此原脚本可复制或改名到任意目录；例如存为 check/accepted_interaction.py，就会生成同目录 accepted_interaction.json。无需携带其他文件。若改名，顶部 docstring 的示例命令可同步改动，并重新记录脚本哈希。本次以静态审查确认此性质，没有以迁移测试为由重复运行原 current 枚举。

本次反向审计脚本与 JSON 同样在 scratch 中独立运行，未写入本 unit 正文。原定理的有限图范围内未找到反例；分支比例大的实际接受历史正差仍未证明。

## 协调保存

本记录及配套[脚本](../check/accepted_graph_audit.py)、[报告](../check/accepted_graph_audit.json)由 root 在作者完成后逐字保存到本单元。root 已全文读取三份文件，未重跑枚举。命令为从本 unit 运行 uv run --offline python check/accepted_graph_audit.py；正文仍是作者自查记录，作者之外的完整数学独审另见 [review-accepted-interaction-response.md](review-accepted-interaction-response.md)。
