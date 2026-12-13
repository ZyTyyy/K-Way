"""Vérifie l'index et, sur demande, sauvegarde les fondations documentaires."""
from pathlib import Path
import argparse
import hashlib
import ast
import re
import zipfile
import json

root = Path(__file__).resolve().parents[1]
sections = """00_PRODUCTION 01_CREATIVE_DIRECTION 02_REFERENCES 03_STORYBOARD
04_ASSETS 05_ENVIRONMENTS 06_ANIMATION 07_SIMULATIONS 08_SHOTS 09_LIGHTING
10_AUDIO 11_RENDER 12_COMPOSITING 13_DELIVERY 14_TOOLS 15_CACHE""".split()
departments = "Characters Garments Architecture Props Materials Textures".split()
required = """AGENTS.md README.md 00_PRODUCTION/PRODUCTION_STATUS.md
00_PRODUCTION/NEXT_STEPS.md 00_PRODUCTION/TECHNICAL_PIPELINE.md
00_PRODUCTION/LICENSES.md 00_PRODUCTION/ASSET_REGISTER.md
00_PRODUCTION/ESTIMATION.md 00_PRODUCTION/AUDIT_MACHINE.md
01_CREATIVE_DIRECTION/CREATIVE_BRIEF.md 01_CREATIVE_DIRECTION/ART_DIRECTION.md
01_CREATIVE_DIRECTION/TROIS_PISTES.md 02_REFERENCES/MARQUE_ET_PARIS.md
02_REFERENCES/HUMAINS_ET_CAPTURE.md 02_REFERENCES/NYLON_ET_SIMULATIONS.md
02_REFERENCES/OUTILS_ET_POSTPRODUCTION.md 03_STORYBOARD/STORYBOARD.md
08_SHOTS/SHOT_LIST.md 14_TOOLS/restore.py 14_TOOLS/preflight.py
14_TOOLS/bench_cycles.py 14_TOOLS/estimation.py""".split()


def sources():
    paths = [root/'.gitignore', root/'README.md', root/'AGENTS.md',
             root/'00_PRODUCTION/BRIEF_ORIGINAL.txt']
    paths.extend((root/'00_PRODUCTION').glob('STATION_*.json'))
    paths.extend((root/'01_CREATIVE_DIRECTION/output/pdf').glob('Choisir_la_realisation_v*.pdf'))
    paths.extend((root/'14_TOOLS').glob('*.py'))
    dirs = [root/s for s in sections] + [root/'04_ASSETS'/s for s in departments]
    for folder in dirs:
        if not folder.is_dir():
            raise SystemExit(f"Dossier absent {folder}")
        paths.extend(folder.glob('*.md'))
        if (folder/'.gitkeep').is_file():
            paths.append(folder/'.gitkeep')
    return {f.relative_to(root).as_posix():f for f in sorted(paths)}


def verify(files):
    for name in required:
        if name not in files:
            raise SystemExit("Document manquant " + name)
    links=set()
    local=0
    for name,path in files.items():
        if not path.is_file() or not path.resolve().is_relative_to(root):
            raise SystemExit("Source invalide " + name)
        if path.name=='.gitkeep':
            continue
        if not path.stat().st_size:
            raise SystemExit("Fichier vide " + name)
        if path.suffix=='.pdf':
            if path.read_bytes()[:4]!=b'%PDF':
                raise SystemExit("PDF invalide " + name)
            continue
        content=path.read_text(encoding="utf-8-sig")
        if path.suffix=='.py':
            ast.parse(content,filename=name)
        if path.suffix=='.json':
            json.loads(content)
        if path.suffix!='.md':
            continue
        for match in re.finditer(r'\]\(([^)]+)\)',content):
            target=match.group(1)
            if target.startswith('https://'):
                links.add(target)
                continue
            resolved=(path.parent/target.split('#')[0]).resolve()
            if not resolved.is_relative_to(root) or resolved.relative_to(root).as_posix() not in files:
                raise SystemExit(f"Lien non transférable dans {name} vers {target}")
            local+=1
    print(f"OK  {len(files)} fichiers, {local} liens internes, {len(links)} URL externes référencées.")
    print("Contrôle local uniquement. Les URL externes ne sont pas requêtées.")


def backup(files,version):
    folder=root/'00_PRODUCTION/sauvegardes'
    folder.mkdir(exist_ok=True)
    file=folder/f'KSL_fondations_{version}.zip'
    check=file.with_suffix('.sha256')
    if check.exists() or file.exists():
        raise SystemExit("Version existante, choisir le numéro suivant.")
    prefix="KWAY_SECOND_LIFE/"
    with zipfile.ZipFile(file,'x',zipfile.ZIP_DEFLATED) as z:
        for name,path in files.items():
            z.write(path,prefix+name)
    with zipfile.ZipFile(file) as z:
        if z.testzip() is not None or len(z.infolist())!=len(files):
            raise SystemExit('Échec du test ZIP')
        for name,path in files.items():
            if z.read(prefix+name)!=path.read_bytes():
                raise SystemExit("Échec du contrôle " + name)
    digest=hashlib.sha256(file.read_bytes()).hexdigest()
    with check.open('x',encoding='ascii') as f:
        f.write(digest+'  '+file.name+'\n')
    print("OK  "+file.name+"  "+digest)


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--version',help="Créer une archive sous un identifiant libre, par exemple v002")
    args=cli.parse_args()
    if args.version is not None and not re.fullmatch(r'v\d{3,5}',args.version):
        cli.error("Version attendue de type v002.")
    files=sources()
    verify(files)
    if args.version:
        backup(files,args.version)
