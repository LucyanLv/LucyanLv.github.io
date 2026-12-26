from pathlib import Path
from html import escape
root=Path(__file__).resolve().parent
projects=[
('tu-reel-ganador','The Evil Within','Sound redesign','Sound designer','A sound redesign for a sequence from The Evil Within.','I rebuilt the audio against existing footage. Listen for the timing of impacts, movement and changes in perspective.',''),
]
def cover(key,title):
 return f'<button class="cover" data-video="{key}" aria-label="Play {title}"><img src="posters/{key}.webp" alt="" {"fetchpriority=high" if key==projects[0][0] else "loading=lazy"}><span>▶</span></button>'
tools = 'Unity · C# · FMOD · REAPER'
games = [
 dict(key='Vid-3',slug='horrortales',name='Horrortales',year=2023,kind='Graduation project',
      roles='Game Designer · Sound Designer · Programmer · 3D Modeler · Unity Implementer',
      intro='A first-person horror game built around exploration and limited visibility.',
      focus='Sound and space',audio='I created custom Foley and sound effects in REAPER and implemented them in FMOD. Listen to the sounds of movement as the player explores the dark corridors.',
      other='Building the game',work='I wrote the story, designed the core gameplay loop and optimized the early scripts. I also modeled 3D assets and integrated them into the Unity project.'),
 dict(key='Vid-2',slug='sena-bpo',name='SENA BPO',year=2024,kind='Graduation project',
      roles='Project Manager · Producer · Technical Sound Designer',
      intro='An 8-bit educational game about marketing and business process outsourcing for SENA learners.',
      focus='Music and effects',audio='I composed the soundtrack in REAPER, designed the sound effects and implemented both music and effects in Unity using FMOD.',
      other='Managing production',work='I organized the team, assigned tasks and tracked deadlines. With no production budget, I coordinated the team’s time and resolved issues that put delivery or quality at risk.'),
 dict(key='Vid-4',slug='jumping-between-dreams',name='Jumping Between Dreams',year=2023,kind='Graduation project',
      roles='Sound Implementer · Composer',
      intro='A collaborative platformer set in a dreamlike forest.',
      focus='Scoring the forest',audio='I composed the music for the game in REAPER. The gameplay clip pairs the score with the character’s movement through the forest.',
      other='Audio integration',work='I handled audio implementation in Unity with FMOD, bringing the score and game sounds together. Other contributors recorded the Foley.'),
 dict(key='Vid-5',slug='experimento-511',name='Experimento 511',year=2023,kind='Woman Game Jam',
      roles='Sound Designer',
      intro='A collaborative game developed over three days and expanded after the jam.',
      focus='Designing under a deadline',audio='I designed the core sound effects during the three-day jam. My priority was to get the essential sounds working in the playable build.',
      other='Unity implementation',work='I implemented the base audio and music directly in Unity. The team continued refining the game after the jam.',
      play='https://luzafa.itch.io/numero511')
]

def artwork(g,detail=False):
    loading='fetchpriority="high"' if detail else 'loading="lazy"'
    return f"""<div class="art {g['slug']}"><img src="posters/{g['slug']}.png" {loading} alt="">
    <small>{g['year']} / {g['kind']}</small></div>"""

def card(g):
    return f"""<article id="{g['key']}" class="gameCard">
    <a href="{g['slug']}.html">{artwork(g)}<h3>{g['name']} <span aria-hidden="true">↗</span></h3>
    <b>{g['roles']}</b><p>{g['intro']}</p><small>{tools}</small></a></article>"""

def game_page(g,nxt):
    link=f"""<a href="{g['play']}">Play on itch.io ↗</a>""" if g.get('play') else ''
    body=f"""<div class="gamePage">
    <div class="gameLead"><div><a href="index.html#{g['key']}">← Game Audio</a>
    <h1>{g['name']}</h1><b>{g['roles']}</b><p>{g['intro']}</p><small>{tools}</small></div>
    <button class="showGame" data-video="{g['key']}" aria-label="Play {g['name']}">
    {artwork(g,True)}<span>▶　Watch gameplay</span></button></div>
    <section class="grid"><div><small>My contribution</small><h2>{g['focus']}</h2><p>{g['audio']}</p></div>
    <div><small>Development</small><h2>{g['other']}</h2><p>{g['work']}</p>{link}</div></section>
    <div class="nextGame"><a href="index.html#games">All games</a><a href="{nxt['slug']}.html">Next · {nxt['name']} →</a></div></div>"""
    document=page(g['name']+' — Game Audio',body)
    document=document.replace('posters/tu-reel-ganador.webp','posters/'+g['slug']+'.png')
    document=document.replace('Game audio portfolio of David Arturo Álvarez, technical sound designer and audio implementer based in Bogotá. Explore Unity, FMOD and sound design work.',escape(g['intro']+' '+g['roles']+' — David Arturo Álvarez.'))
    (root/(g['slug']+'.html')).write_text(document,encoding='utf8',newline='\n')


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
for i,game in enumerate(games):
    game_page(game,games[(i+1)%len(games)])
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
<a class="caseLink" href="the-evil-within.html">Explore the interactive mix →</a></article>
<article id="technical">
<a class="cover stepsLink" href="surface-aware-footsteps.html">
<img src="posters/steps-walk.webp" alt="">
<small>Technical Audio</small><b>Surface-Aware<br>Footsteps System</b><u>View case study ↗</u></a>
<details><summary>Technical breakdown</summary><p>Animation events trigger terrain sampling in Unity. The dominant layer selects the footstep sound in FMOD.</p><a href="surface-aware-footsteps.html#debug">Explore the code →</a></details></article></div>
<section id="games"><small>Selected work</small><h2>Game Audio</h2>
<div class="grid">{''.join(map(card,games))}</div></section>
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

# Sound redesign case study
layers=[('foley','Character Foley'),('enemy','Enemy'),('environment','Environment & blades'),('gore','Gore')]
def channel(key,title):
 title=escape(title)
 return f'''<div class="channel" data-name="{key}">
 <div><b>{title}</b><div class="trace"><img src="evil-audio/{key}.png" alt=""></div></div>
 <button class="mute" aria-label="Mute {title}" aria-pressed="false">Mute</button>
 <button class="solo" aria-label="Solo {title}" aria-pressed="false">Solo</button></div>'''
study=(root/'evil.template.txt').read_text(encoding='utf8').replace('{channels}', ''.join(channel(*item) for item in layers))
for key,title in [('session','REAPER session'),('space','Convology XT'),('blades','Rotating blades')]:
 study=study.replace('{'+key+'}',cover('evil-'+key,title))
document=page('The Evil Within — Sound Redesign',study)
document=document.replace('</head>','<link rel="stylesheet" href="evil.css"><script defer src="evil.js"></script></head>')
document=document.replace('posters/tu-reel-ganador.webp','posters/evil-scene.webp')
document=document.replace('Game audio portfolio of David Arturo Álvarez, technical sound designer and audio implementer based in Bogotá. Explore Unity, FMOD and sound design work.', 'Hear David Arturo Álvarez’s independent sound redesign of The Evil Within. Isolate Foley, enemy, environment and impact sounds in an interactive mix.')
(root/'the-evil-within.html').write_text(document,encoding='utf8',newline='\n')
