"""Kontroly webu. Spuštění: python3 build.py https://zamknisito.com && python3 test.py"""
import re,json,os,subprocess,sys,time,http.client
from playwright.sync_api import sync_playwright as P
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import glob as _g; CH=(sorted(_g.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome'))or[None])[-1]; U='http://127.0.0.1:8124'; PV='file://'+os.getcwd()+'/preview/index.html'
bad=[];n=0
def ok(name,c,info=''):
    global n; n+=1; print('OK  ' if c else 'CHYBA',name,'' if c else info); c or bad.append(name)
cs,en=open('cs.md').read(),open('en.md').read()
sh=lambda s:[(len(l)-len(l.lstrip('#')),tuple(re.findall(r'\((\d+) min',l))) for l in s.splitlines() if re.match('##+ ',l)]
ok('stejná osnova a časy v obou jazycích',[(a,b) for a,b in sh(cs)]==[(a,b) for a,b in sh(en)],[x for x in zip(sh(cs),sh(en)) if x[0]!=x[1]])
steps=lambda s:[len(re.findall(r'^\d+\. ',c,re.M)) for c in re.split(r'^##+ ',s,flags=re.M)]
ok('stejný počet kroků v návodech',steps(cs)==steps(en),(steps(cs),steps(en)))
ok('číslování kroků jde po sobě',all([int(x) for x in re.findall(r'^(\d+)\. ',c,re.M)]==list(range(1,1+len(re.findall(r'^\d+\. ',c,re.M)))) for s in(cs,en) for c in re.split(r'^##+ ',s,flags=re.M)))
start=sum(map(int,re.findall(r'^\d+\. \*\*.+?\((\d+) ',re.split(r'^## ',cs,flags=re.M)[1],re.M)))
ok('pět kroků sedí s nadpisem v obou jazycích',all(f'{start} min' in s.split('\n## ')[1].split('\n')[0] for s in(cs,en)) and open('build.py').read().count(f': {start} minut')==2,start)
import times
C=times.calc(cs); ok('časy návodů odpovídají výpočtu',all(a==b for a,b,_ in C.values() if a),[(k,v) for k,v in C.items() if v[0] and v[0]!=v[1]])
five=[int(v) for v in re.findall(r'^\d+\. \*\*.+?\((\d+) ',re.split(r'^## ',cs,flags=re.M)[1],re.M)]; g=lambda n:C[n][0]
ok('horní kroky mají stejný čas jako návody',five[1:4]==[g('Zapni Ochranu odcizených zařízení'),g('Zapni dvoufázové ověření'),g('Nastav limity podle svých skutečných potřeb')+g('Zapni upozornění na každou platbu')],five)
ORD={'/':'cast-1 google hesla banka iphone antivirus soukromi prohlizece vypadky myty cast-2 telefonaty zpravy whatsapp stalo napis zdroje upozorneni'.split(),'/en/':'part-1 google passwords bank iphone antivirus privacy browsers outages myths part-2 calls messages whatsapp help feedback sources disclaimer'.split(),
'/firmy/':'cast-1 prihlaseni pristupy aplikace zarizeni ai cast-2 platby lide stalo napis zdroje upozorneni'.split(),'/en/business/':'part-1 sign-in access apps devices ai part-2 payments people attacked feedback sources disclaimer'.split()}
fc,fe=open('cs-firma.md').read(),open('en-firma.md').read()
ok('firemní část: stejná osnova a počet kroků v obou jazycích',sh(fc)==sh(fe) and steps(fc)==steps(fe),[x for x in zip(steps(fc),steps(fe)) if x[0]!=x[1]])
assert os.path.exists('zakazana-slova.txt'),'chybí zakazana-slova.txt (soukromý seznam slov oddělených svislou čarou, do repozitáře nepatří)'
ok('firemní část neobsahuje nic ze soukromého seznamu slov',not re.search('(?i)'+open('zakazana-slova.txt').read().strip(),fc+fe))
import hashlib,glob as G
otisk=lambda:{f:hashlib.md5(open(f,'rb').read()).hexdigest() for f in G.glob('dist/**/*',recursive=True)+['preview/index.html'] if os.path.isfile(f)}
o1=otisk(); subprocess.run([sys.executable,'build.py','https://zamknisito.com'],check=True); ok('sestavený web odpovídá zdrojům',o1==otisk())
srv=subprocess.Popen([sys.executable,'serve.py']); time.sleep(.8)
try:
  with P() as p:
    b=p.chromium.launch(executable_path=CH)
    K='zamkni-si-to'
    h=http.client.HTTPConnection('127.0.0.1',8124); h.request('GET','/'); H=h.getresponse().headers; ok('bezpečnostní hlavičky se posílají',"script-src 'self'" in (H['Content-Security-Policy'] or '') and H['X-Frame-Options']=='DENY' and bool(H['Strict-Transport-Security']))
    for raw,exp in(('null',0),('{}',0),('"x"',0),('5',0),('nejson',0),('[true,false]',1),('[true,true,true,true,true,true,true]',5),('["false",1,null]',0)):
        for url in(U+'/',PV):
            c=b.new_context(); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
            g.goto(url); g.evaluate('([k,v])=>localStorage.setItem(k,v)',[K,raw]); g.reload()
            a=g.inner_text('output >> visible=true'); ok(f'uložený stav {raw} ({"web" if url[0:5]=="http:" else "náhled"})',a==f'Hotovo {exp} z 5' and not er,(a,er)); c.close()
    c=b.new_context(); ext=[]; er=[]; c.on('request',lambda r:ext.append(r.url) if not r.url.startswith((U,'data:')) else None)
    g=c.new_page(); g.on('pageerror',lambda e:er.append(str(e))); g.on('console',lambda m:er.append(m.text) if m.type=='error' else None)
    for path,lang in(('/','cs'),('/en/','en'),('/firmy/','cs'),('/en/business/','en')):
        g.goto(U+path)
        ok(path+' jazyk',g.evaluate('document.documentElement.lang')==lang)
        ok(path+' odkazy uvnitř stránky vedou na místo',not (x:=g.evaluate('[...document.querySelectorAll("a[href^=\\"#\\"]")].map(a=>a.getAttribute("href")).filter(h=>!document.getElementById(h.slice(1)))')),x)
        ok(path+' žádné dvojí id',g.evaluate('(a=>a.length===new Set(a).size)([...document.querySelectorAll("[id]")].map(e=>e.id))'))
        ok(path+' upozornění je v úvodu i na konci',g.locator('.hero .note a[href="#upozorneni"],.hero .note a[href="#disclaimer"]').count()==1 and g.locator('.legal p').count()==3)
        sm=g.evaluate('''[...document.querySelectorAll(".toc li a")].map(a=>{const s=document.querySelector(a.getAttribute("href")),n=[...s.querySelectorAll("summary .t")].reduce((x,e)=>x+(parseInt(e.textContent)||0),0);return [a.innerText,n,parseInt((a.querySelector(":scope > span").textContent.match(/\\d+/)||[0])[0])]})''')
        ok(path+' součty minut v obsahu',all(a==z for _,a,z in sm),sm)
        ok(path+' nadpisy v obsahu mají jednu barvu',g.evaluate('[...document.querySelectorAll(".toc b")].every(b=>[...b.querySelectorAll("*")].every(e=>getComputedStyle(e).color===getComputedStyle(b).color))'))
        ok(path+' je tam, proč web vznikl',g.locator('.hero .why p').count()==1 and g.locator('.five .rule').count()==1)
        for w,h in((390,844),(1280,800)):
            g.set_viewport_size({'width':w,'height':h}); y=g.evaluate('document.querySelector(".why").getBoundingClientRect().bottom+scrollY'); ok(f'{path} motivace je na první obrazovce {w}x{h}',y<=h,y)
        ok(path+' pravidlo má jednu velikost písma',g.evaluate('(b=>[...b.querySelectorAll("*")].every(e=>getComputedStyle(e).fontSize===getComputedStyle(b).fontSize&&getComputedStyle(e).display==="inline"))(document.querySelector(".five .rule b"))'))
        ok(path+' účel stránky a pro koho je hned pod titulkem',re.search(r'krok za krokem|step by step',g.inner_text('.hero h1+.lead') ) and re.search(r'pěti kroky|five steps',g.inner_text('.hero .lead+p')))
        ok(path+' dvě části a správné pořadí',[x for x in g.evaluate('[...document.querySelectorAll("main>section[id]")].map(s=>s.id)') if x!='toc']==ORD[path])
        ok(path+' přepínač Pro tebe / Pro firmu vede na druhou stránku',g.locator('.who a').first.get_attribute('href')=={'/':'/firmy/','/firmy/':'/','/en/':'/en/business/','/en/business/':'/en/'}[path] and g.locator('.who [aria-current]').count()==1)
        ok(path+' jazyk vede na stejnou část',g.locator('.top nav a[hreflang]').get_attribute('href')=={'/':'/en/','/en/':'/','/firmy/':'/en/business/','/en/business/':'/firmy/'}[path])
        ok(path+' tvary slova minuta',not re.search(r'(?<!\d)(1 minut\b|[2-4] minut\b|1 minutes)',g.inner_text('.toc')),g.inner_text('.toc'))
        for w in(320,390,768,1000,1280):
            g.set_viewport_size({'width':w,'height':800}); g.evaluate('document.querySelectorAll("details").forEach(d=>d.open=true)')
            x=g.evaluate('''[...document.querySelectorAll("header a,header button,.who a,.who span,h1,h2,h3,h2 span,.toc a > *,.btn")].filter(e=>e.getBoundingClientRect().width&&(e.getBoundingClientRect().right>innerWidth-8||e.getBoundingClientRect().left<8)).map(e=>e.textContent)'''); ok(f'{path} {w} px menu a nadpisy nejsou uříznuté',not x,x)
            ok(f'{path} {w} px nic nepřetéká',g.evaluate('document.documentElement.scrollWidth')<=w,g.evaluate('document.documentElement.scrollWidth'))
    g.goto(U+'/'); g.locator('#k0').focus(); g.keyboard.press('Space'); ok('klávesnice odškrtne krok',g.inner_text('output')=='Hotovo 1 z 5')
    g.goto(U+'/en/'); ok('odškrtnutí platí i v angličtině',g.inner_text('output')=='1 of 5 done',g.inner_text('output'))
    g.goto(U+'/'); g.locator('.five ol a').first.click(); g.wait_for_timeout(200); ok('odkaz Návod vede na otevřený návod',g.evaluate('!!document.querySelector(location.hash+" details[open]")'),g.url)
    ok('žádné požadavky jinam',not ext,ext); ok('žádné cookies',not c.cookies()); ok('žádné chyby v konzoli',not er,er)
    c.close(); c=b.new_context(java_script_enabled=False); g=c.new_page(); g.goto(U+'/en/'); ok('web čitelný bez JavaScriptu',g.is_visible('h1') and g.locator('details').count()>20); c.close()
    c=b.new_context(); c.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('zakázáno')}})"); g=c.new_page(); g.goto(U+'/'); g.click('#k1'); ok('funguje i se zakázaným ukládáním',g.inner_text('output')=='Hotovo 1 z 5'); c.close()
    c=b.new_context(); g=c.new_page(); g.goto(PV); g.click('[data-to=en] >> visible=true'); ok('náhled: titulek a jazyk po přepnutí',g.title().startswith('Lock it down') and g.evaluate('document.documentElement.lang')=='en'); g.click('[data-to=cs] >> visible=true'); ok('náhled: zpět do češtiny',g.title().startswith('Zamkni')); 
    g.goto('about:blank'); g.goto(PV+'#en-messages'); ok('náhled: odkaz na anglickou kapitolu',g.is_visible('#en-messages')); c.close()
    c=b.new_context(); g=c.new_page(); g.goto(U+'/firmy/'); g.click('#k0'); g.click('#k1'); a=g.inner_text('output'); g.goto(U+'/en/business/'); e=g.inner_text('output'); g.goto(U+'/'); ok('firma a jednotlivec mají vlastní počítadlo',(a,e,g.inner_text('output'))==('Hotovo 2 z 5','2 of 5 done','Hotovo 0 z 5'),(a,e)); c.close()
    c=b.new_context(); g=c.new_page(); g.goto(PV); vis=lambda:g.evaluate('[...document.querySelectorAll("[data-view]")].filter(e=>!e.hidden).map(e=>e.dataset.view).join()'); w=[]
    for s in('.who button','.top [data-to]','.who button','.top [data-to]'): g.click(s+' >> visible=true'); w.append(vis())
    ok('náhled: přepínání části a jazyka dokola',w==['csf','enf','en','cs'],w)
    g.goto('about:blank'); g.goto(PV+'#firma-platby'); ok('náhled: odkaz do firemní části',vis()=='csf' and g.is_visible('#firma-platby'))
    ok('náhled: žádné dvojí id',g.evaluate('(a=>a.length===new Set(a).size)([...document.querySelectorAll("[id]")].map(e=>e.id))')); c.close()
    # vzhled: jedno písmo, málo velikostí; zvětšené písmo; tisk; neznámá adresa
    FT='''()=>{const o=[],w=document.createTreeWalker(document.body,4);while(w.nextNode()){const n=w.currentNode,e=n.parentElement;if(!n.textContent.trim()||e.closest("script")||!e.getClientRects().length)continue;const c=getComputedStyle(e);o.push([c.fontFamily.split(",")[0].replace(/"/g,""),Math.round(parseFloat(c.fontSize)),c.fontWeight])}return o}'''
    H1=set()
    for path in ORD:
        c=b.new_context(viewport={'width':1280,'height':800},bypass_csp=True); g=c.new_page(); g.goto(U+path); g.evaluate('document.querySelectorAll("details").forEach(d=>d.open=true)'); f=g.evaluate(FT)
        ok(path+' jediné písmo, tři tloušťky, nejvýš osm velikostí',{x[0] for x in f}=={'Radio Canada'} and {x[2] for x in f}=={'400','500','700'} and len({x[1] for x in f})<=8,{tuple(x) for x in f})
        H1.add(g.evaluate('getComputedStyle(document.querySelector("h1")).fontSize'))
        D=c.new_cdp_session(g); D.send('DOM.enable'); D.send('CSS.enable'); R=D.send('DOM.getDocument',{'depth':-1})['root']['nodeId']
        cz={x['familyName'] for n in D.send('DOM.querySelectorAll',{'nodeId':R,'selector':'body *'})['nodeIds'] for x in D.send('CSS.getPlatformFontsForNode',{'nodeId':n})['fonts'] if not x['isCustomFont']}; ok(path+' žádný znak nekreslí cizí písmo',not cz,cz)
        g.emulate_media(media='print'); x=g.evaluate('[...document.querySelectorAll(".five *,.alarm *")].filter(e=>e.getClientRects().length&&e.textContent.trim()&&parseFloat(getComputedStyle(e).color.match(/[\\d.]+/)[0])>(getComputedStyle(e).color.startsWith("oklch")?.6:140)).map(e=>e.textContent.slice(0,20))'); ok(path+' tisk: žádný světlý text na bílé',not x,x[:5]); g.emulate_media(media='screen')
        g.set_viewport_size({'width':390,'height':844}); g.add_style_tag(content='html{font-size:200%}'); g.wait_for_timeout(80); x=g.evaluate('[...document.querySelectorAll("header a,header button,.who a,.who span,.btn,h1")].filter(e=>e.getBoundingClientRect().right>innerWidth+1).map(e=>e.textContent)'); ok(path+' písmo 200 %: menu se vejde',not x,x); c.close()
    ok('hlavní titulek má na všech stránkách stejnou velikost',len(H1)==1,H1)
    c=b.new_context(); g=c.new_page(); z=g.goto(U+'/neexistuje'); ok('neznámá adresa ukáže vlastní stránku',z.status==404 and g.is_visible('text=Tady nic není')); 
    a=c.new_page(); a.goto(U+'/'); g.goto(U+'/en/'); a.click('#k2'); g.wait_for_timeout(200); ok('odškrtnutí se projeví i v druhé kartě',g.inner_text('output')=='1 of 5 done'); c.close()
    for path in ORD:
        c=b.new_context(viewport={'width':390,'height':844}); g=c.new_page(); g.goto(U+path); y=g.evaluate("document.querySelector('.five h2').getBoundingClientRect().bottom"); ok(path+' na telefonu je na první obrazovce vidět účel i začátek kroků',y<=844,y); c.close()
    # novinky a jejich pojistka
    import copy,datetime as D,novinky as N
    J=json.load(open('novinky.json')); dnes=D.date(2027,1,1) if max(n['datum'] for n in J)<='2027-01-01' else D.date.today()
    ok('novinky: skutečný soubor projde',not N.zkontroluj(J,dnes),N.zkontroluj(J,dnes))
    def zle(co,f):
        K=copy.deepcopy(J); f(K); ok('novinky: pojistka zastaví '+co,bool(N.zkontroluj(K,dnes)))
    zle('odkaz v textu',lambda K:K[0]['cs'].update(co='Podrobnosti jsou na https://podvod.example/x'))
    zle('název webu v textu',lambda K:K[0]['en'].update(udelej='Go to apple-support-help.com and sign in there.'))
    zle('HTML',lambda K:K[0]['cs'].update(co='<script>alert(1)</script> text novinky'))
    zle('telefonní číslo',lambda K:K[0]['cs'].update(udelej='Zavolej hned na číslo +420 605 123 456 a řiď se pokyny.'))
    zle('cizí zdroj',lambda K:K[0].update(zdroje=[['Apple','https://support.apple.com.evil.example/a']]))
    zle('zdroj javascript:',lambda K:K[0].update(zdroje=[['Apple','javascript:alert(1)']]))
    zle('jediný novinový zdroj',lambda K:K[0].update(zdroje=K[0]['zdroje'][:1]))
    zle('dlouhý text',lambda K:K[0]['cs'].update(co='a '*200))
    zle('chybějící angličtinu',lambda K:K[0].pop('en'))
    zle('budoucí datum',lambda K:K[0].update(datum='2099-01-01'))
    ok('novinky: pojistka zastaví zásah do jiného souboru a třetí novinku',N.zmeny(J,J,['cs.md'],0) and N.zmeny(J*2,[],['novinky.json'],0) and N.zmeny(J,J,['novinky.json'],12) and not N.zmeny(J,J,['novinky.json'],3))
    ok('novinky: pojistka nedovolí automatu smazat starší',bool(N.zmeny(J[1:],J,['novinky.json'],0)))
    def stranky(U,J,kde):
        for l,z,home in(('cs','/novinky/','/'),('en','/en/news/','/en/')):
            c=b.new_context(viewport={'width':1200,'height':900}); g=c.new_page(); e=[]; g.on('console',lambda m:e.append(m.text) if m.type=='error' else None)
            n=-(-len(J)//5); vid=[]; poc=[]; zle=[]
            for k in range(1,n+1):
                r=g.goto(U+z+(f'{k}/' if k>1 else '')); vid+=g.locator('article h2').all_inner_texts(); poc.append(g.locator('article').count())
                if r.status!=200 or g.locator('h1').count()!=1: zle.append(k)
                if n>1 and g.inner_text('.pages .now')!=str(k): zle.append(('strana',k))
                for h in g.evaluate('[...document.querySelectorAll("a[href^=\'/\']")].map(a=>a.getAttribute("href"))'):
                    p=h.split('#')[0]; f=ROOT_+p+'index.html'
                    if not os.path.exists(f) or ('#' in h and f'id="{h.split("#")[1]}"' not in open(f).read()): zle.append(h)
            norm=lambda s:' '.join(s.replace('\xa0',' ').split()).replace('’',"'")
            ok(f'{kde} {l}: nejvýš 5 na stránce, všechny právě jednou a od nejnovější',max(poc)<=5 and [norm(x) for x in vid]==[norm(x[l]['nadpis']) for x in J],(poc,len(vid)))
            ok(f'{kde} {l}: odkazy, strany a nadpis v pořádku',not zle and not e,(zle[:5],e))
            ok(f'{kde} {l}: za poslední stranou už nic není',g.goto(U+z+f'{n+1}/').status==404)
            g.goto(U+home); tx=norm(g.locator('main').text_content()); ok(f'{kde} {l}: na úvodu novinky nejsou',not any(norm(x[l]['nadpis']) in tx for x in J) and g.locator('#novinky,#news').count()==0)
            ok(f'{kde} {l}: novinky jsou v menu na úvodu i u firem',all((g.goto(U+p),g.locator('.who a').last.get_attribute('href')==z)[1] for p in((home,'/firmy/') if l=='cs' else (home,'/en/business/'))))
            g.goto(U+home); g.locator('.who a').last.click(); ok(f'{kde} {l}: záložka Novinky a její označení',g.url==U+z and g.inner_text('.who [aria-current]')==('Novinky' if l=='cs' else 'News'))
            if n>1:
                g.locator('.pages .step').last.click(); ok(f'{kde} {l}: Starší vede na stranu 2',g.url==U+z+'2/'); g.locator('.pages .step').first.click(); ok(f'{kde} {l}: Novější zpátky na první',g.url==U+z)
            for w,zoom in((320,0),(390,0),(390,1)):
                g.set_viewport_size({'width':w,'height':800}); g.goto(U+z); 
                if zoom: g.evaluate('document.documentElement.style.fontSize="200%"')
                x=g.evaluate('[...document.querySelectorAll("header a,.who a,.who span,h1,h2,.pages *")].filter(e=>e.getBoundingClientRect().right>innerWidth+1).map(e=>e.textContent)'); ok(f'{kde} {l}: {w} px{" a dvojnásobné písmo" if zoom else ""} nic nepřetéká',not x and g.evaluate('document.documentElement.scrollWidth<=innerWidth'),x)
            c.close()
    ROOT_='dist'; stranky(U,J,'novinky')
    # dvanáct zkušebních novinek v dočasné kopii
    import tempfile,shutil,threading,http.server,functools
    tmp=tempfile.mkdtemp()+'/w'; shutil.copytree('.',tmp,ignore=shutil.ignore_patterns('.git','*.png','*.zip','__pycache__'))
    K=[]
    for k in range(12):
        x=copy.deepcopy(J[k%len(J)]); x['datum']=str(D.date(2026,12,31)-D.timedelta(k)); x['cs']['nadpis']=f'Zkušební novinka číslo {k+1}'; x['en']['nadpis']=f'Test news item number {k+1}'; K.append(x)
    json.dump(K,open(tmp+'/novinky.json','w'),ensure_ascii=False); subprocess.run([sys.executable,tmp+'/build.py','https://zamknisito.com'],check=True)
    class Tichy(http.server.SimpleHTTPRequestHandler):
        def log_message(s,*a): pass
    sv=http.server.ThreadingHTTPServer(('127.0.0.1',8131),functools.partial(Tichy,directory=tmp+'/dist')); threading.Thread(target=sv.serve_forever,daemon=True).start()
    ROOT_=tmp+'/dist'; stranky('http://127.0.0.1:8131',K,'12 zkušebních novinek')
    c=b.new_context(viewport={'width':1200,'height':900}); g=c.new_page(); g.goto('file://'+tmp+'/preview/index.html'); g.click('.who button >> text=Novinky >> visible=true'); s1=g.locator('article:visible').count(); g.click('.pages button >> text=Starší >> visible=true'); s2=g.inner_text('.pages .now >> visible=true'); g.locator('article:visible a[href^="#"]').first.click(); g.wait_for_timeout(200); ok('náhled: novinky, strana 2 a odkaz do návodu',s1==5 and s2=='2' and g.is_visible('#iphone'),(s1,s2)); 
    g.evaluate('scrollTo(0,0)'); g.click('.who button >> text=Novinky >> visible=true'); g.screenshot(path='/tmp/n1.png'); g.set_viewport_size({'width':390,'height':844}); g.locator('.pages:visible').scroll_into_view_if_needed(); g.screenshot(path='/tmp/n2.png'); c.close(); sv.shutdown(); shutil.rmtree(tmp)
    # připomínky
    from urllib.parse import parse_qs
    F='/tmp/odeslano.txt'
    for path,js in(('/',True),('/en/',True),('/firmy/',True),('/en/business/',True),('/',False)):
        open(F,'w').close(); c=b.new_context(java_script_enabled=js); g=c.new_page(); e=[]; g.on('console',lambda m:e.append(m.text) if m.type=='error' else None); g.goto(U+path); B='form button'; m=path+(' připomínka' if js else ' připomínka bez JavaScriptu')
        g.click(B); z=os.path.getsize(F)==0 and g.url.startswith(U+path)
        g.fill('textarea','Žluťoučký kůň & 100 % + řádek\ndruhý'); g.fill('[type=email]','tohle neni mail'); g.click(B); ok(m+': prázdná zpráva a špatný e-mail neodejdou',z and os.path.getsize(F)==0)
        g.fill('[type=email]',''); g.click(B); g.wait_for_url('**/dekuji/' if path in('/','/firmy/') else '**/thanks/'); d=parse_qs(open(F).read().strip(),keep_blank_values=True)
        ok(m+': odešla celá a i bez e-mailu',d.get('zprava')==['Žluťoučký kůň & 100 % + řádek\r\ndruhý'] and d['form-name']==['pripominky-anglicky' if '/en/' in path else 'pripominky-cesky'] and d['stranka']==[path] and d['past']==[''] and d['email']==[''] and not e,(d,e))
        ok(m+': poděkování a cesta zpět',g.locator('.btn').get_attribute('href') in('/','/en/') and g.is_visible('h1')); c.close()
    for path in ORD:
        x=open('dist'+path+'index.html').read(); ok(path+' formulář má značky pro Netlify a past na roboty',x.count('data-netlify="true" data-netlify-honeypot="past"')==1 and 'name="past"' in x)
    akce={}
    for path in ORD:
        for jm,cil in re.findall(r'<form name="([^"]+)"[^>]*action="([^"]+)"',open('dist'+path+'index.html').read()): akce.setdefault(jm,set()).add(cil)
    ok('každé jméno formuláře má jedinou děkovnou stránku',len(akce)==2 and all(len(a)==1 for a in akce.values()),akce)
    c=b.new_context(); g=c.new_page(); g.goto(PV); g.fill('#zprava','x'); g.click('form button >> visible=true'); ok('náhled: nic neodešle a řekne to',g.is_visible('text=Tohle je náhled') and g.url.startswith('file:')); c.close()
    # přístupnost
    ax=next((p for p in(os.environ.get('AXE',''),'node_modules/axe-core/axe.min.js') if p and os.path.exists(p)),None); assert ax,'chybí axe-core, spusť: npm install axe-core'
    ok('nástroj na přístupnost je k dispozici',os.path.exists(ax))
    if os.path.exists(ax):
        for path in('/','/en/','/firmy/','/en/business/','/404.html','/dekuji/','/en/thanks/','/novinky/','/en/news/'):
            c=b.new_context(bypass_csp=True); g=c.new_page(); g.goto(U+path); g.evaluate('document.querySelectorAll("details").forEach(d=>d.open=true)'); g.add_script_tag(path=ax)
            v=g.evaluate('axe.run().then(r=>r.violations.map(v=>[v.id,v.impact,v.nodes.length,v.nodes[0].html.slice(0,120)]))'); ok(path+' přístupnost (axe)',not v,v); c.close()
    b.close()
finally: srv.terminate()
print(f'\n{n-len(bad)} z {n} v pořádku'); sys.exit(bool(bad))
