# 三维临界 Ising 共形极限

研究对象是 [ENTRY](ENTRY.md) 和 [固定题面](input/problem.md) 指定的完整联合命题。**命题仍未证明，也未被严格否定；研究目标保持不变。**

2026-10-12 第十七批取得同一原第四亏损控制的两段显式融合宽度，并定位原加权四阶抵消。原 current 删除将完整体记录的源预测推进到亏损负幂强度窗口；增长强度下的实际后验均值、残差和全部固定阶混合矩也取得连续极限。实际冷却另有 susceptibility 量级的亏损时钟、四荷分量的 connected 局部相遇比较，以及有限 cylinder 的热矩阵元桥接。**\(A_c\) 的符号、真实交叉能量控制和完整联合命题仍未解决。** 完整推导、继承范围和未解前提见 [当前状态](output/status.md)。

* [定量介观融合](work/quantitative-fusion-response.md)：确定性细管把两对局部自旋的协方差转移代价降为 \(e^{CR}\)。令 \(L_N=\log(1/d_N)\)，原块平方在 \(R=cL_N\) 时趋零，在 \(R=Ne^{-\sqrt{L_N}}\) 时按全部固定阶矩趋于 Gaussian Wick square；正振幅分支中的实际加权四阶余项分别趋于非零常数与零。
* [亏损负幂窗口的完整源预测](work/energy-observation-response.md)：原 bulk current flow 与准确 erasure 比较给非线性预测误差 \(CT^2(1+T)^3d_N^{2/3}\)，允许 \(T=o(d_N^{-2/15})\)，包含观测域外的源。原 Fourier coercivity 另支付全部微观线性滤波器的变分极限，使实际后验均值在强度趋于无穷时收敛到连续域内条件预测；没有将其升格为整个随机后验律或能量重建。
* [原冷却的 connected 亏损时钟](work/connected-clock-response.md)：保持原源、能量和 normalizer，正 envelope 满足 \(-\partial_\theta\log\Delta_g\le C\chi_N\)；原紧支撑源保留单独的四次根界，局部 pair 负项也有 susceptibility 预算。
* [四荷分量的实际局部相遇](work/connected-clock-component.md)：条件于携带四个源荷的分量，外部恰是删域上的 sourceless current；准确 normalizer 支付 covariance 中的均值乘积。完整负 clock 项由原亏损乘以该分量的局部占据控制，占据的有效上界和响应正下界仍未取得。
* [原 transfer 的热矩阵元](work/thermal-matrix-response.md)：有限 cylinder 的准确 Markov score 将 odd spin mode 的热导数交给真空比热与 eigenfunction innovation，并支付一个质量间隙因子。Walsh 正奇偶块另给实际单列插值；横截面面积及 excitation 的能量投影代价仍未消去。

第十六批的均匀能量、增长观测与局部偶场：

* [均匀温度的能量谱与比热](work/native-energy-spectrum.md)：保留每个温度的实际源方差和 bubble，得到 \(N^{-4}\operatorname{Var}_\beta(E_N)\le C(N^{-1}+d_N^{1/7})\)。原比热有单临界源尺度的严格振幅改进；原能量 Fourier 密度和 transverse-zero 正谱也得到一致低频控制。
* [原能量重叠与负 clock 响应](work/crossover-negative-response.md)：准确两区域局部偶 covariance 比较，使特定 \(T_\theta\) 与 \(E_B\) 的方差在 \(CN^3\) 误差外可比，并有正全自旋重叠及明确 slow-sector 误差。有限 \(\mathbb Z_4\) flow 另把负项交给原第四亏损，仍无正下限。
* [明确增长的体观测](work/growing-bulk-response.md)：全 chaos 小强度误差与带常数的 OU 反向续接，支付 \(\alpha_N\log(2+\alpha_N)=o(\log\log(1/d_N))\) 的完整记录 Gaussian 比较，对整条实际冷却路径一致。参照保留当前 lattice covariance；该窗口尚不支付能量重建。
* [局部偶衰减与介观融合](work/local-even-fusion.md)：所有固定局部偶观测都有 \(o(|x|^{-2})\) covariance，其 \(N^{-2}\) 场及任意实际后验投影趋零。若 \(A_c>0\)，同一原块平方存在两条合法介观宽度序列，分别趋零与非零 Gaussian Wick square；未把这一非一致性当作振幅矛盾。

第十五批的无条件能量、原热窗口与完整后验：

* [真实冷却路径的原能量](work/crossover-energy-response.md)：每个固定 \(\theta_0<1\) 上，原能量方差一致为 \(o(N^4)\)，无需选择 \(A_c\)；正振幅分支还有明确的完整自旋稳定幂次窗口。原局部偶插入在真实交叉尺度的二次响应、绝对第四响应和带噪后验长度均有有限预算，正第四残差的积分趋零。
* [边界局部转移](work/boundary-local-response.md)：准确双副本／FK 概率及有限盒中的两条异色路径重接，将全部额外边界边的远源二次响应交给实际冷却边；原源和 normalizer 均保留。
* [临界能量与原谱速率](work/native-critical-rate.md)：整个中心化能量星形的反射矩估计给出点态能量关联 \(o(|x|^{-2})\) 及其梯度改进。还取得不选振幅分支的原归一化场与完整 native 记录窗口，以及由临界轴谱积分控制的实际热质量约束。
* [任意固定强度的完整体后验](work/bulk-posterior-response.md)：已有精确 Mehler／Sobolev 续接移除小强度限制；完整记录在共同白参照下有某个 \(L^p\)、\(p>1\)，及双向相对熵收敛。原白参照下的正、逆似然矩单独支付换律，随机源后验在全部有限平均 Wasserstein 距离中收敛。

第十四批的原能量、整张平面与自由接缝：

* [原能量与局部曲率](work/native-energy-curvature.md)：固定标记边的 Gram 分散控制原能量方差；准确负指数预算将其升级为完整自旋律的局部冷却稳定。局部偶插入的正第四残差相对二次响应趋零，负残差和真实交叉尺度仍未控制。
* [热窗口的亏损速率](work/native-spectral-rate.md)：在 \(A_c>0\) 上，\((\beta_c-\beta)N^2\sqrt{\delta_N}\to0\) 保留均匀场和完整 native 记录；实际 \(\chi_\beta\)、质量、谱概率与端点长度获得由 \(\delta_{(\beta_c-\beta)^{-1/2}}\) 控制的速率。
* [整张平面的影响与记忆](work/plane-memory-response.md)：原二点梯度界支付远处尾部，将平面预测子的影响平方和趋零推广到整个平面，并覆盖有界 Lipschitz 体观测。真实平面热浴在明确增长时间窗保留完整磁似然，含双向信息误差。
* [薄边界与原接缝](work/free-interior-response.md)：任意夹在相距 \(o(N)\) 的自由半空间之间的临界支配图保留体磁实验。删去再恢复一维边界接缝，支付整段固定耦合的非负响应，并得到原自由态的有限磁强度接缝预算；二维界面仍未支付。
* [完整体观测的随机后验](work/bulk-observation-response.md)：固定小强度的全体微观 Gaussian 记录在共同白噪声参照下有 \(L^2\) 似然极限，保留 det2 的完整归一化。有限原体源的随机后验在平均 Wasserstein 距离中收敛，随机条件 covariance 也趋于确定的 Gaussian resolvent。

第十三批的自由体修正、弱界面和自适应外环：

* [自由体修正](work/boundary-bulk-response.md)：有符号像比较的余项等于非负的原界面响应积分；正振幅分支的每个自由 Gaussian tangent 都是 Dirichlet 场加独立 \(L^2_{\mathrm{loc}}\) Gaussian 修正。原平面预测子的紧 patch 翻转能量也趋零；内部调和性仍未证明。
* [实际弱界面传播](work/free-boundary-propagation.md)：立方体在 \(g_N\sqrt{N\chi_\partial(CN)}\to0\)、反射半空间在 \(g_N\chi_\partial(CN)\to0\) 时保留原自由体磁实验，包含准确 normalizer 与参数无关的双向重建。窗口允许 \(Ng_N\to\infty\)，尚未达到固定原耦合。
* [自适应外环](work/native-adaptive-loop.md)：隐藏方格给出准确的独立超边表示；增长代数的完整可能探索域仍受原容量和质量上界控制。删去该域后，正确归一化的完整 augmented 探针律也以显式 TV 误差逼近原律；宏观几何下界仍缺失。
* [低频能量障碍](work/low-frequency-energy.md)：原临界态中存在对任意固定带噪体记录不可见的非退化慢偶模，说明已有低频与腔体估计不足以控制特定能量。局部偶插入的非二次响应准确化为一个尚未支付的加权曲率及回归代价。

第十二批的自由表面、热尺度与删域响应：

* [实际自由边界](work/deletion-weighted-response.md)：通过两独立自由半空间的弱原键耦合、准确四阶张量传播和方差微分不等式，证明 \(\chi_\partial(N)=o(N)\)，并使自由域边界势平方预算成为 \(o(N)\)。未识别自由域体协方差为 Dirichlet。
* [删域权重下的源形状](work/conditional-shape-response.md)：完整辅助边界记录的任意 \(p>1\) 阶 Rényi 散度、双向 KL 与 chi-squared 都由实际自由势平方控制；原磁似然在准确删域律下趋于其真实均值，条件协方差也集中。剩余标量仍含未知自由域协方差。
* [整份 susceptibility 的热尺度](work/native-spectral-response.md)：无条件证明 susceptibility 加权谱集中于 \(t=o(\beta_c-\beta)\)，原端点律逃出每个宽度 \(O((\beta_c-\beta)^{-1/2})\) 的坐标条带；所有正阶矩和固定正分位相关长度都有严格振幅改进。
* [集体复合量与慢能量](work/collective-composite-response.md)：正振幅分支的实际交叉参数有定量上界；一个增长时间的 heat-bath 滤波保留原能量的带噪响应，并将其限制在趋零频率内。局部偶插入的正响应仍只识别二次信息。
* [外环查询容量](work/native-loop-capacity.md)：从源标记预设的 \(m\) 个外部顶点，其未标记分量并集达到容量 \(h\) 的概率至多为 \(Cm\log(2m)/h\)。固定小模板不能供应所需的宏观容量；真正的自适应查询仍待控制。

第十一批的热质量、原能量与边界结果：

* [原谱热尺度](work/native-spectral-scaling.md)：实际虚动量的正热比较给出 \(-\tau_\beta'\le(6+\tau_\beta)Z_\beta\)，将移动极点的权重与质量闭合速度联系起来；零振幅分支由此得到 \(m_\beta^2=o(\beta_c-\beta)\)。
* [整格热窗口](work/homogeneous-thermal-window.md)：正振幅分支中，每条键的均匀 \(O(N^{-2})\) 冷却都保留完整经典场及全部矩，实际完整 native 记录也在 TV 中趋近；这强迫 \((\beta_c-\beta)\chi_\beta\to\infty\)，并支付另一分支的同一质量结论。
* [重整化热响应](work/renormalized-thermal-response.md)：真实方差交叉尺度上的原能量，其固定噪声后验仍由二次统计量承载；精确 heat-bath 化简支付一个局部创新项，留下有符号的二／四／六自旋复合量。另有任意带噪记录中心化之后的能量非紧性判据。
* [局部 DLR 质量](work/native-local-mass.md)：原二点函数准确满足 \((I-\alpha A)G=\kappa\delta_0+R\)，其中 \(0<\alpha<1/6\)、\(R\ge cG^3\)。这个正局部系数不是物理质量；临界长程行为仍由融合的四／六阶通道承载。
* [自由边界响应](work/free-boundary-response.md)：精确辅助权重将原态变成真正的自由删域律，保留全部磁源归一化；原边界律与删域边界律在 TV 中指数趋于分离，所缺的是这份删域权重下的磁响应。
* [零外部的非对角控制](work/off-diagonal-boundary.md)：立方体 Schur 修正的领先项是自旋常数；支付剩余有符号边界作用及其 normalizer 后，得到零辅助外部到自由域律的定量比较，仍未支付典型边界到零记录的转移。
* [原生外环接入](work/native-spreading-response.md)：局部 plaquette 可按与外环大小无关的代价接入整个已有外分量；准确 Bernoulli fibre 保留固定比例的可接入容量。可接入并集具有宏观容量的原概率下界仍未证明。

第十批的近临界谱、形状与边界结果：

* [近临界谱约束](work/native-momentum-response.md#nearcritical-plane-to-bulk-bound)：新增 \(4\limsup_{\beta\uparrow\beta_c}P_\beta^2/\chi_\beta\le4\pi A_c\)，其中 \(P_\beta\) 是实际平面 susceptibility。零振幅分支必须满足 \(P_\beta=o(\sqrt{\chi_\beta})\)，但尚无反向估计判定分支。
* [集体形状响应](work/collective-shape-response.md)：正振幅分支的补偿满足 \(N^2\theta_N(t)\sqrt{D_0}\gtrsim1\)，其逆协方差第四矩阵余项必须发散；固定 \(N^{-2}\) 冷却不改变经典场极限。任意增长的正源分割和固定方差控制回路仍有 \(O(D_0)\) 的带噪形状长度。
* [宏观辅助边界](work/auxiliary-boundary-scaling.md)：在正振幅分支上，任意宽度 \(o(N)\) 的自旋／辅助场条带可由有限平滑平面观测按明确极限次序压缩，双向 chi-squared 与相对熵误差趋零。实际条件边界与自由边界删键模型仍未等同。
* [Coulomb 原生几何](work/native-coulomb-geometry.md)：任意路径管的实际容量有定量上界；合法原生路径即使具有 \(N^2\) 顶点及内在长度，容量仍可只有 \(N/\log N\)。例子的指数小概率保留，未被当作典型原流。

第九批的经典端点与原律响应：

* [原动量响应](work/native-momentum-response.md)：逆协方差流支付临界 Fourier 轴值，再与正谱、精确轴向夹逼和继承的 tangent 径向性组合，得到 \(|x|G(x)\to A_c\ge0\) 的全方向一致极限及完整经典协方差极限。
* [经典场极限](work/classical-field-limit.md)：采用已有 Coulomb 刚性和修正后的 Lee–Yang 界，将唯一经典协方差提升为全部实网格的场律及任意阶矩收敛。若 \(A_c>0\)，原题每个允许指数的场都不紧；若 \(A_c=0\)，更强归一化仍未确定。
* [原生流几何](work/native-current-geometry.md)：原标记律下，落在每对端点预设至多 \(M\) 条单调路径的半径 \(r\) 管内的概率，至多为 \(C\|w\|_2^2(r+1)^4[1+\log M]^2/V_w\)。尚缺控制全部随机低容量形状的估计。
* [多源热响应](work/multisource-thermal-response.md)：两个反射源的原始带噪记录有固定时间 Fisher 长度下界，但将协方差输运为常数后，其长度仍至多为 \(CD_0\)。前一个下界反映协方差变化，不能单独证明非高斯性。
* [辅助分隔网](work/auxiliary-collective-locality.md)：同一有限稀疏分隔网上的辅助场与自旋记录，通过两个固定核渐近等价，并在 \(T_N^2=o(\chi_N)\) 的增长窗口恢复完整原磁实验。额外 Gaussian 边界信息和墙上的源均已支付；尚未压缩为连续场边界观测。

第八批的有限观测、辅助条件均值与整族 current 结果：

* [原协方差比较](work/native-scale-comparison.md)：局部正 pair 加热满足 \(C_B^{-1}+B\succeq C_0^{-1}\)，并给出加热、冷却的准确 resolvent 和全部有符号线性观测的界；尚不比较不同物理尺度。
* [辅助集体响应](work/auxiliary-collective-response.md)：精确辅助场源公式的所有局部修正均受 \(\sum w_x^2(Gw)_x^2\) 控制，因而条件均值 \(E[M_N\mid\phi]\) 保留原第四亏损的比例趋于一，无需 Gaussian 极限前提。
* [原 current 转移](work/native-current-transfer.md)：有限磁强度匹配给出副本扰动的准确反向熵下界；有界重叠的整族介观探针只有 \(C\delta_N(N/r)^5\) 的删域转移误差，允许观察原分量后选点。仍缺迫使探针相遇的几何下界。

第七批的实际热响应和辅助场结果：

* [集体热响应](work/collective-thermal-response.md)：继承全阶 Wick 亏损单调性后，证明每个固定阶矩的路径总变差为 \(O_T(D_{N,0})\)，以及固定噪声 \(\varepsilon>1\) 时整条观测路径的 Fisher 长度为 \(O_{\varepsilon,T}(D_{N,0})\)。另有原模型的集体热阻尼和 susceptibility 量级的响应上界，仍不产生原非高斯下界。
* [原辅助场四次项](work/native-instability.md)：保持原自旋律不变时，平均局部四次系数可以与零点 Taylor 系数反号；明确计算一个可见平移的实际熵代价，并列出原磁源归一化中必需的连通抵消项。

第六批的条件亏损、Gram 几何和带噪响应结果：

* [条件回路响应](work/cyclic-response.md)：对齐与反对齐端点条件律满足 \(K_+\ge|K_-|\)；它们的正亏损差承载原第四亏损的 \(1-o(1)\)。显式 plaquette 恢复顺序保证每个回路都有短替代路径，但所需宏观差商下界仍未取得。
* [Gram 热响应](work/gram-response.md)：第四累积量的 Hilbert 几何给出 \(\mathcal T_N\ge cN\chi_N^2\delta_N^{-2/3}\) 的小亏损热响应界；只假设单源亏损趋零，就能选择具有实际响应的介观配对，并得到原双副本 Fisher 上界 \(CN^3/r\)。有限扰动转移仍缺失。
* [带噪源响应](work/source-visible-response.md)：实际补偿路径的带噪标量记录丢失至少体积量级的热能 Fisher 信息；其必需的可见二次冷却响应与磁响应抵消。另给全局 Lee–Yang 似然与双向熵比较，明确继承 Hermite 展开的来源。
* [旋转抵消](work/angular-cancellation.md)：在非高斯相似协变候选上，已有正 current 包络即使优化参数，平方代价仍至少为 \(cL^2\)。排除这个绝对值估计策略，没有下界实际带符号旋转 score。

第五批的原态回路、中间补偿和共形信息结果：

* [回路集体响应](work/collective-response.md)：任意原键恢复顺序都有正比例方差来自闭合回路；生成树优先的明确顺序将几乎全部临界方差与集体四阶响应放在回路步骤上，所需响应比率下界仍缺失。
* [中间补偿](work/intermediate-compensation.md)：推广冷却基底的分块增强，在 \(\chi_N^2/N^3\to\infty\) 前提下证明时间 \(cW_N^2/V_N\) 的补偿亏损下极限至少为 \(12/25\)，同时局部自旋律返回原临界态。原亏损转移仍弱于已有下界；另有源区域自旋律的广延信息代价。
* [旋转后验](work/angular-posterior.md)：非共形必强迫 \(I_L\ge cL^2\)，所以次二次子列足够；标量与输运后验项各自也有 \(\Omega(L^2)\) 平方范数，不能分开估计来支付这个判据。

第四批的转移与响应结果：

* [补偿端点](work/compensated-endpoint.md)：亏损转移从指数代价改为四次多项式代价；完整冷却端点有精确的 Gaussian、四次势、双点极限分类，但从端点倒推仍不超过已有对角下界。
* [集体边界响应](work/collective-boundary.md)：对任何确定的原键恢复顺序，集体四阶导数贡献原第四亏损的 \(1-o(1)\)；单纯方差增量的平方和有统一上限。
* [介观融合](work/mesoscopic-fusion.md)：在假设的 Gaussian 分支上，从固定光滑源收敛实际取得介观双副本响应，同时证明其 Fisher 代价发散。固定正倾斜甚至使完整场律失去紧性；没有将它移回原律。
* [局部旋转响应](work/angular-response.md)：将已有的 projected Ward-score 桥接用于球面全局信息判据，并写出截断误差；局部公式与后验桥接的继承来源已补正，所需全球谐后验一致界仍未取得。

第三批的补偿、尺度与共形接口：

* [局部磁响应](work/local-magnetic-response.md)：实际临界态内的局部冷却可精确补偿二次磁倾斜的方差，并给出第四亏损的乘法转移界。补偿路径上固定时间的正亏损仍未证明。
* [带符号尺度响应](work/signed-scale-response.md)：中心曲率的带符号收敛加平方可和足以给出固定纯幂幅度；精确恒等式分离出不能丢掉的正二次漂移。
* [共形刚性](work/conformal-rigidity.md)：在完整相似协变场律等显式前提下，匹配 Riesz 协方差的固定 Gaussian 观测噪声将原球面源的共形问题化为旋转 Fisher 信息的一致有界性。该信息随球谐截断增长时或者恒零，或者发散；实际一致上界仍缺失。
* [非线性边界](work/nonlinear-boundary.md)：严格 DSS 比较中的两个端点磁化修正，在所有实际有符号边界下统一消失，甚至覆盖 \(c/\sqrt{\delta_N}\) 强度窗口。集体条件关联的亏损仍未控制。
* [Clock 微观匹配](work/clock-anisotropy.md)：中心 Ashkin–Teller 方向给出实际双副本第四谐波的正响应恒等式，但所需近邻能量匹配尚未证明。局部硬 clock 钉扎和接触项不能提供宏观各向异性下界。

第二批的原态磁实验与响应结果：

* [分隔网的信息](work/separator-information.md)：占源盒体积比例趋零的观测网，可恢复 \(T_N^2=o(\chi_N)\) 范围内的全部磁实验；同一个原态非线性条件均值也足够。没有推出光滑连续场的 Markov 性。
* [实际边界响应](work/boundary-response.md)：保留物理外部的指数响应，排除平均条件均值替代 plus 上界的捷径，并给出正分配与大缓冲区的准确代价。
* [轴向曲率预算](work/axial-response.md)：从原二点函数得到精确可望远镜求和的曲率预算和无指数前提的限制，仍未证明幅度所需的可和误差。
* [完整球面响应](work/spherical-response.md)：根 current 的源点数给出全阶 Ward 余项；普适正包络趋零会强迫 Gaussian，而非支付相互作用场的带符号抵消。
* [空间形变代价](work/spatial-tilt.md)：原临界态上的远处大量弱键形变，可以使整个自旋律渐近分离而保持完整场的弱度量和固定矩。空间远离是必要范围，不能据此移除源区域内的形变。

首批的原模型下界和判据继续保留：

* [原态分块下界](work/current-route.md)：精确证书 \(\delta\ge 2(1-B)^3/(9A^2)\)，以及无条件的 \(\delta_NW_N^2/V_N\to\infty\)；这仍不保证 \(\liminf\delta_N>0\)。
* [边界与尺度记录](work/boundary-record.md)：若原 wired-boundary 比率有界，则在明确的正密度尺度族上有非高斯 tangent，不预设临界指数。
* [二点归一化](work/scaling-route.md)：两个 Gaussian 方差比值决定完整归一化协方差；原轴向二点函数的可和曲率缺陷足以给出固定纯幂幅度。两个判据的实际前提仍未证明。
* [奇偶聚类](work/conformal-route.md)：有限图 current 不等式给出偶、奇观测不同的衰减速率；极限速率以 Riesz 协方差为前提。
* [球面 Ward 判据](work/spherical-ward.md)：保留原格点源的 \(S^3\) 紧化和一致截断误差，将缺失的共形对称写成可数个光滑源响应的消失条件。
* [磁形变代价](work/magnetic-route.md)：精确量化临界二次倾斜的原律重叠，并证明有限秩形变的 Gaussian/渐近奇异阈值。倾斜律的非高斯性没有被移用于原律。

本单元以探索和完整推导为主，没有新增独立复核流程；“已证明”指正文给出的论证范围，不代表形式化认证。其它研究单元只读。
