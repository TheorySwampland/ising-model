# 度四局部铁磁条件均值的三次系数可为正

日期：2026-10-06。独立短稿；不修改已交审的 `batch10-normalization-local-amputation.md`。以下仅否定“所有铁磁局部条件均值的三次 Walsh 系数都非正”这一外推，不是否定任意一腿四点 cone，也不涉及均匀临界三维格点的实际系数。

## 精确命题

取一个度四顶点 \(x\)，前三个邻居的耦合都为 \(a>0\)，第四个邻居的耦合为 \(H>0\)。局部 DLR 条件均值是

\[
m_x(s_1,s_2,s_3,s_4)=\tanh\big(a(s_1+s_2+s_3)+Hs_4\big).
\]

令 \(d_{123}=2^{-4}\sum_{s\in\{-1,1\}^4}s_1s_2s_3m_x(s)\)。则

\[
\boxed{\displaystyle
d_{123}=\frac{\sinh^3(2a)\,[\cosh(2H)-2\cosh(2a)]}
{[\cosh(6a)+\cosh(2H)]\,[\cosh(2a)+\cosh(2H)]}.}
\tag{1}
\]

因此 \(d_{123}>0\) 当且仅当 \(\cosh(2H)>2\cosh(2a)\)。每条耦合都严格铁磁、有限。

### 完整推导

先对 \(s_4\) 均匀平均。若 \(z=a(s_1+s_2+s_3)\)，由双曲恒等式得到

\[
f(z)=\tfrac12[\tanh(z+H)+\tanh(z-H)]
=\frac{\sinh(2z)}{\cosh(2z)+\cosh(2H)}.
\]

对剩下三个自旋按正自旋个数求和，利用 \(f\) 为奇函数，

\[
d_{123}=\frac{f(3a)-3f(a)}4.
\]

设 \(S=\sinh(2a)\)、\(C=\cosh(2a)\)、\(K=\cosh(2H)\)。采用 \(\sinh(6a)=3S+4S^3\)、\(\cosh(6a)=4C^3-3C\)、\(S^2=C^2-1\)，上式分子乘四后为

\[
(3S+4S^3)(C+K)-3S(4C^3-3C+K)
=4S^3(K-2C).
\]

这就证明 (1) 及其符号判据。

## 一个完整有理实例

取 \(\tanh a=1/2\)、\(\tanh H=9/10\)。这时 \(\cosh(2a)=5/3\)、\(\cosh(2H)=181/19\)，且

\[
d_{123}=\frac{107312}{1885609}>0.
\tag{2}
\]

以下是直接在十六个邻居配置上检验定义的有理证书，已用 `uv run --offline python` 运行通过；它不依赖双曲函数浮点求值。

```python
from fractions import Fraction as F
from itertools import product
from math import prod

T = [F(1,2)] * 3 + [F(9,10)]
d = F(0)
for s in product((-1,1), repeat=4):
    p = prod(1 + t*x for t,x in zip(T,s))
    q = prod(1 - t*x for t,x in zip(T,s))
    d += s[0]*s[1]*s[2]*(p-q)/(p+q)/16
assert d == F(107312,1885609) > 0
print(d)
```

## 这排除了什么，没有排除什么

度三邻居三源的正残差公式只含一个三次单项式，并使用其系数严格负。度四已有四个三次单项式，且其中一个系数可以变号，所以不能将度三证明靠“所有三次系数同号”直接推广。

这个例子可以直接放在五点星形树上。树的四点 cone 本来成立；正的局部三次系数本身不是 cone 的反例。事实上，若前三叶子为 \(a,b,c\)，树边的 \(t_i=\tanh J_{xi}\) 给出

\[
D^{abc}=2t_at_bt_c\,G_{\cdot x},\qquad
QD^{abc}=2t_at_bt_c\,e_x\ge0.
\]

这是因为根处 \(D_x^{abc}=2t_at_bt_c\)，而每片叶子的第一腿多一个对应边因子。第四条边的系数任意，不改变此结论。因此本例准确定位的是局部 Walsh 符号外推的失败；完整条件均值中的其他三次项仍可共同保持四点 cone。

本短稿为直接有限配置和初等代数证明，不采用外部文献定理。
