# Guide — la cartographie et la mise en service

Référence NASCOM ROBOTICS. Ce qui se passe entre la livraison et le premier service.

## 1. La cartographie
- Le robot est **promené dans l'établissement** pour enregistrer la carte (murs, allées, obstacles fixes).
- On enregistre ensuite les **points de service** : tables, passe (point de chargement des plats), station de recharge.
- Moment : **hors service**, avec un plan de salle à jour.

## 2. Le paramétrage
- Vitesse, détection des obstacles, zones à éviter (terrasse non couverte, escalier, recoins).
- Enregistrement des trajets type (passe → salle → retour).

## 3. La formation de l'équipe
- Un ou deux référents formés à l'utilisation et aux réglages simples.
- Consignes : qui charge, qui décharge, qui ramène la vaisselle.

## 4. La mise en service
- Premiers services accompagnés, ajustements des trajets.
- Vérification des accès, des horaires et de l'organisation.

## 5. Les mises à jour
- Si la disposition des tables change, la carte se met à jour.
- Les mises à jour logicielles (OTA) et la télémaintenance passent par le Wi-Fi de l'établissement.

## Rappels techniques
- Navigation : 100 % autonome en local (LiDAR, vision stéréo, ultrasons). Une coupure Wi-Fi n'arrête pas le robot.
- Ascenseur : possible via boîtier IoT, avec l'accord du mainteneur.
- Caméras : navigation et interaction uniquement, traitées en local, conformes RGPD.
