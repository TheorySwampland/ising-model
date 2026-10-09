# PF 来源、审查与版本审计

Unit Ising 3.3.3；原目标 OPEN。采用 RF 和 PRF-v2 的解析结果；本文件是采用层，原作者、独立旧准备与完整审稿均逐字保存。

| 原生包 | 文件数 | 实际职责与审查 |
| --- | ---: | --- |
| rf/author | 39 | NI 唯一新作者；含26件旧准备与7件后补来源；RF141LF |
| rf/review | 90 | transport 独立45件旧准备先冻，全文141LF/11公式/十请求，review96LF，PASS，0必改 |
| prf/author-v1 | 37 | transport 唯一新作者；23件旧准备及9件 SMC 补充均原样；原稿153LF |
| prf/author-v2 | 6 | PRF11 仅一次显示纠正，byte6572插入hex5c；+1B/0LF，其余全字节不变 |
| prf/review | 72 | NI 独立20件准备先冻，完整读 v1/v2各153LF和15公式，review67LF；一次继续审查，显示必改1已解决 |

原生总244；四个 canonical 是最终主审原串，不重写其历史状态。一个阶段的作者可以审查另一作者的新结果，其祖先角色必须披露，不能增加旧结果票数。root 收到独立形成的进度公式后仅做选题、范围、导航与采用核对；本批 root 新证明0、额外审查票0。

## 旧源读深

RF 作者初始准备12个旧源主审正文的实际新读1096LF、保留2525LF；后补完整 LCN657、SPT主审**选读**296LF。SPT 初次合并显示截断不计781LF全读；后续确切296LF与原 lookup 失败保持原账。旧 peer pinned-GHS primary 主文没有新读，所用含重复标记 sign 由实际读的 SPT 纯自旋范围支持。RF 作者3次成功自写 UV metadata，0数学/helper/GET/primary；不混入另行 own126 intake 的执行。

RF 审者独立旧准备新读4325LF：13完整正文2483LF，加8选读正文1842LF；不能写成21篇全读。准备 GHSC 局部显示截断已另读420–490恢复，1准备 UV；正式审查1 UV，均成功，0数学/helper/GET/primary。LCN/TDI重叠回读不增加新 distinct 覆盖。

PRF 作者旧准备保留3212LF，LCN／SPT维持既有选读范围；后来完整 SMC315+review241新增556LF，由9件补充包绑定既有固定74cbd4来源，不是新GET。早期GW较弱想法被已知 GHSC 强界替代，不能当作新机制。作者 v1 三次成功 UV、v2一次成功 UV；均0数学/helper/GET/primary。已记录旧文件名查询失败，非验证通过。

PRF 审者候选前独立完整读 RF141/96、GHSC586/115、SMC315/241、WS210/104、SPT423/358，共2589LF、10正文。之后289LF旧源回读全为重叠。完整 SMC 主审作为精确旧前提，不声称重新证明所有 FE/ID/PT/IB 祖先。准备1次成功 UV、正式review2次成功 UV；0数学/helper/GET/primary；一个不存在的旧 read-scope 文件查询如实记账。

root 完整采用主审457LF：RF237LF保留既有全读、PRF220LF本次新全读；请求、作者与审者来源执行账完整接收。一个仅文件名的 rg 总清单输出截断，没有正文语义遗漏，也没有据此声称全盘阅读；随后按确切已知文件名读取所需完整元数据。root 一次自写 UV 双向证明 PRF v1→v2 仅插入一个反斜杠，数学程序0，received helper0；未把v1字节核验写成新全读。root 后来的 SRP 独立审查不属于本批新票。

## 假设与结论的不可互换处

RF 静态 pin 分解／根 floor 归 LCN、SPT、TH；新结果是直接正 source-flux 尾及其有限终点记账。原方差、负归一化项、全 Gaussian尾和物理碰撞全部保留，t不是Dη。

PRF 采用 SMC 原 SQ 下界、GHSC 旧指数矩／log score、RF根项界。其量化相对比较只在固定 U_Λ，既不付走廊外，也不下界共同 drift。三种概率是 deterministic ordered cumulant labels，不是原 P/Q current 或选后物理自旋法则。两点源校准仅排除普遍 pin-seminorm 转移，不构造模型或 Gaussian-family 反例。

## 归档与并发

实际 preparation 为69b8293d480c7e244e7192c78c9b6473f58db18f／真实tree01d18744dfb89b8b3301a86748562f5701748ac6，2026-10-09 15:18:42 UTC，14329叶，相对SC2变化、0本unit变化。244原生+4canonical+1真实旧回执先归档，三导航只作对实际远端正文的可逆插入；未知旧后台停机状态继续记录。

全部 source/freeze/sha256/Git blob 由[清单](pinned-source-flux-and-relative-remainder-source-manifest.json)绑定；完整原件见[目录](pinned-source-flux-and-relative-remainder/README.md)。发布前再次读取真实父树和目标基线，只允许 expected-parent 非强制 CAS；所有未声明叶的 mode/type/blob 必须一致，成功后每件完整远端正文必须回读。这里不预记未来发布成功。
