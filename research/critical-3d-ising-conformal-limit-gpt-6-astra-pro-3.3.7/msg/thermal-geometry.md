# thermal_geometry010 作者交接：TG-A/B/C/D

Unit Ising 3.3.7，batch010。2026-10-09。
本文件是作者交接，不是独立审查。完整三维标度极限问题仍 OPEN。

## 1. 可采用的准确结论

有限零场铁磁 \(\mu_0\)，对称逐项非负 \(R\)，真实能量
\(E_R=\sigma^{\mathsf T}R\sigma/2\)，真实 Gibbs 变更 \(\mu_s\propto e^{sE_R}\mu_0\)。
令 \(G=\mu_0(\sigma\sigma^{\mathsf T})\)，
\(K=G^{1/2}RG^{1/2}\)，\(b=\|K\|_{\rm op}\)，\(T=\operatorname{Tr}K^2\)。

主稿 TG-A 完整证明，对于 \(s\ge0,\ sb<1\)，
\[
g(s):=\log\mu_0e^{s(E_R-\mu_0E_R)}
 \le-\tfrac12\log\det(I-sK)-\tfrac s2\operatorname{Tr}K
 \le\frac{Ts^2}{4(1-sb)}.
\]
\(R,K\) 可以不定，Gaussian 对数行列式保留全部特征值；绝对级数由 \(sb<1\) 支撑。证明使用经典零场 Gaussian 配对，对重复顶点也给出了归纳。没有声称中心能量矩逐项支配，也没有对上界作非法微分。

TG-B 采用
\(H^2(P,Q)=1-\sum\sqrt{PQ}\)，
\(\mathrm{TV}(P,Q)=\frac12\sum|P-Q|\)：
\[
\chi^2(\mu_s\Vert\mu_0)
 \le \exp\!\left\{\frac{Ts^2}{1-2sb}\right\}-1
 \quad(2sb<1);
\]
\[
H^2(\mu_s,\mu_0)\le \frac{Ts^2}{8(1-sb)},\qquad
\mathrm{TV}(\mu_s,\mu_0)\le\frac{s\sqrt T}{2\sqrt{1-sb}}
 \quad(sb<1).
\]
\(\chi^2\) 的方向是上侧/扰动法相对于基准法。源矩使用
\(\epsilon=\sqrt{\exp\{Ts^2/(1-2sb)\}-1}\)。
真实有限原模型中没有额外外场或更换边界。

TG-C 对任意固定 \(m\)、任意实有符号源
\(|b_{i,x}|\le c_i a_x\)、\(a\ge0\)，基准正包络方差
\(v=\mu_0(M_a^2)>0\)，有
\[
v^{-m/2}\left|\mu_s\prod_iM_{b_i}-\mu_0\prod_iM_{b_i}\right|
 \le\sqrt{(2m-1)!!}\epsilon\prod_i c_i .
\]
正源相对二阶误差 \((v_s-v)/v\le\sqrt2\epsilon\)。
标准化第四亏损 \(D_s=3-\mu_s(M_a^4)/v_s^2\) 满足
\[
|D_s-D_0|\le\min\{2,(\sqrt{105}+6\sqrt2)\epsilon\}.
\]
这是一般有限配置律预算的直接推论，不声称强于 peer FT 的方差缺口四阶转移。

TG-D 对原最近邻三维自由 \(\Lambda_L=[-L,L]^3\)，整数 \(L\ge1\)，任意 \(0\le\beta_0\le\beta_c\)，向上真实逆温 \(s=\beta_1-\beta_0\ge0\)，使用临界 IR 常数 \(C_{\rm IR}\ge1\)：
\[
b\le474C_{\rm IR}L^2,\qquad T\le51516C_{\rm IR}^2L^4 .
\]
终点 \(\beta_1\) 可大于 \(\beta_c\)。因此 \(sL^2\to0\) 时，整个真实有限配置律的上述距离为 \(O(sL^2)\)。如果
\(s\le1/(1896C_{\rm IR}L^2)\)，则
\[
\chi^2\le\exp\{103032C_{\rm IR}^2(sL^2)^2\}-1.
\]

## 2. 定理边界、归属与交叉审查隔离

- 只需临界/下侧基准协方差；不输入超临界协方差、超临界 Fisher 信息或未支付的无限易感率。
- \(R\) 的条件是逐项非负，不能换成半正定。主稿 §10(a) 给出两自旋精确反例：Ising 中心能量方差 \(3/4\)，同协方差 Gaussian 为 \(1/2\)。
- 正参数 \(s\) 不能在证明中随意取负；下侧比较必须以较小 \(\beta\) 为基准、向 \(\beta_c\) 增加耦合。
- 有限盒到真实无限自由态的边界成本在 TG31–TG33 显式保留。本稿没有先在固定 \(\beta_c+s\) 取无限体积再声称全增长源比较。
- 对全实 \(N\)、全部固定阶源的条件接口见 TG34；Schwartz 包络与尾部、临界有限盒到原场的近似必须另付。主稿只保留条件式。
- root 提供了“以现有临界边界成本应用到 \(L_N/N\to\infty,\ s_NL_N^2\to0\)”的具体问题，并独立负责 work/thermal-window.md。该问题不算本作者的独立应用成果，也不算 root 审其自身应用的独立票。
- 行列式核心在本分支独立形成，root 未提供核心证明。按 root 安排，由 deletion_prediction010 非参与者审 TG，亦由其审 root 的 TW。本作者另负责对冻结 DP 的独立审查，不向 DP 作者的形成稿提供证明修补。
- 对经典 Gaussian pairing、Gaussian quadratic-form / determinant 方法和 Fisher–Rao 关系均保留先例，不主张历史首创。

## 3. 一次新精确运行

实际命令（repo 根目录）：

> uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/check/thermal_geometry.py

结果为 PASS，六个有限例，共 2,038 项断言。
Python 3.12.14。
开始时间 2026-10-09T12:42:08.156844+00:00；
结束时间 2026-10-09T12:42:08.343575+00:00。
保存输出内含完整有理数结果、实际程序 SHA256、字节、解释器和执行时刻。

覆盖范围：

1. 单边、三点路径、四边形、八顶点立方体的真实有限 NN 模型；另有逐项非负带对角加权插入、零插入。
2. 原 Ising 能量 0–8 阶矩，与 Gaussian trace/cumulant 递推比较；0–4 阶 Gaussian 矩另由多项式展开和独立 Wick 递归核对。
3. 有理数 \(\tanh(\delta/2)=1/2003\) 的真实温度似然、两倍温度 \(\chi^2\) 恒等式、半温度 Hellinger 因子；不用浮点开方，以亲和度平方核对 Hellinger 常数。
4. 用 \(\delta\le q/(1-q^2)\)、有限行和的 \(b\) 上界、\(\exp(x)-1\le x/(1-x)\) 给有理数距离上界校准。
5. 单边 \(K\) 的特征值 \(3/2,-1/2\) 的全部 trace 幂核对；半正定却含负元的明确反例；几何常数的有限半径校准。

这只是新公式的精确有限校准，不是临界数值模拟、指数拟合或一般证明。没有数学执行失败；没有重跑本 unit、peer 或旧 CP 的程序。程序拒绝覆盖已有输出。

唯一编辑失败是第一次主稿 apply_patch 中一行漏写补丁前缀，工具整体拒绝、未写文件；改为自动逐行加前缀后成功。这不影响数学结果，亦没有被隐藏成“无失败”。

## 4. 作者核心冻结身份

下表为本次作者准备交审的字节身份；后续若有修订须重新记录。交接文件自身身份由外部 /tmp/ising337-thermal010-author-freeze.json 与 root 收到的消息记录，避免自哈希循环。

| 文件 | 字节 / LF 行 | SHA256 | Git blob |
|---|---:|---|---|
| work/thermal-geometry.md | 25565 / 425 | 49603eba88b1edb5fd940c194dc008e0278b50793bbbc7ad81aba12b8e744bb4 | cad1cff7bacbfdcd507762a877721fff029dbc47 |
| check/thermal_geometry.py | 15056 / 441 | 3b6b55f3b64582c52e8e8dd8ca36b1531f16c443d727ce8151caa2c006c5845a | 8386524a75f3eb3f896feba4eac5fa274e74de36 |
| check/thermal_geometry.json | 17751 / 842 | 96a9b7615c2e205a162cb8d2824b4de375ecd33adea8c3d158ec25bed0666fa4 | c9dd10a05ebc8b0e15a60003d6e8cb384825c359 |

作者已逐段通读新主稿全部 425 行；此为作者自查，不计独立证明票。

## 5. 实际读过的完整目标及本 unit 证明范围

| 文本 | 本次阅读范围 | SHA256 |
|---|---|---|
| AGENTS.md | 全部 31 行；998 B；没有读 AGENTS2 | 800d88d9bd8e3b3763e1a6ab16c66efe6aec7b87a923f0382622a5b39a8b0f43 |
| ENTRY.md | 全部 67 行；5979 B | 0f48c60de105a45a31f733a54a65ca5700bff9055fb0b71f6dab12701e1a1ce8 |
| input/problem.md | 全部 18 行；2354 B | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 |
| input/README.md | 全部 19 行；1567 B | 3fd0386de280cd236b310f326a26727039022d01bfb79aaa0a317d03d51ae76d |
| output/batch-009.md | 全部 325 行；23521 B；最初合并输出截断部分已补读 | 1b0a7e8002205fdb763caafb0f5faa49c77c1ea63cdcbf252ab15defbde8d1a7 |
| work/radial-spatial.md | 全部 629 行；37958 B | c1d52f24d2a3f7e09fd8993e26b83917dffd233f4f0db3198405c76bf493eaac |
| work/review-radial-spatial.md | 全部 207 行；25869 B | a6a351ea869d2a5205607af58ee21884e7debe06343d639c03a9c627761390ed |
| work/gaussian-wells.md | 只精读第 6 节 LF393–470；完整文件 26363 B | 459be61e0e2f40f336b33d3c2c27769931d805f5c7c00ab7c66a3927a2c9f71f |
| msg/review-gaussian-wells.md | 只精读第 5 节 LF143–183；完整文件 29908 B | bb7a5a6cdaa4d1805aca61851c1ac58ab1e0b72111415f511c71e05d432e334e |
| work/cluster-stein.md | 只读 LF1–210 作候选方向核对；不作为核心前提 | 不声称全文复核 |

radial-spatial 初次与报告合并读取发生输出截断，其 LF1–458 后以分段补读，LF459–629 已在原返回末段完整读；报告遗漏范围也另补齐。没有将截断读取假报为一次全读。

## 6. Peer、公开来源与未采用内容

完整核读 peer 3.3.9 在固定提交
bc175f5bff3d515466877fba44e8a886c1953bf3 的：

- work/fourth-order-transfer.md：20655 B，blob 5e5d14ee6522234b961963cb57208abb2dd8a45a。
- work/thermal-scale.md：25959 B，blob 34210a4a7908e7e5dfad04798e509d73ba1dbd36。

这使本次初始 FK 鞅/共同包络候选失去新应用地位，因而收缩为 prior/failure 记录。两篇中的 Defect、BS/JB 祖先没有由本分支全文核过；不重新认证。root 发来的 batch11 报告概览只用于定位，本作者没有读该报告全文。其他 unit 只读，不修改其工作区，也不将同级结果置于更低证据标准。

外部原始文献的 URL、版本、具体读取范围和失败路径详列主稿 §11.2。本次实质外部输入只有 Duminil-Copin–Panis arXiv:2404.05700v2 的 (1.6) 原最近邻临界 IR 结论；其元数据与模型/该公式再次核过。Crooks、Hsu–Kakade–Zhang、Adamczak 等用于标准方法与适用条件定位，Lebowitz GHS PDF 用于最终未采用候选。没有把未支付的 Dobrushin 条件、OCR 丢失公式、猜测 URL 或网页负搜索当成定理输入。

## 7. 继续方向

最有用的已完成接口是实际有限配置法的上侧温度预算。优先让非参与者核查负特征值、centered MGF 常数、\(\chi^2\) 两倍参数、Hellinger 规范及温度/体积次序；root 应用的真实边界与 Schwartz 成本须另审。

下一步独立承担 DP 冻结作者包审查。TG 作者包冻结期间不作静默修改；任何审查修订必须先通知 root/reviewer，并重给实际字节身份。

