# Recettes NASCOM ROBOTICS

Ressources **open source** pour intégrer des robots de service, publiées par
[NASCOM ROBOTICS](https://nasrobot.fr) — distributeur français de robots KEENON
et NASCOM, basé à Pornic.

Ces « recettes » sont des checklists, guides et modèles **réutilisables** pour
préparer l'arrivée d'un robot de service dans un restaurant, un hôtel, un EHPAD,
un supermarché ou une société de nettoyage.

> 💡 Ces mêmes documents sont téléchargeables sur
> [nasrobot.fr/hub/ressources](https://nasrobot.fr/hub/ressources/).

## Les recettes

| Recette | Usage |
| --- | --- |
| [Checklist — robot serveur en restaurant](recettes/checklist-restaurant.md) | Préparer un restaurant (allées, sols, Wi-Fi, cartographie) |
| [Checklist — hôtel et EHPAD](recettes/checklist-hotel-ehpad.md) | Hôtel / EHPAD : ascenseur, PMS, casiers, règle médicaments |
| [Modèle d'étude d'implantation](recettes/etude-implantation.md) | Le canevas à remplir avant une démonstration |
| [Intégration ascenseur, Wi-Fi et PMS](recettes/integration-ascenseur-wifi-pms.md) | Les points techniques (IoT, Wi-Fi, API, RGPD) |
| [Guide — cartographie et mise en service](recettes/guide-cartographie.md) | De la livraison au premier service |
| [Checklist — la démonstration sur site](recettes/checklist-demonstration.md) | Ce qu'on vérifie pendant la démo |
| [Méthode de calcul de rentabilité](recettes/calcul-rentabilite.md) | La formule ROI en 5 étapes |

## Script de calcul de rentabilité

Deux scripts autonomes (zéro dépendance) implémentent le même modèle que le
calculateur de nasrobot.fr, en **Python** et en **Node.js** :

```bash
# Python
python3 calcul-rentabilite.py --couverts-par-service 40 --distance-m 25

# Node.js
node calcul-rentabilite.js --couverts-par-service 40 --distance-m 25
```

Résultat : heures de personnel libérées par mois, valeur brute, puis valeur nette
après le loyer. Estimation indicative, à affiner lors de la démonstration.

## Contribuer

Les contributions sont les bienvenues :

1. Ouvrez une **issue** pour signaler une erreur, une imprécision ou proposer une nouvelle recette.
2. Soumettez une **pull request**. Gardez un ton factuel, sourcé, et si possible bilingue français/anglais.
3. Règle d'or : **rien d'inventé**. Les faits, caractéristiques et tarifs cités proviennent de [nasrobot.fr](https://nasrobot.fr) ; les valeurs indicatives sont signalées comme telles.

Voir [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

Contenu sous licence [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE).

Vous pouvez partager et adapter ces documents, y compris à des fins commerciales,
à condition de **créditer NASCOM ROBOTICS** et de fournir un lien vers la licence.

---

## English

**Open-source** resources for integrating service robots, published by
[NASCOM ROBOTICS](https://nasrobot.fr), a French distributor of KEENON and NASCOM
robots based in Pornic. Reusable checklists, guides and templates for restaurants,
hotels, care homes (EHPAD), supermarkets and cleaning companies.

The same documents are also downloadable from
[nasrobot.fr/en/hub/resources](https://nasrobot.fr/en/hub/resources/).

Licensed under [CC BY 4.0](LICENSE). Contributions welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).
