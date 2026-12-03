#!/usr/bin/env node
// Calculateur de rentabilité d'un robot de service — NASCOM ROBOTICS (Node.js, zéro dépendance).
//
// Même modèle que nasrobot.fr/calculateur-rentabilite/ :
//   trajets quotidiens × part faite par le robot × temps par trajet × coût horaire chargé,
//   moins le loyer mensuel.
//
// Licence : CC BY 4.0 — https://github.com/SamLatortue/nasrobot-recettes
// Exécution : node calcul-rentabilite.js [--option valeur ...]

const DEFAUTS = {
  "couverts-par-service": 40,        // couverts par service
  "services-par-jour": 2,            // midi et soir
  "allers-retours-par-couvert": 4,   // ~3 (entrée, plat, dessert) + 1 pour débarrasser
  "part-robot": 0.6,                 // part des trajets faite par le robot (0 à 1)
  "distance-m": 25,                  // distance cuisine-salle, aller simple (mètres)
  "vitesse-ms": 1.0,                 // vitesse de marche (m/s)
  "temps-mort-s": 10,                // temps mort par aller-retour (secondes)
  "cout-horaire": 24,                // coût horaire chargé (€)
  "jours-par-mois": 26,              // jours d'ouverture par mois
  "loyer-mensuel": 499,              // loyer mensuel HT (location longue durée)
};

function lireArgs(argv) {
  const e = { ...DEFAUTS };
  for (let i = 0; i < argv.length; i += 2) {
    const cle = argv[i].replace(/^--/, "");
    const valeur = Number(argv[i + 1]);
    if (cle in DEFAUTS && !Number.isNaN(valeur)) e[cle] = valeur;
  }
  return e;
}

function calculer(e) {
  const couvertsJour = e["couverts-par-service"] * e["services-par-jour"];
  const trajetsJour = couvertsJour * e["allers-retours-par-couvert"];
  const tempsTrajetS = (2 * e["distance-m"]) / e["vitesse-ms"] + e["temps-mort-s"];
  const heuresMois = ((trajetsJour * e["part-robot"] * tempsTrajetS) / 3600) * e["jours-par-mois"];
  const economieMois = heuresMois * e["cout-horaire"];
  const economieNetteMois = economieMois - e["loyer-mensuel"];
  return { couvertsJour, trajetsJour, tempsTrajetS, heuresMois, economieMois, economieNetteMois, positif: economieNetteMois >= 0 };
}

function main() {
  const e = lireArgs(process.argv.slice(2));
  const r = calculer(e);

  console.log("Hypothèses");
  console.log(`  - Couverts par jour   : ${r.couvertsJour} (${e["couverts-par-service"]} × ${e["services-par-jour"]} services)`);
  console.log(`  - Trajets par jour    : ${r.trajetsJour} allers-retours`);
  console.log(`  - Temps par trajet    : ${r.tempsTrajetS.toFixed(0)} s`);
  console.log();
  console.log("Résultat par mois");
  console.log(`  - Heures libérées     : ${r.heuresMois.toFixed(1)} h`);
  console.log(`  - Valeur brute        : ${r.economieMois.toFixed(0)} €`);
  console.log(`  - Valeur nette (après loyer ${e["loyer-mensuel"]} € HT) : ${r.economieNetteMois.toFixed(0)} €`);
  console.log();
  console.log(r.positif ? "Positif : le robot se paie par le temps rendu à l'équipe." : "Négatif : le robot peut rester pertinent (pénurie, image, pics), mais il faut le savoir.");
  console.log();
  console.log("Estimation indicative, à affiner lors de la démonstration.");
}

main();
