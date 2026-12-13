import os
i,o=os.environ.get('MAKEFUN_INPUT_DIR','/input'),os.environ.get('MAKEFUN_OUTPUT_DIR','/output');f,=os.listdir(i);t=open(i+'/'+f).read().split();p=1;a=''
while t[p:]:
 r,c=map(int,t[p:p+2]);p+=2;c+=1;g='#'*c+'#'.join(t[p:p+r])+'#'*c;p+=r;e=g.index('E');s={g.index('S')};v=s;d=0
 while e not in s and s:s={q+d for q in s for d in(1,-1,c,-c)if g[q+d]>'#'}-v;d+=1;v|=s
 a+=str(d if e in s else-1)+'\n'
open(o+'/'+f[:-2]+'out','w').write(a)