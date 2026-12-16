import os
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
n,=os.listdir(I);t=open(I+'/'+n).read().split();A=[];i=1
while t[i:]:
 R,C=map(int,t[i:i+2]);i+=2;g='#'.join(['#'*C]+t[i:i+R]+['#'*C]);i+=R
 D={g.find('S'):0};q=[*D]
 for x in q:
  for j in(x-1,x+1,x-C-1,x+C+1):
   if g[j]!='#'and j not in D:D[j]=D[x]+1;q+=j,
 A+=str(D.get(g.find('E'),-1)),
open(O+'/'+n[:-2]+'out','w').write('\n'.join(A))
