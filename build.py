"""Builds the site's four pages (FR/EN home, FR/EN legal notice) from one template.

Run `python3 build.py` after changing a text here; styles live in site.css.
"""

BASE = 'https://bcqrtechstudio.github.io/'
APP_STORE = 'https://apps.apple.com/app/id6819055885'
GOOGLE_PLAY = 'https://play.google.com/store/apps/details?id=com.bcqrtechstudio.gowentgone'
GWG = BASE + 'go-went-gone/'
EMAIL = 'bcqr.tech.studio@gmail.com'

TEXT = {
    'fr': {
        'home': 'index.html', 'legal': 'mentions-legales.html', 'prefix': '',
        'title': 'BCQR Tech Studio · Applications éducatives',
        'description': 'BCQR Tech Studio crée et édite des applications éducatives, sans publicité, sans compte et sans collecte '
                       'de données. Go Went Gone : les verbes irréguliers anglais, de la 6e au lycée.',
        'lang_label': 'Langue',
        'hero_label': 'Applications éducatives',
        'hero_title': 'Apprendre, sans distraction.',
        'hero_lead': 'BCQR Tech Studio crée et édite des applications pour réviser, pensées pour les élèves et rassurantes '
                     'pour les parents : sans publicité, sans compte, et sans collecte de données.',
        'hero_cta': 'Découvrir Go Went Gone',
        'hero_cta2': 'Voir sur l’App Store',
        'hero_cta3': 'Voir sur Google Play',
        'apps_label': 'Mes applications',
        'apps_title': 'Go Went Gone',
        'app_tag': 'Les verbes irréguliers anglais, de la 6e au lycée.',
        'facts': ['165 verbes', '6e → lycée', 'iPhone et Android'],
        'app_intro': 'Go, went, gone… La liste à connaître par cœur pour chaque interro. Go Went Gone la fait '
                     'réviser en quelques minutes par jour, classe par classe.',
        'points': [
            ('Cartes', 'Le verbe en français d’un côté, les trois formes de l’autre, avec la prononciation.'),
            ('Entraînement', 'L’élève écrit les trois formes, la correction arrive tout de suite. '
                             'Les verbes ratés reviennent jusqu’à ce qu’ils soient sus.'),
            ('Interros blanches', '20 verbes tirés au hasard, sans aide, notés sur 20 comme en classe.'),
            ('Mes listes', 'Les verbes de la prochaine interro, choisis un par un, à réviser seuls.'),
        ],
        'price': 'Les verbes de 6e sont gratuits. La version complète, de la 5e au lycée, s’achète une seule fois : '
                 'pas d’abonnement.',
        'app_cta': 'Voir sur l’App Store',
        'app_cta2': 'Voir sur Google Play',
        'app_help': 'Aide', 'app_privacy': 'Confidentialité',
        'alts': ['Écran Cartes de Go Went Gone', 'Écran S’entraîner de Go Went Gone', 'Écran Interro de Go Went Gone'],
        'parents_label': 'Pour les parents',
        'parents_title': 'Une application que vous pouvez laisser entre leurs mains',
        'parents': [
            ('Sans publicité', 'Rien à toucher en dehors de la révision, aucune pub pour distraire ou faire acheter.'),
            ('Sans compte', 'Ni inscription, ni adresse e-mail à donner : l’application s’ouvre et on révise.'),
            ('Aucune donnée collectée', 'Les progrès restent sur le téléphone. Rien n’est envoyé, à personne.'),
            ('Lisible par tous', 'Police conçue pour la lisibilité, texte agrandissable, mode sombre et contrastes vérifiés.'),
        ],
        'teachers_label': 'Pour les professeurs',
        'teachers_title': 'La liste de la classe, révisée à la maison',
        'teachers_text': 'Les verbes suivent les classes du collège et du lycée. Avec « Mes listes », un élève révise '
                         'exactement les verbes de la prochaine interro, et l’interro blanche lui montre où il en est.',
        'teachers_cta': 'Une remarque sur la liste de verbes, une idée pour la classe ? Écrivez-moi :',
        'contact_label': 'Contact',
        'contact_title': 'Une question, une idée ?',
        'contact_text': 'Élève, parent ou professeur : écrivez-moi, je réponds rapidement. Pour l’aide sur '
                        'Go Went Gone, voyez aussi la <a href="' + GWG + 'support.html">page d’aide</a>.',
        'legal_link': 'Mentions légales',
        # legal page
        'legal_title': 'Mentions légales',
        'legal_note': '',
        'publisher': 'Éditeur du site',
        'legal_label': 'Informations légales',
        'legal_lead': 'Qui édite ce site, qui l’héberge, et ce qu’il fait de vos données : rien.',
        'publisher_rows': [
            ('Éditeur', 'Frédéric Becquier, entrepreneur individuel (EI), qui publie sous le nom BCQR Tech Studio'),
            ('SIREN', '<span class="mono">854 097 276</span>'),
            ('E-mail', f'<a href="mailto:{EMAIL}">{EMAIL}</a>'),
            ('Téléphone', '<a class="mono" href="tel:+33632053013">+33 6 32 05 30 13</a>'),
            ('Publication', 'Frédéric Becquier, directeur de la publication'),
        ],
        'hosting': 'Hébergement',
        'hosting_line': 'GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis',
        'data': 'Données personnelles',
        'data_lines': [
            'Ce site n’utilise aucun cookie, aucun outil de mesure d’audience et aucun service externe : '
            'même ses polices sont hébergées ici. L’hébergeur peut conserver des journaux techniques, '
            'comme l’adresse IP, pour assurer la sécurité du service.',
            f'Les applications éditées par BCQR Tech Studio ne collectent aucune donnée personnelle. Voir par exemple '
            f'la <a href="{GWG}confidentialite.html">politique de confidentialité de Go Went Gone</a>.',
        ],
        'ip': 'Propriété intellectuelle',
        'ip_line': 'Les textes, images et logos de ce site appartiennent à BCQR Tech Studio, sauf mention contraire. '
                   'App Store est une marque d’Apple Inc. Google Play est une marque de Google LLC. Polices sous licence SIL Open Font License.',
        'back': 'Retour à l’accueil',
    },
    'en': {
        'home': 'en/index.html', 'legal': 'en/legal-notice.html', 'prefix': '../',
        'title': 'BCQR Tech Studio · Educational apps',
        'description': 'BCQR Tech Studio makes and publishes educational apps with no ads, no account and no data collected. '
                       'Go Went Gone: English irregular verbs for French students.',
        'lang_label': 'Language',
        'hero_label': 'Educational apps',
        'hero_title': 'Learning, without distractions.',
        'hero_lead': 'BCQR Tech Studio makes and publishes revision apps designed for students and reassuring for parents: '
                     'no ads, no account and no data collected.',
        'hero_cta': 'Discover Go Went Gone',
        'hero_cta2': 'View on the App Store',
        'hero_cta3': 'View on Google Play',
        'apps_label': 'My apps',
        'apps_title': 'Go Went Gone',
        'app_tag': 'English irregular verbs for French students, from middle school to high school. The app is in French.',
        'facts': ['165 verbs', 'Grades 6 → 12', 'iPhone & Android'],
        'app_intro': 'Go, went, gone… The list French students must know by heart for every test. Go Went Gone '
                     'drills it in a few minutes a day, school year by school year.',
        'points': [
            ('Flashcards', 'The verb in French on one side, its three forms on the other, with pronunciation.'),
            ('Practice', 'Students type the three forms and get corrected instantly. Missed verbs come back '
                         'until they know them.'),
            ('Mock tests', '20 random verbs, no help, marked out of 20 like at school.'),
            ('My lists', 'The verbs of the next test, picked one by one, to revise on their own.'),
        ],
        'price': 'The first-year verbs are free. The full version, up to high school, is a one-time purchase: '
                 'no subscription.',
        'app_cta': 'View on the App Store',
        'app_cta2': 'View on Google Play',
        'app_help': 'Help (French)', 'app_privacy': 'Privacy (French)',
        'alts': ['Go Went Gone flashcards screen', 'Go Went Gone practice screen', 'Go Went Gone mock test screen'],
        'parents_label': 'For parents',
        'parents_title': 'An app you can leave in their hands',
        'parents': [
            ('No ads', 'Nothing to tap but the revision: no ads to distract or to sell.'),
            ('No account', 'No sign-up, no email address: the app opens and they revise.'),
            ('No data collected', 'Progress stays on the phone. Nothing is sent, to anyone.'),
            ('Readable by everyone', 'A typeface designed for legibility, larger text, dark mode and checked contrast.'),
        ],
        'teachers_label': 'For teachers',
        'teachers_title': 'The class list, revised at home',
        'teachers_text': 'Verbs follow the French school years. With “My lists”, a student revises exactly the verbs '
                         'of the next test, and the mock test shows where they stand.',
        'teachers_cta': 'A remark on the verb list, an idea for the classroom? Write to me:',
        'contact_label': 'Contact',
        'contact_title': 'A question, an idea?',
        'contact_text': 'Student, parent or teacher: write to me, I answer quickly. For help with Go Went Gone, '
                        'see also the <a href="' + GWG + 'support.html">help page</a> (in French).',
        'legal_link': 'Legal notice',
        'legal_title': 'Legal notice',
        'legal_note': 'This page translates the French <a href="../mentions-legales.html">mentions légales</a>, '
                      'which are the reference version.',
        'publisher': 'Publisher',
        'legal_label': 'Legal information',
        'legal_lead': 'Who publishes this site, who hosts it, and what it does with your data: nothing.',
        'publisher_rows': [
            ('Publisher', 'Frédéric Becquier, sole proprietor (entrepreneur individuel, EI), publishing under the name BCQR Tech Studio'),
            ('SIREN', '<span class="mono">854 097 276</span> (French business registration number)'),
            ('Email', f'<a href="mailto:{EMAIL}">{EMAIL}</a>'),
            ('Phone', '<a class="mono" href="tel:+33632053013">+33 6 32 05 30 13</a>'),
            ('Publication', 'Frédéric Becquier, publication director'),
        ],
        'hosting': 'Hosting',
        'hosting_line': 'GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, United States',
        'data': 'Personal data',
        'data_lines': [
            'This site uses no cookies, no audience measurement and no external service: even its fonts are hosted '
            'here. The host may keep technical logs, such as IP addresses, to keep the service secure.',
            f'The apps published by BCQR Tech Studio collect no personal data. See for example the '
            f'<a href="{GWG}confidentialite.html">Go Went Gone privacy policy</a> (in French).',
        ],
        'ip': 'Intellectual property',
        'ip_line': 'The texts, images and logos on this site belong to BCQR Tech Studio unless stated otherwise. '
                   'App Store is a trademark of Apple Inc. Google Play is a trademark of Google LLC. Fonts under the SIL Open Font License.',
        'back': 'Back to home',
    },
}


def head(lang, title, description, page):
    t = TEXT[lang]
    p = t['prefix']
    alt = {k: BASE + TEXT[k][page].replace('index.html', '') for k in TEXT}
    # The legal notice stays reachable but out of search results, so a search
    # for the publisher's name doesn't lead to it. Not blocked in robots.txt,
    # or search engines could never read this tag.
    robots = '\n<meta name="robots" content="noindex">' if page == 'legal' else ''
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">{robots}
<link rel="alternate" hreflang="fr" href="{alt['fr']}">
<link rel="alternate" hreflang="en" href="{alt['en']}">
<link rel="alternate" hreflang="x-default" href="{alt['fr']}">
<link rel="icon" href="{p}img/bcqr-mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="{p}site.css">
</head>
<body>
'''


def header(lang, page):
    t = TEXT[lang]
    p = t['prefix']
    other = 'en' if lang == 'fr' else 'fr'
    # Link from this page to the same page in the other language.
    here = t[page].split('/')
    there = TEXT[other][page]
    href = ('../' if lang == 'en' else '') + there
    href = href.replace('index.html', '') or './'
    switch = (f'<span aria-current="page">{lang.upper()}</span><a href="{href}" hreflang="{other}" lang="{other}">{other.upper()}</a>'
              if lang == 'fr' else
              f'<a href="{href}" hreflang="{other}" lang="{other}">{other.upper()}</a><span aria-current="page">{lang.upper()}</span>')
    home = './' if page == 'home' else ('./' if lang == 'en' else './')
    return f'''<header class="site-header">
  <div class="wrap">
    <a href="{home}" aria-label="BCQR Tech Studio">
      <img class="logo logo-light" src="{p}img/bcqr-tech-studio-horizontal.svg" alt="BCQR Tech Studio">
      <img class="logo logo-dark" src="{p}img/bcqr-tech-studio-horizontal-on-dark.svg" alt="BCQR Tech Studio">
    </a>
    <nav class="lang" aria-label="{t['lang_label']}">{switch}</nav>
  </div>
</header>
'''


def footer(lang):
    t = TEXT[lang]
    legal = 'mentions-legales.html' if lang == 'fr' else 'legal-notice.html'
    return f'''<footer class="site-footer">
  <div class="wrap small muted">
    <span>© 2026 BCQR Tech Studio</span>
    <a href="{legal}">{t['legal_link']}</a>
  </div>
</footer>
</body>
</html>
'''


def home(lang):
    t = TEXT[lang]
    p = t['prefix']
    facts = ''.join(f'<li>{f}</li>' for f in t['facts'])
    points = ''.join(f"""
          <div class="row"><dt class="label">{k}</dt><dd>{v}</dd></div>""" for k, v in t['points'])
    shots = '\n'.join(f'        <img src="{p}img/{f}.jpg" alt="{a}" loading="lazy">'
                      for f, a in zip(['cartes', 'entrainement', 'interro'], t['alts']))
    parents = '\n'.join(f"""      <div class="card">
        <h3>{title}</h3>
        <p>{text}</p>
      </div>""" for title, text in t['parents'])
    return head(lang, t['title'], t['description'], 'home') + header(lang, 'home') + f"""<main>
  <div class="hero">
    <div class="wrap">
      <div class="hero-text">
        <p class="label">{t['hero_label']}</p>
        <h1 class="display" style="margin-top:var(--space-4)">{t['hero_title']}</h1>
        <p class="lead">{t['hero_lead']}</p>
        <div class="actions">
          <a class="button" href="#apps">{t['hero_cta']}</a>
          <a class="button button-quiet" href="{APP_STORE}">{t['hero_cta2']}</a>
          <a class="button button-quiet" href="{GOOGLE_PLAY}">{t['hero_cta3']}</a>
        </div>
      </div>
      <img class="emblem" src="{p}img/bcqr-emblem-blue.svg" alt="">
    </div>
  </div>

  <section id="apps">
    <div class="wrap product">
      <div>
        <p class="label" style="margin-bottom:var(--space-4)">{t['apps_label']}</p>
        <div class="product-head">
          <img src="{p}img/go-went-gone.png" alt="">
          <div>
            <h2>{t['apps_title']}</h2>
            <p class="muted">{t['app_tag']}</p>
          </div>
        </div>
        <ul class="facts">{facts}</ul>
        <p style="margin-top:var(--space-4)">{t['app_intro']}</p>
        <dl class="rows features">{points}
        </dl>
        <p class="small muted" style="margin-top:var(--space-4)">{t['price']}</p>
        <div class="actions">
          <a class="button" href="{APP_STORE}">{t['app_cta']}</a>
          <a class="button" href="{GOOGLE_PLAY}">{t['app_cta2']}</a>
          <a href="{GWG}support.html">{t['app_help']}</a>
          <a href="{GWG}confidentialite.html">{t['app_privacy']}</a>
        </div>
      </div>
      <div class="shots">
{shots}
      </div>
    </div>
  </section>

  <section>
    <div class="wrap">
      <div class="section-head">
        <p class="label">{t['parents_label']}</p>
        <h2>{t['parents_title']}</h2>
      </div>
      <div class="grid-4">
{parents}
      </div>
    </div>
  </section>

  <section>
    <div class="wrap teachers">
      <div>
        <p class="label">{t['teachers_label']}</p>
        <h2 style="margin-top:var(--space-2)">{t['teachers_title']}</h2>
      </div>
      <div>
        <p>{t['teachers_text']}</p>
        <p class="muted" style="margin-top:var(--space-4)">{t['teachers_cta']}
          <a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>
    </div>
  </section>

  <section class="contact">
    <div class="wrap">
      <div>
        <p class="label">{t['contact_label']}</p>
        <h2 style="margin-top:var(--space-2)">{t['contact_title']}</h2>
        <p class="muted" style="margin-top:var(--space-2); max-width:34em">{t['contact_text']}</p>
      </div>
      <a class="button" href="mailto:{EMAIL}">{EMAIL}</a>
    </div>
  </section>
</main>
""" + footer(lang)


def legal(lang):
    t = TEXT[lang]
    rows = ''.join(f'''
          <div class="row"><dt class="label">{k}</dt><dd>{v}</dd></div>''' for k, v in t['publisher_rows'])
    def card(n, title, body):
        return f'''
      <section class="legal-card">
        <p class="label"><span class="accent">{n:02d}</span> · {title}</p>
        {body}
      </section>'''
    paras = lambda lines: ''.join(f'<p>{x}</p>' for x in lines)
    note = f'\n        <p class="small muted" style="margin-top:var(--space-4)">{t["legal_note"]}</p>' if t['legal_note'] else ''
    return head(lang, f"{t['legal_title']} · BCQR Tech Studio", t['description'], 'legal') + header(lang, 'legal') + f'''<main>
  <div class="hero legal-hero">
    <div class="wrap">
      <div class="hero-text">
        <p class="label">{t['legal_label']}</p>
        <h1 style="margin-top:var(--space-4)">{t['legal_title']}</h1>
        <p class="lead">{t['legal_lead']}</p>{note}
      </div>
    </div>
  </div>
  <div class="legal">
    <div class="wrap">{card(1, t['publisher'], f'<dl class="rows">{rows}\n        </dl>')}{card(2, t['hosting'], f"<p>{t['hosting_line']}</p>")}{card(3, t['data'], paras(t['data_lines']))}{card(4, t['ip'], f"<p>{t['ip_line']}</p>")}
      <p style="margin-top:var(--space-6)"><a href="./">{t['back']}</a></p>
    </div>
  </div>
</main>
''' + footer(lang)


if __name__ == '__main__':
    import os
    os.makedirs('en', exist_ok=True)
    for lang in TEXT:
        open(TEXT[lang]['home'], 'w').write(home(lang))
        open(TEXT[lang]['legal'], 'w').write(legal(lang))
    print('built', [TEXT[l][k] for l in TEXT for k in ('home', 'legal')])
