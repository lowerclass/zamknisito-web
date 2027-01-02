"""Pojistka pro sekci Novinky. Spouští ji build.py, takže špatná novinka web nevydá.
python3 novinky.py          zkontroluje novinky.json
python3 novinky.py zmeny    navíc ověří, že se proti poslední verzi v gitu změnil jen novinky.json a limity vydání"""
import json,re,sys,subprocess,datetime as D
from urllib.parse import urlsplit
URADY={'support.apple.com','nukib.gov.cz','portal.nukib.gov.cz','osveta.nukib.gov.cz','policie.gov.cz','www.policie.cz','www.cnb.cz','www.cisa.gov','security.googleblog.com','blog.google','support.google.com','blog.whatsapp.com'}
MEDIA={'www.iverify.com','thehackernews.com','www.bleepingcomputer.com','www.cbsnews.com','www.reuters.com','www.bbc.com','www.seznamzpravy.cz','www.irozhlas.cz','ct24.ceskatelevize.cz'}
NAVODY={'google','hesla','banka','iphone','antivirus','soukromi','prohlizece','router','vypadky','telefonaty','zpravy','whatsapp','stalo'}
MAX=dict(nadpis=70,co=240,udelej=260)
def zkontroluj(J,dnes=None):
    dnes=dnes or D.date.today(); ch=[]
    def ok(p,t): p or ch.append(t)
    if not isinstance(J,list): return ['soubor není seznam']
    ok(1<=len(J)<=300,'novinek má být 1 až 300'); 
    for i,n in enumerate(J):
        try:
            d=D.date.fromisoformat(n['datum']); ok(d<=dnes,f'{i}: datum je v budoucnosti')
            ok(set(n)=={'datum','navod','cs','en','zdroje'},f'{i}: nečekané pole'); ok(n['navod'] in NAVODY,f'{i}: neznámý návod')
            for l in('cs','en'):
                ok(set(n[l])==set(MAX),f'{i} {l}: nečekané pole')
                for k,m in MAX.items():
                    s=n[l][k]; ok(isinstance(s,str) and 10<=len(s)<=m,f'{i} {l} {k}: délka {len(s)}, povoleno 10 až {m}')
                    ok(not re.search(r'[<>\[\]*`{}|\n—]|https?:|www\.|@',s),f'{i} {l} {k}: odkaz, adresa nebo zakázaný znak v textu')
                    ok(not re.search(r'(?:\d[ -]?){7,}|\b[A-Z]{2}\d{2}[ \d]{8,}',s),f'{i} {l} {k}: dlouhé číslo (telefon nebo účet)')
                    ok(not re.search(r'(?i)\b[a-z0-9-]+\.(?:com|cz|net|org|io|app|info|ru|eu|me|link)\b',s),f'{i} {l} {k}: název webu v textu')
            z=n['zdroje']; h=[urlsplit(u).hostname for _,u in z]
            ok(1<=len(z)<=3,f'{i}: počet zdrojů'); ok(all(urlsplit(u).scheme=='https' for _,u in z),f'{i}: zdroj bez https')
            ok(all(re.fullmatch(r'[\w .,&ČŘŠŽÁÉÍÓÚŮÝčřšžáéíóúůýěňťď-]{2,40}',t) for t,_ in z),f'{i}: název zdroje')
            ok(set(h)<=URADY|MEDIA,f'{i}: zdroj mimo povolený seznam: {set(h)-URADY-MEDIA}')
            ok(bool(set(h)&URADY) or len(set(h))>=2,f'{i}: chybí úřední zdroj nebo dva nezávislé')
        except (KeyError,TypeError,ValueError,AttributeError) as e: ch.append(f'{i}: špatný tvar ({e!r})')
    if not ch:
        ok([n['datum'] for n in J]==sorted((n['datum'] for n in J),reverse=True),'nejnovější má být první')
        ok(all(len({n[l]['nadpis'] for n in J})==len(J) for l in('cs','en')),'dvě stejné novinky')
    return ch
def zmeny(J,stare,soubory,vydani):
    ch=[]
    if set(soubory)-{'novinky.json'}: ch.append(f'změnilo se i něco jiného: {sorted(set(soubory)-{"novinky.json"})}')
    if sum(n not in stare for n in J)>2: ch.append('nejvýš dvě nové nebo upravené novinky najednou')
    if any(n['cs']['nadpis'] not in {m['cs']['nadpis'] for m in J} for n in stare): ch.append('zmizela starší novinka, automat nesmí mazat')
    if vydani>=12: ch.append('za 30 dní už vyšlo 12 aktualizací, další by mohla vyčerpat kredit Netlify')
    return ch
if __name__=='__main__':
    J=json.load(open('novinky.json')); ch=zkontroluj(J)
    if 'zmeny' in sys.argv:
        g=lambda *a:subprocess.run(['git',*a],capture_output=True,text=True,check=True).stdout
        ch+=zmeny(J,json.loads(g('show','HEAD:novinky.json')),[l[3:] for l in g('status','--porcelain','-uall').splitlines()],len(g('log','--since=30 days ago','--format=%h','--','novinky.json').split()))
    print('\n'.join('CHYBA '+c for c in ch) or 'Novinky jsou v pořádku'); sys.exit(bool(ch))
