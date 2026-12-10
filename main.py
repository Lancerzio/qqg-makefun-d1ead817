import os
from bisect import*
f,=os.listdir('/input')
a=list(map(int,open('/input/'+f).read().split()))[1:]
while a:
 n=a.pop(0);t=[]
 for x in a[:n]:
  t[bisect_left(t,x):bisect_left(t,x)+1]=x,
 a=a[n:]
 print(len(t),file=open('/output/'+f[:-2]+'out','a'))
