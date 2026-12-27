import json
R=json.load(open('ru.json'));o=[];seen=set()
L=[l.rstrip('\n').split('|') for l in open('tr.txt')]
assert [int(l[0]) for l in L]==list(range(len(R))),'порядок'
for l in L:
    assert len(l)==3,l;o.append((R[int(l[0])],l[1],l[2]))
for l in open('ui.txt'):
    l=l.rstrip('\n').split('|');assert len(l)==3,l
    if l[0] not in [x[0] for x in o]:o.append(tuple(l))
R2=json.load(open('ru2.json'));L2=[l.rstrip('\n').split('|') for f in('tr2a.txt','tr2b.txt') for l in open(f)]
assert [int(l[0]) for l in L2]==list(range(len(R2))),'порядок 2'
for l in L2:
    assert len(l)==3,l;o.append((R2[int(l[0])],l[1],l[2]))
H={x[0] for x in o}
for l in [*open('tr3.txt'),*open('tr4.txt'),*open('tr5.txt'),*open('tr6.txt'),*open('tr7.txt'),*open('tr8.txt'),*open('tr9.txt')]:
    l=l.rstrip('\n').split('|')
    if l==['']:continue
    assert len(l)==3,l
    if l[0] not in H:o.append(tuple(l));H.add(l[0])
b='''// ===== ПЕРЕВОДЫ =====
// Каждая строка: [русский, польский, английский].
// Русский текст должен совпадать с текстом в story.js и glava1.js буква в букву.
// Если поменял реплику там, поменяй её и здесь, иначе в PL и EN она останется русской.
window.LANGS=['ru','pl','en'];
window.TR=[
'''+',\n'.join(json.dumps(x,ensure_ascii=False) for x in o)+'''
];
{
 const M=[null,new Map(TR.map(r=>[r[0],r[1]])),new Map(TR.map(r=>[r[0],r[2]]))];
 let l=null;try{l=localStorage.getItem('krasny-lang')}catch{}
 if(!LANGS.includes(l)){const n=(navigator.language||'').slice(0,2);l=n=='pl'?'pl':['ru','uk','be','kk'].includes(n)?'ru':'en'}
 window.LANG=l;document.documentElement.lang=l;
 window.tr=s=>{const m=M[LANGS.indexOf(LANG)];return m&&m.get(s)||s};
 window.setLang=l=>{window.LANG=l;document.documentElement.lang=l;try{localStorage.setItem('krasny-lang',l)}catch{}document.querySelectorAll('[data-t]').forEach(e=>e.textContent=tr(e.dataset.t));dispatchEvent(new Event('lang'))};
 addEventListener('DOMContentLoaded',()=>setLang(LANG));
}
'''
open('game/lang.js','w').write(b);print(len(o))
