import importlib.util, json, subprocess, tempfile, unittest, datetime, re
from pathlib import Path

CLI=Path(__file__).resolve().parents[1]/'cli/arm_experience.py'
spec=importlib.util.spec_from_file_location('aecf',CLI); mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
POLICY=CLI.parents[1]/'.arm/experience-policy.yaml'
class ClassifierTests(unittest.TestCase):
 def repo(self):
  t=tempfile.TemporaryDirectory(); p=Path(t.name)
  def g(*a): subprocess.run(['git',*a],cwd=p,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  g('init','-q');g('config','user.email','test@example.com');g('config','user.name','test')
  (p/'README.md').write_text('base\n');(p/'.arm').mkdir();(p/'.arm/experience.yaml').write_text('''experience:
  platform: web
  targets: [desktop-browser]
  product_type: website
  audience: visitors
  experience_profile:
    archetype: informational
    characteristics: [content]
    composition: no-folds
    motion: none
    rendering: static
    shader_effects: none
    selection_basis: discovery
    rationale: static single-view site
  implementation: {strategy: existing-stack, framework: react, stack_existing: true}
  architecture: {existing_project: true, preserve_existing_patterns: true}
  operating_systems: [macos]
  devices: [desktop]
  native_capabilities: []
  graphics: {three_dimensional: false, shaders: false, adaptive_quality: false}
  motion: {enabled: false, complexity: none}
  requirements: {performance: budget, accessibility: WCAG, offline: false, distribution: web, security: standard, hardware: []}
  design_system: {existing: false, source: \"\"}
  governance: {skill_required: true, enforcement: strict}
''');policy=re.sub(r'distribution_hash: \"[^\"]+\"', 'distribution_hash: \"'+mod.distribution_hash(CLI.parents[1])+'\"', POLICY.read_text());(p/'.arm/experience-policy.yaml').write_text(policy);g('add','.');g('commit','-qm','base');base=subprocess.check_output(['git','rev-parse','HEAD'],cwd=p,text=True).strip()
  return t,p,g,base
 def commit(self,p,g,base):
  g('add','-A');g('commit','-qm','change');head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=p,text=True).strip();return mod.classify(p,base,head),head
 def test_backend_only_is_not_applicable(self):
  t,p,g,b=self.repo();(p/'api/handler.py').parent.mkdir();(p/'api/handler.py').write_text('def get(): return 200\n');c,_=self.commit(p,g,b);self.assertEqual(c['status'],'NOT_APPLICABLE');t.cleanup()
 def test_visual_source_requires_evidence_and_fails_closed(self):
  t,p,g,b=self.repo();(p/'src').mkdir();(p/'src/App.tsx').write_text('export const App = () => <button>Buy</button>');c,h=self.commit(p,g,b);self.assertEqual(c['status'],'APPLICABLE');errs=mod.validate_manifest(p,h,c['files'],mod.validate_policy(p));self.assertTrue(any('missing' in e for e in errs));t.cleanup()
 def test_ambiguous_dependency_routes_to_review(self):
  t,p,g,b=self.repo();(p/'package.json').write_text('{"dependencies":{"motion-lib":"1"}}');c,_=self.commit(p,g,b);self.assertEqual(c['status'],'REVIEW_REQUIRED');t.cleanup()
 def test_unversioned_policy_rejected(self):
  t,p,g,b=self.repo();(p/'.arm/experience-policy.yaml').write_text('version: 1\n');
  with self.assertRaises(mod.InvalidInput):mod.validate_policy(p)
  t.cleanup()
 def test_tampered_skill_distribution_pin_rejected(self):
  t,p,g,b=self.repo();q=p/'.arm/experience-policy.yaml';q.write_text(q.read_text().replace(mod.distribution_hash(CLI.parents[1]),'0'*64));
  with self.assertRaises(mod.InvalidInput):mod.validate_policy(p)
  t.cleanup()
 def test_policy_validates(self):
  t,p,g,b=self.repo();self.assertEqual(mod.validate_policy(p)['version'],2);t.cleanup()
 def test_static_site_profile_allows_no_folds_and_no_motion(self):
  t,p,g,b=self.repo();self.assertEqual(mod.validate_discovery(p),[]);t.cleanup()
 def test_motion_profile_mismatch_is_rejected(self):
  t,p,g,b=self.repo();q=p/'.arm/experience.yaml';q.write_text(q.read_text().replace('motion: {enabled: false, complexity: none}','motion: {enabled: true, complexity: functional}'));self.assertTrue(any('motion conflicts' in e for e in mod.validate_discovery(p)));t.cleanup()
 def test_fold_profile_rejected_for_mobile(self):
  t,p,g,b=self.repo();q=p/'.arm/experience.yaml';q.write_text(q.read_text().replace('platform: web','platform: mobile').replace('composition: no-folds','composition: multiple-folds'));self.assertTrue(any('fold composition' in e for e in mod.validate_discovery(p)));t.cleanup()
 def test_tool_reports_generate_commit_bound_manifest(self):
  t,p,g,b=self.repo();(p/'src').mkdir();(p/'src/App.tsx').write_text('export const App = () => <button>Buy</button>');g('add','src/App.tsx');g('commit','-qm','ui');head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=p,text=True).strip();changed=['src/App.tsx'];ev=p/'.arm/evidence';ev.mkdir();stamp=datetime.datetime.now(datetime.timezone.utc).isoformat();
  for gate in mod.GATES.values(): (ev/(gate+'.json')).write_text(json.dumps({'gate':gate,'tool':'verified-test-runner','result':'PASS','commit':head,'files':changed,'timestamp':stamp}))
  result=subprocess.run(['python3',str(CLI),'evidence','--generate','--platform','web','--base',b,'--head',head,'--project',str(p)],capture_output=True,text=True);self.assertEqual(result.returncode,0,result.stderr);errs=mod.validate_manifest(p,head,changed,mod.validate_policy(p));self.assertEqual(errs,[]);report=ev/'discovery.json';report.write_text(report.read_text()+' ');errs=mod.validate_manifest(p,head,changed,mod.validate_policy(p));self.assertTrue(any('hash mismatch' in e for e in errs));t.cleanup()
 def test_init_installs_pinned_distribution(self):
  t=tempfile.TemporaryDirectory();p=Path(t.name);result=subprocess.run(['python3',str(CLI),'init','--project',str(p)],capture_output=True,text=True);self.assertEqual(result.returncode,0,result.stderr);self.assertEqual(mod.validate_policy(p)['skill']['distribution_hash'],mod.distribution_hash(p));self.assertTrue((p/'.arm/experience/EXPERIENCE.template.yaml').exists());t.cleanup()
if __name__=='__main__':unittest.main()
