# Audit du poste de départ

**13 décembre 2026 · Paris · Mesures locales et inventaire ciblé**  
[Relevé de la deuxième série, JSON](STATION_GTX1650_v001.json) · [Calculateur](../14_TOOLS/estimation.py) · [Choix de production](TECHNICAL_PIPELINE.md)

## Ce qui tient ici

Modéliser et éclairer le carton, contrôler un fragment de manche, mettre au point la main et préparer du montage léger sont des objectifs raisonnables. Une simulation à la fois. Le plein cadre UHD, l’assemblage d’un personnage lourd, les fluides et la foule exigent d’abord des mesures sur la seconde station. **Le premier plafond immédiat est la mémoire disponible. Le second est le disque.**

| Élément | Relevé |
|---|---|
| Processeur | Intel Core i5-9400F à 2,90 GHz, 6 cœurs physiques et 6 processeurs logiques, fréquence maximale déclarée par CIM 2 904 MHz |
| RAM | 1 module de 16 Gio, fréquence configurée 2666 selon CIM. 16 325 Mio visibles par Windows. Environ 4,68 Gio disponibles au premier relevé, 5 128 Mio au second |
| Carte graphique | NVIDIA GeForce GTX 1650 sous WDDM, compute capability 7.5, 4 096 Mio dédiés, limite de puissance déclarée 75 W |
| Mémoire vidéo libre | 3 087 Mio puis 3 023 Mio. La carte gère aussi l’écran. Relever à nouveau avant chaque calcul important |
| Pilotes | NVIDIA 621.47, pilote Windows 32.0.16.2147 daté du 28/11/2026. CUDA UMD 13.5 déclaré par nvidia-smi, sans conclusion sur un éventuel toolkit séparé |
| Système | Windows 10 Famille 22H2, build 19045.7846, 64 bits, PowerShell 5.1.19041.7844 |
| Stockage | C uniquement observé, NTFS, 959 485 698 048 octets, soit 893,6 Gio. 118 326 583 296 octets libres avant installation (110,2 Gio), puis 117 510 664 192 octets (109,4 Gio). Type physique du disque non établi |
| Outils | Python système 3.13.4 x64, pip 25.1.1, NumPy 2.2.6. Git 2.52.0.windows.1, Git LFS 3.7.1, Node 22.17.1, VS Code 1.150.0 |
| Blender | **5.3.1** exécuté, branche blender-v5.3-release, build 6dba84d904e6 du 08/12/2026, Python intégré **3.13.13**. Une arborescence 4.3 subsiste mais aucun binaire 4.3 trouvé dans Blender Foundation |
| Modules Blender | Cycles, OpenEXR, OpenColorIO, Alembic, USD, OpenVDB, fluides, FFmpeg et OpenTimelineIO déclarés dans la compilation. Rigify, Node Wrangler, BVH, glTF et FBX présents sur disque. Un module présent ne garantit pas la fidélité d’un transfert |
| Adobe | Premiere Pro 25.5, Media Encoder 25.5, Photoshop 26.6.1.7 et Illustrator 29.8.2 inscrits au registre. Dossier Photoshop 2026 aperçu séparément. État de licence et d’activation non testé |
| Autres | Dossier FL Studio 21 contenant Data, pilote FL Studio ASIO, aucun exécutable FL Studio confirmé. Epic Games présent sans Unreal Editor identifié. Ni Resolve, ni Houdini, ni Marvelous Designer, ni CLO, ni Character Creator, ni Audacity, ni REAPER repérés dans les emplacements vérifiés |

Inventaire par CIM, registre des applications installées, répertoires usuels, PATH, nvidia-smi et exécution des outils pertinents. Ce périmètre ne détecte pas nécessairement les installations portables ailleurs sur le disque. Aucune clé de licence, aucun compte ni fichier personnel exploré. [Microsoft indique la fin du support standard de Windows 10](https://learn.microsoft.com/fr-fr/lifecycle/announcements/windows-10-end-of-support) au 14 octobre 2025. Statut de prolongation inconnu. Ne pas modifier le système pour cette étape.

## Deux séries de calcul sur un objet neutre

Blender en arrière-plan avec paramètres d’usine. Cube biseauté sur un plan, caméra et source d’usine. 640 × 360, 32 échantillons fixes, six rebonds au maximum, sans débruitage, sans échantillonnage adaptatif, sans données persistantes. Chaque mesure inclut l’écriture d’un OpenEXR RGBA demi-précision ZIP. Pour chaque mode, première image isolée puis médiane des trois suivantes. Le délai de lancement de Blender est exclu. La deuxième série enregistre aussi un PNG de contrôle par mode hors chronométrage.

| Mode | Série 1, première | Série 1, médiane | Série 2, première | Série 2, médiane |
|---|---:|---:|---:|---:|
| CPU | 2,203 s | 2,201 s | 3,554 s | 2,888 s |
| CUDA | 0,653 s | 0,524 s | 0,918 s | 0,695 s |
| OptiX | 2,357 s | 0,664 s | 1,081 s | 0,705 s |

**Conclusion.** Les trois parcours ont produit des images lisibles, comparées visuellement. Le cadrage, le volume, le biseau et l’ombre concordent avec du bruit attendu. CUDA obtient les deux médianes les plus courtes. L’écart d’environ 10 ms entre GPU sur la seconde série est faible devant la variation entre séries. Le cache OptiX, initialement redirigé faute d’accès au profil, a été placé dans le dossier du test au second passage. Refaire la comparaison sur un plan chargé. Les rendus techniques du cube n’évaluent ni peau, ni textile, ni pluie, ni qualité publicitaire.

## Installations et contrôles

- **FFmpeg, ffprobe et ffplay 9.1 Essentials Windows x64** décompressés dans 14_TOOLS/local. Vérification du SHA-256 publié pour l’archive. FFmpeg et ffprobe exécutés. Création et lecture d’une seconde de signal neutre, WAV PCM 24 bits, 48 kHz, deux canaux. Filtres ebur128, loudnorm et zscale présents. ffplay fourni, non lancé.
- **Test d’image.** La tentative directe de conversion de l’EXR demi-précision vers RGB24 avec cette compilation de FFmpeg échoue sur le format gbrapf16le. La lecture par Blender avec transformation d’affichage AgX vers sRGB produit un PNG lisible. Son encodage H.264 et sa relecture en 640 × 360 sur une image ont réussi. Ce contrôle ne valide pas un master ni sa colorimétrie de diffusion.
- **Human Base Meshes 1.4.1** de Blender Studio et de la communauté, CC0, sous 04_ASSETS/Characters/library. Bibliothèque ouverte hors interface avec exécution automatique désactivée. Objet « Hand  - Realistic » identifié, 831 sommets à la base. Des avertissements concernent des pilotes de modificateurs de masques sur des éléments stylisés. N’importer que l’objet requis, vérifier ses dépendances et reconstruire les contrôles. Aucun rig, matériau de peau, muscle ni contact n’est ainsi validé.
- Aucun changement des préférences utilisateur, des pilotes, du PATH, de la configuration Git ou de Python global. Aucun achat ou compte. Environ 0,53 Gio pour les deux paquets déployés et leurs archives. Les résultats temporaires restent dans 15_CACHE.

La [procédure de restauration](TECHNICAL_PIPELINE.md) et le [registre des droits](LICENSES.md) distinguent outils installés, références et actifs de création.
