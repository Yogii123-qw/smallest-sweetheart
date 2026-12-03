import glob,json,re
a=re.compile('\w+').findall
b=lambda w:[x for x in w if x[0].isupper()and x!='I']
c=lambda w:{x.lower()for x in w if x[2:]}
for p in glob.glob('/input/*'):
 n,d,h,t=json.load(open(p)).values()
 r=[x for l in h if l>'t'and c(w:=a(l[5:]))&c(a(t)) for x in b(w)]
 json.dump(dict(remember=b(a(t)),reply=' '.join(['a',n,'nap rant yay alone game hug hype safe'.split()[sum(d.encode())%8+5*(len(d)<4)]]+r)),open('/output/'+p[7:-2]+'out','w'))