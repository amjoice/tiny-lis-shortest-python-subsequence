import os,bisect
f=os.listdir('/input')[0]
w=open('/output/'+f[:-2]+'out','w')
*a,=map(int,open('/input/'+f).read().split())
p=1
while p<len(a):
 d=[];n=a[p];p+=1
 for x in a[p:p+n]:
  j=bisect.bisect_left(d,x);d[j:j+1]=x,
 p+=n;print(len(d),file=w)
