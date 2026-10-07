# 融合响应点核的算子升级独立复核

日期：2026-10-07，第八批。复核分支独立于 fusion-response 主稿作者。
完整读取 [fusion-response.md](fusion-response.md)，本次逐项认证的范围是 §2—5 的
“任意 \(\ell^2\) 源方差界 \(\Rightarrow\) 分离纯差分算子界
\(\Rightarrow\) 双侧点核 \(R^{-3}\)”、
一侧融合响应 \(R^{-5/2}\)，以及它们在 §6、§8 中的直接解释。

开始复核时主稿的本地内容 blob 为
2d72a266a817f11ced1315467f769eba3731fd95。
它是本地内容标识，不是已发布提交。
作为输入的 peer 各向异性方差定理 (F3) 由主稿和 root 另行独立重建；
本稿不把这项既有结果重新归为原创，也不以有限枚举代替该无限体积输入。
§7 的具体 20 自旋多项式反例已读取，但未在此分支重新枚举全部配置，其计算认证由对应 checker 和 root 承担。

**结论。** 在 (F3) 的准确任意 profile 范围内，主稿的双 \(E_g\) 点核
\(O((1+|x-y|_\infty)^{-3})\) 升级成立。
四阶 cutoff、普通 \(\ell^2\) 中的 \(A_R^{1/2}KA_R^{1/2}\) 插值以及格点 delta 成本均无遗漏。
使用实际红外与中心化 Lebowitz 界后，一侧键差对键能量的
\(O((1+|x-y|_\infty)^{-5/2})\) 结论也成立。
这些结论没有场 law、(P)、连续旋转或非高斯前提。

## 1. 被使用的输入与量词

令
\[
 B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
 d_{ij}(x)=B_i(x)-B_j(x),\qquad
 D_{ij}(h)=\sum_xh_xd_{ij}(x).
\]
固定实际临界零场最近邻自由态。
需要以下输入：

- 对所有有限有符号源，普通方差满足
  \[
  \operatorname{Var}D_{ij}(h)\le C_0\|h\|_2^2.
  \tag{RF1}
  \]
  源支集形状、位置、大小和符号任意；两侧源可互不相同。
- 每个原生法向
  \(v=\pm e_i\) 或 \(\pm e_i\pm e_j\)
  的半空间柱函数 OS 商上，向前平移 \(v\) 是正自伴收缩 \(T_v\)。
  对角一次平移增加的法向层号是 \(d_v=|v|^2=2\)。
- 固定自由态的平移、原生镜面和立方不变性。
  特别地 \(\mathbb Ed_{ij}(x)=0\)。
- 一侧对两自旋估计另外使用
  \(G(x)\le C(1+|x|)^{-1}\) 和中心化两键的普通 Lebowitz 上界。

(RF1) 先由普通协方差 Cauchy–Schwarz 复化：
\[
 |\operatorname{Cov}(D_{ij}(\overline h),D_{k\ell}(g))|
 \le C_0\|h\|_2\|g\|_2.
 \tag{RF2}
\]
因此混合指标的核也定义一个普通 \(\ell^2\) 有界算子。
不要求它自伴，后面的插值同样适用。

## 2. 共同分隔几何与单法向谱差分

令 \(r=y-x\)、\(R=|r|_\infty\)，选 \(|r_i|=R\) 的主坐标。
按各分量的符号置
\[
 v_0=\epsilon_i e_i,\quad
 v_1=\epsilon_i e_i+\epsilon_j e_j,\quad
 v_2=\epsilon_i e_i+\epsilon_k e_k.
 \tag{RF3}
\]
矩阵的行或列做基本整数消元后成为带符号单位阵，所以行列式为 \(\pm1\)。
且每个 \(v_\alpha\cdot r\ge R\)。

对 \(U^*=x+Q_{R/20}\)、\(V^*=y+Q_{R/20}\)，
每个法向的两个锚点投影最多损失
\(2\|v_\alpha\|_1(R/20)\le R/5\)，故差至少 \(4R/5\)。
方向键差的自旋端点相对锚点最多偏移一层；
大 \(R\) 时仍有 \(3R/4\) 的共同严格间隙。
所有小 \(R\) 最终由局部自旋有界性吸收入固定常数。

对固定一个 \(v\)，在低侧扩大盒上方选整数平面 \(\theta_c\)，令
\[
 L=\left\lfloor\frac{R}{8d_v}\right\rfloor,\qquad
 F_h=\theta_cD_{ij}(h),\qquad
 G_g=\tau_{-Lv}D_{k\ell}(g).
\]
高侧内移损失的投影为 \(d_vL\le R/8\)，故仍保留正的 \(cR\) 间隔；
两向量均属于该法向的正侧多项式域。

反射后的 \(F_h\) 一般未必仍写成相同前向键差 profile，
但这不会破坏 (RF1) 的使用：
完整实际 law 的反射不变性使其普通方差恰等于原 \(D_{ij}(h)\) 的方差。
普通 Cauchy–Schwarz 因而给
\[
 \|F_h\|_\theta\le\sqrt{C_0}\|h\|_2,\qquad
 \|G_g\|_\theta\le\sqrt{C_0}\|g\|_2.
 \tag{RF4}
\]
没有把反射后的各项拆开取绝对值。

精确矩阵元为
\[
 \operatorname{Cov}(D_{ij}(h),D_{k\ell}(g))
 =\langle F_h,T_v^LG_g\rangle_\theta.
 \tag{RF5}
\]
将低侧全部自旋端点向外平移 \(-v\)，反射后成为向前平移 \(+v\)。
因此低侧中心的 \(m\) 阶向外差分插入 \((T_v-I)^m\)。
正谱给
\[
 \sup_{0\le\lambda\le1}\lambda^L(1-\lambda)^m
 \le \left(\frac{m}{eL}\right)^m,\qquad m\ge1.
\]
结合 (RF4)，对任意 \(h,g\) 得
\[
 \left|\sum_{u,w}\overline h_u g_w
       \nabla_{-v,u}^{\,m}C(u,w)\right|
 \le C_mR^{-m}\|h\|_2\|g\|_2.
 \tag{RF6}
\]
\(m=0\) 用上界一。高侧向外差分同理。
相反方向的有限阶差分只是在基点平移有限步以后写成此式；
所需阶数至多四，cutoff 与扩大盒之间有足够余量。
若为严谨计入所有 Leibniz 和基点平移，只需一次选取足够大的固定 \(R_0\)；
\(R<R_0\) 本来由有界自旋处理。

不同 \(v\) 的推导分别在各自的 OS Hilbert 空间中进行。
(RF6) 的产物是普通 source 双线性型估计，
后面没有将不同方向的 \(T_v\) 放入同一 Hilbert 空间相乘。

## 3. cutoff 后的四阶算子估计

用固定光滑函数的格点采样取 \(\chi_x,\chi_y\)，
支集半径为 \(R/100\)，在内盒等于一。
令
\[
 K(u,w)=\chi_x(u)C(u,w)\chi_y(w).
 \tag{RF7}
\]
这是普通 \(\ell^2\) 有界算子，\(\|K\|\le C\)；
有限支集使它还是有限秩，但论证不依赖有限秩的额外正性。

为避免将离散 Leibniz 误用成固定同一 source，直接在 kernel 上展开：
\[
 \nabla_v^m[\chi_x(u)C(u,w)]
\]
是 \(m+1\) 项的和，每项为某个适当平移后的
\[
 (\nabla_v^j\chi_x)(u)\,
 (\nabla_v^{m-j}C)(u+\ell v,w)
\]
乘二项式系数，\(|\ell|\le m\)。
与任意 \(h(u),g(w)\) 配对后，
低侧 source 成为 \(h\) 乘 cutoff 差分并有限平移，故其 \(\ell^2\) 范数至多
\(C_jR^{-j}\|h\|_2\)；
高侧 source 为 \(\chi_yg\)，范数至多 \(C\|g\|_2\)。
所有锚点仍在扩大盒内。
对剩余 kernel 差分使用 (RF6)，每项恰给
\(R^{-j}R^{-(m-j)}\)。
于是
\[
 \|\nabla_{v_\alpha}^mK\|_{\ell^2\to\ell^2}
 \le C_mR^{-m},\qquad 0\le m\le4.
 \tag{RF8}
\]
对 \(K^*\) 同样处理高侧向外差分；或者把两盒交换并取法向 \(-v_\alpha\)。
这给所需右侧差分界，且
\(\nabla_{-v}^*\nabla_{-v}=\nabla_v^*\nabla_v\)。

此步骤保留两侧任意、互不相同的 profile；
没有由逐 kernel 元素界重新求和造成体积损失。

## 4. 普通算子插值与格点 delta 成本

置
\[
 A_R=I+R^4\sum_{\alpha=0}^2
       (\nabla_{v_\alpha}^*\nabla_{v_\alpha})^2.
 \tag{RF9}
\]
对每个固定 \(R\)，它有界、正自伴且 \(A_R\ge I\)，所以正负复幂均定义。
由于
\[
 \nabla_v^*=-\tau_{-v}\nabla_v,\qquad
 (\nabla_v^*\nabla_v)^2=\tau_{-2v}\nabla_v^4,
\]
(RF8) 恰给
\[
 \|A_RK\|\le C,\qquad \|KA_R\|\le C.
 \tag{RF10}
\]
没有出现未经控制的混合方向四阶差分；
这也是 (RF9) 选用“纯四阶之和”的必要好处。

固定 \(R\)，对
\[
 F(z)=A_R^z K A_R^{1-z}
\]
应用三线定理。
因 \(\log A_R\) 有界，矩阵元关于 \(z\) 整；
条带内有一个有限的、允许依赖 \(R\) 的整体范数界
\(\|F(z)\|\le\|A_R\|\,\|K\|\)。
边界上
\[
 F(it)=A_R^{it}(KA_R)A_R^{-it},\qquad
 F(1+it)=A_R^{it}(A_RK)A_R^{-it}.
\]
虚幂酉性和 (RF10) 给与 \(R,t\) 无关的共同边界常数。
逐标量矩阵元使用三线定理后取单位向量上确界，得到
\[
 \|A_R^{1/2}KA_R^{1/2}\|\le C.
 \tag{RF11}
\]
\(K\) 可以不自伴；这里不需要 OS 正性或不同方向谱可交换。

Fourier 符号为
\[
 a_R(p)=1+R^4\sum_{\alpha=0}^2
           |e^{ip\cdot v_\alpha}-1|^4.
\]
(RF3) 的 unimodular 性使 \(p\mapsto(p\cdot v_\alpha)_\alpha\)
成为保持 Haar 测度的 torus 自同构；
不是仅在原点附近作一个 Jacobian 替换。
所以不存在未处理的额外格点零模。
在代表立方体上
\(|e^{iq}-1|\ge2|q|/\pi\)，并有
\(\sum_\alpha q_\alpha^4\ge|q|_2^4/3\)，故
\[
 \begin{split}
 \|A_R^{-1/2}\delta_x\|_2^2
 &=\frac1{(2\pi)^3}\int_{\mathbb T^3}a_R(p)^{-1}\,dp\\
 &\le C R^{-3}
       \int_{\mathbb R^3}\frac{dq}{1+c|q|^4}
 \le C'R^{-3}.
 \end{split}
 \tag{RF12}
\]
末积分在三维有限；二阶符号会在这一端失败，四阶在此恰好足够。

当 \(\chi_x(x)=\chi_y(y)=1\)，
\[
 \begin{split}
 |C(x,y)|
 &=|\langle A_R^{-1/2}\delta_x,
       (A_R^{1/2}KA_R^{1/2})A_R^{-1/2}\delta_y\rangle|\\
 &\le CR^{-3}.
 \end{split}
 \tag{RF13}
\]
两个 delta 各付 \(R^{-3/2}\)。
三个主坐标和全部符号只有有限种组合，故常数全方向统一。
局部有界性吸收小 \(R\)，得到主稿 (F1)。

## 5. 一侧融合源对中心化两自旋

本节的额外几何是：同三个原生法向同时将低侧扩大源盒与两个高侧自旋分隔，
内移以后仍有 \(cR\) 的正时间间距。
不要求高侧两个自旋彼此保持宏观分离。

令 \(X_{u,v}=\sigma_u\sigma_v-G(u-v)\)。
内移后用实际反射对称性，
\[
 \|X_{u',v'}\|_\theta^2
 =\operatorname{Cov}
   (\sigma_{\theta u'}\sigma_{\theta v'},\sigma_{u'}\sigma_{v'}).
\]
中心化精确减去内部配对 \(G(u'-v')^2\)。
普通 Lebowitz 上界只留下两个跨面配对：
\[
 \|X_{u',v'}\|_\theta^2
 \le G(\theta u'-u')G(\theta v'-v')
   +G(\theta u'-v')G(\theta v'-u').
\]
所有四个距离均至少 \(cR\)，实际红外界因而给
\[
 \|X_{u',v'}\|_\theta\le CR^{-1}.
 \tag{RF14}
\]
若 \(u=v\)，中心化 observable 为零，仍包括在结论内。

把 (RF14) 替换 (RF4) 的高侧估计，
对低侧任意 \(\ell^2\) profile 作对偶，得到局部响应
\(r(z)=\operatorname{Cov}(d_{ij}(z),\sigma_u\sigma_v)\) 的
\[
 \|\nabla_{v_\alpha}^m r\|_{\ell^2(U)}
 \le C_mR^{-1-m},\qquad 0\le m\le2.
 \tag{RF15}
\]
二阶 cutoff Leibniz 给
\[
 \|f\|_2^2+R^4\sum_\alpha\|\nabla_{v_\alpha}^2f\|_2^2
 =\|A_R^{1/2}f\|_2^2\le CR^{-2},
 \qquad f=\chi r.
\]
结合单个 delta 的 (RF12)，
\[
 |r(z)|\le
 \|A_R^{-1/2}\delta_z\|_2\,
 \|A_R^{1/2}f\|_2
 \le CR^{-5/2}
 \tag{RF16}
\]
于内盒。
对高侧位置 \(u=y,v=y+e_k\)，两小簇几何正是 §2 的全方向共同分隔，
故得到主稿 (F2)。

若同几何上 \(G\le CR^{-p}\)，只将 (RF14) 改为 \(CR^{-p}\)，得 \(R^{-3/2-p}\)。
若仅有指定固定幂 law 子列的二点固定物理环带界，
对外部中心化两自旋乘 \(c^2a^{-2\Delta}\)，其跨面 OS 范数一致有界；
同一个单侧 delta 成本遂为 \(R^{-3/2}\asymp a^{3/2}\)。
这验证主稿 (F24) 的量词：物理几何、共同三个法向和跨面紧环带必须先固定。
外部两点分居融合中心两侧时，不得声称相同几何自动成立。

## 6. 直接后果与不能提升的范围

若 \(d_{12}\) 的源锚点距坐标反射平面至少 \(\rho R\)，
反射后仍为同一空间键差，主稿 (F1) 给
\[
 0\le\|D_{12}(h)\|_\theta^2
 \le CR^{-3}\|h\|_1^2.
\]
普通协方差 Cauchy–Schwarz 与 (RF1) 又给 \(C\|h\|_2^2\)。
因此二者最小值界 (F26) 成立，任意符号的源均包括。
二维 \(O(R^2)\) 锚点片可得到 \(O(R)\)，而三维 \(O(R^3)\) 体源仍只有 \(O(R^3)\)。

局部耦合响应 (F25) 需要沿有限支集真实有界 Gibbs 密度微分；
固定有限支集下该识别正确，所得 response 正是以上普通协方差。
本稿没有把它识别为已经重整化的应力张量。

必须保留以下边界：

- 三维 \(R^{-3}\) 处于对数绝对可求和边界，不能由 (RF13) 推出绝对协方差总和有限。
- \(\ell^2\) 有界核可有真实符号抵消，逐项取绝对值后再使用 (RF1) 会丢失证明的输入。
- 不同原生方向各自的 OS 正性没有在此被相乘；插值是在普通 \(\ell^2\) 中完成。
- 固定物理三维源仍只得到 \(O(a^{-3})\) 反射范数平方上界。这既不是发散下界，也不是有限应力极限。
- 本次算子升级没有制造低频额外消失、微观融合正指数、Ward 恒等式或非高斯正幅度。
- 所有平移不变核结论针对指定无限临界自由态；不赋予有限自由盒额外的平移不变性。

这份复核批准的是 (RF1) 的点核升级和相应一侧响应。
来源 (RF1) 与具体有限反例的全部证明仍按各自的独立审核记录引用。

## 7. 固定阶格点差分的自然加强

本节独立复核主稿随后增加的高阶版本。固定两个非负整数 \(m,\ell\) 与固定格点方向
\(w,w'\in\mathbb Z^3\)，先固定这些参数，再令两中心距离 \(R\) 充分大。
结论为
\[
 |\nabla_{w,x}^{\,m}\nabla_{w',y}^{\,\ell}
       C_{ij,kq}(x,y)|
 \le C_{m,\ell,w,w'}(1+|x-y|_\infty)^{-3-m-\ell}.
 \tag{RF17}
\]
对键差—方向键能量核，一侧的 \(m\) 阶源差分满足
\[
 |\nabla_{w,x}^{\,m}
       \operatorname{Cov}(d_{ij}(x),B_k(y))|
 \le C_{m,w}(1+|x-y|_\infty)^{-5/2-m}.
 \tag{RF18}
\]

### 7.1 高阶 cutoff 仍只需要纯方向估计

谱式 (RF6) 对每个固定阶数都成立；四阶并非其限制。
取
\[
 s=\max(m,\ell)+2,\qquad
 A_{R,s}=I+R^{2s}\sum_{\alpha=0}^2
                 (\nabla_{v_\alpha}^*\nabla_{v_\alpha})^s.
 \tag{RF19}
\]
对每个固定 \(s\)，将 cutoff Leibniz 展开到 \(2s\) 阶，得到
\[
 \|A_{R,s}K\|+\|KA_{R,s}\|\le C_s.
\]
理由是
\((\nabla_v^*\nabla_v)^s=(-1)^s\tau_{-sv}\nabla_v^{2s}\)，
仍然只是平移后的纯 \(2s\) 阶差分。
取 \(R\) 大于与 \(s,w,w'\) 有关的固定阈值，
所有有限平移都保留在原扩大盒中。
同一个固定 \(R\) 的三线论证给
\[
 \|A_{R,s}^{1/2}KA_{R,s}^{1/2}\|\le C_s.
 \tag{RF20}
\]
没有新增不同法向的混合 OS 插入。

### 7.2 任意固定格点方向的 delta 导数成本

由 unimodular 基，每个 \(w\) 唯一写成
\(w=\sum_\alpha n_\alpha v_\alpha\)、\(n_\alpha\in\mathbb Z\)。
在 torus 坐标 \(q_\alpha=p\cdot v_\alpha\) 中，
整数次幂的有限望远镜和给
\[
 |e^{ip\cdot w}-1|
 \le\sum_\alpha|n_\alpha|\,|e^{iq_\alpha}-1|
 \le C_w|q|.
 \tag{RF21}
\]
这包括负整数系数，常数依赖固定 \(w\)；
原生基只有有限种选择，所以可对所有中心位移方向统一。

\(A_{R,s}\) 的符号为
\[
 a_{R,s}(p)=1+R^{2s}\sum_\alpha
                 |e^{ip\cdot v_\alpha}-1|^{2s}.
\]
故 Fourier 计算给
\[
 \begin{split}
 \|A_{R,s}^{-1/2}(\nabla_w^*)^m\delta_x\|_2^2
 &\le C_{s,m,w}\int_{[-\pi,\pi]^3}
       \frac{|q|^{2m}}{1+c_sR^{2s}|q|^{2s}}\,dq\\
 &\le C_{s,m,w}R^{-3-2m}
       \int_{\mathbb R^3}
       \frac{|u|^{2m}}{1+c_s|u|^{2s}}\,du\\
 &\le C'_{s,m,w}R^{-3-2m}.
 \end{split}
 \tag{RF22}
\]
末积分有限的准确条件是 \(2s>2m+3\)；
(RF19) 对 \(m,\ell\) 两侧同时满足此条件。
第二侧相同，成本为 \(R^{-3-2\ell}\) 的平方范数。

选择 \(R\) 足够大，使 \(\chi_x,\chi_y\) 的等一区域包含差分展开中的全部有限采样点，
就可以把差分 kernel 精确写成
\[
 \langle(\nabla_w^*)^m\delta_x,\,
           K(\nabla_{w'}^*)^\ell\delta_y\rangle.
\]
插入 (RF20) 和两次 (RF22) 即给 \(R^{-3-m-\ell}\)。
小 \(R\) 的有限差分由局部自旋有界性吸收，得到 (RF17) 的全距离形式。
如果 cutoff 仅在中心取一而不覆盖全部差分采样点，上述等式会多出 cutoff 项；
主稿正确地保留了等一邻域条件。

### 7.3 单侧融合响应的高阶版本

对 (RF18) 取 \(s=m+2\)。
(RF15) 的一般固定阶谱版本与 \(s\) 阶 cutoff Leibniz 给
\[
 \|A_{R,s}^{1/2}f\|_2^2
 =\|f\|_2^2+R^{2s}\sum_\alpha
                         \|\nabla_{v_\alpha}^{\,s}f\|_2^2
 \le C_sR^{-2}.
\]
这里不需要 \(2s\) 阶的响应范数；二次型只使用 \(s\) 阶差分。
用单个 (RF22) 的成本与 \(R^{-1}\) 的能量范数配对，得到 \(R^{-5/2-m}\)。
外部两自旋的共同分隔条件、中心化和跨面红外输入均保持不变。

这些是每个固定差分阶数各自的估计。
常数及大距离阈值可依赖阶数和选定格点方向；
本次没有给控制所有阶数的共同解析半径、阶乘常数或 \(m\sim R\) 的统一陈述。
因此此加强不能被直接解释为已完成应力融合的解析展开。

