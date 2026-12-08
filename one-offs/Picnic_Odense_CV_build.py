import sys, html
from pathlib import Path
out = Path(sys.argv[1])
NAME="RAHUL RAWAT"
TAG="Data Science Master's Student • Forecasting, Data Pipelines and Operations Insight"
CONTACT=["Mannheim, Germany","015563603340","rahulrawat2r@gmail.com","linkedin.com/in/rahulrawat2r","github.com/rahulrawat20022002"]
STATUS="M.Sc. Data Science and Analytics, GPA 1.9 · Enrolled through April 2027 · Full time from April 2027 · Student visa with work permit"
VP=("I build the solution end to end instead of stopping at the slide. As a Picnic Shopper I see the order flow from the hub floor every day, "
    "and as a data scientist I have built forecasts and data pipelines that hold up on messy real data. I want to bring both views to Picnic's analytics teams.")
GLANCE=[("Demand forecasting for Logistics","Built a lake water quality forecast at eRay GmbH and fixed its false predictions; R² 0.86","Forecasts the hub can plan on"),
("Python and SQL data work","Cloud pipeline over 128 thousand records with BigQuery, dbt and Airflow, refreshing every 15 minutes","Fast, reliable data for decisions"),
("Knowing how the operation runs","Current Picnic Shopper: order picking, quality checks, stock alerts and shelf slotting","Analysis grounded in the real hub floor")]
EXP=[("Shopper","Dec 2025 to Present","Picnic",[
 "Manage the order flow in the Picnic hub, picking customer items from the shelves into the picking cart.",
 "Check the quality of every item and handle it safely before it goes into a customer order.",
 "Raise stock alerts and slot shelves so items stay in the right place and ready for the next picks."]),
("Data Scientist","Oct 2025 to Mar 2026","eRay GmbH · with SRH University Heidelberg",[
 "Built a forecasting pipeline for 4 lake water quality indicators: chlorophyll a, turbidity, pH and dissolved oxygen.",
 "Traced false predictions back to unrealistic sensor values and set ecological limits, for example pH 7.0 to 9.0 instead of 0 to 14.",
 "Compared 6 models and chose CatBoost, reaching R² 0.86 on dissolved oxygen and 0.81 on pH."]),
("Junior Associate Software Developer","Aug 2023 to Aug 2024","SS Engineers and Contractors · India",[
 "Built React components for internal dashboards and employee portals and moved about 8 client screens from AngularJS to React with no production incidents."]),
("Front End Developer Intern","Feb 2023 to Jul 2023","SS Engineers and Contractors · India",[
 "Shipped charts, filters and profile pages under senior code review and wrote tests for my own code."])]
STORY=[("CONTEXT","1F4E5F","In a 6 month project with eRay GmbH and SRH Heidelberg, I built a model to forecast lake water quality. The model kept giving false predictions, such as impossible pH values and summer spikes that never happened in the lake."),
("ACTION","E06C5A","Instead of only tuning the model, I dug into the water chemistry with the project team to find the cause. I set realistic limits for the lake, removed 5 unreliable sensors, filled data gaps, and tested 6 models before choosing CatBoost."),
("RESULT","E8B93A","The forecasts became realistic and stood up to checking: R² 0.86 on dissolved oxygen and 0.81 on pH, with the false summer spikes gone."),
("EMPLOYER VALUE","2B3A42","I adapt quickly to an unfamiliar field, work with a team to find the real cause of a problem, and turn ideas into working systems that hold up on real data.")]
PROJ=[("Real Time Flight Tracking Data Pipeline",[
 "Joined live aircraft positions with airport, aircraft and weather data across 4 sources into a clean table of more than 128 thousand records, using Python, PySpark, BigQuery and dbt.",
 "Automated refresh every 15 minutes with Apache Airflow and found in Tableau that air traffic drops 4.4 times in heavy rain."]),
("CreditIQ, Fair Credit Decision Tool",[
 "Cut false rejections of good applicants from 44 percent to 16.7 percent while accuracy held at 75 percent, and raised the fairness ratio from 0.79 to 0.88.",
 "Delivered a Streamlit decision tool for a finance manager with plain language explanations."])]
EDU=[("M.Sc. Data Science and Analytics","Apr 2025 to Present","SRH University of Applied Sciences Heidelberg · GPA 1.9"),
("Bachelor of Technology in Computer Science","2019 to 2023","GL Bajaj Institute of Technology and Management · CGPA 7.3 of 10")]
SKILLS=[("Data and Analytics","Python, SQL, PySpark, BigQuery, dbt, scikit learn, CatBoost, Prophet"),
("Pipelines and Cloud","Apache Airflow, GCP, AWS, Docker, Git"),
("Dashboards","Tableau, Looker Studio, Streamlit, Power BI"),
("Certificates","Google Data Analytics Foundations, 2025 · SAS Visual Business Analytics Using SAS Viya, 2025 · AWS Academy Cloud Foundations, 2025"),
("Achievement","USAII Global AI Hackathon 2026, Finalist at Graduate Level"),
("Languages","English: fluent · German: B1, in progress")]

e=html.escape
def jobs_html():
    s=""
    for i,(t,d,o,bs) in enumerate(EXP):
        if i==2: s+='<div class="keep">'
        s+=f'<div class="job"><div class="jt"><span>{e(t)}</span><span>{e(d)}</span></div><div class="co">{e(o)}</div><ul>'+"".join(f"<li>{e(b)}</li>" for b in bs)+"</ul></div>"
    return s+"</div>"
H=f'''<html><head><meta charset="utf-8"><style>
@page{{size:A4;margin:13mm 14mm}}
body{{font-family:Helvetica,Arial,sans-serif;color:#000;font-size:9.6pt;line-height:1.35}}
.hdr{{display:flex;justify-content:space-between}}
h1{{margin:0;font-size:21pt;letter-spacing:1px}} .tag{{font-weight:bold;font-style:italic;font-size:9.6pt;margin-top:3px}}
.ct{{text-align:right;font-size:8.8pt;font-weight:bold;white-space:nowrap;padding-left:12px}}
.status{{font-style:italic;font-size:8.6pt;margin:5px 0 0}}
.vp{{border:1px solid #999;padding:7px 11px;margin-top:8px}} .vp b{{font-size:8pt;letter-spacing:.5px}}
h2{{font-size:11pt;letter-spacing:.5px;border-bottom:1px solid #000;padding-bottom:2px;margin:11px 0 5px;page-break-after:avoid}}
table{{width:100%;border-collapse:collapse;page-break-inside:avoid}}
.g th{{border:1px solid #999;padding:4px;font-size:8.6pt}} .g td{{border:1px solid #999;padding:5px 7px;text-align:center;font-size:8.6pt}}
.job{{margin-top:5px;page-break-inside:avoid}} .keep{{page-break-inside:avoid}}
.jt{{display:flex;justify-content:space-between;font-weight:bold}} .co{{font-style:italic}}
ul{{margin:2px 0 3px 16px;padding:0}} li{{margin-bottom:1px}}
.s td{{padding:7px 9px;vertical-align:middle;font-size:9pt}} .lab{{width:28%;color:#fff;font-weight:bold;text-align:center}}
.two td{{vertical-align:top;padding:2px 6px 2px 0;font-size:9pt}} .k{{font-weight:bold;width:24%}}
</style></head><body>
<div class="hdr"><div><h1>{NAME}</h1><div class="tag">{e(TAG)}</div></div><div class="ct">{"<br>".join(map(e,CONTACT))}</div></div>
<p class="status">{e(STATUS)}</p>
<div class="vp"><b>VALUE PROPOSITION</b><br>{e(VP)}</div>
<h2>EVIDENCE AT A GLANCE</h2><table class="g"><tr><th>EMPLOYER NEED</th><th>MY EVIDENCE</th><th>LIKELY VALUE</th></tr>
{"".join("<tr>"+"".join(f"<td>{e(x)}</td>" for x in r)+"</tr>" for r in GLANCE)}</table>
<h2>RELEVANT EXPERIENCE</h2>{jobs_html()}
<h2>SELECTED EVIDENCE STORY</h2><table class="s">{"".join(f'<tr><td class="lab" style="background:#{c}">{l}</td><td>{e(t)}</td></tr>' for l,c,t in STORY)}</table>
<h2>SELECTED PROJECTS</h2>{"".join(f'<div class="job"><div class="jt"><span>{e(t)}</span></div><ul>'+"".join(f"<li>{e(b)}</li>" for b in bs)+"</ul></div>" for t,bs in PROJ)}
<h2>EDUCATION</h2>{"".join(f'<div class="job"><div class="jt"><span>{e(t)}</span><span>{e(d)}</span></div><div class="co">{e(o)}</div></div>' for t,d,o in EDU)}
<h2>SKILLS, CERTIFICATES AND LANGUAGES</h2><table class="two">{"".join(f'<tr><td class="k">{e(a)}</td><td>{e(b)}</td></tr>' for a,b in SKILLS)}</table>
</body></html>'''
(out/"CV_Rahul_Rawat_Odense.html").write_text(H,encoding="utf-8")
import weasyprint; weasyprint.HTML(string=H).write_pdf(str(out/"CV_Rahul_Rawat_Odense.pdf"))

# Word
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH as A
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT as V
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
d=Document()
for s_ in d.sections: s_.top_margin=s_.bottom_margin=Cm(1.3); s_.left_margin=s_.right_margin=Cm(1.4)
st=d.styles['Normal']; st.font.name='Arial'; st.font.size=Pt(9.5); st.paragraph_format.space_after=Pt(1)
def run(p,t,b=False,i=False,col=None,sz=None):
    r=p.add_run(t); r.bold=b; r.italic=i
    if col: r.font.color.rgb=RGBColor.from_string(col)
    if sz: r.font.size=Pt(sz)
def shade(c,h):
    pr=c._tc.get_or_add_tcPr(); x=OxmlElement('w:shd'); x.set(qn('w:val'),'clear'); x.set(qn('w:fill'),h); pr.append(x)
def widths(t,ws):
    t.autofit=False
    for i,w in enumerate(ws): t.columns[i].width=Cm(w)
    for r in t.rows:
        for c,w in zip(r.cells,ws): c.width=Cm(w)
def h2(t):
    p=d.add_paragraph(); p.paragraph_format.space_before=Pt(8); p.paragraph_format.space_after=Pt(3); p.paragraph_format.keep_with_next=True
    run(p,t,b=True,sz=11)
    pPr=p._p.get_or_add_pPr(); bd=OxmlElement('w:pBdr'); b=OxmlElement('w:bottom')
    for k,v in (('val','single'),('sz','6'),('space','1'),('color','000000')): b.set(qn('w:'+k),v)
    bd.append(b); pPr.append(bd)
def head(t,dt,org,keep=False):
    tb=d.add_table(rows=1,cols=2); a,b=tb.rows[0].cells; widths(tb,[13,5.2])
    run(a.paragraphs[0],t,b=True); bp=b.paragraphs[0]; bp.alignment=A.RIGHT; run(bp,dt,b=True)
    if org:
        p=d.add_paragraph(); run(p,org,i=True); p.paragraph_format.keep_with_next=True
def bl(bs,keep=False):
    for x in bs:
        p=d.add_paragraph(x,style='List Bullet'); p.paragraph_format.keep_with_next=keep
t=d.add_table(rows=1,cols=2); l,r=t.rows[0].cells; widths(t,[11,7.2])
run(l.paragraphs[0],NAME,b=True,sz=20); run(l.add_paragraph(),TAG,b=True,i=True,sz=9.5)
rp=r.paragraphs[0]; rp.alignment=A.RIGHT; run(rp,"\n".join(CONTACT),b=True,sz=8.5)
run(d.add_paragraph(),STATUS,i=True,sz=8.5)
v=d.add_table(rows=1,cols=1); v.style='Table Grid'; c=v.rows[0].cells[0]
run(c.paragraphs[0],'VALUE PROPOSITION',b=True,sz=8); c.add_paragraph(VP)
h2('EVIDENCE AT A GLANCE')
g=d.add_table(rows=1,cols=3); g.style='Table Grid'
for i,x in enumerate(['EMPLOYER NEED','MY EVIDENCE','LIKELY VALUE']):
    p=g.rows[0].cells[i].paragraphs[0]; p.alignment=A.CENTER; run(p,x,b=True,sz=8.5)
for row in GLANCE:
    cs=g.add_row().cells
    for i,x in enumerate(row): p=cs[i].paragraphs[0]; p.alignment=A.CENTER; run(p,x,sz=8.5)
widths(g,[5,8,5.2])
h2('RELEVANT EXPERIENCE')
for i,(tt,dt,o,bs) in enumerate(EXP):
    head(tt,dt,o); bl(bs,keep=(i==2))
h2('SELECTED EVIDENCE STORY')
s=d.add_table(rows=0,cols=2)
for lab,col,txt in STORY:
    a,b=s.add_row().cells; shade(a,col); a.vertical_alignment=b.vertical_alignment=V.CENTER
    p=a.paragraphs[0]; p.alignment=A.CENTER; run(p,lab,b=True,col='FFFFFF'); run(b.paragraphs[0],txt,sz=9)
widths(s,[4.5,13.7])
h2('SELECTED PROJECTS')
for tt,bs in PROJ: head(tt,"",None); bl(bs)
h2('EDUCATION')
for tt,dt,o in EDU: head(tt,dt,o)
h2('SKILLS, CERTIFICATES AND LANGUAGES')
k=d.add_table(rows=0,cols=2)
for a_,b_ in SKILLS:
    a,b=k.add_row().cells; run(a.paragraphs[0],a_,b=True); run(b.paragraphs[0],b_)
widths(k,[4,14.2])
d.save(str(out/"CV_Rahul_Rawat_Odense.docx"))
print("built")
