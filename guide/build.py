"""Construit le guide d'utilisation en PDF, en français, anglais et néerlandais.
Lancer : python3 guide/build.py   (nécessite pandoc et playwright/chromium)
Sources : guide/fr.md, guide/en.md, guide/nl.md ; captures dans guide/img/ (données d'exemple)."""
import os,subprocess,sys,html
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE)
L={
 'fr':dict(out='HomeSoon-guide-utilisation.pdf',titre='Guide d’utilisation',
   sous='Tout ce que fait HomeSoon, écran par écran : SoonAi, ta semaine, tes pièces, ton budget, ton planning et le carnet Ma maison.',
   ver='Version du 12 décembre 2026 · evripro.github.io/homesoon · Les captures utilisent des données d’exemple.'),
 'en':dict(out='HomeSoon-user-guide.pdf',titre='User guide',
   sous='Everything HomeSoon does, screen by screen: SoonAi, your week, your rooms, your budget, your schedule and the My home logbook.',
   ver='Version of 12 December 2026 · evripro.github.io/homesoon · Screenshots use sample data. The app itself is in French for now: on-screen labels are shown in French, with their meaning.'),
 'nl':dict(out='HomeSoon-handleiding.pdf',titre='Handleiding',
   sous='Alles wat HomeSoon doet, scherm per scherm: SoonAi, je week, je kamers, je budget, je planning en het logboek Mijn huis.',
   ver='Versie van 12 december 2026 · evripro.github.io/homesoon · De schermafbeeldingen gebruiken voorbeeldgegevens. De app zelf is voorlopig in het Frans: de schermteksten staan in het Frans, met hun betekenis.'),
}
MASC='<svg class="masc" viewBox="0 0 120 120" aria-hidden="true"><path d="M91 36l9-20" stroke="#5b5f66" stroke-width="3.5" stroke-linecap="round"/><circle cx="101" cy="13" r="4.5" fill="#f59e0b"/><path d="M20 61C20 31 41 15 60 15s40 16 40 46z" fill="#a98144"/><path d="M55 15.4q5-.8 10 0V58H55z" fill="#c9a063"/><path d="M33 56q-2-18 9-30" stroke="#fff" stroke-opacity=".28" stroke-width="5" stroke-linecap="round" fill="none"/><rect x="10" y="56" width="100" height="12" rx="6" fill="#7d5f30"/><rect x="25" y="68" width="70" height="40" rx="15" fill="#23262d" stroke="#7d5f30" stroke-width="3"/><path d="M39 90q7-10 14 0M67 90q7-10 14 0M53 97q7 5 14 0" stroke="#4ade80" stroke-width="4.5" stroke-linecap="round" fill="none"/></svg>'
CSS=open(os.path.join(HERE,'guide.css'),encoding='utf-8').read()
langs=sys.argv[1:] or list(L)
with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ.get('PW_CHROME') or None)
  for lg in langs:
    c=L[lg]
    body=subprocess.run(['pandoc','-f','markdown+pipe_tables+fenced_divs+link_attributes','-t','html5',os.path.join(HERE,lg+'.md')],capture_output=True,text=True,check=True).stdout
    doc=f'''<!DOCTYPE html><html lang="{lg}"><head><meta charset="utf-8"><title>HomeSoon — {html.escape(c["titre"])}</title><style>{CSS}</style></head><body>
<section class="cover"><div class="brand"><img src="../img/icon-192.png" alt=""><b>Home<span>Soon</span></b></div><h1 class="ct">{c["titre"]}</h1><p class="cs">{html.escape(c["sous"])}</p>{MASC}<p class="cv">{html.escape(c["ver"])}</p></section>
{body}</body></html>'''
    src=os.path.join(HERE,f'_{lg}.html');open(src,'w',encoding='utf-8').write(doc)
    pg=b.new_page();pg.goto('file://'+src);pg.wait_for_timeout(300)
    foot=f'<div style="width:100%;text-align:center;font:7px system-ui,sans-serif;color:#777">HomeSoon · {html.escape(c["titre"])} · <span class="pageNumber"></span>/<span class="totalPages"></span></div>'
    pg.pdf(path=os.path.join(ROOT,c['out']),format='A4',print_background=True,display_header_footer=True,header_template='<span></span>',footer_template=foot,margin={'top':'16mm','bottom':'16mm','left':'15mm','right':'15mm'})
    pg.close();os.remove(src);print('ok',c['out'])
  b.close()
