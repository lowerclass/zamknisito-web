import re,html,os,base64,json,sys,unicodedata
ROOT=os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
SITE=sys.argv[1].rstrip('/') if len(sys.argv)>1 else ''
import novinky
NEWS=json.load(open('novinky.json')); _ch=novinky.zkontroluj(NEWS)
if _ch: sys.exit('Novinky neprošly: '+'; '.join(_ch))
T={
'cs':dict(name='Zamkni si to',title='Zamkni si to: jak zabezpečit Google, banku a iPhone',desc='Návody krok za krokem pro běžné lidi: Google účet, hesla, banka, podvodné odkazy, WhatsApp, iPhone a soukromí. Začni pěti kroky za 17 minut.',
 lead2='Projdi je popořadě. U většiny je odkaz na podrobný návod.',sos='Podvedli mě',skip='Přeskočit na obsah',five='Začni tady: 17 minut',cnt='Hotovo {} z 5',keep='Odškrtnuté kroky zůstanou jen v tvém prohlížeči. Časy jsou odhad.',mins=lambda n:f'{n} '+('minuta' if n==1 else 'minuty' if 1<n<5 else 'minut'),ok='Jak poznáš',src='Zdroje a ověření',autor='Vytvořil <a href="https://www.martinposta.cz" target="_blank" rel="noopener" title="Otevře se v novém okně">Martin Pošta</a>.',by='Průvodce je nezávislý, Apple, Google ani banky se na něm nepodílely.',priv='Web nemá cookies ani měření návštěvnosti.',other='English',ol='en',part='cast',sub=dict(antivirus='Počítač a iPhone',vypadky='Fotky, hotovost, zásoby',myty='Šest rad ze sítí',telefonaty='Bankéř a policista',zpravy='Kurýr a bazar',stalo='Krádež, únik dat'),checked='Platí pro iPhone s iOS 27. Ověřeno 1. ledna 2027.',min='min',always='Platí vždycky:',nb='Nezávazná laická doporučení.'),
'en':dict(name='Lock it down',title='Lock it down: secure your Google Account, bank and iPhone',desc='Step-by-step guides for ordinary people: Google Account, passwords, bank, scam links, WhatsApp, iPhone and privacy. Start with five steps in 17 minutes.',
 lead2='Go through them in order. Most have a link to a detailed guide.',sos='Scammed?',skip='Skip to content',five='Start here: 17 minutes',cnt='{} of 5 done',keep='Ticked steps stay only in your browser. Times are estimates.',mins=lambda n:f'{n} minute'+'s'*(n!=1),ok='How you know',src='Sources and checks',autor='Created by <a href="https://www.martinposta.cz" target="_blank" rel="noopener" title="Opens in a new window">Martin Pošta</a>.',by='This guide is independent. Apple, Google and the banks had no part in it.',priv='This site has no cookies and no visitor tracking.',other='Česky',ol='cs',part='part',sub=dict(antivirus='Computer and iPhone',vypadky='Photos, cash, supplies',myty='Six tips from social media',telefonaty='Banker and police officer',zpravy='Courier and buyer',stalo='Theft, data leaks'),checked='For iPhones with iOS 27. Checked on 1 January 2027.',min='min',always='Always true:',nb='Non-binding advice from a layperson.')}
IDS=['start','google','hesla','banka','iphone','antivirus','soukromi','prohlizece','router','vypadky','myty','telefonaty','zpravy','whatsapp','stalo','zdroje','upozorneni']
IDE=['start','google','passwords','bank','iphone','antivirus','privacy','browsers','router','outages','myths','calls','messages','whatsapp','help','sources','disclaimer']
FS=['start','prihlaseni','pristupy','aplikace','zarizeni','ai','platby','lide','stalo','zdroje','upozorneni']
FE=['start','sign-in','access','apps','devices','ai','payments','people','attacked','sources','disclaimer']
# čtyři pohledy: pro jednotlivce a pro firmu, česky a anglicky
V={'cs':dict(lang='cs',md='cs.md',key=IDS,ids=IDS,pre='',url='/',twin='en',other='csf'),
'en':dict(lang='en',md='en.md',key=IDS,ids=IDE,pre='en-',url='/en/',twin='cs',other='enf'),
'csf':dict(lang='cs',md='cs-firma.md',key=FS,ids=FS,pre='firma-',url='/firmy/',twin='enf',other='cs'),
'enf':dict(lang='en',md='en-firma.md',key=FE and FS,ids=FE,pre='business-',url='/en/business/',twin='csf',other='en')}
T['cs'].update(h1='Zamkni si to',tab='Pro tebe',who='Pro koho je průvodce'); T['en'].update(h1='Lock it down',tab='For you',who='Who the guide is for')
T['cs'].update(fb=dict(id='napis',h='Máš nápad nebo jsi našel chybu?',p='Napiš mi, co je nejasné, co nesedí nebo co tu chybí.',warn='Když tě někdo právě podvedl, nepiš sem. Volej do banky a na 158.',msg='Tvoje připomínka',mail='E-mail, jen když chceš odpověď',trap='Tohle pole nech prázdné',send='Odeslat připomínku',
 priv='Nepiš sem hesla, kódy ani čísla karet. Zprávu uvidím já, uloží se u služby Netlify, na které web běží. Až ji vyřídím, smažu ji.',act='/dekuji/',form='pripominky-cesky',foot='Napiš mi připomínku'))
T['en'].update(fb=dict(id='feedback',h='Have an idea or found a mistake?',p='Tell me what is unclear, what is wrong or what is missing.',warn='If someone has just scammed you, do not write here. Call your bank and the police.',msg='Your comment',mail='Email, only if you want a reply',trap='Leave this field empty',send='Send comment',
 priv='Do not write passwords, codes or card numbers here. I will read the message. It is stored with Netlify, the service that runs this site. I will delete it once it is dealt with.',act='/en/thanks/',form='pripominky-anglicky',foot='Send me a comment'))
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
def article(n,lang):
    q=T[lang]['nw']; x=n[lang]; z=', '.join(f'<a href="{html.escape(u)}" rel="noopener">{html.escape(a)}</a>' for a,u in n['zdroje'])
    a=url(lang,n['navod'])
    return f'<article id="{slug(n,lang)}"><p class="when">{when(n,lang)}</p><h2>{inl(x["nadpis"])}</h2><p>{inl(x["co"])}</p><p><b>{q["do"]}</b> {inl(x["udelej"])} <a href="{a}">{q["go"]}</a></p><p class="from">{q["src"] if len(n["zdroje"])>1 else q["src1"]} {z}</p></article>'
def tabs(cur,lang,sub=0):
    o=''
    for k,lb,u in((lang,T[lang]['tab'],V[lang]['url']),(lang+'f',T[lang+'f']['tab'],V[lang+'f']['url']),(lang+'n1',T[lang]['nw']['h'],NU[lang])):
        o+=f'<span aria-current="page">{lb}</span>' if k==cur and not sub else f'<a href="{u}"{' aria-current="true"' if k==cur else ''}>{lb}</a>'
    return o
def top(v,twin,cur,sub=0,obsah='obsah',pomoc=0):
    """záhlaví: značka, pomoc, druhý jazyk; pod ním o čem web je a hlavní menu"""
    lang=V[v]['lang']; t=T[v]; ol='en' if lang=='cs' else 'cs'
    return f'''<a class="skip" href="#{obsah}">{t['skip']}</a>
<header class="mast"><div class="top"><div class="container"><a class="mark" href="{V[lang]['url']}">{t['name']}</a><nav aria-label="{'Hlavní' if lang=='cs' else 'Main'}"><a class="all" href="{V[v]['url']}#navody">{U4[v]['all']}</a><a class="lng" href="{twin}" hreflang="{ol}" lang="{ol}"><span class="long">{t['other']}</span><span class="short" aria-hidden="true">{'EN' if ol=='en' else 'CZ'}</span></a><a class="sos" href="{url(v,'stalo')}"{' aria-current="page"' if pomoc else ''}>{t['sos']}</a></nav></div></div>
<p class="about{' sub' if sub else ''}"><span class="container">{inl(WEB[lang])}</span></p>
<nav class="who" aria-label="{t['who']}"><div class="container">{tabs(cur,lang,sub)}</div></nav></header>
'''
def foot(v,autor=0):
    lang=V[v]['lang']; t=T[v]
    return f'<footer class="container foot"><p>{t["autor"]+" " if autor else ""}{t["by"]} {t["priv"]}</p><p class="links"><a href="{FBU[lang]}">{t["fb"]["foot"]}</a> <a href="{url(v,"zdroje")}">{"Zdroje a upozornění" if lang=="cs" else "Sources and disclaimer"}</a></p></footer>'
def pager(lang,k):
    N=len(NP); q=T[lang]['nw']
    if N<2: return ''
    def a(i,lb,c='',lab=''):
        lab=f' aria-label="{lab}"' if lab else ''
        return f'<a href="{nurl(lang,i)}"{c}{lab}>{lb}</a>'
    o=a(k-1,q['newer'],' class="step"') if k>1 else ''; last=0
    for i in range(1,N+1):
        if i in(1,N) or abs(i-k)<2:
            if i-last>1: o+='<span class="gap" aria-hidden="true">…</span>'
            o+=f'<span class="now" aria-current="page">{i}</span>' if i==k else a(i,i,'',f'{q["page"]} {i}'); last=i
    if k<N: o+=a(k+1,q['older'],' class="step"')
    return f'<nav class="pages" aria-label="{q["pages"]}">{o}</nav>'
def newspage(lang,k):
    global LANG; LANG=lang; q=T[lang]['nw']; en='en' if lang=='cs' else 'cs'
    return top(lang,nurl(en,k),lang+'n1',k>1)+f'''<main id="obsah"><section class="ch news"><div class="container two"><div class="head"><h1>{q['h']}</h1><p>{inl(q['p'])}</p>{f'<p>{q["page"]} {k} {q["of"]} {len(NP)}</p>' if len(NP)>1 else ''}</div><div>{''.join(article(n,lang) for n in NP[k-1])}{pager(lang,k)}</div></div></section></main>
'''+foot(lang)
def ntitle(lang,k): return f'{T[lang]["nw"]["title"]}'+(f', {T[lang]["nw"]["page"].lower()} {k}' if k>1 else '')
T['csf']={**T['cs'],**dict(h1='Zamkni firmu',tab='Pro firmu',title='Zamkni firmu: základní zabezpečení pro menší firmy',desc='Bezpečnost pro menší firmy bez vlastního ajťáka: přihlašování, přístupy, aplikace, AI, falešné platby a co dělat po útoku. Začni pěti kroky.',
 lead2='Projdi je popořadě. První dva zvládneš ještě dnes.',sos='Napadli nás',five='Začni tady: pět kroků',keep='Odškrtnuté kroky zůstanou jen v tvém prohlížeči.',checked='Ověřeno 1. ledna 2027.',
 sub=dict(prihlaseni='Druhý krok, hesla',pristupy='Odchody, soubory',aplikace='Seznam schválených',zarizeni='Aktualizace, wi-fi',ai='Data, asistenti',platby='Šéf, faktura',lide='Pravidla, školení',stalo='Co udělat hned'))}
T['enf']={**T['en'],**dict(h1='Lock down your business',tab='For business',title='Lock down your business: basic security for small companies',desc='Security for small businesses without an IT person: sign-in, access, apps, AI, fake payments and what to do after an attack. Start with five steps.',
 lead2='Go through them in order. You can do the first two today.',sos='Attacked?',five='Start here: five steps',keep='Ticked steps stay only in your browser.',checked='Checked on 1 January 2027.',
 sub=dict(prihlaseni='Second step, passwords',pristupy='Leavers, files',aplikace='Approved list',zarizeni='Updates, wi-fi',ai='Data, assistants',platby='Boss, invoice',lide='Rules, training',stalo='What to do right away'))}
WEB={'cs':'Srozumitelné návody pro běžné lidi a menší firmy, jak si zabezpečit telefon, účty a peníze a nenaletět podvodníkům.',
'en':'Plain guides for ordinary people and small businesses to securing phones, accounts and money, and avoiding scams.'}
# adresy stránek; co tu není, má adresu podle svého id
SL={'start':('zacni','start'),'vypadky':('zalohy','backups'),'stalo':('podvedli-me','scammed'),'zdroje':('zdroje','sources'),'upozorneni':('zdroje','sources')}
SLF={**SL,'stalo':('napadli-nas','attacked')}
FBU={'cs':'/pripominky/','en':'/en/feedback/'}
def url(v,k):
    vw=V[v]; m=(SLF if v.endswith('f') else SL).get(k); return vw['url']+(m[vw['lang']=='en'] if m else vw['ids'][vw['key'].index(k)])+'/'
GEEK={'router'}  # kapitoly pro pokročilé, v menu i nadpisu mají značku
gk=lambda k:' <span class="gk">geek mode</span>' if k in GEEK else ''
U4=dict(
cs=dict(h='Co potřebuješ?',p='Vyber si, co teď řešíš. Nemusíš rozumět technice.',all='Všechny návody',why='Proč to vzniklo',
 ways=[('start','Chci to nejdůležitější','Pět kroků za 17 minut, které zamknou telefon, e-mail a banku. Odškrtáváš je a vidíš, co ještě zbývá.'),('zpravy','Je tahle zpráva podvod?','Podle čeho poznáš falešnou zprávu, kurýra, kupce z bazaru nebo QR kód a co s nimi udělat.'),('stalo','Někdo mě právě podvedl','Co udělat hned, když jsi poslal peníze, řekl někomu kód, zadal údaje na falešné stránce nebo ti ukradli telefon.')],
 groups=[('Účty a hesla',['google','hesla','whatsapp']),('Telefon a počítač',['iphone','soukromi','prohlizece','antivirus','router']),('Peníze a domácnost',['banka','vypadky']),('Podvody',['telefonaty','zpravy','myty','stalo'])]),
en=dict(h='What do you need?',p='Pick one. You do not need to be good with technology.',all='All guides',why='Why this exists',
 ways=[('start','I want the essentials','Five steps in 17 minutes that lock your phone, email and bank. Tick them off and see what is left.'),('zpravy','Is this message a scam?','How to recognise a fake message, courier, buyer or QR code, and what to do.'),('stalo','I have just been scammed','What to do right away if you sent money, told someone a code or had your phone stolen.')],
 groups=[('Accounts and passwords',['google','hesla','whatsapp']),('Phone and computer',['iphone','soukromi','prohlizece','antivirus','router']),('Money and home',['banka','vypadky']),('Scams',['telefonaty','zpravy','myty','stalo'])]),
csf=dict(h='Co ve firmě řešíš?',p='Návody pro menší firmy, které nemají vlastního ajťáka.',all='Všechny návody',
 ways=[('start','Chceme začít','Pět kroků, které firmu ochrání nejvíc. Dva z nich zvládneš ještě dnes, i bez ajťáka.'),('platby','Je tahle platba v pořádku?','Jak ověřit fakturu s novým číslem účtu nebo naléhavou žádost od šéfa, než peníze odejdou.'),('stalo','Právě nás napadli','Koho zavolat a co udělat hned, když odešly peníze, někdo je ve firemním účtu nebo unikla data.')],
 groups=[('Nastav firmu',['prihlaseni','pristupy','aplikace','zarizeni','ai']),('Podvody a lidé',['platby','lide','stalo'])]),
enf=dict(h='What do you need?',p='For small businesses without an IT person.',all='All guides',
 ways=[('start','We want to start','Five steps that protect your business the most. You can do two of them today.'),('platby','Is this payment genuine?','How to check an invoice with a new account number or an urgent request from the boss.'),('stalo','We have been attacked','Who to call and what to do first if money has left, an account is hacked or data has leaked.')],
 groups=[('Set up your business',['prihlaseni','pristupy','aplikace','zarizeni','ai']),('Scams and people',['platby','lide','stalo'])]))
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
def load(v):
    vw=V[v]; firm=v.endswith('f'); src=open(vw['md']).read()
    if firm: src+='\n'+re.search(r'(?ms)^## (Upozornění|Disclaimer)$.*',open(vw['lang']+'.md').read()).group(0)
    src=re.sub(r'(?m)^# \d\. .+\n\n.+\n\n','',src); topt,chs=split(src,'##'); assert len(chs)==len(vw['key'])
    C=dict(zip(vw['key'],chs)); N={C[k][0]:url(v,k) for k in C if k not in('start','google','banka','zdroje','upozorneni') and len(C[k][0])>11}
    rx=re.compile('('+'|'.join(map(re.escape,sorted(N,key=len,reverse=True)))+r')(?![^\[\n]*\])')
    for k in C: C[k]=(C[k][0],'\n'.join(l if l.startswith('#') else rx.sub(lambda m:f'[{m[0]}]({N[m[0]]})',l) for l in C[k][1].splitlines()))  # zmínka o jiné kapitole je odkaz
    return topt,C
def site(v):
    """vrátí všechny stránky jednoho pohledu: klíč, obsah, titulek, popis"""
    global LANG; vw=V[v]; lang=LANG=vw['lang']; t=T[v]; u=U4[v]; firm=v.endswith('f'); tw=vw['twin']; topt,C=load(v); out={}
    cs=lang=='cs'; order=[k for _,g in u['groups'] for k in g]; grp={k:n for n,g in u['groups'] for k in g}
    mins=lambda k:sum(int(x) for g,_ in split(C[k][1],'###')[1] for x in re.findall(r'\((\d+) ',g))
    note=lambda k:f'{mins(k)} min' if mins(k) else ''
    plain=lambda s:re.sub(r'\[(.+?)\]\(.+?\)|\*\*',lambda m:m[1] or '',s)
    # úvod
    wh,wt=re.search(r'^\*\*(.+?):\*\* (.+)$',topt,re.M).groups()
    ways=''.join(f'<li><a class="{c}" href="{url(v,k)}"><b>{inl(a)}</b><span>{inl(b)}</span></a></li>' for c,(k,a,b) in zip(('blue','ink','red'),u['ways']))
    gr=''.join(f'<section><h3>{inl(n)}</h3><ul>'+''.join(f'<li><a href="{url(v,k)}"><b>{inl(C[k][0])}{gk(k)}</b><span>{note(k)}</span></a></li>' for k in g)+'</ul></section>' for n,g in u['groups'])
    out['']=(top(v,V[tw]['url'],v)+f'''<main id="obsah">
<section class="home container"><h1>{inl(u['h'])}</h1><p class="lead">{inl(u['p'])}</p><ul class="ways">{ways}</ul></section>
<section class="guides container" id="navody"><h2>{inl(u['all'])}</h2><div class="groups n{len(u['groups'])}">{gr}</div></section>
<section class="why container"><h2>{inl(wh)}</h2><div><p>{inl(wt)}</p><p class="note">{inl(t['checked'])} <a href="{url(v,'zdroje')}#upozorneni">{t['nb']}</a></p></div></section>
</main>
'''+foot(v,1),t['title'],t['desc'])
    # pět kroků
    c=C['start'][1]; steps=re.findall(r'^\d+\. \*\*(.+?) \((.+?)\)\.\*\* (.+)$',c,re.M); assert len(steps)==5
    rule=re.search(r'^(.+?): \*\*(.+?)\*\*$|^(.+?)\*\*(.+?)\*\*$',c.splitlines()[-1]).group(2); rule=rule[0].upper()+rule[1:]
    LK={0:('platby',2),2:('pristupy',1),3:('prihlaseni',1),4:('aplikace',2)} if firm else {1:('iphone',1),2:('google',1),3:('banka',1)}
    link=lambda i:'' if i not in LK else f' <a href="{url(v,LK[i][0])}#navod-{LK[i][1]}">{"Návod" if cs else "Guide"}</a>'
    li=''.join(f'<li><label><input type="checkbox" id="k{i}"><span><b>{inl(n)}</b><span class="d">{re.split(r"(?<=[.]) (?=[A-ZČŘŠŽÚ])",inl(d))[0]}{link(i)}</span></span><span class="t">{m if firm else m.split()[0]+" min"}</span></label></li>' for i,(n,m,d) in enumerate(steps))
    out['start']=(top(v,url(tw,'start'),v,1)+f'''<main id="obsah"><section class="hero"><div class="say"><p class="crumb"><a href="{vw['url']}">{inl(u['all'])}</a></p><h1>{inl(t['five'])}</h1><p class="lead">{inl(t['lead2'])}</p><p>{inl(t['keep'])}</p></div>
<div class="five field" data-k="{'zamkni-firmu' if firm else 'zamkni-si-to'}"><div class="count"><h2>{'Pět kroků' if cs else 'Five steps'}</h2><output data-f="{t['cnt']}">{t['cnt'].format(0)}</output></div><ol>{li}</ol><p class="rule"><span>{t['always']}</span> <b>{inl(rule)}</b></p></div></section></main>
'''+foot(v),f"{t['five']} | {t['h1']}",t['lead2']+' '+t['keep'])
    # kapitoly
    for n,k in enumerate(order):
        h,c=C[k]; intro,gs=split(c,'###'); al=k=='stalo'; ok='~~' if al else t['ok']
        side=f'<nav class="side" aria-label="{u["all"]}">'+''.join(f'<p>{inl(gn)}</p><ul>'+''.join(f'<li><a href="{url(v,x)}"{" aria-current=\"page\"" if x==k else ""}>{inl(C[x][0])}{gk(x)}</a></li>' for x in g)+'</ul>' for gn,g in u['groups'])+'</nav>'
        if k=='myty':
            ms=''
            for g,b in gs:
                ps=[x for x in b.splitlines() if x.strip()]; w,rest=re.match(r'\*\*(.+?)\.\*\* (.+)',ps[0]).groups(); ps[0]=rest
                ms+=f'<article class="myth"><h2>{inl(g)}</h2><p class="v{"" if w in("Pravda","True","Nech je zapnutá","Leave it on") else " no"}">{w}</p>{blocks(ps,"~~")}</article>'
            body=f'<div class="myths">{ms}</div>'
        else:
            body='<div class="list">'
            for i,(g,b) in enumerate(gs,1):
                m=re.match(r'(.+?) \((.+?)\)$',g); nm,tm=m.groups() if m else (g,'')
                body+=f'<details id="navod-{i}"{" open" if len(gs)==1 or (al and i==1) else ""}><summary><h2>{inl(nm)}</h2>{"<span class=t>"+inl(tm)+"</span>" if tm else ""}</summary><div class="body">{blocks(b.splitlines(),ok)}</div></details>\n'
            body+='</div>'
        pr,nx=order[n-1] if n else None,order[n+1] if n+1<len(order) else None
        nav=f'<nav class="next" aria-label="{"Další návody" if cs else "More guides"}">'+(f'<a href="{url(v,pr)}" rel="prev"><span>{"Předchozí" if cs else "Previous"}</span><b>{inl(C[pr][0])}{gk(pr)}</b></a>' if pr else '')+(f'<a href="{url(v,nx)}" rel="next"><span>{"Další" if cs else "Next"}</span><b>{inl(C[nx][0])}{gk(nx)}</b></a>' if nx else '')+f'</nav><a class="back" href="{vw["url"]}#navody">{inl(u["all"])}</a>'
        out[k]=(top(v,url(tw,k),v,1,pomoc=al)+f'''<main id="obsah"><div class="chapter{' alarm' if al else ''}"><div class="container cols"><div class="intro"><p class="crumb"><a href="{vw['url']}#navody">{inl(u['all'])}</a> <span aria-hidden="true">›</span> {inl(grp[k])}</p><h1>{inl(h)}{gk(k)}</h1><div class="text">{blocks(intro.splitlines(),ok).replace('<p><b>Geek mode:</b>','<p class="geek"><b>Geek mode:</b>')}</div>{'' if al else side}</div><div class="guide">{body}{'' if al else nav}</div></div></div>{f'<div class="container after">{nav}</div>' if al else ''}</main>
'''+foot(v),f"{h} | {t['h1']}",plain(intro.split('\n')[0])[:200] or t['desc'])
    # zdroje a upozornění
    out['zdroje']=(top(v,url(tw,'zdroje'),v,1)+f'''<main id="obsah"><section class="src"><div class="container two"><div class="head"><h1>{t['src']}</h1></div><div>{blocks(C['zdroje'][1].splitlines(),'~~')}</div></div></section>
<section class="src legal" id="upozorneni"><div class="container two"><div class="head"><h2>{inl(C['upozorneni'][0])}</h2></div><div>{blocks(C['upozorneni'][1].splitlines(),'~~')}</div></div></section></main>
'''+foot(v,1),f"{t['src']} | {t['h1']}",plain(C['zdroje'][1].splitlines()[0])[:200])
    return out
def feedback(lang):
    global LANG; LANG=lang; t=T[lang]; q=t['fb']; ol='en' if lang=='cs' else 'cs'
    return top(lang,FBU[ol],lang,1)+f'''<main id="obsah"><section class="ch say-it"><div class="container two"><div class="head"><h1>{inl(q['h'])}</h1><p>{inl(q['p'])}</p><p><b>{inl(q['warn'])}</b></p></div>
<form name="{q['form']}" method="post" action="{q['act']}" data-netlify="true" data-netlify-honeypot="past"><input type="hidden" name="form-name" value="{q['form']}"><input type="hidden" name="stranka" value="{FBU[lang]}">
<p class="hp"><label for="past">{q['trap']}</label><input id="past" name="past" tabindex="-1" autocomplete="off"></p>
<p><label for="zprava">{inl(q['msg'])}</label><textarea id="zprava" name="zprava" rows="6" maxlength="3000" required></textarea></p>
<p><label for="email">{inl(q['mail'])}</label><input id="email" name="email" type="email" maxlength="200" autocomplete="email"></p>
<p class="priv">{inl(q['priv'])}</p><p><button class="btn" type="submit">{q['send']}</button></p></form></div></section></main>
'''+foot(lang)
JS='''{const N=5,q=[...document.querySelectorAll('.five')];
const clean=v=>Array.from({length:N},(_,i)=>Array.isArray(v)&&v[i]===true);
const load=k=>{try{return clean(JSON.parse(localStorage.getItem(k)))}catch{return clean()}};
const S={};const read=()=>q.forEach(f=>S[f.dataset.k]=load(f.dataset.k));
const draw=()=>q.forEach(f=>{const s=S[f.dataset.k];f.querySelectorAll('input').forEach((c,i)=>c.checked=s[i]);const o=f.querySelector('output');o.textContent=o.dataset.f.replace('{}',s.filter(Boolean).length)});
q.forEach(f=>f.querySelectorAll('input').forEach((c,i)=>c.addEventListener('change',()=>{const k=f.dataset.k;S[k][i]=c.checked;try{localStorage.setItem(k,JSON.stringify(S[k]))}catch{}draw()})));
addEventListener('pageshow',()=>{read();draw()});addEventListener('storage',()=>{read();draw()});read();draw();
const M=@@M@@,go=()=>{const h=decodeURIComponent(location.hash.slice(1)),m=M[location.pathname];if(h&&m&&m[h])return location.replace(m[h]);const d=h&&document.getElementById(h);if(d&&d.tagName==='DETAILS'){d.open=true;d.scrollIntoView()}};addEventListener('hashchange',go);go()}'''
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
import shutil
shutil.rmtree('dist',ignore_errors=True); os.makedirs('dist/fonts')
for f in os.listdir('fonts'): shutil.copy('fonts/'+f,'dist/fonts/')
CSSL='<link rel="stylesheet" href="/style.css">\n'; END='\n<script src="/app.js"></script>\n</body>\n</html>'; MAPA=[]
def put(v,u,twin,body,title,desc):
    ol='en' if V[v]['lang']=='cs' else 'cs'; title,desc=html.escape(title),html.escape(desc); os.makedirs('dist'+u,exist_ok=True); MAPA.append(u)
    ex=f'<link rel="alternate" hreflang="{V[v]["lang"]}" href="{SITE+u}">\n<link rel="alternate" hreflang="{ol}" href="{SITE+twin}">\n<link rel="canonical" href="{SITE+u}">\n<meta property="og:title" content="{title}">\n<meta property="og:description" content="{desc}">\n<meta property="og:type" content="website">\n'
    open('dist'+u+'index.html','w').write(head(v,ex,CSSL,title,desc)+body+END)
STARE={}
for v,vw in V.items():
    for k,(body,ti,de) in site(v).items():
        put(v,url(v,k) if k else vw['url'],url(vw['twin'],k) if k else V[vw['twin']]['url'],body,ti,de)
    # staré odkazy na části jedné dlouhé stránky
    STARE[vw['url']]={i:url(v,k)+('#upozorneni' if k=='upozorneni' else '') for k,i in zip(vw['key'],vw['ids'])}|{T[v]['fb']['id']:FBU[vw['lang']]}
for l,o in(('cs','en'),('en','cs')): put(l,FBU[l],FBU[o],feedback(l),T[l]['fb']['h'],T[l]['fb']['p'])
open('dist/app.js','w').write(JS.replace('@@M@@',json.dumps(STARE,separators=(',',':'))))
open('dist/style.css','w').write(css+faces(False,'/'))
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
    for k in range(1,len(NP)+1): put(l,nurl(l,k),nurl('en' if l=='cs' else 'cs',k),newspage(l,k),ntitle(l,k),T[l]['nw']['p'])

open('dist/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
open('dist/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{SITE+u}</loc></url>\n' for u in MAPA)+'</urlset>\n')
