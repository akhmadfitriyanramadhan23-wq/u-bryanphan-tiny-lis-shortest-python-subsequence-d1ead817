import os
from bisect import*
d=list(map(int,open('/input/'+(i:=os.listdir('/input')[0])).read().split()))
o=[];p=1
for _ in range(d[0]):
 n=d[p];p+=1;a=[]
 for v in d[p:p+n]:
  j=bisect_left(a,v)
  if j==len(a):a.append(v)
  else:a[j]=v
 p+=n;o.append(str(len(a)))
os.makedirs('/output',exist_ok=True)
open('/output/'+i[:-2]+'out','w').write('\n'.join(o))
