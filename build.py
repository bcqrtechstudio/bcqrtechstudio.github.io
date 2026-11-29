"""Builds the site's four pages (FR/EN home, FR/EN legal notice) from one template.

Run `python3 build.py` after changing a text here; styles live in site.css.
"""

BASE = 'https://bcqrtechstudio.github.io/'
APP_STORE = 'https://apps.apple.com/app/id6819055885'
GWG = BASE + 'go-went-gone/'
EMAIL = 'bcqr.tech.studio@gmail.com'

TEXT = {
    'fr': {
        'home': 'index.html', 'legal': 'mentions-legales.html', 'prefix': '',
        'title': 'BCQR Tech Studio · Backends web et apps mobiles',
        'description': 'BCQR conçoit des backends web et des applications mobiles, et publie ses propres apps, '
                       'comme Go Went Gone.',
        'lang_label': 'Langue',
        'hero_label': 'Backend · Mobile',
        'hero_title': 'Du code solide, livré.',
        'hero_lead': 'Je conçois des backends Java et des apps Flutter, de la spec à la mise en production, '
                     'et je publie mes propres applications.',
        'hero_cta': 'Écrivez-moi',
        'hero_cta2': 'Voir Go Went Gone',
        'build_label': 'Ce que je construis',
        'build_title': 'Deux métiers, un même soin',
        'cards': [
            ('Backend', 'Backends web', 'API Spring Boot en Java : conception, développement, tests et mise en production.'),
            ('Mobile', 'Apps mobiles', 'Applications Flutter pour iOS et Android, de la maquette à la publication sur les stores.'),
        ],
        'apps_label': 'Mes applications',
        'apps_title': 'Go Went Gone',
        'app_tag': 'Les verbes irréguliers anglais, de la 6e au lycée.',
        'facts': ['165 verbes', '6e → lycée', 'iOS'],
        'points': [
            'Cartes, entraînement corrigé tout de suite et interros blanches notées sur 20',
            'Sans publicité, sans compte, aucune donnée collectée',
            'Texte agrandissable, mode sombre, contrastes vérifiés',
        ],
        'app_cta': 'Voir sur l’App Store',
        'app_help': 'Aide', 'app_privacy': 'Confidentialité',
        'alts': ['Écran Cartes de Go Went Gone', 'Écran S’entraîner de Go Went Gone', 'Écran Interro de Go Went Gone'],
        'contact_label': 'Contact',
        'contact_title': 'Un projet, une question ?',
        'contact_text': 'Décrivez-moi votre besoin, je vous réponds rapidement.',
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
                   'App Store est une marque d’Apple Inc. Polices sous licence SIL Open Font License.',
        'back': 'Retour à l’accueil',
    },
    'en': {
        'home': 'en/index.html', 'legal': 'en/legal-notice.html', 'prefix': '../',
        'title': 'BCQR Tech Studio · Web backends and mobile apps',
        'description': 'BCQR designs web backends and mobile apps, and publishes its own apps, such as Go Went Gone.',
        'lang_label': 'Language',
        'hero_label': 'Backend · Mobile',
        'hero_title': 'Solid code, delivered.',
        'hero_lead': 'I design Java backends and Flutter apps, from the spec to production, '
                     'and I publish my own apps.',
        'hero_cta': 'Write to me',
        'hero_cta2': 'See Go Went Gone',
        'build_label': 'What I build',
        'build_title': 'Two crafts, the same care',
        'cards': [
            ('Backend', 'Web backends', 'Spring Boot APIs in Java: design, development, testing and production.'),
            ('Mobile', 'Mobile apps', 'Flutter apps for iOS and Android, from mockup to store release.'),
        ],
        'apps_label': 'My apps',
        'apps_title': 'Go Went Gone',
        'app_tag': 'English irregular verbs for French students, from middle school to high school. The app is in French.',
        'facts': ['165 verbs', 'Grades 6 → 12', 'iOS'],
        'points': [
            'Flashcards, practice with instant correction and mock tests marked out of 20',
            'No ads, no account, no data collected',
            'Larger text, dark mode, checked contrast',
        ],
        'app_cta': 'View on the App Store',
        'app_help': 'Help (French)', 'app_privacy': 'Privacy (French)',
        'alts': ['Go Went Gone flashcards screen', 'Go Went Gone practice screen', 'Go Went Gone mock test screen'],
        'contact_label': 'Contact',
        'contact_title': 'A project, a question?',
        'contact_text': 'Tell me what you need; I answer quickly.',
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
                   'App Store is a trademark of Apple Inc. Fonts under the SIL Open Font License.',
        'back': 'Back to home',
    },
}


def head(lang, title, description, page):
    t = TEXT[lang]
    p = t['prefix']
    alt = {k: BASE + TEXT[k][page].replace('index.html', '') for k in TEXT}
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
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
    cards = '\n'.join(f'''      <div class="card">
        <p class="label">{label}</p>
        <h3>{title}</h3>
        <p>{text}</p>
      </div>''' for label, title, text in t['cards'])
    facts = ''.join(f'<li>{f}</li>' for f in t['facts'])
    points = ''.join(f'\n          <li>{x}</li>' for x in t['points'])
    shots = '\n'.join(f'        <img src="{p}img/{f}.jpg" alt="{a}" loading="lazy">'
                      for f, a in zip(['cartes', 'entrainement', 'interro'], t['alts']))
    return head(lang, t['title'], t['description'], 'home') + header(lang, 'home') + f'''<main>
  <div class="hero">
    <div class="wrap">
      <div class="hero-text">
        <p class="label">{t['hero_label']}</p>
        <h1 class="display" style="margin-top:var(--space-4)">{t['hero_title']}</h1>
        <p class="lead">{t['hero_lead']}</p>
        <div class="actions">
          <a class="button" href="mailto:{EMAIL}">{t['hero_cta']}</a>
          <a class="button button-quiet" href="#apps">{t['hero_cta2']}</a>
        </div>
      </div>
      <img class="emblem" src="{p}img/bcqr-emblem-blue.svg" alt="">
    </div>
  </div>

  <section>
    <div class="wrap">
      <div class="section-head">
        <p class="label">{t['build_label']}</p>
        <h2>{t['build_title']}</h2>
      </div>
      <div class="grid-2">
{cards}
      </div>
    </div>
  </section>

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
        <ul class="points">{points}
        </ul>
        <div class="actions">
          <a class="button" href="{APP_STORE}">{t['app_cta']}</a>
          <a href="{GWG}support.html">{t['app_help']}</a>
          <a href="{GWG}confidentialite.html">{t['app_privacy']}</a>
        </div>
      </div>
      <div class="shots">
{shots}
      </div>
    </div>
  </section>

  <section class="contact">
    <div class="wrap">
      <div>
        <p class="label">{t['contact_label']}</p>
        <h2 style="margin-top:var(--space-2)">{t['contact_title']}</h2>
        <p class="muted" style="margin-top:var(--space-2)">{t['contact_text']}</p>
      </div>
      <a class="button" href="mailto:{EMAIL}">{EMAIL}</a>
    </div>
  </section>
</main>
''' + footer(lang)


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
