# Intégration technique — ascenseur, Wi-Fi et PMS

Référence NASCOM ROBOTICS. Rappels techniques à lire avant l'installation.

## 1. L'ascenseur (module IoT / relais)
- La connexion est techniquement possible sur la gamme Keenon via un **module IoT / relais ascenseur**.
- Conditions : **accord du mainteneur** de l'ascenseur (Otis, Schindler, Kone, ThyssenKrupp…) et **boîtier d'interface** installé sur l'armoire de commande.
- Sans cette intégration, le robot reste sur un seul niveau ou est accompagné.

## 2. Le Wi-Fi
- **Navigation** : 100 % autonome en local grâce aux capteurs embarqués (LiDAR, vision stéréo, ultrasons). Une coupure Wi-Fi n'interrompt pas les déplacements.
- **Services connectés** (le Wi-Fi est nécessaire pour) : mise en service et paramétrage des cartes, mises à jour logicielles (OTA), télémaintenance et diagnostic à distance.
- **Envoi de missions à distance** (application mobile, boîtier d'appel, caisse) : passe par le réseau Wi-Fi de l'établissement. En standard, les destinations se sélectionnent sur l'écran du robot, sans réseau.
- À valider avant installation : le Wi-Fi existant suffit-il, ou faut-il un point d'accès dédié (notamment pour les flottes multi-robots) ?

## 3. Le PMS (logiciel hôtelier)
- L'API Keenon permet des **intégrations sur mesure**, étudiées au cas par cas sur étude technique.
- En déploiement standard, le robot fonctionne **de façon autonome, sans dépendance au PMS** : la commande se déclenche depuis le robot ou la réception.

## 4. Données et RGPD
- Les caméras servent uniquement à la navigation et à l'interaction, jamais à des fins publicitaires ni transmis à des tiers.
- Les flux sont traités en local ; les services cloud européens sont hébergés conformément au RGPD.
