# 真实删域与边界的非线性预测

Ising 3.3.7，batch 010，2026-10-09 UTC。作者：/root/deletion_prediction010。单点条件化与 GHS 的起始联系由 root 提出；本文的逐点展开、多点检验、立方图反例与局部三次通道由作者推进。作者稿待非贡献者完整复核。完整原题仍 **OPEN**。

## 1. 结果及场论意义

把 Ising 的两点函数当作某个高斯场的传播子，可以定义 Schur 补，但这一步本身并没有实现原模型的边界消去。本文给出三个彼此区分的结果。

1. 删去一个格点时，真实两点响应等于一个传播子乘积，减去诱导非负边界场下的连通三点响应积分。GHS 保证后一个修正逐项非负。按**真实删后模型**逐点迭代，可以得到任意孔洞的传播子图式上界。
2. 多点边界的 Schur 补包含一个精确的非线性预测协方差。自由立方图 \(\{0,1\}^3\) 上，删去一个顶点的三个邻点以后，该顶点与剩余图完全脱耦；原两点函数的 Schur 补却仍有严格正的跨分量项。这个反例对每个有限 \(\beta>0\) 成立，也包括将真实 \(\beta_c\) 放在该有限自由图上的情形。
3. 在题面指定的无限三维临界自由态中，单点条件均值的三邻点奇复合算符具有非零系数，并使条件均值到六个邻点自旋线性空间的 \(L^2\) 距离有显式正下界。这是原模型的微观结论；它没有给出复合通道在归一化块场中的存活率。

这里的立方图反例否定的是**逐项**多删域 Schur 比较。它没有否定 Loewner 矩阵比较，也没有解决零场 Ising 逆协方差是否总为 M 矩阵的问题。一次针对该反例的额外精确计算表明，在 \(\tanh\beta=1/3\) 时其差矩阵的全部 31 个非空主子式非负，因此更不能把这个例子称作 Loewner 反例。

## 2. 单点删域的精确修正

先取有限图 \(H=(V,E)\)，有限铁磁耦合 \(J_{xy}\ge0\)，零磁场和自由边界。耦合已经吸收逆温度。记 \(G_H(u,v)=\langle\sigma_u\sigma_v\rangle_H\)。所有点都保留为物理标记。删域协方差 \(G_{H\setminus D}\) 在缺少任一标记时定义为零；留在图中的对角元为一。有限模型全支撑，所以任意有限自旋子向量的协方差正定。

### 命题 DP1：单点条件化与 GHS 修正

若 \(u,v\ne z\)，置 \(F=H\setminus\{z\}\) 和
\[
 h_x^{z}=J_{xz}\quad(x\in F),\qquad
 \chi_{F,s}(u,v)=
 \operatorname{Cov}_{F,s h^{z}}(\sigma_u,\sigma_v),\quad 0\le s\le1.
\]
以 \(U_{3;F,s}(u,v,w)\) 表示该带场有限 Ising 模型的连通三点函数，包括重合标记。则
\[
 \begin{split}
 \chi_{F,1}(u,v)
   &=G_H(u,v)-G_H(u,z)G_H(z,v),\\
 A_H^{z}(u,v)
   &:=-\int_0^1\sum_{w\in F}J_{wz}
                    U_{3;F,s}(u,v,w)\,ds\ge0,\\
 B_{\{z\}}(u,v)
   &:=G_H(u,v)-G_F(u,v)\\
   &=G_H(u,z)G_H(z,v)-A_H^{z}(u,v).
 \end{split}
 \tag{DP1}
\]
因此逐项成立
\[
 0\le B_{\{z\}}(u,v)\le G_H(u,z)G_H(z,v).
 \tag{DP2}
\]

**证明。** 全局自旋翻转使奇矩为零，且 \(P(\sigma_z=+1)=1/2\)。直接条件化给出
\[
 E[\sigma_u\mid\sigma_z=+1]=G_H(u,z),\qquad
 E[\sigma_u\sigma_v\mid\sigma_z=+1]=G_H(u,v).
\]
后一个式子对 \(u=v\) 也成立。固定 \(\sigma_z=+1\) 正好在 \(F\) 的邻点上产生非负场 \(h^z\)，其余耦合不变，所以得到 DP1 第一行。有限配分函数可微，故
\[
 \frac{d}{ds}\chi_{F,s}(u,v)
       =\sum_w J_{wz}U_{3;F,s}(u,v,w).
 \tag{DP3}
\]
GHS 的准确输入是有限铁磁**二体** Ising、全部外场非负；它给出这里每个连通三点函数不大于零。[GHS] 的公式 (1.8)、(2.3)、(2.5a) 及完整证明已核对。重合标记也可直接处理：例如
\[
 U_3(u,u,w)=-2\langle\sigma_u\rangle
                \operatorname{Cov}(\sigma_u,\sigma_w)\le0,
\]
由非负场 GKS/FKG 得到符号。积分 DP3 并用 \(\chi_{F,0}=G_F\) 证明 DP1；零场 GKS 的删边单调性给出 DP2 的下界。若 \(u=z\) 或 \(v=z\)，采用零延拓，DP2 直接成为等式；可在这类情形定义 \(A_H^z(u,v)=0\)。\(\square\)

这只是经典 GHS 的直接有限模型推论，不主张文献优先权。尤其，DP1 中的三点函数位于一族明确的非零边界场下；不能用零场奇矩为零把它删去。\(A_H^z\ge0\) 是逐项符号，不是本稿证明的正半定矩阵结论。

## 3. 真正逐点删域及随机孔洞的图式上界

### 命题 DP2：真实协方差的有序展开

设 \(D=\{z_1,\ldots,z_m\}\)，令 \(H_j=H\setminus\{z_1,\ldots,z_j\}\)。先假定 \(u,v\notin D\)。则
\[
 B_D(u,v)=
 \sum_{j=1}^m
 \left[
 G_{H_{j-1}}(u,z_j)G_{H_{j-1}}(z_j,v)
      -A_{H_{j-1}}^{z_j}(u,v)
 \right].
 \tag{DP4}
\]
因而
\[
 0\le B_D(u,v)
 \le\min\!\left\{G_H(u,v),\
      \sum_{j=1}^mG_{H_{j-1}}(u,z_j)G_{H_{j-1}}(z_j,v)\right\}
 \le\min\!\left\{G_H(u,v),\
      \sum_{z\in D}G_H(u,z)G_H(z,v)\right\}.
 \tag{DP5}
\]
最后一个上界也适用于标记属于 \(D\) 的情形。

**证明。** 对 \(G_{H_{j-1}}-G_{H_j}\) 逐项应用 DP1 并望远镜求和。每步的 \(A\) 非负，且零场域单调性保证 \(G_{H_{j-1}}\le G_H\)。若标记属于 \(D\)，在最后一项的和中取 \(z=u\) 或 \(z=v\) 就得到 \(G_H(u,v)\)，足以控制零延拓的全部损失。\(\square\)

DP4 使用各个 \(H_{j-1}\) 的**真实** Ising 协方差。用反复高斯 Schur 更新代替它，会改变后续乘积和修正，DP1 的符号不能为这种替换提供归纳证明。

若 \(u,v\notin D\)，还可令
\[
 \partial_{\rm in}D=\{z\in D:\exists y\in V\setminus D,\ J_{zy}>0\}.
\]
删除这层以后，\(D\setminus\partial_{\rm in}D\) 与外部没有耦合。自由配分函数因子化给出
\[
 G_{H\setminus D}(u,v)
       =G_{H\setminus\partial_{\rm in}D}(u,v).
 \tag{DP6}
\]
因此 DP5 的无序和可以只取 \(\partial_{\rm in}D\)。这一观察把场论中的删域响应归于实际边界；它仍然需要控制该随机边界的规模和占据概率。

### 推论 DP3：任意随机孔洞

令 \(D\) 为任意随机顶点集，不要求独立、FK 结构或 Markov 性，置
\(\rho(z)=P(z\in D)\)、\(g=G_H(u,v)\)。由 \(0\le B_D\le g\)、DP5 和 Tonelli，
\[
 E B_D(u,v)^2
 \le\min\!\left\{g^2,\
     g\sum_zG_H(u,z)G_H(z,v)\rho(z)\right\}.
 \tag{DP7}
\]
若已知 \(u,v\notin D\) 几乎必然，\(\rho\) 可以换为 \(P(z\in\partial_{\rm in}D)\)。

上述无序上界与 DP6 可直接在无限格点的自由态下使用。对每个**固定实现** \(D\)，先在有限自由盒应用它，再扩大盒子。\(G_{\Lambda_L}\uparrow G\) 且 \(G_{\Lambda_L\setminus D}\uparrow G_{\mathbb Z^3\setminus D}\)，这正是两种自由态的定义；右边的非负和按单调收敛取极限。再对 \(D\) 求期望即可。没有先把随机孔洞宣布为局部函数，也不需要在这里对孔洞实现选择子列。右边允许为 \(+\infty\)，此时只有平凡的 \(g^2\) 上界有内容。

### 与已核对的 current 余项接口

在有限 \(H\) 上，令 \(C\) 为实际两条独立整数 current、源为 \((ab,\varnothing)\) 的总支撑中 \(a\) 的分量，并假设 \(G_H(a,b)>0\)。已核对的 [IC] §2 及其完整独立复核给出
\[
 P(z\in C)=\frac{G_H(a,z)G_H(b,z)}{G_H(a,b)}
\]
和
\[
 P(u,v\in C)
 =\frac{g}{G_H(a,b)}
     \{G_H(a,u)G_H(b,v)+G_H(a,v)G_H(b,u)\}
       -E B_C(u,v)^2.
 \tag{DP8}
\]
这些 current 恒等式及其物理标记、零延拓约定都继承自 [IC]；本稿没有产生新的 current 身份或新颜色。因此 DP7 给出对**同一个真实平方余项**的上界
\[
 E B_C(u,v)^2
 \le
 \min\!\left\{g^2,\
 \frac{g}{G_H(a,b)}
   \sum_zG_H(u,z)G_H(z,v)G_H(a,z)G_H(b,z)\right\}.
 \tag{DP9}
\]
可把它代回 DP8；在比较范围里更好的旧上下界仍应保留。

在 [IC] 已识别的临界 source-plus-vacuum IIC \(\mathsf I_0\) 中，旧 AR 一点身份为 \(\rho(z)=G(z)\)，所以
\[
 E_{\mathsf I_0} B_C(u,v)^2
 \le\min\!\left\{G(u-v)^2,\
 G(u-v)\sum_zG(u-z)G(z-v)G(z)\right\}.
 \tag{DP10}
\]
采用范围仅为 [IC] §2–§4 中已支付的固定根、固定标记对象与一点身份。其完整复核已经逐一检查源归一化、全分量返回、先取包含体积极限、再送远源到无穷，以及真实随机删域的识别。本稿读了这些完整证明段及完整复核；没有重新审计其全部远祖文献，也没有增添一次远祖独立审票。DP10 不把该 IIC 换成原四个同时增长的物理源。

## 4. Schur 补中实际保留的边界通道

### 命题 DP4：边界线性预测的正交分解

回到有限零场模型，固定非空 \(D\subset V\)，令 \(R=V\setminus D\)。定义
\[
 \begin{split}
 \ell_u&=G_{uD}G_{DD}^{-1}\sigma_D,\\
 m_u&=E[\sigma_u\mid\sigma_D],\qquad N_u=m_u-\ell_u,\\
 S_D(u,v)&=G_H(u,v)-G_{uD}G_{DD}^{-1}G_{Dv},
          \quad u,v\in R,\\
 \overline\chi_D(u,v)
     &=E[\operatorname{Cov}(\sigma_u,\sigma_v\mid\sigma_D)].
 \end{split}
 \tag{DP11}
\]
则
\[
 \boxed{\quad
 S_D(u,v)=\overline\chi_D(u,v)+E[N_uN_v].
 \quad}
 \tag{DP12}
\]
矩阵 \(E[NN^{\mathsf T}]\) 正半定。因此总成立
\(S_D\succeq\overline\chi_D\)；这与 \(G_{H\setminus D}\) 的大小没有自动关系。

**证明。** \(G_{DD}\) 正定，故 \(\ell_u\) 是 \(\sigma_u\) 到边界自旋线性空间的 \(L^2\) 投影。塔式期望给出
\(E[m_u\sigma_z]=G_H(u,z)\) 对每个 \(z\in D\)，所以 \(N_u\) 与该线性空间正交。再写
\[
 \sigma_u-\ell_u=(\sigma_u-m_u)+N_u.
\]
第一项与所有边界可测函数正交。取两个这样的分解的内积，即得 DP12。对任意实系数 \(a\)，\(a^{\mathsf T}E[NN^{\mathsf T}]a=E(\sum a_uN_u)^2\ge0\)，给出唯一在此使用的 Loewner 结论。\(\square\)

相应的真实删域损失满足恒等式
\[
 B_D
   =G_{RD}G_{DD}^{-1}G_{DR}
       +(\overline\chi_D-G_{H\setminus D})
       +E[NN^{\mathsf T}]
 \quad\hbox{在 }R\times R.
 \tag{DP13}
\]
若 \(D=\{z\}\)，自旋翻转强迫 \(m_u=G_{uz}\sigma_z\)，故 \(N=0\)，而 GHS 给出 DP1 中的非正第二项。对一般边界，两个修正都必须实际处理。把 Schur 补称为“真实自由边界协方差”会丢失它们。

### 二点边界与三点边界

零场条件均值是边界自旋的奇函数。当 \(|D|\le2\) 时，每个奇函数都是这一个或两个自旋的线性组合，因此 \(N_u=0\)。如果 \(D\) 还分隔 \(u,v\)，有限 Gibbs 因子化使 \(\operatorname{Cov}(\sigma_u,\sigma_v\mid\sigma_D)=0\)，从而 \(S_D(u,v)=0\)。这类线性条件均值论证是 [LUW, v1, Proposition 5.3] 环图证明的核心；这里明确沿用其已知思想。

当 \(D=\{z_1,z_2,z_3\}\) 时，每个奇条件均值可唯一写成
\[
 m_u=\sum_{j=1}^3 a_{u,j}\sigma_{z_j}
       +d_uT,\qquad T=\sigma_{z_1}\sigma_{z_2}\sigma_{z_3}.
\]
令 \(r_j=E[T\sigma_{z_j}]\) 和
\[
 Q_D=T-r^{\mathsf T}G_{DD}^{-1}\sigma_D.
\]
正交投影给出 \(N_u=d_uQ_D\)，且
\[
 E Q_D^2=1-r^{\mathsf T}G_{DD}^{-1}r>0.
 \tag{DP14}
\]
严格正性来自边界八种配置的全支撑：三次单项式不可能在全部八点上等于线性函数。若 \(D\) 分隔 \(u,v\)，则
\[
 S_D(u,v)=d_ud_v\,E Q_D^2.
 \tag{DP15}
\]
这是明确的边界奇三次通道；其系数和符号应由原模型计算，不能从一个辅助高斯边界预设。

## 5. 所有正温度下的自由立方图反例

### 命题 DP5：三点删域不满足逐项 Schur 下界

令 \(H=\{0,1\}^3\) 为实际诱导立方图，所有最近邻耦合为 \(\beta>0\)。取
\[
 \begin{split}
 u&=(0,0,1),\qquad v=(0,1,0),\\
 D&=\{(0,0,0),(0,1,1),(1,0,1)\}=N_H(u).
 \end{split}
\]
删除 \(D\) 后 \(u\) 孤立，故 \(G_{H\setminus D}(u,v)=0\)。但对每个 \(t=\tanh\beta\in(0,1)\)，
\[
 S_D(u,v)
 =\frac{8t^8(1-t^2)^3(1+t^2)(1+3t^2)}
        {Z(t)[Z(t)+2P_2(t)]}>0,
 \tag{DP16}
\]
其中
\[
 \begin{split}
 Z&=1+6t^4+16t^6+9t^8,\\
 P_1&=t+2t^3+12t^5+14t^7+3t^9,\\
 P_2&=2t^2+6t^4+14t^6+10t^8,\\
 P_3&=6t^3+6t^5+18t^7+2t^9.
 \end{split}
 \tag{DP17}
\]

**证明。** DP17 是既有 [CP, CP20] 中经过完整独立复核的自由立方图高温展开；这里采用这四个有限多项式，不重新计算旧的精度矩阵。它们来自
\(\prod_{xy\in E}(1+t\sigma_x\sigma_y)\) 的自旋求和，保留相应奇偶源的边子集。因此按 Hamming 距离 \(1,2,3\) 的协方差分别为 \(a=P_1/Z,b=P_2/Z,c=P_3/Z\)。

\(D\) 内任意两点的距离为二，\(u\) 到三个边界点的距离都为一，\(v\) 到它们的距离为 \(1,1,3\)。故
\[
 G_{DD}=(1-b)I+b\mathbf1\mathbf1^{\mathsf T},\qquad
 G_{uD}=a\mathbf1^{\mathsf T},\qquad G_{Dv}=(a,a,c)^{\mathsf T},
\]
从而
\[
 S_D(u,v)=b-\frac{a(2a+c)}{1+2b}
 =\frac{P_2(Z+2P_2)-P_1(2P_1+P_3)}
        {Z(Z+2P_2)}.
\]
直接多项式乘法给出分子
\[
 8t^8+8t^{10}-48t^{12}+16t^{14}+40t^{16}-24t^{18}
 =8t^8(1-t^2)^3(1+t^2)(1+3t^2).
\]
分母严格正，证明 DP16。\(\square\)

在 \(t=1/3\) 时，
\[
 G_H(u,v)=\frac{13}{45},\qquad
 S_D(u,v)=\frac{32}{47925},\qquad
 G_{H\setminus D}(u,v)-S_D(u,v)=-\frac{32}{47925}.
\]
因为 \(D\) 确实分隔 \(u,v\)，DP15 在此实现为
\[
 d_u=-\frac1{18},\qquad d_v=-\frac1{70},\qquad
 E Q_D^2=\frac{896}{1065},\qquad
 d_ud_v E Q_D^2=\frac{32}{47925}.
 \tag{DP18}
\]
其中 \(m_u=\tanh(\beta\sum_{z\in D}\sigma_z)\)，其三次系数为
\((\tanh3\beta-3\tanh\beta)/4=-2t^3/(1+3t^2)\)；\(d_v\) 在该有理点由直接条件自旋求和得到。DP16 已经是全 \(\beta\) 证明，DP18 只是边界通道的精确有限校准。

这个图是三维格点模型的真正有限自由诱导域。它排除适用于所有这类域、所有删集的逐项 Schur 替换或比较；它没有声称在完整无限 \(\mathbb Z^3\) 中删除同样三个点会孤立 \(u\)。完整晶格上 \(u\) 有六个邻点。

## 6. 原临界态中局部非线性通道的显式下界

### 命题 DP6：六邻点线性空间遗漏一个实际奇复合分量

现在严格取题面指定的 \(\mu_{\beta_c}^{\mathrm f}\)。更一般地，以下证明适用于任意有限 \(\beta>0\) 的零场自旋翻转不变 Gibbs 态。令 \(D=N_{\mathbb Z^3}(0)\)，记 \(P_D\) 为到 \(\operatorname{span}\{\sigma_z:z\in D\}\) 的 \(L^2(\mu)\) 正交投影。则
\[
 \begin{split}
 m_0&=E[\sigma_0\mid\sigma_D]
         =\tanh\!\left(\beta\sum_{z\in D}\sigma_z\right),\\
 \|m_0-P_D\sigma_0\|_2^2
 &\ge
 \frac{80q_\beta^6 r_\beta^6}{(1+3r_\beta^2)^2}>0,\\
 q_\beta&=(1+e^{12\beta})^{-1},\qquad
 r_\beta=\tanh(2\beta).
 \end{split}
 \tag{DP19}
\]

**证明。** 单点 DLR 条件均值只依赖六个邻点，所以塔式期望给出第一行。每个单点条件自旋概率至少为 \(q_\beta\)。逐个规定六个邻点的符号，并对其余自旋求条件期望，得到每一种配置 \(\tau\in\{-1,1\}^6\) 的概率至少为 \(q_\beta^6\)。特别，邻点 Gram 矩阵严格正定。

在六维均匀立方体上写 \(f(\tau)=\tanh(\beta\sum_i\tau_i)\) 的 Walsh 展开。任意三个不同坐标的系数相同，且
\[
 \begin{split}
 c_3(\beta)
 &=2^{-6}\sum_{\tau}\tau_1\tau_2\tau_3
                  \tanh\!\left(\beta\sum_i\tau_i\right)\\
 &=\frac{\tanh(6\beta)-3\tanh(2\beta)}{32}
   =-\frac{r_\beta^3}{4(1+3r_\beta^2)}<0.
 \end{split}
 \tag{DP20}
\]
第二行可直接按 \(\sum_i\tau_i\) 分组：带符号的计数生成式是
\((x-x^{-1})^3(x+x^{-1})^3=x^6-3x^2+3x^{-2}-x^{-6}\)。
第三行用 \(\tanh(3s)=(3\tanh s+\tanh^3s)/(1+3\tanh^2s)\)。

对任意实 \(a_1,\ldots,a_6\)，由逐配置概率下界与均匀 Walsh 正交性，
\[
 \begin{split}
 E_\mu(f(\sigma_D)-\sum_i a_i\sigma_{z_i})^2
 &\ge q_\beta^6
      \sum_{\tau}(f(\tau)-\sum_i a_i\tau_i)^2\\
 &\ge64q_\beta^6{6\choose3}c_3(\beta)^2.
 \end{split}
\]
忽略五次通道只会减小右边。取实际 \(L^2(\mu)\) 最优线性系数，并用
\(P_Dm_0=P_D\sigma_0\)，即得 DP19。\(\square\)

这是一个明确的格点奇复合算符缺口。它没有说微观三次单项式已经对应某个规范化的连续共形主场，也没有给出其与远处线性自旋源的统一耦合下界。对增长块求和以后，协方差抵消、混合及方差归一化都仍需估计；局部严格正性不能单独推出块场非高斯。

## 7. 对原问题的作用与尚未支付的尺度代价

保留下来的正面接口是 DP4–DP10：真实删域响应可写成一串局部、非负场连通响应，并且能对 [IC] 的同一个平方余项作图式控制。多点高斯消去失败的原因也由 DP12–DP18 精确定位为边界非线性预测。

目前无序图式仍可能过大。为量化这一点，**另外假设**一个尚未在原模型证明的两侧逐点界
\(G(x)\asymp(1+|x|)^{-\alpha}\)，\(1<\alpha<2\)。
若 \(0,u,v\) 两两距离都与 \(R\) 可比，按靠近三个标记的区域与远尾分区求和可得
\[
 \sum_zG(z)G(u-z)G(v-z)\asymp R^{3-3\alpha}.
\]
近各标记的和使用 \(\alpha<3\)，远尾使用 \(3\alpha>3\)；一个远离三标记、体积与 \(R^3\) 可比的区域给出下界。因此 DP10 的第二个上界项与 [IC] 的链项 \(G(u-v)[G(u)+G(v)]\) 的比值尺度为 \(R^{3-2\alpha}\)。在允许的 \(\alpha\le3/2\) 区间，它没有趋零；再与平凡项 \(G(u-v)^2\) 取最小值也只给同阶控制。这只是**附加假设下对估计强度的诊断**，不是从原题的分布极限要求反推出一个未证明的逐点衰减律。

值得继续的具体对象是：DP4 中按几何顺序保留的真实删后传播子、DP6 的随机内边界占据，以及 DP12 的边界复合预测协方差。这些量需要在原 current 法及原增长源归一化下取得尺度一致控制。本文没有得到这种控制，也没有取得非高斯四点幅度、固定纯幂归一化、全网格场收敛、全部 Schwartz 混合矩、OS 聚类或 Möbius 协变。

## 8. 来源、取舍与验证范围

- **[GHS]** J. L. Lebowitz, *GHS and other Inequalities*, Commun. Math. Phys. 35 (1974), 87–92，[作者原文](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf)，DOI [10.1007/BF01646608](https://doi.org/10.1007/BF01646608)。完整机器文本与印刷 pp.88–91 的实际页面已读，核对 (1.8)、(2.3)、(2.5) 及其基于复制自旋、域配分函数对数超模性的完整证明。这里只采用有限二体铁磁、逐项非负场的 GHS 及相应 GKS/FKG 条件，不采用未证明的 Loewner 加强。
- **[LUW]** S. Lauritzen, C. Uhler, P. Zwiernik，[arXiv:1905.00516v1](https://arxiv.org/pdf/1905.00516v1)，§5.2、Proposition 5.3 及其完整证明（打印 pp.22–23）已读：零场环图的逆 M 结论利用二点边界条件均值线性。另核对了 [v3](https://arxiv.org/html/1905.00516v3) 的模型定义和 §5.3；该版本不再包含上述 Proposition 5.3，本文按实际使用的 v1 定位，不推测删去原因。
- **[Sokal]** A. D. Sokal，[1982 原文](https://www.numdam.org/item/AIHPA_1982__37_4_317_0.pdf)，§5.1a、打印 p.374 的问题表述已读。一般逆传播子非对角符号是既有问题；本稿不宣称解决其零场版本。
- **[CP]** 本 unit [configuration-potential.md](configuration-potential.md)，全文和 [完整独立复核](../msg/configuration-potential-review.md) 已读。采用范围为 CP20 的四个自由立方图多项式及其实际图；既有非最近邻精度矩阵结论只用来避免重复工作。
- **[IC]** 本 unit [iic-capacity.md](iic-capacity.md)，§1–§4 的全部有限恒等式、固定根一点身份与随机删域证明已读；[完整独立复核](review-iic-capacity.md) 及 [交接](../msg/review-iic-capacity.md) 也已完整阅读。采用范围在 DP8–DP10 逐一限定。其固定根多 current 交叉结果不进入本稿证明。
- 本 unit [semigroup-stein.md](semigroup-stein.md) 的来源段记录了早期带场 MTP2 反例及上述逆 M 前例；定向阅读用于排除重复，不把带场结论升级成零场结论。本文没有新增任何其他 unit 的未核查定理。

候选形成顺序为：先检验单点条件化与逐点迭代，写出一般线性/条件预测差；再阅读先前有限立方图及逆 M 范围记录，检索原始来源；最后以真正立方图筛查多删域比较。探索性精确求和首先找到了 DP16 的 \(t=1/3\) 反例，随后推出其全温度因式。一般逆 M 路线因没有新的可支付机制而停止；没有继续做“未找到反例即当作证据”的搜索。

[精确程序](../check/deletion_prediction.py) 与 [运行记录](../check/deletion_prediction.json) 只检验本批新增的条件预测分解、选定三点删域反例、其全温度多项式因式、真实逐点展开和六邻点三次系数。没有重跑旧的 current 或精度矩阵程序，没有用有限实验验证 IIC 极限或临界尺度。探索性调用、额外 Loewner 范围检查、实际来源失败以及最终冻结身份见 [作者交接](../msg/deletion-prediction.md)。
