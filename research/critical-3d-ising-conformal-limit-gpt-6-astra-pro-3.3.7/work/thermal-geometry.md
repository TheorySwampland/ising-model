# TG：正能量插入的 Gaussian 行列式预算与临界向上有限盒温度比较

Unit：Ising 3.3.7。批次：010。作者分支：thermal_geometry010。

状态：作者证明，待非参与者独审；完整三维问题仍 OPEN。本稿的主要接口是：用临界有限盒的协方差，控制向上增加最近邻逆温后**整个自旋配置的概率律**。终点可高于临界点，但没有先在该终点取无限体积极限。“向上”始终指逆温 \(\beta\) 增大。

完整目标仍是 ENTRY 和 input 中的原三维最近邻临界自由态、固定纯幂规范、全实网格、全实 Schwartz 混合矩、非 Gaussian、完整 OS 与聚类，以及分离点光滑关联函数的全部有限像 Möbius 协变。本稿不把有限盒或标量比较认作完整目标。

## 1. 取舍与确切输入

最初独立探索了热力学长度、源依赖 Fisher 评分，以及 FK 细簇到粗簇的源质量随机着色。后者给出正源鞅和同一正包络控制的有符号源耦合。随后全文核读同级 unit 3.3.9 已发布的 FT、TS 主稿，发现正源大小偏置鞅、共同包络配置耦合及温度应用已有实质先例，故停止把它们作为新成果。§11 记录这个取舍。

保留方向以经典零场铁磁 Gaussian 配对为输入，把“逐项非负、但矩阵可不定”的能量插入转成 Gaussian 二次型行列式。这属于已知 Gaussian 二次型矩母函数方法的应用；只主张下述完整证明、常数和原模型量词，不主张历史首创。

实质输入为：

1. 有限零场铁磁 Ising 的随机流切换及 GKS 正性/耦合单调性；§3 重述并证明所需配对递推。
2. 原临界最近邻三维模型的红外界加 MMS 点态比较：
   \[
   G_c(x)\le \frac{C_{\rm IR}}{1+|x|_\infty},\qquad C_{\rm IR}\ge1.           \tag{TG1}
   \]
   采用 Duminil-Copin–Panis，arXiv:2404.05700v2，公式 (1.6)。有限距离及范数常数吸收到 \(C_{\rm IR}\)。不输入临界指数值、数值 \(\beta_c\) 或无限易感率有限性。

本次全文复核本 unit 的 work/radial-spatial.md 与完整 review-radial-spatial.md，作为不把行列式端点当作新非 Gaussian 机制的校准。Gaussian 配对依赖只精读 work/gaussian-wells.md 第 6 节（原 LF393–470）及 msg/review-gaussian-wells.md 第 5 节（原 LF143–183）；没有重跑其程序，也不声称重新读了那两个文件的其余全文。

## 2. 有限模型、矩阵规范与真实扰动

有限顶点集 \(V\) 上，所有耦合有限的零场铁磁 Ising 为
\[
\mu_0(\sigma)=Z_0^{-1}\exp\{\tfrac12\sigma^{\mathsf T}J\sigma\},
\qquad \sigma\in\{-1,+1\}^{V},\quad J_{xy}=J_{yx}\ge0\quad(x\ne y).          \tag{TG2}
\]
每条无向边在指数中只计一次；对角元只给常数。没有固定自旋或外场。

设 \(R\) 对称且**逐项非负**，允许非负对角元，定义
\[
E_R(\sigma)=\tfrac12\sigma^{\mathsf T}R\sigma,\qquad
\mu_s=\frac{e^{sE_R}}{\mu_0(e^{sE_R})}\mu_0,\qquad s\ge0.                   \tag{TG3}
\]
于是实际耦合为 \(J+sR\)。条件不是 \(R\succeq0\)；最近邻邻接矩阵通常有负特征值。

记
\[
G_{xy}=\mu_0(\sigma_x\sigma_y),\quad
K=G^{1/2}RG^{1/2},\quad b=\|K\|_{\rm op},\quad
T=\operatorname{Tr}K^2=\operatorname{Tr}(GRGR).                            \tag{TG4}
\]
\(G\) 实对称、正定、逐项非负、对角元为 1。正定性来自每个自旋配置均有正概率：非零线性形式不可能在所有配置上为零。\(K\) 可不定，\(b,T\ge0\)。定义
\[
e_0=\mu_0(E_R)=\tfrac12\operatorname{Tr}(RG)
                 =\tfrac12\operatorname{Tr}K,\qquad
g(s)=\log\mu_0\!\left(e^{s(E_R-e_0)}\right).                              \tag{TG5}
\]
\(R=0\) 时以下比较均为等号。

## 3. TG-A：能量矩与 Gaussian 行列式

**命题 TG-A。** 在 (TG2)–(TG5) 下，对 \(s\ge0,\ sb<1\)，
\[
\begin{split}
\mu_0(e^{sE_R})&\le\det(I-sK)^{-1/2},\\
0\le g(s)&\le F(s):=-\tfrac12\log\det(I-sK)
                         -\tfrac s2\operatorname{Tr}K
            \le \frac{Ts^2}{4(1-bs)}. 
\end{split}                                                             \tag{TG6}
\]
特别地，
\[
\operatorname{Var}_{\mu_0}(E_R)\le T/2.                                   \tag{TG7}
\]

### 3.1 配对输入，含重复顶点

任意带标签的 \(2k\) 个顶点 \(x_1,\ldots,x_{2k}\)，含重复值，满足
\[
\mu_0\!\left(\prod_{i=1}^{2k}\sigma_{x_i}\right)
\le \sum_{\pi\ {\rm pairing}}\prod_{\{i,j\}\in\pi}G_{x_ix_j}.                \tag{TG8}
\]
所需有限图证明如下。

先设顶点两两不同，写 \(A=\{x_1,\ldots,x_{2k}\}\)。整数流 \(n\) 在无向边上取非负整数，权重 \(w(n)=\prod_eJ_e^{n_e}/n_e!\)，奇度顶点集为 \(\partial n\)，写 \(Z_A=\sum_{\partial n=A}w(n)\)。自旋展开给出 \(\mu_0(\sigma_A)=Z_A/Z_\varnothing\)。

取独立流，源为 \(A,\varnothing\)。对 \(x,y\in A\)，切换恒等式是
\[
Z_AZ_\varnothing\,{\mathbb P}_{A,\varnothing}(x\leftrightarrow y)
       = Z_{\{x,y\}} Z_{A\setminus\{x,y\}}.                               \tag{TG9}
\]
连通性指两流和的占用图。按总流证明：把流单位标号，用两种颜色记录分配；固定一条只依赖总流的 \(x\)-\(y\) 路径并交换其颜色，同时改变两种颜色在 \(x,y\) 的奇偶度，保留权重。右侧连通事件自动成立，因为其中一个流有源 \(\{x,y\}\)。此为保权双射。若相应总流质量为零，恒等式按未归一化形式解释。

两流和的每个连通分量含偶数个 \(A\) 顶点，故包含 \(x\) 的分量至少再含一个 \(A\setminus\{x\}\) 顶点。对这些 \(y\) 的连通指示函数求和至少为 1。由 (TG9) 得
\[
\mu_0(\sigma_A)\le\sum_{y\in A\setminus\{x\}}
             G_{xy}\,\mu_0(\sigma_{A\setminus\{x,y\}}).                   \tag{TG10}
\]
递归即为配对和。

若有两个标签取同一顶点，左侧用 \(\sigma_x^2=1\) 删去它们，再用较低阶结论。右侧完整配对包含“这两个标签互配”的子族，该因子为 \(G_{xx}=1\)，其余因子非负。低阶上界不超过完整配对和。对阶数归纳完成 (TG8)。

### 3.2 系数正性与不定 Gaussian 二次型

令 \(Z\sim N(0,G)\)。Wick 公式把 (TG8) 右侧写为 \(\mathbb E\prod_iZ_{x_i}\)。因 \(R\) 逐项非负，\(E_R^k\) 展开的单项式系数非负，所以每个整数 \(k\ge0\) 都有
\[
\mu_0(E_R^k)\le
       \mathbb E\left(\tfrac12 Z^{\mathsf T}RZ\right)^k.                  \tag{TG11}
\]
\(E_R\) 本身可以取负值，\(R\) 也可以不定；使用的是多项式系数正性，不是逐配置二次型比较。

写 \(Z=G^{1/2}Y\)，\(Y\sim N(0,I)\)，并正交对角化 \(K\)，特征值 \(\lambda_i\)。于是
\[
Q:=\tfrac12Z^{\mathsf T}RZ\stackrel d=\tfrac12\sum_i\lambda_iY_i^2.
\]
在 \(sb<1\) 时，
\(\exp(s|Q|)\le\exp(\tfrac s2\sum_i|\lambda_i|Y_i^2)\) 可积，故 Gaussian 指数级数绝对可求和。有限 Ising 端亦如此。对 (TG11) 乘 \(s^k/k!\) 求和得到
\[
\mu_0(e^{sE_R})\le\mathbb E(e^{sQ})
                 =\prod_i(1-s\lambda_i)^{-1/2}.
\]
Gaussian 积分的实际条件是所有 \(1-s\lambda_i>0\)；负特征值不阻止正参数积分。本稿统一用更方便绝对级数及余项估计的充分条件 \(sb<1\)，没有丢掉负特征值。

两端一阶矩完全相等，均为 \(\tfrac12\operatorname{Tr}K\)。取对数并减相同一阶项得到 (TG6) 的中间界；Jensen 给出 \(g(s)\ge0\)。逐特征值有
\[
-\log(1-s\lambda)-s\lambda
\le\sum_{k\ge2}\frac{|s\lambda|^k}{k}
\le\frac{s^2\lambda^2}{2(1-sb)}.
\]
求和再乘 \(1/2\) 得常数 \(1/4\)。零点二阶展开，或直接应用 (TG8)，给出 (TG7)。

没有声称中心能量的每个矩受 Gaussian 中心矩支配，也不能把函数上界 \(g\le F\) 任意二阶微分，声称在 \(s>0\) 有 \(g''(s)\le F''(s)\)。

## 4. TG-B：整个配置律的距离与相对熵

明确采用
\[
\operatorname{TV}(P,Q)=\sup_A|P(A)-Q(A)|
  =\tfrac12\sum_\sigma|P(\sigma)-Q(\sigma)|,\quad
H^2(P,Q)=1-\sum_\sigma\sqrt{P(\sigma)Q(\sigma)}.                            \tag{TG12}
\]
\(H^2\) 是平方根密度 \(L^2\) 距离的一半。密度为
\[
L_s=\frac{d\mu_s}{d\mu_0}
       =\exp\{s(E_R-e_0)-g(s)\}.                                         \tag{TG13}
\]

**命题 TG-B。** 若 \(s\ge0,\ 2bs<1\)，定义
\[
q(s)=\frac{Ts^2}{1-2bs},\qquad \epsilon(s)=\sqrt{e^{q(s)}-1}.
\]
则
\[
\begin{split}
\log(1+\chi^2(\mu_s\Vert\mu_0))&=g(2s)-2g(s)\le q(s),\\
\|L_s-1\|_{L^2(\mu_0)}&\le\epsilon(s),\\
\operatorname{TV}(\mu_s,\mu_0)&\le\tfrac12\epsilon(s).
\end{split}                                                             \tag{TG14}
\]
只要求 \(sb<1\) 时已有
\[
\begin{split}
H^2(\mu_s,\mu_0)&\le\frac{Ts^2}{8(1-bs)},\\
\operatorname{TV}(\mu_s,\mu_0)&\le\frac{s\sqrt T}{2\sqrt{1-bs}},\\
D(\mu_0\Vert\mu_s)&=g(s)\le\frac{Ts^2}{4(1-bs)}.
\end{split}                                                             \tag{TG15}
\]
若 \(2bs<1\)，还可用
\[
D(\mu_s\Vert\mu_0)\le\log(1+\chi^2(\mu_s\Vert\mu_0))\le q(s).               \tag{TG16}
\]

**证明。** (TG13) 给出 \(\mu_0(L_s^2)=\exp\{g(2s)-2g(s)\}\)；用 \(g(s)\ge0\) 及 (TG6) 得 (TG14)。\(L^1\)-\(L^2\) 比较给出 TV 常数 \(1/2\)。

亲和度的精确式为
\[
\sum_\sigma\sqrt{\mu_s(\sigma)\mu_0(\sigma)}
       =\exp\{g(s/2)-g(s)/2\}.                                           \tag{TG17}
\]
由 \(0\le g(s/2)\le g(s)/2\) 与 \(1-e^{-u}\le u\)，得到 \(H^2\le g(s)/2\)。Cauchy–Schwarz 给出
\(\operatorname{TV}\le\sqrt{1-\mathrm{affinity}^2}\le\sqrt{2H^2}\)，遂得 (TG15) 的距离界。反向相对熵用 \(\mu_0(E_R-e_0)=0\)。正向相对熵用 \(\mu_s\) 下的 Jensen：
\(\mu_s(\log L_s)\le\log\mu_s(L_s)=\log\mu_0(L_s^2)\)。这里没有对行列式上界求导。证毕。

## 5. TG-C：共同包络下任意固定阶有符号源矩

对有限配置上的任意实或复函数 \(F\)，(TG14) 给出
\[
|\mu_s(F)-\mu_0(F)|
 \le\epsilon(s)\sqrt{\mu_0(|F-\mu_0F|^2)}
 \le\epsilon(s)\sqrt{\mu_0(|F|^2)}.                                       \tag{TG18}
\]
它控制整个配置律，不只控制单个磁化量。

取 \(a_x\ge0,\ a\not\equiv0\)，及实有符号系数
\(|b_{i,x}|\le c_i a_x,\ c_i\ge0\)。令
\[
M_a=\sum_xa_x\sigma_x,\quad M_i=\sum_xb_{i,x}\sigma_x,\quad
v=\mu_0(M_a^2)>0.
\]
对每个整数 \(m\ge1\)，
\[
\frac{|\mu_s(\prod_{i=1}^mM_i)-\mu_0(\prod_{i=1}^mM_i)|}{v^{m/2}}
 \le \sqrt{(2m-1)!!}\,\epsilon(s)\prod_{i=1}^m c_i.                        \tag{TG19}
\]
证明：先对 \(\mu_0(M_i^{2m})\) 展开，将系数替为绝对值，再用非负关联函数与 (TG8)，得
\(\mu_0(M_i^{2m})\le c_i^{2m}(2m-1)!!v^m\)。
Hölder 给出
\(\mu_0(\prod_iM_i^2)\le(2m-1)!!v^m\prod_ic_i^2\)，再用 (TG18)。
这没有使用错误的逐配置比较 \(|M_i|\le c_i|M_a|\)，也不以可能很小的有符号源方差为分母。

记 \(v_s=\mu_s(M_a^2)\)。GKS 给出 \(v_s\ge v\)，而
\(\mu_0(M_a^4)\le3v^2\) 给出
\[
0\le (v_s-v)/v\le\sqrt2\,\epsilon(s).                                     \tag{TG20}
\]
四阶的直接界为
\[
0\le \frac{\mu_s(M_a^4)-\mu_0(M_a^4)}{v^2}
       \le\sqrt{105}\,\epsilon(s),                                       \tag{TG21}
\]
因为 \(\mu_0(M_a^8)\le7!!v^4=105v^4\)。

定义标准化第四亏损 \(D_s=3-\mu_s(M_a^4)/v_s^2\)。所有有限零场铁磁 \(\mu_s\) 满足 \(0\le D_s\le2\)，并且
\[
|D_s-D_0|\le\min\{2,(\sqrt{105}+6\sqrt2)\epsilon(s)\}.                      \tag{TG22}
\]
证明：设 \(r=v_s/v\ge1,\ A_s=\mu_s(M_a^4)/v^2\)。由 \(A_0\le3\)，
\[
|A_s/r^2-A_0|
\le |A_s-A_0|+3(1-r^{-2})
\le\sqrt{105}\epsilon(s)+6(r-1).
\]
这不被声称强于 peer FT 的“以方差缺口为输入”的线性四阶转移；本稿不同的输入是向上温度、有限完整配置律的显式 \(\epsilon(s)\)。

## 6. TG-D：原三维最近邻自由盒，含临界点上侧

取整数 \(L\ge1\)，\(\Lambda_L=[-L,L]^3\cap\mathbb Z^3\)，令 \(A_L\) 为内部最近邻邻接矩阵。取任意
\[
0\le\beta_0\le\beta_c,\qquad s=\beta_1-\beta_0\ge0.
\]
在以上命题中取 \(J=\beta_0A_L,\ R=A_L\)，零外场、自由边界。于是
\[
E_R=\sum_{\{x,y\}\in E(\Lambda_L)}\sigma_x\sigma_y,\qquad
\mu_s=\mu_{\Lambda_L,\beta_1}^{\,f}.                                      \tag{TG23}
\]
这是真实原模型温度改变，**不要求 \(\beta_1\le\beta_c\)**。

有限自由边界与耦合单调性给出
\[
0\le G_{\Lambda_L,\beta_0}^{\,f}(x,y)\le G_c(x-y)
 \le C_{\rm IR}(1+|x-y|_\infty)^{-1}.
\]
写
\[
S_1(L)=1+\sum_{r=1}^{2L}\frac{24r^2+2}{1+r},\quad
S_2(L)=1+\sum_{r=1}^{2L}\frac{24r^2+2}{(1+r)^2}.
\]
壳层恰有 \(24r^2+2\) 个点。用 \(24r^2+2\le26r^2\) 得
\[
S_1(L)\le79L^2,\qquad S_2(L)\le53L,\qquad|\Lambda_L|\le27L^3.               \tag{TG24}
\]
于是
\[
b\le\|G\|_{\rm op}\|A_L\|_{\rm op}
 \le6C_{\rm IR}S_1(L)\le474C_{\rm IR}L^2,                                 \tag{TG25}
\]
及
\[
T=\operatorname{Tr}(A_LGA_LG)
 \le36\sum_{x,y\in\Lambda_L}G_{xy}^2
 \le36C_{\rm IR}^2|\Lambda_L|S_2(L)
 \le51516C_{\rm IR}^2L^4.                                                 \tag{TG26}
\]
第一步的因子 36 直接计数即可：迹展开为
\(\sum_{i\sim j,\ k\sim l}G_{jk}G_{li}\)，边按方向计数；用 \(2uv\le u^2+v^2\)。在每个平方和里，固定的协方差指标至多有 \(6\cdot6\) 个邻居选择。余下两步用 (TG1)、(TG24)。

令 \(B_L=474C_{\rm IR}L^2,\ T_L=51516C_{\rm IR}^2L^4\)，在 TG-B 中用 \(B_L,T_L\) 代替 \(b,T\) 即得全部界。特别地，当 \(s\le1/(4B_L)\)，
\[
\chi^2(\mu_{\Lambda_L,\beta_0+s}^{\,f}
             \Vert\mu_{\Lambda_L,\beta_0}^{\,f})
 \le\exp\{103032C_{\rm IR}^2(sL^2)^2\}-1.                                 \tag{TG27}
\]
常数未优化。对任意实参数安排，只要 \(sL^2\to0\)，完整有限配置律的 TV、Hellinger、正向 \(L^2\) 似然误差均为 \(O(sL^2)\) 并趋零。\(L\) 是整数盒半径，没有选取温度子序列或源的稀疏子族。

两种合法使用分别为：以 \(\beta_c-s\) 为基准比较至 \(\beta_c\)；以 \(\beta_c\) 为基准比较至 \(\beta_c+s\)。后者只用基准临界协方差，不输入超临界协方差或超临界 Fisher 方差。不能直接把 \(s\) 改为负数并保留本系数正性证明。

## 7. Fisher 几何身份与未采用的评分估计

任意有限模型温度区间上的精确评分为
\[
\partial_s\log\mu_s(\sigma)=E_R-\mu_s(E_R),\qquad
I_s=\operatorname{Var}_{\mu_s}(E_R).                                     \tag{TG28}
\]
只观察统计量 \(Y(\sigma)\) 时，其边缘评分是
\(\mu_s(E_R-\mu_sE_R\mid Y)\)，故边缘 Fisher 信息至多 \(I_s\)。
又 \(\|\partial_s\sqrt{\mu_s}\|_2^2=I_s/4\)，所以
\[
H(\mu_{s_0},\mu_{s_1})
 \le\frac1{2\sqrt2}\int_{s_0}^{s_1}\sqrt{I_u}\,du.                         \tag{TG29}
\]
这是经典 Fisher–Rao / 热力学长度联系；Crooks 正文 §II、公式 (1)–(9) 给出共轭变量、协方差度量与长度的对应。

对正线性源还可写
\[
\frac{d}{ds}\log\mu_s(M_a^2)
=\frac{\operatorname{Cov}_{\mu_s}(M_a^2,E_R)}{\mu_s(M_a^2)}
\le\sqrt2\sqrt{I_s}.                                                       \tag{TG30}
\]
这里用同温度四阶配对界。该路线若穿越 \(\beta_c\)，须支付每个中间温度的 \(I_s\)；(TG7) 只在基准点给界。行列式路线避免假定这个未付出的超临界输入。

## 8. 有限/无限边界不能消失

对有限 \(S\subset\Lambda_L\)，定义实际边界成本
\[
B(\beta;S,L)=\operatorname{TV}
  \left(\mu_\beta^{\,f}\!\restriction_S,\,
        \mu_{\Lambda_L,\beta}^{\,f}\!\restriction_S\right),                \tag{TG31}
\]
\(\mu_\beta^{\,f}\) 为真实无限体积自由态。三角不等式及数据处理给出
\[
\begin{split}
\operatorname{TV}(\mu_{\beta_1}^{\,f}\!\restriction_S,
                  \mu_{\beta_0}^{\,f}\!\restriction_S)
 \le{}& B(\beta_1;S,L)+B(\beta_0;S,L)\\
       &+\operatorname{TV}(\mu_{\Lambda_L,\beta_1}^{\,f},
                           \mu_{\Lambda_L,\beta_0}^{\,f}).
\end{split}                                                             \tag{TG32}
\]
TG-D 控制末项；前两项是额外的、明确保留的边界成本。

一个一般但通常粗糙的实际模型界为
\[
B(\beta;S,L)\le
 \min\{1,\sum_{x\in S}m^+_{\Lambda_L,\beta}(x)\}.                           \tag{TG33}
\]
证明：固定外侧配置，有限条件态与自由态都夹在全负、全正边界态之间。用同一组单调热浴随机数共同耦合这些有限态，再对无限态外侧配置作 DLR 混合。自由态与条件态在某坐标不同时，全负与全正态也不同；后者在 \(x\) 不同的概率为
\(\tfrac12(\mu^+(\sigma_x)-\mu^-(\sigma_x))=m^+(x)\)。并集界证明 (TG33)。

自由态的定义只保证固定 \(S\) 时 \(B(\beta;S,L)\to0\)，不提供增长源的定量预算。(TG33) 也未被声称在所需增长尺度上趋零。

固定 \(s>0\) 后令 \(L\to\infty\) 会破坏 \(sL^2\ll1\)。因此本稿没有证明 \(\mu_{\beta_c+s}^{\,f}\) 在增长源下接近 \(\mu_{\beta_c}^{\,f}\)，没有关闭超临界无限态的边界代价，也不交换固定局部指标的热力学极限与本稿同时增长安排。

## 9. 供原尺度应用的条件式接口

令 \(N\to\infty\) 通过任意实尺度；取整数 \(L_N\to\infty\)、实 \(s_N\ge0\)，满足 \(s_NL_N^2\to0\)。
若 \(\Phi_{N,L_N}\) 是有限配置到任意可测场空间的映射，可含题面的纯幂规范、全实网格和所有测试函数，则
\[
\operatorname{TV}\left(
 {\cal L}_{\mu_{\Lambda_{L_N},\beta_c+s_N}^{\,f}}(\Phi_{N,L_N}),
 {\cal L}_{\mu_{\Lambda_{L_N},\beta_c}^{\,f}}(\Phi_{N,L_N})
\right)\longrightarrow0.                                                \tag{TG34}
\]
这是 TG-D 的数据处理。因此已独立支付的“临界有限盒到原临界无限场”近似及临界场收敛可转移到真实上侧有限盒。它自己不补上纯幂、非 Gaussian、OS 或共形性。

矩转移须写清一致可积性：每个固定有限源族的归一化系数若有共同正包络 \(a_N\)，且
\(v_N=\mu_{\Lambda_{L_N},\beta_c}^{\,f}(M_{a_N}^2)\)
在该规范下统一有界，则 (TG19) 给出全部该族固定阶有符号混合矩之差趋零；若以 \(v_N\) 自规范，则直接获得相对误差。完整 Schwartz 适用范围仍须由原模型证明包络及尾部预算，不能从固定紧支撑自动推广。

root 提出的具体应用是：结合已核准的真实临界边界成本，在 \(L_N/N\to\infty,\ s_NL_N^2\to0\) 下给出原尺度增长自由盒的定量比较。具体应用由 root 的 work/thermal-window.md 负责，BS/JB 依赖由 root 核读。本作者没有参与那里的边界证明复核；该应用不是本核心的独立审查票。

## 10. 三个适用边界与精确反例

**(a) 半正定不代替逐项非负。** 两自旋零场模型取
\(\mu_0(\sigma_1\sigma_2)=1/2\)，令 \(u=(1,-1)\)，
\[
R=uu^{\mathsf T}=\begin{pmatrix}1&-1\\-1&1\end{pmatrix}\succeq0.
\]
\(E_R=1-\sigma_1\sigma_2\)，均值 \(1/2\)、方差 \(3/4\)。
同协方差 Gaussian 的 \(u^{\mathsf T}Z\) 方差为 1，故
\(\tfrac12(u^{\mathsf T}Z)^2\) 均值 \(1/2\)、方差 \(1/2\)。
中心指数比较已在二阶系数失败。这也排除对所有有符号线性方向、不付代价地用真实协方差矩阵作联合 sub-Gaussian 代理。

**(b) 最近邻插入确有负特征值。** 两自旋单边，相关 \(r\in[0,1)\)，
\[
G=\begin{pmatrix}1&r\\r&1\end{pmatrix},\qquad
R=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
两矩阵对易，\(K\) 特征值为 \(1+r,r-1\)。因此负特征值不是空泛例外；行列式使用两者。

**(c) Rank-one 端点没有突破。** 非负源 \(a\)、\(v=a^{\mathsf T}Ga>0\)，取
\(R=aa^{\mathsf T}/v\)，则 \(b=T=1\)，
\[
\mu_0(e^{sM_a^2/(2v)})\le(1-s)^{-1/2},\qquad0\le s<1.
\]
这回到经典 Gaussian 二次倾斜界，在 \(s=1\) 仍发散，不能补掉 batch009 已隔离的临界二次倾斜余量，更不制造非 Gaussian 标度极限。

## 11. 先例、失败与实际阅读记录

### 11.1 形成后发现重复并停止投入的候选

初始 FK 候选以细分量 \(C_i\) 的正源质量 \(a_i\) 为权，粗分量总质量 \(A=\sum_ia_i\)，以概率 \(a_i/A\) 选择一个细簇的独立符号为粗簇符号。由此得到正源鞅与平方位移等于方差增量，条件误差矩阵逐项非负还给出共同正包络的有符号比较。

随后全文核读了同级 3.3.9 的两个固定提交主稿：

| 文件 | 固定提交 / blob | 字节数 | 实际使用 |
|---|---|---:|---|
| work/fourth-order-transfer.md | bc175f5bff3d515466877fba44e8a886c1953bf3 / 5e5d14ee6522234b961963cb57208abb2dd8a45a | 20655 | 全文；了解方差缺口、四阶和共同包络转移，不作为 TG-A 前提 |
| work/thermal-scale.md | 同一提交 / 34210a4a7908e7e5dfad04798e509d73ba1dbd36 | 25959 | 全文；TS17–18 的共同场耦合、TS26–31 的大小偏置鞅已覆盖初始应用 |

TS 的确定性最大包络着色和大小偏置鞅已有实质相同结论，故不把改变着色组织方式计为新机制，不再重跑旧程序。FT 所采用的 Defect 四阶切换及 BS/JB 祖先没有由本分支全文读，因此不重新认证这些祖先。

定位 peer 前的公开关键词搜索、本地 rg 未找到先例，但本地目录只含已获取文本，搜索亦不穷尽，不能据此声称历史首次。后续正先例已经覆盖初始应用。

### 11.2 外部原始文献与准确使用范围

1. H. Duminil-Copin, R. Panis, [New lower bounds for the (near) critical Ising and \(\varphi^4\) models' two-point functions](https://arxiv.org/html/2404.05700v2)，arXiv:2404.05700v2，2025-01-10。读取模型定义、引言及 (1.6) 段；采用公布的三维最近邻临界红外点态界，不声称重证 FSS/MMS。
2. G. E. Crooks, [Measuring thermodynamic length](https://arxiv.org/html/0706.0559v2)，arXiv:0706.0559v2，2007-09-07；Phys. Rev. Lett. 99, 100602，DOI 10.1103/PhysRevLett.99.100602。完整读取 §II 公式 (1)–(12) 周边文本；仅用评分/协方差/长度身份，已在 §7 直接证明。网页重排日期不作为论文日期。
3. D. Hsu, S. M. Kakade, T. Zhang, [A tail inequality for quadratic forms of subgaussian random vectors](https://arxiv.org/html/1110.2842v1)，arXiv:1110.2842v1，2011-10-13。读取 Theorem 1、Remarks 1–2、完整 §2 主证明，以及 Lemma 1 陈述和 Gaussian 配方开头；用于识别行列式、trace 与 operator norm 的标准方法背景。不套用其所有方向 sub-Gaussian 假设，也未采用未读完的 Lemma 1 证明。
4. R. Adamczak, M. Kotowski, B. Polaczyk, M. Strzelecki, [A note on concentration for polynomials in the Ising model](https://arxiv.org/pdf/1809.03187)，arXiv:1809.03187v1，2018-09-10。读取模型、Dobrushin 假设 (2.2)–(2.3)、Theorem 2.2 和 Example 2.5。临界点未支付其强混合条件，故仅作方法背景，不采用浓缩定理。
5. J. L. Lebowitz，GHS 扩展论文，DOI [10.1007/BF01646608](https://doi.org/10.1007/BF01646608)，[作者 PDF](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf)。为未采用的边界候选读取全部 6 页提取文本；OCR 有公式损失，截图请求只返占位文本，未声称视觉核对。(TG33) 用单调热浴直接证明，不依赖 OCR 公式。

保留的检索失败：Rutgers cmsr 路径 404；Grenoble 镜像超时；Springer PDF 跳到摘要；未经核准的 Project Euclid 猜测地址不可访问；最后作者旧站 PDF 可读。Adamczak 等猜测 v2 HTML 不可访问，实际 PDF 是 v1，故引用 v1。网页负检索不是数学反证。

### 11.3 本 unit 阅读与执行边界

完整读过 AGENTS.md、ENTRY.md、input/problem.md、input/README.md、batch009 报告、work/radial-spatial.md 和 work/review-radial-spatial.md；没有读 AGENTS2。首次合并读取有过输出截断，随后按范围补读。Gaussian 配对主稿、审查的精读范围见 §1。work/cluster-stein.md 只读原 LF1–210 作方向核对。

其他 unit 只读且平等。除上表两个 peer 主稿外，不声称本作者读过其 batch11 报告或其他祖先。root 对 batch11 的摘要只用于定位，不作为证明来源。

新精确程序为 check/thermal_geometry.py，保存输出为 check/thermal_geometry.json。只在可穷举有限图上以有理数核对新公式的能量矩、Wick/trace 递推、似然比、Hellinger 因子及 §10 反例，不模拟临界三维模型，不估计指数，不把算例当证明。实际运行、失败、源码身份由 JSON 与 msg/thermal-geometry.md 记录。首次主稿 apply_patch 因一行补丁缺少加号而被拒绝，未写入文件；随后改为自动逐行加前缀。没有任何数学结论因此改变。

## 12. 结论边界与下一问

本稿给出可复用的原有限模型接口：临界协方差预算使正最近邻能量插入在 \(sL^2\to0\) 时具有小的完整配置似然、Hellinger 与 TV 距离，并向共同正包络下所有固定阶有符号混合矩转移。终点可为 \(\beta_c+s\)。

尚未支付：增长源下上侧真实无限体积自由态的边界余项；比红外界更锐的临界能量尺度；原题的固定纯幂、唯一全实标度极限、严格非 Gaussian、完整 OS 和 Möbius。已有下侧窗口和 peer 源局部预算不能无条件消去上侧边界项。

后续可问：能否用真实原模型中更局部的能量谱预算或边界比较，保留完整配置似然控制而把 \(L^2\) 全盒尺度替成适应增长源的量。任何改进均须同时交代负特征值、两倍倾斜的可积性、Schwartz 尾和体积极限次序，不能仅凭有限 Fisher 形式完成。

