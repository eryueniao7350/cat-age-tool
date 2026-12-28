from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).resolve().parent.parent;out=p/'test-output';out.mkdir(exist_ok=True)
chrome='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';errors=[]
def mock(mode='ok',data=''):
 return """window.calls=[];window.storeData=%s;window.mode=%s;window.xhs={launchOptions:{miniToolEnv:{buildVersion:9460001}},miniTool:{getStorage:async o=>{calls.push(['get',o]);if(mode==='readfail')throw Error('denied');return {errMsg:'getStorage:ok',data:storeData}},setStorage:async o=>{calls.push(['set',o]);if(mode==='writefail')throw Error('denied');storeData=o.data;return {errMsg:'setStorage:ok'}},removeStorage:async o=>{calls.push(['remove',o]);if(mode==='clearfail')throw Error('denied');storeData=null;return {errMsg:'removeStorage:ok'}}}};"""%(json.dumps(data),json.dumps(mode))
def nav(g,tab):g.locator('[data-h="'+tab+'"]').click()
def ready(g):g.wait_for_function("!document.querySelector('#vSave').disabled")
def status(g):return g.locator('#storageStatus').inner_text()
def add_v(g,name='猫三联',vstatus='yes',actual='2026-12-01',next='2026-12-20'):
 nav(g,'vaccines');g.locator('#vType').select_option(name);g.locator('#vStatus').select_option(vstatus)
 if actual:g.locator('#vActual').fill(actual)
 if next:g.locator('#vNext').fill(next)
 g.locator('#vSave').click();ready(g)
def setup(b,w=375,folder='',m=None):
 c=b.new_context(viewport={'width':w,'height':850});g=c.new_page();g.on('pageerror',lambda e:errors.append(str(e)));g.on('dialog',lambda d:d.accept());g.goto((p/folder/'index.html').as_uri()) if not m else None
 if m:c.add_init_script(m);g.goto((p/folder/'index.html').as_uri())
 nav(g,'vaccines');ready(g);return c,g
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=chrome,headless=True,args=['--disable-gpu','--no-sandbox','--disable-background-networking','--disable-default-apps','--disable-component-update','--no-first-run','--disable-sync']);
 for w in [320,375,430]:
  c,g=setup(b,w);assert g.evaluate('document.documentElement.scrollWidth<=innerWidth');assert '尚无疫苗记录' in g.locator('#vList').inner_text();assert '保存可用' in status(g);nav(g,'symptoms');assert g.locator('#cards .symptom').count()==6;assert '无尿' in g.locator('.urgent').inner_text();g.locator('#cards .symptom summary').nth(0).click();assert '尽快联系兽医' in g.locator('#cards .symptom').nth(0).inner_text();g.screenshot(path=str(out/f'health-symptoms-{w}.png'),full_page=True);add_v(g);assert '超过自填' in g.locator('#vList').inner_text();assert '2026-12-01' in g.locator('#vList').inner_text();g.locator('#vList button').first.click();g.locator('#vStatus').select_option('unknown');assert g.locator('#vActual').input_value()=='';g.locator('#vNext').fill('');g.locator('#vSave').click();ready(g);assert '未提供日期' in g.locator('#vList').inner_text();assert '不清楚' in g.locator('#vList').inner_text();g.screenshot(path=str(out/f'health-vaccine-{w}.png'),full_page=True)
  nav(g,'medicines');g.locator('#mName').fill('虚构医嘱记录');g.locator('#mForm').fill('照兽医原文');g.locator('#mDose').fill('只抄录原文（合成测试）');g.locator('#mFreq').fill('照原文');g.locator('#mSave').click();ready(g);assert '合成测试' in g.locator('#mList').inner_text();g.locator('#mList button').first.click();g.locator('#logDate').fill('2026-12-28');g.locator('#logTime').fill('09:00');g.locator('#logSave').click();ready(g);assert '已给药（用户记录）' in g.locator('#mList').inner_text();g.locator('#mList .recordLog button').first.click();g.locator('#logStatus').select_option('not');g.locator('#logSave').click();ready(g);assert '未给药（用户记录）' in g.locator('#mList').inner_text();g.screenshot(path=str(out/f'health-medicine-{w}.png'),full_page=True);g.reload();nav(g,'medicines');ready(g);assert '未给药（用户记录）' in g.locator('#mList').inner_text();g.locator('#mList .recordLog button').nth(1).click();ready(g);assert '无给药记录' in g.locator('#mList').inner_text();g.locator('#mList > div > div.row button').nth(2).click();ready(g);assert '尚无兽医医嘱记录' in g.locator('#mList').inner_text();nav(g,'vaccines');g.locator('#vList button').nth(1).click();ready(g);assert '尚无疫苗记录' in g.locator('#vList').inner_text();add_v(g,vstatus='unknown',actual='',next='');g.locator('#healthReset').click();ready(g);assert '尚无疫苗记录' in g.locator('#vList').inner_text();g.reload();nav(g,'vaccines');ready(g);assert '尚无疫苗记录' in g.locator('#vList').inner_text();assert g.evaluate('document.documentElement.scrollWidth<=innerWidth');c.close();print('PASS Pages health full mobile CRUD/persist/reset',w)
 for mode,data in [('ok',''),('writefail',''),('readfail',''),('corrupt','not json'),('clearfail','')]:
  c,g=setup(b,375,'dist-xhs',mock(mode,data));assert g.evaluate('calls.every(x=>x[0]!=="get"||x[1].encrypt===true)');
  if mode in ('readfail','corrupt'):
   assert '读取本地档案失败' in status(g);add_v(g,vstatus='unknown',actual='',next='');assert '不清楚' in g.locator('#vList').inner_text();assert g.evaluate('calls.every(x=>x[0]!=="set")');assert '仅内存' in status(g)
  else:
   assert '保存可用' in status(g);add_v(g,vstatus='unknown',actual='',next='');assert g.evaluate('calls.every(x=>x[0]!=="set"||x[1].encrypt===true)');
   if mode=='writefail':assert '未确认保存成功' in status(g);g.evaluate("mode='ok'");g.locator('#retryStorage').click();ready(g);assert '保存可用' in status(g);assert '猫三联' in g.evaluate('storeData')
   else:
    assert '猫三联' in g.evaluate('storeData');g.locator('#healthReset').click();ready(g)
    if mode=='clearfail':assert '未确认清除' in status(g);assert '猫三联' in g.evaluate('storeData')
    else:assert g.evaluate('storeData') is None
  c.close();print('PASS XHS health storage adapter',mode)
 c,g=setup(b,375,'dist-xhs');assert '仅在内存' in status(g);add_v(g,vstatus='unknown',actual='',next='');assert '不清楚' in g.locator('#vList').inner_text();g.reload();nav(g,'vaccines');ready(g);assert '尚无疫苗记录' in g.locator('#vList').inner_text();c.close();print('PASS XHS no SDK no localStorage fallback')
 b.close();assert not errors,errors
