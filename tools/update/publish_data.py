"""Copies new data to the website only when it is complete.   python3 publish_data.py <new folder> <folder of the website>
If a file is missing, or the new data is much smaller than the data online, nothing changes and the run fails."""
import filecmp,json,os,shutil,sys
new,old=sys.argv[1:3]; size=lambda d:sum(os.path.getsize(f'{d}/{f}') for f in os.listdir(d))
lost=[f for f in os.listdir(old) if not os.path.exists(f'{new}/{f}')]
if lost or size(new)<.97*size(old): sys.exit(f'Not published: missing {lost}, size {size(new)} and before {size(old)}')
def regions(d): return {x[0]:x[1] for x in json.load(open(d+'/about.json',encoding='utf8')) if isinstance(x,list) and len(x)>2 and isinstance(x[1],int)} if os.path.exists(d+'/about.json') and isinstance(json.load(open(d+'/about.json',encoding='utf8')),list) else {}
a,b=regions(new),regions(old); bad=[k for k in b if a.get(k,0)<.97*b[k]]
if bad: sys.exit(f'Not published: fewer records in {bad}: {a} and before {b}')
changed=[f for f in os.listdir(new) if not os.path.exists(f'{old}/{f}') or not filecmp.cmp(f'{new}/{f}',f'{old}/{f}',False)]
if set(changed)<={'about.json'} and 'registrations' in old: print('no new data'); sys.exit()
for f in changed: shutil.copy(f'{new}/{f}',f'{old}/{f}')
print('changed files:',len(changed),a)
