#!/usr/bin/env python3
"""Turn model-interpreted parameters into a portable stage plan; never execute it."""
import argparse,json,os
from pathlib import Path
from common import home,binary,model
import xhs_note
import crew
from skill_paths import locate
PLATFORMS=('unspecified','xiaohongshu','douyin','wechat_channels','wechat_mp','bilibili','kuaishou','zhihu','csdn','juejin','toutiao','baijiahao','youtube','tiktok','x')
FORMS=('photo-note','knowledge-cards','short-video','article','motion-video','demo-video','media')
STAGES=('brief','research','ideation','write','visual','produce','format','review','publish-pack','publish','readback','analyze','inspect','probe','transcribe','voiceover','collect','trending','capture','localize','dub','interact','schedule','schedule-draft','schedule-readback','metrics-import','end-to-end')
CAPS={'understand':'video-understanding','director':'native-writing','video-script':'short-video-storytelling','content':'native-writing','images':'imagegen','native-image':'imagegen','cards':'baoyu-xhs-images','markdown':'baoyu-markdown-to-html','text-review':'yuwen-publish-precheck','video-review':'guoshen','edit':'media-video-studio','ffmpeg':'ffmpeg-skill','motion':'hyperframes','motion-cli':'hyperframes-cli','motion-blocks':'hyperframes-registry','local-transcribe':'media-localization','voiceover':'media-localization','localize':'media-localization','dub':'media-localization','intelligence':'media-intelligence','platform':'media-platform-ops','metrics':'media-analytics','demo':'media-demo-video'}
TEXT={'xiaohongshu','douyin','wechat_channels'};VIDEO=TEXT|{'bilibili'}
def registry():
    p=home()/'skill-catalog/registry.json'
    return {e['name']:e for e in json.loads(p.read_text(encoding='utf-8')).get('entries',[])} if p.is_file() else {}
def resolve(cap,reg):
    name=CAPS[cap]
    if cap in ('native-image','understand'):return {'capability':cap,'skill':name,'kind':'native-tool','entrypoint_present':None,'tool_availability':'check-in-current-Codex-session'}
    return resolve_skill(name,cap,reg)

def resolve_skill(name,cap,reg):
    if name in ('native-writing','imagegen'):
        hint={'choose-topics':'按读者问题、可核素材与首屏兑现排序。','verify-cross-note-patterns':'跨帖先去重，同一结论至少两个独立样本支持并列反例，孤例只记观察。','write-body':'沿用客户真实口吻与素材，首屏兑现标题，不虚构体验。','make-cover':'原生生图先展示参考，保留原品、人物、标识与已确认文字。'}
        return {'capability':cap,'skill':name,'kind':'native-tool' if name=='imagegen' else 'native-model','entrypoint_present':None,'instruction':hint.get(cap,'按本轮目标直接完成，保留确认内容，不外发。')}
    target=locate(name,reg.get(name,{}))
    return {'capability':cap,'skill':name,'kind':'skill','path':str(target) if target else None,'entrypoint_present':target is not None,'runtime_validation':'not_implied_by_entrypoint'}
def pick(platform,form,stage,editor,review_input='auto'):
    if stage=='schedule-draft':return 'content',None
    if stage=='schedule-readback':return 'platform',None
    if stage=='review':
        if review_input=='script' or (review_input=='auto' and form=='short-video'):
            return 'video-script',None
        if review_input=='text':return 'text-review',None
        if review_input=='video':return 'understand',('video-review' if platform in VIDEO else None)
    if form == 'short-video' and stage == 'write':
        return 'video-script', None
    if stage in ('brief','ideation','write'):return ('director' if form=='short-video' else 'content'),None
    if stage in ('research','collect','trending'):return 'intelligence',None
    if stage=='capture':return 'demo',None
    if stage=='visual':
        if editor in ('ps','pix'):return 'explicit-'+editor,None
        if form=='demo-video':return 'demo',None
        return ('cards','native-image') if form=='knowledge-cards' else ('native-image',None)
    if stage=='format':return ('markdown' if form=='article' else 'content'),None
    if stage=='produce':
        if editor in ('concat','remotion','jianying') and form not in ('short-video','media','motion-video','demo-video'):
            return pick(platform,form,'visual','native')
        if editor=='concat':return 'explicit-concat',None
        if editor=='jianying':return 'edit','ffmpeg'
        if editor=='remotion':return 'explicit-remotion',None
        if form=='demo-video':return 'demo','motion-cli'
        if form=='motion-video':return 'motion','motion-cli'
        if form=='short-video':return 'crew',None
        if form=='media':return 'ffmpeg',None
        return pick(platform,form,'visual',editor)
    if stage=='review':
        video=form in ('short-video','motion-video','demo-video','media')
        if video:return 'understand',('video-review' if platform in VIDEO else None)
        if not video and platform in TEXT:return 'text-review',None
        return 'content',None
    if stage in ('publish','readback','interact','schedule'):return 'platform',None
    if stage in ('analyze','metrics-import'):return 'metrics',None
    if stage=='inspect':return 'understand',None
    if stage=='probe':return 'ffmpeg',None
    if stage=='transcribe':return 'local-transcribe',None
    if stage in ('voiceover','localize','dub'):return stage,None
    return 'content',None
def pipeline(form):
    if form=='short-video':return ['brief','produce','review','publish-pack']
    if form=='media':return ['probe','produce','review']
    steps=['brief','research','ideation','write']
    if form in ('photo-note','knowledge-cards'):steps+=['visual']
    elif form=='article':steps+=['visual','format']
    elif form=='demo-video':steps+=['capture','produce']
    else:steps+=['visual','produce']
    return steps+['review','publish-pack']
def plan(platform,form,stage,editor='native',include_publish=False,review_input='auto'):
    if review_input!='auto' and stage!='review':raise ValueError('--review-input 只用于独立审稿')
    if review_input not in ('auto','script','video','text'):raise ValueError('未知审稿材料')
    if include_publish and stage!='end-to-end':raise ValueError('--include-publish仅用于end-to-end')
    selected=pipeline(form) if stage=='end-to-end' else [stage]
    if include_publish:selected+=['publish','readback','analyze']
    reg=registry();steps=[]
    for s in selected:
        material='video' if stage=='end-to-end' and s=='review' and form in ('short-video','motion-video','demo-video','media') else review_input
        primary,specialist=pick(platform,form,s,editor,material);notes=[]
        if s=='produce' and editor in ('concat','remotion','jianying') and form not in ('short-video','media','motion-video','demo-video'):
            notes+=['非视频交付，不调用视频编辑器。']
        if s=='schedule':notes+=['仅明确设置平台定时才使用。核对授权、账号、版本、日期、时间、时区及可见性。意图不明只做 schedule-draft。']
        if s=='schedule-draft':notes+=['仅本地排期表，不入队、不上传、不创建定时任务。']
        if s=='schedule-readback':notes+=['只查既有预约的状态与时间，不新建、不修改。']
        if form=='photo-note' and s=='visual':notes+=['保护真实照片、人物、Logo与确认文字，不强迫知识卡片化。']
        if primary.startswith('explicit-'):notes+=['明确指定工具优先；核当前宿主实际可用性与许可，Windows不调用Mac专有后端。']
        if primary=='understand':notes+=['先核当前会话原生音视频能力、原片可访问范围。不可用时只按缺口在本地抽帧或转写；不自动下载、外传或付费。']
        if primary=='demo':notes+=['只用真实原生捕获的截图/录屏；截图合成不当连续实录。']
        if primary=='markdown':notes+=['本地Bun；默认--no-mermaid，不使用CDP图表控制器。']
        if primary=='crew':
            notes+=['根据已有素材分流。复刻先 crew --workflow video-replica，生成或白模用 ai-film；只剪素材用 footage-edit，不能默认全走转码。']
        if primary=='motion':notes+=['固定本地CLI，不自动auth/usage/feedback/cloud/publish或升级。']
        if primary in ('local-transcribe','voiceover','localize','dub'):notes+=['默认本地转写、OS声音与本地音轨；明确云后端选择时按当前权限执行。ASR/配音仍需校对。']
        if primary=='intelligence':notes+=['真实来源或原生平台读取；增量/分页/去重证据保留，未取到不填零，不默认创建监控。']
        if primary=='platform':notes+=['入队不执行外发；核当前有效授权、账号、版本、可见性。未知状态先回读；受限页面停止相应会话。']
        if primary=='metrics':notes+=['同账号同平台同观察窗，缺失保持未知；内容指标与经营归因分开。']
        if s=='review':
            if primary=='video-script':
                notes+=['仅按要求审脚本文字，不做成片结论。若是成片，先改传 --review-input video 再核音画。']
            elif primary=='understand':notes+=['先看成片的动作、视线、转场与实际声音。平台风险审核另计，有需要才调用合规技能。']
            elif primary=='text-review':notes+=['只审文案发布风险，不替代成片检查。']
            else:notes+=['按目标平台当前规则与实际音画审查，保留覆盖缺口，不承诺过审。']
        effect='external-platform-action' if s in ('publish','interact','schedule') else 'platform-read' if s in ('schedule-readback','readback','research','collect','trending','capture') else 'local-or-native-work'
        if platform=='xiaohongshu' and form=='photo-note' and s in ('write','publish-pack'):
            intent='body' if s=='write' else s
            skills=[resolve_skill(n,r,reg) for r,n in xhs_note.sequence(intent,set(),local_only=True)]
            primary=skills[0]['capability']
            notes+=['沿用小红书专项规划，复用已读技能；只补稿等细分需求走 xhs-plan。']
        else:skills=[resolve(c,reg) for c in (primary,specialist) if c in CAPS]
        if primary=='crew':
            skills=[{'capability':'crew','skill':'media-ops-router','kind':'subcommand','path':str(Path(__file__).resolve()),'entrypoint_present':True,'next':'按交付选择 crew --brief 并执行 sequence。参考复刻 video-replica，剪现有素材 footage-edit，三维成片 ai-film --method cg，剧集 narrative-series'}]
            specialist=None
        if primary=='explicit-remotion':
            skills=[dict(capability='composition',kind='plugin',skill='remotion:remotion-best-practices',entrypoint_present=None,next='核当前会话入口和既有工程，再按用途加载')]
        if primary in ('explicit-ps','explicit-pix'):
            skills=[resolve_skill('photoshop-control' if primary=='explicit-ps' else 'pixelmator-control','visual',reg)]
        if primary=='edit' and editor=='jianying':
            skills=[resolve_skill('jianying-editor','edit',reg)]
            specialist=None
            notes+=['优先沿用原草稿副本，单独核验工程重开、媒体引用与导出。']
        if primary=='explicit-concat':
            from concat_local import engine
            client=Path(__file__).with_name('concat_local.py')
            skills=[dict(capability='editable-timeline',kind='local',skill='media-ops-router',path=str(client),entrypoint_present=client.is_file() and engine().is_file())]
            notes+=['按 references/shot-proof.md 在项目副本按需启动。单独验证工程重开、字幕、音画与导出。若不可用，保留原流程并说明差异。']
        steps.append({'stage':s,'primary':primary,'specialist':specialist,'skills':skills,'effect':effect,'notes':notes})
        if s=='review' and form=='short-video' and material=='auto':
            steps[-1]['requires_material_check']=True
            steps[-1]['review_input_options']=['script','text','video']
    return {'schema_version':'2.0','mode':'plan-only-no-execution','platform':platform,'form':form,'requested_stage':stage,'editor':editor,'includes_publish':include_publish or stage in ('publish','schedule'),'steps':steps,'authorization':'计划、参数与队列不能授予权限；依据当前用户请求和已有有效授权。','platform_connections':'not_probed'}
def doctor():
    reg=registry();m=model()
    return {'scope':'entrypoints-and-presence-only','skills':[resolve(c,reg) for c in CAPS],'binaries':{x:binary(x,False) for x in ('node','bun','ffmpeg','ffprobe','whisper-cli')},'model_present':m.is_file(),'model_path':str(m),'platform_connections':'not_probed','quality_acceptance':'not_implied'}
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='cmd', required=True)
    base_plan = commands.add_parser('plan')
    base_plan.add_argument('--platform', choices=PLATFORMS, default='unspecified')
    base_plan.add_argument('--form', choices=FORMS, required=True)
    base_plan.add_argument('--stage', choices=STAGES, required=True)
    base_plan.add_argument('--editor', choices=('native', 'ps', 'pix', 'jianying', 'remotion', 'concat'), default='native')
    base_plan.add_argument('--review-input', choices=('auto','script','text','video'), default='auto', help='独立短视频审稿须区分脚本、文案预检与成片；省略按脚本，端到端仍查成片')
    base_plan.add_argument('--include-publish', action='store_true')
    commands.add_parser('doctor')
    xhs_note.add_parser(commands)
    crew.register(commands)
    import video_flow
    video_flow.register(commands)
    import relay
    relay.register(commands)
    import cloud_pose
    cloud_pose.register(commands)
    audit=commands.add_parser('verify',help='本地只读核对实物、版本、试镜与返修，不派单')
    audit.add_argument('case',type=Path)
    audit.add_argument('--root',type=Path,help='限定授权项目目录，默认清单所在目录')
    args = parser.parse_args()
    if getattr(args,'include_publish',False) or getattr(args,'stage',None) in {'publish','readback','interact','analyze','schedule','schedule-draft','schedule-readback','metrics-import'} or getattr(args,'intent',None) in {'publish','readback','interact','metrics','conversion'} or getattr(args,'workflow',None)=='trend-feedback':
        parser.exit(2,'此副本只做内容创作。')

    try:
        if args.cmd == 'video':
            result=video_flow.apply(args)
        elif args.cmd == 'pose-3d':
            result=cloud_pose.audit_xyz(args)
        elif args.cmd == 'pose-brief':
            result=cloud_pose.brief(args)
        elif args.cmd == 'pose-check':
            result=cloud_pose.check(args)
        elif args.cmd == 'relay':
            result=relay.apply(args)
        elif args.cmd == 'verify':
            from evidence import verify
            result=verify(args.case,args.root)
        elif args.cmd == 'doctor':
            result = doctor()
        elif args.cmd == 'candidates':
            result=crew.candidates(args,registry() if args.pool in ('auto','any','local','codex') else {})
        elif args.cmd == 'crew':
            reg={} if args.team_only and args.brief else registry()
            result=crew.plan(args,lambda name: resolve_skill(name,'crew',reg))
        elif args.cmd == 'xhs-plan':
            entries = registry()
            def verify_entry(name, role):
                return resolve_skill(name, role, entries)
            result = xhs_note.plan(args.intent, args.have, args.refresh, args.local_only, verify_entry)
        else:
            result = plan(args.platform, args.form, args.stage, args.editor, args.include_publish, args.review_input)
    except (ValueError, OSError, KeyError, TypeError, AttributeError) as error:
        parser.exit(2, str(error) + '\n')
    if getattr(args,'brief',False):
        print(json.dumps(result,ensure_ascii=False,separators=(',',':')))
    else:print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__ == '__main__':
    main()
