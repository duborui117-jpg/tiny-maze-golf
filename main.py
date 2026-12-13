from glob import*
f,=glob('/input/*');a=open(f);next(a);o=open(f.replace('in','out'),'w')
for l in a:
 R,C=map(int,l.split());w=C+1;g=''.join(next(a)for _ in[0]*R)+'#'*w;q=v={g.find('S')};e=g.find('E');t=0
 while q and e not in q:q={p+d for p in q for d in(1,-1,w,-w)if g[p+d]>'#'and p+d not in v};v|=q;t+=1
 print(t*(e in q)or-1,file=o)
