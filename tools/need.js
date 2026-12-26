// выводит русские строки кода без перевода
const fs=require('fs');const src=fs.readFileSync('game/lang.js','utf8');const m=src.match(/window\.TR=(\[[\s\S]*?\n\]);/)[1];const T=new Set(eval(m).map(r=>r[0]));
const out=new Set;for(const f of process.argv.slice(2)){const s=fs.readFileSync('game/'+f,'utf8').replace(/^\s*\/\/.*$/gm,'').replace(/<!--[\s\S]*?-->/g,'');
 const re=f.endsWith('.html')?/data-t="([^"]+)"/g:/'((?:[^'\\\n]|\\.)*[а-яё][^'\n]*?)'|`((?:[^`])*)`/gi;let k;while(k=re.exec(s)){const v=k[1]??k[2];if(v&&/[а-яё]/i.test(v)&&!T.has(v))out.add(v)}}
console.log([...out].join('\n'));
