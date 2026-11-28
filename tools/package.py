#!/usr/bin/env python3
"""Build local install ZIP from a limited set of repository files; no publishing."""
from pathlib import Path
import json, subprocess, sys, zipfile
ROOT=Path(__file__).resolve().parents[1]
subprocess.run([sys.executable,str(ROOT/'tools/validate.py')],check=True)
meta=json.loads((ROOT/'.metadata/metadata.json').read_text(encoding='utf-8-sig'))
# Avoid leaking Workshop item linkage or local metadata into downloadable release.
public_keys={'name','id','version','game_id','supported_game_version','short_description','tags','relationships','game_custom_data'}
meta={k:v for k,v in meta.items() if k in public_keys}
meta['game_custom_data']={}
files=['.metadata/thumbnail.png','LICENSE','README.txt','README.md','CREDITS.md','CHANGELOG.md','docs/PROVENANCE.md','art/thumbnail.svg']
for folder in ('in_game','loading_screen','main_menu'):
    files.extend(p.relative_to(ROOT).as_posix() for p in (ROOT/folder).rglob('*') if p.is_file() and p.suffix in ('.txt','.gui','.yml'))
out=ROOT/'dist'/f'Faster_Universalis_v{meta["version"]}.zip';out.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    z.writestr('FU_1_4_Balanced/.metadata/metadata.json',json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
    for name in sorted(files): z.write(ROOT/name,'FU_1_4_Balanced/'+name)
with zipfile.ZipFile(out) as z: assert z.testzip() is None
print(out)
