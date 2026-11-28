#!/usr/bin/env python3
"""Privacy policy & support pages for Bus Tangle, one per language, adapted from the Sudoku pages
(same wording, our name, our purchase, our date). Writes index.html and <lang>/index.html here.

    python3 build.py [path to sudoku-support checkout]
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/code-renk/products/sudoku/support")
BASE = "/bus-tangle-support/"

# lang: (date line old, new), (purchase phrase old, new)
LANGS = {
    "en": (("July 28, 2026", "November 28, 2026"), ("The optional Premium purchase", "The optional Full Game purchase")),
    "de": (("28. Juli 2026", "28. November 2026"), ("Der optionale Premium-Kauf", "Der optionale Kauf der Vollversion")),
    "es": (("28 de julio de 2026", "28 de noviembre de 2026"), ("La compra opcional Premium", "La compra opcional del juego completo")),
    "fr": (("28 juillet 2026", "28 novembre 2026"), ("L’achat facultatif Premium", "L’achat facultatif du jeu complet")),
    "it": (("28 luglio 2026", "28 novembre 2026"), ("L’acquisto facoltativo Premium", "L’acquisto facoltativo del gioco completo")),
    "ja": (("2026年7月28日", "2026年11月28日"), ("任意のPremium購入", "任意のフル版購入")),
    "ko": (("2026년 7월 28일", "2026년 11월 28일"), ("선택 사항인 Premium 구입", "선택 사항인 정식판 구입")),
    "pt-br": (("28 de julho de 2026", "28 de novembro de 2026"), ("A compra opcional Premium", "A compra opcional do jogo completo")),
    "ru": (("28 июля 2026", "28 ноября 2026"), ("Необязательная покупка Premium", "Необязательная покупка полной версии")),
    "uk": (("28 липня 2026", "28 листопада 2026"), ("Необовʼязкова покупка Premium", "Необовʼязкова покупка повної версії")),
    "zh-hans": (("2026年7月28日", "2026年11月28日"), ("可选的 Premium 购买", "可选的完整版购买")),
}
NAMES = [("en", "English"), ("ru", "Русский"), ("uk", "Українська"), ("kk", "Қазақша"), ("de", "Deutsch"), ("fr", "Français"),
         ("es", "Español"), ("pt-br", "Português (BR)"), ("it", "Italiano"), ("ja", "日本語"), ("ko", "한국어"), ("zh-hans", "简体中文")]


def nav(current):
    links = []
    for code, name in NAMES:
        href = BASE if code == "en" else f"{BASE}{code}/"
        links.append(f"<strong>{name}</strong>" if code == current else f'<a href="{href}">{name}</a>')
    return "<nav>" + " · ".join(links) + "</nav>"


def adapt(html, lang, date, purchase):
    out = html
    for old, new in [("Sudoku Learn &amp; Play — ", "Bus Tangle — "),
                     ("<h1>Sudoku Learn &amp; Play: No&nbsp;Ads</h1>", "<h1>Bus Tangle</h1>"),
                     ("<strong>Sudoku Learn &amp; Play: No Ads</strong>", "<strong>Bus Tangle</strong>"),
                     date, purchase]:
        assert old in out, (lang, old)
        out = out.replace(old, new)
    out = "\n".join(l for l in out.split("\n") if "sudoku.renk-design.com" not in l)
    start, end = out.index("<nav>"), out.index("</nav>") + len("</nav>")
    out = out[:start] + nav(lang) + out[end:]
    assert "sudoku" not in out.lower() and "premium" not in out.lower(), lang
    return out


def write(lang, html):
    path = os.path.join(HERE, "index.html") if lang == "en" else os.path.join(HERE, lang, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)


ru = None
for lang, (date, purchase) in LANGS.items():
    src = os.path.join(SRC, "index.html" if lang == "en" else f"{lang}/index.html")
    html = adapt(open(src, encoding="utf-8").read(), lang, date, purchase)
    if lang == "ru":
        ru = html
    write(lang, html)

# Kazakh: the Sudoku site has none, so it is translated here from the Russian page.
KK = [
    ('<html lang="ru">', '<html lang="kk">'),
    ("Bus Tangle — Политика конфиденциальности и поддержка", "Bus Tangle — Құпиялылық саясаты және қолдау"),
    ("Политика конфиденциальности и поддержка · Дата вступления в силу: 28 ноября 2026",
     "Құпиялылық саясаты және қолдау · Күшіне ену күні: 2026 жылғы 28 қараша"),
    ("<h2>Политика конфиденциальности</h2>", "<h2>Құпиялылық саясаты</h2>"),
    ("(«Приложение») построено на простом принципе: ваши данные — не наше дело.",
     "(«Қолданба») қарапайым қағидаға негізделген: сіздің деректеріңіз бізге қатысы жоқ."),
    ("<strong>Что мы собираем: ничего.</strong>", "<strong>Біз не жинаймыз: ештеңе.</strong>"),
    ("В Приложении нет рекламы и рекламных SDK.", "Қолданбада жарнама да, жарнамалық SDK да жоқ."),
    ("В Приложении нет аналитики и никакого трекинга.", "Қолданбада аналитика да, ешқандай бақылау да жоқ."),
    ("Приложение не требует аккаунта и никогда не запрашивает персональные данные.",
     "Қолданба аккаунтты талап етпейді және ешқашан жеке деректерді сұрамайды."),
    ("Приложение работает полностью офлайн и не делает собственных сетевых запросов.",
     "Қолданба толықтай офлайн жұмыс істейді және өзі желіге сұраныс жібермейді."),
    ("Прогресс, статистика и настройки хранятся только на вашем устройстве (и в вашей личной резервной копии iCloud, к которой у нас нет доступа).",
     "Прогресс, статистика және баптаулар тек құрылғыңызда сақталады (және iCloud-тағы жеке сақтық көшірмеңізде — оған біздің қолжетімділігіміз жоқ)."),
    ("<strong>Встроенные покупки.</strong> Необязательная покупка полной версии полностью обрабатывается Apple через App&nbsp;Store. Мы не получаем и не храним ваши платёжные данные. К транзакции применяется политика конфиденциальности Apple:",
     "<strong>Қолданба ішіндегі сатып алулар.</strong> Толық нұсқаны қосымша сатып алуды толығымен Apple App&nbsp;Store арқылы өңдейді. Біз төлем деректеріңізді алмаймыз және сақтамаймыз. Транзакцияға Apple-дың құпиялылық саясаты қолданылады:"),
    ("<strong>Дети.</strong> Приложение не собирает данные ни у кого, включая детей.",
     "<strong>Балалар.</strong> Қолданба ешкімнен, соның ішінде балалардан да, деректер жинамайды."),
    ("<strong>Изменения.</strong> Если политика когда-нибудь изменится, обновлённая версия будет опубликована по этому адресу с новой датой вступления в силу.",
     "<strong>Өзгерістер.</strong> Егер саясат өзгерсе, жаңартылған нұсқасы осы мекенжайда күшіне енудің жаңа күнімен жарияланады."),
    ("<h2>Поддержка</h2>", "<h2>Қолдау</h2>"),
    ("Вопросы, сообщения об ошибках и пожелания:", "Сұрақтар, қателер туралы хабарлар немесе ұсыныстар:"),
]
kk = ru
for old, new in KK:
    assert old in kk, ("kk", old)
    kk = kk.replace(old, new)
start, end = kk.index("<nav>"), kk.index("</nav>") + len("</nav>")
kk = kk[:start] + nav("kk") + kk[end:]
write("kk", kk)
print("ok:", ", ".join(c for c, _ in NAMES))
