import re,glob
def m2(b,ends):return b
RU={}
def rm(o,n):  # муж. твёрдое
    for a,b in(('',''),('а','а'),('у','у'),('ом','ом'),('е','е')):RU[o+a]=n+b
def rf(o,n,so=None,sn=None):
    pass
for o,n in(('Мирк','Рдян'),('Эдрик','Вайд'),('Роман','Умбер'),('Хоб','Кобальт'),('Ян','Шафран'),('Тим','Азур'),('Лют','Бакан'),('Томаш','Аспид'),('Бруно','Сандал'),('Велимир','Кермес'),('Касьян','Индиг'),('Петер','Крапп')):rm(o,n)
def f(st,ends_o,nst,ends_n):
    for a,b in zip(ends_o,ends_n):RU[st+a]=nst+b
A=('а','ы','е','у','ой','ою');Y=('я','и','е','ю','ей')
f('Ильв',A,'Марен',A);f('Март',A,'Охр',A);f('Ив',A,'Сиен',A);f('Норм',A,'Сепи',('я','и','и','ю','ей','ей'));f('Сон',Y,'Мальв',('а','ы','е','у','ой'))
PL={}
def pm(o,n,l=None):
    for a in('','a','owi','em','ie','u'):PL[o+a]=n+(a if a not in('ie','u') else '§')
def loc(n):return {'Rumian':'Rumianie','Urzet':'Urzecie','Umber':'Umbrze','Kobalt':'Kobalcie','Szafran':'Szafranie','Lazur':'Lazurze','Bakan':'Bakanie'}[n]
for o,n in(('Mirk','Rumian'),('Edryk','Urzet'),('Roman','Umber'),('Hob','Kobalt'),('Jan','Szafran'),('Tim','Lazur'),('Lut','Bakan')):
    s='Umbr' if n=='Umber' else n
    for a in('','a','owi','em','iem'):PL[o+a]=n if a=='' else s+a.replace('iem','em')
    for a in('ie','u','cie','ku'):PL[o+a]=loc(n)
PL.update({'Bruno':'Sandał','Tomasz':'Aspid','Welimir':'Kermes','Kasjan':'Indyg','Peter':'Krap'})
def pf(st,oe,nst,ne):
    for a,b in zip(oe,ne):PL[st+a]=nst+b
E5=('a','y','ie','ę','ą','o')
pf('Ilw',E5,'Marzann',E5);pf('Iw',E5,'Sjen',E5);pf('Norm',E5,'Sepi',('a','i','i','ę','ą','o'));pf('Mart',('a','y','cie','ę','ą','o'),'Ochr',('a','y','ze','ę','ą','o'));pf('Soni',('a','','','ę','ą','u'),'Malw',('a','y','ie','ę','ą','o'))
EN={'Mirk':'Rudd','Edric':'Woad','Ilva':'Marena','Marta':'Ochre','Roman':'Umber','Hob':'Cobalt','Jan':'Saffron','Tim':'Azure','Iva':'Sienna','Lute':'Lac','Sonya':'Mallow','Norma':'Sepia','Bruno':'Sanders','Tomasz':'Slate','Velimir':'Kermes','Kasyan':'Indigo','Peter':'Garance','Marty':'Ochre'}
RL='А-Яа-яЁё';
def sub(s,D,L):
    r=re.compile('(?<!['+L+'])('+'|'.join(sorted(map(re.escape,D),key=len,reverse=True))+')(?!['+L+'])');return r.sub(lambda m:D[m[1]],s)
ru=lambda s:sub(s,RU,RL).replace('«И.»','«М.»').replace('«И» и «С»','«М» и «С»')
pl=lambda s:sub(s,PL,'A-Za-ząćęłńóśźżĄĆĘŁŃÓŚŹŻ').replace('„I.”','„M.”').replace('„I” i „P”','„M” i „P”')
en=lambda s:sub(s,EN,'A-Za-z').replace('“I.”','“M.”').replace('"I" and "H"','"M" and "H"')
if __name__=='__main__':
    for f in glob.glob('game/*.js')+glob.glob('game/*.html')+['game/README.txt','ru.json','ru2.json']:
        if re.search(r'/art\d|lang\.js',f):continue
        s=open(f).read();t=ru(s)
        if s!=t:open(f,'w').write(t)
    for f in ('tr.txt','tr2a.txt','tr2b.txt'):
        L=[l.rstrip('\n').split('|') for l in open(f)];open(f,'w').write('\n'.join('|'.join([a,pl(b),en(c)]) for a,b,c in L)+'\n')
    for f in ['ui.txt']+[f'tr{i}.txt' for i in range(3,10)]:
        o=[]
        for l in open(f):
            q=l.rstrip('\n').split('|');o.append('|'.join([ru(q[0]),pl(q[1]),en(q[2])]) if len(q)==3 else l.rstrip('\n'))
        open(f,'w').write('\n'.join(o)+'\n')
