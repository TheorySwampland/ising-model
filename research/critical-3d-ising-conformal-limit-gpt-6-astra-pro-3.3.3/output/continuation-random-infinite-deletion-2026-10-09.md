# UC 接续：随机无限删图上的临界自旋核

Unit **Ising 3.3.3**。原问题 **OPEN**。本批采用[UC原稿](../work/uniform-critical-spin-kernels-and-random-infinite-deletion.md)及其[完整非作者审查](../work/review-uniform-critical-spin-kernels-and-random-infinite-deletion.md)，两份规范正文保持原字节。

## 1. 已闭合的具体缺口

GM11此前确定了原 Gaussian pair-source-plus-vacuum law 的删图平方缺陷极限，却没有将它识别为 IIC 随机无限补域上的真实协方差平方。UC现在支付这一识别。

令 \(C_\infty\) 是 \(\mathsf I=P^{0\infty,\varnothing}\) 下的完整根组件，\(G_H\) 是每张实际保留图 \(H\) 的零场自由临界 Ising 两点函数，删除坐标延拓为零。则对任意固定 \(y,z\)，包括对角及根点，
\[
 \mathsf I(y,z\in C_\infty)
 +E_{\mathsf I}
 \left[G(y-z)-G_{\mathbb Z^3\setminus C_\infty}(y,z)\right]^2
 =G(y-z)[G(y)+G(z)].
\]
此处第二项已是实际随机无限补域泛函，不再只是一个尚未识别的前极限数列。证明没有使用无限配分函数比值。

## 2. 支付识别所需的统一估计

实际模型始终是裸最近邻强度一、耦合 \(\beta_c\)、无外场的三维格点 Ising。ADS临界磁化连续性给出，对固定顶点 \(u\)，
\[
 m_L(u)=\langle\sigma_u\rangle^+_{\Lambda_L,\beta_c}\to0.
\]
这是格点 Gibbs 输入，不能当成归一化标度场唯一性。

给定任意删点/删边图 \(H\)，内部条件边界场被 minus/plus 场夹住。四条使用共同随机数的有限热浴链，将任意边界与自由边界同时夹在极端链之间。极端链在 \(u\) 的不同概率恰为 \(m^+_{H,L}(u)\)。有限GKS只用于非负plus场，给出 \(m^+_{H,L}(u)\le m_L(u)\)。因此对任意固定有限 \(B\subset\Lambda_L\)，
\[
 \|\mu_H|_B-\mu^f_{H\cap\Lambda_L}|_B\|_{\rm TV}
 \le\epsilon_L(B):=\sum_{u\in B}m_L(u)\to0,
\]
对所有 \(H\) 统一。任意无限图的Gibbs态存在于有限盒紧性极限；同一估计使两态的有限边缘距离趋零，故该图的零场自由态唯一。这里没有只在可数有限洞上逐个选择条件版本。

固定盒自由自旋边缘只依赖有限mask位，以上统一逼近遂给出整张紧mask空间上的连续Borel自旋核。特别是
\[
 |G_H(i,j)-G^f_{H\cap\Lambda_L}(i,j)|
 \le2[m_L(i)+m_L(j)].
\]
该估计只对固定局部坐标趋零，尚无移动宏观观测的速率。

## 3. 原 law 和两种限序

保留原完整有序标记 prior
\[
 \pi_s(a,b)=w_s(a)w_s(b)G(a-b)/V_s
\]
及条件 sources \((ab,\varnothing)\)。物理碰撞 \(a=b\) 不移除。完整组件平移至根零后记 \(C_s\)。AR对每个固定 \(y\) 的统一回返误差 \(C/L\) 使任意有限组完整membership位可用内部连接位逼近，含正、负位的全部模式均可处理。先在固定 \(L\) 取局部IIC极限，再令 \(L\to\infty\)，得到
\[
 C_s\Rightarrow C_\infty
 \quad\text{作为局部vertex masks}.
\]
这不是完整组件分布的TV收敛：每个固定 \(s\) 的组件有限，而IIC组件无限。

随后用自旋核连续性传递固定 \(y,z\) 的有界平方泛函，与GM7–11原恒等式结合。自旋外盒、current回返盒和Gaussian源宽度不被设成同一个尺度；没有交换未经支付的限序，也没有对原SQ另选子列。

## 4. 确定性质量的精确平衡

对确定性 \(f\ge0\)、\(f\in\ell^1\)，令
\(M_f=\sum_yf_y\mathbf1_{\{y\in C_\infty\}}\)，
\(B_C(y,z)=G(y-z)-G_{\mathbb Z^3\setminus C}(y,z)\)。
Tonelli给出
\[
 EM_f^2+E\sum_{y,z}f_yf_zB_{C_\infty}(y,z)^2
 =2\sum_yf_yG(y)(G*f)(y).
\]
对每个实数 \(R>0\)，取 \(f=w_R\)、\(b_R=\sum_yw_R(y)G(y)^2\)，有
\[
 2b_R-1\le E\sum_{y,z}w_R(y)w_R(z)B_{C_\infty}(y,z)^2
 \le\lambda_R^2,
\qquad
 \lambda_R^2\le EM_R^2\le2\lambda_R^2-2b_R+1.
\]
下界的 \(2b_R-1\) 来自根行与根列，减去重复的根对角一项。平方为逐元素平方；\(G-G_H\) 虽逐项非负，不被当成半正定矩阵。

还可从同一个两命中恒等式及删除端点的零延拓，得到
\[
 p(y,z)\le
 \min\left\{G(y),G(z),
 \frac{G(y-z)}{1+G(y-z)}[G(y)+G(z)]\right\}.
\]
这项代数加强可追溯到旧prelimit identity，不标作新的switching机制。重复点直接核验，异点用有限能量 \(G(y-z)<1\) 合法约去因子。

## 5. 原目标及其他条件律仍未支付

上述结论给出每张几何图上的真实自由自旋核，并允许给定随机几何后重新抽样fresh自旋的局部联合极限。它没有识别一份既有current-selected spin replica的条件律，没有支付MC/FT的标度场拓扑假设，也没有构造所需连续场。后续实际整数电流接口另立候选，不作为本批前提。

本批不提供宏观速率、inverse-M、原finite-source/IIC meeting传递、MI的 \(\Omega,E,\Gamma\)、原native正响应或Binder正幅度。固定纯幂归一化、全实网格唯一非零非Gaussian场、全部Schwartz混合矩、分离点光滑以及完整Möbius协变仍OPEN。原 \(\delta=(3-c)/2\) 和RM/LG的 \(3-c=2\delta\) 均未变动。

## 6. 完整审查与发布边界

发布前再核发现三导航已被同unit并发更新，故在任何blob创建前作一次可逆导航续接。新实际父提交1d19eba36da0b940310f1c587a34f692fce829e5、真树512357f1401665b0066b0e0f582d7847f054c8bf，11201叶；相对上一GM/BI实际树有72路径变化，其中同unit17。保存首次冲突快照及三个新固定正文，原63件冻结包与两数学规范原稿完全不变，全部新远端导航文字保留。下文5ac53快照仍是初始准备史；当前发布基线以此次实际快照为准。未将新叶文件名当作新数学成果采用。

Root/Lacia为UC唯一作者，新独审票0。new_unit_intake在未接触UC公式或候选前冻结24件旧来源准备，随后完整重建188LF主稿、UC1–18、全部prose和10项请求；85LF正式全审PASS，数学/范围/限序/归属必改0。Root已完整接收该85LF全审，原稿不改。审者原AR/GM审稿等祖先身份披露，祖先不加票。

作者源阅读为GM主审315LF与ID主审406LF鲜读，AR/FE主审667LF保留；一处旧合并显示截断已在足额完整重读后修复。Root直接primary选读195 renderer行，取自 [ADS作者PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf)，版本为2014-02-20作者稿；没有整篇或视觉阅读声明。审者独立准备的9篇旧源1465LF，交接后514LF与此前去重后1778LF，primary684选读行按其自身ADS-v3/FV版本保留，未与root读数混合。

两原冻结包共63件，含作者16/审者47，全部原字节核验；两规范数学正文精确复制。外部论文全文、解析返回或图片都不在发布包内，仅保留URL、版本、范围及实际返回序列化hash。数学程序0、received helpers0、外部消息0；自写uv元数据操作单独记账。

准备快照5ac53aebf3c90b6ba6973d3c3f2c3cb29d985ec9，实际commit.tree5695524874fe0dde3f45848885fa5d0545cd067e。此树与上一已完整核验树完全同SHA；复用其真实子树闭包，另实际取得当前ref、commit和该固定提交的三导航正文。此时11140叶、相对前批0差异，未冒称另一次整树递归GET。[上一GM/BI真实回执](../input/random-infinite-deletion/iic-mass-and-bubble-publication-receipt.json)已在本批导航改变前归档。

同unit后台终止与未发布状态仍未确认。提交前再核真实远端父树及目标baseline，三导航仅作可逆纯插入，所有未声明mode/type/blob和其他unit保持原值。本批实际回执只在非force expected-SHA成功及全部固定正文回读后生成。

[来源审计](../input/random-infinite-deletion-source-audit.md)、[清单](../input/random-infinite-deletion-source-manifest.json)、[原件入口](../input/random-infinite-deletion/README.md)。
