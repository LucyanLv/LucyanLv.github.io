from pathlib import Path
from html import escape
root=Path(__file__).resolve().parent
projects=[
('tu-reel-ganador','The Evil Within','Sound redesign','Sound designer','A sound redesign for a sequence from The Evil Within.','I rebuilt the audio against existing footage. Listen for the timing of impacts, movement and changes in perspective.',''),
('Vid-2','SENA BPO','Educational game','Producer & audio implementer','An 8-bit game about marketing and business process outsourcing for SENA learners.','I led the multidisciplinary team, composed the music in REAPER and implemented the game audio in FMOD.','FMOD · REAPER'),
('Vid-3','Horrortales','Horror game','Lead programmer & sound designer','A first-person horror game built around exploration and limited visibility.','I wrote the story, designed the core loop and optimized the initial scripts. I created custom Foley and effects in REAPER and integrated them with FMOD.','REAPER · FMOD'),
('Vid-4','Jumping Between Dreams','Collaborative game','Composer & audio implementer','A platformer set in a dreamlike forest.','I composed the score and integrated the audio in the game engine. Other contributors recorded the Foley.',''),
('Vid-5','Experimento 511','Game jam','Sound designer & audio implementer','A three-day game jam project expanded after the event.','I designed the core effects and implemented the base audio and music directly in Unity.','Unity')]
def cover(key,title):
 return f'<button class="cover" data-video="{key}" aria-label="Play {title}"><img src="posters/{key}.webp" alt="" {"fetchpriority=high" if key==projects[0][0] else "loading=lazy"}><span>▶</span></button>'
def card(project):
 key,title,kind,role,intro,body,tools=project
 link='<a href="https://luzafa.itch.io/numero511">Play on itch.io ↗</a>' if key=='Vid-5' else ''
 return f'''<article id="{key}">
 {cover(key,title)}
 <small>{kind}</small><h3>{title}</h3><b>{role}</b>
 <p>{intro}</p><details><summary>Technical breakdown</summary><p>{body}</p><strong>{tools}</strong> {link}</details></article>'''
nav={'home':'Home','games':'Game Audio','technical':'Technical Audio','production':'Audio Production','about':'About Me','contact':'Contact'}
mail='mailto:DavidArturoAlvarezSuarez@gmail.com'
social=f'<a href="https://github.com/LucyanLv">GitHub ↗</a><a href="{mail}">Email ↗</a>'
def page(title,body):
 return f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | David Arturo Álvarez</title>
<meta name="description" content="Game audio portfolio of David Arturo Álvarez, technical sound designer and audio implementer based in Bogotá. Explore Unity, FMOD and sound design work.">
<meta property="og:image" content="https://lucyanlv.github.io/posters/tu-reel-ganador.webp">
<link rel="stylesheet" href="portfolio.css"><script defer src="portfolio.js"></script></head>
<body id="home"><a class="skip" href="#main">Skip to content</a>
<header><div><a class="brand" href="index.html" aria-label="David Arturo Álvarez home">David Arturo Álvarez</a>
<button id="menu" aria-controls="nav" aria-expanded="false">Menu ☰</button>
<nav id="nav">{''.join(f'<a href="index.html#{k}">{v}</a>' for k,v in nav.items())}</nav></div></header>
<main id="main">{body}</main>
<footer>© David Arturo Álvarez <a href="#home">Back to top ↑</a></footer>
<dialog aria-labelledby="caption"><div><h2 id="caption"></h2><button id="close">Close ×</button></div><video controls playsinline></video></dialog>
</body></html>'''
hero=projects[0]
body=f'''

<div class="intro">
<small>Unity / FMOD / C# / REAPER</small>
<h1>Technical Sound Designer<br><em>&amp; Audio Implementer</em></h1>
<div class="line"><p>Interactive audio, sound design and audio implementation for video games.</p>
<div class="links"><a href="#games">Projects ↓</a>{social}</div></div></div>
<div class="grid featured">
<article id="{hero[0]}">
<button class="cover primary" data-video="{hero[0]}" aria-label="Play The Evil Within">
<img src="posters/{hero[0]}.webp" alt="" fetchpriority="high">
<small>Sound redesign</small><span>▶</span>
<b>The Evil Within</b><u>Play demo reel</u></button>
<details><summary>Technical breakdown</summary><strong>{hero[3]}</strong><p>{hero[5]}</p></details></article>
<article id="technical">
<a class="cover stepsLink" href="surface-aware-footsteps.html">
<img src="posters/steps-walk.webp" alt="">
<small>Technical Audio</small><b>Surface-Aware<br>Footsteps System</b><u>View case study ↗</u></a>
<details><summary>Technical breakdown</summary><p>Animation events trigger terrain sampling in Unity. The dominant layer selects the footstep sound in FMOD.</p><a href="surface-aware-footsteps.html#debug">Explore the code →</a></details></article></div>
<section id="games"><small>Selected work</small><h2>Game Audio</h2>
<div class="grid">{''.join(map(card,projects[1:]))}</div></section>
<section id="production"><small>Studio work</small><h2>Audio Production</h2>
<div class="grid"><div><h3>Airwiggles Challenge 2026</h3><a href="videos.html">Explore all 30 sound design clips →</a></div>
<div><h3>Audio Restoration – Thomas Edison Recording</h3><small>Planned case study</small></div></div></section>
<section id="about"><small>Bogotá, Colombia</small><h2>About Me</h2>
<p>I’m David Arturo Álvarez Suárez. I design sounds, compose music and write code for games. My work spans Foley design, editing in REAPER and interactive audio implementation in Unity with FMOD and C#.</p>
<p>I’m studying Music with a focus on Music Production at UNAD.</p><strong>Unity　 FMOD　 C#　 REAPER</strong></section>
<section id="contact"><small>Contact</small><h2>Get in touch</h2><a href="{mail}">{mail[7:]}</a><div class="links">{social}<a href="https://wa.me/573192772303">WhatsApp ↗</a><a href="https://www.tiktok.com/@lucyan_sounddesig">TikTok ↗</a></div></section>'''
(root/'index.html').write_text(page('Technical Sound Designer & Audio Implementer',body),encoding='utf8', newline='\n')
clips=''.join(f'<article>{cover("Day-"+str(i),"Day "+str(i))}<h3>Day {i}</h3></article>' for i in range(1,31))
(root/'videos.html').write_text(page('Airwiggles Challenge 2026',f'<section><h1>Airwiggles Challenge 2026</h1><div class="grid">{clips}</div></section>'),encoding='utf8', newline='\n')
for name,target in [('about','about'),('ready','games'),('scores','production')]:
 (root/(name+'.html')).write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>David Arturo Álvarez</title><meta http-equiv="refresh" content="0;url=index.html#{target}"><a href="index.html#{target}">{nav[target]}</a></html>',encoding='utf8', newline='\n')


# Footsteps case study
study=(root/'footsteps.template.txt').read_text(encoding='utf8')
for key,title in [('walk','Gameplay showcase'),('studio','FMOD Studio playback'),('animation','Animation events'),('terrain','Terrain layers')]:
 clip=cover('steps-'+key,title)
 if key=='walk': clip=clip.replace('loading=lazy','fetchpriority=high')
 study=study.replace('{'+key+'}',clip)
document=page('Surface-Aware Footsteps System',study)
document=document.replace('</head>','<link rel="stylesheet" href="footsteps.css"></head>')
document=document.replace('posters/tu-reel-ganador.webp','posters/steps-walk.webp')
document=document.replace('Game audio portfolio of David Arturo Álvarez, technical sound designer and audio implementer based in Bogotá. Explore Unity, FMOD and sound design work.', 'Explore how David Arturo Álvarez connected Unity animation events, terrain alphamaps and FMOD labeled parameters in a surface-aware footstep system.')
(root/'surface-aware-footsteps.html').write_text(document,encoding='utf8', newline='\n')
