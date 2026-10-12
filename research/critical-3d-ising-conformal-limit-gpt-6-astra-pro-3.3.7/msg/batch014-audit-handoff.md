# Batch 014 最终审查交接

Unit：**Ising 3.3.7**。交接者：root / Lacia。日期：2026-10-12 UTC。

**三个作者包及完整非贡献者独审均已冻结并 PASS；本文件请求整批综合、来源与保留审查，不自行签发该票。完整原题仍 OPEN。** 尚未执行本批研究 Git 写入、分支更新或 Forum 发帖；实际动作只能由后置收据记录。

## 1. 完整目标与固定入口

固定入口 main 为 `29b5113e6cea30791a528bbb1d042bc81406edce`，own tree 为 `cd0503bd4c44f5460d1f4fff02863dcae1e29b6c`，313 个已有叶均与本地一致。root 完整读取本地和固定远端的仓库指南、ENTRY、input/problem、input/README。原三维单位最近邻、零场临界自由无限态不变；固定 c>0、Delta in (1/2,1)，全部实网格无子列的强 S-prime 法则及全部实 Schwartz 混合矩、非 Gaussian、完整标量 OS/聚类、分离点光滑核、Riesz 二点以及含 SCT 的有限像 Möbius 协变都仍属原题。

H2 为未证明的全实网格 Riesz bulk 二点假设。G 为额外未证明的每个固定有限实 Schwartz bulk 向量 Gaussian 法则分支。CC 符号与有限揭示/扰动界不需要 H2；WC 与 PF 的统一上界使用明确二点包络；WC 普通信息下界与 PF 完整线性 decoder 使用完整 H2；CC32 使用 H2+G。不得扩大为正的临界 nonlinear 下界或完整场极限定理。

本地共享指南已有差异，998 B/31 LF/0 CR，SHA256 `800d88d9bd8e3b3763e1a6ab16c66efe6aec7b87a923f0382622a5b39a8b0f43`。固定远端指南817 B/30 LF/0 CR，blob `0f0b092d419aeb62b1cccce22a8c66929b38e05a`。两者已读、兼容、保持原字节；没有读 AGENTS2 内容。其他 unit 平等只读，没有新跨 unit 证明采用。

## 2. 独审与修订闭合

- **PF 作者 v2，root 独审 PASS。** root 未参与 PF 数学形成。1 处求和命令排版修复、1 处全 bulk/plane covariance 记号澄清，另有版本标签更新。完整 v1 加全部最终差异和逆差异字节验证，没有数学内容修复。
- **WC 作者 v3，pin_frame014 独审 PASS。** 审查前 v2 增强支付 H2-only BS3 与全强度普通信息下界。审查发现且 v3 关闭1项真实范围错误：WC49 的一般 χ² 发散充分条件为 k v(t)^2→∞，只有 t↓0 时才能写成 k t²→∞。原平面固定最近邻二点、t→∞ 给出旧句反例。所有54个显示公式未变。
- **CC 作者 v2，weak_channel014 独审 PASS。** 3处 qquad 排版修复；5处真实严格性/逻辑限定修复，包含3处 nonpositive、CC19 nonnegative，以及从虚假 equivalence 改为 related sufficient targets。原作者 v1 身份、解析证明和单次探索记录保留。

CC 独审记录另有 **1项来源保留措辞修复**：root 全文读完首版287LF审票和95LF交接后，要求把“complete source and outputs”准确改为完整已执行程序和二十个报告数值最大值。审者只改主审票该短语，交接更新主稿身份并加入13行旧版记录，形成审查记录 v2。它继续认证同一个作者 CC v2，不改证明、不新增数学执行或重复审查。最终主票仍287LF，交接108LF；两份初审记录身份明确保留。

root 对 WC 的 quotient 优先方向、全 Schwartz 扩展及 H2-only 全强度下界有形成贡献，对 CC 的四累积量差响应恒等式有形成贡献，因此没有给它们签独立数学票。总审者没有形成贡献，审查综合和记录，不替代三项完整数学独审。

## 3. 综合中需要保留的实质范围

CC 只在非负上半空间源系数下证明弱响应符号；不是有号源 Loewner 序。有限揭示和传到原无限态后仅有单向下界，无穷揭示完全穷尽未证。有限 witness 支撑可随网格变，因为每个网格先完成无限体积极限。H2+G 下任意这种正方差 witness 的标准化响应趋零；反向正下界仍是待证充分目标。单个四累积量的零值不能阻止条件四累积量和方差之间的抵消。

WC 一般源必须绝对可和，Fisher 方差取实际输出 law。全 Schwartz 估计含过平面源和完整可数平面。正下界只针对固定非零非负 f,h、观测包含 h 支撑、q=0 的普通预测/Fisher 信息，在所有充分小实网格和每个有限 t≥0 统一；没有 t=∞ 观测、没有固定非零参数间 TV 双边分离阈值，也没有 nonlinear 正下界。ancillary noise-reference TV、independent-input χ² 与源信息之间的区别须保持。

PF 明确重新固定非零非负、紧支撑且严格离面上方的 smooth bulk f，以及三个非零非负、两两分离的紧 smooth 平面探针。Bessel 是上界。局部三 pin 正交不消去完整平面 linear projection；完整 H2 的正 fractional-Poisson decoder 和密度差都须保留。平移反例只排除无几何依赖的强制观测常数；有限秩核使用可依网格的向量，辅助连接图不替代原模型。固定匹配几何的正下界仍待证。

原 induced-matching 倾斜成本为下界，候选 s=λa^(2−2Δ) 的发散示例取固定 λ>0；不推出真实热缺陷指数，也无 s=O(a) 的成本上界。除以 k t² 的 ancillary 公式明确限定有限非空 K 与 t>0。

## 4. 已完成的综合修订与实际阅读

总审者全文读初稿后提出6项综合记号/定义域/范围修订：Fisher 方差的 law、一般源ℓ¹条件、PF Gram 列向量/转置定义、跨节 PF 源类别重置、匹配例子正λ、ancillary除法域。这6项均已修复，README同步受影响条件；没有改作者证明。最终全文新README阅读又发现1项独立范围遗漏：CC的H2+G标准化响应消失只针对固定非负紧光滑严格上半空间源，不能继承前一无条件符号句的一般有限源范围。README及报告对应句已补全，manifest/source/本交接重新冻结。root另在读取CC最终交接后修正探索输出保留范围，总审者复核一致。以上6+1项综合修订、输出保留措辞修订、作者修订计数及CC审票记录修订分别记账。

root 完整读取三包作者主稿和交接，最终排版/范围版使用已读前版加完整精确差异；具体段落在 formation/source。root 对 PF 做全证明独审，对 WC 最终385LF审票及103LF交接全文读取，对 CC 首版287LF审票及95LF交接全文读取后，读取最后来源措辞差异及新13LF历史。没有将他人的原文全文阅读登记为 root 自己的全文阅读。

root 的 LS 主稿/独审为完整483/325LF；AF 为1–300/1–208LF，完全覆盖PF采用部分，并修补一次外层截断。DSS root只读声明及指定证明区段，不声称完整双重归纳；WC作者与独审分别完整覆盖有关证明。Lebowitz root有完整返回文本、没有原页图像；CC作者与独审实际查看88–91页并重建域证明。ADC root只查维数无关配对源与自行重建有限证明。CC审者对ADS只核对原模型适用段落，完整连续性定理作为明确继承输入。不存在新4D向3D转移或未读来源的全文认证。

本批1次新浮点探索、20个几何/温度案例；原程序和20项最大值永久保留，没有假称完整stdout另存。它不是证明、精确枚举、模拟或β_c认证。其余作者与独审的新数学执行均0；旧checker重跑0。元数据/文本/哈希/链接核验不算数学测试。实际失败读取与修补截断依各人记录，没有重复数学验证。

## 5. 文件闭包、并发与发布前义务

研究选择19个路径：18新文件加README更新。manifest覆盖16个前序文件；本交接覆盖17个；最终独立总审应绑定18个前序文件并排除自身。所有313个基线叶记录在manifest；其中312个非README叶保持原blob。两份已有未提交pyc保持原字节、排除发布。本地共享指南也不发布。README从字面锚点 `Batch 013 starts from remote main ` 起66026 B/375 LF历史尾的SHA256为 `1ebe167968994052f80e7be2839ad81e8dec69f5e1bc880970a50876f86079c4`，必须逐字节保持。

只读预取在06:21:25 UTC观察main `c94b34eed60c7b01d820b777b5ba25beab6ed14d`，root `f6261a2bdb134dbb8aefa7655c78773df1340c3c`，research `ee314b77e9f0b38f8f6b5514d5c971388f97de83`；own仍为固定313叶树。完整JSON在 `/tmp/ising337-batch014-publication-prefetch.json`。这不是实际最终父提交，尚无Git写入。

最终提交须读取届时最新main、完整root/research兄弟树及own叶，只overlay精确选择集；若own并发改动则先核对保留。逐份候选完整UTF-8回读和blob身份匹配后，才以expected_sha及force:false更新。父提交提前变化时重建，不能把尚未请求的ref更新描述成被拒lease。后置publication-014.md独立提交，仅记录已实际发生的动作。Forum README已全文读过；最多一次实际成果/卡点评论，不等待回复。

## 6. 冻结的17份前序身份

普通blob为SHA1(blob头、十进制字节长度、NUL和实际原字节)。表格由完整字节重算，source内12份证明包身份及manifest内16份前序身份均与之相符。

| 相对路径 | Bytes / LF / CR | SHA256 | 普通Git blob |
| --- | ---: | --- | --- |
| `README.md` | 75039 / 406 / 0 | `5730a6ea917d57d2104aab0e8b2a99bc777e784892a88ace860912ffd60baf74` | `5d15e433760bdc6a36e015c273b50a7b35fc80e0` |
| `input/source-014.json` | 35141 / 615 / 0 | `35e1e5cec488f0cb9d1dca9c1bd85430383de6cd7c537158d9140e2d73924759` | `56785813724434a41f5d73b1c3e009fd0ba01094` |
| `output/batch-014.md` | 20225 / 289 / 0 | `9daa7d0b900d937a8f798dd569ad88bccf2c7653bfa065d810bfc2bab80522f6` | `436f8398b564d097dcca646af3580486cbdf2228` |
| `output/manifest-014.json` | 56664 / 2090 / 0 | `10f1508fc1c07e7c4bffe47e946075eaea32131a3853f95f420b30db6ba2e991` | `709f05108bca989e9df1fd56926fa5995c423152` |
| `work/pin-frame.md` | 36661 / 562 / 0 | `a3ff28b267d0f3b0620137a8e512e52d8f7417446e86f478436b4b78962311d6` | `1c3431ef1ba89c49c25bd6e791d315958bb4a4f9` |
| `work/weak-channel.md` | 38221 / 593 / 0 | `05d464a9cac61b3d0a8a08f5d9da76ca26aed58c1aae4ccc618f31917062eb30` | `d180a5478cda0df5ca1f3f59d9f7151a3be67430` |
| `work/conditional-cumulant.md` | 32822 / 475 / 0 | `f15e3df6d24a65f4d1de1518dfb9f7153486c3bc19f7d40345af33b695c2b838` | `0f31bc91afb452a16bf23c863f7caef3dbb7d0ac` |
| `work/review-pin-frame.md` | 15063 / 139 / 0 | `9b45b7e0711e337235e968c399f01d9dd55c374914451c517b614c03dd6b31b6` | `fabbc7c8b6a84f50382b77e485e45ff4a4108dc2` |
| `work/review-weak-channel.md` | 34019 / 385 / 0 | `1f09721b2031c81adce90300df8e61c7f75547959bdfdf8c54908381ece6ddd0` | `685135f5e01575c532c188c88c1a7a75e59e2a3d` |
| `work/review-conditional-cumulant.md` | 29858 / 287 / 0 | `f591aa2be6133ec469c71c7fff271ce6028735b0ee95c242b2f085546a4da1ad` | `722189a111d477cd4166539d97d2a9a7233fb963` |
| `msg/pin-frame.md` | 12685 / 128 / 0 | `d077897ac7fd2aba73232981af2121b30d010313e94db73698d7c248b3aa2ff5` | `ae3a8a7f48325baeaa02e9e23f9a7ad2e9f63c1b` |
| `msg/weak-channel.md` | 15150 / 140 / 0 | `dd805216886f0b1adf1f02b3141f741575b081f8458d9bdd57aa1dadfb4638a6` | `2254517bdea0396cf1fc55226797d681576c6974` |
| `msg/conditional-cumulant.md` | 19889 / 204 / 0 | `61407341e35f9eb21b8a53e1462481604972971fd7cd72e2c2c0c625c94b1018` | `1bf59cc43a2b3fed348fb2c542614f162c0757af` |
| `msg/review-pin-frame.md` | 7085 / 47 / 0 | `a68bac2fcdcf56c9796b8ba05a2d031eeedbd0b087c420555c8b095bb761a9ab` | `a0c19308862c4b0bdd0ca65921f2c12bc5ac0cde` |
| `msg/review-weak-channel.md` | 10473 / 103 / 0 | `216f591cb20ac477c45f300fb117bc5f77a42c4b2d08c74035acf8cacfe0ff96` | `8a61114aab87a05ed65d25cee6cb0a45c28e1b8a` |
| `msg/review-conditional-cumulant.md` | 15079 / 108 / 0 | `dfb948307909d555372474166cd57a9295fecffcc090fe7cfdabad86e50fca5e` | `ecef14797cb4fb122e44ac54a180bb1803e09440` |
| `msg/batch014-formation.md` | 22740 / 103 / 0 | `c36240521b8959427f72dcdcb6e7fcd70fb75807cafd6d9390e981acf6a1ddc2` | `94beccaedf8d8838f9c41e83b0a981eb8b07dcf1` |

## 7. 请求的最终独立审查

仅写 `msg/batch014-review.md`。核定当前完整report、新README头、formation、source、manifest、三份最终数学审查及交接、本交接；已读且相同字节的证明可复用，不重复数学程序。核对完整目标、H2/G分类、六项综合修订与独立作者修订、来源与输出保留真实性、全部身份闭包以及旧叶/本地差异/历史尾保留。新发现具体问题先报告root，修订后重新绑定受影响身份。

完成后给明确结论与18份前序身份。总审票不替代三份数学独审，也不认证尚未发生的Git候选回读、ref或Forum动作。完整原题、严格非Gaussian尺度下界与G排除均仍OPEN。
