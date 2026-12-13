"""Download class images up to the target count using icrawler engines.

Usage:
    poetry run python -m src.data.01_download
"""

from __future__ import annotations

import time
from collections.abc import Callable
from pathlib import Path
from typing import Any

from icrawler.builtin import (
    BaiduImageCrawler,
    BingImageCrawler,
    FlickrImageCrawler,
    GoogleImageCrawler,
)

from src.utils import IMAGE_EXTENSIONS, PROJECT_ROOT, RAW_DIR, count_images

OUTPUT_DIR = RAW_DIR

TARGET_COUNT = 220
WAIT_SECONDS = 2.5

# Tarih filtreleri: Google icin farkli yillar kullanilir (daha cesitli sonuclar)
# (baslangic_yil, baslangic_ay, baslangic_gun), (bitis_yil, bitis_ay, bitis_gun)
DATE_FILTERS = [
    ((2020, 1, 1), (2020, 12, 31)),
    ((2021, 1, 1), (2021, 12, 31)),
    ((2022, 1, 1), (2022, 12, 31)),
    ((2023, 1, 1), (2023, 12, 31)),
    ((2024, 1, 1), (2024, 12, 31)),
]

ENGINES = {
    "google": True,
    "bing": True,
    "baidu": True,
    # Flickr icrawler API key ister; FLICKR_API_KEY env yoksa sessizce 0 indirir.
    # .env'e FLICKR_API_KEY ekledikten sonra True yap.
    "flickr": False,
}

# -------------------------------------------------------------------
# SELECTED CLASSES / SECILEN SINIFLAR
# Bos birakilirsa TUM 30 sinif taranir.
# -------------------------------------------------------------------
SELECTED: list[str] = []  # bos = hepsi

# -------------------------------------------------------------------
# FOOD LIST / YEMEK LISTESI
# Her yemek icin coklu dil ve coklu aci kullanilir.
# -------------------------------------------------------------------
FOODS = {
    # =================================================================
    # CORBALAR
    # =================================================================
    "mercimek_corbasi": [
        "mercimek çorbası",
        "kırmızı mercimek",
        "türk mutfağı mercimek",
        "anadolu mercimek çorbası",
        "kış çorbası mercimek",
        "sıcak çorba mercimek",
        "refika mercimek çorbası",
        "nefis yemek mercimek",
        "mercimek çorbası porsiyon",
        "tek kişilik mercimek çorbası",
        "turkish red lentil",
        "lentil soup authentic",
        "best lentil soup",
        "easy lentil soup",
        "lentil soup winter",
        "lentil soup traditional",
        "Linsensuppe original",
        "soupe lentilles traditionnelle",
        "sopa lentejas casera",
        "zuppa lenticchie tradizionale",
    ],
    "domates_corbasi": [
        "domates çorbası",
        "kremalı domates çorbası",
        "türk mutfağı domates çorbası",
        "ege domates çorbası",
        "fesleğenli domates",
        "sarımsaklı domates çorbası",
        "refika domates çorbası",
        "nefis yemek domates",
        "domates çorbası porsiyon",
        "tek kişilik domates",
        "turkish tomato soup",
        "tomato soup authentic",
        "creamy tomato soup",
        "best tomato soup",
        "tomato soup winter",
        "Tomatensuppe original",
        "soupe tomates traditionnelle",
        "sopa tomate casera",
    ],
    "tavuk_suyu_corba": [
        "tavuk suyu çorba",
        "tavuk çorbası şehriyeli",
        "türk mutfağı tavuk çorbası",
        "anadolu tavuk çorbası",
        "limonlu tavuk çorbası",
        "sebzeli tavuk çorbası",
        "refika tavuk çorbası",
        "nefis yemek tavuk çorbası",
        "tavuk çorbası porsiyon",
        "tek kişilik tavuk çorbası",
        "turkish chicken soup",
        "chicken soup authentic",
        "best chicken soup",
        "easy chicken soup",
        "chicken noodle soup",
        "Hühnersuppe original",
        "soupe poulet traditionnelle",
        "sopa pollo casera",
    ],
    # =================================================================
    # ANA YEMEK - ET VE TAVUK
    # =================================================================
    "izgara_tavuk": [
        "ızgara tavuk",
        "tavuk göğsü ızgara",
        "tavuk but ızgara",
        "baharatlı tavuk ızgara",
        "limonlu tavuk ızgara",
        "türk usulü tavuk",
        "refika ızgara tavuk",
        "nefis yemek tavuk",
        "ızgara tavuk porsiyon",
        "tek kişilik ızgara tavuk",
        "grilled chicken",
        "grilled chicken authentic",
        "best grilled chicken",
        "easy grilled chicken",
        "grilled chicken dinner",
        "Grillhähnchen original",
        "poulet grillé traditionnel",
        "pollo parrilla casero",
    ],
    "kofte": [
        "köfte",
        "ızgara köfte",
        "türk köftesi",
        "baharatlı köfte",
        "soğanlı köfte",
        "maydanozlu köfte",
        "refika köfte",
        "nefis yemek köfte",
        "oktay usta köfte",
        "köfte porsiyon",
        "tek kişilik köfte",
        "turkish meatballs",
        "turkish kofte authentic",
        "best meatballs",
        "easy meatballs",
        "Frikadellen original",
        "boulettes traditionnelles",
        "albondigas caseras",
        "polpette tradizionali",
    ],
    "kuru_fasulye": [
        "kuru fasulye",
        "etli kuru fasulye",
        "türk usulü kuru fasulye",
        "güveçte kuru fasulye",
        "refika kuru fasulye",
        "nefis yemek kuru fasulye",
        "kuru fasulye porsiyon",
        "turkish white bean stew",
        "kuru fasulye authentic",
        "best white bean stew",
        "weiße Bohnen Eintopf",
        "haricots blancs sauce tomate",
    ],
    "etli_nohut": [
        "etli nohut",
        "kuzu etli nohut",
        "dana etli nohut",
        "salçalı nohut",
        "soğanlı nohut",
        "baharatlı nohut",
        "refika etli nohut",
        "nefis yemek nohut",
        "etli nohut porsiyon",
        "tek kişilik etli nohut",
        "chickpea stew meat",
        "chickpea stew authentic",
        "best chickpea stew",
        "easy chickpea stew",
        "Kichererbsen original",
        "ragoût pois chiches",
        "guiso garbanzos casero",
        "stufato ceci tradizionale",
    ],
    "karniyarik": [
        "karnıyarık",
        "fırında karnıyarık",
        "kıymalı karnıyarık",
        "domatesli karnıyarık",
        "biberli karnıyarık",
        "refika karnıyarık",
        "nefis yemek karnıyarık",
        "oktay usta karnıyarık",
        "karnıyarık porsiyon",
        "tek kişilik karnıyarık",
        "turkish stuffed eggplant",
        "karniyarik authentic",
        "best stuffed eggplant",
        "easy stuffed eggplant",
        "gefüllte Auberginen original",
        "aubergines farcies",
        "berenjenas rellenas caseras",
        "melanzane ripiene",
    ],
    "manti": [
        "mantı",
        "türk mantısı",
        "el açması mantı",
        "yoğurtlu mantı",
        "sarımsaklı mantı",
        "tereyağlı mantı",
        "refika mantı",
        "nefis yemek mantı",
        "oktay usta mantı",
        "mantı porsiyon",
        "tek kişilik mantı",
        "turkish manti",
        "turkish dumplings authentic",
        "best manti",
        "easy manti",
        "türkische Teigtaschen original",
        "raviolis turcs",
        "manti yogur casero",
        "manti yogurt tradizionale",
    ],
    # =================================================================
    # ANA YEMEK - SEBZE
    # =================================================================
    "zeytinyagli_fasulye": [
        "zeytinyağlı fasulye",
        "yeşil fasulye zeytinyağlı",
        "domatesli fasulye",
        "soğanlı fasulye",
        "sarımsaklı fasulye",
        "refika zeytinyağlı fasulye",
        "nefis yemek fasulye",
        "zeytinyağlı fasulye porsiyon",
        "tek kişilik fasulye",
        "turkish green beans",
        "green beans olive oil authentic",
        "best green beans",
        "easy green beans",
        "grüne Bohnen original",
        "haricots verts traditionnels",
        "judías verdes caseras",
        "fagiolini tradizionali",
    ],
    "yaprak_sarma": [
        "yaprak sarma",
        "zeytinyağlı yaprak sarma",
        "etli yaprak sarma",
        "asma yaprağı sarma",
        "refika yaprak sarma",
        "nefis yemek yaprak sarma",
        "yaprak sarma porsiyon",
        "turkish stuffed grape leaves",
        "dolma authentic",
        "best stuffed vine leaves",
        "gefüllte Weinblätter original",
        "feuilles de vigne farcies",
    ],
    "hamsi_tava": [
        "hamsi tava",
        "kızarmış hamsi",
        "mısır unlu hamsi tava",
        "karadeniz hamsi tava",
        "refika hamsi tava",
        "nefis yemek hamsi tava",
        "hamsi tava porsiyon",
        "turkish fried anchovies",
        "fried anchovies authentic",
        "best fried anchovies",
        "gebratene Sardellen",
        "anchois frits",
    ],
    "kisir": [
        "kısır",
        "türk kısırı",
        "maydanozlu kısır",
        "salçalı kısır",
        "limonlu kısır",
        "nar ekşili kısır",
        "refika kısır",
        "nefis yemek kısır",
        "oktay usta kısır",
        "kısır porsiyon",
        "tek kişilik kısır",
        "turkish kisir",
        "turkish bulgur salad authentic",
        "best kisir",
        "easy kisir",
        "Bulgursalat original",
        "salade boulgour",
        "ensalada bulgur casera",
        "insalata bulgur",
    ],
    "firin_sebze": [
        "fırında sebze",
        "fırında karışık sebze",
        "zeytinyağlı fırın sebze",
        "baharatlı fırın sebze",
        "refika fırın sebze",
        "nefis yemek fırın sebze",
        "fırında sebze porsiyon",
        "tek kişilik fırın sebze",
        "roasted vegetables",
        "oven roasted vegetables authentic",
        "best roasted vegetables",
        "easy roasted vegetables",
        "Ofengemüse original",
        "légumes rôtis",
        "verduras horno caseras",
        "verdure forno",
    ],
    # =================================================================
    # HAMUR ISLERI
    # =================================================================
    "pizza": [
        "pizza",
        "pizza margherita",
        "pepperoni pizza",
        "pizza dilimi",
        "bütün pizza",
        "pizza porsiyon",
        "ev yapımı pizza",
        "italyan pizza",
        "taş fırın pizza",
        "best pizza",
        "easy pizza",
        "homemade pizza",
        "authentic pizza",
        "italian pizza original",
        "Pizza original",
        "pizza traditionnelle",
        "pizza casera",
        "pizza tradizionale",
        "pizza napoletana",
    ],
    "lahmacun": [
        "lahmacun",
        "ev yapımı lahmacun",
        "taş fırın lahmacun",
        "çıtır lahmacun",
        "refika lahmacun",
        "nefis yemek lahmacun",
        "lahmacun porsiyon",
        "turkish lahmacun",
        "turkish flatbread meat",
        "lahmacun authentic",
        "türkische Pizza lahmacun",
        "lahmacun traditionnel",
    ],
    "borek": [
        "börek",
        "su böreği",
        "sigara böreği",
        "peynirli börek",
        "ıspanaklı börek",
        "kıymalı börek",
        "patatesli börek",
        "refika börek",
        "nefis yemek börek",
        "oktay usta börek",
        "börek porsiyon",
        "tek kişilik börek",
        "turkish borek",
        "turkish pastry authentic",
        "best turkish borek",
        "easy borek",
        "türkisches Gebäck original",
        "börek turc",
        "borek turco casero",
        "borek turca tradizionale",
    ],
    "simit": [
        "simit",
        "türk simidi",
        "susamlı simit",
        "sokak simidi",
        "çıtır simit",
        "refika simit",
        "nefis yemek simit",
        "simit porsiyon",
        "turkish simit",
        "turkish sesame bagel",
        "simit authentic",
        "türkischer Sesamring",
        "simit turc",
    ],
    "gozleme": [
        "gözleme",
        "peynirli gözleme",
        "ıspanaklı gözleme",
        "patatesli gözleme",
        "kıymalı gözleme",
        "yumurtalı gözleme",
        "refika gözleme",
        "nefis yemek gözleme",
        "oktay usta gözleme",
        "gözleme porsiyon",
        "tek kişilik gözleme",
        "turkish gozleme",
        "turkish flatbread authentic",
        "best turkish gozleme",
        "easy gozleme",
        "türkische Fladenbrot original",
        "gozleme turc",
        "gozleme turco casero",
        "gozleme turca",
    ],
    # =================================================================
    # PILAV VE MAKARNA
    # =================================================================
    "pirinc_pilavi": [
        "pirinç pilavı",
        "şehriyeli pilav",
        "tereyağlı pilav",
        "tavuklu pilav",
        "nohutlu pilav",
        "sebzeli pilav",
        "refika pilav",
        "nefis yemek pilav",
        "oktay usta pilav",
        "pilav porsiyon",
        "tek kişilik pilav",
        "turkish rice pilaf",
        "turkish rice authentic",
        "best turkish rice",
        "easy rice pilaf",
        "türkischer Reis original",
        "riz pilaf turc",
        "arroz pilaf casero",
        "riso pilaf",
    ],
    "bulgur_pilavi": [
        "bulgur pilavı",
        "domatesli bulgur pilavı",
        "salçalı bulgur pilavı",
        "soğanlı bulgur pilavı",
        "biberli bulgur pilavı",
        "sebzeli bulgur pilavı",
        "refika bulgur pilavı",
        "nefis yemek bulgur",
        "bulgur pilavı porsiyon",
        "tek kişilik bulgur pilavı",
        "turkish bulgur pilaf",
        "bulgur pilaf authentic",
        "best bulgur pilaf",
        "easy bulgur pilaf",
        "Bulgur Pilaw original",
        "pilaf boulgour",
        "pilaf bulgur casero",
        "pilaf bulgur",
    ],
    "patates_kizartmasi": [
        "patates kızartması",
        "çıtır patates kızartması",
        "baharatlı patates kızartması",
        "fırın patates",
        "elma dilim patates",
        "refika patates kızartması",
        "nefis yemek patates",
        "patates kızartması porsiyon",
        "tek kişilik patates kızartması",
        "french fries",
        "french fries authentic",
        "best french fries",
        "easy french fries",
        "crispy french fries",
        "homemade french fries",
        "Pommes frites original",
        "frites traditionnelles",
        "patatas fritas caseras",
        "patatine fritte tradizionali",
        "chips british",
    ],
    "midye": [
        "midye",
        "midye tava",
        "midye dolma",
        "soslu midye",
        "kızarmış midye",
        "sarımsaklı midye",
        "refika midye",
        "nefis yemek midye",
        "midye porsiyon",
        "tek kişilik midye",
        "mussels",
        "mussels authentic",
        "best mussels",
        "easy mussels",
        "fried mussels",
        "stuffed mussels",
        "garlic mussels",
        "Muscheln original",
        "moules traditionnelles",
        "mejillones caseros",
        "cozze tradizionali",
    ],
    # =================================================================
    # KAHVALTILIK
    # =================================================================
    "omlet": [
        "omlet",
        "peynirli omlet",
        "sebzeli omlet",
        "mantarlı omlet",
        "sucuklu omlet",
        "kaşarlı omlet",
        "refika omlet",
        "nefis yemek omlet",
        "omlet porsiyon",
        "tek kişilik omlet",
        "omelette",
        "cheese omelette authentic",
        "best omelette",
        "easy omelette",
        "french omelette original",
        "Omelett original",
        "omelette française",
        "tortilla francesa casera",
        "omelette italiana",
        "omelette breakfast",
    ],
    "pankek": [
        "pankek",
        "ballı pankek",
        "çilekli pankek",
        "çikolatalı pankek",
        "muzlu pankek",
        "yaban mersinli pankek",
        "refika pankek",
        "nefis yemek pankek",
        "pankek porsiyon",
        "tek kişilik pankek",
        "pancakes",
        "fluffy pancakes authentic",
        "best pancakes",
        "easy pancakes",
        "american pancakes original",
        "Pfannkuchen original",
        "pancakes françaises",
        "tortitas americanas caseras",
        "pancake americani",
        "pancake breakfast",
    ],
    "avokado_tost": [
        "avokado tost",
        "yumurtalı avokado tost",
        "domatesli avokado tost",
        "feta peynirli avokado tost",
        "avokado tost porsiyon",
        "tek kişilik avokado tost",
        "avocado toast",
        "avocado toast authentic",
        "best avocado toast",
        "easy avocado toast",
        "avocado toast breakfast",
        "avocado toast egg",
        "Avocado Toast original",
        "toast avocat",
        "tostada aguacate casera",
        "toast avocado",
        "homemade avocado toast",
        "healthy avocado toast",
    ],
    # =================================================================
    # TATLILAR
    # =================================================================
    "kek": [
        "kek",
        "çikolatalı kek",
        "vanilyalı kek",
        "meyveli kek",
        "havuçlu kek",
        "fındıklı kek",
        "refika kek",
        "nefis yemek kek",
        "oktay usta kek",
        "kek porsiyon",
        "tek kişilik kek",
        "kek dilimi",
        "cake",
        "chocolate cake authentic",
        "best cake",
        "easy cake",
        "homemade cake",
        "Kuchen original",
        "gâteau original",
        "pastel chocolate casero",
        "torta cioccolato",
        "birthday cake",
    ],
    "kurabiye": [
        "kurabiye",
        "un kurabiyesi",
        "cevizli kurabiye",
        "çikolatalı kurabiye",
        "fındıklı kurabiye",
        "bademli kurabiye",
        "refika kurabiye",
        "nefis yemek kurabiye",
        "oktay usta kurabiye",
        "kurabiye porsiyon",
        "tek kişilik kurabiye",
        "cookies",
        "turkish cookies authentic",
        "best cookies",
        "easy cookies",
        "homemade cookies",
        "Kekse original",
        "biscuits original",
        "galletas caseras",
        "biscotti fatti in casa",
        "turkish biscuits",
    ],
    "sutlac": [
        "sütlaç",
        "fırında sütlaç",
        "fındıklı sütlaç",
        "tarçınlı sütlaç",
        "kremalı sütlaç",
        "vanilyalı sütlaç",
        "refika sütlaç",
        "nefis yemek sütlaç",
        "oktay usta sütlaç",
        "sütlaç porsiyon",
        "tek kişilik sütlaç",
        "turkish rice pudding",
        "rice pudding authentic",
        "best rice pudding",
        "easy rice pudding",
        "homemade rice pudding",
        "Milchreis original",
        "riz au lait original",
        "arroz con leche casero",
        "riso al latte",
        "creamy rice pudding",
    ],
    "baklava": [
        "baklava",
        "fıstıklı baklava",
        "cevizli baklava",
        "gaziantep baklavası",
        "ev yapımı baklava",
        "refika baklava",
        "nefis yemek baklava",
        "baklava porsiyon",
        "turkish baklava",
        "pistachio baklava authentic",
        "best baklava",
        "türkisches Baklava",
        "baklava traditionnel",
    ],
}

def max_index(folder: Path) -> int:
    """Klasordeki en buyuk sayisal dosya adi (ornek: 00123.jpg -> 123)."""
    result = 0
    for p in folder.glob("*.*"):
        if p.suffix.lower() not in IMAGE_EXTENSIONS:
            continue
        try:
            result = max(result, int(p.stem))
        except ValueError:
            continue
    return result


def pick_date_filter(offset: int):
    """
    Offset'e gore tarih filtresi secer (dongu halinde).
    Boylece ayni terim farkli yillarda aranir -> farkli sonuclar.
    """
    if not DATE_FILTERS:
        return None
    return DATE_FILTERS[offset % len(DATE_FILTERS)]


# -------------------------------------------------------------------
# PER-ENGINE DOWNLOAD FUNCTIONS
# -------------------------------------------------------------------
def download_google(folder: Path, query: str, count: int, offset: int, date_filter=None):
    try:
        crawler = GoogleImageCrawler(
            feeder_threads=1,
            parser_threads=1,
            downloader_threads=2,
            storage={"root_dir": str(folder)},
        )
        kwargs = {
            "keyword": query,
            "max_num": count,
            "min_size": (200, 200),
            "file_idx_offset": offset,
        }
        if date_filter:
            kwargs["filters"] = {"date": date_filter}
        crawler.crawl(**kwargs)
    except Exception as e:
        print(f"    Google ERROR: {e}")


def download_bing(folder: Path, query: str, count: int, offset: int):
    try:
        crawler = BingImageCrawler(
            feeder_threads=1,
            parser_threads=1,
            downloader_threads=2,
            storage={"root_dir": str(folder)},
        )
        crawler.crawl(keyword=query, max_num=count, min_size=(200, 200), file_idx_offset=offset)
    except Exception as e:
        print(f"    Bing ERROR: {e}")


def download_baidu(folder: Path, query: str, count: int, offset: int):
    try:
        crawler = BaiduImageCrawler(
            feeder_threads=1,
            parser_threads=1,
            downloader_threads=2,
            storage={"root_dir": str(folder)},
        )
        crawler.crawl(keyword=query, max_num=count, min_size=(200, 200), file_idx_offset=offset)
    except Exception as e:
        print(f"    Baidu ERROR: {e}")


def download_flickr(folder: Path, query: str, count: int, offset: int):
    try:
        crawler = FlickrImageCrawler(
            feeder_threads=1,
            parser_threads=1,
            downloader_threads=2,
            storage={"root_dir": str(folder)},
        )
        crawler.crawl(keyword=query, max_num=count, min_size=(200, 200), file_idx_offset=offset)
    except Exception as e:
        print(f"    Flickr ERROR: {e}")


ENGINE_FUNCTIONS: dict[str, Callable[..., None]] = {
    "google": download_google,
    "bing": download_bing,
    "baidu": download_baidu,
    "flickr": download_flickr,
}


# -------------------------------------------------------------------
# DOWNLOAD UNTIL TARGET
# -------------------------------------------------------------------
def download_until_target(folder: Path, queries: list, target: int, offset: int):
    """
    Her turda mevcut sayiyi kontrol eder.
    Hedefe ulasirsa hemen durur, bir sonraki sinifa gecer.
    """
    if target <= 0:
        return

    active_engines = [name for name, on in ENGINES.items() if on]

    if not active_engines:
        print("    ERROR: No active engines!")
        return

    total_combos = len(active_engines) * len(queries)
    share = max(target // total_combos, 10)

    print(
        f"    {len(active_engines)} engines x {len(queries)} queries = "
        f"{total_combos} combos, ~{share} each"
    )

    idx = 0
    for query in queries:
        current = count_images(folder)
        if current >= target:
            print(f"    Target reached ({current}/{target}), stopping")
            return

        remaining = target - current
        turn_share = min(share, remaining)

        for engine_name in active_engines:
            current = count_images(folder)
            if current >= target:
                print(f"    Target reached ({current}/{target}), stopping")
                return

            remaining = target - current
            engine_share = min(turn_share, remaining)

            engine_fn = ENGINE_FUNCTIONS[engine_name]

            # Google icin tarih filtresi kullan
            if engine_name == "google":
                date_filter = pick_date_filter(idx)
                engine_fn(folder, query, engine_share, offset + idx * 100000, date_filter)
            else:
                engine_fn(folder, query, engine_share, offset + idx * 100000)

            idx += 1
            time.sleep(WAIT_SECONDS)

        after = count_images(folder)
        if after >= target:
            print(f"    Target reached: {after}/{target}")
            return

    final = count_images(folder)
    print(f"    Loop finished, current: {final}/{target}")


# -------------------------------------------------------------------
# MAIN
# -------------------------------------------------------------------
def main():
    print(f"Project root : {PROJECT_ROOT}")
    print(f"Output dir   : {OUTPUT_DIR}")
    print(f"Output exists: {OUTPUT_DIR.exists()}")
    print(f"Active engines: {[k for k, v in ENGINES.items() if v]}")
    print(f"Selected classes: {len(SELECTED) if SELECTED else 'ALL (30)'}")
    print(f"Target/class : {TARGET_COUNT}")
    print()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    target_list = SELECTED if SELECTED else list(FOODS.keys())

    print(f"{'Class':<25} {'Current':>8} {'Target':>8} {'Status':>10}")
    print("-" * 60)

    plan: list[str] = []

    for class_name in target_list:
        if class_name not in FOODS:
            print(f"[WARN] {class_name}: not in FOODS, skipping")
            continue

        folder = OUTPUT_DIR / class_name
        folder.mkdir(parents=True, exist_ok=True)

        current = count_images(folder)
        missing = TARGET_COUNT - current

        if missing <= 0:
            print(f"{class_name:<25} {current:>8} {TARGET_COUNT:>8} {'DONE':>10}")
            continue

        print(f"{class_name:<25} {current:>8} {TARGET_COUNT:>8} {'MISSING':>10}")
        plan.append(class_name)

    print("-" * 60)
    print(f"Classes to download: {len(plan)}")

    if not plan:
        print("All classes at target.")
        return

    answer = input("\nStart downloading? (y/n): ").strip().lower()
    if answer != "y":
        print("Cancelled.")
        return

    for class_name in plan:
        folder = OUTPUT_DIR / class_name
        before = count_images(folder)
        offset = max_index(folder) + 1

        print(f"\n[{class_name}] start={before}, target={TARGET_COUNT}, offset={offset}")

        download_until_target(folder, FOODS[class_name], TARGET_COUNT, offset)

        after = count_images(folder)
        print(f"  RESULT: {before} -> {after} (+{after - before})")

    print("\nDownload finished.")
    print("Next step: poetry run python -m src.data.02_filter_broken")


if __name__ == "__main__":
    main()
