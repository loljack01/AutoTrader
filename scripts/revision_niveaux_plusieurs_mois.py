"""Revision des niveaux FCE1 « plusieurs mois » sur le contrat courant (regle 97, decision du 21/12/2026).

Chaque contact cite dans la raison d'un niveau est converti un par un :
    prix_converti = prix_FCE1 + (base_actuelle - base_du_jour_du_contact)
base = cloture (reglement) FCE1! journalier continu non ajuste - cloture du CAC 40 cash (fichier Euronext).
La zone revisee va du plus bas au plus haut des contacts convertis ; le niveau est son milieu (arrondi a 0,5).
Controle independant : plus haut ou plus bas du CAC cash le meme jour + base actuelle (valable seulement si le
contact du FCE1 a eu lieu pendant la seance du cash, 9h00-17h30).
Usage : python3 -W ignore scripts/revision_niveaux_plusieurs_mois.py [--ecrire DATE_SEANCE FIXE_LE]
        --echeance AAAA-MM : date d'echeance du mois et contrat suivant
        --decaler ECART DATE_SEANCE FIXE_LE : recopie le dernier JEU COMPLET decale (regle 98)
"""

import csv, sys, datetime as dt
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import backtest_liquidity_sweep_buy as bt

ROOT = Path(__file__).resolve().parents[1]
CASH = ROOT / "data/euronext/cac40_quotidien_euronext_2024-12-23_2026-12-18.csv"
BASE_ACTUELLE = (
    10.7  # 18/12/2026 : reglement FCE1 (contrat de janvier) 8165 - cloture cash 8154,31
)
D = lambda s: dt.date(*map(int, s.split("-")))

# (ancien niveau, role, importance, horizon texte, [(prix, date, nature)], retires [(texte)], note)
NIVEAUX = [
    (
        8768.5,
        "resistance",
        "forte",
        "plus haut sur 12 mois",
        [(8768.5, "2026-08-07", "sommet")],
        [],
        "",
    ),
    (
        8580.0,
        "resistance",
        "moyenne",
        "sommet de juillet",
        [(8569.5, "2026-07-06", "sommet")],
        [
            "8590 le 14/04 : faux cours (barre 1h de 14h a 8590 entre 8299.5 et 8306, cash au plus haut 8336.05)"
        ],
        "",
    ),
    (
        8410.0,
        "resistance",
        "forte",
        "RESISTANCE PRINCIPALE PLUSIEURS MOIS",
        [(8400.5, "2026-01-14", "sommet"), (8408.5, "2026-11-12", "sommet")],
        ["8420 en decembre continu : sans date, non convertible"],
        "",
    ),
    (
        8215.0,
        "resistance",
        "forte",
        "sommet du 19/11",
        [(8202.0, "2026-11-19", "sommet")],
        [
            "SMA200 8202 et SMA100 8227 du 24/11 : moyennes perimees",
            "8209.5 et 8210.5 : cours du contrat de decembre (le FCE1 continu etait sur novembre, plus haut 8202 a 9h38)",
        ],
        "",
    ),
    (
        8017.5,
        "support",
        "tres forte",
        "SUPPORT PRINCIPAL PLUSIEURS MOIS",
        [
            (8004.5, "2025-12-11", "creux"),
            (8011.0, "2026-01-20", "creux"),
            (8033.0, "2026-02-02", "creux"),
            (8035.0, "2026-09-15", "creux"),
            (8021.0, "2026-10-16", "plafond"),
        ],
        [
            "SMA50 8025 du 24/11 : moyenne perimee",
            "cours 8043 du 24/11 : pas un contact",
        ],
        "",
    ),
    (
        7840.0,
        "support",
        "moyenne",
        "creux du 18/05 et du 20/11",
        [(7813.0, "2026-05-18", "creux"), (7866.5, "2026-11-20", "creux")],
        ["7862.5 le 04/05 : converti 7926.8 (base -53.6, dividendes), hors de la zone"],
        "",
    ),
    (
        7720.0,
        "support",
        "forte",
        "creux d'octobre et de mars",
        [
            (7678.5, "2026-10-08", "creux"),
            (7744.0, "2026-10-23", "creux"),
            (7764.0, "2026-03-09", "creux"),
        ],
        [],
        "",
    ),
    (
        7509.5,
        "support",
        "forte",
        "plus bas sur 12 mois",
        [(7509.5, "2026-03-23", "creux")],
        [],
        "",
    ),
    (
        8513.0,
        "resistance",
        "forte",
        "double sommet de fin aout, depart de la chute du 27/08",
        [
            (8521.5, "2026-08-25", "sommet"),
            (8521.0, "2026-08-26", "sommet"),
            (8515.5, "2026-08-20", "sommet"),
            (8505.5, "2026-08-18", "creux"),
        ],
        [],
        "",
    ),
    (
        8453.0,
        "resistance",
        "moyenne",
        "base du range de fin aout cassee le 27/08",
        [
            (8445.5, "2026-08-20", "creux"),
            (8453.0, "2026-08-25", "creux"),
            (8460.0, "2026-08-21", "creux"),
            (8461.0, "2026-08-24", "creux"),
        ],
        ["8437 (28/08) et 8441 (31/08) : rattaches au niveau 8430"],
        "",
    ),
    (
        8389.0,
        "resistance",
        "forte",
        "TRIPLE SOMMET",
        [
            (8387.0, "2026-09-01", "sommet"),
            (8393.5, "2026-11-13", "sommet"),
            (8389.0, "2026-12-02", "sommet"),
        ],
        [],
        "",
    ),
    (
        8346.0,
        "support",
        "moyenne",
        "creux egaux des 12 et 13/11",
        [
            (8343.5, "2026-11-12", "creux"),
            (8343.5, "2026-11-13", "creux"),
            (8348.5, "2026-08-28", "creux"),
            (8348.0, "2026-11-10", "sommet"),
        ],
        [],
        "",
    ),
    (
        8326.0,
        "support",
        "forte",
        "creux egaux de fin aout",
        [
            (8320.0, "2026-08-27", "creux"),
            (8319.5, "2026-08-31", "creux"),
            (8331.0, "2026-11-16", "creux"),
            (8327.0, "2026-09-07", "sommet"),
            (8330.0, "2026-09-08", "sommet"),
            (8333.0, "2026-11-17", "sommet"),
        ],
        [],
        "",
    ),
    (
        8256.0,
        "support",
        "moyenne",
        "creux egaux de debut septembre, casses le 09/09",
        [
            (8250.0, "2026-09-02", "creux"),
            (8249.5, "2026-09-03", "creux"),
            (8256.5, "2026-09-04", "creux"),
            (8263.0, "2026-09-07", "creux"),
            (8263.5, "2026-09-08", "creux"),
        ],
        [],
        "",
    ),
    (
        8517.0,
        "resistance",
        "forte",
        "sommets de juin a aout",
        [
            (8512.0, "2026-06-15", "sommet"),
            (8519.5, "2026-06-19", "sommet"),
            (8514.5, "2026-07-02", "sommet"),
            (8529.5, "2026-07-03", "sommet"),
            (8512.5, "2026-07-28", "sommet"),
            (8524.0, "2026-07-29", "sommet"),
            (8530.0, "2026-07-30", "sommet"),
            (8521.5, "2026-08-25", "sommet"),
            (8521.0, "2026-08-26", "sommet"),
        ],
        [],
        "",
    ),
    (
        8477.0,
        "resistance",
        "moyenne",
        "sommets de juin-juillet",
        [
            (8490.0, "2026-06-18", "sommet"),
            (8488.5, "2026-07-22", "sommet"),
            (8483.0, "2026-07-27", "sommet"),
            (8467.5, "2026-06-16", "sommet"),
            (8464.5, "2026-07-03", "creux"),
            (8471.0, "2026-07-06", "creux"),
        ],
        [],
        "",
    ),
    (
        8430.0,
        "resistance",
        "moyenne",
        "sommets de fin juin et de fin aout",
        [
            (8430.5, "2026-06-30", "sommet"),
            (8428.5, "2026-06-26", "sommet"),
            (8421.5, "2026-07-01", "sommet"),
            (8437.0, "2026-08-28", "sommet"),
            (8441.0, "2026-08-31", "sommet"),
            (8424.0, "2026-06-19", "creux"),
            (8419.5, "2026-07-30", "creux"),
        ],
        [],
        "",
    ),
    (
        8370.0,
        "pivot",
        "forte",
        "congestion de juin-juillet",
        [
            (8360.5, "2026-06-17", "creux"),
            (8361.5, "2026-06-22", "creux"),
            (8364.0, "2026-07-22", "creux"),
            (8370.0, "2026-06-30", "creux"),
            (8379.5, "2026-06-25", "creux"),
            (8379.5, "2026-07-13", "sommet"),
            (8378.0, "2026-07-17", "sommet"),
        ],
        [],
        "",
    ),
    (
        8322.0,
        "support",
        "forte",
        "creux de juin, juillet et aout",
        [
            (8311.0, "2026-06-23", "creux"),
            (8315.0, "2026-06-24", "creux"),
            (8316.0, "2026-07-21", "creux"),
            (8320.0, "2026-07-15", "creux"),
            (8325.0, "2026-07-01", "creux"),
            (8320.0, "2026-08-27", "creux"),
            (8319.5, "2026-08-31", "creux"),
            (8331.0, "2026-11-16", "creux"),
        ],
        [],
        "",
    ),
    (
        8303.0,
        "pivot",
        "moyenne",
        "sommets de juin et creux de juillet",
        [
            (8297.0, "2026-06-05", "sommet"),
            (8308.5, "2026-06-09", "sommet"),
            (8300.5, "2026-12-02", "sommet"),
            (8301.5, "2026-07-17", "creux"),
            (8299.5, "2026-07-20", "creux"),
        ],
        [],
        "",
    ),
    (
        8275.0,
        "support",
        "forte",
        "creux de juillet",
        [
            (8265.5, "2026-07-09", "creux"),
            (8269.0, "2026-07-13", "creux"),
            (8276.5, "2026-07-14", "creux"),
            (8277.0, "2026-07-16", "creux"),
            (8280.0, "2026-07-24", "creux"),
            (8285.5, "2026-07-10", "creux"),
            (8282.0, "2026-12-02", "creux"),
        ],
        [],
        "",
    ),
    (
        8244.0,
        "support",
        "moyenne",
        "creux de juillet et sommets de juin",
        [
            (8240.0, "2026-07-08", "creux"),
            (8248.0, "2026-06-02", "sommet"),
            (8244.5, "2026-06-10", "sommet"),
            (8243.5, "2026-12-01", "sommet"),
        ],
        [],
        "",
    ),
    (
        8134.0,
        "support",
        "forte",
        "creux de juin, septembre et novembre",
        [
            (8128.5, "2026-06-11", "creux"),
            (8133.0, "2026-06-04", "creux"),
            (8135.5, "2026-06-03", "creux"),
            (8139.0, "2026-06-09", "creux"),
            (8132.0, "2026-09-09", "creux"),
            (8138.5, "2026-11-18", "creux"),
        ],
        [],
        "",
    ),
    (
        8711.0,
        "resistance",
        "moyenne",
        "sommets et creux de debut aout",
        [
            (8717.0, "2026-08-04", "sommet"),
            (8722.0, "2026-08-05", "sommet"),
            (8700.5, "2026-08-10", "creux"),
            (8706.0, "2026-08-11", "creux"),
        ],
        ["8768.5 (07/08) : niveau a part"],
        "",
    ),
    (
        8663.0,
        "resistance",
        "forte",
        "double sommet de fin fevrier et sommets d'aout",
        [
            (8656.0, "2026-02-26", "sommet"),
            (8663.0, "2026-02-27", "sommet"),
            (8655.0, "2026-08-03", "sommet"),
            (8671.5, "2026-08-14", "sommet"),
            (8663.0, "2026-08-17", "sommet"),
        ],
        [],
        "",
    ),
    (
        8178.0,
        "pivot",
        "forte",
        "sommets de decembre 2025 et creux d'avril et du 01/12",
        [
            (8170.5, "2025-12-05", "sommet"),
            (8189.0, "2025-12-19", "sommet"),
            (8166.5, "2026-04-13", "creux"),
            (8171.5, "2026-12-01", "creux"),
        ],
        [
            "8190.5 le 23/09 : converti 8211.1 (base -9.9, confirmee par le cash 8199.66), hors de la zone"
        ],
        "",
    ),
    (
        8079.0,
        "support",
        "moyenne",
        "sommets de mars et mai, creux de decembre 2025 et juin",
        [
            (8068.0, "2026-03-18", "sommet"),
            (8082.5, "2026-05-14", "sommet"),
            (8090.5, "2025-12-24", "creux"),
            (8089.0, "2026-06-08", "creux"),
        ],
        [],
        "",
    ),
    (
        8019.0,
        "support",
        "tres forte",
        "creux de decembre 2025 a novembre",
        [
            (8004.5, "2025-12-11", "creux"),
            (8011.0, "2026-01-20", "creux"),
            (8033.0, "2026-01-28", "creux"),
            (8033.0, "2026-02-02", "creux"),
            (8035.0, "2026-09-15", "creux"),
            (8035.0, "2026-11-19", "creux"),
        ],
        [],
        "",
    ),
    (
        7864.0,
        "support",
        "moyenne",
        "creux du 20/11",
        [(7866.5, "2026-11-20", "creux")],
        [
            "7862.5 le 04/05 : converti 7926.8 (base -53.6, dividendes) ; le « creux egal » n'existe pas sur le contrat courant"
        ],
        "",
    ),
    (
        7755.0,
        "support",
        "moyenne",
        "creux de mars et d'octobre",
        [
            (7764.0, "2026-03-09", "creux"),
            (7744.0, "2026-10-23", "creux"),
            (7765.5, "2026-10-09", "creux"),
        ],
        [],
        "",
    ),
    (
        7678.5,
        "support",
        "forte",
        "plus bas des 6 derniers mois",
        [(7678.5, "2026-10-08", "creux")],
        [],
        "",
    ),
    (
        7641.0,
        "support",
        "moyenne",
        "creux du 27/03, rebond apres le plus bas annuel",
        [(7641.0, "2026-03-27", "creux")],
        [],
        "",
    ),
]
RETIRES = [
    (
        8145.0,
        "SMA20 journaliere du 24/11 (8149) : moyenne perimee, aucun contact de prix",
    )
]


def charger():
    f = bt.cache.load("FCE1!", "1D")
    f.index = pd.to_datetime(f.index, utc=True).tz_convert("Europe/Paris").date
    e = pd.read_csv(CASH, sep=";", skiprows=3, index_col=False)
    e.index = pd.to_datetime(e["Date"], dayfirst=True).dt.date
    return f, e


def r05(x):
    return round(x * 2) / 2


def main():
    f, e = charger()
    lignes = []
    for old, role, imp, titre, T, retires, _ in NIVEAUX:
        conv = []
        print(f"\n{old} {role} : {titre}")
        for p, d, nat in T:
            d = D(d)
            fb, cb = f.loc[d], e.loc[d]
            base = fb.Close - cb.Close
            ext = fb.High if nat == "sommet" or nat == "plafond" else fb.Low
            c = p + BASE_ACTUELLE - base
            conv.append(c)
            ok = (
                "prix = extreme du jour"
                if abs(ext - p) < 0.01
                else f"contact intrajournalier (extreme du jour {ext})"
            )
            print(
                f"  {nat:7} {p:7.1f} {d:%d/%m/%Y} base {base:6.1f} -> {c:7.1f} ({ok})"
            )
        lo, hi = r05(min(conv)), r05(max(conv))
        niv = r05((min(conv) + max(conv)) / 2)
        for r in retires:
            print("  RETIRE :", r)
        txt = "; ".join(f"{p:g} le {D(d):%d/%m/%Y}" for p, d, _ in T)
        zone = f"zone {lo:g}-{hi:g}" if hi > lo else f"niveau {niv:g}"
        raison = (
            f"JEU COMPLET revise le 21/12 sur le contrat de janvier (regle 97) : {zone} : {titre} ; contacts convertis un par un "
            f"(prix + {BASE_ACTUELLE:g} - base du jour) : {txt} ; ancien niveau {old:g}"
        )
        if retires:
            raison += " ; retires : " + " ; ".join(retires)
        lignes.append((niv, role, imp, raison, old, lo, hi))
        print(f"  => niveau {niv:g} ({zone}), ancien {old:g}, ecart {niv - old:+.1f}")
    for old, why in RETIRES:
        print(f"\n{old} RETIRE : {why}")
    if "--ecrire" in sys.argv:
        k = sys.argv.index("--ecrire")
        ds, fixe = sys.argv[k + 1], sys.argv[k + 2]
        path = ROOT / "data/niveaux_cles.csv"
        deja = [
            r
            for r in csv.DictReader(open(path))
            if r["date_seance"] == ds and r["horizon"] == "plusieurs mois"
        ]
        if deja:
            sys.exit(
                f"refus : {len(deja)} lignes plusieurs mois deja ecrites pour {ds}"
            )
        with open(path, "a", newline="") as fh:
            w = csv.writer(fh, lineterminator="\n")
            for niv, role, imp, raison, *_ in lignes:
                w.writerow(
                    [ds, "FCE1!", "plusieurs mois", f"{niv:g}", role, imp, raison, fixe]
                )
        print(f"\n{len(lignes)} lignes ecrites pour {ds}")


MOIS = "FGHJKMNQUVXZ"  # codes Euronext des mois (janvier = F ... decembre = Z)


def echeance(annee, mois):
    """3e vendredi du mois : echeance du contrat CAC 40 ; FCE1! passe au contrat suivant a l'ouverture de ce jour."""
    d = dt.date(annee, mois, 1)
    d += dt.timedelta(days=(4 - d.weekday()) % 7)
    return d + dt.timedelta(days=14)


def decaler(ecart, ds, fixe):
    """Regle 98 : changement de contrat. Recopie le dernier JEU COMPLET de niveaux plusieurs mois decale de `ecart`
    (reglement du contrat suivant - reglement de FCE1! la veille de l'echeance). Tous les niveaux du jeu etant sur le
    contrat courant, le decalage uniforme est exact. date_seance = ds (la veille), fixe_le = fixe (avant 8h00 du jour
    d'echeance)."""
    import re

    path = ROOT / "data/niveaux_cles.csv"
    rows = list(csv.DictReader(open(path)))
    jeux = [
        r
        for r in rows
        if r["symbole"] == "FCE1!"
        and r["horizon"] == "plusieurs mois"
        and r["raison"].startswith("JEU COMPLET")
    ]
    if not jeux:
        sys.exit("aucun JEU COMPLET a decaler")
    der = max(r["date_seance"] for r in jeux)
    if der >= ds:
        sys.exit(f"refus : un JEU COMPLET existe deja pour {der}")
    src = [r for r in jeux if r["date_seance"] == der]
    with open(path, "a", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        for r in src:
            niv = float(r["niveau"]) + ecart
            m = re.search(
                r"(zone|niveau) (\d{4}(?:\.\d+)?)(?:-(\d{4}(?:\.\d+)?))?", r["raison"]
            )
            zone = (
                f"zone {float(m.group(2)) + ecart:g}-{float(m.group(3)) + ecart:g}"
                if m and m.group(3)
                else f"niveau {niv:g}"
            )
            raison = (
                f"JEU COMPLET decale de {ecart:+g} le {fixe[:10]} au changement de contrat (regle 98) : {zone} ; "
                f"jeu du {der}, niveau d'origine {float(r['niveau']):g}"
            )
            w.writerow(
                [
                    ds,
                    "FCE1!",
                    "plusieurs mois",
                    f"{niv:g}",
                    r["role"],
                    r["importance"],
                    raison,
                    fixe,
                ]
            )
    print(
        f"{len(src)} niveaux du jeu du {der} recopies avec un decalage de {ecart:+g} pour {ds}"
    )


if __name__ == "__main__":
    if "--echeance" in sys.argv:
        k = sys.argv.index("--echeance")
        a_, m_ = map(int, sys.argv[k + 1].split("-"))
        e = echeance(a_, m_)
        print(
            f"echeance {e:%d/%m/%Y} ; decaler les niveaux le soir du {e - dt.timedelta(days=1):%d/%m/%Y} ; "
            f"contrat suivant EURONEXT:FCE{MOIS[m_ % 12]}{a_ + (m_ == 12)}"
        )
    elif "--decaler" in sys.argv:
        k = sys.argv.index("--decaler")
        decaler(float(sys.argv[k + 1]), sys.argv[k + 2], sys.argv[k + 3])
    else:
        main()
