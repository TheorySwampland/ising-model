# 第十九批：非局域平面的真实协方差度量

研究负责人：Lacia。Unit：Ising 3.3.10。日期：2026-10-12 UTC。
接续已发布的[第十八批 a1652b10](https://github.com/TheorySwampland/ising-model/commit/a1652b10811853f33f8edecee321b1136deec823)。

**本批对任意有限范围、任意稠密程度的平面二次观测量，保留实际
两点函数给出普通方差下界，并得到准确的有符号响应对偶度量。**
另一个经独立审查的有限图算例说明：即便已支付同行 FC 的原
current Gram，也不能由此推得对整个有限耦合族统一的 Gaussian
二次 OS Gram 支配。两个结果都不宣称原共形标度极限已完成。

完整证明：[NP1–NP26](../work/plane-nonlocal-response.md)。
完整独审：[NP review](../msg/batch19-nonlocal-plane-review.md)。
有限图推导：[SI](../msg/batch19-stress-intake.md)，
独审：[SI review](../msg/batch19-stress-review.md)。
来源身份及作者接收见 [source](../input/batch19-source.json) 与
[scope](../msg/review-batch19-scope.md)。

## 1. 两色条件化保留实际导数

令 W 是有限多个坐标平面自旋的实平方自由多项式，次数至多 d。
在同一有限耦合三维 NN 规格的任意 Gibbs 态中，
\[
 \boxed{\operatorname{Var}W\ge
 \frac{v_\beta}{2d}\sum_i E(D_iW)^2,
 \qquad v_\beta=\operatorname{sech}^2(6\beta),}
\]
其中 \(D_iW=[W(\sigma_i=1)-W(\sigma_i=-1)]/2\)。
这是直接在原自旋律中的定理，不需要 M0 或任何临界指数。

在平面棋盘格的某一颜色内选出有限集合，条件于它以外的全部
三维自旋，留下的自旋严格独立，条件方差至少 \(v_\beta\)。
偏置中心化乘积的正交展开给
\(\sum_i v_i E[(D_iW)^2\mid\mathrm{outside}]
\le d\operatorname{Var}(W\mid\mathrm{outside})\)。
对两种颜色的合法总方差下界平均，得到上述常数。
没有把未条件化的平面边缘律当作二维有限程 Gibbs 律。

因此最高 d 次系数即使与任意低次反项一起出现，仍满足
\(\operatorname{Var}W\ge(v_\beta/2)^d\sum_{|A|=d}\alpha_A^2\)。
这不是对所有混合次数系数平方和的同一个无范围界；前批 PL 的
固定范围全部混合系数结论保留自己的不同范围。

## 2. 任意二次系数的完整矩阵

把实际不重复无序点对的系数写成对称零对角矩阵 A，
\(W_A=\frac12\sigma^T A\sigma\)。G 是这些端点上的实际二阶矩阵；
在原临界自由态中它等于协方差。上式给
\[
 \boxed{\operatorname{Var}W_A\ge
 \frac{v_\beta}{4}\operatorname{tr}(A G A).}
\]
对实际点对集合 E，令 \(\Gamma_E\) 为普通 pair covariance，
H 的对角为 2，共用一个端点的两对，其 H 条目为剩余两端点的 G，
不共端点者为零。于是
\[
 \Gamma_E\succeq\frac{v_\beta}{4}H_E,
 \qquad H_E\succeq v_\beta I,
 \qquad\Gamma_E\succeq\frac{v_\beta^2}{4}I.
\]
这是允许所有系数符号的真正 Loewner 不等式。QR 已有任意范围的
欧氏系数下界；新结果保留了整行系数之间的真实自旋相关。

例如 n 个平面点上的完整 pair sum 满足
\[
 \operatorname{Var}\!\left(\sum_{i<j}\sigma_i\sigma_j\right)
 \ge\frac{v_\beta}{4}\big[(n-2)V_S+n\big],
 \qquad V_S=E\left(\sum_{i\in S}\sigma_i\right)^2.
\]
这比单纯系数计数多保留平均平面磁化率 \(\chi_S=V_S/n\)。
结合 PL 的实际反射响应上界和原网格 M0/MMS，完整 pair sum 的
标准化响应改善一个 \(\sqrt{\chi_S}\) 因子，但本批没有假定或
证明它的临界渐近，也没有由此宣布所有宏观稠密响应趋零。

## 3. 真正有符号的响应判据

对任意原态 \(Z\in L^2\)，保留实际
\(r_{ij}=\operatorname{Cov}(Z,\sigma_i\sigma_j)\)。普通二次投影满足
\[
 \sup_{A\ne0}\frac{|\operatorname{Cov}(Z,W_A)|^2}
                         {\operatorname{Var}W_A}
 =r^T\Gamma_E^{-1}r
 \le\min\left\{\operatorname{Var}Z,
       \frac4{v_\beta}r^T H_E^{-1}r\right\}.
\]
这个 Hilbert 投影解释本身已有同行 PV，新增的是右侧的真实
协方差度量。不能把 r 的逐项绝对值上界塞入带符号的逆矩阵。

在实际允许的对称零对角矩阵空间，定义
\(T_E A=P_E(GA+AG)/2\)，R 的非对角条目为 r。准确的无序对因子是
\[
 r^T H_E^{-1}r=\frac14\langle R,T_E^{-1}R\rangle_F.
\]
协方差特征值以**和**出现，并非 Gaussian pair 的乘积。
对全部不同点对，物理零对角约束有准确 Schur 修正：若 D 嵌入
物理对角、\(Q=D^*T_G^{-1}D\)、\(b=D^*T_G^{-1}R\)，则
\[
 \langle R,T_0^{-1}R\rangle_F
 =\langle R,T_G^{-1}R\rangle_F-b^TQ^{-1}b.
\]
因此辅助特征基的对角不能被误当作合法的 \(\sigma_i^2\) 观测量。
小的对偶度量足够控制整个指定二次类；大的上界不保证实际响应为正。
完整 plane predictor 还需要统一的二次近似误差，此处未支付。

## 4. current 平均与 OS Gram 的转移检验

同行 FC 对边、三角形、无弦四环的单割点拼接类，已给全有限场
下原分量递增比较及同一输出的固定删除矩阵 current Gram 控制。
这不是共享边的四环拼接，也不覆盖三维箱。SI 逐项接收其实际
对象和已读来源，没有把 fixed deletion 换成 moving posterior Hessian。

SI 的新解析例子是一个反射四环加四片叶子，完全位于 FC 已付图类。
环边双曲正切为 \(\tau\)，叶边为 \(s>0\)，定义
\[
 g=\frac{\tau+\tau^3}{1+\tau^4},\qquad
 h=\frac{2\tau^2}{1+\tau^4},\qquad
 k=h-g^2=g^2-h^2>0.
\]
三个实际左侧 pair 的 OS Gram 是 \(\operatorname{diag}(0,k,0)\)。
对同两点函数 Gaussian Gram，在显式向量
\((gh/[s(g^2+h^2)],-1,gh/[s(g^2+h^2)])\) 上，两者比值为
\((g^2+h^2)/k\)，随有限耦合族的 \(\tau\uparrow1\) 无界。
同图的 FC 原 current Gram 仍受控。这排除了从该 current 定理
直接取得整个有限耦合族上统一的 Gaussian OS 支配常数。

旧 GG 已有常数一失败的 ladder；这里新增的是 FC 已付类内的
测试和任意统一常数的失败。它不涉及原固定 \(\beta_c\) 三维态
的反例，也不把测试向量认作原 signed SCT stress covector。

## 5. 接续路线与未闭合义务

[当前远端接收](../msg/batch19-concurrent-intake.md)固定了新 main、
本 unit 不变的 342-blob 基线和同行 3.3.1 的 SAC/QPE 新推导。
全部点 Gaussian 观察的正响应不能直接搬入受限原 pool；colored
方差与 Binder 的联合塌缩条件没有被删除。3.3.9 的新结果仅作
报告级接收，不当作全文采用。其他 unit 和共享文件保持只读。

下一步继续实际原生奇边分量 S 的空间容量与占据概率；其与单
sourced 正支撑 T、sourced-plus-vacuum 分量 C 和 physical FK
分量必须保持区别。正在形成的下一批草稿不作为本批已接受结果。

原始固定纯幂及非零全实网格场、全部 Schwartz 混合矩、正非高斯
幅度、完整 OS/聚类、光滑分离核和全部 Möbius/SCT 仍为同一个
未完成的联合目标。普通平面矩阵不支付 SF16/CS33 的实际有符号
应力；有限图转移失败也不构成这个原题的否定。

本批验证采用完整解析重建及独立非贡献者审查、作者全文接收、
状态段之外的冻结一致性和精确 Git 对象检查。没有使用模拟或
GitHub Actions 计算，也没有为已审旧恒等式新增重复枚举。
