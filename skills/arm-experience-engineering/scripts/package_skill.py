#!/usr/bin/env python3
"""Build a reproducible source distribution ZIP for the ARM Experience Skill."""
from pathlib import Path
import argparse, zipfile

ROOT=Path(__file__).resolve().parents[1]
EXCLUDED={'.git','__pycache__','dist'}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--output',default=None);a=ap.parse_args()
 out=Path(a.output).resolve() if a.output else ROOT/'dist/arm-experience-engineering-2.0.0.zip'
 out.parent.mkdir(parents=True,exist_ok=True)
 prefix='arm-experience-engineering/'
 with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
  for p in sorted(x for x in ROOT.rglob('*') if x.is_file() and not any(part in EXCLUDED for part in x.relative_to(ROOT).parts)):
   info=zipfile.ZipInfo(prefix+p.relative_to(ROOT).as_posix(),date_time=(2026,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16
   z.writestr(info,p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
 print(out)
if __name__=='__main__': main()
