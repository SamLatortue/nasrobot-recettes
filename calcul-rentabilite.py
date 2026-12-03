#!/usr/bin/env python3
"""Calculateur de rentabilité d'un robot de service — NASCOM ROBOTICS.

Même modèle que le calculateur de nasrobot.fr/calculateur-rentabilite/ :

    trajets quotidiens × part faite par le robot × temps par trajet × coût horaire chargé,
    moins le loyer mensuel.

Une estimation indicative : ces heures ne deviennent une économie de salaire que si
elles sortent réellement du planning, sinon elles sont rendues à l'équipe (accueil,
conseil, vente).

Licence : CC BY 4.0 — https://github.com/SamLatortue/nasrobot-recettes
Exécution : python3 calcul-rentabilite.py [--option valeur ...]
"""

import argparse

DEFAUTS = {
    "couverts_par_service": 40,          # couverts par service
    "services_par_jour": 2,              # midi et soir
    "allers_retours_par_couvert": 4,     # ~3 (entrée, plat, dessert) + 1 pour débarrasser
    "part_robot": 0.6,                   # part des trajets faite par le robot (0 à 1)
    "distance_m": 25,                    # distance cuisine-salle, aller simple (mètres)
    "vitesse_ms": 1.0,                   # vitesse de marche (m/s)
    "temps_mort_s": 10,                  # temps mort par aller-retour (secondes)
    "cout_horaire": 24,                  # coût horaire chargé (€)
    "jours_par_mois": 26,                # jours d'ouverture par mois
    "loyer_mensuel": 499,                # loyer mensuel HT (location longue durée)
}


def calculer(e: dict) -> dict:
    couverts_jour = e["couverts_par_service"] * e["services_par_jour"]
    trajets_jour = couverts_jour * e["allers_retours_par_couvert"]
    temps_trajet_s = (2 * e["distance_m"]) / e["vitesse_ms"] + e["temps_mort_s"]
    heures_mois = (trajets_jour * e["part_robot"] * temps_trajet_s) / 3600 * e["jours_par_mois"]
    economie_mois = heures_mois * e["cout_horaire"]
    economie_nette_mois = economie_mois - e["loyer_mensuel"]
    return {
        "couverts_jour": couverts_jour,
        "trajets_jour": trajets_jour,
        "temps_trajet_s": temps_trajet_s,
        "heures_mois": heures_mois,
        "economie_mois": economie_mois,
        "economie_nette_mois": economie_nette_mois,
        "positif": economie_nette_mois >= 0,
    }


def main() -> None:
    p = argparse.ArgumentParser(
        description="Calculateur de rentabilité d'un robot de service (NASCOM ROBOTICS)",
        epilog="Estimation indicative, à affiner lors de la démonstration.",
    )
    for cle, valeur in DEFAUTS.items():
        p.add_argument("--" + cle.replace("_", "-"), type=float, default=valeur, help=f"défaut : {valeur}")
    args = vars(p.parse_args())
    r = calculer(args)

    print("Hypothèses")
    print(f"  - Couverts par jour   : {r['couverts_jour']:.0f} ({args['couverts_par_service']:.0f} × {args['services_par_jour']:.0f} services)")
    print(f"  - Trajets par jour    : {r['trajets_jour']:.0f} allers-retours")
    print(f"  - Temps par trajet    : {r['temps_trajet_s']:.0f} s")
    print()
    print("Résultat par mois")
    print(f"  - Heures libérées     : {r['heures_mois']:.1f} h")
    print(f"  - Valeur brute        : {r['economie_mois']:.0f} €")
    print(f"  - Valeur nette (après loyer {args['loyer_mensuel']:.0f} € HT) : {r['economie_nette_mois']:.0f} €")
    print()
    if r["positif"]:
        print("Positif : le robot se paie par le temps rendu à l'équipe.")
    else:
        print("Négatif : le robot peut rester pertinent (pénurie, image, pics), mais il faut le savoir.")
    print()
    print("Estimation indicative, à affiner lors de la démonstration.")


if __name__ == "__main__":
    main()
