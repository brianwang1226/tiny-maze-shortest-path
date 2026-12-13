from os import getenv,listdir
e=getenv
I=e('MAKEFUN_INPUT_DIR','/input');O=e('MAKEFUN_OUTPUT_DIR','/output')
n=listdir(I)[0]
L=iter(open(I+'/'+n).read().splitlines())
o=[]
for _ in range(int(next(L))):
 R,C=map(int,next(L).split());W=C+2
 g='#'*W+''.join('#'+next(L)+'#'for _ in range(R))+'#'*W
 S=g.find('S');E=g.find('E');d={S:0};q=[S]
 for x in q:
  for y in(x-1,x+1,x-W,x+W):
   if g[y]!='#'and y not in d:d[y]=d[x]+1;q+=[y]
 o+=[d.get(E,-1)]
print(*o,sep='\n',file=open(O+'/'+n[:-3]+'.out','w'))
