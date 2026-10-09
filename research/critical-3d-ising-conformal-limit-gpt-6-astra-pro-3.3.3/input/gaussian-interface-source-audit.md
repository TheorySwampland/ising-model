# RG/BS/RH 采用与来源审计

Ising 3.3.3。2026-10-09 UTC。原始目标 OPEN。本审计记录装配和已审结论范围，不新增数学独审票。

## 作者、完整审稿和实际阅读

RG 作者 root/transport_review：transport 给 RG7–15，root 给 RG16–19；BS 作者 root/transport_review：root 给 bulk QAB 应用和 BS19a，transport 给 fixed-profile 退化及精确窗口系数支付。RH 作者 transport_review，root 只给问题和范围检查点，未供新推导。三份完整非作者审稿均为 foundation_audit，分别 PASS、0 必改。其 RG/BS 既有审稿及 SFN/DH/IF 作者身份公开，不增加祖先票。三个不同稿件的一位完整非作者审稿人不被写成三个不同审稿人。

Root 本次完整读取 RG232/审稿163、BS217/审稿144、RH232/审稿205，共1193 LF。一次合并输出被截断后，RG 审稿末段已单独补读覆盖；没有把重复补读增加到总数。另完整读 own99 intake134 LF；其接入者四文件690 LF属于接入者，不算 root 本次全读。Root 在此前历史批完整读了 PFT 报告和采用审计207 LF，不把它们或 RH 作者/审稿者各自的 PFT 主稿288/审稿219 LF阅读转记成自己完成。Root 为 RG/BS 作者，其接收和自检不是非作者独审。

Root 另直接打开 [DSS 固定 v3](https://arxiv.org/html/2107.09243v3)，实际阅读渲染48–84的有限设置、Theorem1.1、Cor1.3及相关 remarks，以及263–286两个 corollary 导出。没有阅读整个归纳、所有 mixing 应用或完整外部祖先。初次合并网页输出发生截断，后续按上述范围重新展示；报告仅采用所需任意实外场协方差比较，未复制论文长文。

各稿的审稿来源范围保持各自记录：RG 审稿3448 LF完整新来源；BS 审稿2047 LF新阅读，其中713 LF完整QAB/WS、251 LF完整PF、1083 LF明确context选读，另768 LF旧完整PAI/WA/NCS；RH 审稿1837 LF新来源，其中1447 LF完整PF/PFR/GLM/GLMR/PFT/PFTR、390 LF选读，另648 LF旧完整接口及独立DSS指定范围。作者的阅读比这些更广或不同之处仍属于作者自己的 ledger，不合并虚报总全读量。

## 冻结身份与历史版本

| 冻结包 | 全部文件 / 绑定数 |
|---|---:|
| RG 作者 v1 原归档 | 24 / 23 |
| RG 作者 v2 | 27 / 26 |
| RG 完整审稿 | 34 / 33 |
| BS 作者 | 31 / 30 |
| BS 完整审稿 | 37 / 36 |
| RH 作者 | 15 / 14 |
| RH 完整审稿 | 30 / 29 |
| own99 只读接入 | 11 / 10 |

八包共209个冻结文件，所有 bytes/LF/CR/SHA256/Git blob 精确匹配，另复制六份规范数学正文。规范副本与接受的冻结主稿/审稿逐字相同，没有额外公式或题头改动。RG v1 原主稿20418 B/232 LF/2 CR保持；v2的20420 B/232 LF/0 CR只来自两处指定 token 替换。旧 intake和v1 freeze未改。own99 canonical main/review精确删除原第3–4 LF可恢复其公开原件身份；这只是身份核验，不重写它们，也不执行接收的 helper。

冻结时的 pending 文句保留。RG/BS 对 raw Hessian 或 PF17 的旧说明由 RH 的明确新层次更新：原论文状态不因后继通过而被回写。QAB/QNB/QNC 的已通过证明也不因原文保存“待审”历史句而降回候选。

## 数学边界

RG 的 UC 产品误差采用真实原 law 与跨副本独立性，不把 hidden common signs当独立；RG17的原始分子后接FQP，不是完整raw上界。BS 使用QAB强端36、完整大小平均和精确窗口A；每个R的有限条件与同SQ最终一致条件不同。固定BSC profile通过额外source-independent翻转构造，\(\tau=t^2\) 与辅助 \(t=\kappa\sqrt\tau\) 各在自己的实验中使用。

BS19a 只覆盖有界 \(\sum u_i^2\)，常数和时间范围依赖该值；BS19的全[0,1]范围还使用原bulk的强端J趋零。其 \(\mathcal A\asymp R^{-3}\) 小系数解释未得宏观见证，附带Binder率弱于既有SMC。QNC的新cap/composition已署原作者及审稿，BS不冒称首次完整后验桥。

RH 第一层依非负源、任意实外场covariance比较、绝对向量算子上界、全局非负D的下降估计和实际filtering平方增长。没有通过求导一个不等式假设高阶符号，没有维数/trace偷换。它在每个实R和所有t给绝对界，没有R衰减。第二层只在PFT原一坐标每物理点实验，保留两个X槽、真实未观察源尾、完整张量强极限及原e_R；中心化 \(H+P\) 不能替成绝对H。PF18线性相对预算、一般WA0及原native正幅度仍未付。

所有完整记录都先固定源尺度，用真实有限自由模型和L2条件期望极限；不假设完整Gaussian噪声属于ell2，不构造无依据的无限输出密度。原SQ仍为 \(R=\lfloor n/16\rfloor\) 列；缺陷趋零只是明示分支，没有自动延伸到全实网格。

## 并发与提交核验

初始只读main cce9f458cf4749f9f6a5b2d727e9d521c6702ce5通过commit.tree取得真树e2fb46dc04ff7840bdff043ed5622e3e23511cc1，7642条、7183叶、未截断。相对已核07cd29c04594a4b63f3e491799124256b4510a5c，35条变化均为peer路径；本unit父导航与136件历史批保持一致。不是因为旧Stop界面就假定后台停止；最新远端在发布前继续刷新。

仅新增本unit声明路径并纯插入ENTRY/README/status。所有未声明叶以mode/type/SHA逐叶核验，新路径不能覆盖已发布或未发布本地文件。使用真实expected_sha与force=false，遇目标冲突先重基再发表；完整正文在实际commit固定ref下逐一回读。初始manifest不是成功回执，成功只在真实CAS与readback完成后单独记录。

安装的历史批实际回执为176389 B/3877 LF/0 CR，SHA256557b652747b993d25591b85f020a364d658c89bf583793c20388b61297139982、blobd5480f53cf50d3ea8b80ba1d8e13d17eb9fee6b7，记录已完成的136件3270351 B完整正文一致。它保持原字节，不预填本批数据。无新增Forum、邮件或其他对外消息，既有并发归档叶完整保留。

本批数学程序、枚举、模拟、数值积分、符号检查及测试重放均0；所有Python只通过uv run进行字节复制、JSON/路径/身份核验和发布证据。接收到的数学或metadata helper均未执行。精确来源、版本映射、读取范围和并发观察见[清单](gaussian-interface-source-manifest.json)及[来源目录](gaussian-interface/README.md)。
