#!/usr/bin/env python3
"""AECF starter CLI. Reports workflow evidence; does not certify model comprehension."""
from __future__ import annotations
import argparse, datetime as dt, hashlib, json, os, re, shutil, subprocess, sys
from pathlib import Path

SKILL_ID='arm-experience-engineering'; VERSION='2.0.0'
EXIT_FAIL, EXIT_INPUT, EXIT_DEP, EXIT_INFRA = 1,2,3,4
GATES={'discovery':'discovery','designSystem':'design-system','visualValidation':'visual-validation','accessibility':'accessibility','performance':'performance','engineering':'engineering','security':'security'}
UI_PATH=re.compile(r'(^|/)(components?|screens?|views?|pages?|ui|design|styles?|theme|navigation|animations?|graphics?|shaders?)(/|$)|\.arm/experience\.yaml$|\.(tsx?|jsx?|css|scss|sass|less|swift|kt|kts|dart|xml|glsl|metal|wgsl|frag|vert|svg|riv|lottie|storyboard|xib)$',re.I)
BACKEND_PATH=re.compile(r'(^|/)(api|server|backend|db|database|migrations?|infra|terraform)(/|$)|\.(sql|prisma)$',re.I)
UI_SIGNAL=re.compile(r'(<(div|button|view|text|image|canvas|svg)\b|@Composable|SwiftUI|UIView|Jetpack Compose|AnimationController|CustomPainter|@keyframes|\b(animation|transition|navigate|navigation|gesture|shader|material|font-size|padding|margin|background-color)\b)',re.I)

def sha(data: bytes)->str: return hashlib.sha256(data).hexdigest()
def run(args,cwd):
 p=subprocess.run(args,cwd=cwd,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 if p.returncode: raise RuntimeError(p.stderr.strip() or f"command failed: {' '.join(args)}")
 return p.stdout.strip()
def git(project,*args): return run(['git',*args],project)
def load_yaml(path):
 try: import yaml
 except ImportError: raise MissingDependency('PyYAML is required to read policy/discovery YAML (pip install PyYAML)')
 try:
  import yaml
  return yaml.safe_load(Path(path).read_text())
 except Exception as e: raise InvalidInput(f'Invalid YAML {path}: {e}')
class MissingDependency(Exception): pass
class InvalidInput(Exception): pass

def distribution_root(project):
 installed=project/'.arm/experience/skill-distribution'
 return installed if installed.is_dir() else Path(__file__).resolve().parents[1]

def distribution_hash(project):
 root=distribution_root(project); h=hashlib.sha256()
 excluded={'.arm','.git','reports','__pycache__','dist'}
 for f in sorted(x for x in root.rglob('*') if x.is_file() and not any(part in excluded for part in x.relative_to(root).parts) and x.suffix!='.pyc'):
  rel=f.relative_to(root).as_posix().encode(); h.update(len(rel).to_bytes(4,'big'));h.update(rel); data=f.read_bytes();h.update(len(data).to_bytes(8,'big'));h.update(data)
 return h.hexdigest()

def schema_errors(value, schema, path='$'):
 errors=[]; typ=schema.get('type')
 checks={'object':lambda x:isinstance(x,dict),'array':lambda x:isinstance(x,list),'string':lambda x:isinstance(x,str),'integer':lambda x:isinstance(x,int) and not isinstance(x,bool),'number':lambda x:isinstance(x,(int,float)) and not isinstance(x,bool),'boolean':lambda x:isinstance(x,bool),'null':lambda x:x is None}
 if typ in checks and not checks[typ](value): return [f'{path}: expected {typ}']
 if 'const' in schema and value!=schema['const']: errors.append(f'{path}: must equal schema const')
 if 'enum' in schema and value not in schema['enum']: errors.append(f'{path}: value outside schema enum')
 if isinstance(value,dict):
  for key in schema.get('required',[]):
   if key not in value: errors.append(f'{path}: missing {key}')
  props=schema.get('properties',{})
  for key,item in value.items():
   if key in props: errors.extend(schema_errors(item,props[key],f'{path}.{key}'))
   elif schema.get('additionalProperties') is False: errors.append(f'{path}: unexpected property {key}')
 if isinstance(value,list):
  if len(value)<schema.get('minItems',0): errors.append(f'{path}: too few items')
  if 'items' in schema:
   for i,item in enumerate(value): errors.extend(schema_errors(item,schema['items'],f'{path}[{i}]'))
 if isinstance(value,str):
  if len(value)<schema.get('minLength',0): errors.append(f'{path}: string shorter than minLength')
  if 'pattern' in schema and not re.search(schema['pattern'],value): errors.append(f'{path}: string pattern mismatch')
  if schema.get('format')=='date-time':
   try:
    if dt.datetime.fromisoformat(value.replace('Z','+00:00')).tzinfo is None: raise ValueError()
   except ValueError: errors.append(f'{path}: invalid date-time')
 return errors

def validate_against_schema(project, name, value):
 path=distribution_root(project)/'schemas'/name
 try: schema=json.loads(path.read_text())
 except Exception as e: raise InvalidInput(f'Missing/invalid schema {path}: {e}')
 return schema_errors(value,schema)

def validate_discovery(project, spec_path='.arm/experience.yaml'):
 path=project/spec_path
 if not path.is_file(): return [f'missing Platform Discovery specification: {spec_path}']
 try: value=load_yaml(path)
 except (MissingDependency,InvalidInput) as e: return [str(e)]
 errs=validate_against_schema(project,'discovery.schema.json',value)
 if errs: return errs
 x=value['experience']; profile=x['experience_profile']; motion=x['motion']; graphics=x['graphics']
 motion_map={'none':'none','minimal':'minimal','functional':'functional','expressive':'advanced','cinematic':'cinematic'}
 if motion['enabled'] != (profile['motion']!='none'): errs.append('experience_profile.motion conflicts with motion.enabled')
 if motion['complexity'] != motion_map[profile['motion']]: errs.append('experience_profile.motion conflicts with motion.complexity')
 rendering=profile['rendering']; shader_effects=profile['shader_effects']
 if graphics['three_dimensional'] != (rendering=='3d'): errs.append('experience_profile.rendering conflicts with graphics.three_dimensional')
 if graphics['shaders'] != (shader_effects!='none'): errs.append('experience_profile.shader_effects conflicts with graphics.shaders')
 if rendering=='static' and shader_effects!='none': errs.append('static rendering cannot enable shader effects')
 composition=profile['composition']
 if x['product_type'] in ['website','web_application','pwa'] and x['platform']!='web': errs.append('web product_type requires web platform')
 if x['product_type']=='mobile_application' and x['platform'] not in ['mobile','ios','android']: errs.append('mobile_application requires mobile or native mobile platform')
 if x['product_type']=='desktop_application' and x['platform']!='desktop': errs.append('desktop_application requires desktop platform')
 if composition in ['no-folds','one-fold','multiple-folds'] and x['platform']!='web': errs.append('fold composition is only valid for web platform')
 if composition in ['one-screen','multiple-screens'] and x['platform'] not in ['mobile','ios','android']: errs.append('screen composition requires mobile or native mobile platform')
 if composition=='mixed' and x['platform'] not in ['web','mobile']: errs.append('mixed composition requires web or mobile platform')
 if 'offline' in profile['characteristics'] and not x['requirements']['offline']: errs.append('offline characteristic requires requirements.offline=true')
 if 'native_hardware' in profile['characteristics'] and not (x['native_capabilities'] or x['requirements']['hardware']): errs.append('native_hardware characteristic requires a declared native or hardware capability')
 if 'spatial_3d' in profile['characteristics'] and rendering!='3d': errs.append('spatial_3d characteristic requires 3D rendering')
 return errs

def validate_policy(project):
 path=project/'.arm/experience-policy.yaml'
 if not path.is_file(): raise InvalidInput(f'Missing required policy: {path}')
 d=load_yaml(path)
 schema_problem=validate_against_schema(project,'experience-policy.schema.json',d)
 if schema_problem: raise InvalidInput('Policy schema validation failed: '+'; '.join(schema_problem))
 need=['version','skill','enforcement','scope','required_gates','evidence','exceptions']
 if not isinstance(d,dict) or any(k not in d for k in need): raise InvalidInput('Policy missing required top-level fields')
 if d['version']!=2 or d['skill'].get('id')!=SKILL_ID or d['skill'].get('required') is not True or d['skill'].get('minimum_version')!='2.0.0' or not re.fullmatch(r'[0-9a-f]{64}',d['skill'].get('distribution_hash','')): raise InvalidInput('Unsupported policy or skill version')
 if d['enforcement'].get('mode')!='strict' or d['enforcement'].get('fail_closed') is not True: raise InvalidInput('Policy must be strict and fail-closed')
 if d['skill']['distribution_hash']!=distribution_hash(project): raise InvalidInput('Installed skill distribution hash differs from policy pin')
 if not d['evidence'].get('required') or not d['evidence'].get('bind_to_commit') or not d['evidence'].get('verify_policy_version'): raise InvalidInput('Policy must require commit-bound evidence and policy version validation')
 if not set(GATES.values()).issubset(set(d['required_gates'])): raise InvalidInput('Policy omits one or more AECF gates')
 if any(d['exceptions'].get(k) is not True for k in ['enabled','require_approval','require_expiration','require_justification']): raise InvalidInput('Waivers must be enabled with approval, expiry and justification')
 return d

def changed_files(project,base,head,staged=False):
 args=['diff','--cached','--name-only','-z'] if staged else ['diff','--name-only','-z',f'{base}...{head}']
 return [x for x in git(project,*args).split('\0') if x]
def classify(project,base,head,staged=False):
 files=changed_files(project,base,head,staged); hits=[]; backend=[]; uncertain=[]
 for f in files:
  p=project/f
  if f == '.arm/experience-policy.yaml' or f.startswith('.github/workflows/') or f == 'AGENTS.md' or f == 'CODEOWNERS': uncertain.append(f)
  elif UI_PATH.search(f): hits.append({'path':f,'reason':'experience path/extension'})
  elif BACKEND_PATH.search(f): backend.append(f)
  else:
   try: body=git(project,'diff','--cached','--unified=0','--',f) if staged else git(project,'diff','--unified=0',f'{base}...{head}','--',f)
   except RuntimeError: body=''
   if UI_SIGNAL.search(body): hits.append({'path':f,'reason':'UI or interaction content in diff'})
   elif body and re.search(r'\b(import|require|dependency|asset|route|token|color|font|spacing)\b',body,re.I): uncertain.append(f)
 if hits: status='APPLICABLE'
 elif uncertain: status='REVIEW_REQUIRED'
 elif files and len(backend)==len(files): status='NOT_APPLICABLE'
 elif not files: status='NOT_APPLICABLE'
 else: status='REVIEW_REQUIRED'
 return {'status':status,'files':files,'experience':hits,'backend_only':backend,'review_required':uncertain,'reason':'UI paths/content detected' if hits else ('uncertain impact requires human review' if uncertain or status=='REVIEW_REQUIRED' else 'no UI impact detected by current classifier')}

def valid_waiver(project,gate,files):
 p=project/'.arm/waivers.yaml'
 if not p.exists(): return False
 d=load_yaml(p); now=dt.datetime.now(dt.timezone.utc)
 items=d.get('waivers',[]) if isinstance(d,dict) else []
 if isinstance(d,dict) and 'waiver' in d: items=[d]
 for item in items:
  try:
   w=item['waiver']; exp=dt.datetime.fromisoformat(w['expires_at'].replace('Z','+00:00'))
   if w.get('gate')!=gate or exp<=now or not w.get('justification') or not w.get('ticket') or not w.get('approved_by') or w.get('requested_by')==w.get('approved_by'): continue
   scope=w.get('scope',[])
   if scope and all(any(Path(f).match(s) or f==s for s in scope) for f in files): return True
  except (KeyError,ValueError,TypeError): continue
 return False

def validate_manifest(project,commit,files,policy):
 p=project/'.arm/experience-manifest.json'
 if not p.exists(): return ['missing .arm/experience-manifest.json']
 try: m=json.loads(p.read_text())
 except Exception as e: return [f'invalid manifest JSON: {e}']
 errs=validate_against_schema(project,'compliance-manifest.schema.json',m)
 if m.get('schemaVersion')!=2: errs.append('unsupported manifest schemaVersion')
 sk=m.get('skill',{})
 if sk.get('id')!=SKILL_ID or sk.get('version')!=VERSION: errs.append('skill id/version mismatch')
 actual_skill_hash=distribution_hash(project)
 if not re.fullmatch(r'sha256:[0-9a-f]{64}',sk.get('distributionHash','')): errs.append('missing valid skill distribution hash')
 elif sk.get('distributionHash')!='sha256:'+actual_skill_hash: errs.append('skill distribution hash mismatch')
 if policy['skill'].get('distribution_hash')!=actual_skill_hash: errs.append('installed skill distribution does not match policy pin')
 discovery=m.get('discovery',{})
 discovery_path=project/discovery.get('path','.arm/experience.yaml')
 if discovery.get('path')!='.arm/experience.yaml' or not discovery_path.is_file() or discovery.get('sha256')!=sha(discovery_path.read_bytes()): errs.append('discovery specification path/hash mismatch')
 errs.extend(validate_discovery(project))
 c=m.get('change',{})
 if c.get('commit')!=commit: errs.append('manifest is not bound to target commit')
 if c.get('platform') not in policy['scope']['platforms']: errs.append('platform outside policy scope')
 pol=m.get('policy',{})
 pp=project/'.arm/experience-policy.yaml'
 if pol.get('version')!=policy['version'] or pol.get('sha256')!=sha(pp.read_bytes()): errs.append('policy version/hash mismatch')
 declared={x.get('path'):x.get('sha256') for x in c.get('files',[]) if isinstance(x,dict)}
 for f in files:
  fp=project/f
  if f not in declared: errs.append(f'changed file absent from manifest: {f}')
  elif fp.exists() and declared[f]!=sha(fp.read_bytes()): errs.append(f'file hash mismatch: {f}')
 evidence=m.get('evidence',[]); evmap={e.get('gate'):e for e in evidence if isinstance(e,dict)}
 gatevals=m.get('gates',{})
 for name in GATES:
  raw=GATES[name]; val=gatevals.get(name)
  if val=='WAIVED' and valid_waiver(project,raw,files): continue
  if val!='PASS': errs.append(f'{name} gate is not PASS') ; continue
  e=evmap.get(raw)
  if not e: errs.append(f'{name} has no tool-produced evidence record'); continue
  if e.get('result')!='PASS' or e.get('commit')!=commit or not e.get('tool'): errs.append(f'{name} evidence result/commit/tool invalid'); continue
  if not e.get('files') or any(f not in files for f in e.get('files',[])): errs.append(f'{name} evidence does not identify changed files'); continue
  rp=project/e.get('report','')
  if not rp.is_file(): errs.append(f'{name} evidence report missing'); continue
  if e.get('sha256')!=sha(rp.read_bytes()): errs.append(f'{name} report hash mismatch'); continue
  try:
   report=json.loads(rp.read_text())
   if report.get('tool')!=e.get('tool') or report.get('commit')!=commit or report.get('result')!='PASS' or report.get('gate')!=raw: errs.append(f'{name} report content does not corroborate the evidence record'); continue
   if not set(e.get('files',[])).issubset(set(report.get('files',[]))): errs.append(f'{name} report does not cover the declared files'); continue
  except Exception: errs.append(f'{name} report must be normalized JSON evidence'); continue
  try:
   stamp=dt.datetime.fromisoformat(e['timestamp'].replace('Z','+00:00'))
   if stamp.tzinfo is None or (dt.datetime.now(dt.timezone.utc)-stamp).total_seconds()>86400: errs.append(f'{name} evidence stale or timezone missing')
  except Exception: errs.append(f'{name} evidence timestamp invalid')
 expected_result='WAIVED' if any(v=='WAIVED' for v in gatevals.values()) else 'PASS'
 if m.get('result')!=expected_result: errs.append(f'manifest result must be {expected_result}')
 if errs: return errs
 return []

def check_design(project):
 token=project/'core/design-system/tokens.json'
 if not token.exists(): return ['design token source not found; project adapter required']
 try: d=json.loads(token.read_text())
 except Exception as e: return [f'invalid token JSON: {e}']
 return [] if isinstance(d,dict) and d else ['design tokens must be a non-empty object']

def output(data,args):
 raw=json.dumps(data,indent=2,ensure_ascii=False)
 if getattr(args,'json',None): Path(args.json).write_text(raw+'\n')
 if getattr(args,'markdown',None): Path(args.markdown).write_text('# ARM Experience report\n\n```json\n'+raw+'\n```\n')
 print(raw)

def main(argv=None):
 ap=argparse.ArgumentParser(prog='arm-experience'); sub=ap.add_subparsers(dest='cmd',required=True)
 def opts(p,proj=True):
  if proj:p.add_argument('--project',default='.')
  p.add_argument('--json');p.add_argument('--markdown')
 p=sub.add_parser('init');opts(p);p.add_argument('--force',action='store_true')
 p=sub.add_parser('doctor');opts(p)
 p=sub.add_parser('classify');opts(p);p.add_argument('--base',default='HEAD^');p.add_argument('--head',default='HEAD');p.add_argument('--staged',action='store_true')
 p=sub.add_parser('validate');opts(p);p.add_argument('--discovery',default='.arm/experience.yaml');p.add_argument('--platform');p.add_argument('--mode',choices=['strict'],default='strict');p.add_argument('--base',default='HEAD^');p.add_argument('--head',default='HEAD');p.add_argument('--staged',action='store_true')
 for cmd in ['audit','evidence','compliance','report','check-policy','check-discovery','check-design-system','check-performance','check-accessibility','check-visual']:
  p=sub.add_parser(cmd);opts(p);p.add_argument('--base',default='HEAD^');p.add_argument('--head',default='HEAD');p.add_argument('--platform');p.add_argument('--spec',default='.arm/experience.yaml');p.add_argument('--type',default='screen');p.add_argument('--generate',action='store_true');p.add_argument('--evidence-dir',default='.arm/evidence');p.add_argument('--manifest',default='.arm/experience-manifest.json')
 a=ap.parse_args(argv); project=Path(a.project).resolve()
 try:
  if a.cmd=='init':
   source=Path(__file__).resolve().parents[1]
   if (source/'skill-distribution').is_dir(): source=source/'skill-distribution'
   target=project/'.arm/experience'
   target.mkdir(parents=True,exist_ok=True)
   for rel in ['cli/arm_experience.py','schemas/experience-policy.schema.json','schemas/compliance-manifest.schema.json','schemas/discovery.schema.json','AGENTS.md']:
    src=source/rel; dst=target/'AGENTS.template.md' if rel=='AGENTS.md' else target/rel
    if dst.exists() and not a.force: raise InvalidInput(f'{dst} exists; use --force to replace')
    dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dst)
   dist=target/'skill-distribution'
   if dist.exists(): shutil.rmtree(dist)
   shutil.copytree(source,dist,ignore=shutil.ignore_patterns('.git','reports','dist','__pycache__','*.pyc'))
   example=target/'EXPERIENCE.template.yaml';shutil.copy2(source/'templates/platform-discovery.yaml',example)
   pol=source/'.arm/experience-policy.yaml'; dst=project/'.arm/experience-policy.yaml';dst.parent.mkdir(exist_ok=True)
   if dst.exists() and not a.force: raise InvalidInput(f'{dst} exists; use --force to replace')
   shutil.copy2(pol,dst)
   import yaml
   cfg=yaml.safe_load(dst.read_text());cfg['skill']['distribution_hash']=distribution_hash(project);dst.write_text(yaml.safe_dump(cfg,sort_keys=False))
   output({'result':'PASS','installed':str(target),'note':'Add guidance to existing AGENTS.md and configure CI/branch rules.'},a);return 0
  if a.cmd=='doctor':
   d={'python':sys.version.split()[0],'git':shutil.which('git') is not None,'pyyaml':False,'policy':(project/'.arm/experience-policy.yaml').exists(),'manifest':(project/'.arm/experience-manifest.json').exists()}
   try: import yaml; d['pyyaml']=True
   except ImportError: pass
   d['status']='PASS' if d['git'] and d['pyyaml'] and d['policy'] else 'FAIL';output(d,a);return 0 if d['status']=='PASS' else EXIT_DEP
  if a.cmd=='classify':
   d=classify(project,a.base,a.head,getattr(a,'staged',False));output(d,a);return EXIT_FAIL if d['status']=='REVIEW_REQUIRED' else 0
  policy=validate_policy(project)
  if a.cmd=='check-policy': output({'result':'PASS','policy_version':policy['version'],'skill':SKILL_ID},a);return 0
  if a.cmd=='check-discovery':
   errs=validate_discovery(project,a.spec)
   if errs: output({'result':'FAIL','errors':errs},a);return EXIT_FAIL
   commit=git(project,'rev-parse',a.head);c=classify(project,a.base,a.head);files=c['files'] or [a.spec]
   report={'gate':'discovery','tool':'arm-experience/check-discovery','result':'PASS','commit':commit,'files':files,'timestamp':dt.datetime.now(dt.timezone.utc).isoformat()}
   output(report,a);return 0
  if a.cmd=='check-design-system':
   errs=check_design(project);output({'result':'FAIL' if errs else 'PASS','errors':errs},a);return EXIT_FAIL if errs else 0
  if a.cmd in ['check-visual','check-performance','check-accessibility']:
   c=classify(project,a.base,a.head)
   if c['status']=='NOT_APPLICABLE': output({'result':'NOT_APPLICABLE','classification':c},a);return 0
   commit=git(project,'rev-parse',a.head); errs=validate_manifest(project,commit,c['files'],policy)
   gate={'check-visual':'visualValidation','check-performance':'performance','check-accessibility':'accessibility'}[a.cmd]
   output({'result':'FAIL' if errs else 'PASS','gate':gate,'commit':commit,'errors':errs},a);return EXIT_FAIL if errs else 0
  if a.cmd in ['audit','report']:
   c=classify(project,a.base,a.head); output({'classification':c,'policy':policy,'limitations':'branch protection and remote CI configuration require repository administrator'},a);return 0 if c['status']!='REVIEW_REQUIRED' else EXIT_FAIL
  if a.cmd=='evidence' and a.generate:
   c=classify(project,a.base,a.head)
   if c['status']!='APPLICABLE': raise InvalidInput('Evidence manifest generation requires an applicable, unambiguous UI diff')
   discovery_errors=validate_discovery(project)
   if discovery_errors: raise InvalidInput('Platform Discovery failed: '+'; '.join(discovery_errors))
   commit=git(project,'rev-parse',a.head); evidence_dir=project/a.evidence_dir
   reports=[]
   for rp in sorted(evidence_dir.glob('*.json')) if evidence_dir.exists() else []:
    try: report=json.loads(rp.read_text())
    except Exception as e: raise InvalidInput(f'Invalid tool report {rp}: {e}')
    gate=report.get('gate')
    if gate not in GATES.values() or report.get('result')!='PASS' or report.get('commit')!=commit or not report.get('tool') or not set(c['files']).issubset(set(report.get('files',[]))):
     raise InvalidInput(f'Tool report lacks PASS, target commit, tool identity, or changed-file coverage: {rp}')
    stamp=report.get('timestamp')
    if not stamp: raise InvalidInput(f'Tool report lacks timestamp: {rp}')
    reports.append({'gate':gate,'tool':report['tool'],'result':'PASS','commit':commit,'files':report['files'],'report':rp.relative_to(project).as_posix(),'sha256':sha(rp.read_bytes()),'timestamp':stamp})
   gate_evidence={x['gate']:x for x in reports}
   missing=[g for g in GATES.values() if g not in gate_evidence and not valid_waiver(project,g,c['files'])]
   if missing: raise InvalidInput('Missing normalized, passing tool reports for gates: '+', '.join(missing))
   gate_values={k:('PASS' if GATES[k] in gate_evidence else 'WAIVED') for k in GATES}
   policy_path=project/'.arm/experience-policy.yaml'
   manifest={'schemaVersion':2,'skill':{'id':SKILL_ID,'version':VERSION,'distributionHash':'sha256:'+distribution_hash(project)},'change':{'platform':a.platform or 'web','type':a.type,'commit':commit,'files':[{'path':f,'sha256':sha((project/f).read_bytes())} for f in c['files']]},'policy':{'version':policy['version'],'sha256':sha(policy_path.read_bytes())},'discovery':{'path':'.arm/experience.yaml','sha256':sha((project/'.arm/experience.yaml').read_bytes())},'gates':gate_values,'evidence':reports,'result':'WAIVED' if 'WAIVED' in gate_values.values() else 'PASS'}
   out=project/a.manifest;out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(manifest,indent=2)+'\n')
   output({'result':manifest['result'],'manifest':str(out),'commit':commit,'gates':gate_values},a);return 0
  if a.cmd in ['validate','evidence','compliance']:
   c=classify(project,a.base,a.head,getattr(a,'staged',False))
   if c['status']=='NOT_APPLICABLE': output({'result':'NOT_APPLICABLE','classification':c,'reason':c['reason']},a);return 0
   if c['status']=='REVIEW_REQUIRED': output({'result':'FAIL','classification':c,'error':'classification uncertain; mandatory review required'},a);return EXIT_FAIL
   discovery_errors=validate_discovery(project,getattr(a,'discovery','.arm/experience.yaml'))
   if discovery_errors: output({'result':'FAIL','errors':discovery_errors},a);return EXIT_FAIL
   commit=git(project,'rev-parse',a.head)
   if a.platform and a.platform not in policy['scope']['platforms']: raise InvalidInput(f'platform not in policy: {a.platform}')
   errs=validate_manifest(project,commit,c['files'],policy)
   output({'result':'FAIL' if errs else 'PASS','classification':c,'commit':commit,'errors':errs},a);return EXIT_FAIL if errs else 0
  raise InvalidInput(f'Unknown command {a.cmd}')
 except MissingDependency as e: print(str(e),file=sys.stderr);return EXIT_DEP
 except InvalidInput as e: print(str(e),file=sys.stderr);return EXIT_INPUT
 except (RuntimeError,OSError) as e: print(str(e),file=sys.stderr);return EXIT_INFRA
if __name__=='__main__': sys.exit(main())
