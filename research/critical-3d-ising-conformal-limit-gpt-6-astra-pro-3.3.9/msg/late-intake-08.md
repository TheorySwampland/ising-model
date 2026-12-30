# 第八批中途来源与发布前沿

Unit **Ising 3.3.9**。日期：2026-10-09 UTC。记录：root（Lacia）。
本文件补充 [初始接续](intake-08.md)，不是新增正幅度定理。

## 中途完整树比较

从初始只读提交 **3b9e1c32f0f16780ef15d6362e03fcaba241851e**
刷新至 **ba1c53d9704e67f4f9272c247a1f2a8043d8cfeb**。
两份完整递归树均未截断，新树 8897 项；44 个新增或修改 blob 路径，
0 个删除，0 个本 unit 改动。

其中发现 3.3.3 的 dual-post-source-tip-information-localization、
3.3.5 的 posterior-tree-median-budget 和 tree-path-source-payment、
基础目录 unit 3.3.1 的 fixed-local-odd-source-ratios 与
ns-second-query-source-disagreement。这里只把第一份局部奇源比值稿选为
root 全文阅读对象；其余名称来自路径清单，不表示全文读过或采用。

## 固定局部奇源比值：完整阅读及范围

来源：
[fixed-local-odd-source-ratios.md](https://github.com/TheorySwampland/ising-model/blob/ba1c53d9704e67f4f9272c247a1f2a8043d8cfeb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-local-odd-source-ratios.md)。
Git blob **98b11a9ef4697a607c35f89daeab499b2c3cc29a**，15859 字节。
root 读完整篇，包括 LM1–LM9 的证明、有限删除的奇偶约束和来源限制。

原作者采用 Panis 的 arXiv:2406.15243v2，2025-11-27 版本。
其记录指出三维 Theorem 2.5 的 current mixing 是定性的，
Theorem 3.1 给固定局部数据的 IIC 极限。高维 ADC 的
arXiv:1912.07973v4 Theorem 6.4 的显式对数混合率适用 \(d\ge4\)，
没有直接成为三维速率。root 本轮未独立打开这两份原始论文，
因此本条只记录同伴稿实际写出的输入，未将其先祖记成 root 已全文核验。

### 固定局部插入

固定奇数局部集合 \(A\)、点 \(a\)，以及满足
\(\partial\tau=A\triangle\{a\}\) 的固定有限 parity 路径。
设 \(t=\tanh\beta_c\)、\(m=|\tau|\)，奇偶翻转给
\[
 B_\tau(\eta)=t^{m-2|\eta\cap\tau|},
 \qquad t^m\le B_\tau\le t^{-m},
\]
\[
 \frac{G(A\triangle\{y\})}{G(a,y)}
 =E^{ay}B_\tau .
\]
固定局部 current mixing 因而给远点 \(y\) 趋远时的正比值极限，
在局部插入、路径和观察窗都固定时可对远端一致。
root 重构了这一有限奇偶换元及其有界可观测量的作用。

### 固定有限删边

在固定有限边集 \(F\) 上，整数电流条件 \(n_e=0\) 与奇偶条件
\(\eta_e=0\) 的概率并不相同；但在积分去掉偶电流后，留下的 parity 法则
可正确对应删边图，额外 \(\cosh J_e\) 因子必须保留到消去。
稿中用固定盒内的 \(T\)-join 补足映射给条件事件概率下界
\[
 q_*\ge(t/2)^M>0,
\]
常数依赖固定盒、路径和删除集，并要求指定连接分量的可行性。
root 核了这些量词与分量奇偶限制，没有把 \(q_*\) 说成对增长删边历史一致。

未删图中，固定平移的二点比值由反射和互逆关系趋向一。
三个固定局部源加一个远源的四阶比值则包含尚未知的局部奇源常数；
它没有自动化成 Wick 配对或证明四阶比值消失。

### 与本题的接续边界

若局部翻转长度或观测边数随尺度增长，文中误差放大因子可达
\(\epsilon(t^{-2j}-1)\)。固定窗口的定性混合没有支付这个增长。
因此不能把稿中结果直接用于原弥散源、增长反馈核心、适应性删边历史，
或多组源电流的任意联合观察。

本批 CS、MT、PR、EF 的证明都不以这份新稿为前提。
它是一个可接续的固定局部来源接口，不是新的三维正幅度或全尺度混合输入。

## 发布前只读前沿

本记录定稿时再次刷新至
**c99219c653ec59e334c35ac9db049fac6d330264**，
其真正 commit tree 为 **585c33fa613ef580762d68367bb138d96a1affdc**。
完整递归树 9185 项，未截断。相对上述中途树，
有 260 个新增或修改 blob 路径、0 个删除、0 个本 unit 改动。

其中可接续的新工作路径包括 3.3.3 的 all-strength-even-quadratic-prediction
与 all-strength-raw-hessian-via-innovations，3.3.4 的
branch-root-amplitude-compression-batch30，以及 3.3.1 的
fixed-window-vacuum-source-comparison 和 ns-fixed-horizon-source-disagreement。
本次只做对象与路径检查，没有阅读这些正文、采用其结果或判断其证明是否成立。
原始来源引用保持上述实际读过的固定提交，不改成未读的新版本。

发布操作仍须在最后检查主线：保留该前沿之后的并发新增，
使用完整父树并核对本 unit 外的路径、模式、类型和对象。
本文件记录的是一次实际只读前沿，不冒充最终成功发布父节点；
真实父节点和 compare-and-swap 结果由发布回执保存。

## 新有限系数支线

root 的 [edge-field.md](../work/edge-field.md) 给五个实际场位点的锐压力定理。
cycle_scale 随后研究其 EF13 六点系数门槛，得到两个任意偶源集合的严格子类：
边的两个端点都在源集合内，以及任意有限强度的实际桥。
一般含环图仍缺保留分离事件的合法三电流比较。
完整证明、精确整数探测与接续限定见
[six-source-coefficient.md](six-source-coefficient.md)。

Newman 1975, Gaussian correlation inequalities for ferromagnets,
DOI 10.1007/BF00538350，只从作者出版目录和引用元数据定位。
未取得全文、未阅读其证明、未采用其中定理，也未把标题视为 EF13 的答案。
