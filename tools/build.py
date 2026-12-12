"""Regenerate the three static pages with Python 3.9+."""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAPERS = json.loads((ROOT / 'tools/papers.json').read_text(encoding='utf-8'))
URL = 'https://kevin-why-2020.github.io/new_academy/'
MAIL = 'huayiwang@zju.edu.cn'
SCHOLAR = 'https://scholar.google.com/citations?hl=en&amp;user=yQXMi-QAAAAJ'
GITHUB = 'https://github.com/kevin-why-2020'
ORCID = 'https://orcid.org/0009-0003-3371-1482'
ADVISER = 'https://person.zju.edu.cn/0004274/569104.html'
ICONS = {
 'mail':'<rect x="2" y="4" width="20" height="16" rx="3"/><path d="m3 6 9 7 9-7"/>',
 'scholar':'<path d="m1 9 11-6 11 6-11 6zM5 12v5q7 6 14 0v-5M22 10v7"/>',
 'github':'<path fill="currentColor" stroke="none" d="M12 .7a11.6 11.6 0 0 0-3.66 22.6c.58.1.8-.25.8-.56v-2.17c-3.24.7-3.93-1.37-3.93-1.37-.53-1.34-1.3-1.7-1.3-1.7-1.06-.73.08-.72.08-.72 1.17.08 1.79 1.2 1.79 1.2 1.04 1.79 2.73 1.27 3.4.98.1-.75.4-1.27.74-1.56-2.59-.3-5.31-1.3-5.31-5.78 0-1.27.45-2.32 1.2-3.13-.12-.3-.52-1.49.12-3.1 0 0 .99-.32 3.22 1.2a11.2 11.2 0 0 1 5.86 0c2.23-1.52 3.21-1.2 3.21-1.2.65 1.61.25 2.8.13 3.1.75.81 1.2 1.86 1.2 3.13 0 4.49-2.73 5.48-5.33 5.77.42.36.79 1.07.79 2.16v3.2c0 .31.21.67.8.56A11.6 11.6 0 0 0 12 .7"/>',
 'orcid':'<circle cx="12" cy="12" r="10"/><path d="M8 10v6m0-9v.2M11 8h2a4 4 0 0 1 0 8h-2z"/>',
 'arrow':'<path d="M3 12h18m-7-7 7 7-7 7"/>',
 'external':'<path d="M5 19 19 5M6 5h13v13"/>',
 'pdf':'<path d="M14 2H5v20h14V7zM14 2v6h5M9 15l3 3 3-3m-3 2v-6"/>',
 'cite':'<path d="M3 17v-5q0-6 6-6M14 17v-5q0-6 6-6"/><path d="M3 12h6v6H3zM14 12h6v6h-6z" fill="currentColor"/>',
 'abstract':'<path d="M3 5h18M3 10h18M3 15h18M3 20h11"/>',
 'globe':'<circle cx="12" cy="12" r="10"/><ellipse cx="12" cy="12" rx="4" ry="10"/><path d="M2 12h20"/>',
 'print':'<path d="M6 8V2h12v6M6 17H2V8h20v9h-4M6 14h12v8H6zM17 11h1"/>',
 'zoom':'<circle cx="10" cy="10" r="7"/><path d="m15 15 6 6M7 10h6m-3-3v6"/>'
}

def icon(key):
    return f'<svg aria-hidden="true" viewBox="0 0 24 24">{ICONS[key]}</svg>'

def bi(en, zh):
    return f'<span class="en">{en}</span><span class="zh" lang="zh-CN">{zh}</span>'

def contacts():
    return f"""<div class="contacts"><a href="mailto:{MAIL}">{icon('mail')}{bi('Email','邮箱')}</a>
    <a href="{SCHOLAR}">{icon('scholar')}Google Scholar</a><a href="{GITHUB}">{icon('github')}GitHub</a>
    <a href="{ORCID}">{icon('orcid')}ORCID</a></div>"""

def bib(p):
    tag = {'journal':'article','conference':'inproceedings','manuscript':'misc'}[p['kind']]
    values = {'author':p['authors'].replace(', and ', ', ').replace(', ', ' and '),'title':'{'+p['title']+'}'}
    if tag == 'article':
        values['journal'] = p['venue']
    for k in ('booktitle','year','volume','number','pages','doi','eprint','archivePrefix','url','note'):
        if k in p:
            values[k] = p[k]
    first_author = p['authors'].split(',')[0]
    surname = first_author.split()[-1] if first_author.isascii() else 'Wang'
    name = surname + str(p['year']) + p['id']
    return '@'+tag+'{'+name+',\n  '+',\n  '.join(k+' = {'+str(v)+'}' for k,v in values.items())+'\n}'

def paper(p, prefix):
    title = escape(p['title'])
    authors = escape(p['authors'])
    for name in ('Huayi Wang','王华溢'):
        authors = authors.replace(name,'<strong>'+name+'</strong>')
    venue = escape(p['venue'])
    if venue=='Manuscript':
        venue=bi('Manuscript','研究手稿')
    if p.get('review_at'):
        journal = escape(p['review_at'])
        venue += ' · ' + bi(f'Under review at {journal}', f'{journal} 审稿中')
    if venue in ('SSRN', 'arXiv'):
        venue+=bi(' preprint',' 预印本')
    links=''
    for label,target in p['links'].items():
        href = target if target.startswith('https:') else prefix+target
        symbol = {'PDF':'pdf','Code':'github','Resources':'github'}.get(label,'external')
        cn = {'Code':'代码','Resources':'资料','Journal':'期刊'}.get(label)
        links+=f'<a href="{escape(href)}">{icon(symbol)}{bi(label,cn) if cn else label}</a>'
    description = bi('Summary','概要') if p.get('summary') else bi('Abstract','摘要')
    details = f"""<details><summary>{icon('abstract')}{description}</summary>
    <div class="panel">{escape(p.get('summary') or p['abstract'])}</div></details>"""
    if authors:
        details += f"""<details><summary>{icon('cite')}BibTeX</summary><div class="panel">
        <button class="copy js">{bi('Copy','复制')}</button><pre>{escape(bib(p))}</pre></div></details>"""
    note = bi('First published online in 2023','2023 年网络首发') if p.get('note') else ''
    if not authors:
        note = bi('Full text forthcoming','全文待公开')
    fig = prefix+'assets/'+p['figure']
    return f"""<article id="{p['id']}" data-kind="{p['kind']}">
      <a class="figure" href="{fig}" aria-label="Enlarge figure · {title}"><img src="{fig}" loading="lazy" alt="{title}"><span>{icon('zoom')}</span></a>
      <div class="entry"><div class="venue">{venue} <i></i> {p['year']}</div>
      <h3>{title}</h3><div class="authors">{authors}</div><small>{note}</small>
      <div class="actions">{links}{details}</div></div></article>"""

def home():
    return f"""
    <section class="hero"><canvas aria-hidden="true"></canvas><div class="wrap intro">
      <div class="bio"><div class="eyebrow">{bi('Zhejiang University','浙江大学')}</div>
      <h1>{bi('Huayi Wang <small lang="zh-CN">王华溢</small>','王华溢 <small>Huayi Wang</small>')}</h1>
      <p class="en">I’m a Ph.D. student in the College of Artificial Intelligence at <a href="https://www.zju.edu.cn/">Zhejiang University</a>. I work in the Real Doctor Lab with <a href="{ADVISER}">Prof. Jian Wu</a>.</p>
      <p class="en">I study computer vision and deep learning for medicine. My research focuses on multimodal data fusion in medicine, medical image analysis, and computational pathology.</p>
      <p class="zh">我是<a href="https://www.zju.edu.cn/">浙江大学</a>人工智能学院的博士研究生，在 Real Doctor Lab 师从<a href="{ADVISER}">吴健教授</a>。</p>
      <p class="zh">我研究计算机视觉和深度学习在医学中的应用，主要关注医学多模态融合、医学图像分析和计算病理学。</p>
      {contacts()}</div>
      <div class="portrait"><img src="assets/huayi.jpg" alt="Huayi Wang" width="880" height="1100" fetchpriority="high"></div>
    </div></section>
    <section class="wrap selected"><div class="heading"><h2>{bi('Selected publications','代表论文')}</h2>
    <a href="publications/">{bi('View all','查看全部')}{icon('arrow')}</a></div>
    {''.join(paper(p,'') for p in PAPERS[:2])}</section>"""

def publications():
    controls = ''
    for key,en,zh in [('all','All','全部'),('journal','Journals','期刊'),('conference','Conferences','会议'),('manuscript','Manuscripts','手稿与预印本')]:
        count = sum(key=='all' or p['kind']==key for p in PAPERS)
        controls += f'<button data-filter="{key}" aria-pressed="{str(key=="all").lower()}">{bi(en,zh)} <small>{count}</small></button>'
    return f"""<div class="wrap inner"><div class="heading"><h1>{bi('Publications','论文成果')}</h1>
    <a href="{SCHOLAR}">{icon('scholar')}Google Scholar {icon('external')}</a></div>
    <div class="filters js">{controls}</div>
    <section>{''.join(paper(p,'../') for p in PAPERS if p['kind']!='manuscript')}</section>
    <section id="manuscripts"><h2>{bi('Manuscripts &amp; preprints','手稿与预印本')}</h2>
    {''.join(paper(p,'../') for p in PAPERS if p['kind']=='manuscript')}</section></div>"""

def cv():
    schools = [('2024 – '+bi('Present','至今'),'Zhejiang University','浙江大学','Ph.D. student, currently in the College of Artificial Intelligence','博士在读，现就读于人工智能学院'),
               ('2022 – 2024','Wuhan University','武汉大学','M.S., School of Cyber Science and Engineering','国家网络安全学院 · 硕士'),
               ('2018 – 2022','Xinjiang University','新疆大学','B.S., School of Software','软件学院 · 学士')]
    rows = ''.join(f'<div class="school"><div>{dates}</div><div><h3>{bi(en,zh)}</h3>{bi(deg,cn)}</div></div>' for dates,en,zh,deg,cn in schools)
    pubs = ''.join(f'<li>{escape(p["title"])}<br><em>{p["venue"]}, {p["year"]}</em></li>' for p in PAPERS if p['kind']!='manuscript')
    return f"""<div class="wrap inner cv"><div class="heading"><h1>{bi('Curriculum vitae','个人简历')}</h1>
    <button class="js" id="print">{icon('print')}{bi('Print / Save PDF','打印或另存 PDF')}</button></div>
    <h2>Huayi Wang · 王华溢</h2><p>{bi('Real Doctor Lab, Zhejiang University · Hangzhou, China','浙江大学 Real Doctor Lab · 中国杭州')} · <a href="mailto:{MAIL}">{MAIL}</a></p>
    <h2>{bi('Education','教育经历')}</h2>{rows}
    <h2>{bi('Research interests','研究方向')}</h2><p>{bi('Computer vision, deep learning and multimodal learning for medical AI','计算机视觉、深度学习与医学人工智能中的多模态学习')}</p>
    <h2>{bi('Publications','发表论文')}</h2><ol>{pubs}</ol>
    <h2>{bi('Skills &amp; interests','技能与兴趣')}</h2>
    <p>Python · C++ · PyTorch</p><p>{bi('Exams','考试')} · CET-4, CET-6, TOEFL, GRE</p>
    <p>{bi('Swimming, running, badminton, QQ Speed and CrossFire','游泳、跑步、羽毛球、QQ 飞车和穿越火线')}</p></div>"""

PAGES = [('', 'About','关于我',home),('publications/','Publications','论文',publications),('cv/','CV','简历',cv)]
for path,name,zh,render in PAGES:
    pre = '../' if path else ''
    links = ''
    for route,en,cn,_ in PAGES:
        active = ' aria-current="page"' if route==path else ''
        links += f'<a href="{pre+route or "./"}"{active}>{bi(en,cn)}</a>'
    title = name+' · Huayi Wang' if path else 'Huayi Wang · Zhejiang University'
    html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="Huayi Wang (王华溢), Ph.D. student at Zhejiang University. Research on computer vision, multimodal cancer survival analysis and medical AI.">
<link rel="canonical" href="{URL+path}"><meta property="og:title" content="{title}"><meta property="og:image" content="{URL}assets/huayi.jpg">
<link rel="icon" href="{pre}assets/mark.svg"><link rel="stylesheet" href="{pre}assets/site.css">
<script>document.documentElement.classList.add('ready');try{{document.documentElement.lang=localStorage.getItem('hw-language')==='zh-CN'?'zh-CN':'en'}}catch{{}}</script>
<script defer src="{pre}assets/site.js"></script></head><body>
<header><div class="wrap"><a class="brand" href="{pre or './'}"><img width="39" height="32" src="{pre}assets/mark.svg" alt="">Huayi Wang</a>
<nav>{links}<button id="language" class="js">{icon('globe')}{bi('中文','EN')}</button></nav></div></header>
<main>{render()}</main>
<footer><div class="wrap"><span>© Huayi Wang</span><a href="mailto:{MAIL}">{icon('mail')}{MAIL}</a></div></footer>
<dialog aria-label="Figure"><button aria-label="Close">×</button><img alt=""></dialog></body></html>
"""
    (ROOT/path).mkdir(exist_ok=True)
    (ROOT/path/'index.html').write_text(html,encoding='utf-8')
