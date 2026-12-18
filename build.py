"""Generates the static pages of furrow.tecknologiks.com (EN at the root, FR in fr/)."""
import pathlib, sys

OUT = pathlib.Path(sys.argv[1])
STORE = None  # App Store URL: set it at release time (replaces the "coming soon" label)
MAIL = "support@tecknologiks.com"
UPDATED = {"en": "December 18, 2026", "fr": "18 décembre 2026"}
SITE = "https://furrow.tecknologiks.com/"

PAGES = {
    "en": {"home": "index.html", "privacy": "privacy.html", "support": "support.html", "legal": "legal.html"},
    "fr": {"home": "index.html", "privacy": "confidentialite.html", "support": "support.html", "legal": "mentions-legales.html"},
}
LABELS = {
    "en": {"home": "Home", "privacy": "Privacy", "support": "Support", "legal": "Legal notice", "privacy_long": "Privacy policy"},
    "fr": {"home": "Accueil", "privacy": "Confidentialité", "support": "Support", "legal": "Mentions légales", "privacy_long": "Politique de confidentialité"},
}


def href(lang, page, from_lang):
    """Link from a page in from_lang to page in lang."""
    if lang == from_lang:
        return PAGES[lang][page] if page != "home" else "./"
    if lang == "fr":
        return "fr/" + (PAGES["fr"][page] if page != "home" else "")
    return "../" + (PAGES["en"][page] if page != "home" else "")


def render(lang, page, title, description, body):
    pre = "" if lang == "en" else "../"
    other = "fr" if lang == "en" else "en"
    L = LABELS[lang]
    current = ' aria-current="page"'
    nav = "\n".join(
        f'        <a href="{href(lang, p, lang)}"{current if p == page else ""}>{L[p]}</a>'
        for p in ("support", "privacy"))
    foot = "\n".join(f'        <a href="{href(lang, p, lang)}">{L["privacy_long"] if p == "privacy" else L[p]}</a>'
                     for p in ("home", "support", "privacy", "legal"))
    alt_en = SITE + (PAGES["en"][page] if page != "home" else "")
    alt_fr = SITE + "fr/" + (PAGES["fr"][page] if page != "home" else "")
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#000000">
  <link rel="icon" href="{pre}assets/icon-256.png">
  <link rel="alternate" hreflang="en" href="{alt_en}">
  <link rel="alternate" hreflang="fr" href="{alt_fr}">
  <link rel="alternate" hreflang="x-default" href="{alt_en}">
  <link rel="stylesheet" href="{pre}assets/style.css">
</head>
<body>
  <div class="wrap">
    <header class="site">
      <a class="brand" href="./"><img src="{pre}assets/icon-256.png" width="36" height="36" alt="">Furrow</a>
      <nav class="site" aria-label="Navigation">
{nav}
        <a href="{href(other, page, lang)}" hreflang="{other}" lang="{other}">{other.upper()}</a>
      </nav>
    </header>

{body}

    <footer class="site">
      <nav aria-label="{'Legal links' if lang == 'en' else 'Liens légaux'}">
{foot}
      </nav>
      <p>{'App Store and Game Center are trademarks of Apple Inc. Google AdMob is a trademark of Google LLC.' if lang == 'en' else 'App Store et Game Center sont des marques d’Apple Inc. Google AdMob est une marque de Google LLC.'}</p>
      <p>© 2026 <a href="https://tecknologiks.com/">TecKnologikS</a></p>
    </footer>
  </div>
</body>
</html>
"""


# Pair of "Biseau" brows as in the app icon: near-straight bevels, thin and high outside,
# thickening toward the centre and ending in a slanted cut (inner tips low, facing each other).
BROWS = """        <svg class="brows" viewBox="36 108 184 44" role="img" aria-label="{alt}">
          <path d="M39 114 Q85 118 118 129 L109 149 Q80 130 39 121 Z"/>
          <path d="M217 114 Q171 118 138 129 L147 149 Q176 130 217 121 Z"/>
        </svg>"""


def soon(lang):
    txt = "Coming soon to the App Store" if lang == "en" else "Bientôt sur l’App Store"
    if STORE:
        txt = "Download on the App Store" if lang == "en" else "Télécharger sur l’App Store"
        return f'<a class="soon" href="{STORE}">{txt}</a>'
    return f'<span class="soon">{txt}</span>'


HOME = {
    "en": f"""    <main>
      <section class="hero">
{BROWS.format(alt="A pair of furrowed brows")}
        <h1>Nearly 60 logic puzzles.<br>Brows furrowed.</h1>
        <p class="lead">Furrow is a collection of logic and deduction games: word, color code, sudoku, kakuro, guess-free minesweeper, pipes, pyramid, anagrams and more. Generated levels, stars to earn, and animated brows that react to every move you make.</p>
        {soon("en")}
      </section>

      <section class="features" aria-label="Features">
        <div class="feature"><h3>Nearly 60 games</h3><p>58 logic puzzles at launch, from quick word games to long deductions. Pick what suits your mood.</p></div>
        <div class="feature"><h3>Endless levels</h3><p>Levels are generated, so there is always a new one to crack. Win stars on each.</p></div>
        <div class="feature"><h3>A free hint every day</h3><p>Stuck? Take your daily hint, or watch an optional ad to get another one.</p></div>
        <div class="feature"><h3>Brows that react</h3><p>The brows frown, relax and cheer with every move. Thinking has never looked so expressive.</p></div>
      </section>
      <p class="updated" style="text-align:center;color:var(--muted)">iPhone, iOS 26 or later. English and French.</p>
    </main>""",
    "fr": f"""    <main>
      <section class="hero">
{BROWS.format(alt="Une paire de sourcils froncés")}
        <h1>Près de 60 jeux de logique.<br>Sourcils froncés.</h1>
        <p class="lead">Furrow est une collection de jeux de logique et de déduction : mot à lettres, code couleur, sudoku, kakuro, démineur sans hasard, tuyaux, pyramide, anagrammes et bien d’autres. Des niveaux générés, des étoiles à gagner, et des sourcils animés qui réagissent à chacun de tes coups.</p>
        {soon("fr")}
      </section>

      <section class="features" aria-label="Fonctionnalités">
        <div class="feature"><h3>Près de 60 jeux</h3><p>58 jeux de logique au lancement, des mots rapides aux longues déductions. Choisis selon ton humeur.</p></div>
        <div class="feature"><h3>Des niveaux à l’infini</h3><p>Les niveaux sont générés : il y en a toujours un nouveau à résoudre. Des étoiles à gagner sur chacun.</p></div>
        <div class="feature"><h3>Une aide gratuite par jour</h3><p>Bloqué ? Prends ton aide du jour, ou regarde une pub facultative pour en obtenir une autre.</p></div>
        <div class="feature"><h3>Des sourcils qui réagissent</h3><p>Les sourcils se froncent, se détendent et se réjouissent à chaque coup. Réfléchir n’a jamais été aussi expressif.</p></div>
      </section>
      <p class="updated" style="text-align:center;color:var(--muted)">iPhone, iOS 26 minimum. Anglais et français.</p>
    </main>""",
}

PRIVACY = {
    "en": f"""    <main class="doc">
      <h1>Privacy policy</h1>
      <p class="updated">Last updated: {UPDATED['en']}</p>
      <p class="summary"><strong>In short:</strong> Furrow has no account and no server of its own, and TecKnologikS collects no data. Your progress stays on your phone (and in your own iCloud if you use it). The game shows ads through Google AdMob, which collects data to serve and measure ads, and personalises them only if you agree. If you use the leaderboard, Apple receives your number of completed levels.</p>

      <h2>1. Who is responsible</h2>
      <p>Furrow and this website are published by TecKnologikS, data controller under the General Data Protection Regulation (GDPR). Contact for any question about your data: <a href="mailto:{MAIL}">{MAIL}</a>.</p>

      <h2>2. What TecKnologikS collects</h2>
      <p>Nothing. Furrow has no account, TecKnologikS runs no server for the app, and the app uses no analytics tool and no crash reporting.</p>

      <h2>3. Data stored on your phone</h2>
      <p>Your progress, stars, tutorials seen, hints, settings and the “remove ads” purchase status are stored on your phone. They are never sent to TecKnologikS. Deleting the app erases them.</p>

      <h2>4. iCloud</h2>
      <p>If iCloud is enabled on your device, Furrow uses Apple’s key-value storage to keep your progress in each game, the games you have opened and your stock of purchased hints, so that you can find them again on another device. This data is stored by Apple in your own iCloud account. TecKnologikS has no access to it.</p>

      <h2>5. Game Center</h2>
      <p>Game Center is optional. Furrow signs you in silently if you are already connected, and shows the Game Center sign-in sheet only if you tap the leaderboard button. The app has one leaderboard, “Completed levels”: your score is your total number of completed levels. It is sent to Apple and is visible to other players according to your Game Center settings. Game Center is run by Apple under <a href="https://www.apple.com/legal/privacy/">its own privacy policy</a>. You can play without Game Center.</p>

      <h2>6. Advertising (Google AdMob)</h2>
      <p>Furrow shows ads provided by Google AdMob: a banner, interstitial ads between levels, and rewarded videos that you choose to watch to get a hint. The Google Mobile Ads SDK may collect your advertising identifier (IDFA, if you allow it), your IP address, information about your device and your interactions with ads. Learn more in <a href="https://policies.google.com/technologies/partner-sites">How Google uses information from sites or apps that use its services</a> and in <a href="https://policies.google.com/privacy">Google’s privacy policy</a>.</p>

      <h3>Your consent</h3>
      <ul>
        <li><strong>In the European Economic Area, the United Kingdom and Switzerland</strong>, a consent form from Google (User Messaging Platform) is shown. You can accept, refuse or choose by purpose, and change your choice at any time with the “privacy” option in the games list. If you refuse, ads may still be shown, without personalisation.</li>
        <li><strong>On iOS</strong>, Apple’s App Tracking Transparency prompt asks whether the app may use your advertising identifier. Without your permission, no IDFA is used and ads are less targeted.</li>
      </ul>

      <h2>7. In-app purchases</h2>
      <p>Furrow offers two purchases, handled by Apple (StoreKit): “Remove ads” (one-time purchase that removes banners and interstitial ads and gives 2 free hints a day instead of one; rewarded videos remain available if you choose them) and “20 hints” (consumable). TecKnologikS receives no payment data. You can restore your purchases from the shop in the app.</p>

      <h2>8. Permissions</h2>
      <p>Furrow asks for no permission other than ad tracking: no location, photos, camera, microphone or notifications.</p>

      <h2>9. Service providers</h2>
      <div class="table-wrap"><table>
        <thead><tr><th>Provider</th><th>Role</th></tr></thead>
        <tbody>
          <tr><td>Google LLC / Google Ireland Ltd</td><td>Ads (AdMob) and the consent form (User Messaging Platform)</td></tr>
          <tr><td>Apple Inc.</td><td>App Store, in-app purchases, iCloud, Game Center, App Tracking Transparency</td></tr>
          <tr><td>GitHub, Inc. (United States)</td><td>Hosting of this website (technical connection data such as your IP address)</td></tr>
        </tbody>
      </table></div>
      <p>Some providers are located outside the European Union. These transfers are covered by the safeguards provided by the GDPR (in particular the EU–US Data Privacy Framework or standard contractual clauses).</p>

      <h2>10. Legal bases</h2>
      <ul>
        <li>Your consent: personalised ads, the advertising identifier, and storing or reading information on your device for advertising.</li>
        <li>Our legitimate interest: showing non-personalised ads that keep the game free, and measuring and protecting them against fraud.</li>
      </ul>

      <h2>11. How long</h2>
      <ul>
        <li>Data on your phone: until you delete the app.</li>
        <li>iCloud data: kept by Apple in your account until you delete it.</li>
        <li>Advertising data: kept by Google under its own retention rules.</li>
        <li>Game Center data: kept by Apple under its own rules.</li>
      </ul>

      <h2 id="12-changing">12. Changing your choices and deleting your data</h2>
      <ul>
        <li><strong>Advertising identifier:</strong> iOS Settings → Privacy &amp; Security → Tracking, then turn off Furrow.</li>
        <li><strong>Consent for ads (EEA, UK, Switzerland):</strong> use the “privacy” option in the games list to open the consent form again and change or withdraw your choice at any time.</li>
        <li><strong>Game Center:</strong> sign out in iOS Settings → Game Center.</li>
        <li><strong>iCloud:</strong> turn iCloud off for Furrow in iOS Settings → your name → iCloud.</li>
        <li><strong>Progress:</strong> deleting the app erases everything it stored on your phone.</li>
      </ul>
      <p>TecKnologikS has no account and no user database, so there is nothing else to delete on our side.</p>

      <h2>13. Your rights</h2>
      <p>You have the right to access, rectify, erase, object to, restrict and port your data, and to withdraw your consent. To exercise them, write to <a href="mailto:{MAIL}">{MAIL}</a>. For data held by Google or Apple, you can also contact them directly. You can lodge a complaint with your data protection authority (in France, the CNIL: <a href="https://www.cnil.fr">www.cnil.fr</a>).</p>

      <h2>14. Children</h2>
      <p>Furrow is not specifically aimed at children under 13. TecKnologikS does not knowingly collect personal data from children.</p>

      <h2>15. This website</h2>
      <p>This website sets no cookies and loads no third-party resources.</p>

      <h2>16. Changes</h2>
      <p>If this policy changes, the date at the top of the page will be updated.</p>
    </main>""",
    "fr": f"""    <main class="doc">
      <h1>Politique de confidentialité</h1>
      <p class="updated">Dernière mise à jour : {UPDATED['fr']}</p>
      <p class="summary"><strong>En bref :</strong> Furrow n’a ni compte ni serveur à lui, et TecKnologikS ne collecte aucune donnée. Ta progression reste sur ton téléphone (et dans ton propre iCloud si tu l’utilises). Le jeu affiche des pubs via Google AdMob, qui collecte des données pour diffuser et mesurer les annonces, et ne les personnalise que si tu es d’accord. Si tu utilises le classement, Apple reçoit ton nombre de niveaux réussis.</p>

      <h2>1. Responsable du traitement</h2>
      <p>Furrow et ce site sont édités par TecKnologikS, responsable du traitement au sens du Règlement général sur la protection des données (RGPD). Contact pour toute question sur tes données : <a href="mailto:{MAIL}">{MAIL}</a>.</p>

      <h2>2. Ce que TecKnologikS collecte</h2>
      <p>Rien. Furrow n’a pas de compte, TecKnologikS n’exploite aucun serveur pour l’app, et l’app n’utilise ni outil d’analyse ni suivi de plantage.</p>

      <h2>3. Données stockées sur ton téléphone</h2>
      <p>Ta progression, tes étoiles, les tutoriels vus, tes indices, tes réglages et l’état de l’achat « sans pub » sont stockés sur ton téléphone. Ils ne sont jamais envoyés à TecKnologikS. Supprimer l’app les efface.</p>

      <h2>4. iCloud</h2>
      <p>Si iCloud est activé sur ton appareil, Furrow utilise le stockage clé-valeur d’Apple pour conserver ta progression dans chaque jeu, les jeux que tu as ouverts et ton stock d’indices achetés, afin que tu les retrouves sur un autre appareil. Ces données sont stockées par Apple dans ton propre compte iCloud. TecKnologikS n’y a pas accès.</p>

      <h2>5. Game Center</h2>
      <p>Game Center est facultatif. Furrow te connecte en silence si tu es déjà connecté, et n’affiche la feuille de connexion Game Center que si tu touches le bouton du classement. L’app a un seul classement, « Niveaux réussis » : ton score est ton nombre total de niveaux réussis. Il est envoyé à Apple et visible des autres joueurs selon tes réglages Game Center. Game Center est géré par Apple selon <a href="https://www.apple.com/fr/legal/privacy/">sa propre politique de confidentialité</a>. Tu peux jouer sans Game Center.</p>

      <h2>6. Publicité (Google AdMob)</h2>
      <p>Furrow affiche des pubs fournies par Google AdMob : une bannière, des pubs interstitielles entre les niveaux, et des vidéos avec récompense que tu choisis de regarder pour obtenir une aide. Le SDK Google Mobile Ads peut collecter ton identifiant publicitaire (IDFA, si tu l’autorises), ton adresse IP, des informations sur ton appareil et tes interactions avec les pubs. Pour en savoir plus : <a href="https://policies.google.com/technologies/partner-sites?hl=fr">Comment Google utilise les informations des sites ou applications qui utilisent ses services</a> et <a href="https://policies.google.com/privacy?hl=fr">les règles de confidentialité de Google</a>.</p>

      <h3>Ton consentement</h3>
      <ul>
        <li><strong>Dans l’Espace économique européen, au Royaume-Uni et en Suisse</strong>, un formulaire de consentement de Google (User Messaging Platform) s’affiche. Tu peux accepter, refuser ou choisir finalité par finalité, et modifier ton choix à tout moment avec l’option « confidentialité » de la liste des jeux. Si tu refuses, des pubs peuvent quand même s’afficher, sans personnalisation.</li>
        <li><strong>Sur iOS</strong>, la demande App Tracking Transparency d’Apple te demande si l’app peut utiliser ton identifiant publicitaire. Sans ton autorisation, aucun IDFA n’est utilisé et les pubs sont moins ciblées.</li>
      </ul>

      <h2>7. Achats intégrés</h2>
      <p>Furrow propose deux achats, traités par Apple (StoreKit) : « Supprimer les pubs » (achat unique qui retire les bannières et les pubs interstitielles et donne 2 aides gratuites par jour au lieu d’une ; les vidéos avec récompense restent proposées si tu le souhaites) et « 20 indices » (consommable). TecKnologikS ne reçoit aucune donnée de paiement. Tu peux restaurer tes achats depuis la boutique de l’app.</p>

      <h2>8. Autorisations</h2>
      <p>Furrow ne demande aucune autorisation autre que le suivi publicitaire : ni localisation, ni photos, ni caméra, ni micro, ni notifications.</p>

      <h2>9. Prestataires</h2>
      <div class="table-wrap"><table>
        <thead><tr><th>Prestataire</th><th>Rôle</th></tr></thead>
        <tbody>
          <tr><td>Google LLC / Google Ireland Ltd</td><td>Publicité (AdMob) et formulaire de consentement (User Messaging Platform)</td></tr>
          <tr><td>Apple Inc.</td><td>App Store, achats intégrés, iCloud, Game Center, App Tracking Transparency</td></tr>
          <tr><td>GitHub, Inc. (États-Unis)</td><td>Hébergement de ce site (données techniques de connexion, comme l’adresse IP)</td></tr>
        </tbody>
      </table></div>
      <p>Certains prestataires sont situés hors de l’Union européenne. Ces transferts sont encadrés par les garanties prévues par le RGPD (notamment le Data Privacy Framework UE–États-Unis ou des clauses contractuelles types).</p>

      <h2>10. Bases légales</h2>
      <ul>
        <li>Ton consentement : publicité personnalisée, identifiant publicitaire, et stockage ou lecture d’informations sur ton appareil à des fins publicitaires.</li>
        <li>Notre intérêt légitime : afficher des pubs non personnalisées qui gardent le jeu gratuit, les mesurer et les protéger contre la fraude.</li>
      </ul>

      <h2>11. Durées de conservation</h2>
      <ul>
        <li>Données sur ton téléphone : jusqu’à la suppression de l’app.</li>
        <li>Données iCloud : conservées par Apple dans ton compte jusqu’à ce que tu les supprimes.</li>
        <li>Données publicitaires : conservées par Google selon ses propres règles.</li>
        <li>Données Game Center : conservées par Apple selon ses propres règles.</li>
      </ul>

      <h2 id="12-changer">12. Changer tes choix et supprimer tes données</h2>
      <ul>
        <li><strong>Identifiant publicitaire :</strong> Réglages iOS → Confidentialité et sécurité → Suivi, puis désactive Furrow.</li>
        <li><strong>Consentement pour la publicité (EEE, Royaume-Uni, Suisse) :</strong> utilise l’option « confidentialité » de la liste des jeux pour rouvrir le formulaire et modifier ou retirer ton choix à tout moment.</li>
        <li><strong>Game Center :</strong> déconnecte-toi dans Réglages iOS → Game Center.</li>
        <li><strong>iCloud :</strong> désactive iCloud pour Furrow dans Réglages iOS → ton nom → iCloud.</li>
        <li><strong>Progression :</strong> supprimer l’app efface tout ce qu’elle a stocké sur ton téléphone.</li>
      </ul>
      <p>TecKnologikS n’a ni compte ni base d’utilisateurs : il n’y a rien d’autre à supprimer de notre côté.</p>

      <h2>13. Tes droits</h2>
      <p>Tu disposes d’un droit d’accès, de rectification, d’effacement, d’opposition, de limitation et de portabilité, ainsi que du droit de retirer ton consentement. Pour les exercer, écris à <a href="mailto:{MAIL}">{MAIL}</a>. Pour les données détenues par Google ou Apple, tu peux aussi les contacter directement. Tu peux introduire une réclamation auprès de la CNIL : <a href="https://www.cnil.fr">www.cnil.fr</a>.</p>

      <h2>14. Enfants</h2>
      <p>Furrow ne s’adresse pas spécifiquement aux moins de 13 ans. TecKnologikS ne collecte sciemment aucune donnée personnelle d’enfants.</p>

      <h2>15. Ce site</h2>
      <p>Ce site ne dépose aucun cookie et ne charge aucune ressource tierce.</p>

      <h2>16. Modifications</h2>
      <p>Si cette politique change, la date en haut de la page sera mise à jour.</p>
    </main>""",
}

SUPPORT = {
    "en": f"""    <main class="doc">
      <h1>Support</h1>
      <p>A question, a bug, an idea? Write to <a href="mailto:{MAIL}">{MAIL}</a>. Tell us your iPhone model and iOS version if something goes wrong.</p>

      <h2>Frequently asked questions</h2>
      <h3>How do I restore a purchase?</h3>
      <p>Open the shop in the app and use the restore purchases button. You need to be signed in with the Apple Account you bought with.</p>
      <h3>How do I get my progress back on another device?</h3>
      <p>Sign in to the same iCloud account on both devices and make sure iCloud is enabled for Furrow in iOS Settings. Your progress, opened games and purchased hints sync through iCloud.</p>
      <h3>How do I change my ad choices?</h3>
      <p>Use the “privacy” option in the games list. See also <a href="privacy.html#12-changing">“Changing your choices” in the privacy policy</a>.</p>
      <h3>The leaderboard does not work</h3>
      <p>Game Center is optional. Check that you are signed in to Game Center in iOS Settings, then tap the leaderboard button again. The score is your total number of completed levels.</p>
    </main>""",
    "fr": f"""    <main class="doc">
      <h1>Support</h1>
      <p>Une question, un bug, une idée ? Écris à <a href="mailto:{MAIL}">{MAIL}</a>. Si quelque chose ne marche pas, indique ton modèle d’iPhone et ta version d’iOS.</p>

      <h2>Questions fréquentes</h2>
      <h3>Comment restaurer un achat ?</h3>
      <p>Ouvre la boutique dans l’app et utilise le bouton de restauration des achats. Tu dois être connecté avec le compte Apple utilisé pour l’achat.</p>
      <h3>Comment retrouver ma progression sur un autre appareil ?</h3>
      <p>Connecte-toi au même compte iCloud sur les deux appareils et vérifie qu’iCloud est activé pour Furrow dans les Réglages iOS. Ta progression, tes jeux ouverts et tes indices achetés se synchronisent via iCloud.</p>
      <h3>Comment changer mes choix pour la publicité ?</h3>
      <p>Utilise l’option « confidentialité » de la liste des jeux. Voir aussi <a href="confidentialite.html#12-changer">« Changer tes choix » dans la politique de confidentialité</a>.</p>
      <h3>Le classement ne marche pas</h3>
      <p>Game Center est facultatif. Vérifie que tu es connecté à Game Center dans les Réglages iOS, puis touche à nouveau le bouton du classement. Le score est ton nombre total de niveaux réussis.</p>
    </main>""",
}

LEGAL = {
    "en": f"""    <main class="doc">
      <h1>Legal notice</h1>
      <h2>Publisher</h2>
      <p>TecKnologikS<br>Contact: <a href="mailto:{MAIL}">{MAIL}</a></p>
      <p>Publication director: TecKnologikS</p>
      <h2>Website hosting</h2>
      <p>GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, United States — github.com.</p>
      <h2>Intellectual property</h2>
      <p>The texts, visuals and code of Furrow are the property of the publisher. App Store and Game Center are trademarks of Apple Inc.; Google AdMob is a trademark of Google LLC.</p>
      <h2>Personal data</h2>
      <p>See the <a href="privacy.html">privacy policy</a>. This website sets no cookies.</p>
    </main>""",
    "fr": f"""    <main class="doc">
      <h1>Mentions légales</h1>
      <h2>Éditeur</h2>
      <p>TecKnologikS<br>Contact : <a href="mailto:{MAIL}">{MAIL}</a></p>
      <p>Directeur de la publication : TecKnologikS</p>
      <h2>Hébergement</h2>
      <p>GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis — github.com.</p>
      <h2>Propriété intellectuelle</h2>
      <p>Les textes, visuels et le code de Furrow sont la propriété de l’éditeur. App Store et Game Center sont des marques d’Apple Inc. ; Google AdMob est une marque de Google LLC.</p>
      <h2>Données personnelles</h2>
      <p>Voir la <a href="confidentialite.html">politique de confidentialité</a>. Ce site ne dépose aucun cookie.</p>
    </main>""",
}

META = {
    "home": {"en": ("Furrow: Brow Puzzles — nearly 60 logic puzzles", "Furrow is a collection of nearly 60 logic and deduction puzzles for iPhone, with animated brows that react to every move."),
             "fr": ("Furrow: Brow Puzzles — près de 60 jeux de logique", "Furrow est une collection de près de 60 jeux de logique et de déduction pour iPhone, avec des sourcils animés qui réagissent à chaque coup.")},
    "privacy": {"en": ("Privacy policy — Furrow", "How Furrow handles your data: local progress, iCloud, Game Center, Google AdMob ads, consent, in-app purchases."),
                "fr": ("Politique de confidentialité — Furrow", "Comment Furrow traite tes données : progression locale, iCloud, Game Center, pubs Google AdMob, consentement, achats intégrés.")},
    "support": {"en": ("Support — Furrow", "Contact and frequently asked questions."),
                "fr": ("Support — Furrow", "Contact et questions fréquentes.")},
    "legal": {"en": ("Legal notice — Furrow", "Publisher and hosting of the Furrow website."),
              "fr": ("Mentions légales — Furrow", "Éditeur et hébergeur du site de Furrow.")},
}

BODIES = {"home": HOME, "privacy": PRIVACY, "support": SUPPORT, "legal": LEGAL}

for lang in ("en", "fr"):
    for page, bodies in BODIES.items():
        title, desc = META[page][lang]
        path = OUT / PAGES[lang][page] if lang == "en" else OUT / "fr" / PAGES[lang][page]
        path.write_text(render(lang, page, title, desc, bodies[lang]), encoding="utf-8")
        print("wrote", path.relative_to(OUT))
