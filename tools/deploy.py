#!/usr/bin/env python3
"""Copy reviewed files to an existing local mod; preserve Workshop metadata."""
from pathlib import Path
import argparse, json, shutil, tempfile, subprocess, sys, zipfile
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser(description=__doc__);p.add_argument('mod_folder',type=Path);args=p.parse_args()
dst=args.mod_folder.expanduser().resolve(); mp=dst/'.metadata/metadata.json'
if not mp.is_file(): p.error('Choose the existing FU_1_4_Balanced folder (metadata not found).')
if dst==ROOT or ROOT in dst.parents or dst in ROOT.parents: p.error('Choose a separate installed mod folder.')
old=json.loads(mp.read_text(encoding='utf-8-sig'));new=json.loads((ROOT/'.metadata/metadata.json').read_text(encoding='utf-8-sig'))
if old.get('id')!=new.get('id'): p.error('Installed mod ID does not match; stopping.')
subprocess.run([sys.executable,str(ROOT/'tools/package.py')],check=True)
backup=Path(tempfile.mkdtemp(prefix='eu5-fu-backup-',dir=Path.home()))/dst.name
shutil.copytree(dst,backup)
print('Backup:',backup)
archive=ROOT/'dist'/f'Faster_Universalis_v{new["version"]}.zip'
with zipfile.ZipFile(archive) as z:
    for entry in z.infolist():
        path=Path(entry.filename);rel=Path(*path.parts[1:]);target=dst/rel
        if path.parts[0]!='FU_1_4_Balanced' or '..' in path.parts or path.is_absolute(): raise ValueError('Unsafe ZIP path')
        if rel.as_posix()=='.metadata/metadata.json': continue
        target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(z.read(entry))
# Keep all unknown metadata keys, including any Workshop linkage; only update explicit fields.
for key in ('name','version','supported_game_version','short_description'):
    old[key]=new[key]
mp.write_text(json.dumps(old,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Updated:',dst,'— existing Workshop-related metadata preserved. Check Uploaded mods before publishing. No files deleted.')
