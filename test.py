"""Kontroly webu. Spuštění: python3 build.py https://zamknisito.com && python3 test.py"""
import re,json,os,subprocess,sys,time,http.client
from playwright.sync_api import sync_playwright as P
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import glob as _g; CH=(sorted(_g.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome'))or[None])[-1]; U='http://127.0.0.1:8124'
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
ok('pět kroků sedí s nadpisem v obou jazycích',all(f'{start} min' in s.split('\n## ')[1].split('\n')[0] for s in(cs,en)) and open('build.py').read().count(f': {start} minut')==2 and f'Pět kroků za {start} minut' in open('build.py').read() and f'Five steps in {start} minutes' in open('build.py').read(),start)
import times
C=times.calc(cs); ok('časy návodů odpovídají výpočtu',all(a==b for a,b,_ in C.values() if a),[(k,v) for k,v in C.items() if v[0] and v[0]!=v[1]])
five=[int(v) for v in re.findall(r'^\d+\. \*\*.+?\((\d+) ',re.split(r'^## ',cs,flags=re.M)[1],re.M)]; g=lambda n:C[n][0]
ok('horní kroky mají stejný čas jako návody',five[1:4]==[g('Zapni Ochranu odcizených zařízení'),g('Zapni dvoufázové ověření'),g('Nastav limity podle svých skutečných potřeb')+g('Zapni upozornění na každou platbu')],five)
PARY=[(a,b) for a,b in re.findall(r'(?s)<link rel="alternate" hreflang="cs" href="https://zamknisito.com([^"]+)">.*?hreflang="en" href="https://zamknisito.com([^"]+)">',''.join(open(f).read() for f in __import__('glob').glob('dist/**/index.html',recursive=True) if '/en/' not in f))]
CS=[a for a,_ in PARY]; EN=[b for _,b in PARY]; VSE=CS+EN; UVOD=('/','/en/','/firmy/','/en/business/'); KROKY=('/zacni/','/en/start/','/firmy/zacni/','/en/business/start/'); POMOC=('/podvedli-me/','/en/scammed/','/firmy/napadli-nas/','/en/business/attacked/')
fc,fe=open('cs-firma.md').read(),open('en-firma.md').read()
ok('firemní část: stejná osnova a počet kroků v obou jazycích',sh(fc)==sh(fe) and steps(fc)==steps(fe),[x for x in zip(steps(fc),steps(fe)) if x[0]!=x[1]])
assert os.path.exists('zakazana-slova.txt'),'chybí zakazana-slova.txt (soukromý seznam slov oddělených svislou čarou, do repozitáře nepatří)'
ok('firemní část neobsahuje nic ze soukromého seznamu slov',not re.search('(?i)'+open('zakazana-slova.txt').read().strip(),fc+fe))
import hashlib,glob as G
otisk=lambda:{f:hashlib.md5(open(f,'rb').read()).hexdigest() for f in G.glob('dist/**/*',recursive=True) if os.path.isfile(f)}
o1=otisk(); subprocess.run([sys.executable,'build.py','https://zamknisito.com'],check=True); ok('sestavený web odpovídá zdrojům',o1==otisk())
srv=subprocess.Popen([sys.executable,'serve.py']); time.sleep(.8)
try:
  with P() as p:
    b=p.chromium.launch(executable_path=CH)
    K='zamkni-si-to'
    h=http.client.HTTPConnection('127.0.0.1',8124); h.request('GET','/'); H=h.getresponse().headers; ok('bezpečnostní hlavičky se posílají',"script-src 'self'" in (H['Content-Security-Policy'] or '') and H['X-Frame-Options']=='DENY' and bool(H['Strict-Transport-Security']))
    for raw,exp in(('null',0),('{}',0),('"x"',0),('5',0),('nejson',0),('[true,false]',1),('[true,true,true,true,true,true,true]',5),('["false",1,null]',0)):
        c=b.new_context(); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
        g.goto(U+'/zacni/'); g.evaluate('([k,v])=>localStorage.setItem(k,v)',[K,raw]); g.reload()
        a=g.inner_text('output'); ok(f'uložený stav {raw}',a==f'Hotovo {exp} z 5' and not er,(a,er)); c.close()
    ok('každá česká stránka má anglickou a naopak',len(PARY)>=28 and len(set(CS))==len(set(EN))==len(PARY) and all(os.path.exists('dist'+x+'index.html') for x in VSE),len(PARY))
    mapa=re.findall(r'<loc>https://zamknisito.com([^<]+)</loc>',open('dist/sitemap.xml').read()); ok('mapa webu obsahuje všechny stránky',set(mapa)>=set(VSE) and len(mapa)==len(set(mapa)),set(VSE)-set(mapa))
    c=b.new_context(); ext=[]; er=[]; c.on('request',lambda r:ext.append(r.url) if not r.url.startswith((U,'data:')) else None)
    g=c.new_page(); g.on('pageerror',lambda e:er.append(str(e))); g.on('console',lambda m:er.append(m.text) if m.type=='error' else None)
    import hashlib as _h
    JS_O='[...document.querySelectorAll("a[href]")].map(a=>a.getAttribute("href")).filter(h=>h[0]==="/"||h[0]==="#")'
    odk={}; TI={}
    for path in VSE:
        lang='en' if path.startswith('/en/') else 'cs'; r=g.goto(U+path); TI[path]=g.title()
        ok(path+' jazyk, jeden hlavní nadpis a žádné dvojí id',r.status==200 and g.evaluate('document.documentElement.lang')==lang and g.locator('h1').count()==1 and g.evaluate('(a=>a.length===new Set(a).size)([...document.querySelectorAll("[id]")].map(e=>e.id))'))
        zl=[]
        for h in g.evaluate(JS_O):
            p_,_,k_=h.partition('#'); f='dist'+(p_ or path)+'index.html'; odk.setdefault(path,set()).add(p_ or path)
            if not os.path.exists(f) or (k_ and f'id="{k_}"' not in open(f).read()): zl.append(h)
        ok(path+' odkazy uvnitř webu vedou na místo',not zl,zl)
        dv=dict(PARY)|{b_:a_ for a_,b_ in PARY}; ok(path+' druhý jazyk vede na stejnou stránku',g.locator('.top nav a[hreflang]').get_attribute('href')==dv[path])
        ab=g.evaluate('(()=>{const a=document.querySelector(".about"),w=document.querySelector(".who");return [a.innerText.trim(),a.getBoundingClientRect().bottom<=w.getBoundingClientRect().top+1]})()'); ok(path+' nad menu je věta, o čem web je',re.search('běžné lidi a menší firmy|ordinary people and small businesses',ab[0]) and ab[1],ab)
        ok(path+' v menu je označená nejvýš jedna položka a pomoc je po ruce',g.locator('.who [aria-current]').count()==1 and g.evaluate('[...document.querySelectorAll(".who a,.who span")].filter(e=>getComputedStyle(e).boxShadow!=="none").length')==1 and g.locator('.top nav a').last.get_attribute('href') in POMOC and (g.locator('.top nav .sos[aria-current]').count()==1)==(path in POMOC))
        for w in(320,390,768,1000,1280):
            g.set_viewport_size({'width':w,'height':800}); g.evaluate('document.querySelectorAll("details").forEach(d=>d.open=true)')
            x=g.evaluate("""[...document.querySelectorAll("header a,.who a,.who span,h1,h2,h3,.groups a > *,.ways b,.ways span,.btn,.next b,.side a")].filter(e=>e.getBoundingClientRect().width&&(e.getBoundingClientRect().right>innerWidth-8||e.getBoundingClientRect().left<8)).map(e=>e.textContent)"""); ok(f'{path} {w} px nic není uříznuté a nepřetéká',not x and g.evaluate('document.documentElement.scrollWidth')<=w,x)
    ok('každá stránka má vlastní titulek',len(set(TI.values()))==len(TI),[x for x in TI if list(TI.values()).count(TI[x])>1])
    for path in UVOD:
        g.set_viewport_size({'width':390,'height':844}); g.goto(U+path); vid={path}; fr=[path]
        while fr:
            for y in odk.get(fr.pop(),()):
                if y not in vid: vid.add(y); fr.append(y)
        ok(path+' z úvodu se dá dojít na všechny stránky',not set(VSE)-vid,set(VSE)-vid)
        w3=g.evaluate('[...document.querySelectorAll(".ways a")].map(a=>[a.getAttribute("href"),a.querySelector(":scope > span").innerText,a.getBoundingClientRect().bottom])')
        ok(path+' tři volby v pořadí pět kroků, kontrola podvodu, pomoc, každá s popisem',len(w3)==3 and w3[0][0] in KROKY and w3[2][0] in POMOC and all(50<=len(x[1])<=170 for x in w3),w3)
        ok(path+' na telefonu jsou všechny tři volby na první obrazovce',w3[2][2]<=844,w3[2][2])
        ok(path+' úvod je na telefonu krátký',g.evaluate('document.documentElement.scrollHeight/844')<3.6,g.evaluate('document.documentElement.scrollHeight/844'))
        kap=g.evaluate('[...document.querySelectorAll(".groups a")].map(a=>[a.getAttribute("href"),(a.querySelector(":scope > span").innerText.match(/\\d+/)||[0])[0]])'); sp=[]
        for h_,m_ in kap:
            g.goto(U+h_); z_=g.evaluate('[...document.querySelectorAll("summary .t")].reduce((x,e)=>x+(parseInt(e.textContent)||0),0)')
            if int(m_)!=z_: sp.append((h_,m_,z_))
            al=h_ in POMOC; dn=g.evaluate('[document.querySelectorAll("details").length,document.querySelectorAll("details[open]").length]')
            if dn[0]>1 and dn[1]!=(1 if al else 0): sp.append((h_,'otevřené návody',dn))
        ok(path+' součty minut sedí a návody jsou zavřené kromě pomoci',not sp and len(set(x[0] for x in kap))==len(kap)>=8,sp)
        g.goto(U+path); ok(path+' je tam, proč nebo pro koho web je, i upozornění',g.locator('.why p').count()==2 and g.locator('.why a[href$="#upozorneni"]').count()==1)
    for path in('/zdroje/','/en/sources/','/firmy/zdroje/','/en/business/sources/'): g.goto(U+path); ok(path+' zdroje i upozornění',g.locator('.legal p').count()==3 and g.locator('.src li a').count()>5)
    for path in VSE:
        v_=[]; g.goto(U+path)
        for w in(320,360,390,1000,1280):
            g.set_viewport_size({'width':w,'height':800}); v_.append(g.evaluate('document.querySelector(".top").offsetHeight'))
        vid_=lambda s:g.locator(s).count()>0 and g.locator(s).first.is_visible()
        sir=vid_('.top .all') and not vid_('.back'); g.set_viewport_size({'width':390,'height':800}); uz=not vid_('.top .all') and (vid_('.back')==(g.locator('.next').count()>0)) and g.evaluate('[...document.querySelectorAll(".top nav a")].filter(e=>e.offsetWidth).every(e=>e.offsetWidth>=44&&e.offsetHeight>=44)')
        ok(path+' menu vpravo: jeden řádek, cesta k návodům na počítači nahoře a na mobilu dole',max(v_)<=66 and sir and uz,(v_,sir,uz))
    for l_,ro in(('/','/router/'),('/en/','/en/router/')):
        g.set_viewport_size({'width':1280,'height':800}); g.goto(U+l_); m1=g.evaluate('[...document.querySelectorAll(".groups a")].filter(a=>a.querySelector(".gk")).map(a=>a.getAttribute("href"))'); g.goto(U+ro); m2=g.evaluate('[...document.querySelectorAll(".side a")].filter(a=>a.querySelector(".gk")).map(a=>a.getAttribute("href"))')
        ok(ro+' router má značku geek v obsahu, v menu i v nadpisu a upozornění je vidět',m1==m2==[ro] and g.locator('h1 .gk').count()==1 and g.is_visible('.geek') and g.locator('details').count()==6,(m1,m2))
    ok('jméno autora je odkaz na jeho web',all('<a href="https://www.martinposta.cz" rel="noopener">Martin Pošta</a>.' in open('dist'+x+'index.html').read() for x in UVOD))
    jm={x:open('dist'+x+'index.html').read().count('Martin Pošta') for x in VSE}; ok('jméno autora je jen jednou na úvodu a u zdrojů',all(v==(1 if x in UVOD or 'zdroje/' in x or 'sources/' in x else 0) for x,v in jm.items()),{x:v for x,v in jm.items() if v})
    for path in KROKY: g.goto(U+path); ok(path+' pět kroků a jedno pravidlo',g.locator('.five li').count()==5 and g.locator('.five .rule').count()==1)
    g.goto(U+'/zacni/'); g.locator('#k0').focus(); g.keyboard.press('Space'); ok('klávesnice odškrtne krok',g.inner_text('output')=='Hotovo 1 z 5')
    g.goto(U+'/en/start/'); ok('odškrtnutí platí i v angličtině',g.inner_text('output')=='1 of 5 done',g.inner_text('output'))
    for path in KROKY:
        g.goto(U+path); cile=g.evaluate('[...document.querySelectorAll(".five ol a")].map(a=>a.getAttribute("href"))'); zl=[]
        for h_ in cile:
            g.goto(U+h_); g.wait_for_timeout(80)
            if not g.evaluate('(d=>d&&d.open&&d.getBoundingClientRect().top<innerHeight)(document.getElementById(location.hash.slice(1)))'): zl.append(h_)
        ok(path+' odkaz Návod otevře ten správný návod',len(cile)>=3 and not zl,zl)
    for st,no in(('/#iphone','/iphone/'),('/#stalo','/podvedli-me/'),('/#napis','/pripominky/'),('/en/#passwords','/en/passwords/'),('/firmy/#platby','/firmy/platby/'),('/en/business/#attacked','/en/business/attacked/'),('/#upozorneni','/zdroje/')):
        g.goto('about:blank'); g.goto(U+st); g.wait_for_timeout(250); ok('starý odkaz '+st+' vede na novou stránku',g.evaluate('location.pathname')==no,g.url)
    ok('žádné požadavky jinam',not ext,ext); ok('žádné cookies',not c.cookies()); ok('žádné chyby v konzoli',not er,er)
    c.close(); c=b.new_context(java_script_enabled=False); g=c.new_page(); g.goto(U+'/en/bank/'); g.click('summary >> nth=0'); ok('web funguje bez JavaScriptu',g.is_visible('h1') and g.is_visible('details[open] ol')); c.close()
    c=b.new_context(); c.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('zakázáno')}})"); g=c.new_page(); g.goto(U+'/zacni/'); g.click('#k1'); ok('funguje i se zakázaným ukládáním',g.inner_text('output')=='Hotovo 1 z 5'); c.close()
    c=b.new_context(); g=c.new_page(); g.goto(U+'/firmy/zacni/'); g.click('#k0'); g.click('#k1'); a=g.inner_text('output'); g.goto(U+'/en/business/start/'); e=g.inner_text('output'); g.goto(U+'/zacni/'); ok('firma a jednotlivec mají vlastní počítadlo',(a,e,g.inner_text('output'))==('Hotovo 2 z 5','2 of 5 done','Hotovo 0 z 5'),(a,e)); c.close()
    # vzhled: jedno písmo, málo velikostí; zvětšené písmo; tisk; neznámá adresa
    FT='''()=>{const o=[],w=document.createTreeWalker(document.body,4);while(w.nextNode()){const n=w.currentNode,e=n.parentElement;if(!n.textContent.trim()||e.closest("script")||!e.getClientRects().length)continue;const c=getComputedStyle(e);o.push([c.fontFamily.split(",")[0].replace(/"/g,""),Math.round(parseFloat(c.fontSize)),c.fontWeight])}return o}'''
    H1=set()
    for path in VSE:
        c=b.new_context(viewport={'width':1280,'height':800},bypass_csp=True); g=c.new_page(); g.goto(U+path); g.evaluate('document.querySelectorAll("details").forEach(d=>d.open=true)'); f=g.evaluate(FT)
        ok(path+' jediné písmo, tři tloušťky, nejvýš osm velikostí',{x[0] for x in f}=={'Radio Canada'} and {x[2] for x in f}=={'400','500','700'} and len({x[1] for x in f})<=8,{tuple(x) for x in f})
        H1.add(g.evaluate('getComputedStyle(document.querySelector("h1")).fontSize'))
        D=c.new_cdp_session(g); D.send('DOM.enable'); D.send('CSS.enable'); R=D.send('DOM.getDocument',{'depth':-1})['root']['nodeId']
        cz={x['familyName'] for n in D.send('DOM.querySelectorAll',{'nodeId':R,'selector':'body *'})['nodeIds'] for x in D.send('CSS.getPlatformFontsForNode',{'nodeId':n})['fonts'] if not x['isCustomFont']}; ok(path+' žádný znak nekreslí cizí písmo',not cz,cz)
        g.emulate_media(media='print'); x=g.evaluate('[...document.querySelectorAll(".five *,.alarm *,.ways *")].filter(e=>e.getClientRects().length&&e.textContent.trim()&&parseFloat(getComputedStyle(e).color.match(/[\\d.]+/)[0])>(getComputedStyle(e).color.startsWith("oklch")?.6:140)).map(e=>e.textContent.slice(0,20))'); ok(path+' tisk: žádný světlý text na bílé',not x,x[:5]); g.emulate_media(media='screen')
        g.set_viewport_size({'width':390,'height':844}); g.add_style_tag(content='html{font-size:200%}'); g.wait_for_timeout(80); x=g.evaluate('[...document.querySelectorAll("header a,header button,.who a,.who span,.btn,h1")].filter(e=>e.getBoundingClientRect().right>innerWidth+1).map(e=>e.textContent)'); ok(path+' písmo 200 %: menu se vejde',not x,x); c.close()
    ok('hlavní titulek má na všech stránkách stejnou velikost',len(H1)==1,H1)
    c=b.new_context(); g=c.new_page(); z=g.goto(U+'/neexistuje'); ok('neznámá adresa ukáže vlastní stránku',z.status==404 and g.is_visible('text=Tady nic není')); 
    a=c.new_page(); a.goto(U+'/zacni/'); g.goto(U+'/en/start/'); a.click('#k2'); g.wait_for_timeout(200); ok('odškrtnutí se projeví i v druhé kartě',g.inner_text('output')=='1 of 5 done'); c.close()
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
    sv.shutdown(); shutil.rmtree(tmp)
    # připomínky
    from urllib.parse import parse_qs
    F='/tmp/odeslano.txt'
    for path,js in(('/pripominky/',True),('/en/feedback/',True),('/pripominky/',False)):
        open(F,'w').close(); c=b.new_context(java_script_enabled=js); g=c.new_page(); e=[]; g.on('console',lambda m:e.append(m.text) if m.type=='error' else None); g.goto(U+path); B='form button'; m=path+(' připomínka' if js else ' připomínka bez JavaScriptu')
        g.click(B); z=os.path.getsize(F)==0 and g.url.startswith(U+path)
        g.fill('textarea','Žluťoučký kůň & 100 % + řádek\ndruhý'); g.fill('[type=email]','tohle neni mail'); g.click(B); ok(m+': prázdná zpráva a špatný e-mail neodejdou',z and os.path.getsize(F)==0)
        g.fill('[type=email]',''); g.click(B); g.wait_for_url('**/dekuji/' if path=='/pripominky/' else '**/thanks/'); d=parse_qs(open(F).read().strip(),keep_blank_values=True)
        ok(m+': odešla celá a i bez e-mailu',d.get('zprava')==['Žluťoučký kůň & 100 % + řádek\r\ndruhý'] and d['form-name']==['pripominky-anglicky' if '/en/' in path else 'pripominky-cesky'] and d['stranka']==[path] and d['past']==[''] and d['email']==[''] and not e,(d,e))
        ok(m+': poděkování a cesta zpět',g.locator('.btn').get_attribute('href') in('/','/en/') and g.is_visible('h1')); c.close()
    for path in('/pripominky/','/en/feedback/'):
        x=open('dist'+path+'index.html').read(); ok(path+' formulář má značky pro Netlify a past na roboty',x.count('data-netlify="true" data-netlify-honeypot="past"')==1 and 'name="past"' in x)
    akce={}
    for path in VSE:
        for jm,cil in re.findall(r'<form name="([^"]+)"[^>]*action="([^"]+)"',open('dist'+path+'index.html').read()): akce.setdefault(jm,set()).add(cil)
    ok('každé jméno formuláře má jedinou děkovnou stránku',len(akce)==2 and all(len(a)==1 for a in akce.values()),akce)
    # přístupnost
    ax=next((p for p in(os.environ.get('AXE',''),'node_modules/axe-core/axe.min.js') if p and os.path.exists(p)),None); assert ax,'chybí axe-core, spusť: npm install axe-core'
    ok('nástroj na přístupnost je k dispozici',os.path.exists(ax))
    if os.path.exists(ax):
        for path in VSE+['/404.html','/dekuji/','/en/thanks/']:
            c=b.new_context(bypass_csp=True); g=c.new_page(); g.goto(U+path); g.evaluate('document.querySelectorAll("details").forEach(d=>d.open=true)'); g.add_script_tag(path=ax)
            v=g.evaluate('axe.run().then(r=>r.violations.map(v=>[v.id,v.impact,v.nodes.length,v.nodes[0].html.slice(0,120)]))'); ok(path+' přístupnost (axe)',not v,v); c.close()
    b.close()
finally: srv.terminate()
print(f'\n{n-len(bad)} z {n} v pořádku'); sys.exit(bool(bad))
