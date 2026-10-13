# 最后实际读回与冻结边界

Actor /root/p70_source_recovery。最近实际 clock：2026-10-12 23:54:58 UTC。此文件在 source 接收、主报告和阅读账全部完成之后、真正 freeze 调用之前形成；以下先记录已经发生的读回，不预报尚未发生的 freeze 成功。

主报告 old-source-contracts.md 实际 24897 B/209 LF：1–130 db3ad3、131–209 f18e37 全部读回；阅读/角色/执行账 reading-roles-and-execution.md 实际 13929 B/106 LF：851aa0 全文读回。写成后的两份正文没有数学修补，均为旧来源的精确范围复述，0 新定理、0 新审稿票。

remote-requests-final.json 实际 24852 B/379 LF：01d3b0 全文读回；所有 20 个 GET 都是本 actor 此阶段成功的真实返回，其中 8 次目录、12 次完整文件。sources 中五份主体是旧 body 的逐字副本，本次实际完整阅读与固定 ref 原生目录身份比较，并非另五次新 GET。各 old acquisition actor/time 保留原状。

source-identities.json 实际 28207 B/792 LF，1–400 be05e0、401–792 3483b9 全读。本人 metadata 的第一次 receive 因本地 SP 报告 LF 预期值 556/实际 557 不一致停止；failure 及修改范围已经固定在 metadata-receive-first-attempt.json，34d0fc 全文读回。第二次 receive 于 e86ed6 成功，32 个直接对象最终 0 差异；源字节及旧包从未为消除此错误而修改。

本人的 prepare_metadata.py 实际 5298 B/116 LF，3de0d6、2a62a2 已全文读；source-spec.json 实际 12306 B/40 LF，e76248 初读、ddb764 更正后全读；opening-and-role.md 2417 B/13 LF，fec77b 全读；sp-work-locator.json 2424 B/41 LF，124571 全读；remote-locators-initial.json 10528 B/180 LF，5c73dc 全读。初期 pending reading 陈述保留其初期时间含义。12 份新取 source bodies 和五份复制主体的全部读域在阅读账逐项给出；旧 MPC/PPD/CMU 等同 actor 读域只在本次实际同身份后保留。

91b8cb 实际只列本目录当前 27 个文件，没有搜索其他目录；本文件是其后新增的一个成员。下一步仅运行已全文读的同一个 metadata 程序 freeze 分支，重新核对全部 32 个来源、五份逐字副本和本目录完整实际文件集。真正冻存时间、成员数、所有身份和执行成功由 preparation-freeze.json 及该工具回执给出；其 self hash 只在最终交接中报告，避免 self-hash 循环。freeze 后不再修改成员，freeze 本身会全文读回。

已收到 root 对真实 SP integration 角色区别的确认；不补称原作者整篇接受。两个 live 目录一直未打开、未搜索，未供给其作者新证明或预审意见。没有远端写、代码数学执行、收到 helper 执行/导入/改用或 AGENTS2 正文阅读。原正 J、原 adaptive 累计费用和原完整临界非高斯共形标度极限仍按实际结果保持 OPEN。
