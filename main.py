import json,os
m=lambda a:(lambda s:(s[len(s)//2]+s[~len(s)//2])/2)(sorted(a))
def C(t,v):
 n=len(v);s=sorted(v);h=None
 for j in range(n-1):
  if s[j]>0 and s[j+1]/s[j]>=2.5:
   u=m(s[j+1:]);q=n-j-1
   if s[j]<.3*u and q>=3:
    z=[i for i,w in enumerate(v) if w>s[j]]
    if q>=15 or any(y==x+1 for x,y in zip(z,z[1:])):
     h=s[j];break
 if h is None:h=.3*m(v)
 a=[(x,y) for x,y in zip(t,v) if y>h];n=len(a)
 if n<15 or a[-1][0]-a[0][0]<14:return'insufficient_data',None
 w=[y for x,y in a]
 d=[m([y for x,y in a[b*n//8:(b+1)*n//8]]) for b in range(8)]
 E=m(d[:2]);L=m(d[-2:]);P=max(d)
 for k in range(2,6):
  if n-k<10:continue
  p=m(w[n-k-10:n-k])
  if p<1.25*E and min(w[n-k:])>1.6*p and a[-1][0]-(a[n-k-1][0]+a[n-k][0])/2<7:return'insufficient_data',None
 def O(f,g,W):
  for i in range(g,n):
   if w[i]>f and len(w[i:i+W])>=2 and m(w[i:i+W])>f:return a[i][0]
  return a[-1][0]
 def D():
  for b in range(2,8):
   if d[b]>1.1*E:return b
  return 2
 g=max(0,(D()-1)*n//8)
 if L/E>=1.4 and d[-1]>d[-3] and m(d[6:])/m(d[4:6])>=1.2 and m(d[4:6])/m(d[2:4])>=1.15:return'sustained_rise',O(1.35*E,g,6)
 i=d.index(P)
 if P/E>=1.7 and i<=6 and L<=.8*P:return'spike_recovery',O(E+.5*(P-E),g,3)
 j=max(range(7),key=lambda b:d[b+1]-d[b]);p=m(d[:j+1]);q=m(d[j+1:])
 if q/p>=1.18 and d[j+1]-d[j]>=.1*E:return'step_stable',O(E+.5*(q-E),g,3)
 return'no_change',None
if __name__=='__main__':
 I=os.environ.get('MAKEFUN_INPUT_DIR','/input');U=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
 os.makedirs(U,exist_ok=True)
 for f in sorted(os.listdir(I)):
  if f.endswith('.in'):
   e=json.load(open(os.path.join(I,f)));l,o=C(e['timestamps'],e['values'])
   open(os.path.join(U,f[:-3]+'.out'),'w').write(json.dumps({'label':l,'onset_time':o},separators=(',',':'))+'\n')
