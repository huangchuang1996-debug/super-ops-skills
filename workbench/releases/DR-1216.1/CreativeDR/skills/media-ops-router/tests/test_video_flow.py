"""No network, live account, production ledger or installed inference models."""
import json,sys,subprocess as sp,tempfile,unittest,shutil
from pathlib import Path
ENTRY=Path(__file__).resolve().parents[1]/'scripts/route.py'
def call(*args,fail=False):
    p=sp.run([sys.executable,'-B',str(ENTRY),*map(str,args)],text=True,capture_output=True)
    if fail:
        assert p.returncode==2 and 'Traceback' not in p.stderr,p.stderr
        return p.stderr
    assert p.returncode==0,p.stderr
    return json.loads(p.stdout)
class Flow(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory();self.addCleanup(tmp.cleanup);self.root=r=Path(tmp.name)
        (r/'.jimeng').mkdir()
        (r/'.jimeng/config.json').write_text('{"projectId":"1","space":{"team_id":"0"}}')
        for n in ('first','last'):(r/(n+'.png')).write_bytes(n.encode())
        a=call('video','assets',r,'--item','f','first','v1','first.png','--item','t','last','v1','last.png')
        for v in a.values():v['ready']=True
        j=dict(shot='S',model='demo',seconds=1,prompt='test',provider='jimeng',project_id='1',team_id='0',workspace='.',inputs=['f','t'],send=['f'],input_check='offline-test')
        l=dict(j,provider='libtv',send=['f','t'],nodes={k:dict(project_id='1',id=k,sha256=v['sha256']) for k,v in a.items()})
        self.card=dict(project='dummy',review_fields=['motion','identity'],assets=a,limits=dict(jimeng=2,libtv=1),jobs=dict(j=j,l=l))
    def cmd(self,op,*args,**kw):
        f=self.root/'test.json';f.write_text(json.dumps(self.card))
        return call('video',op,f,*args,**kw)
    def lock(self,k='j',price=1,fail=False):
        return self.cmd('reserve',k,'--quote',price,'--authorization','offline-test',fail=fail)
    def test_route(self):
        for provider in ('libtv','jimeng','muse','grokbot'):
            x=call('crew','--brief','--workflow','video-replica','--stage','pilot','--method','generate','--provider',provider)
            self.assertIn('handoff-'+provider,x['sequence']['order'])
            self.assertFalse(x['sequence']['desktop']['submission'])
        for block in (['--offline'],['--exclude','即梦']):
            call('crew','--brief','--workflow','video-replica','--stage','pilot','--method','generate','--provider','jimeng',*block,fail=True)
    def test_replay(self):
        self.assertNotIn('submit',self.cmd('plan','j')['plan'])
        self.assertIn('--async',self.lock()['handoff']['submit'])
        self.lock(fail=True)
        self.card['jobs']['duplicate']=self.card['jobs']['j']
        self.lock('duplicate',fail=True)
        self.assertEqual(self.cmd('plan','j')['state'],'reserved')
        self.card['jobs']['repeat']=dict(self.card['jobs']['j'],take=2)
        self.lock('repeat',2,True)
        self.cmd('receipt','j','--ticket','abc')
        self.cmd('receipt','j','--ticket','different',fail=True)
        self.cmd('settle','j','--ticket','abc','--cost','1','--evidence','offline')
        self.assertEqual(self.cmd('report')['jobs'][0]['cost'],1)
    def test_libtv(self):
        z=self.cmd('plan','l')['plan']['arguments']
        self.assertFalse(z['run']);self.assertEqual(z['intent'],'interpolate')
        self.lock('l',2,True)
        y=self.lock('l')['handoff']['arguments']
        self.assertTrue(y['run']);self.assertNotEqual(z['name'],y['name'])
        self.assertNotEqual(z['idempotencyKey'],y['idempotencyKey'])
        self.assertEqual(y['params']['count'],1)
    def test_native(self):
        for platform in ('muse','grokbot'):
            name=platform+'.json'
            (self.root/name).write_text(json.dumps(dict(providers=[platform],mode='single',id='test',revision='v1',
                image='first.png',shot='S',seconds=1,aspect='9:16',brief='test')))
            self.card['jobs'][platform]=dict(self.card['jobs']['j'],provider=platform,relay_card=name)
            self.assertEqual(self.cmd('plan',platform)['plan']['entry'],'route.py relay')
            self.card['jobs'][platform]['send']=['t']
            self.cmd('plan',platform,fail=True)
    def test_recovery(self):
        self.lock('l');self.cmd('receipt','l','--ticket','ticket')
        y=self.cmd('plan','l')['recovery']
        self.assertEqual(y['tool'],'task_status')
        self.assertNotIn('run',y['arguments'])
        self.lock('j')
        z=self.cmd('plan','j')['recovery']
        self.assertIn('result',z['poll']);self.assertNotIn('submit',z)
    def test_protect(self):
        j=self.card['jobs']['j'];j['strict_motion']=True
        self.lock(fail=True);j.pop('strict_motion')
        self.card['paused']=True;self.lock(fail=True);self.card.pop('paused')
        self.card['assets']['f']['ready']=False;self.lock(fail=True)
        self.card['assets']['f']['ready']=True
        (self.root/'first.png').write_bytes(b'changed')
        self.lock(fail=True)
        self.card['assets']['f']['path']='../outside.png'
        self.lock(fail=True)
    def test_media(self):
        r=self.root
        for f,col in [('a','red'),('b','green')]:
            sp.run(['ffmpeg','-v','error','-f','lavfi','-i','color=c='+col+':s=96x64:r=10:d=1','-pix_fmt','yuv420p',str(r/(f+'.mp4'))],check=True)
        self.lock()
        self.cmd('collect','j','--ticket','x','--file','a.mp4','--used','f','--evidence','fixture')
        self.cmd('review','j','--decision','pass','--note','fixture','--checked','motion',fail=True)
        self.cmd('review','j','--decision','fix','--span',2,7,'--note','fixture')
        j=self.card['jobs']['j']
        self.card['jobs']['retry']=dict(j,take=2,repair_of='j',span=[1,7])
        self.lock('retry',fail=True)
        self.card['jobs']['retry']['span']=[2,7]
        self.lock('retry')
        x=call('video','patch',r,'a.mp4','b.mp4','new.mkv','--span',2,7,'--region',0,0,.5,1)
        self.assertEqual(x['changed_frames'],5);self.assertTrue(x['outside_exact'])
        call('video','patch',r,'a.mp4','b.mp4','new.mkv','--span',2,7,fail=True)
        (r/'a.mp4').unlink()
        self.assertEqual(self.cmd('report')['jobs'][0]['state'],'artifact-missing-or-changed')
if __name__=='__main__':unittest.main()
