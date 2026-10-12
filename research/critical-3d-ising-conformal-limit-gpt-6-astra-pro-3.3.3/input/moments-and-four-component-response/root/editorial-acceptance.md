# MCE/FCC：root 实际完整接收与采用记录

Ising 3.3.3。记录在实际 2026-10-12 02:52:13 UTC 时钟读数之后写成。Root 是 MCE 新证明作者、FCC 协调/来源接收者和唯一发布者；这个记录不增加独立审查票，不预记任何未来远端写入或核回成功。

## MCE 的实际接收

MCE307-LF 原文及30-bound freeze、231-LF 全审及63-bound freeze均已完整接收并核回0差异。root实际全文读最终全审1–125/126–231、source-scope86、execution67、final-readback17，完整结构读615-LF formula/request JSON全部27公式、9全稿分区及10组请求，941-LF source coverage所有字段及30候选记录、14旧支持记录与附属项，341-LF完整性JSON。具体已发生身份、旧来源边界与一个source_response_route非作者PASS详见同目录 mce-author-acceptance.md。该实际接受在本批之前已写成；不回写旧候选pending历史。

## FCC 的实际接收

root先前已全文读FCC301、roles49及request25并核41-bound原freeze。正式独审交付后，root又实际全文读最终report288（1–145/146–288）、source-scope93、contact-and-execution52、final-readback-record28。review-freeze754LF/25296B，SHA256 `6d7914c52cb99a86d88768ea86bb82194520a5d32a8961341032def6f766c9b3`，blob `a1463604bc458281022f7e32d9a51792f470b1a9`，71绑定逐项0差异；原FCC41在此之后再次核回0差异。

主report为30618B/288LF，SHA256 `a90040ea453964961e8edf25b778d0b682886eb953941141e55e699f6de0b097`，blob `e0103cafbfcab3ac5bc6c0bc3004c6a4ea050ba8`。root完整结构读519-LF formula/request JSON全部29公式、10组请求和所有未编号/边界字段；1590-LF source coverage全部48收到对象、10本人旧证据及全部头尾字段；75-LF pre-freeze-integrity和281-LF repository-locator-addendum的全部字段。结构读取不是原pretty JSON逐行显示的声称。

本次root合并显示source records17–48时总输出发生一次截断，30–33未计为已读；随后从保留的完整命令结果逐字段重新显示这四条，实际完整恢复。root最初误用execution-and-contact.md及final-readback.md两个文件名，出现两个明确的不存在错误；随后rg定位到实际contact-and-execution.md及final-readback-record.md并全读。以上是root接收史，不归给reviewer，也不冒称零错误。

reviewer另在正式交付中特别澄清：其final-readback表execution的“39–55”是sed请求上界，实际EOF52且实际返回39–52，随后cat全52已读。root按52行理解该阅读；没有53–55额外正文。冻结文件不改。独审主文、来源完整范围、来源附记和该交付说明共同保留这个历史。

FCC独审结论为PASS within stated scope，0必改、0阻塞、0候选数学修补，root接受这个完整范围。main_frontier_audit的一票只属于FCC；原CMS、SSG、QAC、MPC、CFK或其他来源的票不重复。root没有成为FCC新分解作者，来源定位与范围核对不计为新证明。

FCC作者实际接收随后于2026-10-12T02:56:31.689270+00:00另行冻结。root完整读其13-LF签署、32-LF原freeze和1455-LF身份记录中的全部头尾/实际阅读字段及两个核验概要；112个逐对象身份仅作为原已独立核回71+41的metadata，不宣称1455LF语义全读。签署SHA256 `fbb7705aba6dfd324cbc77e84563ff70e564f875a6fe6e5f1f5e762e6fd54399`，blob `3dca8f4d4ece7fd8412a2f57f3af99c7295edfd5`；原2-bound relative freeze SHA256 `6c3480da717be107d103f7a506db2babe481ecc270622c51cb45f91629e78d65`，blob `f9a5cf02e9de72bd0831dc908d35e6e4ba171738`，root最终核2件0差异。作者明确接受且无异议，新增独审票0。root最初尝试合并cat其完整1455LF身份账，输出被截断；改为上述精确范围，不冒称全读。另外先误用仅支持绝对bound_objects的验证器读取这个relative bound_files freeze，报KeyError且未写入；随后用既有relative验证器成功。原对象始终未动，不需要传输wrapper。

## 数学及来源边界

MCE采用范围为原P下raw/conditional-variance指数矩、显式密度成本、条件平均乘积与原all-real尺度应用。FCC采用范围为完整CMS显式lower certificate的fixed-B衰减、四不同raw分量余项及其10CA误差、原同池试验和QAC原假设下的bulk定位。二者没有上界actual selected U²或optimal pool prediction，也没有支付正池响应、native surplus或原共形极限。

原MCE准备147、FCC准备39及其旧source/review全部保持不变。审查者实际旧完整阅读、当前选读、metadata-only核回与primary有限阅读严格按各自账目；root不继承他们的primary阅读或全祖先审核。CFK/FRA等已有矩与阈值方法继续归属原来源。未执行收到的helper；root仅使用自己既有metadata工具读字节和组织发布。

root另已完整接收未审PPD296/roles46/request25/readback11及其48原绑定，并完整接收未审LPO230/roles43/request16/readback11及30原绑定；这些是随后研究接触，不进入MCE/FCC数学前提，也不由本记录给予独审票。原先旧后台是否完全终止仍UNKNOWN；旧checkout未动，其他unit只读。原题OPEN。
