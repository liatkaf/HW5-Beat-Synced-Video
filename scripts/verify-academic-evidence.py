from pathlib import Path
import importlib.util,shutil,re,subprocess,sys,json,hashlib
R=Path('.');W=R/'work/academic-excellence';P=W/'checker';P.mkdir(exist_ok=True);V=R/'artifacts/academic-excellence-validation';V.mkdir(exist_ok=True)
spec=importlib.util.spec_from_file_location('handoff',R/'scripts/verify-final-handoff.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.OUT=V;m.WORK=W;m.main()
for n in ('check_project.py','check_env.py','beats.json','sources.csv','README.md'):shutil.copy2(R/n,P/n)
for n,d in [('final-v4-cinematic-louder.mp4','final.mp4'),('timeline-cinematic.json','timeline.json'),('lyrics-v2.srt','lyrics.srt')]:shutil.copy2(R/n,P/d)
for path in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',(R/'README.md').read_text(encoding='utf-8')):
    src=R/path;dest=P/path;dest.parent.mkdir(exist_ok=True,parents=True);shutil.copy2(src,dest)
res={}
for name,args in [('checker',[sys.executable,str(P/'check_project.py')]),('environment',[sys.executable,str(R/'check_env.py')]),('tests',[sys.executable,'-B','-m','unittest','discover','-s','tests','-v'])]:
    p=subprocess.run(args,capture_output=True,text=True,encoding='utf-8',errors='replace')
    (V/(name+'.txt')).write_text(p.stdout+p.stderr,encoding='utf-8');res[name]=p.returncode;print(name,p.returncode)
assert all(v==0 for v in res.values()),res
v=json.loads((V/'verification.json').read_text());v['checker_exit']=res['checker'];v['tests_exit']=res['tests'];v['environment_exit']=res['environment'];v['private_handoff_sha256']=hashlib.sha256((R/'work/final-handoff/lecturer-package/final-v4-cinematic-louder.mp4').read_bytes()).hexdigest();assert v['private_handoff_sha256']==v['sha256'];(V/'verification.json').write_text(json.dumps(v,indent=2))
