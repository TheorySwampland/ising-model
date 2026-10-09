# GN-v1 完整非作者审查

2026-10-09 UTC，Ising 3.3.3。审查者 transport_review。结论 **PASS；数学、模型身份、限序、来源及范围的必须修订项为 0**。本票覆盖冻结主稿 GN1–19、全部未编号正文与十项 review-request，不是只审摘要或元数据。原目标仍 OPEN。

审查对象为 general-mark-natural-kernel-followup/general-mark-overlap-and-gaussian-record-approximation.md：17335 B / 170 LF / 0 CR，SHA256 `6c047eac36a18cfd46f8fc20f2ab8b20be943a94ce21ac9459904b2b34babca5`，Git blob `dc3a98708ea7f1369a3f2319fa6f1cc19c704a67`。作者 freeze SHA256 `9df6f8897f825966196ca61968af75460710d4c6530333cac7370af18ff5dc93`，blob `e5c241f4658208547f4f3915d65edeeee019ef28`，绑定 35 件，加 freeze 共 36 件。原包不改，在本审包 archive/author 逐字保存。

## 1. 独立性、实际阅读与来源边界

Foundation 是本稿唯一新证明作者；root 给问题、旧源定位及安排审查，没有新公式或证明步骤。本人在收到候选前先冻独立旧源准备 30 件，freeze SHA `d9d7c14bac9dcb7e73c32d0a718ff259cc2198e68de4ec552c56b5aa1b95dba1`。此前未打开候选、request、作者账，也未向作者提供新证明。本人 AR/GM/BI/MI/LM/HR 等旧作者、CO 等旧审者身份保留；本次不为任何祖先新增票。NA/FKM/NFK/MPK 的源线程角色不凭同名与本链角色等同。

准备阶段新完整读 NA 主201/审107、FKM 主171/审75、NFK 主246/审108、MPK 主154/审146，共1208 LF；另重读 PCC 主1–118、审1–77，共195 LF。PCC 其余326 LF及 SSW 主293/审119的既有完整阅读精确保留。NFK native 与 canonical 四行前缀的精确映射只作身份，不再计一份阅读。候选交接后完整读主稿170 LF、request14 LF、作者账11 LF、作者自检15 LF及 freeze/source元数据；祖先另完整重读 WS210/104，选读 GW1–125及审1–100、H1–165及审1–125/288–307、SSW145–245及审55–93，共989个不同来源行，另一次 SSW175–178重叠显示不重复计。此后阶段的989 LF含140 LF此前已完整读过的 SSW复读，不冒称全是首次接触。

综合两个阶段的本轮实际来源显示为2392个不同来源行；PCC与SSW尚余598 LF按此前完整阅读保留。GW/H未显示部分不因已下载就升为本轮全文；只采用上述必要范围。SSW的全实 V 下界按其完整主审采用，不新认领 SG或其primary的全文审计。没有新primary检索或外部论文读取。候选等待期间另读 peer335 b36属于独立尚未冻结intake，不是GN前提，也未向作者发送其新公式。

## 2. GN1–4：原法则与可见输入事件

全部标记保持有序物理身份，仅在source boundary中取对称差。固定 U=(a,b,x,y)，s=G(a,b)、u=G(x,y)、z=g(A△X)，有限正路径给前二者正，GKS给z≥su>0。内部重复时相关等于一；不需要随标记位置一致的正下界。完整Gaussian源、V、c=EX⁴/V²均未变；c∈[1,3]来自二阶Cauchy与四点配对界。

P^U和Q^U分别是第一色源A及A△X、第二色真空的原proper实验，同一名义A策略。同一T在普通完成保留该答案，在即将分离x,y的删除前停止而不读该分离答案；保留已查询magnitudes也不改变共同核。PCC/NFK已付的是 terminal UI与有限寿命，而不只是局部鞅，因此ell=(s/z)r_T确有EPell=1。A为空时算法初始普通完成，输出为同一常量；不能反过来把未观察的实际有源流当成真空。

NA/NFK给定的完整(q,Omega)输入中，第一replica的组件符号条件独立且公平；有限偶源乘积的条件均值是每个组件偶数相交的指标。故B(F_S)=g(S)，正输入B_S确为该事件条件化。这里没有新的任意源整数流反向disintegration。逐组件模二关系给F_A∩F_(A△X)=F_A∩F_X；两对标记各自同组件等价于F_A和F_X，各种重合仍成立。因此h≤s,z,u，且h是共同未归一B质量，不是归一输入的重叠概率或两个连接概率乘积。

## 3. GN5–10：精确可达区域与尖锐费用

对任何共同kernel，限制BK在E∩F得到质量h的正测度，被sP_*和zQ_*同时支配，故其wedge质量至少h。反向只需从wedge取质量h：h>0时按h/I缩放，I=0只能伴随h=0而直接取零。交集、E独有、F独有三块分别使用稿中三个概率；对应输入块为零质量时任意指定，无除零。外部块两假设均不访问。此构造在atomic输入同样成立，依赖完整可见E/F而不依赖连续随机变量或物理局部性。

终末似然代入zQ=s r_T P，得到I_U=s EP min(1,r_T)，d_U=(h-I_U)_+。有限停止记录的似然是终末ell的条件期望；凹函数min(1,r)和鞅收敛使期望递减且L1收敛到完整record的I_U，故d_n递增到d_U。此处控制完整sigma域来自proper合同，不是对完整组件事件擅用局部弱收敛。

对概率差使用full variation norm=2TV，I=(s+z-||sP-zQ||)/2及三角不等式恰给s e_P+z e_Q≥d，无漏乘二。为检查尖锐性，写M=mu+nu、N=mu+omega，nu、omega互奇异、质量L=s-I、J=z-I。d>0时L,J均正，d≤min(L,J)。GN8两新测度的所有残余系数非负，保持质量；其差为(1-d/L)nu-(1-d/J)omega，variation减少2d，wedge正好增加d至h。P移动质量theta d，Q移动质量(1-theta)d；除以各自s,z即GN9。d=0直接用可达性，不写0/0。

误差预算为上界时，存在theta使theta d/s≤epsilon_P且(1-theta)d/z≤epsilon_Q，恰等价于s epsilon_P+z epsilon_Q≥d。加权线性费用取两端点的较小值；minimax解theta=s/(s+z)且值d/(s+z)。包含a_0或b_0为零、h=0、s=h、z=h、E=F等边界。若E=F，则s=z=h，可达性强制两个输出相等，与公式一致。重复pair的z=1,h=s恰退回FKM；A空或X空使原records相同且d=0。

共同预处理仍保持共同子测度，所以必要界不变；充分构造需要E/F在新输入上可见。稿件没有把spin-only、在线或selected-spin输入也写成等价类，这一点是定理实际范围的必要组成。

## 4. GN11–15：完整原Gaussian聚合与具体sampler

原prior为p(U)=W_4 s u/V²，proper-Q的prior为q(U)=W_4 z/(cV²)。前者由两独立原pair的概率归一，后者由四阶矩归一；不能把z/s的fixed-U变换和总体c混在一起。核保留U，标记块互斥，故joint TV就是各条件TV的对应加权和。对每块独立选择GN9端点，p/s=W_4 u/V²、q/z=W_4/(cV²)，证明GN12的sum min(u,1/c)d/V²。标记可数，逐块显式选择拼成一个measurable kernel，无不可测选择或tuple-uniform替换。任意确定标记sector同理。

简单Q-exact构造在F上输出Q^U、在E\F输出P^U。beta完全支撑F，故Q误差为零；alpha访问F的比例h/s，故其输出是(1-h/s)P+(h/s)Q，TV恰为(h/s)TV(P,Q)。乘原p并求和给W_4 u h/V²，再用h≤z与TV≤1。它可以从目标概率本身抽完整record；这在所声明的任意概率kernel类中合法，但不提供current reconstruction、算法可计算性或有限时访问。

全标签Lebowitz界为g(abxy)≤G_ab G_xy+G_ax G_by+G_ay G_bx，即使标签相同仍成立。对a,b加非负w权得EX_R² sigma_x sigma_y≤V G_xy+2F_xF_y。再乘w_xw_y G_xy并求和，第一项是V B_R^(w)，第二项≤2lambda² V，因为0≤F≤lambda且sum w_xw_y G=V。所以GN15的系数2及单Gaussian权的bubble正确，不是w²加权bubble，也没有丢掉原V²再归一。由概率TV≤1可以与1取minimum。

## 5. GN16–19：真实全实尺度量化

直接平方完成给w_R(x)w_R(x+v)=exp(-|v|²/(4R²)) exp(-|x+v/2|²/R²)。一维任意中心lattice Gaussian和≤C R（R≥1），三维积≤C R³，故bubble宽度是sqrt(2)R。WS4/5以原同质协方差正谱证明F≤lambda、c R³lambda≤V≤C R³lambda；GW4的lambda_(bR)≤b³lambda_R只需原Gaussian正谱，因此b=sqrt2时正好2^(3/2)，无需更强critical sliding或SQ。

H4加H6给G(v)≤C/(1+|v|_infty)。在|v|_infty≤L内，用shell cardinality O((n+1)²)和G²≤C/(n+1)²得O(L+1)，含原点；外部G²≤C G/(L+1)。权w_r≤1保留，故b_r≤C(L+1+lambda_r/(L+1))。lambda_r≥1，选L=max(1,sqrt(lambda_r))即可b_r≤C sqrt(lambda_r)，包括有界lambda。另Gaussian加权shell O(n)之和给lambda_R≤C R²。于是B^(w)/V≤C lambda_R^(-1/2)，2lambda²/V≤C lambda_R/R³，证明GN18。

SSW§5实际以a,u∈Lambda_floorR、b=a+u限制原variance和，得到V_R≥e^(-15/2)(2floorR+1)³ chi_floorR；其主稿与完整review采用旧SG的所有整数chi_N≥cN^(4/3)。floorR≥R/2对R≥1成立，故该已发表接口确为全实V_R≥cR^(13/3)，不要求H、collapse或挑选SQ。结合WS上界V≤C R³lambda给lambda≥cR^(4/3)。GN18两项分别≤C R^(-2/3)、C R^(-1)，后者对R≥1可并入前者。GN19全标记及D^c均由非负sector限制继承，未把条件常数藏在tuple依赖内。

这一次没有重新打开SG/primary来重审它们，也不把SSW审者对SG的亲读转为本人行为。GN的新推导在明确采纳的旧V接口上成立；GW/H其他结论没有被借作新前提。H审者参与其旧推导的事实由原文前置披露，不能仅因标题Independent就新增为非作者票；本票也不重审H原log-bubble定理。

## 6. 限序、模拟解释及结论边界

每个固定R先使用已构造的无限临界输入与fixed-source proper记录，原summable w确保所有spin源和与mark混合绝对收敛。正权sum可先截断物理tuple再恢复，保持原full-R V、c而非每一tuple另归一。GN3是已有完整input定理，GN2是已有proper终末定理；GN不通过新局部weak limit假造complete event。完整record approximants的单独L1论证和最后答案规则保留。然后才令全实R增大，无新增子列或移动源一致free-volume速度假设。

GN19支付的是两个声明输入实验经同一mark-preserving任意统计kernel后的TV模拟误差。一边Q精确，P绝对误差消失；它不声称原P和Q本身靠近，不保证实际current耦合，也不改变NA/NFK固定tuple的精确不可达性。FKM的spin-only更强下界同样未被绕过。一般bounded signed record score的误差≤2B TV，0≤f≤1时为TV；无界或增长completed weight必须另有UI/weighted-error，稿中未支付。特别没有证明o(delta_R)、actual selected-spin response、在线loss或晚期completed capture。原非Gaussian/conformal目标仍OPEN。

## 7. 冻结与执行

作者36件与本人先行prep30件逐字复制并核各自freeze成员的bytes/LF/CR/SHA256/Git blob；18来源还与author ledger给出的原local文件逐字比较。具体结果及阅读范围见 evidence.json；archive保存原件，收到的脚本只归档，从不运行。本人不改作者稿或任何旧对象，亦未建议作者补证明。全部新数学核对为解析；0数学程序、0 received helper、0数学重放、0新remote GET、0新primary调用。独立先行prep有1次自写uv元数据成功；正式全审有1次自写uv身份/复制/冻结元数据成功。这两类均不计数学验证。同期peer335 intake的GET失败和元数据调用属于另任务，明确不替本审清零或提供证明。

本人最终逐段检查以上完整审稿，原GN1–19和十项请求没有剩余必改。这一新完整非作者票只属于GN；所有祖先及只读intake新增票为0。
