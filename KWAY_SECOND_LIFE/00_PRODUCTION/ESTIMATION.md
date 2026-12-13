# Charge, moyens et faisabilité

**Ordres de grandeur de planification · 13 décembre 2026 · Aucun devis ni engagement**  
Base recommandée A, 78 s à 24 i/s, soit **1 872 images**. Une publicité de 60 à 90 s implique de 1 440 à 2 160 images utiles. Le pilote de 4 s en représente 96. Le nombre de plans et la complexité par famille restent à décider. Le résultat d’un test de cube n’est pas multiplié par le nombre de pixels.

## La décision économique

Le choix qui apprend le plus pour le moins de dépenses est de préparer un seul geste en intérieur. Il révèle les faiblesses des mains, des matières et du jeu. Avant de financer un déploiement, exiger ensuite un visage crédible et un groupe sous la pluie. Si le budget ne permet pas la rue, la piste B réduit le nombre de décors et les simulations collectives tout en conservant l’objet et la promesse.

**Ce qui est démontré aujourd’hui** — Les outils locaux peuvent calculer des images neutres et les contrôler. **Ce qui reste ouvert** — Le seuil de réalisme publicitaire, la durée de calcul sur une scène réelle et le coût des personnes capables d’atteindre ce seuil. Une GTX 1650 et la mention d’une future RTX 4070 ne garantissent pas la qualité du film. Aucune date de diffusion crédible avant les épreuves.

## Budget humain

Hypothèse de production soignée avec 2 à 3 décors principaux, environ 20 à 30 plans, quatre foyers d’action, nouvelles silhouettes à la fin, une foule modulaire et plusieurs itérations. Une journée désigne une journée d’une personne qualifiée. Ces enveloppes sont des estimations créatives internes révisables, pas des moyennes de marché. Pas de double comptage du pilote dans la suite lorsque son contenu est réemployé.

| Bloc restant | Jours-personnes | Travail compris |
|---|---:|---|
| Préproduction après choix | 8–15 | Écriture, vérification des gestes, repérage, découpage, prévisualisation et première maquette sonore |
| Pilote 4 s | 18–36 | Main et corrections 5–10, veste et patrons 4–8, décor et lumière 3–5, geste et simulation 4–9, finition et revue 2–4 |
| Personnages et costumes additionnels | 45–100 | Scans ou bases, sculpture, coiffure, rigs, visages, variantes et niveaux de détail |
| Architecture et accessoires | 30–65 | Îlots partiels, façades et fonds en volume, boutique, appartements, objets et véhicule |
| Mise en scène, animation, capture | 45–100 | Jeu, retouche des contacts, regard, vélo, foule et caméra |
| Textile complémentaire, pluie et foule | 30–75 | Bibliothèque de gestes, collisions, caches et effets locaux |
| Éclairage, rendu supervisé et compositing | 30–70 | Tests, raccords, passes, corrections temporelles et conformité |
| Voix, composition et mixage | 10–25 | Prises complémentaires, musique originale, bruitages, montage et écoutes |
| Direction de production et retours | 15–35 | Relectures, suivi des droits, arbitrages et contrôle de livraison |
| **Total** | **231–521** | Hors attente de validation, indisponibilités et temps machine sans surveillance |

À 20 jours travaillés par mois, l’équivalent théorique est de 11,6 à 26,1 mois à une personne qualifiée dans toutes les disciplines. Avec quatre équivalents temps plein, le plancher arithmétique serait de 2,9 à 6,5 mois. En tenant compte des dépendances, retenir **4 à 9 mois ou davantage** comme hypothèse d’équipe, à remplacer après pilote. Pour un artiste unique, le pilote seul représente environ quatre à huit semaines de travail. Réunir au minimum les compétences en animation anatomique, costume et effets, éclairage et compositing, plus le son. Une personne peut couvrir plusieurs rôles.

**Simulation de budget, sans valeur de tarif.** Si une journée chargée coûtait 500 € par hypothèse uniforme, le pilote mobiliserait 9 000–18 000 € de travail et l’ensemble 115 500–260 500 €. Si le travail est réalisé personnellement, il reste du temps investi même sans facture. Remplacer par des devis par métier. Ces calculs excluent achats, déplacements, taxes, location et cessions, droits des voix, musiciens, machines, électricité et stockage. Dépense logicielle nouvelle engagée en phase 0 **0 €**.

## Disque

Un cadre UHD RGBA à 16 bits par canal représente 3840 × 2160 × 4 × 2 octets, soit 63,28 Mio bruts. Compression, bruit, passes, masques et vecteurs changent le volume. Hypothèses agrégées par image, hors caches, copies de travail, poignées et sauvegardes.

| Hypothèse | Pilote 96 images | Film 1 872 images |
|---|---:|---:|
| 60 Mio par image | 5,6 Gio | 109,7 Gio |
| 120 Mio par image | 11,25 Gio | 219,4 Gio |
| 240 Mio par image | 22,5 Gio | 438,8 Gio |

Sur C, travailler par lots de 5 à 15 Gio et alerter dès qu’il resterait moins de 40 Gio après le prochain calcul. Pour le pilote, provisionner 25 à 55 Gio de travail par rotation, et réévaluer après un cache complet. Pour le film à 120 Mio/image, deux versions représentent environ 439 Gio. En ajoutant 100–300 Gio de sources, 200–700 Gio de simulations et 100–200 Gio de travail, prévoir **environ 0,8 à 1,6 Tio actifs**. Viser un espace de travail de 2 To disponibles ou plus sur la station de production et une sauvegarde indépendante dimensionnée pour les versions à conserver. À 240 Mio/image ou avec des fluides lourds, recalculer avant acquisition.

## Temps de calcul

Hypothèses **sur une seule machine**, charge constante, 24 h par jour, marge de 25 % d’images recalculées. Aucune de ces vitesses n’est attribuée à une carte donnée.

| Minutes par image | Pilote brut | Pilote avec reprises | Film brut | Film avec reprises |
|---:|---:|---:|---:|---:|
| 5 | 8 h | 10 h | 156 h | 195 h, 8,1 j |
| 20 | 32 h | 40 h | 624 h | 780 h, 32,5 j |
| 60 | 96 h | 120 h | 1 872 h | 2 340 h, 97,5 j |

À 8 h de disponibilité quotidienne, tripler le calendrier machine continu. À plusieurs GPU, mesurer auparavant le débit effectif, le transfert des caches, la VRAM par carte et les coûts fixes. Pour une ferme, demander un test et un devis avec versions, coût d’envoi, stockage, confidentialité et droits d’utilisation des fichiers sur machines tierces. Multiplier les heures équivalentes mesurées par le coût horaire du devis, sans prendre les heures locales comme unité facturée. Aucun téléversement ou achat engagé.

**Recalage au pilote.** Mesurer une image simple, une médiane et la plus coûteuse à la définition visée, puis au moins 12 images consécutives du contact. Relever les temps séparés de chargement, simulation, rendu, débruitage, écriture et compositing, les pics RAM/VRAM, le volume réellement écrit et le taux de rejet. Répéter pour peau, extérieur pluvieux et foule. Regrouper les plans par famille et sommer les coûts. [Calculateur reproductible](../14_TOOLS/estimation.py).

## Quand payer apporterait quelque chose

| Défaut observé | Essai gratuit d’abord | Option conditionnelle et repère indicatif |
|---|---|---|
| Peau trop lisse malgré le travail de sculpture | Main CC0, références autorisées et relief peint | [Scan avec option commerciale](../02_REFERENCES/HUMAINS_ET_CAPTURE.md) à 224,99 GBP pour la référence étudiée, si périmètre adapté |
| Temps de patronage excessif | Patron mesuré et Cloth Blender | [Marvelous Designer](../02_REFERENCES/NYLON_ET_SIMULATIONS.md) à 39 USD/mois pour un indépendant admissible ou CLO à 50 USD/mois, sur station compatible |
| Glissement persistant ou fortes projections d’eau | Contraintes de prise et simulation locale | [Houdini Indie](../02_REFERENCES/NYLON_ET_SIMULATIONS.md) à 299 USD/an si admissible, restrictions de remise des sources à vérifier |
| Besoin de finition spécialisé | Blender et logiciels actifs, puis Resolve gratuit à étudier | [Resolve Studio et autres outils](../02_REFERENCES/OUTILS_ET_POSTPRODUCTION.md) si un besoin testé le justifie |

Aucun achat ne garantit le jeu des doigts, le poids du nylon ou la justesse du dernier regard. Après les premiers essais, comparer le coût d’une courte intervention de spécialiste à celui d’une nouvelle licence.
