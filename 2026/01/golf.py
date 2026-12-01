i=open("a").read().strip().split("\n")
_,(a,b,c,*_,d,e,f)=zip(*sorted([(i.count(v),int(v))for v in set(i)]))
print(d*e*f,a*b*c)
