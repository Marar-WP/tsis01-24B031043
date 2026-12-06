from pathlib import Path
import csv,json,html,subprocess,sys,io
import mistune
from weasyprint import HTML
from pptx import Presentation
from pptx.util import Inches,Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image
import cairosvg
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2];d=p/'docs';ev=d/'evidence';di=d/'diagrams';sub=p/'submission'; j=json.loads((p/'submission.json').read_text());
md=mistune.create_markdown(plugins=['table','strikethrough']);esc=html.escape
# Diagrams: image exports matching the editable source models.
dots={ 'sitemap': '''digraph { graph [rankdir=TB, bgcolor="transparent", nodesep=.18, ranksep=.35]; node [shape=box style="rounded,filled" fillcolor="#edf3f1" color="#69877c" fontname="Arial" fontsize=11]; edge [color="#82928a"]; P[label="Personal portfolio" fillcolor="#25483f" fontcolor="white"]; P -> {Intro Education Subjects Activities Projects Plans Contact Privacy}; {rank=same;Intro Education Subjects Activities}; {rank=same;Projects Plans Contact Privacy}; Projects -> "Project links"; Contact -> "GitHub / GitLab"; }''', 'use-case': '''digraph {graph [rankdir=LR bgcolor="transparent" nodesep=.12 ranksep=.35]; node [fontname="Arial" fontsize=11]; edge[color="#82928a"]; Visitor[shape=plaintext label="Visitor"]; subgraph cluster_0 { label="Portfolio"; color="#c8d5cd"; node[shape=ellipse style=filled fillcolor="#edf3f1" color="#69877c"]; Read[label="Read academic content"]; Browse[label="Browse selected projects"]; Lang[label="Switch language"]; Theme[label="Switch theme"]; Nav[label="Navigate sections"]; Links[label="Open professional links"]; } Visitor -> {Read Browse Lang Theme Nav Links};}''', 'component': '''digraph { graph[rankdir=TB bgcolor="transparent" nodesep=.24 ranksep=.35]; node[shape=box style="rounded,filled" fillcolor="#edf3f1" color="#69877c" fontname="Arial" fontsize=11];edge[color="#82928a"]; H[label="InfinityFree HTTPS" fillcolor="#25483f" fontcolor="white"]; I[label="index.html\\nSemantic UI"]; C[label="styles.css\\nResponsive themes"]; A[label="app.js\\nUI state / i18n / link validation"]; P[label="profile.js\\nPublic profile"]; S[label="localStorage\\nLanguage / theme" shape=cylinder]; H -> {I C A P}; I -> {C A}; A -> P; A -> S [dir=both];}'''}
for n,source in dots.items():
 subprocess.run(['dot','-Tpng','-Gdpi=150','-o',str(di/(n+'.png'))],input=source.encode(),check=True)
for n in ['desktop','mobile']:cairosvg.svg2png(url=str(di/f'wireframe-{n}.svg'),write_to=str(di/f'wireframe-{n}.png'))
css='''@page {size:A4; margin:18mm 17mm 18mm; @bottom-left {content:"TSIS #01  /  Software Engineering";font-size:8pt;color:#64756d} @bottom-right {content:counter(page) " / " counter(pages);font-size:8pt;color:#64756d}} body{font-family:DejaVu Sans, sans-serif; font-size:9.3pt;line-height:1.48;color:#22332d} h1{font-size:19pt;color:#25483f;line-height:1.15;margin:0 0 12pt} h2{font-size:12pt;color:#25483f;margin:15pt 0 6pt;break-after:avoid} h3{font-size:10pt;color:#25483f;break-after:avoid} p{margin:0 0 8pt} ul,ol{padding-left:18pt;margin:5pt 0 8pt} li{margin:2pt 0} strong{color:#1d3e35} code{font-family:DejaVu Sans Mono,monospace;font-size:8pt;overflow-wrap:anywhere} pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#edf3f1;padding:8pt;font-size:8pt} table{border-collapse:collapse;width:100%;font-size:8pt;margin:8pt 0;table-layout:fixed} th{background:#25483f;color:white;text-align:left;font-weight:bold} td,th{padding:5pt;border:0.4pt solid #c5d2ca;vertical-align:top;overflow-wrap:anywhere} tr{break-inside:avoid} tr:nth-child(even){background:#f3f6f4} thead{display:table-header-group} .section{break-before:page} .title{font-size:34pt;line-height:1.07;letter-spacing:-1px;color:#25483f;margin:26mm 0 6mm} .eyebrow{letter-spacing:2px;font-size:9pt;color:#64756d} .sub{font-size:15pt;color:#64756d} .rule{height:2px;background:#25483f;margin:10mm 0} .note{background:#edf3f1;padding:10pt;border-left:3px solid #69877c;font-size:9pt} .figure{break-inside:avoid;margin:12pt 0} .figure img{max-width:100%;max-height:155mm;object-fit:contain} .caption{font-size:8pt;color:#64756d;margin-top:3pt} .small{font-size:8pt} .data td{font-size:7.3pt} .data th{font-size:7.4pt} .tight th:first-child,.tight td:first-child{width:13%} .tight th:nth-child(2),.tight td:nth-child(2){width:8%} .tight th:nth-child(3),.tight td:nth-child(3){width:10%} .tight th:nth-child(4),.tight td:nth-child(4){width:49%} .tight th:nth-child(5),.tight td:nth-child(5){width:10%} .tight th:nth-child(6),.tight td:nth-child(6){width:10%} a{color:#25483f;overflow-wrap:anywhere}'''
def page(title,subtitle,content):
 return f'<html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="eyebrow">KBTU / CSCI2208 / TSIS 01</div><div class="title">{esc(title)}</div><p class="sub">{esc(subtitle)}</p><div class="rule"></div><p>Computer Systems &amp; Software · December 2026</p>{content}</body></html>'
def section(x):return '<section class="section">'+x+'</section>'
def fig(file,cap):return f'<div class="figure"><img src="{file.as_uri()}"><div class="caption">{esc(cap)}</div></div>'
def table_csv(path,cols=None,cls='data'):
 rr=list(csv.DictReader(path.open(encoding='utf8'))); cols=cols or list(rr[0]);return '<table class="'+cls+'"><thead><tr>'+''.join(f'<th>{esc(x)}</th>' for x in cols)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{esc(r[x])}</td>' for x in cols)+'</tr>' for r in rr)+'</tbody></table>'
content='<div class="rule"></div><h2>Report map</h2><p>Requirements · content &amp; ethics · design &amp; UML · testing · AI review · deployment · reflection · checkpoints · traceability evidence.</p>'
for filename in ['01_requirements.md','02_content_privacy.md','03_design.md','04_testing.md','05_ai_review.md','06_deployment.md','07_reflection.md','08_checkpoints.md']:
 content+=section(md((d/filename).read_text()))
 if filename=='03_design.md':
  content+=section('<h1>Design diagrams</h1>'+fig(di/'sitemap.png','Figure 1. Site map — all eight required sections.')+fig(di/'use-case.png','Figure 2. Visitor use-case model. Editable PlantUML source is included.')+fig(di/'component.png','Figure 3. Component model.'))
  content+=section('<h1>Low-fidelity wireframes</h1><div style="display:flex;gap:12pt;align-items:flex-start"><div style="width:66%">'+fig(di/'wireframe-desktop.png','Figure 4. Desktop layout.')+'</div><div style="width:31%">'+fig(di/'wireframe-mobile.png','Figure 5. Mobile layout.')+'</div></div>')
 if filename=='06_deployment.md':
  content+=section('<h1>Hosted website evidence</h1>'+fig(ev/'hosted-home.png','Figure 10. Published desktop home page, 6 December 2026.')+'<p>Public address: <a href="https://marat-portfolio.42web.io/">https://marat-portfolio.42web.io/</a></p>')
 if filename=='04_testing.md':
  content+=section('<h1>Local browser evidence</h1>'+fig(ev/'final-desktop.png','Figure 6. Light theme, desktop.')+fig(ev/'final-dark.png','Figure 7. Dark theme, desktop.'))
  content+=section('<h1>Responsive and project evidence</h1><div style="display:flex;gap:12pt;align-items:flex-start"><div style="width:31%">'+fig(ev/'final-mobile.png','Figure 8. 375px mobile viewport, local rendering.')+'</div><div style="width:66%">'+fig(ev/'final-projects.png','Figure 9. Project list, local rendering.')+'</div></div>')
content+=section('<h1>Appendix A — Requirements traceability</h1><p>Working source: docs/requirements.csv. Stable IDs, parent relationships, priority and iteration.</p>'+table_csv(d/'requirements.csv',cls='data tight'))
# include full exact test rows as individual blocks for legibility
r=list(csv.DictReader((d/'tests.csv').open())); t='<h1>Appendix B — Executed test records</h1><p>Working source: docs/tests.csv. Local and hosted observations are identified by category and evidence.</p>'
for row in r:
 t+=f'<h2>{esc(row["test_id"])} / {esc(row["ac_id"])} — {esc(row["category"])} — {esc(row["result"])}</h2><p><strong>Steps:</strong> {esc(row["steps"])}<br><strong>Expected:</strong> {esc(row["expected"])}<br><strong>Actual:</strong> {esc(row["actual"])}<br><strong>Date:</strong> {esc(row["date"])}<br><strong>Evidence:</strong> {esc(row["evidence"])}<br><strong>Fix:</strong> {esc(row["fix"] or "None required by this test")}</p>'
content+=section(t)
HTML(string=page('Engineering portfolio','Development report',content),base_url=str(p)).write_pdf(sub/'01_Report.pdf')
ai='<div class="rule"></div><h2>Evidence method</h2><p>Technical summaries of seven AI-assisted development stages, organized by objective, implementation, findings, changes and verification sources. These records are summaries, not verbatim exchanges.</p>'
for f in sorted((p/'ai').glob('exchange-*.md')):
 raw=f.read_text(); head,body=raw.split('---',2)[1:];ai+=section('<h1>'+esc(f.stem.upper())+'</h1><pre>'+esc(head.strip())+'</pre>'+md(body))
ai_html=page('AI evidence','Technical workflow and review summaries',ai).replace('</style>', '.section {break-before:page;margin-top:0} .section:first-of-type {break-before:page} .section h1 {break-after:avoid} </style>'); HTML(string=ai_html,base_url=str(p)).write_pdf(sub/'03_AI_Evidence.pdf')
# PPTX, restrained visual report; real local screenshots only.
prs=Presentation();prs.slide_width=Inches(13.333);prs.slide_height=Inches(7.5);blank=prs.slide_layouts[6]
BG='F5F6F2';INK='21382F';MUT='62736A';ACC='A74223';WHITE='FFFFFF'
def col(h):return RGBColor.from_string(h)
def shape(sl,x,y,w,h,fill,stroke=None):
 s=sl.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(x),Inches(y),Inches(w),Inches(h));s.fill.solid();s.fill.fore_color.rgb=col(fill);s.line.fill.background() if not stroke else None
 if stroke:s.line.color.rgb=col(stroke)
 return s
def txt(sl,x,y,w,h,text,size=20,bold=False,color=INK):
 s=sl.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h));tf=s.text_frame;tf.clear();tf.word_wrap=True;tf.margin_left=tf.margin_right=Inches(0);tf.margin_top=tf.margin_bottom=Inches(0)
 for i,line in enumerate(text.split('\n')):
  pa=tf.paragraphs[0] if i==0 else tf.add_paragraph();pa.text=line;pa.font.name='Arial';pa.font.size=Pt(size);pa.font.bold=bold;pa.font.color.rgb=col(color);pa.space_after=Pt(6)
 return s
def base(n,k,title,subtitle=None):
 sl=prs.slides.add_slide(blank);sl.background.fill.solid();sl.background.fill.fore_color.rgb=col(BG);shape(sl,0,0,.18,7.5,INK);txt(sl,.65,.34,11.8,.3,f'TSIS 01  /  {k.upper()}',12,True,MUT);txt(sl,.65,.86,12,1,title,33,True)
 if subtitle:txt(sl,.67,1.75,12,.6,subtitle,16,False,MUT)
 txt(sl,.68,7.05,10,.25,'KBTU  ·  CSCI2208',10,False,MUT);txt(sl,12.05,7.05,.65,.25,f'{n:02}',10,True,MUT);return sl
def pic(sl,path,x,y,w,h):
 im=Image.open(path);r=im.width/im.height; ww=min(w,h*r);hh=ww/r;sl.shapes.add_picture(str(path),Inches(x+(w-ww)/2),Inches(y+(h-hh)/2),Inches(ww),Inches(hh))
def block(sl,x,y,w,h,title,body):
 shape(sl,x,y,w,h,WHITE);txt(sl,x+.22,y+.18,w-.44,.46,title,18,True);txt(sl,x+.22,y+.83,w-.44,h-.95,body,15,False,MUT)
s=base(1,'Portfolio','Personal engineering portfolio','Vibe-coded website · Requirements, design, implementation and verification');pic(s,ev/'final-desktop.png',.7,2.25,8.5,4.45);txt(s,9.45,2.6,3.1,.6,'Personal portfolio',25,True);txt(s,9.45,3.35,3.1,1.6,'Computer Systems & Software\nThird year · KBTU\nDecember 2026',18,False,MUT);txt(s,9.45,5.38,3.1,.8,'TSIS #01',14,True,ACC)
s=base(2,'Requirements','What the site must deliver','Audience: instructors, classmates and potential internship reviewers.');
for i,(a,b) in enumerate([('8 functional requirements','Eight content sections, navigation, language, theme and safe links.'),('7 non-functional requirements','Responsive, accessible, private, secure and maintainable.'),('8 stories + acceptance criteria','Each AC linked to at least one executed local test.')]):block(s,.7+i*4.2,2.55,4.0,3.65,a,b)
s=base(3,'Development','From prototype to personal portfolio','Prototype, interface refinement and verification.');
for i,(name,file) in enumerate([('01  First prototype','desktop-initial.png'),('02  Theme & redesign','editorial-light.png'),('03  Final direction','final-desktop.png')]):
 x=.7+i*4.2;pic(s,ev/file,x,2.55,4,2.6);txt(s,x,5.3,4,.4,name,17,True);txt(s,x,5.9,4,.8,['Trilingual foundation','Broader content and visual revisions','Side navigation and personal monogram'][i],14,False,MUT)
s=base(4,'Design','Simple, maintainable architecture','Four static source files; no server-side authentication or database.');pic(s,di/'component.png',.7,2.28,6.8,4.5);block(s,7.8,2.55,4.7,1.85,'Static design','Low deployment complexity; manual state maintenance.');block(s,7.8,4.63,4.7,1.85,'Local dictionaries','Deterministic translation; review every language key.')
s=base(5,'Features','Selected coursework','Five academic projects across software and computing.');pic(s,ev/'final-projects.png',.7,2.35,6.4,4.4);txt(s,7.38,2.55,5.2,3.9,'01  Airline Booking System\n02  Smart Campus\n03  DevOps Infrastructure Labs\n04  Java OOP practice\n05  Heart Disease Classification proposal',21,True);txt(s,7.38,6.22,5.2,.4,'',13,False,ACC)
s=base(6,'Experience','Responsive, trilingual and accessible','English · Russian · Kazakh / light and dark modes.');pic(s,ev/'final-mobile.png',.7,2.35,3.0,4.5);pic(s,ev/'final-dark.png',3.9,2.35,8.3,4.5)
s=base(7,'Verification','16/16 local test records passed','24 viewport × language × theme combinations within the suite.');txt(s,.75,2.5,4.0,1.4,'16 / 16',59,True);txt(s,.8,4,4.1,2.2,'Required markers, language state, theme controls, anchors, basic accessibility, safe links, no runtime errors.',19,False,MUT);block(s,5.0,2.55,7.5,1.65,'What was tested','Chromium document injection using actual release source.');block(s,5.0,4.47,7.5,1.9,'What remains','Hosted desktop: rendered. Detailed hosted checks and independent user test remain.');
s=base(8,'AI & ethics','Technical review and decisions','Accepted, corrected and rejected suggestions documented with evidence.');block(s,.7,2.5,4,3.9,'Accepted','Static architecture\nTheme switching\nStructured project descriptions');block(s,4.9,2.5,4,3.9,'Corrected','Academic topic hierarchy\nUntranslated labels\nAccessible link names');block(s,9.1,2.5,3.5,3.9,'Rejected','Earlier layout direction');
s=base(9,'Launch','Release and submission','Static hosting and release metadata.');block(s,.7,2.45,5.9,3.7,'Launch checklist','Published on InfinityFree.\nmarat-portfolio.42web.io\nDesktop home page rendered.\nIndependent user feedback pending.');block(s,6.8,2.45,5.8,3.7,'Submission checklist','Public GitHub repository.\nCommit submission.json before tag v1.0.\nPush tag and get full SHA.\nSubmit Microsoft Forms.');
s=base(10,'Reflection','What changed, and what comes next','A working site is only part of the engineering process.');txt(s,.8,2.65,11.8,2.8,'The portfolio evolved through prototype development, content organization, interface refinement and verification. The final architecture supports multilingual content, responsive layouts and maintainable source files.',30,True);txt(s,.8,5.25,11.8,1.2,'Next: detailed hosted checks, user testing, browser compatibility and ongoing content updates.',20,False,MUT)
from datetime import datetime
prs.core_properties.author = ''
prs.core_properties.last_modified_by = ''
prs.core_properties.comments = ''
prs.core_properties.created = datetime(2000,1,1)
prs.core_properties.modified = datetime(2000,1,1)
prs.save(sub/'05_presentation.pptx')
print('Generated',[(x.name,x.stat().st_size) for x in sub.iterdir()])
