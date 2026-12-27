// запуск главы
$('c1').textContent=tr('Загрузка');$('c1').style.fontSize='min(9vw,40px)';
art().then(()=>{$('c1').style.fontSize='';size();window.READY?.();if(location.hash=='#c'&&load())begin(load());else start();dispatchEvent(new Event('lang'));requestAnimationFrame(loop)});
