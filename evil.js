(() => {
 const el = id => document.getElementById(id);
 const film = el('scene'), play = el('transport'), seek = el('seek'), status = el('mixStatus');
 const channels = [...document.querySelectorAll('.channel')];
 const files = ['master', ...channels.map(c => c.dataset.name)];
 const solo = new Set(), muted = new Set();
 let context, buffers, gains, output, sources = [], reference = true, loading = false, url;
 let anchor = 0;
 function update() {
   const active = channels.map((c,i) => {
     const heard = !muted.has(i) && (!solo.size || solo.has(i));
     c.classList.toggle('off', !heard);
     c.querySelector('.solo').setAttribute('aria-pressed',solo.has(i));
     c.querySelector('.mute').setAttribute('aria-pressed',muted.has(i));
     return heard;
   });
   el('full').setAttribute('aria-pressed',reference);
   el('layers').setAttribute('aria-pressed',!reference);
   if (!loading) status.textContent = reference ? 'Original stereo mix' : active.filter(Boolean).length + ' of 4 layers active';
   if (gains) gains.forEach((gain,i) => {
     const level = i === 0 ? (reference ? .87 : 0) : (!reference && active[i-1] ? 1.12 : 0);
     gain.gain.setTargetAtTime(level,context.currentTime,.007);
   });
 }
 channels.forEach((c,i) => {
   for (const [name,set,other] of [['solo',solo,muted],['mute',muted,solo]]) {
     c.querySelector('.'+name).onclick = () => {
       reference = false;
       if (set.has(i)) set.delete(i);
       else { set.add(i); other.delete(i); }
       update();
     };
   }
 });
 function reset(master) {
   reference = master;
   muted.clear(); solo.clear(); update();
 }
 el('full').onclick = () => reset(true);
 el('layers').onclick = () => reset(false);
 function stopAudio() {
   sources.forEach(s => {s.stop();s.disconnect()});
   sources = [];
 }
 function sync() {
   stopAudio();
   if (!buffers || film.paused || film.seeking || film.ended) return;
   const time = context.currentTime, offset = film.currentTime;
   anchor = time - offset;
   sources = buffers.map((buffer,i) => {
     const s = context.createBufferSource();
     s.buffer = buffer;
     s.connect(gains[i]);
     s.start(time,offset);
     return s;
   });
 }
 async function load() {
   const fetchFile = async path => {
     const response = await fetch(path);
     if (!response.ok) throw Error(path);
     return response;
   };
   const [picture,tracks] = await Promise.all([
     fetchFile('videos/evil-scene.mp4').then(r => r.blob()),
     Promise.all(files.map(async name => context.decodeAudioData(await (await fetchFile('evil-audio/'+name+'.mp3')).arrayBuffer())))
   ]);
   url = URL.createObjectURL(picture);
   film.src = url;
   output = context.createGain();
   output.connect(context.destination);
   output.gain.value = Number(el('volume').value);
   gains = tracks.map(() => {
     const g = context.createGain();
     g.gain.value = 0;
     g.connect(output); return g;
   });
   buffers = tracks;
   film.currentTime = Number(seek.value);
   update();
 }
 async function toggle() {
   if (loading) return;
   if (!film.paused) {film.pause();return}
   loading = true;
   status.textContent = 'Loading scene and audio…';
   try {
     context ||= new AudioContext();
     await context.resume();
     if (!buffers) await load();
     if (film.ended || film.currentTime >= 32.99) film.currentTime = 0;
     if (!document.querySelector('dialog').open && !document.hidden) await film.play();
     loading = false; update();
   } catch (e) {
     loading = false;
     status.textContent = 'Playback failed. Press play to retry.';
     console.error(e);
   }
 }
 play.onclick = el('screen').onclick = toggle;
 el('volume').oninput = e => {if(output) output.gain.setTargetAtTime(+e.target.value,context.currentTime,.01)};
 function display(t) {
   el('clock').textContent = '0:'+String(Math.floor(t)).padStart(2,'0')+' / 0:33';
   el('desk').style.setProperty('--pos',t/33*100+'%');
 }
 seek.oninput = () => {
   display(+seek.value);
   if (buffers) film.currentTime = +seek.value;
 };
 film.onplaying = sync;
 film.onwaiting = film.onseeking = stopAudio;
 film.onseeked = sync;
 film.onplay = film.onpause = () => {
   if (film.paused) stopAudio();
   play.textContent = film.paused ? '▶ Play' : 'Ⅱ Pause';
   el('screen').setAttribute('aria-label',film.paused ? 'Play scene' : 'Pause scene');
   el('screen').classList.toggle('playing',!film.paused);
 };
 film.ontimeupdate = () => {
   if (!film.seeking) {
     seek.value = film.currentTime; display(film.currentTime);
     if (sources.length && Math.abs(context.currentTime-anchor-film.currentTime)>.09) sync();
   }
 };
 film.onended = stopAudio;
 document.querySelectorAll('[data-video]').forEach(btn => btn.addEventListener('click',()=>film.pause()));
 document.addEventListener('visibilitychange',()=>{if(document.hidden) film.pause()});
 window.addEventListener('pagehide',()=>film.pause());
 update();
})();
