# Checklist de déploiement — hôtel et EHPAD

Référence terrain NASCOM ROBOTICS. Deux usages, deux points d'attention différents.

## Hôtel : les 4 décisions avant un robot
1. **La mission** : room service, linge et fournitures, ou plateaux en salle.
2. **L'ascenseur** : possible via un boîtier IoT / relais, avec l'accord du mainteneur (Otis, Schindler, Kone, ThyssenKrupp…) et une interface sur l'armoire de commande. Sans cela, le robot reste sur un seul niveau.
3. **Le PMS** : l'API Keenon permet des intégrations sur mesure (étude technique) ; en standard, le robot est autonome sans dépendance au PMS.
4. **L'organisation** : qui prépare, qui recharge, comment gérer l'ascenseur aux heures d'affluence.

Modèles : BUTLERBOT W3 (casiers fermés, sur commande) pour le room service entre étages ; DINERBOT T9/T10 (plateaux ouverts) pour la salle.

## EHPAD : portage, casiers et médicaments
- [ ] Plateaux ouverts (T9/T10) : logistique hôtelière uniquement — repas, collations, linge, courrier, produits d'hygiène.
- [ ] Compartiments fermés à verrouillage (W3, sur commande) pour le transport sécurisé.
- [ ] **Médicaments : interdit sur plateaux ouverts.** Même en compartiment sécurisé, le robot reste un outil logistique ; le circuit du médicament reste sous la responsabilité exclusive du personnel soignant.
- [ ] Ascenseur : même règle que l'hôtel (boîtier IoT + validation du prestataire).
- [ ] Cohabitation avec les résidents : vitesse réduite, signal discret, zones et horaires définis avec l'équipe soignante.
- [ ] Hygiène : protocole de nettoyage des compartiments défini avec l'équipe d'hygiène.

## Les points à vérifier sur place
- [ ] Sols, seuils, portes coupe-feu.
- [ ] Emplacement de la station de recharge.
- [ ] Wi-Fi couvrant les étages.
