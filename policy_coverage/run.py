"""Run from any directory with Python 3.12 and the pinned repository."""
import sys, os, subprocess
from pathlib import Path
root=Path(sys.argv[1]).resolve()
here=Path(__file__).resolve().parent
os.environ['PYTHONPATH']=str(root/'src')
def run(cwd,*args):
    subprocess.run([sys.executable,*args],cwd=cwd,check=True)
run(root,'-m','unittest','discover','-s','tests')
run(here,'RSPACE_check.py')
run(here,'coverage.py')
