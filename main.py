import os
from bisect import*
i=os.listdir('/input')[0]
d=list(map(int,open('/input/'+i).read().split()))
p=1;o=[]
for _ in range(d[0]):
 n=d[p];p+=1;l=[]
 for x in d[p:p+n]:
  j=bisect_left(l,x)
  if j<len(l):l[j]=x
  else:l.append(x)
 p+=n;o.append(str(len(l)))
os.makedirs('/output',exist_ok=True)
open('/output/'+i[:-3]+'.out','w').write('\n'.join(o))
