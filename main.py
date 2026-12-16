import os,math
def P(n):
 for p in(2,3,5,7,11,13,17,19,23,29,31,37):
  if n%p<1:return n==p
 d=n-1;s=0
 while d%2<1:d//=2;s+=1
 for a in(2,325,9375,28178,450775,9780504,1795265022):
  if a%n<1:continue
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def R(n):
 if n%2<1:return 2
 c=1
 while 1:
  y=2;r=1;q=1;g=1
  while g<2:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g<2:
    z=y
    for _ in range(min(128,r-k)):y=(y*y+c)%n;q=q*abs(x-y)%n
    g=math.gcd(q,n);k+=128
   r*=2
  if g==n:
   g=1
   while g<2:z=(z*z+c)%n;g=math.gcd(abs(x-z),n)
  if g<n:return g
  c+=1
def F(n,f):
 if n>1:
  if P(n):f[n]=f.get(n,0)+1
  else:d=R(n);F(d,f);F(n//d,f)
def S(n):
 f={}
 for p in range(2,1000):
  if p*p>n:break
  while n%p<1:f[p]=f.get(p,0)+1;n//=p
 F(n,f);s=1
 for p,e in f.items():s*=(p**(e+1)-1)//(p-1)
 return s
i=os.environ.get('MAKEFUN_INPUT_DIR','/input');o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(i)[0]
open(os.path.join(o,n[:-3]+'.out'),'w').write('\n'.join(str(S(int(x))) for x in open(os.path.join(i,n)).read().split()[1:])+'\n')
