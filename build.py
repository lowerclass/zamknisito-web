import re,html,os,base64,json,sys,unicodedata
ROOT=os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
SITE=sys.argv[1].rstrip('/') if len(sys.argv)>1 else ''
import novinky
NEWS=json.load(open('novinky.json')); _ch=novinky.zkontroluj(NEWS)
if _ch: sys.exit('Novinky neprošly: '+'; '.join(_ch))
T={
'cs':dict(name='Zamkni si to',title='Zamkni si to: jak zabezpečit Google, banku a iPhone',desc='Návody krok za krokem pro běžné lidi: Google účet, hesla, banka, podvodné odkazy, WhatsApp, iPhone a soukromí. Začni pěti kroky za 17 minut.',
 lead='Tady si krok za krokem zabezpečíš telefon, e-mail a banku. A zjistíš, co dělat, když tě někdo podvede.',lead2='Nemusíš rozumět technice. Začni pěti kroky.',go='Projít návody',sos='Podvedli mě',skip='Přeskočit na obsah',five='Začni tady: 17 minut',cnt='Hotovo {} z 5',keep='Odškrtnuté kroky zůstanou jen v tvém prohlížeči. Časy jsou odhad.',mins=lambda n:f'{n} '+('minuta' if n==1 else 'minuty' if 1<n<5 else 'minut'),ok='Jak poznáš',src='Zdroje a ověření',by='Napsal a podepisuje Martin Pošta. Průvodce je nezávislý, Apple, Google ani banky se na něm nepodílely.',priv='Web nemá cookies ani měření návštěvnosti.',other='English',ol='en',part='cast',sub=dict(vypadky='Fotky, hotovost, zásoby',myty='Šest rad ze sítí',telefonaty='Bankéř a policista',zpravy='Kurýr a bazar',stalo='Krádež, únik dat'),checked='Platí pro iPhone s iOS 27. Ověřeno 1. ledna 2027.',min='min',always='Platí vždycky:',nb='Nezávazná laická doporučení.'),
'en':dict(name='Lock it down',title='Lock it down: secure your Google Account, bank and iPhone',desc='Step-by-step guides for ordinary people: Google Account, passwords, bank, scam links, WhatsApp, iPhone and privacy. Start with five steps in 17 minutes.',
 lead='Secure your phone, email and bank here, step by step. And find out what to do if someone scams you.',lead2='You do not need to be good with technology. Start with five steps.',go='See the guides',sos='Scammed?',skip='Skip to content',five='Start here: 17 minutes',cnt='{} of 5 done',keep='Ticked steps stay only in your browser. Times are estimates.',mins=lambda n:f'{n} minute'+'s'*(n!=1),ok='How you know',src='Sources and checks',by='Written and signed by Martin Pošta. This guide is independent. Apple, Google and the banks had no part in it.',priv='This site has no cookies and no visitor tracking.',other='Česky',ol='cs',part='part',sub=dict(vypadky='Photos, cash, supplies',myty='Six tips from social media',telefonaty='Banker and police officer',zpravy='Courier and buyer',stalo='Theft, data leaks'),checked='For iPhones with iOS 27. Checked on 1 January 2027.',min='min',always='Always true:',nb='Non-binding advice from a layperson.')}
IDS=['start','google','hesla','banka','iphone','soukromi','prohlizece','vypadky','myty','telefonaty','zpravy','whatsapp','stalo','zdroje','upozorneni']
IDE=['start','google','passwords','bank','iphone','privacy','browsers','outages','myths','calls','messages','whatsapp','help','sources','disclaimer']
FS=['start','prihlaseni','pristupy','aplikace','zarizeni','ai','platby','lide','stalo','zdroje','upozorneni']
FE=['start','sign-in','access','apps','devices','ai','payments','people','attacked','sources','disclaimer']
# čtyři pohledy: pro jednotlivce a pro firmu, česky a anglicky
V={'cs':dict(lang='cs',md='cs.md',key=IDS,ids=IDS,pre='',url='/',twin='en',other='csf'),
'en':dict(lang='en',md='en.md',key=IDS,ids=IDE,pre='en-',url='/en/',twin='cs',other='enf'),
'csf':dict(lang='cs',md='cs-firma.md',key=FS,ids=FS,pre='firma-',url='/firmy/',twin='enf',other='cs'),
'enf':dict(lang='en',md='en-firma.md',key=FE and FS,ids=FE,pre='business-',url='/en/business/',twin='csf',other='en')}
T['cs'].update(h1='Zamkni si to',tab='Pro tebe',who='Pro koho je průvodce'); T['en'].update(h1='Lock it down',tab='For you',who='Who the guide is for')
T['cs'].update(fb=dict(id='napis',h='Máš nápad nebo jsi našel chybu?',p='Napiš mi, co je nejasné, co nesedí nebo co tu chybí.',warn='Když tě někdo právě podvedl, nepiš sem. Volej do banky a na 158.',msg='Tvoje připomínka',mail='E-mail, jen když chceš odpověď',trap='Tohle pole nech prázdné',send='Odeslat připomínku',
 priv='Nepiš sem hesla, kódy ani čísla karet. Zprávu uvidím já, uloží se u služby Netlify, na které web běží. Až ji vyřídím, smažu ji.',prev='Tohle je náhled, zpráva se neodeslala. Formulář funguje až na webu.',act='/dekuji/',form='pripominky-cesky',foot='Napiš mi připomínku'))
T['en'].update(fb=dict(id='feedback',h='Have an idea or found a mistake?',p='Tell me what is unclear, what is wrong or what is missing.',warn='If someone has just scammed you, do not write here. Call your bank and the police.',msg='Your comment',mail='Email, only if you want a reply',trap='Leave this field empty',send='Send comment',
 priv='Do not write passwords, codes or card numbers here. I will read the message. It is stored with Netlify, the service that runs this site. I will delete it once it is dealt with.',prev='This is a preview, the message was not sent. The form works on the live site.',act='/en/thanks/',form='pripominky-anglicky',foot='Send me a comment'))
T['cs'].update(nw=dict(id='novinky',h='Novinky',p='Nové hrozby a co s nimi udělat. Přehled sestavuje umělá inteligence z uvedených zdrojů.',do='Co udělat:',src='Zdroje:',src1='Zdroj:',go='Otevřít návod',all='Všechny novinky',lead='Nové hrozby a co s nimi udělat.',newer='Novější',older='Starší',page='Strana',of='z',pages='Stránky novinek',title='Novinky: nové hrozby a co s nimi udělat'))
T['en'].update(nw=dict(id='news',h='News',p='New threats and what to do about them. Artificial intelligence compiles this overview from the sources listed.',do='What to do:',src='Sources:',src1='Source:',go='Open the guide',all='All news',lead='New threats and what to do about them.',newer='Newer',older='Older',page='Page',of='of',pages='News pages',title='News: new threats and what to do about them'))
MES='ledna února března dubna května června července srpna září října listopadu prosince'.split(); MON='January February March April May June July August September October November December'.split()
NA=5  # novinek na stránku
NP=[NEWS[k:k+NA] for k in range(0,len(NEWS),NA)]
NU={'cs':'/novinky/','en':'/en/news/'}
nurl=lambda lang,k:NU[lang]+(f'{k}/' if k>1 else '')
def when(n,lang):
    y,m,d=map(int,n['datum'].split('-')); w=f'{d}. {MES[m-1]} {y}' if lang=='cs' else f'{d} {MON[m-1]} {y}'
    return f'<time datetime="{n["datum"]}">{w}</time>'
def slug(n,lang): return lang+'-'+re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',n[lang]['nadpis']).encode('ascii','ignore').decode().lower()).strip('-')
def article(n,lang,home):
    q=T[lang]['nw']; x=n[lang]; z=', '.join(f'<a href="{html.escape(u)}" rel="noopener">{html.escape(a)}</a>' for a,u in n['zdroje'])
    vw=V[lang]; a=home+'#'+(vw['pre'] if not home else '')+vw['ids'][vw['key'].index(n['navod'])]
    return f'<article id="{slug(n,lang)}"><p class="when">{when(n,lang)}</p><h2>{inl(x["nadpis"])}</h2><p>{inl(x["co"])}</p><p><b>{q["do"]}</b> {inl(x["udelej"])} <a href="{a}">{q["go"]}</a></p><p class="from">{q["src"] if len(n["zdroje"])>1 else q["src1"]} {z}</p></article>'
def latest(t,lang,pre,prev):
    q=t['nw']; u='' if prev else NU[lang]
    li=''.join(f'<li>{when(n,lang)}<a href="{u}#{slug(n,lang)}">{inl(n[lang]["nadpis"])}</a></li>' for n in NEWS[:3])
    al=f'<button type="button" data-to="{lang}n1">{q["all"]}</button>' if prev else f'<a href="{u}">{q["all"]}</a>'
    return f'<section class="ch latest" id="{pre}{q["id"]}"><div class="container two"><div class="head"><h2>{q["h"]}</h2><p>{inl(q["lead"])}</p></div><div><ul>{li}</ul><p class="all">{al}</p></div></div></section>\n'
def tabs(cur,lang,prev):
    o=''
    for k,lb,u in((lang,T[lang]['tab'],V[lang]['url']),(lang+'f',T[lang+'f']['tab'],V[lang+'f']['url']),(lang+'n1',T[lang]['nw']['h'],NU[lang])):
        o+=f'<span aria-current="page" tabindex="-1">{lb}</span>' if k==cur else f'<button type="button" data-to="{k}">{lb}</button>' if prev else f'<a href="{u}">{lb}</a>'
    return o
def pager(lang,k,prev):
    N=len(NP); q=T[lang]['nw']
    if N<2: return ''
    def a(i,lb,c='',lab=''): 
        lab=f' aria-label="{lab}"' if lab else ''
        return f'<button type="button" data-to="{lang}n{i}"{c}{lab}>{lb}</button>' if prev else f'<a href="{nurl(lang,i)}"{c}{lab}>{lb}</a>'
    o=a(k-1,q['newer'],' class="step"') if k>1 else ''; last=0
    for i in range(1,N+1):
        if i in(1,N) or abs(i-k)<2:
            if i-last>1: o+='<span class="gap" aria-hidden="true">…</span>'
            o+=f'<span class="now" aria-current="page">{i}</span>' if i==k else a(i,i,'',f'{q["page"]} {i}'); last=i
    if k<N: o+=a(k+1,q['older'],' class="step"')
    return f'<nav class="pages" aria-label="{q["pages"]}">{o}</nav>'
def newspage(lang,k,prev):
    global LANG; LANG=lang; t=T[lang]; q=t['nw']; vw=V[lang]; en='en' if lang=='cs' else 'cs'; home='' if prev else vw['url']; m=f'{lang}n{k}'
    sw=f'<button type="button" data-to="{en}n{k}" lang="{en}">{t["other"]}</button>' if prev else f'<a href="{nurl(en,k)}" hreflang="{en}" lang="{en}">{t["other"]}</a>'
    mark=f'<button type="button" class="mark" data-to="{lang}">{t["name"]}</button>' if prev else f'<a class="mark" href="{home}">{t["name"]}</a>'
    p=vw['pre'] if prev else ''; sos=vw['ids'][vw['key'].index('stalo')]
    return f'''<a class="skip" href="#{m}-obsah">{t['skip']}</a>
<header class="top"><div class="container">{mark}<nav aria-label="{'Hlavní' if lang=='cs' else 'Main'}"><a href="{home}#{p}{sos}">{t['sos']}</a>{sw}</nav></div></header>
<nav class="who" aria-label="{t['who']}"><div class="container">{tabs(lang+'n1' if k==1 else '',lang,prev)}</div></nav>
<main id="{m}-obsah"><section class="ch news"><div class="container two"><div class="head"><h1>{q['h']}</h1><p>{inl(q['p'])}</p>{f'<p>{q["page"]} {k} {q["of"]} {len(NP)}</p>' if len(NP)>1 else ''}</div><div>{''.join(article(n,lang,home) for n in NP[k-1])}{pager(lang,k,prev)}</div></div></section></main>
<footer class="container foot"><strong>Martin Pošta</strong><p>{t["priv"]} <a href="{home}#{p}{t['fb']['id']}">{t['fb']['foot']}</a></p></footer>'''
def ntitle(lang,k): return f'{T[lang]["nw"]["title"]}'+(f', {T[lang]["nw"]["page"].lower()} {k}' if k>1 else '')
T['csf']={**T['cs'],**dict(h1='Zamkni firmu',tab='Pro firmu',title='Zamkni firmu: základní zabezpečení pro menší firmy',desc='Bezpečnost pro menší firmy bez vlastního ajťáka: přihlašování, přístupy, aplikace, AI, falešné platby a co dělat po útoku. Začni pěti kroky.',
 lead='Tady krok za krokem ochráníš menší firmu před podvodníky a hackery. A zjistíš, co dělat po útoku.',lead2='Začni pěti kroky, dva zvládneš ještě dnes.',sos='Napadli nás',five='Začni tady: pět kroků',keep='Odškrtnuté kroky zůstanou jen v tvém prohlížeči.',checked='Ověřeno 1. ledna 2027.',
 sub=dict(prihlaseni='Druhý krok, hesla',pristupy='Odchody, soubory',aplikace='Seznam schválených',zarizeni='Aktualizace, wi-fi',ai='Data, asistenti',platby='Šéf, faktura',lide='Pravidla, školení',stalo='Co udělat hned'))}
T['enf']={**T['en'],**dict(h1='Lock down your business',tab='For business',title='Lock down your business: basic security for small companies',desc='Security for small businesses without an IT person: sign-in, access, apps, AI, fake payments and what to do after an attack. Start with five steps.',
 lead='Protect your small business from hackers and scams, step by step. And see what to do after an attack.',lead2='Start with five steps. You can do two of them today.',sos='Attacked?',five='Start here: five steps',keep='Ticked steps stay only in your browser.',checked='Checked on 1 January 2027.',
 sub=dict(prihlaseni='Second step, passwords',pristupy='Leavers, files',aplikace='Approved list',zarizeni='Updates, wi-fi',ai='Data, assistants',platby='Boss, invoice',lide='Rules, training',stalo='What to do right away'))}
def inl(s):
    s=html.escape(s,quote=False).replace('→','›')  # šipka v písmu není, kreslilo by ji cizí písmo
    s=re.sub(r'\[(.+?)\]\((.+?)\)',r'<a href="\2" rel="noopener">\1</a>',s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    s=re.sub(r'(?<![\w>])([kszvouiaKSZVOUIA]) (?=\S)',r'\1&nbsp;',s) if 0 else s
    if LANG=='en': s=re.sub(r"(?<=\w)'(?=\w)|(?<=s)'(?= )",'’',s)
    if LANG=='cs':
        s=s.replace('Napadli nám firmu, co teď?','<span class="n">Napadli nám</span> firmu, <span class="n">co te<span class="k">ď</span>?</span>').replace('Podvedli mě, co teď?','<span class="n">Podvedli mě,</span> <span class="n">co te<span class="k">ď</span>?</span>')
        s=s.replace('ď ','<span class="k">ď</span> ').replace('ť ','<span class="k">ť</span> ')
        s=re.sub(r'(?<![\w<>/])(?:[kszvouiaKSZVOUIA] )+\w+',r'<span class="n">\g<0></span>',s); s=re.sub(r'(?<![\w<>/.-])(?:e-(?:mail|shop)\w*)',r'<span class="n">\g<0></span>',s); s=re.sub(r'(?<![-\w])158(?!\w)','<a href="tel:158">158</a>',s)
    s=s.replace(' › ',' <span class="s">›</span> ')
    return re.sub(r'\d+ \d{3}( Kč)?|2,13 miliardy|1\. ledna(?= )',r'<span class="n">\g<0></span>',s)
def blocks(ls,ok):
    o=[];i=0
    while i<len(ls):
        l=ls[i]
        if re.match(r'\d+\. ',l) or l.startswith('- '):
            t='ul' if l.startswith('- ') else 'ol';it=[]
            while i<len(ls) and re.match(r'\d+\. |- ',ls[i]): it.append(f'<li><span>{inl(re.sub(r"^(\d+\. |- )","",ls[i]))}</span></li>' if t=='ol' else f'<li>{inl(ls[i][2:])}</li>'); i+=1
            o.append(f'<{t}>'+''.join(it)+f'</{t}>'); continue
        if l.strip(): o.append(f'<p class="ok"><span>{inl(l)}</span></p>' if l.startswith('**'+ok) else f'<p>{inl(l)}</p>')
        i+=1
    return '\n'.join(o)
def split(s,m):
    p=re.split(rf'^{m} (.+)$',s,flags=re.M); return p[0].strip(),list(zip(p[1::2],[x.strip() for x in p[2::2]]))
def page(v,pre='',prev=0):
    global LANG; vw=V[v]; lang=LANG=vw['lang']; t=T[v]; IDS=vw['key']; ids=[pre+x for x in vw['ids']]; firm=v.endswith('f')
    src=open(vw['md']).read()
    if firm: src+='\n'+re.search(r'(?ms)^## (Upozornění|Disclaimer)$.*',open(lang+'.md').read()).group(0)
    parts=re.findall(r'(?m)^# (\d\. .+)\n\n(.+)\n\n(?=## (.+)$)',src); assert len(parts)==2
    src=re.sub(r'(?m)^# \d\. .+\n\n.+\n\n',"",src); top,chs=split(src,'##'); I=dict(zip(IDS,range(len(IDS)))); assert len(chs)==len(IDS)
    P={[h for h,_ in chs].index(f):(n+1,h,d) for n,(h,d,f) in enumerate(parts)}
    steps=re.findall(r'^\d+\. \*\*(.+?) \((.+?)\)\.\*\* (.+)$',chs[0][1],re.M); assert len(steps)==5
    rule=re.search(r'^(.+?): \*\*(.+?)\*\*$|^(.+?)\*\*(.+?)\*\*$',chs[0][1].splitlines()[-1]).group(2); rule=rule[0].upper()+rule[1:]
    wh,wt=re.search(r'^\*\*(.+?):\*\* (.+)$',top,re.M).groups()
    short=[re.split(r'(?<=\.) (?=[A-ZČŘŠŽÚ])',inl(d)) for *_,d in steps]
    pick=[0,0,0,0,0]
    LK={0:'platby',2:'pristupy',3:'prihlaseni',4:'aplikace'} if firm else {1:'iphone',2:'google',3:'banka'}
    link=lambda i:'' if i not in LK else f' <a href="#{ids[I[LK[i]]]}">{"Návod" if lang=="cs" else "Guide"}</a>'
    li=''.join(f'<li><label><input type="checkbox" id="{pre}k{i}"><span><b>{inl(n)}</b><span class="d">{short[i][0]}{link(i)}</span></span><span class="t">{m if firm else m.split()[0]+' '+t["min"]}</span></label></li>' for i,(n,m,d) in enumerate(steps))
    o=f'''<a class="skip" href="#{ids[1]}">{t['skip']}</a>
<header class="top"><div class="container"><a class="mark" href="#{pre}top">{t['name']}</a><nav aria-label="{'Hlavní' if lang=='cs' else 'Main'}"><a href="#{ids[I['stalo']]}">{t['sos']}</a>@@SW@@</nav></div></header>
<nav class="who" aria-label="{t['who']}"><div class="container">@@WHO@@</div></nav>
<main id="{pre}top">
<section class="hero"><div class="say"><h1>{t['h1']}</h1><p class="lead">{inl(t['lead'])}</p><p>{inl(t['lead2'])}</p><div class="why"><h2>{inl(wh)}</h2><p>{inl(wt)}</p></div><div class="acts"><a class="btn" href="#{pre}toc">{t['go']}</a></div><p class="note">{inl(t['checked'])} <a href="#{ids[I['upozorneni']]}">{t['nb']}</a></p></div>
<div class="five field" data-k="{'zamkni-firmu' if firm else 'zamkni-si-to'}" id="{ids[0]}"><div class="count"><h2>{t['five']}</h2><output data-f="{t['cnt']}">{t['cnt'].format(0)}</output></div><ol>{li}</ol><p class="note">{t['keep']}</p><p class="rule"><span>{t['always']}</span> <b>{inl(rule)}</b></p></div></section>
'''
    if not firm: o+=latest(t,lang,pre,prev)
    toc='';body=''
    for k,(h,c) in enumerate(chs[1:I['stalo']],1):
        if k in P:
            n,ph,pd=P[k]; toc+=('</ol></div>' if n>1 else '')+f'<div><h2><a href="#{pre}{t["part"]}-{n}">{inl(ph)}</a></h2><ol>'
            body+=f'<section class="part" id="{pre}{t["part"]}-{n}"><div class="container"><h2>{inl(ph)}</h2><p class="lead">{inl(pd)}</p></div></section>\n'
        intro,gs=split(c,'###')
        tot=sum(int(x) for g,_ in gs for x in re.findall(r'\((\d+) ',g))
        toc+=f'<li><a href="#{ids[k]}"><b>{inl(h)}</b><span>{t["mins"](tot) if tot else t["sub"][IDS[k]]}</span></a></li>'
        ip=blocks(intro.splitlines(),t['ok'])
        if k==I.get('myty'):
            ms=''
            for g,b in gs:
                ps=[x for x in b.splitlines() if x.strip()]
                v,rest=re.match(r'\*\*(.+?)\.\*\* (.+)',ps[0]).groups()
                good=v in('Pravda','True','Nech je zapnutá','Leave it on'); ps[0]=rest
                ms+=f'<article class="myth"><h3>{inl(g)}</h3><p class="v{"" if good else " no"}">{v}</p>{blocks(ps,"~~")}</article>'
            body+=f'<section class="ch" id="{ids[k]}"><div class="container"><div class="wide"><h2>{inl(h)}</h2>{ip}</div><div class="myths">{ms}</div></div></section>\n'; continue
        ds=''
        for n,(g,b) in enumerate(gs):
            m=re.match(r'(.+?) \((.+?)\)$',g); nm,tm=m.groups() if m else (g,'')
            op=' open' if n==0 else ''
            ds+=f'<details{op}><summary><h3>{inl(nm)}</h3>{"<span class=t>"+inl(tm)+"</span>" if tm else ""}</summary><div class="body">{blocks(b.splitlines(),t["ok"])}</div></details>\n'
        body+=f'<section class="ch" id="{ids[k]}"><div class="container two"><div class="head"><h2>{inl(h)}</h2>{ip}</div><div>{ds}</div></div></section>\n'
    o+=f'<section class="toc" id="{pre}toc"><div class="container">{toc}<li><a href="#{ids[I["stalo"]]}"><b>{inl(chs[I["stalo"]][0])}</b><span>{t["sub"]["stalo"]}</span></a></li></ol></div></div></section>\n'+body
    h,c=chs[I['stalo']]; intro,gs=split(c,'###')
    ds=''.join(f'<details{" open" if n==0 else ""}><summary><h3>{inl(g)}</h3></summary><div class="body">{blocks(b.splitlines(),"~~")}</div></details>\n' for n,(g,b) in enumerate(gs))
    o+=f'<section class="alarm" id="{ids[I['stalo']]}"><div class="container two"><div class="head"><h2>{inl(h)}</h2><p class="call">{inl(intro)}</p></div><div>{ds}</div></div></section>\n'
    q=t['fb']; fid=pre+q['id']
    o+=f'''<section class="ch say-it" id="{fid}"><div class="container two"><div class="head"><h2>{inl(q['h'])}</h2><p>{inl(q['p'])}</p><p><b>{inl(q['warn'])}</b></p></div>
<form name="{q['form']}" method="post" action="{q['act']}" @@NF@@><input type="hidden" name="form-name" value="{q['form']}"><input type="hidden" name="stranka" value="{vw['url']}">
<p class="hp"><label for="{pre}past">{q['trap']}</label><input id="{pre}past" name="past" tabindex="-1" autocomplete="off"></p>
<p><label for="{pre}zprava">{inl(q['msg'])}</label><textarea id="{pre}zprava" name="zprava" rows="6" maxlength="3000" required></textarea></p>
<p><label for="{pre}email">{inl(q['mail'])}</label><input id="{pre}email" name="email" type="email" maxlength="200" autocomplete="email"></p>
<p class="priv">{inl(q['priv'])}</p><p><button class="btn" type="submit">{q['send']}</button></p><p class="status" role="status" data-msg="{q['prev']}"></p></form></div></section>
'''
    h,c=chs[I['zdroje']]; c='\n'.join(l for l in c.splitlines())
    o+=f'<section class="src" id="{ids[I['zdroje']]}"><div class="container two"><div class="head"><h2>{t["src"]}</h2></div><div>{blocks(c.splitlines(),"~~")}</div></div></section>\n'
    h,c=chs[I['upozorneni']]
    o+=f'<section class="src legal" id="{ids[I['upozorneni']]}"><div class="container two"><div class="head"><h2>{inl(h)}</h2></div><div>{blocks(c.splitlines(),"~~")}</div></div></section>\n</main>\n<footer class="container foot"><strong>Martin Pošta</strong><p>{t["by"]} {t["priv"]} <a href="#{pre}{t["fb"]["id"]}">{t["fb"]["foot"]}</a></p></footer>'
    return o
JS='''{const N=5,q=[...document.querySelectorAll('.five')];
const clean=v=>Array.from({length:N},(_,i)=>Array.isArray(v)&&v[i]===true);
const load=k=>{try{return clean(JSON.parse(localStorage.getItem(k)))}catch{return clean()}};
const S={};const read=()=>q.forEach(f=>S[f.dataset.k]=load(f.dataset.k));
const draw=()=>q.forEach(f=>{const s=S[f.dataset.k];f.querySelectorAll('input').forEach((c,i)=>c.checked=s[i]);const o=f.querySelector('output');o.textContent=o.dataset.f.replace('{}',s.filter(Boolean).length)});
q.forEach(f=>f.querySelectorAll('input').forEach((c,i)=>c.addEventListener('change',()=>{const k=f.dataset.k;S[k][i]=c.checked;try{localStorage.setItem(k,JSON.stringify(S[k]))}catch{}draw()})));
addEventListener('pageshow',()=>{read();draw()});addEventListener('storage',()=>{read();draw()});read();draw();@@X@@}'''
SWJS='''const TT=@@T@@,L=[...document.querySelectorAll('[data-view]')],show=(v,top,sel)=>{L.forEach(e=>e.hidden=e.dataset.view!==v);document.documentElement.lang=TT[v][0];document.title=TT[v][1];if(top){scrollTo(0,0);document.querySelector('[data-view='+v+'] '+sel).focus({preventScroll:true})}};document.querySelectorAll('[data-to]').forEach(b=>b.addEventListener('click',()=>show(b.dataset.to,1,b.closest('.top')?'.top nav [data-to]':'[aria-current]')));document.querySelectorAll('form[data-preview]').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();const s=f.querySelector('.status');s.textContent=s.dataset.msg}));const jump=()=>{const H=location.hash&&document.getElementById(location.hash.slice(1)),W=H&&H.closest('[data-view]');if(W&&W.hidden){show(W.dataset.view);H.scrollIntoView()}};document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(a&&a.hash===location.hash)setTimeout(jump)});addEventListener('hashchange',jump);jump()'''
R={'latin':'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD','latin-ext':'U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF'}
def faces(inline,base=''):
    o=''
    for fam,s,w in(('Radio Canada','radio-canada',400),('Radio Canada','radio-canada',500),('Radio Canada','radio-canada',700)):
        for u,r in R.items():
            f=f'{s}-{u}-{w}-normal.woff2'
            src='data:font/woff2;base64,'+base64.b64encode(open('fonts/'+f,'rb').read()).decode() if inline else base+'fonts/'+f
            o+=f"@font-face{{font-family:'{fam}';font-weight:{w};font-display:swap;src:url({src}) format('woff2');unicode-range:{r}}}\n"
    return o
STAMP=open('stamp.css').read()
tok=open('tokens.css').read().replace('--color-paper: oklch(97.5% 0.005 90)','--color-paper: oklch(99.6% 0.001 90)').replace('--color-paper-2: oklch(94.2% 0.006 90)','--color-paper-2: oklch(96.3% 0.003 266)').replace('--color-mark: oklch(57% 0.215 29)','--color-mark: oklch(53% 0.21 29); --color-focus-ink: oklch(46% 0.2 266)').replace('-ink: oklch(97.5% 0.005 90)','-ink: oklch(99.6% 0.001 90)')
base=open('base.css').read().split('/* photographs')[0]; base='\n'.join(l for l in base.splitlines() if 'data-slot' not in l)
css=STAMP+tok+base+'\n'+open('page.css').read()
ICON="<link rel=\"icon\" href=\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 8 8'%3E%3Cpath fill='%23C8241B' d='M0 0h8v8H0z'/%3E%3C/svg%3E\">"
def head(v,extra,st,title='',desc=''): 
    t={**T[v],**({'title':title,'desc':desc} if title else {})}; lang=V[v]['lang']; return f'<!DOCTYPE html>\n<html lang="{lang}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{t["title"]}</title>\n<meta name="description" content="{t["desc"]}">\n{extra}{ICON}\n{st}</head>\n<body>\n'
os.makedirs('preview',exist_ok=True); os.makedirs('dist/en',exist_ok=True); os.makedirs('dist/fonts',exist_ok=True)
def fill(v,prev):
    vw=V[v]; tw=vw['twin']; ol=V[tw]['lang']; h=page(v,vw['pre'] if prev else '',prev)
    sw=f'<button type="button" data-to="{tw}" lang="{ol}">{T[v]["other"]}</button>' if prev else f'<a href="{V[tw]["url"]}" hreflang="{ol}" lang="{ol}">{T[v]["other"]}</a>'
    h=h.replace('@@NF@@','data-preview' if prev else 'data-netlify="true" data-netlify-honeypot="past"')
    return h.replace('@@SW@@',sw).replace('@@WHO@@',tabs(v,vw['lang'],prev))
p=head('cs','<meta name="claude:search" content="Bilingual Czech and English step-by-step security guide with one part for individuals and one for small businesses: Google Account, online banking, iPhone, privacy, browsers, myths and what to do after a scam. A white page with a blue five-step checklist, folding guides and a red emergency section.">\n','<style>\n'+css+faces(True)+'</style>\n')
p+=''.join(f'<div data-view="{v}" lang="{V[v]["lang"]}"{"" if v=="cs" else " hidden"}>{fill(v,1)}</div>\n' for v in V)+''.join(f'<div data-view="{l}n{k}" lang="{l}" hidden>{newspage(l,k,1)}</div>\n' for l in NU for k in range(1,len(NP)+1))+f'<script>{JS.replace("@@X@@",SWJS.replace("@@T@@",json.dumps({**{v:[V[v]["lang"],T[v]["title"]] for v in V},**{f"{l}n{k}":[l,ntitle(l,k)] for l in NU for k in range(1,len(NP)+1)}},ensure_ascii=False)))}</script>\n</body>\n</html>'
open('preview/index.html','w').write(p)
open('dist/app.js','w').write(JS.replace('@@X@@',''))
open('dist/style.css','w').write(css+faces(False,'/'))
import shutil
shutil.rmtree('dist/fonts'); os.makedirs('dist/fonts')
for f in os.listdir('fonts'): shutil.copy('fonts/'+f,'dist/fonts/')
for v,vw in V.items():
    d='dist'+vw['url']; os.makedirs(d,exist_ok=True)
    u={vw['lang']:SITE+vw['url'],V[vw['twin']]['lang']:SITE+V[vw['twin']]['url']}
    ex=''.join(f'<link rel="alternate" hreflang="{a}" href="{u[a]}">\n' for a in u)+f'<link rel="canonical" href="{SITE+vw["url"]}">\n<meta property="og:title" content="{T[v]["title"]}">\n<meta property="og:description" content="{T[v]["desc"]}">\n<meta property="og:type" content="website">\n'
    open(d+'index.html','w').write(head(v,ex,'<link rel="stylesheet" href="/style.css">\n')+fill(v,0)+'\n<script src="/app.js"></script>\n</body>\n</html>')
open('dist/_headers','w').write('''/*
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Strict-Transport-Security: max-age=31536000
  Referrer-Policy: same-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  Content-Security-Policy: default-src 'none'; style-src 'self'; font-src 'self'; img-src 'self' data:; script-src 'self'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'
''')


open('dist/404.html','w').write(head('cs','<meta name="robots" content="noindex">\n','<link rel="stylesheet" href="/style.css">\n')+'<main class="container lost"><h1>Tady nic není</h1><p class="lead">Stránka neexistuje. <span lang="en">This page does not exist.</span></p><div class="acts"><a class="btn" href="/">Zamkni si to</a><a class="more" href="/en/" lang="en">Lock it down</a></div></main>\n</body>\n</html>')

# poděkování po odeslání připomínky
for v,h1,p1,bk in(('cs','Díky, zpráva odešla','Přečtu si ji. Když jsi nechal e-mail, můžu ti odpovědět.','Zpátky na průvodce'),('en','Thanks, your message was sent','I will read it. If you left an email, I can reply.','Back to the guide')):
    d='dist'+T[v]['fb']['act']; os.makedirs(d,exist_ok=True)
    open(d+'index.html','w').write(head(v,'<meta name="robots" content="noindex">\n','<link rel="stylesheet" href="/style.css">\n')+f'<main class="container lost"><h1>{h1}</h1><p class="lead">{p1}</p><div class="acts"><a class="btn" href="{V[v]["url"]}">{bk}</a></div></main>\n</body>\n</html>')

# novinky: pět na stránku
for l in NU:
    shutil.rmtree('dist'+NU[l],ignore_errors=True); q=T[l]['nw']
    for k in range(1,len(NP)+1):
        d='dist'+nurl(l,k); os.makedirs(d); e='en' if l=='cs' else 'cs'
        ex=''.join(f'<link rel="alternate" hreflang="{a}" href="{SITE+nurl(a,k)}">\n' for a in(l,e))+f'<link rel="canonical" href="{SITE+nurl(l,k)}">\n<meta property="og:title" content="{ntitle(l,k)}">\n<meta property="og:description" content="{q["p"]}">\n<meta property="og:type" content="website">\n'
        open(d+'index.html','w').write(head(l,ex,'<link rel="stylesheet" href="/style.css">\n',ntitle(l,k),q['p'])+newspage(l,k,0)+'\n</body>\n</html>')
