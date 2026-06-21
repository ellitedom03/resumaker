#!/usr/bin/env python3
"""ResuMaker — Simple resume/CV builder. HamdenTwins Digital. MIT. v1.0.0"""
import sys, json, argparse
V="1.0.0"

TEMPLATE = """<!DOCTYPE html><html><head><meta charset="UTF-8"><title>{name} — Resume</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:system-ui;max-width:800px;margin:2rem auto;padding:0 1rem;color:#333;line-height:1.6}}
h1{{font-size:2em;border-bottom:3px solid #2563eb;padding-bottom:.5rem;margin-bottom:.5rem}}
h2{{font-size:1.2em;color:#2563eb;margin-top:1.5rem;border-bottom:1px solid #ddd;padding-bottom:.3rem}}
.contact{{color:#666;margin-bottom:1rem}}
.section{{margin-bottom:1rem}}
.item{{margin-bottom:.8rem}}
.item-header{{display:flex;justify-content:space-between;font-weight:600}}
.item-sub{{color:#666;font-style:italic}}
.date{{color:#888;font-weight:400}}
ul{{padding-left:1.5rem;margin-top:.3rem}}
li{{margin-bottom:.2rem}}
.skills{{display:flex;flex-wrap:wrap;gap:.5rem}}
.skill{{background:#e5e7eb;padding:.3rem .8rem;border-radius:1rem;font-size:.9em}}
a{{color:#2563eb}}
</style></head><body>
<h1>{name}</h1>
<div class="contact">{email} | {phone} | {location}</div>
<div class="section"><h2>Summary</h2><p>{summary}</p></div>
<div class="section"><h2>Skills</h2><div class="skills">{skills}</div></div>
<div class="section"><h2>Experience</h2>{experience}</div>
<div class="section"><h2>Education</h2>{education}</div>
<div class="section"><h2>Projects</h2>{projects}</div>
</body></html>"""

EXP_ITEM = """<div class="item">
<div class="item-header"><span>{title} — {company}</span><span class="date">{dates}</span></div>
<div class="item-sub">{location}</div><ul>{bullets}</ul></div>"""

PROJ_ITEM = """<div class="item"><div class="item-header"><span>{name}</span></div>
<p>{desc} <a href="{url}">{url}</a></p></div>"""

def main():
    p = argparse.ArgumentParser(description=f"ResuMaker v{V}")
    p.add_argument("--json","-j",help="JSON resume file")
    p.add_argument("--output","-o",default="resume.html")
    a = p.parse_args()
    
    if a.json:
        data = json.load(open(a.json))
    else:
        print("Usage: resumaker --json resume.json -o resume.html")
        print("Create a resume.json file with: name, email, phone, location, summary, skills[], experience[], education[], projects[]")
        sys.exit(1)
    
    # Format skills
    skills = "\n".join(f'<span class="skill">{s}</span>' for s in data.get("skills",[]))
    
    # Format experience
    exp = ""
    for e in data.get("experience",[]):
        bullets = "\n".join(f"<li>{b}</li>" for b in e.get("highlights",[]))
        exp += EXP_ITEM.format(
            title=e.get("title",""), company=e.get("company",""),
            dates=e.get("dates",""), location=e.get("location",""),
            bullets=bullets
        )
    
    # Format education
    edu = ""
    for e in data.get("education",[]):
        edu += f'<div class="item"><strong>{e.get("degree","")}</strong> — {e.get("school","")} <span class="date">({e.get("year","")})</span></div>'
    
    # Format projects
    proj = ""
    for pj in data.get("projects",[]):
        proj += PROJ_ITEM.format(name=pj.get("name",""), desc=pj.get("description",""), url=pj.get("url","#"))
    
    html = TEMPLATE.format(
        name=data.get("name",""), email=data.get("email",""), phone=data.get("phone",""),
        location=data.get("location",""), summary=data.get("summary",""),
        skills=skills, experience=exp, education=edu, projects=proj
    )
    
    with open(a.output,"w") as f: f.write(html)
    print(f"  Resume saved: {a.output}")
    print(f"  Open in browser to view")

if __name__=="__main__": main()
