# TutyFruty — graphisme natif Neo Geo

Adaptation du logo original, sans changement du lettrage ni de la cerise. Le master haute résolution reste dans `../tutyfruty.png`.

- **Dimensions : 256 × 96 pixels**, à afficher sans redimensionnement.
- **96 tuiles de 16 × 16** : 16 colonnes et 6 lignes.
- **Une seule banque de palette** : 13 couleurs opaques utilisées et index 0 transparent. Les entrées 14 et 15 sont inutilisées.
- Couleurs ramenées aux composantes 5 bits Neo Geo, bit d’assombrissement désactivé.
- Transparence binaire : aucun pixel semi-transparent.

## Fichiers

- `tutyfruty-256x96.png` : PNG indexé 4 bits, palette et transparence incorporées. C’est le fichier à importer dans le convertisseur de sprites du moteur.
- `tutyfruty-256x96-magenta.png` : même dessin sur fond #FF00FF, pour les outils à couleur de découpe.
- `apercu-x4.png` : agrandissement par pixels entiers, pour inspection seulement. Ne pas l’importer à la place du fichier natif.
- `tutyfruty.pal` : 16 mots de couleur Neo Geo de 16 bits, **big-endian**, soit 32 octets. L’entrée 0 est réservée à la transparence.
- `tutyfruty-palette.h` : les mêmes mots de couleur sous forme de tableau C.
- `tutyfruty.json` : dimensions, palette et ordre des tuiles. Les numéros 0–95 sont locaux à cet asset ; le moteur doit leur affecter ses propres emplacements.
- `tutyfruty-indices-8bpp.bin` : 96 tuiles successives, chacune contenant 256 indices de couleur, parcourues de gauche à droite puis de haut en bas. Pixels de chaque tuile dans le même ordre. Ce fichier est une représentation intermédiaire, **pas un C-ROM à charger directement**.

## Intégration

Convertir le PNG natif au format graphique du moteur, réserver une banque de palette et placer le logo à son échelle native. Garder l’index 0 transparent et ne pas traiter le noir visible du contour comme transparent. Centrage horizontal indicatif sur écran de 320 pixels : x = 32.

Contrôles effectués : dimensions, valeurs d’alpha, nombre de couleurs, indexation PNG sans modification des pixels opaques, taille de palette et aller-retour du codage des couleurs Neo Geo. Aucun changement de code moteur ou de ROM n’a été réalisé ; le rendu dans l’émulateur reste à vérifier lors de l’intégration.
