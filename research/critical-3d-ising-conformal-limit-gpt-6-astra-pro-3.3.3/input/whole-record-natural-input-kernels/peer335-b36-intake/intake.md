# Peer 3.3.5 第36批：非孤立根质量与真实观测得分的限定接入

2026-10-09 UTC。只读接入者 transport_review；0新数学审稿票。固定 commit `0c7f9cd6f8fe60090d97f31fb9605d104a560dd3`，实际 commit.tree `c517df940e459cd5072ba3be092e00319349a53a`，commit 时间 2026-10-09T12:34:53Z。本包只接收既有结果及其准确范围，不制造本人的新证明或同行优先权。原问题仍 OPEN。

## 1. 真正取得与读过的对象

本次固定ref GET取得以下七件，另为核原freeze历史加取 input/batch36-source.json。全部UTF-8正文与原响应保留；对每一件实际重算Git blob及SHA256，并与已保存真实树精确路径的blob/size核同。完整身份见 source-identities.json 与 evidence.json。

|对象|bytes / LF|Git blob|本人语义阅读|
|---|---:|---|---|
|work/nonisolated-root-score-payment.md（MS）|12945 /175|0bd5a2f7cdee955ebfb49ad40c380ffbffed1434|完整|
|work/review-nonisolated-root-score-payment.md|15643 /160|23762ece4fa35bf84452ae08bd2e1425cecbeb98|完整|
|work/root-mass-relative-propagation.md（RM）|28000 /404|2eee0da9310d5cfbf6e2e97ec4a24cca905ec3ae|完整1–210/211–404|
|work/review-root-mass-relative-propagation.md|19715 /176|9bd91b20fa7488c831049aca378f0545c8e669c4|完整|
|output/batch-36.md|16901 /276|ebfe66d00777aa4ae81eb887bee4c10a215c852e|完整|
|work/review-batch-36.md|31576 /259|c8f6d8c4683451363e6062a508781ab5c192bf73|完整1–150/151–259|
|input/batch36-source-binding-audit.json|258909 /6181|4be6eb32a9a6f133673c9f7670a9e841090cdbf0|选定metadata，非全文语义读|
|input/batch36-source.json|522118 /5458|27512e43218e50046cd9f0d55940d57bed64ae47|选定metadata及原串身份，非全文语义读|

六份正文共1450 LF完整新读，其中四份数学主审915 LF；没有显示截断。没有借原review作者的祖先或primary阅读作为本人的新阅读。FE/ID等本人旧来源角色保留，但本次未复审；未读取未指定的开发48/49或其新证明。来源JSON只选读取采用/角色、冻结对象、版本/历史、复制映射、报告两状态替换以及相关执行字段；14嵌套原串只做全部bytes身份恢复核验，不称其全集语义全读。

最初root给简称 na-preparation-parent.json；实际只读ls失败、随后rg未找到。Root纠正为 natural-prefix-errors-and-deficit-scale-preparation-parent.json。本人已经先GET固定commit成功，另一次recursive tree请求报 Transport closed；没有把此失败当作取得全树。后续只读正确本地snapshot的head/commit.tree/未截断标志和八个精确叶，未再GET全仓。snapshot身份和选定scope另存；其原文件未改。

## 2. 原freeze、版本、角色与发布状态

两稿首段的“未冻/未独审”是交接时原文；后来的freeze和完整review精确绑定当前canonical字节，不能用首段抹去后续审查。MS最终175 LF、12945 B的author freeze SHA为 e238bd7cfeb8b9970273005b9a12a6a3cdb53a2f73f49275eab4f77ede55dc30；RM最终404 LF、28000 B的author freeze SHA为 ca279bda762f8028b52791800d4f71c965668144aa4908819795c3ae5ca42eab。四canonical主审的hash均等于adopted_math和assembly所列原始freeze身份。没有canonical前缀改写。

MS先有12866 B/175 LF初稿，后冻前仅三处文字澄清：对r²而非r作Ito、统一delta符号、p=0时只有A/beta/K归零而c=S可正。RM初稿23891 B/354 LF，后冻前补定义/限序并新增RM30–33至404 LF。本人只读当前正式正文，未取得或声称全文读这两旧初稿。

两结果的作者是该来源线程 root 与 complex_strip_author；其子 same_component_moment_check41 是作者侧贡献/核查者。完整非作者审者均为 gram_pair_review40，各一张MS、RM数学票。报告Phase1/2是同一审者的一次分阶段采用审查，不给MS/RM/祖先加票。Phase1把child路径少写complex_strip_author的笔误由Phase2明确纠正，身份并未多出一人。上述同名root不自动等同本链root。

总审稿259 LF以108 LF新前缀接续151 LF Phase1原稿；其后缀SHA e4b1bc3b32a198fb145ea63330ab4e447fe5358c9ff687a9f55f740728327f04可由当前正文精确恢复。报告276 LF仅第7/276行改两个状态句，原冻结draft由source原串保留，本次按原明示映射正反核验。source/audit的“publication pending”是12:30之前状态，固定12:34 commit已实际包含这些叶；本人未另GET其后全发布收据，不宣称完成该unit的全部发布后回读或全导航核验。

## 3. MS实际支付的量与假设

有限任意铁磁图，零场初态、非负完整源X及任意非负有限观测率q。Q_k是source-plus-vacuum的完整根分量律，端点权w_x G_xk/F_k；它不是proper-Q的四源NS查询律。只取指定事件phi_k=1{C不等于{k}}，其原概率p_k。归一计数下r_C=Z_complement/Z，R_C=r_C/r_C(0)，S_k=w_k r_single²，A_k=Cov_h(X,sigma_k)−S_k=F_k E_Qk[R_C²phi_k]，a_k=F_kp_k。

沿同一原spin样本的真实Brownian观测，MS10–13给dA=beta dW−Kdt，K=q_k v_k A+sum_(i不等k)q_i[c_i C_ki+S_k(delta_i^single)²]≥0。根查询项用singleton的精确抵消；非根项的符号来自任意实场FKG。这里没有宣称单个component或任意hit事件的同样符号。旧RV28提供0≤A≤a v≤a，进而MS16–17通过(a−A)²的Ito能量支付

E_actual integral_0^T sum_i q_i (E_Qk[R_C² phi_k delta_i^C])² du ≤ p_k²/4。

这是原current均值之后平方的一阶field score，外层是实际共享输出法则；不能反向Jensen成单component二次矩。MS本身不需RM适配条件，finite图全时间积分由先固定T再单调T趋无穷得到。F_k=0不分配Q_k，p_k=0时A/beta/K为零但c=S可正，未观察根只是q_k=0。

## 4. RM的新相对漂移、平方时间与原模型传递

RM另假设q_i F_i≤alpha w_i，并严格分离F_i=0的源外独立块。有效weighted covariance的op范数rho≤alpha来自Schur与DSS任意实场entrywise上界，而非full-minus-deleted矩阵PSD。对同场删根rest律nu与完整posterior的rest边缘pi，r²(1+chi²(nu||pi))=E Var(sigma_k|rest)≤v_k；Cauchy得r² sum_(i不等k)q_i delta_i²≤rho(v_k−r²)。同一D=w_k(v_k−r²)在两漂移费用中相消，给0≤K−q_kv_kA≤alpha A及K≤(alpha+q_k)A≤2alpha A。常数二的两spin家族只是通用漂移锐性。

因此E[A(T)|F_s]夹在exp(−(alpha+q_k)(T−s))A(s)与A(s)之间；保留随机root variance积分因子的更精确条件式也成立。正component和的log Hessian下界−2rho I，加全场cap，给||beta||²≤4rho A² log(a/A)。组合相对传播得到根score积分≤p_k² min{(1−exp(−b_kT))/4,alpha²T²}，b_k=alpha+q_k；两界取minimum而非相乘。

原全Gaussian calibration q=w/lambda、F_i≤lambda给alpha=1。只条件原ordered pair的第二端点y=k才得到Q_k；FE/ID/旧DE的complete-record TV及finite-hole态被如实采用。每个实R先固定，sum sqrt(q)<∞保证完整Wiener参考场是连续ell1路径；真实密度是exp(−T sum q/2) M(h(T))。有限盒用同一q而非lambda_H，补图用归一spin指数矩而非无限partition ratio。有限过去cylinder测试与共同可积包络传到完整条件sigma域，逐坐标current均值先识别，再强L2传平方。

最终RM33在每个原实R给V归一的补偿三阶得分积分≤min{1−exp(−2T),4T²}。它保留singleton补偿、原fullV与同输出，不是初始第四能量T0=6VJ归一；tail包络可依R增长，不提供moving marks的一致free-volume/current-TV速度，也不直接建立countable innovation SDE。

## 5. 对本链当前缺口的准确影响

这批付出一个真正的原模型指定mark、正时间、完整观察score预算，能作为后续“同一非孤立根component均值”的一阶导数输入。它没有支付下一field导数产生的moving Hessian/Gram平方，没有任意四物理标记/任意组件事件的共同自然kernel，也没有原NS proper-Q的占据、completed捕获或P/Q响应比较。GN/NA中fullFK统计sampler与这里的Q_k不是同一个实验，不能仅因都写Q就移用。

原RP5及CV28相对J费用明确仍缺；T²积分不能直接替换CV25中不同估计量的加性余项。本文不把平方时间小量改成delta小量，不从绝对V预算推出正macroscopic非Gaussian幅度、固定纯幂全mesh极限或共形性。其直接价值是限定的原current score支付，需先证明与想控制的实际后继对象相同，才可采用。

## 6. 实际执行和归档边界

固定remote请求共10次：1个commit、8个正文成功，共9成功；1个recursive tree请求Transport closed。没有修改remote/ref/repo/旧冻包，没有读Forum或AGENTS2正文。所有数学为阅读与解析判断，0数学程序、0received helper、0新同行审稿票。自写uv元数据本任务共10次成功（8次结构/选择字段检查、1次初始source绑定、1次最终映射/冻结；精确命令类别见 evidence），无metadata断言失败。早先ls路径失败与后到纠正独立保留，不改写为已核snapshot；GN正式独审的单独执行不混入本账。

本包保存固定返回、原source、选定身份/映射证据和本memo。原稿祖先、旧自检工具、完整外部论文均不重取或执行；metadata解析不计数学验证。可以采用本memo明确范围，不把本次bounded intake再登记成MS/RM或祖先的独审票。
