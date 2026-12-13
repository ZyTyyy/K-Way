# Fabrication et transfert

**v001 · 13 décembre 2026 · Configuration de base vérifiée sur le poste GTX**  
Projet entièrement en géométrie 3D. Tout ce qui appartient au monde filmé doit pouvoir être vu depuis une autre caméra. Seuls les cartons de texte, titres, éléments de communication et corrections d’image relèvent de la finition graphique. Aucun de ces éléments ne peut remplacer un objet ou un personnage.

## Deux postes, une version de référence

| Station | Travail raisonnable | Limites et contrôle |
|---|---|---|
| GTX 1650 mesurée, 4 Gio vidéo, 16 Gio RAM | Prévisualisation, caméra, petites simulations, main et tissu séparés puis réunis, textures 1K–2K, images de détail, montage léger | CUDA comme point de départ. Surveiller en continu. Chercher à garder environ 0,7 Gio vidéo en réserve et de la RAM pour Windows. Commencer à 25–50 % de la définition et recadrer à 100 % sur les défauts. Décharger les collections hors champ inutiles aux reflets. |
| RTX 4070 à auditer | Comparatif CUDA et OptiX, assemblage des héros, subdivision et textures sélectives, tests de rue, éclairage, rendu et finition | [Carte de bureau](https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4070-family/) généralement 12 Go, [version portable](https://www.nvidia.com/en-us/geforce/laptops/compare/) 8 Go. Ne rien présumer du CPU, de l’OS ou de la RAM. Viser 32 Gio pour essais, 64 Gio pour des scènes chargées, plus selon mesures. À 8 Go traiter par couches de profondeur et limiter les personnages détaillés simultanés. |

Blender **5.3.1** sur les deux postes pendant les tests. Python Windows 3.13 x64 pour les utilitaires, Python intégré de Blender pour bpy. Les calculs de physique, chargements et échanges restent tributaires du processeur, de la RAM et du disque. Tester séparément avant de conclure à un manque de GPU. [Audit](AUDIT_MACHINE.md) · [Temps et stockage](ESTIMATION.md).

## Démarrer ou rétablir les outils sous Windows

Toutes les commandes ci-dessous partent de la racine **KWAY_SECOND_LIFE**, dans PowerShell. Les deux installations portables sont déjà présentes sur le poste de départ. Les outils de contrôle n’utilisent que la bibliothèque standard de Python, Blender et les programmes identifiés.

~~~powershell
python -B -X utf8 14_TOOLS/restore.py
python -B -X utf8 14_TOOLS/preflight.py
python -B -X utf8 14_TOOLS/estimation.py --secondes 4 --minutes 5 20 60 --mio 120
~~~

Le premier contrôle vérifie les empreintes des répertoires et des ZIP s’ils sont présents. Un paquet modifié, incomplet ou inattendu provoque un échec. Conserver toute version divergente séparément avant décision. Le deuxième relève CPU, mémoire, disque, GPU et versions, sans enregistrer le nom du poste. Les fichiers horodatés sont écrits dans 15_CACHE. Windows CIM complète manuellement le relevé pour la topologie de mémoire et les cœurs physiques.

Si les dossiers locaux sont absents sur **un nouveau poste**, copier si possible les deux ZIP présents dans 15_CACHE sur le poste de départ. La commande suivante extrait uniquement les paquets absents sous Windows. Si l’archive manque également, le script demande le fichier à l’URL HTTPS de sa version, vérifie taille, SHA-256 et empreinte de l’arborescence. Il ne lance pas les programmes téléchargés. La restauration hors ligne depuis les deux ZIP a été rejouée avec succès dans une copie temporaire. Le téléchargement automatique du script n’a pas été rejoué sur une autre machine. Le bac à sable de cette session empêchait Python d’ouvrir ses propres répertoires temporaires privés. Le test de restauration a donc été exécuté hors de ce bac à sable, sans installation système.

~~~powershell
python -B -X utf8 14_TOOLS/restore.py --install
python -B -X utf8 14_TOOLS/restore.py
python -B -X utf8 14_TOOLS/preflight.py --bench
~~~

Le dernier appel lance douze rendus de diagnostic, CPU, CUDA puis OptiX. Il attend Blender dans le dossier d’installation standard de la version 5.3. Si le binaire est ailleurs, ajouter l’option --blender suivie du chemin vers blender.exe. Le script demande la version 5.3.1 pour la comparaison. Les fichiers techniques de 15_CACHE/bench sont régénérés, le relevé JSON de chaque passage est distinct. En cas de GPU différent, ne pas forcer OptiX. Le test individuel peut être lancé dans Blender en arrière-plan avec le script bench_cycles.py suivi de deux tirets et de CPU, CUDA ou OPTIX.

## Conventions de scène proposées

1. **Échelle.** Unité métrique réelle, 1 unité Blender = 1 m, Z vers le haut, 24,000 i/s. Convertir les données de ville en repère local centré avant import et conserver la transformation inverse. Ne jamais déposer une scène à plusieurs millions de mètres de l’origine. Calibrer la caméra sur un capteur de largeur 36 mm.
2. **Sources.** Un fichier par personnage, vêtement, accessoire ou décor réutilisable. Noms du type KSL_GAR_orange_v001.blend et KSL_P010_light_v003.blend. Collections liées, variantes par substitution locale documentée. Références de fichiers Blender relatives commençant par deux barres obliques. Textures originales séparées des versions légères. Aucun chemin personnel dans un plan.
3. **Mouvement.** Animer les articulations et le regard avec références, résoudre le contact, appliquer la déformation de la pulpe, puis calculer la manche. Synchroniser mains et cache en cas de réutilisation. Écrire la recette et les paramètres dans 07_SIMULATIONS, les caches remplaçables dans 15_CACHE. Pour un cache approuvé impossible à recalculer à l’identique, conserver un exemplaire versionné avec les sources autorisées hors du cache jetable.
4. **Échange.** Priorité aux fichiers Blender natifs. Pour un autre solveur, tester Alembic sur une pièce asymétrique de 10 cm en mouvement. Contrôler axes, temps initial et final, UV, normales, vitesses sous-image et échelle réelle. FBX ou BVH pour le squelette si justifié. USD pour l’assemblage après essai. Aucun format ne garantit la reproduction des matériaux, rigs ni cheveux d’un autre moteur.
5. **Éclairage.** Distinguer une source physique d’un reflet spéculaire. Mesurer l’orientation et la largeur de la source sur la peau, le carton et le nylon. Garder un angle de contrôle révélant les traversées et les volumes cachés. Toute pluie ou éclaboussure visible résulte d’une interaction dans l’espace de la scène.
6. **Calcul.** Tester d’abord trois états fixes et une courte plage. Mesurer le bruit natif avant de choisir échantillons, seuil adaptatif et débruitage. Conserver une référence non débruitée. Contrôler le fil, les paupières, les cheveux et le point spéculaire image par image. En cas de manque mémoire, retirer uniquement le détail invisible, isoler les couches avec ombres et réflexions cohérentes, puis vérifier les raccords.
7. **Sorties.** Séquences dans 11_RENDER/P010/v001/ avec suffixe numérique à quatre chiffres, première image proposée 1001. Aucun rendu final directement en vidéo. [EXR linéaires](https://docs.blender.org/manual/en/5.3/render/color_management/color_spaces.html) demi-précision pour la beauté, ZIP sans perte. Ajouter uniquement les passes nécessaires. Garder profondeur et identifiants en précision adaptée, notamment 32 bits pour Cryptomatte. Contrôler alpha prémultiplié et arrière-plan avant compositing.
8. **Couleur.** Figer le fichier OCIO, les espaces de travail et la version de Blender au départ. Tester une charte, un gris, une rampe et une couleur saturée dans chaque application. Normales, hauteur et rugosité en données. Prévisualisation testée avec AgX vers sRGB. Ne pas appliquer AgX deux fois. Définir avec le diffuseur la transformation finale vers Rec.709 ou toute autre cible. Ne pas convertir directement l’EXR demi-précision avec le chemin FFmpeg défaillant de l’audit.
9. **Son et livraison.** WAV de travail 48 kHz et 24 bits, originaux intacts, sous-mixages voix, musique, ambiances et bruitages. Vérifier les 2 000 échantillons par image à cette cadence, l’écoute mono et les points de synchronisation. Master UHD 3840 × 2160 à 24 i/s proposé pour le chiffrage. Distinguer une éventuelle demande DCI 4096, les codecs, le cadre et les niveaux du diffuseur. Mesurer les images décodées, les noirs, le gamut, les niveaux et les crêtes avant remise.

## Versions et transfert

- Le dépôt de départ contient déjà Git. Suivre les documents et scripts. Les dépendances locales, la bibliothèque téléchargeable, les rendus, les livraisons, les fichiers temporaires et les sous-dossiers restricted sont exclus via .gitignore. Git LFS est disponible, aucune politique de dépôt distant n’a été imposée. Pour un fichier lourd, arrêter la méthode de conservation avant intégration.
- Conserver une version numérotée à chaque jalon, sans écrasement. Le contrôle 14_TOOLS/snapshot.py porte uniquement sur les fondations. Vérifier la liste des fichiers à intégrer avant de créer une autre archive. Une sauvegarde de phase 0–1 regroupe documents, PDF, scripts et structure. Elle omet les fichiers réinstallables et les ZIP des logiciels. Ce double sur le même disque protège d’une modification involontaire, pas d’une panne. Avant production, prévoir une seconde copie sur support distinct et contrôler la restauration.
- Sur la RTX, recopier le projet autorisé ou extraire l’archive et y adjoindre les deux ZIP pour un démarrage sans réseau. Les ZIP se trouvent au premier niveau de 15_CACHE. Recréer les outils, puis comparer le relevé JSON et les trois PNG. Référencer la bibliothèque par le dossier local sous 04_ASSETS/Characters/library ou importer uniquement la main requise.
- Après création de scènes, rechercher les fichiers manquants dans Blender, rouvrir le projet depuis un autre chemin, vérifier les textures et caches, rendre le début, le contact et la fin. Comparer les images en tenant compte du bruit. Vérifier le retour sur le poste source avant de généraliser une mise à jour. Pas de migration automatique des simulations.
