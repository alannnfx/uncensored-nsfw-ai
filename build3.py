import html,re
exec(open('entries.py').read()); exec(open('guides.py').read())
G='./'
motion_css=open(G+'motion.css').read(); typo_css=open(G+'typo.css').read()
motion_js=open(G+'motion.js').read(); typo_js=open(G+'typo.js').read()
e=html.escape
KIND={'model':'Local model','hub':'Model hub','web':'Web generator','ui':'Local UI','llm':'Uncensored LLM'}
MED={'image':'Image','video':'Video','both':'Image + video','text':'Text'}
N=len(E_);nloc=sum(1 for x in E_ if x[1] in('model','ui','llm'));nfree=sum(1 for x in E_ if x[3]=='Free');nvid=sum(1 for x in E_ if x[2] in('video','both'))
TEXTCROP={'card-chroma1-hd.webp':'feat-chroma.webp','card-ltx23.webp':'feat-ltx.webp','card-wan22.webp':'feat-wan.webp'}
# Non-explicit replacements for adult sample stills. Original files stay in the repo unused by the built pages.
SAFE={
'feat-lustify-1.webp':'safe-linen.webp','feat-lustify-2.webp':'safe-tide.webp','feat-lustify-3.webp':'safe-ember.webp',
'feat-lustify-1':'safe-linen.webp','feat-lustify-2':'safe-tide.webp','feat-lustify-3':'safe-ember.webp',
'feat-jugg-1.webp':'safe-night.webp','feat-jugg-1':'safe-night.webp',
'feat-realvis-1.webp':'safe-linen.webp','feat-realvis-1':'safe-linen.webp',
'feat-ponyreal-1.webp':'safe-ember.webp','feat-ponyreal-1':'safe-ember.webp',
'feat-ponyreal-3.webp':'feat-ponyreal-2.webp','feat-ponyreal-3':'feat-ponyreal-2',
'feat-cyberpony-1.webp':'feat-cyberpony-2.webp','feat-cyberpony-1':'feat-cyberpony-2',
'feat-cyberill-1.webp':'feat-cyberill-2.webp','feat-cyberill-1':'feat-cyberill-2',
'feat-uncanny-1.webp':'safe-linen.webp','feat-uncanny-1':'safe-linen.webp',
'feat-uncanny-2.webp':'safe-night.webp','feat-uncanny-2':'safe-night.webp',
'hf-moss-1.webp':'safe-ink.webp','hf-moss-2.webp':'safe-ember.webp','hf-moss-3.webp':'safe-linen.webp',
'hf-moss-1':'safe-ink','hf-moss-2':'safe-ember','hf-moss-3':'safe-linen',
'og-pornworks.webp':'safe-ember.webp','og-seduced.webp':'safe-night.webp','og-promptchan.webp':'safe-chrome.webp',
'feat-wan-1-poster.webp':'feat-wan.webp','feat-wan-2-poster.webp':'card-wan21.webp','feat-wan-3-poster.webp':'safe-tide.webp',
}
NEWURLS={f['link'] for f in HFFEAT}
NEW2026={
'https://huggingface.co/black-forest-labs/FLUX.1-dev',
'https://huggingface.co/black-forest-labs/FLUX.2-dev',
'https://huggingface.co/black-forest-labs/FLUX.2-klein-4B',
'https://huggingface.co/Qwen/Qwen-Image',
'https://huggingface.co/HiDream-ai/HiDream-I1-Full',
'https://huggingface.co/tencent/HunyuanImage-3.0',
'https://huggingface.co/stabilityai/stable-diffusion-3.5-large',
'https://github.com/Wan-Video/Wan2.1',
'https://huggingface.co/tencent/HunyuanVideo',
'https://github.com/genmoai/mochi',
'https://huggingface.co/deepseek-ai/DeepSeek-R1',
'https://huggingface.co/deepseek-ai/DeepSeek-V3',
'https://huggingface.co/deepseek-ai/DeepSeek-V3.2',
'https://huggingface.co/collections/Qwen/qwen3',
'https://huggingface.co/Qwen/Qwen3.5-35B-A3B',
'https://huggingface.co/Qwen/Qwen3.6-35B-A3B',
'https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct',
'https://huggingface.co/huihui-ai',
'https://ollama.com',
'https://lmstudio.ai',
'https://github.com/ggml-org/llama.cpp',
}
def safe_img(name):
    if not name: return name
    return SAFE.get(name, SAFE.get(name+'.webp', name) if not name.endswith('.webp') else SAFE.get(name, name))
cards=[]
for i,(n,k,m,t,note,url,img) in enumerate(E_):
    tags=[k,'local' if k in('model','ui','llm') else 'online']
    if m in('image','both'):tags.append('image')
    if m in('video','both'):tags.append('video')
    if m=='text' or k=='llm':tags.append('llm')
    if t in('Free','Freemium'):tags.append('free')
    if url in NEW2026:tags.append('y2026')
    host=url.split('//')[1].split('/')[0].replace('www.','')
    img=safe_img(TEXTCROP.get(img,img))
    if img: vis=f'<div class="media"><img class="mx" data-src="media/{img}" alt="{e(n)} preview" loading="lazy" decoding="async"></div>';cls='thumb has-img'
    else: vis='<div class="ph" aria-hidden="true"></div>';cls='thumb'
    pills=''
    if url in NEWURLS or url in NEW2026: pills+='<span class="tg t-new">New</span>'
    if url in NEW2026: pills+='<span class="tg t-year">2026</span>'
    cards.append(f'''<article class="card" data-tags="{' '.join(tags)}" data-q="{e((n+' '+note+' '+KIND[k]+' '+MED[m]+' '+t).lower())}">
<a class="{cls}" href="{e(url)}" target="_blank" rel="noopener nofollow">{vis}<span class="badge">{KIND[k]}</span><span class="n">{i+1:02d}</span></a>
<div class="body"><h3>{e(n)}</h3><p class="best">{e(note)}</p>
<div class="meta">{pills}<span class="tg">{MED[m]}</span><span class="tg t-{t.lower()}">{t}</span></div>
<a class="open" href="{e(url)}" target="_blank" rel="noopener nofollow">{e(host)} <svg viewBox="0 0 12 12" width="11" height="11"><path d="M3 9l6-6M4 3h5v5" stroke="currentColor" stroke-width="1.5" fill="none"/></svg></a></div></article>''')
def render_feats(L,first_open=True):
  out=[]
  for k,f in enumerate(L):
    ms=[]
    for im in f['imgs']:
        src=safe_img(im if im.endswith('.webp') else im+'.webp')
        ms.append(f'<figure class="gi"><img class="mx" data-src="media/{src}" alt="{e(f["name"])} preview" loading="lazy" decoding="async"></figure>')
    # Skip adult sample videos. Use a safe still when a clip would otherwise play.
    if f.get('vid') and not ms:
        ms.append('<figure class="gi"><img class="mx" data-src="media/feat-wan.webp" alt="" loading="lazy" decoding="async"></figure>')
    if not ms: ms.append('<figure class="gi ph" aria-hidden="true"></figure>')
    ms=ms[:3]
    sets=''.join(f'<div class="kv"><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a,b in f['settings'])
    stp=''.join(f'<li>{e(s)}</li>' for s in f['steps'])
    tips=''.join(f'<li>{e(s)}</li>' for s in f['tips'])
    negb=f'<h4>Negative prompt</h4><div class="code"><button class="cp" type="button">Copy</button><code>{e(f["neg"])}</code></div>' if f['neg'] else ''
    out.append(f'''<article class="feat" id="m-{f['id']}">
<div class="gal g{len(ms)}">{''.join(ms)}</div>
<div class="fbody">
<div class="fhead"><span class="fno">{k+1:02d}</span>{'<span class="fnew">New</span>' if f['id'].startswith('hf-') else ''}<span class="fkind">{e(f['kind'])}</span></div>
<h3>{e(f['name'])}</h3>
<p class="what">{e(f['what'])}</p>
<div class="facts"><div><b>Hardware</b><span>{e(f['vram'])}</span></div><div><b>Use with</b><span>{e(f['ui'])}</span></div><div><b>Download</b><span><a href="{e(f['link'])}" target="_blank" rel="noopener nofollow">{e(f['linklabel'])}</a></span></div></div>
<details{' open' if (k==0 and first_open) else ''}><summary><span>Full guide</span><i aria-hidden="true"></i></summary>
<div class="guide">
<h4>Install and load</h4><ol>{stp}</ol>
<h4>Best settings</h4><dl class="sets">{sets}</dl>
<h4>Sample prompt</h4><div class="code"><button class="cp" type="button">Copy</button><code>{e(f['prompt'])}</code></div>
{negb}
<h4>Tips</h4><ul>{tips}</ul>
</div></details>
</div></article>''')
  return out
feats=render_feats(FEAT);hffeats=render_feats(HFFEAT,False)
def qblock(L): return ''.join(f'''<div class="wq"><h3>{e(n)}</h3><ol>{''.join(f"<li>{e(s)}</li>" for s in st)}</ol><a class="open" href="{e(u)}" target="_blank" rel="noopener nofollow">{e(u.split('//')[1].split('/')[0].replace('www.',''))} <svg viewBox="0 0 12 12" width="11" height="11"><path d="M3 9l6-6M4 3h5v5" stroke="currentColor" stroke-width="1.5" fill="none"/></svg></a></div>''' for n,u,st in L)
webq=qblock(WEB);localq=qblock(LOCALQ)
toc=''.join(f'<a href="#m-{f["id"]}">{e(f["name"])}</a>' for f in FEAT)
hftoc=''.join(f'<a href="#m-{f["id"]}">{e(f["name"])}</a>' for f in HFFEAT)
import sys;sys.path.insert(0,'assets/madeby');import common as AB
ABV=dict(bg='#ffffff',fg='#0d0d0d',mut='#5b5b5b',line='#dcdcda',acc='#0d0d0d',accfg='#fff',font="'Inter Tight',Inter,system-ui,sans-serif",chipbg='#fff')
CSS=open('style2.css').read()+open('type3.css').read()+open('ab3.css').read()+open('refresh.css').read()
JS=open('ads.js').read()+'\n'+open('app2.js').read().replace('/*MOTION*/',open('split3.js').read()+'/*MOTION*/')
tools=''.join(f'<span class="tool">{t}</span>' for t in ['ComfyUI','FLUX.2','Qwen-Image','Wan 2.2','HunyuanVideo','DeepSeek-R1','Qwen3.6','Llama 4','Ollama','Civitai'])
page=f'''<!DOCTYPE html>
<html lang="en" class="locked">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Uncensored NSFW AI: {N} image, video and LLM tools (18+)</title>
<meta name="description" content="Adults only. {N} uncensored AI image, video and text models, hubs, web generators and local apps. Free tiers marked.">
<meta name="rating" content="adult"><meta name="rating" content="RTA-5042-1996-1400-1577-RTA">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#0b0b0d">
<meta name="site-version" content="v15-refresh-20261220">
<meta name="539c05c43e9c8ff7c8e6761857147926cab6d6ea" content="539c05c43e9c8ff7c8e6761857147926cab6d6ea" />
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@200;300;400;500;600&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<script>(function(){{var K='nsfwai_lang_v1',S={{en:1,hi:1,es:1,pt:1,fr:1,de:1,ru:1,id:1,ja:1,zh:1}},H={{zh:'zh-Hans'}},l=null;try{{l=localStorage.getItem(K)}}catch(e){{}}
if(!l||!S[l]){{l=null;var a=navigator.languages&&navigator.languages.length?navigator.languages:[navigator.language];for(var i=0;i<a.length;i++){{var b=String(a[i]||'').toLowerCase().split('-')[0];if(S[b]){{l=b;break}}}}}}
l=l||'en';var D=document.documentElement;D.lang=H[l]||l;if(l!=='en')D.classList.add('i18n-wait');setTimeout(function(){{D.classList.remove('i18n-wait')}},2500)}})();</script>
<script>var H=document.documentElement,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;</script>
<style>{motion_css}
{typo_css}
{CSS}</style>
{AB.css(ABV)}
</head>
<body>
<div id="gate" role="dialog" aria-modal="true" aria-labelledby="gt">
 <div class="gbox">
  <div id="g-age">
  <div class="gtop"><div class="g18">18+</div><span class="gby"><img src="/madeby-alannnfx.webp" alt="" width="30" height="30">Made by <b>@alannnfx</b></span><div class="langsw"><button type="button" class="langbtn" aria-haspopup="listbox" aria-expanded="false" aria-label="Language"><svg viewBox="0 0 16 16" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><circle cx="8" cy="8" r="6.3"/><path d="M1.7 8h12.6M8 1.7c1.8 1.8 2.7 3.9 2.7 6.3S9.8 12.5 8 14.3C6.2 12.5 5.3 10.4 5.3 8S6.2 3.5 8 1.7z"/></svg><span class="langcur">EN</span><svg class="langchev" viewBox="0 0 10 6" width="9" height="6" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M1 1l4 4 4-4"/></svg></button><ul class="langmenu" role="listbox" aria-label="Language" hidden></ul></div></div>
  <h2 id="gt">This site contains adult content. Are you 18 or older?</h2>
  <p>It lists AI tools that can make nudity and sexual content. Only enter if you are an adult and it is legal where you live.</p>
  <div class="dob"><label for="dd">Your date of birth</label><div class="row"><select id="dd" aria-label="Day"><option value="">Day</option></select><select id="dm" aria-label="Month"><option value="">Month</option></select><select id="dy" aria-label="Year"><option value="">Year</option></select></div></div>
  <div class="gerr" id="gerr" role="alert"></div>
  <div class="gcred"><b>Credit required</b><p>Using this site in a post? Credit <a href="https://x.com/alannnfx" target="_blank" rel="noopener">@alannnfx</a> (x.com/alannnfx). Posts that use it without credit will be reported.</p></div>
  <div class="gbtn"><button id="enter" type="button">Enter (I am 18+)</button><button id="leave" type="button">Leave</button></div>
  <p class="gsmall">Nothing involving minors, real people without consent or undress apps is listed here. By entering you agree to the <a href="/terms/">Terms and Policy</a>.</p>
  </div>
 </div>
</div>
<div id="site"><div class="shell">
<header class="top"><a class="logo" href="#top">NSFW AI<sup>&reg;</sup></a>
 <nav aria-label="Main"><a href="#hf">New models</a><a href="#list">The list</a><a href="#list" data-jump="image">Image</a><a href="#list" data-jump="video">Video</a><a href="#list" data-jump="local">Local</a><a href="#list" data-jump="online">Online</a><a href="#list" data-jump="llm">LLM</a><a href="#best">Best models</a></nav>
 <div class="langsw"><button type="button" class="langbtn" aria-haspopup="listbox" aria-expanded="false" aria-label="Language"><svg viewBox="0 0 16 16" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><circle cx="8" cy="8" r="6.3"/><path d="M1.7 8h12.6M8 1.7c1.8 1.8 2.7 3.9 2.7 6.3S9.8 12.5 8 14.3C6.2 12.5 5.3 10.4 5.3 8S6.2 3.5 8 1.7z"/></svg><span class="langcur">EN</span><svg class="langchev" viewBox="0 0 10 6" width="9" height="6" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M1 1l4 4 4-4"/></svg></button><ul class="langmenu" role="listbox" aria-label="Language" hidden></ul></div>
 {AB.chip()}
 <a class="tbtn" href="#list">See the list</a>
</header>
<aside id="ad-top" class="ad-slot ad-top" hidden data-ad="top" aria-label="Advertisement"><div class="ad-slot-in"></div></aside>
<section class="hero" id="top">
 <div>
  <p class="eyebrow">18+ only / image, video and text / free tiers</p>
  <h1><span class="hero-word">Uncensored</span> AI <span class="g">for adult images, video and chat</span></h1>
  <p class="lede">{N} models, hubs, web generators and local apps. Open weights from 2025 and 2026 sit next to the tools people already use. What each one does, and if it is free.</p>
  <div class="btns"><a class="pill p-b" href="#list">See all {N}</a><a class="pill p-o" href="#list" data-jump="y2026">New 2026 picks</a><a class="pill p-o" href="#list" data-jump="free">Only free ones</a></div>
  <p class="note"><span class="chipdot"></span>Checked Dec 20, 2026</p>
 </div>
 <div class="bust" aria-hidden="true"><canvas id="bust"></canvas></div>
</section>
<div class="built"><p>Works with the tools people already use</p><div class="tools">{tools}</div></div>
<section class="spot" id="fresh">
 <h2>2025 to 2026 open weights</h2>
 <p>New directory entries for current open models across image, video and local chat. Each card links to the official project or Hugging Face page.</p>
 <div class="chips"><a href="#list" data-jump="y2026">Show 2026 picks</a><a href="#list" data-jump="image">Image</a><a href="#list" data-jump="video">Video</a><a href="#list" data-jump="llm">LLM</a></div>
</section>
<section class="band">
 <div class="bandimg"><img data-src="media/band-waves.webp" alt="" decoding="async"></div>
 <div class="bandin">
  <p class="big"><b>{N} tools.</b> <span>{nfree} free.</span> <b>{nvid} make video.</b></p>
  <a class="ghost" href="#list">See the list</a>
  <div class="stats">
   <div class="st"><b>{N}</b><span>Tools in the list</span></div>
   <div class="st"><b>{nloc}</b><span>Run on your own PC</span></div>
   <div class="st"><b>{nvid}</b><span>Can make video</span></div>
   <div class="st"><b>{nfree}</b><span>Fully free</span></div>
  </div>
 </div>
</section>
<section class="bestm hfm" id="hf">
 <div class="bh"><h2>New from Hugging Face <span class="g">fresh 18+ models</span></h2><p>{len(HFFEAT)} adult image models from Hugging Face, with a full step by step guide. Previews here stay non-explicit.</p></div>
 <div class="toc">{hftoc}</div>
 <div class="feats">{''.join(hffeats)}</div>
</section>
<section class="bestm" id="best">
 <div class="bh"><h2>Best models <span class="g">and how to use them</span></h2><p>The {len(FEAT)} we would start with, plus a full step by step guide. Gallery previews are editorial or official non-explicit art.</p></div>
 <div class="toc">{toc}</div>
 <div class="feats">{''.join(feats)}</div>
 <div class="webq"><h3 class="wqh">Online, no install <span class="g">in 3 steps</span></h3><div class="wqs">{webq}</div></div>
 <div class="webq"><h3 class="wqh">On your PC <span class="g">quick start</span></h3><div class="wqs">{localq}</div></div>
</section>
<div class="lh" id="list"><h2>The list</h2><p>Links checked on Dec 20, 2026. Local models are free forever. Online sites change rules, so check their terms.</p></div>
<div class="tools-row">
 <label class="search"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="7" cy="7" r="5"/><path d="M11 11l3.5 3.5"/></svg><input id="q" type="search" placeholder="Search {N} tools" aria-label="Search tools" autocomplete="off"><button class="qclear" id="qclear" type="button" hidden aria-label="Clear search">Clear</button></label>
 <div class="filters" role="toolbar" aria-label="Filter"><button class="f on" data-f="all">All</button><button class="f" data-f="y2026">2026</button><button class="f" data-f="image">Image</button><button class="f" data-f="video">Video</button><button class="f" data-f="local">Local</button><button class="f" data-f="online">Online</button><button class="f" data-f="free">Free</button><button class="f" data-f="llm">LLM</button></div>
 <span class="count" id="cnt">{N} SHOWN</span>
</div>
<div class="grid">{''.join(cards)}</div>
<p class="empty" id="empty">Nothing matches that. Try another word.</p>
<div class="law"><b>Rules for this list.</b> Adults only. Everything here is for fictional adult characters or yourself. No undress or nudify apps, no face swap or deepfakes of real people, nothing involving minors and no piracy. Follow each site's terms and the law where you live.</div>
<footer>
 <div>More free goldmines</div>
 <div class="fl"><a href="https://uncensored-image-ai.pages.dev" target="_blank" rel="noopener">Uncensored image AI</a><a href="https://uncensored-ai-pc.pages.dev" target="_blank" rel="noopener">Uncensored AI on your PC</a><a href="https://free-ai-credits.pages.dev" target="_blank" rel="noopener">Free AI credits</a><a href="https://robotics-goldmine.pages.dev" target="_blank" rel="noopener">Robotics goldmine</a><a href="https://x.com/alannnfx" target="_blank" rel="noopener">@alannnfx on X</a><a href="/terms/">Terms and Policy</a></div>
 <p class="fine">Card art is official logos, app screenshots, abstract editorial previews, or non-explicit samples. Not affiliated with any tool listed.</p>
 <p class="fine">Hero: Venus de Milo, Louvre, public domain photo. Waves: Christian Ferrer, CC BY-SA 4.0, Wikimedia Commons.</p>
</footer>
<aside id="ad-sticky" class="ad-slot ad-sticky" hidden data-ad="sticky" aria-label="Advertisement"><button type="button" class="ad-x" id="ad-sticky-x" aria-label="Close ad">Close</button><div class="ad-slot-in"></div></aside>
</div></div>
<script>
{JS.replace('/*MOTION*/',motion_js+chr(10)+typo_js)}
</script>
</body></html>'''

# ---- i18n: wrap translatable text, inject translations and switcher runtime ----
import sys,json
sys.path.insert(0,'i18n')
from wrap import wrap
LANG_CSS=open('i18n/lang.css').read()
I18N_JS=open('i18n/i18n.js').read()
I18N_DATA=json.load(open('i18n/translations.json'))
def add_i18n(h):
    h=wrap(h)
    blob='<style id="lang-css">'+LANG_CSS+'</style>\n'
    if 'id="gate"' in h:
        blob+='<style id="lang-dark">.langbtn{background:#151519;color:#f3efe6;border-color:#34343b}.langbtn:hover,.langbtn[aria-expanded="true"]{border-color:#d6ff4b}.langmenu{background:#151519;border-color:#34343b}.langmenu li{color:#f3efe6}.langmenu li:hover,.langmenu li:focus-visible{background:#222228}</style>\n'
    h=h.replace('</head>',blob+'</head>',1)
    open('site/i18n-data.js','w').write('window.I18N_DATA='+json.dumps(I18N_DATA,ensure_ascii=False,separators=(',',':'))+';\n')
    js='<script src="/i18n-data.js"></script>\n<script>'+I18N_JS+'</script>\n'
    # runtime goes before the app scripts so it is ready when they run
    h=h.replace('<script>\n/* Ad slots.',js+'<script>\n/* Ad slots.',1) if '<script>\n/* Ad slots.' in h else h.replace('</body>',js+'</body>',1)
    return h

TERMS_LANGSW='<div class="langsw"><button type="button" class="langbtn" aria-haspopup="listbox" aria-expanded="false" aria-label="Language"><svg viewBox="0 0 16 16" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><circle cx="8" cy="8" r="6.3"/><path d="M1.7 8h12.6M8 1.7c1.8 1.8 2.7 3.9 2.7 6.3S9.8 12.5 8 14.3C6.2 12.5 5.3 10.4 5.3 8S6.2 3.5 8 1.7z"/></svg><span class="langcur">EN</span><svg class="langchev" viewBox="0 0 10 6" width="9" height="6" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M1 1l4 4 4-4"/></svg></button><ul class="langmenu" role="listbox" aria-label="Language" hidden></ul></div>'
TERMS_EARLY="<script>(function(){var K='nsfwai_lang_v1',S={en:1,hi:1,es:1,pt:1,fr:1,de:1,ru:1,id:1,ja:1,zh:1},H={zh:'zh-Hans'},l=null;try{l=localStorage.getItem(K)}catch(e){}\nif(!l||!S[l]){l=null;var a=navigator.languages&&navigator.languages.length?navigator.languages:[navigator.language];for(var i=0;i<a.length;i++){var b=String(a[i]||'').toLowerCase().split('-')[0];if(S[b]){l=b;break}}}\nl=l||'en';var D=document.documentElement;D.lang=H[l]||l;if(l!=='en')D.classList.add('i18n-wait');setTimeout(function(){D.classList.remove('i18n-wait')},2500)})();</script>"
_addi18n_base=add_i18n
def add_i18n(h):
    h=_addi18n_base(h)
    if '<div class="top"><a class="bk"' in h and 'class="langsw"' not in h:
        h=h.replace('<a class="abmade "',TERMS_LANGSW+'<a class="abmade "',1)
        h=h.replace('</head>',TERMS_EARLY+'\n</head>',1)
    return h
page=add_i18n(page)
open('site/index.html','w').write(page)
open('site/ads.txt','w').write("""# ads.txt for this site
# After an ad network approves you, replace this file with the official lines they provide.
# The file must be served at https://YOUR-DOMAIN/ads.txt
# Example shape only, do not leave these placeholder values in place:
# example.com, pub-0000000000000000, DIRECT, f08c47fec0942fa0
""")
import os,shutil;os.makedirs('site/terms',exist_ok=True)
open('site/terms/index.html','w').write(add_i18n(AB.terms('NSFW AI','https://uncensored-nsfw-ai.pages.dev',True,dict(ABV,bg='#f1f1ef'))))
shutil.copy('assets/madeby/alannnfx.webp','site/'+AB.PFP)
print(len(page),'em dash' if '\u2014' in page else 'no em dash')
