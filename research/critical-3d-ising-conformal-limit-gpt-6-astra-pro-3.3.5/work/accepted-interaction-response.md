# 原 Gaussian 源接受历史的占据预算与有限图分支控制

日期：2026-10-08（Asia/Shanghai），第十一批。固定原三维临界最近邻零场自由态和完整题面。同行单元只读，地位平等；本批来源固定在提交 41f8ddf40f30c53f0d0038459e74b143c112a009，逐文件 blob 与实际阅读范围见 [来源记录](../input/accepted-interaction-source.json)。

本稿继续 [原正响应接口](positive-response-transfer.md) 的实际接受次概率
\[
 \mu_\rho=\mathbf1_{\{K\cap L=\varnothing\}}W_H(K,L)^2P_\rho,
 \qquad J_\rho=\int\log W_H(K,L)\,d\mu_\rho.
\tag{AI1}
\]
所有接受因子、原 source partner 及顺序极限均保留。

主要新量词是有限图本身的一致估计：存在固定 \(\varepsilon,c,C>0\)，对任何最大度不超过六的有限简单图、同一边耦合且 \(0<\tanh\beta\le13/50\)、任意非零非负源 w，
\[
 \mathbb E_{Q_H}\!\left[e^{c|K|};
     B_H(K)\le\varepsilon |K|\right]
 \le C\frac{\|w\|_{\ell^2(H)}^2}{V_H},
 \qquad
 B_H(K)=|\{z\in K:\deg_{H[K]}z\ge3\}|.
\tag{AI2}
\]
这里 K 是完整 sourced-plus-vacuum 分量，\(V_H=\langle M_w^2\rangle_H\)。类别包括诱导路径、诱导圈以及分支比例足够小的诱导连通图。估计不要求完整环境 collar；它直接适用于每个外部自由盒及其边界，且没有源支撑分离或源在平面上的条件。

原 Gaussian 源 \(w_N(x)=e^{-|x|^2/(2N^2)}\) 下，右侧为 \(O(1/\chi_{\lfloor N\rfloor})=O(N^{-1})\)。因此在实际接受 J 中，至少一个分量属于 AI2 类别的全部贡献为 \(O(N^{-1})\)，覆盖全部实尺度 N 和 PR28 所规定的外盒、源截断顺序。未证明两个分支比例均较大的分量之间的接受相互作用足够小；原严格四阶幅度、纯幂全极限及共形协变仍未解决。

3.3.1 同行已经证明选定分离 bulk 源相对 plane 源的全空间低分支似然预算。这里复用并重建其 activity、偶跨边因子及严格路径常数；新部分是实际度数加权的有限图生成函数、一般源的 \(\ell^2/V\) 控制及原 Gaussian 接受 J 的转接。不能把这次继续表述成首次发现低分支类别可控制。

## 1. 有限概率律和一个确切的占据支配

沿用 PR1–PR11。Z 是无源 current 配分函数，即自旋配分函数除以 \(2^{|H|}\)。设
\[
 F_x=\sum_a w_aG_H(x,a),\quad V=\sum_xw_xF_x,\quad
 \nu(x)=w_xF_x/V.
\]
\(Q_H^x\) 先以 \(w_aG_H(x,a)/F_x\) 抽 partner，再抽边界为 \(x\triangle a,\varnothing\) 的两个独立 current，保留含 x 的完整分量 K；\(Q_H=\sum_x\nu(x)Q_H^x\)。只对 \(F_x>0\) 使用根 x。删除 K 后，同一个 w 限制在 \(D=H\setminus K\)，已删点的 F 定为零。

有限 switching 给一目标恒等式，含重复标记：
\[
 Q_H^x(z\in K)=\frac{G_H(x,z)F_z}{F_x}=:p_x(z),
 \qquad Q_H(z\in K)=\frac{F_z^2}{V}=:p(z).
\tag{AI3}
\]
例如 x=a 时左边是两个 vacuum 的根分量访问概率，等于 \(G_H(x,z)^2\)，不能将此对角源删去。证明是在每个 partner a 上交换源对 \((xz,za)\) 与 \((xa,\varnothing)\)，然后以原 partner 权重求和。该 identity 与一级来源 ADC 的 (A.10) 相同；此处明确保留其有限图形式。

对固定根 x,y，由实际接受实验 PR11，
\[
\begin{split}
 &\mu_{xy}(z\in K,u\in L)\\
 &\quad=\mathbb E_{Q_H^x}\!\left[
  \mathbf1_{\{z\in K\}}
  \frac{G_D(y,u)F_u^D}{F_y}\right]
 \le p_x(z)p_y(u).
\end{split}
\tag{AI4}
\]
等式先将 \(F_y^D/F_y\) 乘进 \(Q_D^y(u\in L)
=G_D(y,u)F_u^D/F_y^D\)。零势或已删通道整体为零，不做零除法。上界只用删域的两点单调性 \(G_D\le G_H\)、\(F^D\le F\)，然后用 AI3；没有假定 current support 的 FKG。

特别地源平均时
\[
 \mu^{\rm av}(z\in K,u\in L)\le p(z)p(u).
\tag{AI5}
\]
当 z=u，左边严格为零。AI4 是某一类低阶占据量的逐项支配；它与 PR19 的完整分量总变差等式 TV=h 并不冲突，也不推出完整分量近独立。

## 2. 确定相互作用的平均，以及该直接方法的损失

对不相交 K,L，记 \(b_H(K)=|E(K,H\setminus K)|\)。有限配分函数比较给
\[
 |E(K,L)|\log\cosh\beta
 \le\log W_H(K,L)
 \le\beta\min\{b_H(K),b_H(L)\}
 \le6\beta\min\{|K|,|L|\}.
\tag{AI6}
\]
上界的证明是
\[
 Z_H\le Z_{H[K]}Z_{H\setminus K}e^{\beta b_H(K)},\qquad
 Z_{H\setminus L}\ge Z_{H[K]}Z_{H\setminus(K\cup L)}.
\]
第二式保留跨 K 与外部之间为零的无源 current 子级数；内部 \(Z_{H[K]}\) 在 W 中消掉。交换 K,L 给另一侧。下界用 PR8 的非负矩形项及 KL 边的一次插值；GKS 给
\(\langle\sigma_a\sigma_b\rangle_{r}\ge\tanh(r\beta)\)，
每条 KL 边积分为 \(\log\cosh\beta\)。这也说明实际接受下的近邻接触数是 J 的一个必要成本，而非可以任意丢弃的误差。

为平均 PR9，可定义非负确定核
\[
\begin{split}
 \mathcal K_H(z,u)={}&
  \mathbf1_{\{z\sim u\}}\beta\overline G(z,u)\\
 &+\beta^2\sum_{\substack{b\sim z\\d\sim u}}
   [\overline G(z,u)\overline G(b,d)
     +\overline G(z,d)\overline G(b,u)].
\end{split}
\tag{AI7}
\]
\(\overline G\) 是支配所有插值图的原图两点函数；临界盒可取原无限自由态 G。把 PR9 中的 KU、LU 外部端点条件放宽后，
\[
 \log W_H(K,L)\le
       \sum_{z\in K,u\in L}\mathcal K_H(z,u).
\]
故在同一个实际接受次概率下，
\[
 J_\rho\le
 \sum_{z,u}\mathcal K_H(z,u)
        \sum_{x,y}\rho(x,y)p_x(z)p_y(u),\qquad
 J^{\rm av}\le
 \sum_{z,u}\mathcal K_H(z,u)\frac{F_z^2F_u^2}{V^2}.
\tag{AI8}
\]
AI8 没有将 J 换成独立无权期望：权重已由 AI4 的实际删域公式控制。也没有声称其右边在大尺度为小量。

在三维临界点，用已有 \(G(z)\le C/(1+|z|)\) 得
\(\mathcal K_H(z,u)\le C(1+|z-u|)^{-2}\)。原 Gaussian 卷积满足
\[
 F_N(z)\le \frac{CN^3}{N+|z|},\qquad N\ge1.
\tag{AI9}
\]
将 Gaussian 源在 \(|a|\le|z|/2\) 与补集分开，再在近 z 区域使用其 Gaussian 衰减即可证明；\(|z|\le2N\) 时直接按距离壳层求和得 \(CN^2\)。

这个包络在一个截断至 \(|z|,|u|\le R\)、R≥N 的双和中只给
\[
 \sum_{\substack{|z|\le R\\|u|\le R}}
  \frac{F_N(z)^2F_N(u)^2}
       {V_N^2(1+|z-u|)^2}
 \le
 \frac{CN^{12}}{V_N^2}
                  [1+\log(R/N)].
\tag{AI10}
\]
细节是先按三块 \(|u|\le|z|/2\)、\(|u-z|\le|z|/2\) 及其补集证明
\[
 \sum_u\frac1{(N+|u|)^2(1+|z-u|)^2}
           \le \frac C{N+|z|};
\]
最后的 z 和为 \(\sum_{|z|\le R}(N+|z|)^{-3}\)。
AI10 是一个增长的上界，不能据此断言实际 J 发散；它说明将删域两点函数都换回原 G 后，现有红外包络没有保留足以产生小量的互相避让信息。AI8 的有限确定核仍可用于具备额外实际删域信息的估计。

## 3. 活动量与有限图边界因子

本节及下面的生成函数只需：H 为简单有限图，最大度不超过六，所有已有边耦合同为 \(\beta>0\)，且
\[
       t=\tanh\beta\le q:=13/50.
\tag{AI11}
\]
不要求 H 的反射正性、平移对称性或完整 cubic collar。

固定连通诱导图 \(G_K=H[K]\)。写
\[
 n=|K|,\quad \ell=n-1,\quad m=|E(G_K)|=\ell+g,\quad
 d_v=\deg_H(v),\quad b=\sum_{v\in K}d_v-2m.
\tag{AI12}
\]
\(W_K(a,b)\) 是内部完整连通 spanning 的 sourced-plus-vacuum 原始 activity，重复标记保留。其源和为
\(c_w(K)=\sum_{a,b\in K}w_aw_b W_K(a,b)\)，而
\[
             Q_H(K)=\frac{c_w(K)Z_{H\setminus K}^2}
                              {V_HZ_H^2}.
\tag{AI13}
\]
有限图中这与 PR3 完全同一概率律。

重建同行 LB5–LB6 的短证明。一个连通总 current 有 M 个带标签边单位，其 incidence matrix 的秩为 n−1。指定第一 current 的奇偶边界后，有 \(2^{M-n+1}\) 种合法着色；另一 current 边界由总边界决定。因此
\[
 W_K(a,b)=2^{-\ell}
 \sum_{\substack{\partial j=a\triangle b\\
            \operatorname{supp}j\text{ 连通并张成 }K}}
                         \prod_e\frac{(2\beta)^{j_e}}{j_e!}.
\tag{AI14}
\]
对每个正支撑选一棵 spanning tree，并对所有可能树求和作上界。在固定其余 g 条边的 current 后，树边奇偶性唯一；正偶权为 \(\cosh(2\beta)-1\)，奇权为 \(\sinh(2\beta)\)，前者较小。于是
\[
 W_K(a,b)\le \tau(G_K)e^{2\beta g}
                   (\sinh\beta\cosh\beta)^\ell.
\tag{AI15}
\]
此式包括 n=1、a=b；取 \(\tau(\{\text{一点}\})=1\)。

在每条跨 K 边上仅保留任意偶 current，内部与外部保留任意无源 current，得到正子级数
\[
 Z_H\ge Z_{G_K}Z_{H\setminus K}\cosh(\beta)^b,\qquad
 Z_{G_K}\ge\cosh(\beta)^m.
\tag{AI16}
\]
这是图 H 的实际 b，不能在靠近外盒边界时写成 \(6n-2m\)。
令
\[
 a(v)=(1-t^2)^{d_v-2},\qquad
                 \mathfrak a(K)=t^{n-1}\prod_{v\in K}a(v).
\]
将 AI15–AI16 代入 AI13，并用
\(e^{2\beta}\cosh^2\beta=(1-t)^{-2}\)，准确化简得
\[
 Q_H(K)\le
 \frac{(1-t^2)^2}{V_H}
 \left(\sum_{z\in K}w_z\right)^2
 \tau(G_K)(1-t)^{-2g}\mathfrak a(K).
\tag{AI17}
\]
本式中 d_v 可以是零至六；孤立点没有异常因子，因为
\((1-t^2)^2 a(v)=1\) 当 d_v=0。

另有可独立检查 AI14 的有限奇偶公式。若 A 是一个固定连通正边支撑，\(g_A=|A|-n+1\)，则
\[
 W_A(a,b)=2^{g_A}(\sinh^2\beta)^{|A|}
       \sum_{\substack{p\subset A\\\partial p=a\triangle b}}
                         t^{-|p|}.
\tag{AI18}
\]
对每条必须占据的边，两 current 的奇偶相同时，其求和权重均为 \(\sinh^2\beta\)，不同则为 \(\sinh\beta\cosh\beta\)。固定其异或 p 后，第二 current 有 \(2^{g_A}\) 个偶子图选择。对所有连通 spanning A 求和就是 \(W_K\)。AI18 仅作为独立代数核对；主估计使用较简洁的 AI15。

## 4. 实际度数加权的有限图生成函数

关键严格常数为
\[
 \lambda=5q(1-q^2)^4<1,\quad \gamma=1-\lambda,\quad
 A=(1-q^2)^{-2},\quad
 u=1+\gamma/4,\quad B_*=4A/\gamma.
\tag{AI19}
\]
所有这些常数确定且与图、源、N 无关。对 \(d=1,\ldots,6\) 与 \(0<t\le q\)，
\[
        (d-1)t(1-t^2)^{d-2}\le\lambda,\qquad a(v)\le A.
\tag{AI20}
\]
对 d≥2，左边关于 d 的相邻比为
\(d(1-t^2)/(d-1)>1\)；d=1 的值为零。最大值在 d=6，
\(5t(1-t^2)^4\) 在 \(t\le q<1/3\) 上递增，得 AI20。
例如 q=13/50 使
\(\lambda=5(13/50)(1-(13/50)^2)^4\) 为严格小于一的有理数。

给每个抽象树顶点权 \(u\,a(v)\)，每条树边权 t，给每个至少有两个子女的顶点额外权
\[
                 \zeta=\frac1{4(1+qB_*)^5}\in(0,1).
\tag{AI21}
\]
嵌入沿 H 的邻边进行，非根顶点不得立即返回父顶点，多个子女使用不同邻点槽位。允许更远处出现重合顶点与额外弦；这些非单射对象只是正上界，不被当作实际分量。

记 \(T^{(m)}_{v\leftarrow p}\) 为深度不超过 m、顶点 v 的父顶点为 p 的此类非根树权重和。深度零只有单点。若全部下层权重不超过 B_*，子女数为零、一及至少二的项分别给
\[
 T^{(m+1)}_{v\leftarrow p}
 \le uA+u\lambda B_*
              +uA\zeta(1+qB_*)^5
 =u\lambda B_*+\tfrac54uA
 \le B_*.
\tag{AI22}
\]
最后一步：
\(1-u\lambda\ge3\gamma/4\)，故
\((1-u\lambda)B_*\ge3A\)，而 \(\tfrac54uA\le25A/16<3A\)。
初始 \(u a(v)\le uA<B_*\)，归纳成立。非负单调极限允许对任意有限深度求和；不需要极限树是有限实际分量的概率解释。

根无父方向，最多六个子女，其总权重和由
\[
 C_{\rm root}:=
 uA[1+6qB_*+\zeta(1+qB_*)^6]<\infty
\tag{AI23}
\]
统一控制。因此对每个根 z，所有嵌入有限树的生成级数满足
\[
 \sum_{\mathcal T\text{ 根于 }z}
       t^{|\mathcal T|-1}
       \prod_{v\in\mathcal T}a(v)\,
       u^{|\mathcal T|}\zeta^{b_{\rm out}(\mathcal T)}
 \le C_{\rm root}.
\tag{AI24}
\]
抽象重复顶点的 a(v) 按每次出现计入。任何实际单射树在此级数中至少出现一次；因此它也是其所需正和的上界。这个图度数递归把外盒边界的较少 collar 因子与较少延伸槽位一同处理。

## 5. 把循环与低分支类别纳入同一有限图预算

对连通 K 令 \(B(K)=|\{v:\deg_{G_K}v\ge3\}|\)。度数和给
\[
       g\le2B(K)+1,\qquad
       \tau(G_K)\le {n-1+g\choose g}.
\tag{AI25}
\]
前式也涵盖纯圈 B=0、g=1。选定小常数
\[
 \alpha=\tfrac18\log u,\quad y=e^\alpha-1,\quad
 C_*=(1-q)^{-2},\quad D=C_*(1+y)/y>1,
\]
\[
 0<\varepsilon=
 \min\left\{\frac1{24},
     \frac{\alpha}{\log(1/\zeta)+2\log D}\right\}.
\tag{AI26}
\]
该明确选择的大小不是临界指数，也没有优化常数。
二项式生成式给
\[
 \tau(G_K)(1-t)^{-2g}
 \le (1+y)^nD^g
 \le D\exp[(\alpha+2\varepsilon\log D)n]
\tag{AI27}
\]
当 \(B(K)\le\varepsilon n\) 时成立。

在每个带根 z∈K 的诱导图中选一棵确定 spanning tree \(\mathcal T(K,z)\)。
其无根分支顶点数不超过 B(K)，有至少两个子女的顶点数满足
\[
            b_{\rm out}(\mathcal T(K,z))\le B(K)+1.
\]
所以 AI24 中相应的权重 \(g_{\mathcal T}\) 满足
\[
 g_{\mathcal T}
 =\mathfrak a(K)u^n\zeta^{b_{\rm out}}
 \ge\zeta\,\mathfrak a(K)
          \exp[(8\alpha-\varepsilon\log(1/\zeta))n].
\tag{AI28}
\]
一个带根嵌入树确定其顶点集，故不同 K 不会因这个选择而产生不能由 AI24 控制的多重计数。

现在用 Cauchy–Schwarz
\((\sum_{z\in K}w_z)^2\le n\sum_{z\in K}w_z^2\)。
将 AI27–AI28 代入 AI17，乘 \(e^{\alpha n}\)，对全部低分支 K 求和并把根改为此处的 z，得到
\[
\begin{split}
 &\sum_{K:\,B(K)\le\varepsilon|K|}
                e^{\alpha|K|}Q_H(K)\\
 &\quad\le
 \frac{D}{\zeta V_H}
 \sum_z w_z^2
 \sum_{\mathcal T\text{ 根于 }z}
     g_{\mathcal T}\,
     |\mathcal T|e^{-5\alpha|\mathcal T|}
 \le C\frac{\|w\|_2^2}{V_H}.
\end{split}
\tag{AI29}
\]
指数五来自
\[
 \alpha+\alpha-8\alpha+
       \varepsilon[\log(1/\zeta)+2\log D]\le-5\alpha.
\]
这证明 AI2，可取 c=α。所有级数均为非负；有限 H 内的实际 K 原本有限个，生成函数仅用于一个图无关的上界。没有任何外盒极限与路径/树族求和交换。

当只需诱导路径，可直接从 AI20 的加权非回溯链得到更直观的精确长度形式
\[
 Q_H(|K|=\ell+1,\ G_K\text{ 是路径})
 \le C\frac{\|w\|_2^2}{V_H}
                  (\ell+1)^2\lambda^\ell.
\tag{AI30}
\]
一因子 \(\ell+1\) 来自源 Cauchy–Schwarz，另一来自根在有向路径上的位置；端点缺少一个非回溯约束只给固定常数。n=1 单点项直接由 AI13/AI16 包含。

## 6. 原接受 J 的实际预算与全部实尺度

记
\(\mathcal A_H=\{K:B_H(K)\le\varepsilon|K|\}\)，
\(\mathcal E=\{K\in\mathcal A_H\text{ 或 }L\in\mathcal A_H\}\)。
源平均接受次概率第一边缘为
\[
 \mu^{\rm av}(dK)=
 Q_H(dK)\frac{V_{H\setminus K}}{V_H}\le Q_H(dK),
\tag{AI31}
\]
第二边缘相同，由对称性成立。AI6 和 AI29 因而给
\[
\begin{split}
 &P^{\rm av}(\mathcal E)\le
                      C\|w\|_2^2/V_H,\\
 &\int_{\mathcal E}\log W_H\,d\mu^{\rm av}
 \le6\beta\!\left[
    \mathbb E_{Q_H}|K|\mathbf1_{\mathcal A_H}
   +\mathbb E_{Q_H}|L|\mathbf1_{\mathcal A_H}\right]
 \le C\|w\|_2^2/V_H.
\end{split}
\tag{AI32}
\]
第二行的两个期望都是同一个原 Q_H 的大小矩；写两个字母仅指两个边缘。墓地记录对 μ 为零。

如原根对概率满足
\(\rho(x,y)\le D_\rho\nu(x)\nu(y)\)，则正条件核使
\[
 P_\rho(\mathcal E)+
   \int_{\mathcal E}\log W_H\,d\mu_\rho
      \le CD_\rho\,\|w\|_2^2/V_H.
\tag{AI33}
\]
根密度的比较先于内层 current 抽样。内部 partner 没有换成低分支条件源、plane 源或 IIC 源。

实际两步删除概率 \(\mathsf P_2\) 与 μ 满足
\(\mu=(V_{H\setminus K}/V_H)\mathsf P_2\)，差质量为 δ。故还有
\[
       \mathsf P_2(\mathcal E)
         \le\delta_H+C\|w\|_2^2/V_H.
\tag{AI34}
\]
无条件地把第二步 Q_D 的低分支概率声称为 \(O(\|w\|^2/V_H)\) 是错误用法；AI32 控制的是带实际接受因子的 μ。只有另给 δ→0 的分支，AI34 才也使未归一接受前的实际两步历史落在补类。

现在固定原 Gaussian 源，对 \(N\ge1\) 定义
\[
 e_N=\frac{\sum_x e^{-|x|^2/N^2}}{V_N},\qquad
 \chi_L=\sum_{|z|_\infty\le L}G(0,z).
\]
有
\[
       e_N\le C/\chi_{\lfloor N\rfloor}\le C/N.
\tag{AI35}
\]
分子≤CN³。分母写成
\[
 V_N=\sum_zG(0,z)\sum_xw_N(x)w_N(x+z).
\]
当 \(|z|_\infty\le\lfloor N\rfloor\) 时，只取
\(|x|_\infty\le\lfloor N\rfloor\)，每个权重乘积有统一正下界，给
\(V_N\ge cN^3\chi_{\lfloor N\rfloor}\)。一级来源 Duminil-Copin–Panis 的 (1.7) 记录实际临界 Simon 下界 \(G(0,z)\ge c(1+|z|)^{-2}\)，按三维壳层求和即给 \(\chi_L\ge cL\)。这给明确的 \(O(N^{-1})\) 速率；仅为定性趋零时，实际临界泡图发散及 \(0\le G^2\le G\) 也已足够。无需固定纯幂或选择规则尺度。

PR28 的每个有限实验 \(H_M,w_{N,S}\) 本身满足 AI32–AI33，即使 K 接触外盒边界。固定 N 时，依次 M→∞、S→∞，
\(\|w_{N,S}\|_2^2/V_{N,S,M}\to e_N\)。
热根的既有比较 PR27，在该固定 N 的充分后尾给
\[
        D_{\rho_{N,t}}\le C_\chi t^{-3/2}/b_N(t).
\]
因此
\[
 \limsup_S\limsup_M
    \int_{\mathcal E}\log W_{H_M}\,d\mu_{N,t;S,M}
 \le
 \frac{C_\chi t^{-3/2}}{b_N(t)}
             e_N,
\tag{AI36}
\]
同样上界适用于 \(P_{N,t;S,M}(\mathcal E)\)。
这里不定义无限簇配分函数商，也不假定 J 的全局极限存在。

若在有限实验中定义
\[
\begin{split}
 h_{\rm dense}&=P_\rho(K\cap L\ne\varnothing,\mathcal E^c),\\
 J_{\rm dense}&=\int_{\mathcal E^c}\log W_H\,d\mu_\rho,
\end{split}
\]
则两个原量与此限制量之差满足
\[
 0\le h-h_{\rm dense}\le CD_\rho\|w\|_2^2/V_H,\quad
 0\le J-J_{\rm dense}\le CD_\rho\|w\|_2^2/V_H.
\tag{AI37}
\]
由 PR14 得
\[
 r_\rho\ge
 [h_{\rm dense}-2J_{\rm dense}
                  -CD_\rho\|w\|_2^2/V_H]_+.
\tag{AI38}
\]
沿 PR28 的顺序定义 \(h_{\rm dense}^-\)、\(J_{\rm dense}^+\)，再接原固定热证书，
\[
 \delta_N\ge c_\chi t^{3/2}b_N(t)
 \left[h_{{\rm dense},N,t}^-
       -2J_{{\rm dense},N,t}^+
       -\frac{C_\chi t^{-3/2}}{b_N(t)}e_N\right]_+.
\tag{AI39}
\]
无限 J 按原约定给零证书；AI37 的有限误差保证无限性也不能藏在已控制类别里。固定 \(t_0>0\) 且 \(b_N(t_0)\ge\mu_*/2\) 后，误差为 \(O(N^{-1})\)，全部实 N 有效。因此 PR31 的统一严格正差问题可以在 \(O(N^{-1})\) 误差下完全移到两个分量都满足
\(B(K)>\varepsilon|K|\)、\(B(L)>\varepsilon|L|\)
的实际完整历史。

本稿没有给这部分的正差。反而 AI29/AI35 表明，它在原完整 Gaussian 分量律中承载渐近全部质量；小概率薄分量不是这一接口余下的主要质量来源。

## 7. 来源复核、计算与失败边界

临界模型的 AI11 通过同行 IP15 的严格证书
\(\beta_c<13/50\) 及 \(\tanh\beta_c<\beta_c\) 获得。
本次完整读取 IP 主稿与其独审，并重新打开一级 FSS 论文的 Section 2 Hamiltonian、Theorem 3.1 和紧随的 Ising 非零场论证，核对无序单位边下的系数
\(\beta_c\le I(3)/2=W/6\)。
IP 的有限精确 return-walk 求和和独审的独立重算作为明确引用的既有算术输入；本稿没有把未再次运行的 1024 阶 certificate 写成本次重跑。AI19–AI22 的有理常数是新计算核对的对象。

完整读取同行 LB 主稿与独审，包含其循环 activity、计数及 LB27 的无限树 majorant 边界。本次使用 AI14–AI17 重建所需有限推导；没有采用其分离源或 plane 正规化来证明 AI35。LM、contact-count 主稿也完整阅读，作为路线对照；其各自的完整历史依赖没有因此取得本次重新全文认证。

本次在六顶点七边图、\(e^\beta=5/4\) 的有理权重下，枚举 115941 个奇偶/占据边状态，独立核对 AI18 的 161 个 activity 等式、AI17 的 33 个分量概率界、AI6 的 216 个配分函数相互作用界，以及 AI4 的 1296 个条件等式和占据上界；全部精确 Fraction 检查通过。原源概率归一化、接受总质量及其第一边缘也通过核对。AI19–AI22 的有理常数与递归 supersolution 检查通过，其中
\(\lambda=383806606829373/390625000000000<1\)。
执行使用 uv run --offline，脚本与报告的 SHA256 记于来源记录。计算只校验有限代数和常数；AI24/AI29 的无穷正级数、临界输入与 PR28 限序由正文证明承担。

保留四个失败或尚缺之处：

1. AI8 的直接 Green 平均不提供小量；AI10 展示红外包络的实际损失，未证明 J 本身发散。
2. 去掉分支比例约束后，当前度数生成函数必须面对非线性分支项。同行 LB27 另精确显示，放松所有自避和弦约束并求和任意侧枝时，原 collar 收缩可被抵消至 \(5t_c\ge1\)。这是否定该无限 majorant 的收敛推断，不能用来否定实际全部树的矩估计。
3. AI32 是原接受次概率下的对数预算；它没有证明未加接受权的第二步删域分量具有同样预算。AI34 明列其额外 δ 项。
4. 分支比例大的两个分量必须在同一原 Gaussian 热根律下估计其相交收益和避免相交的配分函数成本。提高薄分量的计数精度不会自行产生这个正差；没有把 plane 源低接触尾、固定根 IIC 重叠或四电流增强事件替代原两电流响应。

原问题的三项核心输入仍未得到：非零固定纯幂的全部实网格 full law、该同一极限中的严格非 Gaussian 幅度，以及全部有限 admissible Möbius 配置的高阶协变。本批新增的是可接续的实际有限图预算和明确缩小后的正响应估计对象。
