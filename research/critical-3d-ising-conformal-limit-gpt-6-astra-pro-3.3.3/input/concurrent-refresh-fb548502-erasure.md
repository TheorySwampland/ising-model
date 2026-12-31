# Unit 2 erasure increment at fb548502: cubic control and conditional linear comparison

2026-10-07，Ising 3.3.3，非作者固定来源审查。原 18cf 范围备忘和 76bb weighted-clock 备忘保持冻结，本文件只记录另一次明确授权的远端增量，不修改任何 unit、作者稿或论坛。

固定目标 fb548502b739bc53fa9967fe4aa1668828dc0a8b。完整读取新正文 (39)–(49)、对应追加独审、direction/status 完整差异，并重新推导两条新证明，未发现必须修复项。新稿没有加入 18cf 审查 memo 的 R18.20 全尺度 whole-plane 线性恢复推论；原 (32)–(38) 仍逐字保持 selected-scale 表述。不能将这里全新的条件有限 patch 比较，混同于完整平面线性分量恢复或归属重叠。

## 1. 固定字节与精确读取范围

以下路径都在 research/critical-3d-ising-conformal-limit-2/；URL 基址为 https://github.com/TheorySwampland/ising-model/blob/fb548502b739bc53fa9967fe4aa1668828dc0a8b/。

| 文件 | Git blob | 阅读范围 |
|---|---|---|
| msg/plane-erasure-prediction.md | 7be15de54b2f23dcb7abba1355774b40fd95168c | 新增558–744行，完整(39)–(49) |
| msg/plane-erasure-prediction-review.md | 71f6abe544da8cfe670b2c126ca402d4c1f15c65 | 新增72–104行，全部追加独审 |
| msg/research-direction.md | 9061165b2e00a884451f27cdb725933bd2e30367 | 相对18cf的全部增量、范围与引用核对，不重读旧全历史 |
| output/status.md | e1b24161794976b857dc94eba9ab78d1aff7f92e | 相对18cf的全部增量 |
| msg/matched-reference.md | a21182f9f1c5ebcbf1198f91c1b2e6ea97654895 | §§cubic cancellation、covariance-Wick、source-specific remainder及fourth/sixth plane段，特别(10)、(14)；未新采纳其完整entropy或高阶栈 |

正文 56,569 bytes /744 lines，SHA256 c20600fa1902d3531be179a3219f6983fc89cfcd4ed462a55f76d212a3f1176b。前39,763bytes与18cf旧正文精确相同，新增只在末尾；review亦保持前20,733bytes不变。完整源字节、diff和source-metadata.json保存在本目录。原WN固定三次证书、SQselectedbounds、positive-source angle、fourth-root norm、flow(53)–(55)与原DSS适用范围使用本会话已审证明，不重新认证所有历史primary依赖。

direction/status含另一个unit自己的暂停/交接说明；这是被审来源的会话状态记录，不作为给本unit的新指令。新defect其余路径不在本次采纳范围。

## 2. 初始三次张量的强平方和界

固定positive bulk smooth/block source U_R，原态方差V，X=U_R/sqrtV，delta=D(U_R^4)/(2V²)；P为归一化flatplane source。选定SQ尺度上
\[
 V\asymp R^6h,\quad V_p\asymp R^4h,\quad
 a\asymp(R²h)^{-1},\quad
 \sup_i\{E X\sigma_i,E P\sigma_i\}\le C\sqrt h,
\]
\[
 \delta\ge ch\ge cR^{-3/2},\qquad
 D(P,P,P,P)\le C\delta^{1/7}.
\tag{RE1}
\]
这里D=-kappa4≥0在positive source cone上。所有orderedtriples，包括repeatedsites保留。定义B3(Z)=a³ sum_ijk D(Z,sigma_i,sigma_j,sigma_k)²。

四点minimum-pair currentbound对positiveZ求和给
\[
 T^Z_{ijk}\le2\min\{E Z\sigma_i\,G_{jk},
 E Z\sigma_j\,G_{ik},E Z\sigma_k\,G_{ij}\}
 \le Ch^{3/2}[R/(1+d_{ijk})]^{3/2}.
\tag{RE2}
\]
重复i=j时D(Z,sigma_i,sigma_i,sigma_k)=2E Zsigma_i Gik；另一pairbound由GKS给E Zsigma_k≥E Zsigma_i Gik，因此同min式成立。所有重复标签和onsitecutoff不需删掉。

fixedi的ordered(j,k)直径shell有O((1+r)³)个，来自四维plane-pair displacement体积O(r⁴)的单位壳。平方(RE2)，乘O(R²)个i、a³~R^-6 h^-3，直径≤epsilonR的贡献为C(epsilon+R^-1)。远处只对一个factor用(RE2)，另一个positivefactor全部求和。sum T=V_p^{3/2}D(Z,P,P,P)，恰给
\[
 B3(Z)\le C[\epsilon+R^{-1}
       +\epsilon^{-3/2}D(Z,P,P,P)].
\tag{RE3}
\]
这是在原infinitecriticalstate上完成的空间计算，不把randomposterior当translationinvariant。

positivefourth-rootnorm不等式给D(X,P,P,P)≤D(X^4)^{1/4}D(P^4)^{3/4}≤Cdelta^{5/14}。其来源是DSS zero-field maximum使第四形式在positivecone上convex；degree4homogeneity使fourthroottriangle，微分得mixedbound，不是仅用entrywisepositivity。优化(RE3)分别epsilon=delta^{1/7}和delta^{2/35}，latticecutoff由(RE1)吸收，故
\[
 B3(X)\le C\delta^{1/7},\qquad
 B3(P)\le C\delta^{2/35}.
\tag{RE4}
\]
这确为没有(P)/(R)假设的selected-scale定量strongtensor输入。它不是positivefourthamplitude lower。

## 3. 整个 Gaussian microscopic cubic 空间，而非固定 tests

xi_i=sqrt(a)sigma_i，K=E xi xi^T，f0=E Xxi，Y=eta+sqrt(alpha)xi，eta为独立standardGaussian vector。u_alpha=(I+alpha K)^-1 f0，ell_alpha=sqrt(alpha)u_alpha·Y。设G3为所有degree≤3 polynomial对X的最优score减完整linear score。

spinflip排除evenpart；任意symmetricorderedcubiccoeff A，减去其full linear projection并不改变pure eta thirdchaos A:eta^3:，variance=6||A||HS²。其它noisechaos即使coefficients依赖spins，按noise正交也不能抵消这项。linearresidual R=X-ell_alpha满足E[R Y_i]=0，因此actualcovariance Wick三次的pairterms全消掉，而Gaussian四累积量为零：
\[
 E[R\,Q_A(Y)]
 =-\alpha^{3/2}
 \langle A,D(X-\alpha u_\alpha\cdot\xi,\xi^{\otimes3})\rangle.
\]
这个marked correction不可遗漏。优化2covariance-minusvariance准确给
\[
 G3(R,\alpha)
 \le\frac{\alpha³}{6}
 \|D(X-\alpha u_\alpha\cdot\xi,\xi^{\otimes3})\|_{\rm HS}².
\tag{RE5}
\]
不需要raw growing spin-cubicGram统一inverse。与ownCG的Gaussianhighestchaos机制相容，但此处是有限Gaussian-site record的整个任意microscopic coefficient space。

flowridgeexpansion取s=1/alpha并除alpha，给||u_alpha||infty≤C(1+alpha)²/R。由sqrt(a)/R~1/sqrt(Vp)，signedcoeffabsolutevalue被C(1+alpha)²P正source支配。用(RE4)及平方和得到
\[
 0\le G3(R,\alpha)
 \le C\alpha³[
       \delta^{1/7}+\alpha²(1+\alpha)^4\delta^{2/35}].
\tag{RE6}
\]
largealpha的约束分别alpha³delta^{1/7}和alpha9delta^{2/35}；所以alpha=o(delta^-2/315)够，alpha=delta^-1/315给O(delta^{1/35})。指数逐项相合。

不是freshmask上all cubic coefficients的结论：固定testlistGaussian/erasurecomparison不允许直接交换supremum over growingcoeffclass。也不是全posterior、所有degree或baseline后conditionalcubic张量control。外盒极限固定有限sources/patch，随后selectedR、alpha；实际体积收敛不预设fullnonlinearposterior收敛。

## 4. 任意 finite signed fields/pins 后的标准化协方差

这是新的强finiteinterface，与上一节的initialfourthtensor不同。baseline likelihood逐sitefactor，可包括finiteerasure和independentGaussian-siteobservations；hardpins删去，其余保留actualsignedfield h_i，couplings仍原nearestneighbor beta_c。一般non-diagonalGaussianlinearmeasurement会改变pairinteractions，不在范围。

activeobservations I，m_i=E sigma_i，C=Covsigma，v_i=Cii>0，D_v=diagv，S=D_v^-1/2 C D_v^-1/2。有效cavityfieldb_i满足|b_i|≤6beta_c；fullyconditionedneighborss_i也≤6beta_c。因此
\[
 \operatorname{Var}(\sigma_i\mid\text{all other spins})
 =\operatorname{sech}²(h_i+s_i)
 \ge e^{-24\beta_c}\operatorname{sech}²(h_i+b_i)
 =e^{-24\beta_c}v_i.
\]
checkerboard各class条件独立，分别totalvariance给两半coeff平方和，再相加/2，故
\[
 S\succeq\eta_{\rm rel}I,\qquad
 \eta_{\rm rel}=\tfrac12 e^{-24\beta_c}.
\tag{RE7}
\]
raw v_i不可能field-uniformpositive，这里并未要求。

binaryslope Cij/v_i=(E[sigma_j|sigma_i=+]-E[sigma_j|sigma_i=-])/2不依赖h_i。仅将h_i重调为-b_i使v_i=1，slope不变；retunedlaw的DSS任意signedfieldcovariance≤samegraphzero-field，再GKSdomaincomparison≤originalG_Hij。互换i,j给Cij≤G_Hij min(v_i,v_j)，因此
\[
 0\le S_{ij}\le G_H(i,j),\qquad
 \max_j\sum_{i\ne j}S_{ij}²
 \le \max_j\sum_{i\ne j}G_H(i,j)²\le C\log(2+R).
\tag{RE8}
\]
这是entrywisebound和separatecoercivity，不是Loewner S≤G_H。DSS直接用于retunedcovariance，并非把旧Cov≤G不等式粗暴除以smallv。

## 5. 完整 mask-dependent 线性比较与极限

fresh uniformq-mask与baseline及conditionalspins独立。任意固定reallineartargetU，c_i=Cov(U,sigma_i|Y0)，M_q=(1-q)D_v+qC，u=M_q^-1c。benchmarkT_B=sum_{i∈B}u_i(sigma_i-m_i)，其crossscore和secondmoment均
\[
 q_{\rm lin}=q\,c^TM_q^{-1}c
 =q(1-q)\sum_i v_i u_i²+q²u^TCu.
\]
per-maskoptimalL_B=c_B^TC_B^-1(sigma_B-m_B)，其coeff可依赖entirefreshmask但不能依赖额外revealedspinvalues。mask-onlyintercept由conditionalcentering无益。

diagMii=v_i精确消除diagonalresidual。conditional于i∈B，
r_i=sum_{j≠i}(q-B_j)Cij u_j。独立remainingbits给
\[
 E_B\sum_{i\in B}r_i²/v_i
 =q²(1-q)\sum_jv_j u_j²\sum_{i\ne j}Sij².
\tag{RE9}
\]
per-maskcompletingsquare再(RE7) inverse得到
\[
 0\le Q_{\rm mask}-q_{\rm lin}
 =E_B r_B^TC_B^{-1}r_B
 \le\eta_{\rm rel}^{-1}qS_2q_{\rm lin}
 \le Cq\log(2+R)q_{\rm lin}.
\tag{RE10}
\]
没有除zeroqscore；c=0、emptyI、q=0/1均正确（q1实际gap=0）。

常数独立baselinefieldmagnitudes、pins、outerbox。fixedbaselinefinitefields/pins、finitesource、finitepatch后outer→infty时rawinverse只需pointwiseconverge，standardizedinverseuniform。finiteGaussianbaselineaveraging可由有限latent-spinmixture of固定Gaussianchannelmeasure作为共同dominatingmeasure，conditionalenergies≤||U||infty²，DCT合法。不是infiniteplaneGaussianconditioning或infinitebaselinehistory。

q=1-e^-aRt给relativeerror≤Ca_RtlogR。selected a_R≤CR^-1/2给稿中T=o(sqrtR/logR)充分window；核心(RE7)–(RE10)本身不需要selectedscales、delta或power。若另采用root/native已经审的原f245实际chi_R/R^{4/3}→infty，则a_R=o(R^-1/3)，可直接得到所有尺度T=O(R^{1/3}/logR)下relativeerror→0。此最后应用是本轮提示的组合，不作为本memo新鲜认证旧susceptibility证明或对其他unit AL优先权的断言；应在最终采纳时一并固定旧证明及AL来源。

## 6. 新旧接口及原始缺口

18cf原稿(32)–(38)和新稿相应前缀完全一致，仍只写selectedsourcebudget。**本次更新没有同期写出** R18.20 的positive-subbox/finite-translate-cover全尺度C_f/lambda恢复推论。本文判断只限于这五个已读fixed文件；不声称穷尽全repository其他路线。

(RE10)可复用于实际finitebaseline后线性问题，减少“rawconditionalvariance很小”造成的人工障碍。它不下界benchmark相对于remainingnonlinearvariance，不控制accumulatedoptimizerchange，也不控制conditionalhighercumulants。不能用它注销18cf Schur leakage的signed source及ridge drift缺口。

(RE6)是delta→0分支中初始Gaussianwholecubicsector的强upper，是比固定smoothpositiveprobe更大的polynomial类；它仍完全兼容Gaussianbranch，未供原WN/CP所需A>0。所有degree、后续conditionaltensors、fullmaskcubicoptimization及nonlinearwholeplanedeficitN_R继续开放。

本次定向审查没有发现新的F fixed-power/fullsequence归一化、actualA>0或SCT主定理。新增实际finiteestimate值得采纳，但来源law、normalization、degree与orderedlimit必须保留。


## Publication adoption and reading record

The root read all 159 lines of the frozen source memo. Its exact prepublication identity is SHA256 213a2dc696ac5682b9bfe4669b978dad3cb88750b71e027544188dc6231abab7, Git blob 15c7de529b56f3b7eeced4117a14037ee27c4b0f. All preceding mathematical text is preserved; only the explicitly listed problem-link relocation, if applicable, and this adoption note differ. Scratch paths in the historical text identify the investigated byte objects, not permission to edit another unit. Fixed repository commits and blobs remain the source references.

erasure (39)–(49)和全部追加独审；初始Gaussian完整三次上界与任意finite signed baseline标准化完整线性比较分开。

Fixed source boundary: https://github.com/TheorySwampland/ising-model/tree/fb548502b739bc53fa9967fe4aa1668828dc0a8b . Later peer changes are not silently folded into this frozen reading.
