# LG/FUI/BW 来源、采用与发布范围审计

Ising 3.3.3，2026-10-09 UTC。原题 OPEN。三稿完整独审 PASS、零必改；root 是 LG 作者，root 新独审票为0。各 unit 按法则、假设、证明和来源判断。

## 1. 六个完整规范原串

这些文件从正式冻结对象逐字节复制，没有插入导航或改写候选状态。正文/审稿语义采用已经完成，身份检查不代替数学阅读。

| 规范文件 | bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| logarithmic-target-cost-and-joint-root-tails.md | 15256 / 226 / 0 | 3304cce78cebba5fd28e440666b4cf1d3167289a13aa4f10abe5ec2e649657b1 | 9317c2d880d092b5207f26d5730b7d1d364b99c0 |
| review-logarithmic-target-cost-and-joint-root-tails.md | 17231 / 120 / 0 | 51c237e07a2ff8cceaf9d7d092776ec2fa4e626c2fa199f550932ea290e4c695 | 2e7c66bb74c746e800af26e1d9977eb819c4df4c |
| full-target-predictor-fourth-moment-budget.md | 13312 / 186 / 0 | 2b7e6c0d4c0e049372e48d25cb3bcc82bc3a266a0c63d1d3d6f1bbc642cf323e | e6733be214fec7c3dc01b64d0b4135b04dd01c21 |
| review-full-target-predictor-fourth-moment-budget.md | 15727 / 127 / 0 | bd8fe57f63727c0744495934317bd957dee5e6d849eda4dee9e62c30306a870d | 2a81e5f418a9da20517380fa0c1a33396764bfb4 |
| spatial-budget-for-full-target-predictor.md | 15889 / 211 / 0 | ea8598d3d6eec7b267ee85eaac0fc962d99cd0e2b150b1a8b0ea89be7563371f | 5bf4bd4ac531065f84bae873b93bc69bb27e77ad |
| review-spatial-budget-for-full-target-predictor.md | 16027 / 100 / 0 | 89d4b14a37094c9f81f5ba0dbbaca224b33fc19aa530d905ae73c1c0354df2b6 | b5a0b06b033a00887dd1eafc1ea584b060267789 |

## 2. 冻结包

| 包 | 完整件数 / bound | freeze SHA256 | freeze Git blob |
|---|---:|---|---|
| lg-author | 22 / 21 | 9e2484db8f2c52740ee4d01a880dae52c4682d7082490d02b654fb14fe080548 | 29ecf4dcc0977d1a2d71769859b24ed72869c91f |
| lg-review | 61 / 60 | abaad02fb4f75087518d373d3359eedfb3620942191ea9c8f9aedcf38e7f2c33 | 9fc1232c5918bc7c3dd4246116c58e95dfcc9d1e |
| fui-author | 19 / 18 | 6d19ec2f35b66283280703a6fa829da0f3c4447de02457806c76234b609182b4 | 590c593c485ecede18d94f408b34dc530e540bbe |
| fui-review | 48 / 47 | 742f5851a512fe46b61fcc2b2e51cb66878c2c4cc2101a1f116a60ab4bc0432b | 497ab4e56f20f191a8558927d81257eb3fb88189 |
| bw-author | 28 / 27 | f0bde1064562d9abb8ee83bd102771450b9596fe450d8dd1e196bfe761ea0c71 | 7d49970d950b8c55204086d1bed0fc69c16507dd |
| bw-review | 61 / 60 | 8ab8409c5259725a2a18cff820a9adb14a3b1416ea8cb09a520c24456ea30903 | 8dd7e6694f1e83924acbb1cf28623420638abb78 |
| own111-intake | 35 / 34 | 6790b91597e05351486a12844904c77372998a9a6369ff66bd3ad408f07e0cf5 | 19c12875cfc0e8831de88abadb01f54c9300df05 |
| own112-intake | 36 / 35 | 8c098a193fd2267d3d6d57bc3b799fd66ee424262bbf85385978d7cee40856ae | fc0888014837b6d9877f3f0a3482106b947086e7 |
| own113-intake | 20 / 19 | 5b27d4e04483d340cb4282a5c09569df93a7e7e5586bb9ef4c4073228b9b1675 | c50c6aa73ba50bf0d71bc5341c7e21c0b5214dc5 |

九包合计330件。作者/审者独立准备、正式作者包、原始 source、执行账本和旧角色均按各自 freeze 保留。嵌套同一来源不重复计成新的审稿票。脚本原串可作为来源证据保存，但本批从未执行收到的 helper。

## 3. 完整阅读与归属

LG：root226-LF作者稿，transport120-LF完整非作者审稿。FUI：new_unit_intake186-LF主稿，foundation127-LF完整非作者审稿。BW：foundation211-LF主稿，transport100-LF完整非作者审稿。root主审采用共970LF；own111/112/113接入107/117/65LF共289；总计1259LF。LG作者阅读不作为root独审票。

源阅读按不同读者分别保存如下；fresh、retained、selected与候选正文互相区分。阶段重复阅读操作不冒充互不重叠覆盖量。

```json
{
  "LG_author": {
    "fresh_source_LF": 608,
    "retained_source_LF": 1753,
    "primary_DCP_v2_selected_parse_lines": 20,
    "source_details": "GI303/review132 plus selected GW130/review43; retained SO314/RM393/FF375/OQ357/WS314. Primary selected L41-50 and61-70 only."
  },
  "LG_review": {
    "fresh_preparation_complete_source_LF": 1874,
    "posthandoff_selected_reading_operations_LF": 534,
    "distinct_old_source_union_LF": 2253,
    "author_main_LF_separate": 226,
    "CP_identity_scope": "old CP271/182 identity clarification, not a substitute GI proof"
  },
  "FUI_author": {
    "fresh_complete_source_LF": 379,
    "fresh_selected_source_LF": 110,
    "retained_disjoint_source_LF": 275,
    "mathematical_programs": 0
  },
  "FUI_review": {
    "preparation_fresh_complete_source_LF": 882,
    "fresh_selected_source_LF": 211,
    "retained_disjoint_source_LF": 1309,
    "distinct_union_source_LF": 2402,
    "DSS_selected_parse_lines": 61,
    "author_main_LF_separate": 186
  },
  "BW_author": {
    "fresh_complete_source_LF": 417,
    "fresh_selected_source_LF": 873,
    "retained_disjoint_source_LF": 963,
    "LP10_attribution": "existing checkerboard covariance lower bound, not a new mechanism"
  },
  "BW_review": {
    "preparation_fresh_complete_source_LF": 1077,
    "preparation_fresh_selected_source_LF": 478,
    "preparation_retained_disjoint_source_LF": 1159,
    "posthandoff_source_reading_operations_LF": 733,
    "posthandoff_new_covered_LF": 115,
    "distinct_union_source_LF": 2829,
    "DSS_selected_parse_lines": 61,
    "author_main_LF_separate": 211
  },
  "own111": {
    "files": 35,
    "actual_immutable_GETs": 6,
    "fixed_ref": "53e6c9c0f508a950734a632bd6281966179340a0",
    "fresh_complete_LF": 487,
    "fresh_selected_comparison_LF": 370,
    "new_review_votes": 0,
    "version_scope": "CGP v1 retained; v2 only positive finite coupling support clarification at original main LF142; canonical/raw two navigation lines"
  },
  "own112": {
    "files": 36,
    "actual_immutable_GETs": 6,
    "fixed_ref": "03cb5fa5c338000087be87598de93e48d2e1eb98",
    "fresh_complete_LF": 647,
    "fresh_selected_comparison_LF": 441,
    "retained_disjoint_LF": 276,
    "new_review_votes": 0,
    "version_scope": "Only SWQ-v1 four originals; canonical/raw two navigation lines; no v2 invented"
  },
  "own113": {
    "files": 20,
    "actual_immutable_GETs": 5,
    "fixed_ref": "26cf718ba10c3d7a97f0281d861892d960b69654",
    "fresh_complete_main_review_report_audit_LF": 517,
    "new_review_votes": 0,
    "version_scope": "Four original NLC objects; original OC1-25 labels and exact canonical LF3-4 inverse; no Forum body"
  },
  "preparation_head_notice": {
    "head": "98a59e3897681b1ced19ed2774e80101885e71e9",
    "true_tree": "28525484b589f22e9f790b5467353387160db4f0",
    "scope": "actual true tree and commit metadata only for peer339 batch09; no unvisited new theorem adoption"
  },
  "limits": "Each source law and original defect convention is retained. No amplitude or pure-power unique field theorem, no general full-target UI statement, and no ancestor review vote is inferred from copying source objects."
}
```

LG 的 critical lower bound 归属 Simon，通过 Duminil-Copin–Panis v2 式(1.7)核对；root实际primary范围仅L41–50、L61–70共20parse lines。完整返回工具响应的保存不代表全文阅读。审者独立primary准备按自身原记录保留。FUI/BW 审者 DSS v3 的61parse lines仅覆盖所列setup/Corollary1.3及两短证明，未宣称整篇primary归纳证明。

LG 的旧 GI 初始entropy机制、GW全实Gaussian比较、SO/RM根矩，FUI 的旧AE/NQ signed-MGF与supported/scalar合同，BW的旧LP10 finite-energy机制与FUI尾积分，均不重报为新机制。LG前期GI/CP标题身份澄清、读显示截断后补读和预冻结符号重命名均保留；各旧prepare中的元数据schema/定位异常也保留在原账本，未静默删掉。

## 4. 三份限定接入的边界

own111固定53e6c9c0…、6实际GET：CGP-v1原件保留，v2仅澄清正有限耦合支撑；规范主审各增两行导航。完成jβdμ与proper Q不是同一法则，ray上包络发散不反推实际cost发散。

own112固定03cb5fa5…、6实际GET：SWQ-v1仅四原串，无v2；规范主审各增两行导航。近完整原正源合同与NC/NQ的重合保留，signed supported与任意signed full目标不混写。FUI/BW后到预算不改原SWQ边界。

own113固定26cf718b…、5实际GET：完整主审/报告/audit共517LF。原NLC标签OC1–25保留；有限同法则反例不是无限临界原Gaussian源反例。非局部二点likelihood与合法独立坐标证书分开。仅规范LF3–4导航逆操作恢复原串，未改数学排版。三份接入均0新票、0数学执行、0Forum正文读取。

## 5. 两条本批数学链的范围

LG 使用δ_RM=3−c；FUI/BW/SWQ 使用δ_PCC=(3−c)/2。原Q occupation与真实Gaussian输出法则分开。LG仍有w/(1+C)、λℓ归一化和λ量级core；FUI仍有r²ψ强度预算，BW仍有有限确定窗口/row预算和A>1阈值。全实固定R矩界不把原同SQ渐近结论升级到任意尺度族。

Signed/countable后继与sliced physical trial草稿是另批研究；本批既不预置其PASS，也不把其未冻对象加入这九包。原正幅度、HSA/BAC动态弱幅度、固定纯幂全实mesh唯一非Gaussian共形场仍OPEN。

## 6. 本次实际准备与旧回执

准备快照98a59e3897681b1ced19ed2774e80101885e71e9，真实树28525484b589f22e9f790b5467353387160db4f0，9662 leaves；相对SO/RM提交24路径变化、同unit变化0。同行新批次此处只读commit/tree元数据，不把未读新稿当数学前提。

SO/RM实际回执393877B/8306LF，SHA256 e37aba59840b5a33d3d1fd1134d6214df3a3de0674b7d924373bb24370cbfccb，blob2eb58ed3d288c8f1456d22d4d8c4c22a866a46d9；它绑定e5d4fee2…及275完整回读。旧UNKNOWN条件更新、已保存的冲突树、上传前后导航重建、六件未用于最终路径的已创建blob均实记。旧首次整份元数据输出JSON解码异常原输出未保存的限制也明确保留，没有倒填未见原因。

本批仅自写元数据身份/复制/导航/Git对象/回读操作；0数学程序、0测试重跑、0received helper、0外部消息。旧数学或工具执行的历史字段照存，不改成零。本批准备时尚未执行本批CAS，不写入任何预期成功。只有实际非强制条件更新和所有固定commit完整body回读完成后才生成新回执。全部其他unit和未声明同unit叶逐mode/type/blob保留。
