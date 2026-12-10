import os,bisect
f=os.listdir('/input')[0]
w=open('/output/'+f[:-2]+'out','w')
*a,=map(int,open('/input/'+f).read().split())
i=1
for _ in[0]*a[0]:
 d=[];n=a[i];i+=1
 for x in a[i:i+n]:
  j=bisect.bisect_left(d,x);d[j:j+1]=x,
 i+=n;print(len(d),file=w)
