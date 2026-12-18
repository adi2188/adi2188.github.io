from shutil import copytree
from pathlib import Path
from html import escape
import json, re, math

out = Path("site")
copytree("assets", out, dirs_exist_ok=True)
pages = {"professional-info":"Professional experience", "academics":"Academics",
         "theatre":"Theatre", "cerebral_fodder":"Cerebral Fodder", "niramay":"निरामय"}
posts = {"cerebral_fodder":["all-things-git","what-is-the-ultimate-goal-of-mathematics",
                            "concurrent-and-parallel-programming","javadoc-humour"],
         "niramay":["map-of-india-in-the-times-of-the-epics","1161168"]}
rules = ["/projects /#projects 302"]
def page(path, title, main):
    (out / (path+".html")).write_text(f"""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><link rel="stylesheet" href="/style.css">
<header><a class="logo" href="/" aria-label="Aditya Kulkarni home">AK<span>.</span></a>
<nav><a href="/#projects">Projects</a><a href="/professional-info">Work</a><a href="/theatre">Theatre</a><a href="/#writing">Writing</a></nav></header>
<main>{main}</main>
<footer><a href="/">Aditya Kulkarni</a><nav><a href="https://www.linkedin.com/in/adityadkulkarni">LinkedIn</a><a href="https://twitter.com/adi2188">Twitter</a><a href="https://flickr.com/photos/aditya-d-kulkarni/">Flickr</a><a href="https://facebook.com/aditya.d.kulkarni">Facebook</a></nav></footer></html>""")

for key,title in pages.items():
    body = Path(f"content/{key}.html").read_text()
    for slug in posts.get(key,[]):
        body = body.replace("<article>", f'<article id="{slug}">', 1)
        rules.append(f"/{key}/{slug} /{key}#{slug} 301")
    page(key,title+" · Aditya Kulkarni", f'<section class="reading"><h1>{title}</h1>{body}</section>')

# A family of curves that follows the same amplitude envelope.
curves = []
for j in range(36):
    points = []
    for x in range(0,601,3):
        y = 140 + 116*math.sin(x*math.pi/600)**2*math.sin(x/52+j*.086)*math.cos(j*.04)
        points.append(f"{x},{y:.1f}")
    curves.append('<polyline points="'+' '.join(points)+'"/>')
art = '<svg aria-hidden="true" viewBox="0 0 600 280" fill="none" stroke="#f9ce84">'+''.join(curves)+'</svg>'
cards = ""
used = set(pages)|{"projects","images","index","404"}
for project in json.loads(Path("projects.json").read_text()):
    slug, url = project["slug"], project["url"]
    if slug in used or not re.fullmatch("[a-z0-9][a-z0-9_-]*",slug) or not re.fullmatch(r"https://[^\s]+",url):
        raise ValueError(slug)
    used.add(slug)
    rules.append(f"/{slug} {url} 302")
    cards += f"""<a class="card" href="/{slug}"><div><h3>{escape(project['name'])}</h3>
    {escape(project['description'])}<strong>Open project ↗</strong>
    <small>{escape(project.get('note',''))}</small></div>{art if slug=='swara' else ''}</a>"""
links = ''.join(f'<a href="/{key}">{title} <span>↗</span></a>' for key,title in pages.items())
page("index","Aditya Kulkarni · Software engineer & theatre artist",f"""
<section class="hero"><div><label>San Francisco Bay Area</label>
<h1>Aditya<br>Kulkarni<span>.</span></h1>
<p>I’m a software engineer working on large-scale data infrastructure. Offstage and on, I write, direct and act with Bay Area theatre groups.</p>
<a class="email" href="mailto:aditya.kulkarni@alumni.cmu.edu">Get in touch ↗</a></div>
<img src="/images/home.jpg" alt="Aditya Kulkarni outdoors"></section>
<section id="projects"><h2>Side projects</h2>{cards}</section>
<section id="writing"><h2>Work &amp; writing</h2>{links}</section>""")
page("404","Page not found",'<h2>Page not found</h2><a href="/">Return home</a>')
for rule in rules:
    route, target, _ = rule.split()
    folder = out / route.lstrip("/")
    folder.mkdir(parents=True, exist_ok=True)
    href = escape(target)
    (folder / "index.html").write_text(f"""<!doctype html>
<html lang="en"><meta charset="utf-8"><title>Continue</title>
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={href}">
<a href="{href}">Continue to {href}</a></html>""")
