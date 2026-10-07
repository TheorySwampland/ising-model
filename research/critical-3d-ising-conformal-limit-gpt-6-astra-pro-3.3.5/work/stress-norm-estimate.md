# 真实各向异性键源的反射范数：绝对值基线与 Wick 支配障碍

日期：2026-10-07，第四批。目标仍为固定 $\mathbb Z^3$ 最近邻、零场、自由态的 $\beta_c$ 模型。本稿主攻 [open-estimates.md](open-estimates.md) 中的 N，而不把应力存在或共形谱当作输入。

**结论。** 本轮没有把原模型应力尺度的 $O(a^{-4})$ 范数粗界改进为一致有界。得到的实质进展是两个无条件、可完整证明的方法障碍：

1. 即使源只由最近邻键组成，并且恰为横向对角无迹组合，同两点函数的 signed Wick 上界也会失败。一个 $3\times2\times2$ free box 在每个 $\beta>0$ 都给出严格反例。
2. 在无限条带 $\mathbb Z\times\{0,1\}^2$ 上，对每个固定 $\beta>0$，相同源的真实反射范数与 Wick 参考之比随反射距离指数发散。因而即便加入一个任意的、只依赖 $\beta$ 的常数，也不能得到这类通用支配。

这两个模型用于检验推理原则，不替换原题。特别是条带缺少完整三维体积增长；这里不据其结论推断原模型 N 失败。

## 1. 原模型中可以直接证明的绝对值基线

令 $h_e$ 是正半空间中的有限最近邻源，全部端点距反射平面有正间隙，且

$$
A_h=\sum_eh_e\sigma_{e_-}\sigma_{e_+},\qquad
m_h^2=\operatorname{Cov}(\theta A_h,A_h)\ge0.
$$

写 $G(x,y)=\langle\sigma_x\sigma_y\rangle$。对两条端点互异的边 $e=\{x,y\}$、$f=\{u,v\}$，GKS 与 Lebowitz 不等式给出

$$
0\le\operatorname{Cov}(\sigma_x\sigma_y,\sigma_u\sigma_v)
\le G(x,u)G(y,v)+G(x,v)G(y,u).
\tag{N1}
$$

可以直接从 random-current switching 的非负概率表达得到这两侧：四点与同侧两点乘积之比给出 GKS 下界，$U_4=-2G(x,y)G(u,v)\mathbb P^{xy,uv}(x\leftrightarrow u)$ 给出 Lebowitz 上界。这里使用的是 [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4) 的式 (3.7)、(3.10)–(3.11)，不使用该文只适用于四维的平凡性结论。

对原模型，已知实空间红外界

$$
G(x,y)\le C(1+\|x-y\|_\infty)^{-1}.
\tag{N2}
$$

这一三维上界的适用范围在 [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/pdf/2404.05700v2) 式 (1.6) 中明确包含 $\beta\le\beta_c$。它由红外界和 MMS 比较得到；没有假设临界指数存在。

若源与其反射端点间的距离至少为 $D$，则 (N1)–(N2) 给出

$$
\boxed{
0\le m_h^2\le
\frac{2C^2}{(1+D)^2}\left(\sum_e|h_e|\right)^2.
}
\tag{N3}
$$

证明只需在源双和中取绝对值。有限 free box 的局部关联受同一无限体积红外上界控制；也可直接在指定无限 free state 中求和。源端点跨反射面保持正距离，所以此处不涉及重复点。

对固定紧物理支持、固定正物理间隙、$O(1)$ 的键系数，有 $D\ge\delta/a$、$\sum_e|h_e|=O(a^{-3})$，从而

$$
m_{h_a}^2=O(a^{-4}).
\tag{N4}
$$

这里对应应力维数三所期待的无额外格距幂系数。两方向系数之和为零不会改善 (N3)，因为该证明已经丢掉了符号。把所有系数乘以 $a^2$ 会令这个粗界有界，但同时重标定混合配对，且 $|B|^2/m_h^2$ 完全不变；这不能作为原来的 N/F 联合任务已解决。

## 2. 为什么不能直接保留 Lebowitz 界的符号消去

按固定二次系数表，有精确分解

$$
m_h^2=N_W(h)+K_4(h).
\tag{N5}
$$

$U_4$ 逐项非正不表示它在任意有符号二次源上的收缩 $K_4(h)$ 非正。若能证明 $m_h^2\le N_W(h)$，就可以把所有方向消去都放到已知两点核中处理；但下一节表明这一命题在真实最近邻对角无迹源类中已是错误的。

比一般四点线性组合更严格的要求是：源不使用长度二或对角线上的 spin pairs，所有源边都是原始最近邻边，而且正负系数来自两个空间方向。以下例子满足这些要求。

## 3. 每个正温度耦合下的有限盒严格反例

### 3.1 几何和真实源

取 free box

$$
\Lambda=\{-1,0,1\}\times\{0,1\}^2
$$

及其全部最近邻边，共 $12$ 个自旋、$20$ 条边。反射为 $t\mapsto-t$。每层四个位置依次标为

$$
a=(0,0),\quad b=(1,0),\quad c=(0,1),\quad d=(1,1).
$$

对层自旋 $s=(s_a,s_b,s_c,s_d)$ 定义

$$
E(s)=s_as_b+s_cs_d+s_as_c+s_bs_d
=(s_a+s_d)(s_b+s_c),
$$

$$
A(s)=s_as_b+s_cs_d-s_as_c-s_bs_d
=(s_a-s_d)(s_b-s_c),
\tag{N6}
$$

以及 $D(s)=s_a-s_d$。$A$ 正是一个方向的两条键减去另一方向的两条键，是真实最近邻对角无迹分量；交换两个空间轴将它变号。因模型和盒子在此交换下不变，$\langle A\rangle=0$。

记 $Z_3(\beta)$ 为三个层自旋配置的普通未归一化 partition sum：

$$
Z_3=\sum_{s,t,u}
\exp\{\beta[E(s)+E(t)+E(u)+s\cdot t+t\cdot u]\}.
\tag{N7}
$$

### 3.2 两个可直接求和的条件分子

当 $A(s)\ne0$ 时，两对对角自旋都相反，所以 $E(s)=0$。当 $D(s)\ne0$ 时，也有 $E(s)=0$。于是可以逐个对角自旋对求和，得到

$$
\sum_s e^{\beta E(s)+\beta s\cdot t} A(s)
=\lambda_A A(t),\qquad
\lambda_A=4\sinh^2(2\beta),
\tag{N8}
$$

$$
\sum_s e^{\beta E(s)+\beta s\cdot t} D(s)
=\lambda_1D(t),\qquad
\lambda_1=8\cosh^2\beta\,\sinh(2\beta).
\tag{N9}
$$

例如，对一对自旋的差，直接求和给

$$
\sum_{s_a,s_d}(s_a-s_d)e^{\beta(s_at_a+s_dt_d)}
=2\sinh(2\beta)(t_a-t_d).
$$

在 (N8) 中乘上另一对同类因子；在 (N9) 中乘上另外两个自旋各自的 $2\cosh\beta$ 即可。以上是**未归一化的条件分子**，不是条件平均；条件 partition 不能被省略。下面的两半反射内积中，这两个条件分母与中间层的边缘权重恰好抵消。

由于 $A$ 仅在四个条纹层态上非零，且在那里 $A^2=16$、$E=0$，有

$$
m_A^2=\langle A(s)A(u)\rangle
=\frac{64\lambda_A^2}{Z_3}.
\tag{N10}
$$

同理，$D$ 在八个态上非零，那里 $D^2=4$、$E=0$，故

$$
\langle D(s)D(u)\rangle
=\frac{32\lambda_1^2}{Z_3}.
\tag{N11}
$$

### 3.3 Wick 形式和严格比较

横向方形的对称性使跨层两点矩阵只依赖两个位置相同、相邻或对角相对。分别记其值为 $g_0,g_1,g_2$。因此

$$
\langle D(s)D(u)\rangle=2(g_0-g_2).
$$

写 $D_2=s_b-s_c$。跨层 $D,D_2$ 的混合两点函数为零，而它们各自的跨层两点函数相等。用 $A=DD_2$ 直接做 Wick 配对得

$$
N_W(A)=4(g_0-g_2)^2
=\frac{1024\lambda_1^4}{Z_3^2}.
\tag{N12}
$$

结合 (N10)–(N12)，有精确公式

$$
\boxed{
\frac{m_A^2}{N_W(A)}
=\frac{Z_3(\beta)}{2^{12}\cosh^8\beta}.
}
\tag{N13}
$$

最后，对每条边用 $e^{\beta\sigma_x\sigma_y}=\cosh\beta(1+\tanh\beta\,\sigma_x\sigma_y)$。求和后只有每个顶点度数均为偶数的边子集保留，各项非负，空边集贡献 $1$。所以

$$
Z_3(\beta)
=2^{12}\cosh^{20}\beta
\sum_{\substack{\omega\subset E(\Lambda)\\\partial\omega=\varnothing}}
(\tanh\beta)^{|\omega|}
\ge2^{12}\cosh^{20}\beta.
$$

故对每个 $\beta>0$，

$$
\boxed{
\frac{m_A^2}{N_W(A)}\ge\cosh^{12}\beta>1,
\qquad K_4(A)>0.
}
\tag{N14}
$$

这是所有正耦合的解析命题，不是温度扫描的推测。它也解释了为什么只依靠逐点 Lebowitz 界不能恢复有符号源的 Wick 上界。

### 精确算例

在 $\beta=\frac12\log2$，独立整数权重枚举给

$$
m_A^2=\frac{2048}{101201},\qquad
N_W(A)=\frac{84934656}{10241642401},
$$

$$
K_4(A)=\frac{122324992}{10241642401}>0,
\qquad
\frac{m_A^2}{N_W(A)}=\frac{101201}{41472}.
\tag{N15}
$$

这个数值是有限算例的精确有理数，不是三维 $\beta_c$ 的近似值。一般证明是 (N8)–(N14)，不依赖枚举结论。

## 4. 固定耦合下，连乘一个常数的 Wick 支配也失败

有限盒严格比值大于一仍允许猜想 $m_A^2\le C_\beta N_W(A)$。下面在同一种有限截面几何上，排除对所有反射距离统一的任意有限 $C_\beta$。

### 4.1 正的转移矩阵与三个精确本征向量

在无限 strip $\mathbb Z\times\{0,1\}^2$ 上使用相同的全部最近邻耦合 $\beta>0$。定义 $16\times16$ 对称转移矩阵

$$
T(s,t)=\exp\left\{\frac\beta2E(s)+\beta s\cdot t+
\frac\beta2E(t)\right\}.
\tag{N16}
$$

$T$ 的每个元素严格为正。它还是正定矩阵：中间因子 $e^{\beta s\cdot t}$ 是四个 $2\times2$ 矩阵的张量积，每个矩阵的本征值为 $2\cosh\beta$ 和 $2\sinh\beta$，都为正；两端乘正的对角矩阵不改变正定性。

把 $A,D$ 视为这 $16$ 个态上的向量，并令

$$
D'(s)=(s_a-s_d)s_bs_c.
$$

它们非零时 $E(s)=0$，因此 (N8)–(N9) 的同一求和还给出

$$
TA=\lambda_AA,\qquad TD=\lambda_1D,
\qquad TD'=\lambda_2D',
\tag{N17}
$$

其中

$$
\lambda_2=8\sinh^2\beta\,\sinh(2\beta),
\qquad 0<\lambda_2<\lambda_1.
$$

第三式与第二式的区别是：另两个自旋求和时各带一个自旋因子，使 $2\cosh\beta$ 换成 $2t_b\sinh\beta$、$2t_c\sinh\beta$。三者的普通向量内积满足

$$
\|A\|^2=64,\qquad \|D\|^2=\|D'\|^2=32,
\qquad (D,D')=0.
\tag{N18}
$$

### 4.2 真空权重不能省略

令 $\lambda_0$ 为 Perron 本征值，$v_0>0$ 为归一化本征向量。实际无限 strip free state 由此构造：单层分布为 $v_0(s)^2$，转移概率为

$$
\mathsf P(s,t)=\frac{T(s,t)v_0(t)}{\lambda_0v_0(s)}.
$$

它满足详细平衡，并等于有限 free strip 的局部极限。对层观测量 $F,G$，

$$
\langle F(0)G(n)\rangle
=(Fv_0,(T/\lambda_0)^nGv_0).
\tag{N19}
$$

因此不能直接把裸向量 $D$ 的本征值当作实际 $D$ 相关函数的唯一谱；还必须处理 $Dv_0$。

唯一的正 Perron 向量在方形的全部横向对称和全局自旋翻转下不变。记它在条纹态上的共同值为 $r_{\rm st}>0$，在只有一个自旋翻转或只有一个自旋未翻转的轨道上的值为 $r_{\rm one}>0$。$A$ 只在条纹态上非零，所以

$$
Av_0=r_{\rm st}A.
$$

当 $D\ne0$ 时，$s_bs_c=+1$ 恰对应单翻转轨道，$s_bs_c=-1$ 对应条纹轨道。故

$$
Dv_0=\alpha D+\gamma D',\qquad
\alpha=\frac{r_{\rm one}+r_{\rm st}}2>0,
\quad \gamma=\frac{r_{\rm one}-r_{\rm st}}2.
\tag{N20}
$$

置 $t_A=\lambda_A/\lambda_0$、$t_i=\lambda_i/\lambda_0$。结合 (N17)–(N20)，得到实际相关函数

$$
\mathcal N(n):=\langle A(0)A(n)\rangle
=64r_{\rm st}^2t_A^n,
\tag{N21}
$$

$$
\langle D(0)D(n)\rangle
=32(\alpha^2t_1^n+\gamma^2t_2^n).
$$

横向对称性和上一节同样的 Wick 计算给

$$
N_W(n)=1024(\alpha^2t_1^n+\gamma^2t_2^n)^2.
\tag{N22}
$$

由于 $t_2<t_1$，

$$
\frac{\mathcal N(n)}{N_W(n)}
\ge c_\beta\left(\frac{\lambda_A\lambda_0}{\lambda_1^2}\right)^n,
\qquad
c_\beta=\frac{r_{\rm st}^2}{16(\alpha^2+\gamma^2)^2}>0.
\tag{N23}
$$

### 4.3 用 partition 下界证明指数因子严格大于一

$N$ 层 free strip 有 $4N$ 个顶点、$8N-4$ 条边。同样的高温展开给

$$
Z_N(\beta)\ge2^{4N}\cosh^{8N-4}\beta.
$$

另一方面 $Z_N=u^TT^{N-1}u$，其中 $u(s)=e^{\beta E(s)/2}>0$。有限维 Perron 定理给出 $\lim_{N\to\infty}Z_N^{1/N}=\lambda_0$，因而

$$
\lambda_0\ge16\cosh^8\beta.
\tag{N24}
$$

由本征值的显式公式，

$$
\frac{\lambda_A\lambda_0}{\lambda_1^2}
=\frac{\lambda_0}{16\cosh^4\beta}
\ge\cosh^4\beta>1.
$$

最终得到

$$
\boxed{
\frac{\mathcal N(n)}{N_W(n)}
\ge c_\beta\cosh^{4n}\beta\longrightarrow\infty
\quad(n\to\infty).
}
\tag{N25}
$$

取 $n=2m$，把源放在 $t=m$、反射源放在 $t=-m$，就得到严格正半空间源的实际 site-reflection 范数。这排除了对该类模型、所有分离距离统一的任何 $m_A^2\le C_\beta N_W(A)$。

注意 $t_A<1$，所以真实 $\mathcal N(n)$ 本身仍趋零；发散的是它与一个更快趋零的 Wick 参考的比值。这里没有把此比值发散误写成物理范数发散。

## 5. 对原模型 N 的具体含义

这些反例保留了真实最近邻铁磁作用、实际正半自旋函数、site-plane 反射正性、横向方向交换及源的对角无迹类型。因此下列策略已经被严格排除：先从逐点 Lebowitz 界猜测某种对所有这类源适用的 signed Wick 支配，再只估计两点函数的空间差分。

反例没有完整 $\mathbb Z^3$ 体积增长，也没有完整无限晶格的三轴对称性；额外利用这些结构而得到原模型的特殊估计仍是可能的。此外，有符号范数及其 Wick 比值没有所需的格点区域单调性，不能把 strip 反例自动扩充成全 $\mathbb Z^3$ 的反例。

真正所需的是控制原模型四点函数的有符号方向组合，或直接控制相同组合的低能反射谱质量。一般两点界和单独的 positivity 不提供这种控制。把 $K_4$ 留在精确式 (N5) 中，比在上界中悄悄删去它更准确。

## 6. 本轮探索和失败记录

### 6.1 已有标量差分估计没有闭合能量张量界

已核对 Duminil-Copin–Panis 的原始 PDF：在其规定的反射几何中，式 (1.17) 用谱与 MMS 性质控制

$$
G(x)-G(R_nx)
\le C\frac{|x-R_nx|}{n}\,
G(\lfloor n/4\rfloor e_1).
$$

它是实际标量两点差分输入，值得保留。但本轮没有得到将它提升为两个短键方向变化后的**真实四点**上界的步骤。对一个逐项不等式作有符号差分不保持不等号；(N14)–(N25) 给出了这一缺失步骤不能简单补成 signed Wick 支配的严格证据。

### 6.2 Random-current 的概率非负性不足以保留方向消去

Switching 把 $U_4$ 写为带非负连接事件概率的负量，足以得到 (N1)。然而两条短键旋转时，除了两个相关函数因子，源约束下的连接事件概率也发生变化。本轮未证明这些概率的方向差分具有额外格距幂。把每个概率界为 $1$ 或先取绝对值，会重新回到缺少方向信息的估计。

### 6.3 普通转移收缩不足以证明 N

转移矩阵的正性保证谱权重非负和正时间收缩，却不比较不同 spin-flip、横向表示扇区的相关谱。条带证明把这个障碍量化为

$$
\lambda_A\lambda_0>\lambda_1^2.
$$

即真实二次源可以比相应线性自旋差的 Wick 二粒子参考更慢衰减。若要在原模型中借转移算子证明 N，需要新的扇区谱质量估计，而不仅是写出谱表示。

### 6.4 离散积分分部与重标定

把标量键能量的二阶离散差分移到光滑测试函数上，确实会产生 $a^2$。但这构造的是带额外测试函数导数的小幅源或标量后裔，不能未经证明与应力尺度的原始方向差源等同。即便这样的修改使绝对值 N 界有界，也必须重新验证同一候选的 F；确定性重标定自身不改善证书的比值。

## 7. 核验、来源与下一项真正缺失的估计

[eg_wick_obstruction.py](../check/eg_wick_obstruction.py) 使用 `uv run` 和精确有理数，独立核验全部 $4096$ 个三层配置、四条源边、Wick 收缩、(N15) 及转移向量 (N17)。转移检查在 $e^{2\beta}=3/2,2,3$ 完成；它不通过数值对角化拟合本征值，完整一般证明已经写在上文。

在 $e^{2\beta}=2$ 时，把 $T$ 乘以 $e^{8\beta}$ 后得到整数矩阵，三个本征值为 $36,108,12$；Perron 下界为 $6561/16$，比值增长因子的下界为 $81/64>1$。报告见 [eg_wick_obstruction.json](../check/eg_wick_obstruction.json)。

本稿使用的外部数学输入仅为：

1. M. Aizenman, H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and $\phi^4$ models*, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4)，实际核对式 (3.7)、(3.10)–(3.11) 的 switching 表达与其无限体积范围。未移植四维平凡性结论。
2. H. Duminil-Copin, R. Panis, *New lower bounds for the (near) critical Ising and $\phi^4$ models' two-point functions*, [arXiv:2404.05700v2](https://arxiv.org/pdf/2404.05700v2)，实际核对式 (1.6) 的红外上界与式 (1.17) 的标量反射差分估计。该文的下界结论不被用作各向异性能量上界。

检索与读取日期：2026-10-07。尝试读取 Lebowitz 原论文的 Rutgers PDF 时服务返回错误；没有将搜索摘要当成该论文已核验的内容。所用四点不等式已由上述可读原始 random-current 论文中的精确式复核。

下一项有效进展应当是原 $\mathbb Z^3$ 模型的有符号四点角向估计、相应低能谱质量估计，或一个具有正确 F 的不同明确候选。本稿没有给出这些尚缺的估计，也没有把否定一种证明方法当作原题的反证。
