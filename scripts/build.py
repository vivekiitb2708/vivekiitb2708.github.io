"""Render the public pages from source-checked project records. Requires Python 3."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://vivekiitb2708.github.io"
GITHUB = "https://github.com/vivekiitb2708"
LINKEDIN = "https://www.linkedin.com/in/vivek-verma-833690250/"
PROJECTS = json.loads((ROOT / "data/projects.json").read_text())
EDITORIAL = json.loads((ROOT / "data/editorial.json").read_text())
BY_NAME = {p["name"]: p for p in PROJECTS}
SECTIONS = dict(home="Home", about="About", experience="Experience", education="Education",
                projects="Projects", skills="Skills", insights="Research & Insights", resume="Résumé", contact="Contact")
ART = dict(zip(BY_NAME, "workflow chem preference fact code algo risk kinetics data retail retention eval".split()))
COLORS = [("#112a3c","#204a61"),("#143431","#276257"),("#2a2344","#514776"),
          ("#162d36","#276052"),("#22283d","#4c4d65"),("#293526","#4d6043"),
          ("#1e303a","#335c61"),("#192b42","#355e78"),("#342d24","#625042"),
          ("#392d32","#5e4151"),("#21332e","#3c6357"),("#302b45","#504169")]
URLS = []
ICONS = {"search":'<circle cx="10" cy="10" r="6.5"/><path d="m15 15 5 5"/>',
         "theme":'<circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 0 1 0 16Z" fill="currentColor"/>',
         "menu":'<path d="M3 6h18M3 12h18M3 18h18"/>',
         "copy":'<rect x="8" y="8" width="12" height="13" rx="2"/><path d="M15 8V4H3v12h5"/>'}

def link(url, label, css=""):
    return f'<a class="{css}" href="{escape(url)}">{escape(label)}</a>'

def project_url(p):
    return "/projects/" + p["slug"] + "/"

def icon(name):
    return f'<svg class="ui" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'

def art(p):
    name = p["name"]
    ink, glow = COLORS[list(BY_NAME).index(name)]
    return (f'<div class="art" style="--ink:{ink};--glow:{glow}"><span class="art-stat">{escape(p["stat"])}</span>'
            f'<img loading="lazy" src="/assets/{ART[name]}.svg" width="320" height="150" alt=""></div>')

def card(p):
    name, slug = p["name"], p["slug"]
    keywords = escape(" ".join([name,p["title"],p["category"],p["stat"],p["description"],*p["tools"]]))
    return f'''<article class="project" id="project-{slug}" data-category="{escape(p['category'])}" data-search="{keywords}" data-name="{escape(name)}">
{art(p)}<div class="project-copy"><span class="meta">{escape(p['category'])}</span><h3>{escape(name)}</h3>
<p class="subtitle">{escape(p['title'])}</p><p class="description">{escape(p['description'])}</p>
<div class="project-links">{link(p['demo'],'Live demo')}{link(p['repo'],'Source code')}</div>
<details><summary>Case study<span class="sr"> for {escape(name)}</span></summary><p>{escape(p['problem'])}</p>
<p>{escape(p['approach'])}</p>{link(project_url(p),'Read the full case study')}</details></div></article>'''

def save_page(path, title, description, body, home=False):
    url = SITE + path
    schema = ({"@context":"https://schema.org","@graph":[
        {"@type":"Person","@id":SITE+"/#vivek","name":"Vivek Kumar Verma","url":SITE+"/","sameAs":[GITHUB,LINKEDIN],
         "alumniOf":{"@type":"CollegeOrUniversity","name":"Indian Institute of Technology Bombay"}},
        {"@type":"WebSite","url":SITE+"/","name":"Vivek Kumar Verma | Technical portfolio","about":{"@id":SITE+"/#vivek"}}]}
        if home else {"@context":"https://schema.org","@type":"WebPage","url":url,"name":title,"description":description})
    output = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(description)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="{'website' if home else 'article'}"><meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/social-preview.jpg"><meta property="og:image:alt" content="Vivek Kumar Verma, IIT Bombay chemistry graduate. Illustrated molecular orbital.">
<meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<script src="/assets/theme.js"></script><link rel="stylesheet" href="/assets/style.css"><script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script></head><body>{body}</body></html>'''
    target = ROOT / path.strip("/") / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(output+"\n")
    URLS.append(url)

def article(path, title, description, heading, content, back, target):
    bar = f'<a class="skip" href="#article">Skip to content</a><header class="top"><div class="bar shell"><a class="brand" href="/"><img alt="" src="/assets/favicon.svg" width="32" height="32">Vivek Verma</a><div class="utilities"><button id="theme" aria-label="Switch color theme">{icon("theme")}</button></div></div><div class="progress" aria-hidden="true"></div></header>'
    body = f'{bar}<main id="article" class="shell"><article class="article">{link(target,back,"back")}{heading}{content}</article></main><footer class="shell">Vivek Kumar Verma{link("/#contact","Get in touch")}</footer><script src="/assets/site.js" defer></script>'
    save_page(path,title+" | Vivek Kumar Verma",description,body)

def render():
    options = lambda values: "".join(f"<option>{escape(x)}</option>" for x in values)
    topics = [n["topic"] for n in EDITORIAL["notes"]]
    values = {key+"Icon":icon(key) for key in ICONS}
    values.update(github=GITHUB,linkedin=LINKEDIN,sections="".join(link("#"+k,v) for k,v in SECTIONS.items()),
                  roleOptions=options(EDITORIAL["roles"]),noteOptions=options(topics),
                  filters="".join(f'<button aria-pressed="{str(c=="All").lower()}">{c}</button>' for c in ["All","AI evaluation","Science","Engineering","Analytics"]),
                  projects="\n".join(card(p) for p in PROJECTS),resume=(ROOT/"templates/resume.html").read_text())
    values["skills"] = "".join(f'<details class="skill"><summary>{escape(group)}</summary><p>{escape(method)}</p>{link(project_url(BY_NAME[name]),"Explore "+name)}</details>' for group,method,name in EDITORIAL["skills"])
    values["notes"] = "".join(f'<a class="note" data-topic="{n["topic"]}" href="/notes/{n["slug"]}/"><span class="meta">{n["topic"]}</span><b>{escape(n["title"])}</b><small>Reading guide</small></a>' for n in EDITORIAL["notes"])
    home = (ROOT/"templates/home.html").read_text()
    for key, value in values.items():
        home = home.replace("[["+key+"]]",value)
    home += '<script type="application/json" id="role-data">'+json.dumps(EDITORIAL["roles"]).replace("<","\\u003c")+'</script>'
    save_page("/", "Vivek Kumar Verma | AI Evaluation & Scientific Computing", "Explore an IIT Bombay Chemistry graduate’s interactive AI evaluation, STEM reasoning, Python and data analytics projects, with code, methods and reproducible results.",home,True)
    for p in PROJECTS:
        heading = f'<p class="eyebrow">{escape(p["category"])} · Case study</p><h1>{escape(p["name"])}</h1><p class="subtitle">{escape(p["title"])}</p>'
        content = art(p)+f'<div class="actions">{link(p["demo"],"Launch demo","btn primary-btn")}{link(p["repo"],"Source repository","btn")}</div>'
        for label, key in [("The question","problem"),("Technical approach","approach"),("Architecture","architecture"),("Toolkit","tools"),("Tests and recorded results","testing"),("Scope and provenance","limits")]:
            content += f"<h2>{label}</h2>"
            if key=="architecture":
                content += '<ol class="arch">'+"".join("<li>"+escape(x)+"</li>" for x in p[key])+"</ol>"
            elif key=="tools":
                content += "<p>"+escape(" · ".join(p[key]))+"</p>"
            else:
                content += "<p>"+escape(p[key])+"</p>"
        content += "<p>Educational project with AI-assisted implementation. "+link(p["evidence"],"Inspect the source record at the audited revision")+".</p>"
        article(project_url(p),p["name"]+" — "+p["title"],p["description"],heading,content,"All projects","/#projects")
    for n in EDITORIAL["notes"]:
        p=BY_NAME[n["project"]]
        heading=f'<p class="eyebrow">Project guide · {n["topic"]}</p><h1>{escape(n["title"])}</h1><p class="subtitle">{escape(n["intro"])}</p>'
        content=f'<h2>{escape(n["head"])}</h2><p>{escape(n["body"])}</p><h2>What to look for</h2><p>{escape(n["question"])}</p><h2>Read the evidence</h2><p>{escape(p["testing"])}</p><p>{escape(p["limits"])}</p><div class="actions">{link(p["demo"],"Explore "+p["name"],"btn primary-btn")}{link(p["evidence"],"View source record","btn")}</div>'
        article("/notes/"+n["slug"]+"/",n["title"],n["intro"],heading,content,"All project notes","/#insights")
    (ROOT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{u}</loc></url>\n" for u in URLS)+"</urlset>\n")

if __name__ == "__main__":
    render()
