"""Odhad času návodů: klepnutí 6 s, psaní (heslo, kód, e-mail) 25 s, čtení 180 slov/min, plus čekání a rozmýšlení.
Zaokrouhleno nahoru na minuty, nad 8 minut na pětiminutovky."""
import re,math
TAP,TYPE,WPM=6,25,180
# nadpis v cs.md: (klepnutí, psaní, další sekundy, co ty sekundy jsou)
M={
'Zapni dvoufázové ověření':(12,3,120,'stažení a tisk záložních kódů'),
'Vytvoř si přístupový klíč':(6,2,0,''),
'Zkontroluj, jak účet obnovíš':(7,1,15,'kontrola čísla a e-mailu'),
'Vyhoď cizí zařízení a zapomenuté aplikace':(12,1,180,'procházení seznamů, Gmail na počítači'),
'Zapni aplikaci Hesla v iPhonu':(14,0,0,''),
'Vyměň opakovaná a uniklá hesla':(4,0,840,'pět účtů, každý necelé 3 minuty'),
'Začni s Bitwardenem':(20,5,300,'instalace, ověření e-mailu, vymyšlení a zapsání hesla, počítač'),
'Nastav limity podle svých skutečných potřeb':(14,4,30,'rozmýšlení částek; psaní = potvrzení změn'),
'Zapni upozornění na každou platbu':(10,1,0,''),
'Odděl úspory':(10,2,60,'rozmýšlení částky'),
'Zapni Ochranu odcizených zařízení':(16,1,0,''),
'Zamkni účet Apple':(12,0,60,'kontrola čísel, pozvání kontaktu'),
'Změň slabý kód':(4,3,30,'vymyšlení kódu'),
'Nech telefon aktualizovat sám':(6,0,0,''),
'Zapni varování před podvodníky':(4,0,0,''),
'Zamkni aplikaci banky obličejem':(4,0,0,''),
'Zakaž aplikacím sledování':(4,0,0,''),
'Projdi polohu':(14,0,150,'asi 30 aplikací po 5 sekundách'),
'Schovej zprávy na zamčené obrazovce':(4,0,0,''),
'Zkontroluj mikrofon, kameru a fotky':(9,0,90,'tři seznamy po 30 sekundách'),
'Omez, co o tobě ví Apple':(26,1,0,''),
'Skryj, že čteš e-maily':(5,0,0,''),
'Pro pokročilé: Pokročilá ochrana dat':(10,3,360,'klíč pro obnovení, kontrola ostatních zařízení; bez aktualizací'),
'Nastav Safari':(8,0,0,''),
'Přejdi na Brave':(12,0,60,'stažení aplikace'),
'Zamkni WhatsApp':(6,4,0,''),
'Zkontroluj, kdo čte tvůj WhatsApp':(4,0,15,'kontrola seznamu'),
}
def calc(md):
    o={}
    for h,b in re.findall(r'(?ms)^### (.+?)\n(.*?)(?=^#|\Z)',md):
        m=re.match(r'(.+?) \((\d+) minut',h); n=m.group(1) if m else re.sub(r' \(.+\)$','',h)
        if n not in M: 
            assert not m,f'čas bez výpočtu: {n}'; continue
        w=len(re.sub(r'\]\(.+?\)','',b).split()); t,y,x,_=M[n]
        s=t*TAP+y*TYPE+x+w/WPM*60; c=math.ceil(s/60-.1); o[n]=(int(m.group(2)) if m else None,c if c<9 else math.ceil(c/5)*5,round(s))
    return o
if __name__=='__main__':
    for n,(a,b,s) in calc(open('cs.md').read()).items(): print(f'{"" if a==b else ">>"}\t{a}\t{b}\t{s}s\t{n}')
