import os,sys
from glob import glob
from bisect import bisect_left as B
f=glob('/input/*.in')
a=list(map(int,(open(f[0]).read() if f else sys.stdin.read()).split()))
t,i=a[0],1
r=[]
for _ in range(t):
 n=a[i];i+=1;s=[]
 for x in a[i:i+n]:
  j=B(s,x)
  if j==len(s):s.append(x)
  else:s[j]=x
 i+=n;r.append(str(len(s)))
if f:
 os.makedirs('/output',exist_ok=True);open('/output/'+f[0][7:-3]+'.out','w').write('\n'.join(r)+'\n')
else:print('\n'.join(r))
