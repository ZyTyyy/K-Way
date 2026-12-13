# K-Way Second Life

**Concept indépendant · Offre fictive · 13 décembre 2026**  
Phases 0 et 1 terminées. Prochaine décision, choisir une réalisation. Le projet reste privé et n’engage pas K-Way.

## À lire en premier

1. [Dossier de choix illustré · PDF, 7 pages](01_CREATIVE_DIRECTION/output/pdf/Choisir_la_realisation_v001.pdf)
2. [Les trois traitements de réalisation](01_CREATIVE_DIRECTION/TROIS_PISTES.md) et [l’intention visuelle et musicale](01_CREATIVE_DIRECTION/ART_DIRECTION.md)
3. [Charge humaine, disque et scénarios de rendu](00_PRODUCTION/ESTIMATION.md)

La piste recommandée, **L’autre manche**, donne un sens à la vague de couleurs. Une personne tend une manche et attend qu’une autre la prenne. La dernière fois que le spectateur reconnaît les trois points de fil bleu sur l’orange, la veste a changé de propriétaire.

## Reprendre la production

| Besoin | Document |
|---|---|
| Demande et stratégie | [Texte fourni](00_PRODUCTION/BRIEF_ORIGINAL.txt) · [Brief de création](01_CREATIVE_DIRECTION/CREATIVE_BRIEF.md) |
| Suivi | [État des phases](00_PRODUCTION/PRODUCTION_STATUS.md) · [Décisions à venir](00_PRODUCTION/NEXT_STEPS.md) · [Consignes de reprise](AGENTS.md) |
| Environnement | [Audit de la GTX 1650](00_PRODUCTION/AUDIT_MACHINE.md) · [Relevé de contrôle](00_PRODUCTION/STATION_GTX1650_v001.json) · [Procédure GTX et RTX](00_PRODUCTION/TECHNICAL_PIPELINE.md) |
| Recherches sourcées | [K-Way et Paris](02_REFERENCES/MARQUE_ET_PARIS.md) · [Humains et capture](02_REFERENCES/HUMAINS_ET_CAPTURE.md) · [Nylon, pluie et simulation](02_REFERENCES/NYLON_ET_SIMULATIONS.md) · [Outils, audio et finition](02_REFERENCES/OUTILS_ET_POSTPRODUCTION.md) |
| Suivi des fichiers | [Ressources](00_PRODUCTION/ASSET_REGISTER.md) · [Licences et droits](00_PRODUCTION/LICENSES.md) |
| Phase 2, en attente | [Cadre du storyboard](03_STORYBOARD/STORYBOARD.md) · [Registre du découpage](08_SHOTS/SHOT_LIST.md) |

## Utilitaires locaux

Depuis ce dossier, sous Windows avec Python 3.13, lancer les vérifications sans installation ni réseau.

~~~powershell
python -B -X utf8 14_TOOLS/restore.py
python -B -X utf8 14_TOOLS/preflight.py
python -B -X utf8 14_TOOLS/estimation.py --secondes 78
python -B -X utf8 14_TOOLS/snapshot.py
~~~

Le dernier appel vérifie les documents et les liens internes. L’option --version v002 permet de créer le prochain instantané documentaire sans remplacer le précédent. Les archives se trouvent dans 00_PRODUCTION/sauvegardes. Elles contiennent la structure et les sources éditoriales et techniques de ces phases, sans les logiciels, la bibliothèque téléchargeable, les caches ou les futurs fichiers de film. Pour une restauration hors ligne, copier aussi les deux ZIP de 15_CACHE. Voir [le protocole de transfert](00_PRODUCTION/TECHNICAL_PIPELINE.md).

Le PDF est déjà livré. Sa source [dossier.py](14_TOOLS/dossier.py) utilise ReportLab 4.4.9 et les polices Arial, Arial Black et Georgia de Windows. Ces dépendances éditoriales étaient disponibles dans l’environnement de création. Elles ne sont pas nécessaires pour lire les documents ou contrôler le poste. Changer le suffixe de version avant de produire un nouveau dossier.
