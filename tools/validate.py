#!/usr/bin/env python3
"""Lightweight structure checks, not an EU5 parser or runtime test."""
from pathlib import Path
import json, re, sys, struct
ROOT = Path(__file__).resolve().parents[1]
errors=[]
def check(ok,msg):
    if not ok: errors.append(msg)
def read(path): return path.read_text(encoding='utf-8-sig')
def scan(text):
    # Strip line comments and quoted strings, preserving the remaining structure.
    return re.sub(r'"(?:\\.|[^"\\])*"|#[^\n]*', '', text)
try:
    meta=json.loads(read(ROOT/'.metadata/metadata.json'))
    check(meta.get('id')=='faster.universalis.port.balanced','Unexpected mod ID')
    check(meta.get('game_id')=='eu5','Incorrect game ID')
    check(not meta.get('relationships'),'Unexpected dependencies')
    check(bool(re.fullmatch(r'\d+\.\d+\.\d+',meta.get('version',''))),'Invalid version')
    check(meta.get('supported_game_version')=='1.4.*','Unexpected supported version (review deliberately if changing)')
    check(f"## {meta['version']} " in read(ROOT/'CHANGELOG.md'),'Changelog missing current version')
except (OSError,ValueError,KeyError) as e: errors.append(str(e))
files=[]
for base in ('in_game','loading_screen','main_menu'):
    files.extend(p for p in (ROOT/base).rglob('*') if p.is_file() and p.suffix in ('.txt','.gui','.yml'))
check(bool(files),'No game scripts found')
for p in files:
    s=read(p)
    if p.suffix=='.yml': continue
    tokens=re.finditer(r'"(?:\\.|[^"\\])*"|#[^\n]*|[{}"]',s)
    depth=0
    for m in tokens:
        t=m.group()
        if t=='{': depth+=1
        elif t=='}':
            depth-=1
            if depth<0: errors.append(f'{p.relative_to(ROOT)}: unexpected closing brace');break
        elif t=='"': errors.append(f'{p.relative_to(ROOT)}: unterminated string')
    check(depth==0,f'{p.relative_to(ROOT)}: unbalanced braces')
scripted_gui=read(ROOT/'in_game/common/scripted_guis/fub14_settings.txt')
sgui_names=set(re.findall(r'^\s*(fub14_\w+)\s*=\s*\{',scripted_gui,re.M))
loc=read(ROOT/'main_menu/localization/english/fub14_l_english.yml')
loc_keys=set(re.findall(r'^\s+(fub14_\w+):',loc,re.M))
for p in ROOT.joinpath('in_game/gui').rglob('*.gui'):
    s=read(p)
    for key in re.findall(r"GetScriptedGui\('([^']+)'\)",s): check(key in sgui_names,f'{p.name}: missing scripted GUI {key}')
    for key in re.findall(r'\b(?:text|title)\s*=\s*"(fub14_\w+)"',s): check(key in loc_keys,f'{p.name}: missing localization {key}')
# Check mod-owned scripted calls and pulse hooks (does not validate engine semantics).
common=list((ROOT/'in_game/common').rglob('*.txt'))
all_defs=set()
for p in common:
    all_defs.update(re.findall(r'^\s*(fub14_\w+)\s*=\s*\{',read(p),re.M))
for p in common:
    t=scan(read(p))
    for key in re.findall(r'\b(fub14_\w+)\s*=\s*(?:yes|no)\b',t):
        check(key in all_defs,f'{p.name}: undefined scripted call {key}')
    for block in re.findall(r'\bon_actions\s*=\s*\{([^{}]*)\}',t):
        for key in re.findall(r'\bfub14_\w+\b',block):
            check(key in all_defs,f'{p.name}: undefined on-action {key}')
loc_list=re.findall(r'^\s+(fub14_\w+):',loc,re.M)
check(len(loc_list)==len(set(loc_list)),'Duplicate FU localization keys')
widgets=read(ROOT/'in_game/gui/scripted_widgets/fub14_widgets.txt')
for line in widgets.splitlines():
    if not line.strip() or line.lstrip().startswith('#'): continue
    a,_,b=line.partition('=');p=ROOT/'in_game'/a.strip()
    check(p.is_file(),f'Missing scripted widget {a.strip()}')
    if p.is_file(): check(bool(re.search(r'\bname\s*=\s*"'+re.escape(b.strip())+r'"',read(p))),f'Missing widget name {b.strip()}')
defines=scan(read(ROOT/'loading_screen/common/defines/zz_fum_port_performance.txt'))
expected={'AI_PERFORMANCE_EVALUATE_MARKET_RATIO_PER_BUILDING':'0.03','AI_PERFORMANCE_EVALUATE_MARKET_MINIMUM_PER_BUILDING':'15','AI_PERFORMANCE_EVALUATE_CITY_UPGRADES_MINIMUM':'15','AI_CONSTRUCTION_QUEUE_PARALLEL_CHECK_MAX':'45','AI_CONSTRUCTION_QUEUE_PARALLEL_BUILD_MAX':'22','AI_PERFORMANCE_UTILITY_LOCATIONS_TO_SAMPLE':'15','AI_PERFORMANCE_CABINET_ACTION_LOCATION_SAMPLE_SIZE':'15','AI_PERFORMANCE_CABINET_ACTION_PROVINCE_SAMPLE_SIZE':'4','AI_NUM_EXPANSION_TARGETS':'15','MAX_PORTRAIT_GENERATION_DEPTH':'6','WEIGHT_UPDATE_YEAR_INTERVAL':'4'}
actual=dict(re.findall(r'^\s*([A-Z][A-Z_0-9]+)\s*=\s*([\d.]+)\s*$',defines,re.M))
check(actual==expected,'Balanced define values differ from 0.4.1 baseline (review and update test if intentional)')
for name in ['LICENSE','README.md','CHANGELOG.md','CREDITS.md','docs/PROVENANCE.md','art/thumbnail.svg']:
    check((ROOT/name).is_file(),f'Missing {name}')
try:
    png=(ROOT/'.metadata/thumbnail.png').read_bytes()
    check(png[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',png[16:24])==(1024,1024),'Invalid thumbnail dimensions/header')
except (OSError,struct.error) as e: errors.append(str(e))
if errors:
    print('\n'.join('ERROR: '+x for x in errors),file=sys.stderr);sys.exit(1)
print(f'PASS: {len(files)} game text files; metadata, structure, GUI references, localization, 11 Balanced defines and release files. Not an engine test.')
