from glob import*
[f]=glob('/input/*');t=open(f).read().split()[1:];w=open('/output/'+f[7:-2]+'out','w').write
while t:
 R,C=map(int,t[:2]);g='#'.join(t[2:2+R])+'#'*-~C;t=t[2+R:];e=g.find('E');v=q={g.find('S')};d=0
 while q and e not in q:
  q={n for x in q for n in(x-1,x+1,x+~C,x-~C)if g[n]>'#'and n not in v};v|=q;d+=1
 w(f'{d*(e in q)or-1}\n')