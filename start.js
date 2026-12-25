// запуск главы
$('c1').textContent=tr('Загрузка');
art().then(()=>{size();window.READY?.();if(location.hash=='#c'&&load())begin(load());else start();dispatchEvent(new Event('lang'));requestAnimationFrame(loop)});
