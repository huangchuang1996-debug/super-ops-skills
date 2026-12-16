# 视频账户与生成

先按 [镜头任务与账本](video-flow.md) 核查项目和已有回执，取回后登记实际输入、成本与分项审片。

按用户指定的平台、项目、素材范围和额度执行。免费测试先核实赠送余额与扣款顺序，无法区分时只准备和询价。禁止擅自改用付费 API、充值、切团队或重复提交。不要把令牌、签名地址写入交付物。

- 即梦画布用 `dreamina-canvas auth account --format json` 确认空间及积分，按 `dreamina-canvas model <模型> --type video` 核实规格。在已绑定的即梦短剧目录用 `jimeng-novel node create` 准备节点，用 `jimeng-novel credit estimate --key <节点> --team-id 0` 查询个人价。确认额度后才用 `jimeng-novel node run --key <节点> --wait 480 --out out/ --team-id 0`，再用 credit get 对账。
- LibTV 用已注册的 libtv MCP 调 doctor、search_models、get_model。核对项目和账户，按需 create_project。按 upload_ticket 返回的分片地址 PUT 原始字节，upload_complete 后用 upload_media 挂入项目。首尾帧模式用 generate_video 的 interpolate、startFrameNode 和 endFrameNode，单条 count=1。核实运行授权后才设 run=true。保留幂等键，断线先查 task_status，核实结果和实际积分。
- 取回文件后核对分辨率、时长、参考图和动作连续性。区分准备、提交、完成、验收。交付仅提供本地文件或可访问项目链接。

LibTV 预检会占用节点名称，正式提交另取唯一名。会员限制以提交回执为准。仅当明确拒绝且无任务运行时才考虑换模型。实测 wanx2.7-video 支持 interpolate、720P、duration=2、count=1。用 read_node 的 node.data.url 取回原片，签名地址仅限临时下载。
