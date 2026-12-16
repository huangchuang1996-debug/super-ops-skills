# 视频生产与返修

云端执行者 继续使用原有 crew 做导演和选择流程。下面是同一个 route.py 的 video 子命令，供 云端执行者 在处理本项目时执行，不让用户填表。无常驻服务，不部署模型。使用现有 Python、OpenCV、NumPy、FFmpeg 和 FFprobe。安装或启动推理服务不属于这个流程。

## 选路与授权

- 先找本项目已确认基线、候选、锁定参考和否决项。只改字幕、时间、音轨时沿用原工程，不走生成。用户点名的平台优先。即梦短剧节点用 crew --workflow video-replica --stage pilot --method generate --provider jimeng，LibTV 用 --provider libtv。严格替人表演用 --method performance 并验证独立身份和动作端口。其他实际人数、意图和项目目录照常传。不要把首尾帧当成完整动作驱动。
- 未指定平台时先看已有授权、可用输入、同类实测与报价。即梦支持当前镜头输入且有实测价格时适合批量候选，有已确认首尾帧时可检查 LibTV 的 interpolate。两者都需要检查当前模型。不同平台积分分别核，不相加、不自动换端。Muse 和 Grok Bot 的实际附件交接沿用 relay 并在本表复用同一回执，不发第二份。多平台或多次试片共用同一个项目账本。只在用户授权范围内操作，不自动续费、上传或跨端补投。
- 不部署重模型。本地稀疏光流只看二维位移。遇缺失不自动转云，不把轨迹当作真实手部骨骼。涉及云电脑已有能力仍需按当前授权、账号和素材范围确认。
- 只读计划、白模、检查和旧片回放不获得生成权限。命令仅在本机记录状态或输出结构化参数，由当前 云端执行者 会话经已授权的官方入口执行。不可把返回的数组拼接为 shell 或 eval。真实账号、项目、输入端口、费用和外发核对仍由 云端执行者 负责。

## 镜头卡和版本

在技能目录运行 python3 -B scripts/route.py video，下列省略前缀。镜头卡是项目根下的 JSON，所有素材与回片使用卡所在目录以内的相对路径。项目级 project 固定，新增版本追加任务和素材编号，保留旧条目。以 assets 项的完整输出填卡，绝不覆盖原片。
    
    assets 项目目录 --item start first v1 refs/start.png --item item product v1 refs/product.png

只对实看且本次允许作为生成输入的素材设 ready=true。完整核首帧接触、动作中段、端稳姿态、人物身份和商品不变项。编号关联文件、SHA256、角色和版本，inputs 为本镜全部参考，send 仅含实际允许发出的子集。角色可用 first、last、identity、scene、product、motion 等，反例与本地比对图不进 send。首尾模式 send 顺序为 first、last。需要多人物绑定还须原有 verify、场记与端口证据。严格动作设 strict_motion=true、binding_evidence 填真实驱动和角色绑定验证记录，动作视频用 motion。现有桌面任务另填 relay_card 为原派单卡相对路径，附件与清单逐项对照。即梦普通画布 dreamina-canvas 仍走 video-accounts.md，本文 jimeng 适配器对应 jimeng-novel。
    
    {
      "project":"project01","limits":{"jimeng":0,"libtv":0},"exclude":[],
      "review_fields":["动作","身份","商品","背景","接缝"],
      "assets":{"start":{"path":"refs/start.png","role":"first","version":"v1","sha256":"替换为实测摘要","ready":false}},
      "jobs":{"S01a":{"shot":"S01","provider":"jimeng","workspace":"canvas","project_id":"实际项目号","team_id":"0",
         "model":"happywan","seconds":2,"params":{"ratio":"9:16","resolution":"480p"},
         "prompt":"本镜已核实的导演稿","inputs":["start"],"send":["start"],"input_check":"填写实际核验結果",
         "qc":{"ratio":"9:16","moving":true,"boxes":{"plate":[0.33,0.742,0.32,0.091]}}}}
    }

LibTV 替换 provider、project_id、model、params，增加 nodes，每个发送编号映射到 { "id":"已上传节点", "project_id":"当前画布", "sha256":"本次上传源文件摘要" }。核对节点实物和来源后填入。模型限制以实时 get_model 为准。只有已有授权而且明确需要独立多次试拍才指定不同正整数 take。limits 是该项目各平台本次允许的累计上限，不能自动沿用上一轮余额。历史任务单列 archive_only=true，仅支持导入，不能生成。

## 调度与对账

1. plan 镜头.json S01a。先查重。仅新任务会给准备参数。按 video-accounts.md 核实登录、模型、项目、许可和费用。即梦准备节点前查是否已存在，勿覆盖。LibTV 先核节点，预检也会写画布，不能为只读需求调用。桌面入口沿用 relay prepare。只发送已授权的最少素材。
2. reserve 镜头.json S01a --quote 本次核实的上限 --authorization 本轮具体授权摘要。上限不得低报，未知费用不填零。只锁定一次，未外发。对照 plan 与当前实际参数后再用本次返回的 submit 或 MCP 参数执行一次。即梦核 node get 的模型、素材、参数与报价，LibTV 用预检与正式不同的节点名。超时先查原任务。状态未知只查回执，不重跑 reserve。已锁定而未确定发出时，按原节点和平台历史确认状态，不能因为没有本地文件就重发。
3. receipt 镜头.json S01a --ticket 唯一回执。明确失败才加 --failed 并核实退款。即梦用 node result，LibTV 用 task_status 与 read_node，桌面用原会话。取回后 collect 镜头.json S01a --file out/A.mp4 --used start --evidence 实际输入和回执来源 --cost 实扣 --seconds 实测耗时。历史回放在 collect 直接提供 --ticket。核对实际已用参考和输出，未知输入不填，未知费用耗时省略。延迟结算用 settle 镜头.json S01a --ticket 回执 --cost 实扣 --evidence 依据。禁止记录密钥、临时签名地址。
4. review 镜头.json S01a --decision fix --span 10 24 --note 缺陷及接点 --checked 动作 商品。帧号从零起，含起不含止。hold 表示证据不足。pass 需要实际核完全部 review_fields、必需输入和异常，复看告警后 --checked 追加 warnings。pass 仅表示内部审片通过。保留用户认可和发布为独立状态。返修用新任务号，repair_of 指原任务，span 对应原问题段，原任务和通过的镜头不改动。
5. report 镜头.json 按平台和模型分组统计已登记尝试、回片、通过、实扣、耗时、每条通过成本。分母包含未决尝试，要结合单条状态看。账本在项目 .video-flow/，丢件或摘要变化不计通过。缺结算或没有通过时每条通过成本留空。样本少、不同输入或未用同一验收条件时，不据此判断模型优劣。

## 实物检查和局部返修

audit 视频 --profile 检查.json 复用原有解码和音轨验收。检查文件可指定 frames、seconds、audio、ratio、moving 及 boxes。boxes 用首帧归一化左上 x、y、宽、高。左右按画面标记，优先纹理清楚的区域。checks 可写 [{"target":"plate","anchor":"table","at":[0,38],"range":[-0.4,-0.04]}]，表示相对桌面锚点的纵向位移按画高归一化，负值向上。锚点可省略。阈值按本镜参考选取。输出轨迹是零起帧号、框左上归一化位置和特征点共识比例。失跟后留空，不预测或当作通过。
    
compare 项目目录 参考.mp4 候选.mp4 对照.json 的对照文件包含 reference 和 candidate 两份检查设置，以及 compare 同名区域数组。每份可指定 span 和 anchor。先确认两个动作区间对应，按相对时间抽样，比较起点归零后的二维位移。有缺口不报完整均值。不同视角、缩放或遮挡时回看影像。手指接触、漂移、遮挡、重影和糖饰裁切由真实画面单独验收。

patch 项目目录 基线.mp4 已对齐候选.mp4 新审片.mkv --span 12 22 --offset 12 --region 0 0 0.5 1
只在已对齐、从零起的相同帧率和尺寸 yuv420p 素材间替换。offset 是候选起帧。region 同归一化矩形，像素边界为偶数，省略则整帧。使用 FFV1 母版和解码 PCM，核对输出全部像素和音频摘要。母版较大，仅按需生成。此步骤不会自动重绘手指，仍须复看接缝和声音同步。复杂遮挡无合适候选时只返修对应镜头。最终导出后另验时长、画幅和原音。

实现为本机自编轻量工具，借鉴 drama-skills 的分镜与续跑做法，未安装第三方技能或模型。
