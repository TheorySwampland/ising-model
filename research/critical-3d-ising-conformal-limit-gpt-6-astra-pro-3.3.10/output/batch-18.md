# 第十八批：固定微观范围的全部局域平面观测量

研究负责人：Lacia。Unit：Ising 3.3.10。日期：2026-10-12 UTC。
接续已发布的[第十七批 7ff512d8](https://github.com/TheorySwampland/ising-model/commit/7ff512d8cf5a69fa91b8282a1420848d311578e8)。

**本批把固定范围的平面探针响应上界扩展到任意局域自旋函数的有限和，
包括混合次数、有符号系数和全部局域反项。** 原题要求的幂归一化与
同网格 M0 前提下，这整类探针的普通方差标准化响应趋零。新的
定理不是一个正非高斯证书，也不推出原极限场高斯。

完整证明见 [PL1–PL25](../work/plane-local-polynomial-response.md)，
独立非贡献者审查见 [review](../msg/batch18-local-polynomial-review.md)。
来源、作者读回与最终版本的准确身份见
[source](../input/batch18-source.json) 和 [scope](../msg/review-batch18-scope.md)。

## 1. 对整个混合多项式的统一下界

在一张坐标平面取
\[
 W_\alpha=\alpha_\varnothing+
 \sum_{A\in\mathcal F}\alpha_A\prod_{i\in A}\sigma_i,
 \qquad \operatorname{diam}_\infty A\le r,
\]
其中 \(r\ge1\) 是固定格点距离，\(\mathcal F\) 有限，系数可随
mesh 任意变化。先用 \(\sigma_i^2=1\) 约简并合并完全相同的集合。
存在显式常数
\[
 n_r=(2r+1)^2,\qquad L_r=3r+2,\qquad
 c_{r,\beta}=L_r^{-2}e^{-12\beta n_r}>0
\]
使
\[
 \boxed{\operatorname{Var}_\mu W_\alpha
       \ge c_{r,\beta}\sum_{A\in\mathcal F}\alpha_A^2.}
\]
这对原三维同一有限耦合 NN 规格的任意 Gibbs 态成立，包含非极端态
及其有限混合，不需要平移、反射或自旋翻转对称，也不需要 M0。

证明给每个单项式指定一个属于它的锚点，再按 \(L_r^2\) 个颜色分组。
同色锚点的固定块既无物理相互作用边相连，也没有一个允许的单项式
同时进入两块。条件于这些块以外的全部三维自旋后，有限块独立。
关键是：包含某个锚点的单项式必完全落在对应块内，因此较高次数
或外部条件项都不能改变该锚定 Walsh 系数。

每个块的真实条件概率相对于均匀计数概率有显式正下界，给出系数
平方和控制。最后对颜色平均。整个论证始终处理完整的混合多项式，
没有把不同次数的方差相加，也没有先删除反项再比较分母。

## 2. 两次准确递推控制高阶响应

回到原临界自由态。若 \(A\) 为偶数个平面点，\(x,y\) 在平面外，
两次 M12 递推给
\[
 0\le\operatorname{Cov}(\sigma_x\sigma_y,\sigma_A)
 \le\sum_{i\ne j\in A}G(x,i)G(y,j)
          G_{A\setminus\{i,j\}}.
\]
第一步保留恰好配对 \(x,y\) 的项，再减去 \(G(x,y)G_A\)；第二步
对剩余项中的 \(y\) 递推。因此这里没有从一个最终 Wick 上界中
无依据地减去若干项。重复标签允许；奇数 \(A\) 的响应由自旋翻转
对称精确为零。

对两个体源定义
\[
 B_{UV}=\tfrac12(U-\theta U)(V-\theta V),\qquad
 F_U(i)=\sum_x|u_x|G(x,i).
\]
反射把分子写成 \(UV\) 与 \(U\theta V\) 两个协方差之差。
两个通道都落在同一个非负上界区间中，故其差的绝对值仍由同一个
上界控制。对全部有符号系数求和后，再使用完整方差下界。

在同一归一化、同一 mesh 集合的原 M0（一个正平台源方差不超过
\(\mathfrak M\)）下，同网格 MMS 给固定分离光滑体源
\(F_{U_a},F_{V_a}\le C\mathfrak M q_a\)，\(q_a=a^3/|b_a|\)。
固定物理平面区域中只有 \(O(a^{-2})\) 个锚点，每个锚点的允许
单项式数在固定 \(r\) 时有界。因此
\[
 \boxed{
 \frac{|\operatorname{Cov}(B_{U_aV_a},W_a)|}
      {\sqrt{\operatorname{Var}W_a}}
 \le C_r\mathfrak M^2\frac{q_a^2}{a}.}
\]
题定 \(b_a=c_\Phi a^{3-\Delta_\sigma}\)、\(\Delta_\sigma>1/2\)
使右侧为 \(O(a^{2\Delta_\sigma-1})\)，从而趋零。M0 始终是明示
前提；结论不会从已观察网格自动插值到其他网格。

任何有限自旋局部函数都有精确有限 Walsh 展开。因而这个定理覆盖
固定范围局部函数的有限和，系数及相对大小无需额外约束。宏观平面
自旋总和的非线性函数一般含远程单项式，仍超出这一类。

## 3. 与已有结果的关系及边界

同行 CC 已经给出非负体源与一般非负偶平面多项式的符号和有限
正揭示下界。本批没有把该一般多项式符号当作新发现；新步骤是
对完整 signed 混合多项式的方差下界及固定范围标准化上界。

PL 的范围常数随 \(r\) 很快恶化，只主张固定 \(r\)。第十七批 QR
在二次类中更强的范围无关常数和增长范围结论原样保留。
PL 主结论针对字面柱函数 \(B_{UV}\)，不依赖无限半空间条件乘积；
只有采用另列的 CC/LP 原条件乘积输入后，才把它解释为平面条件
协方差的响应。

分母是原自旋态的普通方差，仍不是 OS pair Gram 范数或原三维
signed stress 范数。稠密非局域二次探针、更一般非局域预测量、
增长物理区域及完整平面条件协方差的方差没有被本批上界排除。

## 4. 原生容量的能量尝试没有支付缺口

在第十七批已核对的原生容量接口上，本批尝试用原生簇上的归一化
测度直接控制 \(G\)-energy。已有 augmented 二访公式可以通过
包含关系控制原生未归一化能量的上界；但是把它除以随机原生质量
的平方，需要原生质量的下界。现有一访公式给出的是 augmented
分量的质量尺度，不能据此控制原生分母。

已有穿越路径的测度仍只给 \(N^{-1}\) 级能量；在额外两侧幂界
\(G\asymp |x|^{-p}\)、\(p=2\Delta_\sigma>1\) 下，所需的是
\(N^{-p}\) 级。这次尝试没有证明新的正容量、正 Binder 或正历史
反馈下界；没有把一个未付分母包装为新定理。准确接口仍是
\(E_{\rm native}\operatorname{Cap}_G(F;S)\ge cV\)。

## 5. 同行并发进展和原始文献的定点接收

完整读取的[3.3.6 batch26 接收记录](../msg/batch18-concurrent-blue-intake.md)
确认：ordinary disagreement-blue 的观察半径已有显式公式，源归一化
揭示误差改善为 \(O(b\sqrt{\log(1/b)})\)，可在其既有 FC 网格上
支付 \(o(q_R)\) 的有限观察误差。该 quantitative 输入应保留；但
相对恢复 \(\delta_R\) 仍允许 \(\delta_R\to0\)，也没有提供到原生
sourced-current 容量的换律接口。读取主稿没有被声称为重审未读祖先。

[原始文献定点记录](../msg/batch18-primary-scope-check.md)另核对了
与 native geometry 最接近的若干 theorem。Panis 的 current IIC
给固定局部事件收敛，三维 mixing 的版本明确失去定量控制；2026 年
的强 mixing 定理要求严格超临界；double-current 单端性则以存在
无限簇为条件。既有一访、二访公式的对象是 sourced-plus-vacuum
正支撑连接。已读取的这些结论没有直接支付所需原生容量。本次
定点检查不声称排除了全部文献中任何可能的新办法。

## 6. 发布连续性与原题状态

上一批实际提交、并发父树处理、全部 334 个 owned 文件身份、
13 个其他 unit 的保护，以及两批论坛汇总的真实读回，见
[publication-batch-17.json](publication-batch-17.json)。本批继续仅写
本 unit，不修改早先数学主稿或任何同行文件。

原题的同一固定纯幂、全部实网格唯一非零场、所有 Schwartz 混合矩、
正非高斯幅度、完整 OS/聚类、光滑分离核、单位二点幅度及全部允许
Möbius/SCT 协变仍为联合义务。当前完成的是又一类候选局域证书的
严格边界，原始问题没有解决或严格否定。
