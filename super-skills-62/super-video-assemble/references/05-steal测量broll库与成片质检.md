# 剪辑风格steal测量、broll可检索库与成片质检

> 来源与状态：B路亲读 Melvynx/video-agent-skills、Dani-Devlop/edit-master-skill、SpaceZephyr/creator-buddy。不运行外部代码，测量用本队已有工具手工/半自动完成。

## Steal测量（量风格不抄素材）
- 量竞品/对标成片：cuts/秒、布局、字幕样式、节拍点、音乐电平、脸占比，写style.md参数表，再逐帧比我方成片偏差。
- hook frame0已动：首帧即有动作/信息，不用静止封面帧拖时长；boards on exact word（字幕板卡在确切词上）、1-3词字幕组、-14 LUFS响度登记。
- beat-sync±80ms句首优先、smart ducking、karaoke单词高亮见 super-video-subtitle 对应文件。

## Broll库
- 素材扫描+contact sheet总览+子代理打标（菜品/场景/动作/可用时长），文件名与标签可grep检索；肖像素材不入库只索引交付物，授权到期登记走 super-brand。

## 质检
- 10项二元人眼质检（过/不过）+独立盲critic复看+frame-crop证据截图；双母版HQ/预览分开交付。
- 剪口播删前保后+风险分层（creator-buddy亲读）：删冗余保句尾完整，高风险剪点（价格/承诺句）人工复核；HTML→确定性MP4 B-roll Anti-PPT作版式参考，不接未审渲染链。
- 19 graphics场景类型只登记分类名，逐类使用前过品牌与安全区检查。
