"""Runs a notebook of this project as a program.   python3 run_notebook.py <notebook> <working folder>"""
import json,os,sys
n=json.load(open(sys.argv[1],encoding='utf8')); s="import matplotlib; matplotlib.use('Agg')\n"
for c in n['cells']:
    if c['cell_type']=='code': s+='\n'+'\n'.join('pass' if l.lstrip().startswith(('%','!')) else l for l in ''.join(c['source']).split('\n'))+'\n'
os.makedirs(sys.argv[2],exist_ok=True); os.chdir(sys.argv[2]); exec(compile(s,sys.argv[1],'exec'),{'__name__':'__main__'})
