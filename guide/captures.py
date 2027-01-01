#!/usr/bin/env python3
"""Refait les captures du site (img/) et du guide (guide/img/) à partir de données d'exemple.

    python3 guide/captures.py /chemin/vers/App-travaux-Maison [nom de capture…]

L'app est copiée dans un dossier temporaire et branchée sur sa fausse base (tests/fake.js) : rien n'est lu en ligne.
Sans nom, toutes les captures sont refaites. Dépendances : Playwright, Pillow ; PW_CHROME=/chemin/vers/chromium si besoin.
"""
import io, json, os, re, shutil, sys, tempfile
from pathlib import Path
from urllib.parse import quote

from PIL import Image
from playwright.sync_api import sync_playwright

RACINE = Path(__file__).resolve().parent.parent
MAINTENANT = '2026-12-05T10:00:00'
VOULUES = sys.argv[2:]


# ---------- Images dessinées, à la place de vraies photos ----------
def svg(corps):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="800" height="600" viewBox="0 0 80 60" '
            'preserveAspectRatio="xMidYMid slice">' + corps + '</svg>')


def carreaux(pas, haut, trait, ep):
    lignes = ''.join(f'M{x} 0V{haut}' for x in range(0, 81, pas)) + ''.join(f'M0 {y}H80' for y in range(0, haut + 1, pas))
    return f'<path d="{lignes}" stroke="{trait}" stroke-width="{ep}" fill="none"/>'


AVANT = svg('<path fill="#b9a58c" d="M0 0h80v60H0z"/><path fill="#c9b9a0" d="M0 0h80v26H0z"/>' + carreaux(8, 26, '#a18c70', .7) +
            '<path fill="#8d7a63" d="M0 47h80v13H0z"/><path d="M27 60V20M33 60V20" stroke="#b5532f" stroke-width="2" fill="none"/>'
            '<path d="M33 20h12" stroke="#3b6ea8" stroke-width="2" fill="none"/><path fill="#a08b72" d="M52 27l9-3 6 7-4 9-10-2z"/>'
            '<ellipse cx="60" cy="53" rx="7" ry="2" fill="#5d4f3f"/>')
APRES = svg('<path fill="#f1ece3" d="M0 0h80v60H0z"/>' + carreaux(10, 48, '#d9d0c2', .5) +
            '<path fill="#d5c7b2" d="M0 48h80v12H0z"/><path fill="#fff" d="M8 47h40v3H8z"/>'
            '<path d="M22 40V12h9" stroke="#5a6068" stroke-width="1.4" fill="none"/><path fill="#5a6068" d="M27 12h9l1.500 2h-12z"/>'
            '<path fill="#cfe0e6" opacity=".55" d="M44 8h8v40h-8z"/><path fill="#8b5a3a" d="M58 34h17v9H58z"/>'
            '<path fill="#fff" d="M57 31h19v3H57z"/><circle cx="66.500" cy="19" r="7" fill="#dfe9ec" stroke="#5a6068" stroke-width=".8"/>')
FISSURE = svg('<path fill="#dcd5c9" d="M0 0h80v60H0z"/><path fill="#c9bfb0" d="M0 54h80v6H0z"/>'
              '<path d="M42 0l-3 8 4 7-5 9 3 8-4 9 3 6-2 7" stroke="#6b6157" stroke-width=".9" fill="none"/>'
              '<path d="M38 24l-6 5M41 32l5 4" stroke="#8a7f73" stroke-width=".5" fill="none"/>')

# ---------- Données d'exemple ----------
def tache(id, titre, cat, ordre, fait_le, **plus):
    return {'collection': 'tasks', 'id': id, 'data': {
        'projet': 'p3', 'piece': 'Salle de bain', 'pieceOrdre': 1, 'titre': titre, 'cat': cat, 'min': 0, 'max': 0,
        'qui': '', 'ordre': ordre, 'fait': True, 'faitLe': fait_le, **plus}}


CARNET = [
    {'collection': 'projets', 'id': 'p3', 'data': {'nom': 'Salle de bain 2025', 'ordre': 3, 'archive': True}},
    tache('sb1', 'Carrelage mural', 'Carrelage', 1, '2025-03-10', qui='Léa', min=8, max=8,
          photos=[{'p': 'avant', 'd': '2025-02-01'}, {'p': 'apres', 'd': '2025-03-12'}]),
    tache('sb5', 'Poser la douche à l’italienne', 'Plomberie', 1.5, '2025-03-05', qui='Tom', min=10, max=10),
    tache('sb2', 'Arrivées et évacuations', 'Plomberie', 2, '2025-02-15', art=True, artNom='Plomberie Dupont',
          artTel='0470 12 34 56', pe=1250, gar='2027-02-15'),
    tache('sb3', 'Mitigeur douche', 'Achat', 3, '2025-02-20', sa='recu', mag='Hubo', pe=189, ref='Grohe 26', gar='2026-12-20'),
    tache('sb4', 'Carrelage Marazzi', 'Achat', 4, '2025-02-25', sa='recu', mag='Brico', pe=412, ref='M7XK'),
]
PLAN_SDB = [
    {'op': 'ajouter_tache', 'piece': 'Salle de bain', 'titre': 'Démonter l’ancienne salle de bain', 'min': 10, 'max': 14,
     'pourquoi': 'On repart sur une base saine.'},
    {'op': 'ajouter_tache', 'piece': 'Salle de bain', 'titre': 'Revoir la plomberie', 'min': 6, 'max': 8,
     'fournitures': [{'titre': 'Tuyaux et raccords', 'prix': 60}], 'pourquoi': 'Avant de fermer les murs.'},
    {'op': 'ajouter_tache', 'piece': 'Salle de bain', 'titre': 'Étanchéité de la douche', 'min': 3, 'max': 4,
     'fournitures': [{'titre': 'Kit d’étanchéité', 'prix': 110}], 'pourquoi': 'Indispensable sous le carrelage.'},
    {'op': 'ajouter_tache', 'piece': 'Salle de bain', 'titre': 'Carrelage', 'min': 16, 'max': 20, 'qui': 'Un artisan',
     'fournitures': [{'titre': 'Carrelage 12 m²', 'prix': 300}]},
]
# Une façade à peindre un jour de pluie (prévisions inventées, jamais Open-Meteo)
FOYER = {'collection': 'reglages', 'id': 'maison', 'data': {'chantier': 'p1', 'foyer': {
    'cp': '5000', 'occ': 'proprio', 'an': 'a1960', 'rev': 2}}}
JOURS_DE_PLUIE = ('2026-12-05', '2026-12-06')


def travail(id, piece, ordre_piece, titre, cat, ordre, heures, **plus):
    return {'collection': 'tasks', 'id': id, 'data': {
        'projet': 'p1', 'piece': piece, 'pieceOrdre': ordre_piece, 'titre': titre, 'cat': cat, 'min': heures, 'max': heures,
        'qui': '', 'ordre': ordre, 'fait': False, **plus}}


DEHORS = [FOYER, travail('se1', 'Façade', 0, 'Peindre la façade', 'Peinture', 1, 4, qui='Léa')]
ISOLATION = [FOYER, travail('is1', 'Grenier', 4, 'Isoler la toiture', 'Isolation', 1, 18, art=True, pe=8000)]
DEVIS = [('Toitures Martin', 7900, '2026-12-03', '', 'Isolant 18 cm. Évacuation des déchets non comprise.'),
         ('Toiture Lambert', 8400, '2026-12-01', '0470 00 00 00', 'Isolant 24 cm, évacuation et finition comprises.'),
         ('Isol Plus', 9150, '2026-11-20', '', 'Isolant 24 cm, échafaudage compris.')]
# Le devis lu par SoonAi : une page blanche, et une réponse écrite d'avance (jamais le vrai SoonAi)
DEVIS_LU = {'devis': True, 'artisan': 'Toiture Lambert', 'tel': '0470 00 00 00', 'prix_tvac': 8400, 'date': '2026-12-01',
            'valable_jusqu_au': '2026-12-31', 'compris': 'Isolant 24 cm, évacuation et finition comprises.',
            'travail': 'Isoler la toiture', 'attention': ['Acompte de 40 % à la commande', 'Aucun délai de chantier indiqué'],
            'rappel': ''}
CONSEIL = ('Commence par « Poncer le parquet » : c’est le plus salissant, et ça débloque les appuis de fenêtre et le mobilier '
           'du salon.')
ENTRETIENS = [
    travail('en1', 'Buanderie', 5, 'Installer la chaudière', 'Plomberie', 1, 0, art=True, artNom='Chauffage Lambert',
            fait=True, faitLe='2025-09-15'),
    travail('en2', 'Façade', 6, 'Poser les gouttières', 'Menuiserie', 1, 4, qui='Tom', fait=True, faitLe='2025-12-20'),
    travail('en3', 'Buanderie', 5, 'Adoucisseur', 'Achat', 2, 0, sa='recu', fait=True, faitLe='2026-11-10', pe=600),
    travail('en4', 'Buanderie', 5, 'Radiateurs', 'Achat', 3, 0, sa='recu', fait=True, faitLe='2026-10-10', pe=900)]
# Un seul chantier, à trois moments : la date de fin se recale d'après le travail vraiment fait.
HEURES = {'collection': 'reglages', 'id': 'dispo', 'data': {'exc': [], 'personnes': [
    {'nom': 'Léa', 'h': [1, 1, 1, 1, 1, 4, 4]}, {'nom': 'Tom', 'h': [1, 1, 1, 1, 1, 5, 5]}]}}
TRAVAUX = [
    ('Salon', 'Enlever l’ancien parquet', 'Démolition', 12), ('Salon', 'Enduire les murs', 'Plâtrerie', 24),
    ('Salon', 'Poser le parquet', 'Sols', 22), ('Salon', 'Peindre les murs et le plafond', 'Peinture', 20),
    ('Chambre', 'Arracher le papier peint', 'Démolition', 10), ('Chambre', 'Isoler et plaquer les murs', 'Isolation', 30),
    ('Chambre', 'Poser le parquet', 'Sols', 16), ('Chambre', 'Peindre la chambre', 'Peinture', 16),
    ('Cuisine', 'Démonter l’ancienne cuisine', 'Démolition', 12), ('Cuisine', 'Refaire l’enduit', 'Plâtrerie', 18),
    ('Cuisine', 'Carreler le sol', 'Carrelage', 24), ('Cuisine', 'Monter les meubles', 'Menuiserie', 26),
    ('Cuisine', 'Joints et finitions', 'Finitions', 10),
]
# (date de la capture, {numéro de la tâche: jour où elle a été faite})
FAITS_LENT = {0: '2026-12-13', 4: '2026-12-20', 8: '2026-12-23', 1: '2026-12-30', 9: '2027-01-06'}
FAITS_VITE = {**FAITS_LENT, 5: '2027-01-16', 10: '2027-01-23', 2: '2027-01-27', 3: '2027-01-31', 6: '2027-02-04'}
MOMENTS = {'depart': ('2026-12-05', {}), 'recul': ('2027-01-09', FAITS_LENT), 'avance': ('2027-02-06', FAITS_VITE)}


def chantier(faits):
    pieces = list(dict.fromkeys(t[0] for t in TRAVAUX))
    return [{'collection': 'projets', 'id': 'p1', 'data': {'nom': 'Maison', 'ordre': 1, 'archive': False}}, HEURES] + [
        {'collection': 'tasks', 'id': f'd{i}', 'data': {
            'projet': 'p1', 'piece': piece, 'pieceOrdre': pieces.index(piece) + 1, 'titre': titre, 'cat': cat, 'min': h,
            'max': h, 'qui': '', 'ordre': i, 'fait': i in faits, **({'faitLe': faits[i]} if i in faits else {})}}
        for i, (piece, titre, cat, h) in enumerate(TRAVAUX)]


RENOMMER = {'Alex': 'Léa', 'Noa': 'Tom', 'alex@exemple.be': 'lea@exemple.be', 'Vieux 1': 'Ancien carrelage',
            'Vieux 2': 'Lessiver les murs', 'Vieux 3': 'Enduire les murs'}


def preparer(app, dossier):
    """Copie de l'app, branchée sur la fausse base, avec les noms et les images d'exemple. Renvoie son adresse."""
    shutil.copytree(app, dossier, ignore=shutil.ignore_patterns('.git', 'node_modules', 'test', 'android'))
    faux = dossier / 'tests' / 'fake.js'
    texte = faux.read_text(encoding='utf-8')
    for ancien, nouveau in RENOMMER.items():
        texte = texte.replace(ancien, nouveau)
    images = {'avant': 'data:image/svg+xml,' + quote(AVANT), 'apres': 'data:image/svg+xml,' + quote(APRES)}
    texte, n = re.subn(r"signedUrl:'[^']*'", lambda _: 'signedUrl:(' + json.dumps(images) + ')[p]', texte)
    assert n == 1, 'tests/fake.js a changé : createSignedUrls introuvable'
    faux.write_text(texte, encoding='utf-8')
    page = dossier / 'index.html'
    html, n = re.subn(r'assets/vendor/supabase-js-[\d.]+\.js', 'tests/fake.js', page.read_text(encoding='utf-8'))
    assert n, 'index.html a changé : supabase-js introuvable'
    page.write_text(html, encoding='utf-8')
    return page.as_uri()


class Captures:
    def __init__(self, nav, adresse):
        self.nav, self.adresse, self.erreurs, self.refaites = nav, adresse, [], 0

    def ouvrir(self, ecran, w=390, h=844, jour=None, plus=()):
        tel = w < 600
        ctx = self.nav.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1.5, locale='fr-BE',
                                   color_scheme='light', reduced_motion='reduce', has_touch=tel, is_mobile=tel)
        pg = ctx.new_page()
        pg.set_default_timeout(5000)
        pg.clock.install(time=f'{jour}T10:00:00' if jour else MAINTENANT)
        pg.on('pageerror', lambda e: self.erreurs.append(f'{ecran} : {e}'))
        pg.add_init_script("window.FAKE_FOYER={foyer_id:'f-1',role:'proprio'};window.FAKE_EXTRA=" + json.dumps(CARNET + list(plus)))
        pg.route('https://api.open-meteo.com/**', meteo)
        pg.goto(self.adresse + '#' + ecran)
        pg.wait_for_timeout(700)
        pg.evaluate('scrollTo(0,0)')
        return pg

    def ouvrir_chantier(self, moment):
        """Ma semaine du chantier d'exemple TRAVAUX, à l'un des MOMENTS."""
        jour, faits = MOMENTS[moment]
        pg = self.ouvrir('bord', jour=jour)
        pg.evaluate('d=>{DATA.splice(0,DATA.length,...d);return loadAll()}', chantier(faits))
        pg.wait_for_timeout(500)
        return pg

    def garder(self, pg, *noms, clip=None, sel=None):
        """Enregistre l'écran, une zone (clip) ou un élément (sel) ; .webp pour le site, .jpg pour le guide."""
        pg.wait_for_timeout(400)
        if sel:
            brut = pg.locator(sel).first.screenshot()
        else:
            brut = pg.screenshot(clip=clip) if clip else pg.screenshot()
        im = Image.open(io.BytesIO(brut)).convert('RGB')
        for nom in noms:
            if nom.endswith('.webp'):
                im.save(RACINE / 'img' / nom, quality=88, method=6)
            else:
                im.save(RACINE / 'guide' / 'img' / nom, quality=88)
            self.refaites += 1
            print(f'{nom} {im.width}×{im.height}')


def meteo(route):
    """Répond à la place d'Open-Meteo : rien ne part en ligne."""
    jours = [f'2026-12-{5 + i:02d}' for i in range(10)]
    pluie = [j in JOURS_DE_PLUIE for j in jours]
    route.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps(
        {'daily': {'time': jours, 'precipitation_sum': [6 if p else 0.2 for p in pluie],
                   'precipitation_probability_max': [80 if p else 15 for p in pluie]}}))


def cadrer(pg, sel, marge=70):
    pg.evaluate("([s,m])=>scrollTo(0,document.querySelector(s).getBoundingClientRect().top+scrollY-m)", [sel, marge])


def repondre(pg, texte, propositions=()):
    pg.evaluate('r=>{window.FAKE_ASSIST=()=>r}', {'texte': texte, 'propositions': list(propositions)})


# ---------- Téléphone ----------
def tel_chantiers(c):
    c.garder(c.ouvrir('accueil'), 'tel-chantiers.webp')


def tel_soonai(c):
    pg = c.ouvrir('soonai')
    c.garder(pg, 'tel-soonai-accueil.webp', 'tel-soonai-accueil.jpg')
    repondre(pg, 'Voici un plan en 4 tâches, dans l’ordre. Je te propose aussi ce qu’il faut acheter.', PLAN_SDB)
    pg.fill('#soIn', 'Refaire la salle de bain')
    pg.press('#soIn', 'Enter')
    pg.wait_for_timeout(900)
    pg.evaluate('scrollTo(0,0)')
    c.garder(pg, 'tel-soonai-propositions.webp', 'tel-soonai-propositions.jpg')
    pg.evaluate('scrollTo(0,document.body.scrollHeight)')
    c.garder(pg, 'tel-soonai-garder.jpg')


def tel_soonai_ecran(c):
    pg = c.ouvrir('soonai')
    repondre(pg, 'La cuisine avance bien ! Il reste à Poser les plinthes (1 h).')
    pg.fill('#soIn', 'Où en est la cuisine ?')
    pg.press('#soIn', 'Enter')
    pg.wait_for_timeout(1500)
    c.garder(pg, 'tel-soonai-ecran.webp')


def tel_soonai_photo(c):
    pg = c.ouvrir('taches')
    repondre(pg, 'Je vois une fissure fine qui traverse tout le mur. Avant de reboucher, fais-la regarder par un pro : '
                 'ça peut venir d’un tassement.',
             [{'op': 'ajouter_tache', 'piece': 'Salon', 'titre': 'Faire vérifier la fissure du mur', 'min': 1, 'max': 1,
               'pourquoi': 'Fissure sur toute la hauteur'}])
    pg.click('#aiBtn')
    pg.set_input_files('#aiPh', files=[{'name': 'mur.svg', 'mimeType': 'image/svg+xml', 'buffer': FISSURE.encode()}])
    pg.wait_for_timeout(700)
    pg.fill('#aiIn', 'C’est grave ?')
    pg.click('#aiFrm .pri')
    pg.wait_for_timeout(900)
    c.garder(pg, 'tel-soonai-photo.webp', 'tel-soonai-photo.jpg')


def tel_semaine(c):
    pg = c.ouvrir('bord')
    c.garder(pg, 'tel-semaine.jpg')
    pg.evaluate("""t=>{window.FAKE_ASSIST=b=>({texte:JSON.stringify({conseil:t,
        taches:[b.contexte.pret.find(x=>x.titre==='Poncer le parquet').id]}),propositions:[]});
        localStorage.removeItem('hs_conseil_'+cur);coCsRate.clear();render()}""", CONSEIL)
    pg.wait_for_selector('.cocs')
    c.garder(pg, 'tel-semaine.webp')
    pg.locator('#coOub [data-acmd]').first.click()  # Ma semaine, version coach : « N'oublie pas »
    c.garder(pg, 'tel-commande.webp')


def tel_date(c):
    """La promesse du haut du site : les heures de chacun, puis la date de fin qui se recale."""
    for moment in MOMENTS:
        pg = c.ouvrir_chantier(moment)
        pg.evaluate("location.hash='planning'")  # la date précise est dans le planning, Ma semaine la donne en gros
        pg.wait_for_timeout(500)
        flottants = pg.add_style_tag(content='#tabs,#aiBtn,#addBtn{visibility:hidden!important}')
        c.garder(pg, f'date-{moment}.webp', sel='#coPlanT .bcard')
        flottants.evaluate('e=>e.remove()')
        if moment == 'depart':
            pg.evaluate('openHomies()')
            pg.wait_for_timeout(300)
            pg.evaluate('document.activeElement.blur()')
            c.garder(pg, 'tel-heures.webp')
        if moment == 'recul':
            pg.evaluate('scrollTo(0,0)')
            c.garder(pg, 'tel-date.webp')


def tel_pluie(c):
    pg = c.ouvrir('bord', plus=DEHORS)
    pg.wait_for_selector('#wPluie h2')
    cadrer(pg, '#wPluie')
    c.garder(pg, 'tel-pluie.webp')


def tel_devis_aides(c):
    pg = c.ouvrir('taches', plus=ISOLATION)
    pg.evaluate("openDlg('is1')")
    for nom, prix, date, tel, note in DEVIS:
        pg.click('#fDevis [data-dvnew]')
        for champ, valeur in (('N', nom), ('P', str(prix)), ('D', date), ('Tel', tel), ('Note', note)):
            pg.fill('#dv' + champ, valeur)
        pg.click('#dvFrm .pri')
        pg.wait_for_timeout(250)
    pg.click('#fDevis .dvc:nth-child(2) [data-dvok]')
    pg.evaluate("document.querySelector('#toast').style.display='none'")
    for sel, nom in (('#fDevis', 'tel-devis.webp'), ('#fPrm', 'tel-aides.webp')):
        pg.evaluate("s=>{document.activeElement.blur();const d=document.querySelector('#dlg');"
                    "d.scrollTop+=document.querySelector(s).getBoundingClientRect().top-d.getBoundingClientRect().top-64}", sel)
        c.garder(pg, nom)


def tel_devis_lu(c):
    pg = c.ouvrir('taches', plus=ISOLATION)
    repondre(pg, json.dumps(DEVIS_LU))
    pg.evaluate("openDlg('is1')")
    papier = io.BytesIO()
    Image.new('RGB', (1240, 1754), 'white').save(papier, 'JPEG')
    pg.evaluate("dpPour='is1'")  # comme le bouton « Lire un devis » de la fiche
    pg.set_input_files('#dpIn', files=[{'name': 'devis.jpg', 'mimeType': 'image/jpeg', 'buffer': papier.getvalue()}])
    pg.wait_for_selector('#dpAt li')
    pg.evaluate("document.activeElement.blur();document.querySelector('#dpDlg').scrollTop=0")
    c.garder(pg, 'tel-devis-lu.webp')


def tel_entretiens(c):
    pg = c.ouvrir('maison', plus=ENTRETIENS)
    pg.click('[data-mtab="ent"]')
    for _ in range(3):
        pg.locator('[data-entsuiv]').first.click()
        pg.wait_for_timeout(300)
    pg.evaluate("document.querySelector('#toast').style.display='none';scrollTo(0,0)")
    c.garder(pg, 'tel-entretiens.webp')


def tel_pieces(c):
    pg = c.ouvrir('taches')
    c.garder(pg, 'tel-pieces.webp')
    pg.click('[data-piece="Salon"]')
    pg.click('.pmes [data-plan]')
    pg.click('#plFormes [data-f="l"]')
    for i, v in enumerate(['6', '5', '2.2', '1.8']):
        pg.fill(f'[data-d="{i}"]', v)
    pg.locator('.plhit[data-w="0"]').click(force=True)
    pg.click('[data-padd="f"]')
    pg.locator('.plhit[data-w="0"]').click(force=True)
    pg.wait_for_timeout(200)
    pg.evaluate("document.activeElement.blur();document.querySelector('#plDessin').scrollIntoView({block:'start'})")
    c.garder(pg, 'tel-plan.webp')
    pg.click('#plSave')
    pg.wait_for_timeout(4500)
    pg.evaluate("document.getElementById('addBtn').click()")
    pg.fill('#fTitre', 'Peindre les murs')
    pg.wait_for_timeout(500)
    pg.evaluate("document.activeElement.blur();document.querySelector('#dlg').scrollTop=0")
    c.garder(pg, 'tel-tache.webp')


def tel_budget(c):
    c.garder(c.ouvrir('achats'), 'tel-budget.webp')


def tel_maison(c):
    pg = c.ouvrir('maison')
    pg.click('.mcard:has-text("Salle de bain")')
    pg.wait_for_timeout(500)
    c.garder(pg, 'tel-maison.webp', 'tel-maison.jpg')


# ---------- Ordinateur ----------
def pc_accueil(c):
    c.garder(c.ouvrir('accueil', 1200, 942), 'accueil.jpg')


def pc_semaine(c):
    c.garder(c.ouvrir('bord', 1200, 612), 'semaine.jpg')
    pg = c.ouvrir('bord', 1200, 1400)
    c.garder(pg, 'barre.jpg', clip={'x': 0, 'y': 0, 'width': 1200, 'height': 58})
    pg.evaluate("document.querySelectorAll('#vBord details').forEach(d=>d.open=true);document.querySelector('#aiBtn').style.visibility='hidden'")
    # Ma semaine, version coach : « N'oublie pas » (achats) et « Bientôt » remplacent « Achats à prévoir » et « À surveiller »
    c.garder(pg, 'achats-prevoir.jpg', sel='#coOub')
    c.garder(pg, 'surveiller.jpg', sel='#coBie')
    pg = c.ouvrir('planning', 1200, 1400)
    pg.evaluate("document.querySelector('#aiBtn').style.visibility='hidden'")
    r = pg.locator('#pCard').bounding_box()
    c.garder(pg, 'planning.jpg', 'pc-planning.webp', clip={'x': r['x'], 'y': r['y'], 'width': r['width'], 'height': min(r['height'], 556)})


def pc_pieces(c):
    pg = c.ouvrir('taches', 1200, 900)
    pg.evaluate("document.querySelector('#aiBtn').style.visibility='hidden'")
    b = pg.locator('.pcard').last.bounding_box()
    c.garder(pg, 'pieces.jpg', clip={'x': 0, 'y': 58, 'width': 1200, 'height': b['y'] + b['height'] + 24 - 58})
    pg.click('.pcard[data-piece="Cuisine"]')
    pg.wait_for_timeout(300)
    pg.locator('#list .tt:has-text("Poser les plinthes")').first.click()
    pg.wait_for_timeout(400)
    pg.evaluate('document.activeElement.blur()')
    c.garder(pg, 'fiche.jpg', sel='#dlg')
    pg = c.ouvrir('taches', 1200, 760)
    pg.click('.pcard[data-piece="Cuisine"]')
    c.garder(pg, 'piece-ouverte.jpg')


def pc_nouvelle_piece(c):
    pg = c.ouvrir('taches', 1200, 860)
    pg.click('[data-newroom]')
    pg.click('#rmTypes button:has-text("Salle de bain")')
    pg.wait_for_timeout(300)
    pg.evaluate('document.activeElement.blur()')
    c.garder(pg, 'nouvelle-piece.jpg', sel='#roomDlg')


def pc_budget(c):
    c.garder(c.ouvrir('achats', 1200, 1406), 'budget.jpg')


def pc_maison(c):
    c.garder(c.ouvrir('maison', 1200, 420), 'maison-ordi.jpg')


def pc_reglages(c):
    pg = c.ouvrir('reglages', 1200, 1000)
    c.garder(pg, 'reglages.jpg', sel='.hmreg')


TOUT = [tel_chantiers, tel_soonai, tel_soonai_ecran, tel_soonai_photo, tel_semaine, tel_date, tel_pluie, tel_devis_aides, tel_devis_lu,
        tel_pieces, tel_budget, tel_maison, tel_entretiens,
        pc_accueil, pc_semaine, pc_pieces, pc_nouvelle_piece, pc_budget, pc_maison, pc_reglages]


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    inconnues = set(VOULUES) - {f.__name__ for f in TOUT}
    if inconnues:
        sys.exit('Captures inconnues : ' + ', '.join(inconnues) + '\nPossibles : ' + ', '.join(f.__name__ for f in TOUT))
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
        adresse = preparer(Path(sys.argv[1]), Path(tmp) / 'app')
        nav = p.chromium.launch(executable_path=os.environ.get('PW_CHROME') or None, args=['--lang=fr-BE'],
                                env={**os.environ, 'LANGUAGE': 'fr_BE'})
        c = Captures(nav, adresse)
        rates = []
        for f in TOUT:
            if VOULUES and f.__name__ not in VOULUES:
                continue
            try:
                f(c)
            except Exception as e:
                rates.append(f"{f.__name__} : " + " | ".join(l for l in str(e).splitlines() if "waiting for" in l or "locator" in l.lower())[:400])
        nav.close()
    print(f'{c.refaites} captures')
    if rates or c.erreurs:
        sys.exit('\n'.join(rates + c.erreurs))


if __name__ == '__main__':
    main()
