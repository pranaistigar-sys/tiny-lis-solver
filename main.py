from os import*
from bisect import*
from io import open
umask(0)
chdir(getenv('MAKEFUN_INPUT_DIR','/input'))
p=listdir()[0]
a=map(int,open(p).read().split())
o=open(getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+p[:-2]+'out','w')
for _ in[0]*next(a):
 t=[]
 for x in map(next,[a]*next(a)):i=bisect_left(t,x);t[i:i+1]=x,
 print(len(t),file=o)
