"""Builds Northbeach GRC Workbook.xlsx from data.py. Formulas follow the course spec exactly."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import data as d
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.chart import BarChart, Reference
from openpyxl.chart.label import DataLabelList

OUT = sys.argv[1] if len(sys.argv) > 1 else "../Northbeach GRC Workbook.xlsx"
F = "Arial"
HDR = PatternFill("solid", fgColor="1F3864"); HF = Font(name=F, size=10, bold=True, color="FFFFFF")
BASE = Font(name=F, size=10); BOLD = Font(name=F, size=10, bold=True)
TITLE = Font(name=F, size=14, bold=True, color="1F3864")
thin = Side(style="thin", color="BFBFBF"); BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical="top")
COL = {"Low":"C6EFCE","Medium":"FFEB9C","High":"F4B183","Critical":"FF7C80"}
DATEF = "yyyy-mm-dd"

wb = Workbook(); wb.remove(wb.active)

def sheet(name, headers, rows, widths, datecols=(), pctcols=(), freeze="B2"):
    ws = wb.create_sheet(name)
    for c, h in enumerate(headers, 1):
        x = ws.cell(1, c, h); x.font = HF; x.fill = HDR; x.alignment = Alignment(wrap_text=True, vertical="center"); x.border = BORDER
    for r, row in enumerate(rows, 2):
        for c, v in enumerate(row, 1):
            x = ws.cell(r, c, v); x.font = BASE; x.alignment = WRAP; x.border = BORDER
            if c in datecols: x.number_format = DATEF
            if c in pctcols: x.number_format = "0.0%"
    for i, w in enumerate(widths, 1): ws.column_dimensions[L(i)].width = w
    ws.row_dimensions[1].height = 32
    if freeze: ws.freeze_panes = freeze
    ws.auto_filter.ref = f"A1:{L(len(headers))}{max(len(rows)+1,2)}"
    return ws

def dv(ws, rng, formula):
    v = DataValidation(type="list", formula1=formula, allow_blank=True); v.error = "Pick a value from the list"; ws.add_data_validation(v); v.add(rng)

def level_cf(ws, rng):
    for k, c in COL.items():
        ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=[f'"{k}"'], fill=PatternFill("solid", bgColor=c, fgColor=c)))

def rag_cf(ws, rng, good, mid, bad):
    for vals, c in ((good,"C6EFCE"),(mid,"FFEB9C"),(bad,"F4B183")):
        for v in vals:
            ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=[f'"{v}"'], fill=PatternFill("solid", bgColor=c, fgColor=c)))

# ---------- README ----------
ws = wb.create_sheet("README")
ws["A1"] = "Northbeach GRC Workbook"; ws["A1"].font = TITLE
info = [("Purpose","One linked GRC workbook for a FICTIONAL company (Northbeach Family Clinic): risk register, control assessment, NIST CSF 2.0 gap analysis, vendor risk, policies, compliance mapping, corrective actions and dashboard."),
 ("Author","[Your name]"),("Built","2026-12-16 (data as at 2026-12-14)"),
 ("Fictional","Northbeach Family Clinic does not exist. All evidence is simulated or illustrative and labelled so. Do not enter real personal or company data."),
 ("Law chosen","Australia: Privacy Act 1988 (Cth), APPs and the Notifiable Data Breaches scheme (Part IIIC). See Company Profile (F16)."),
 ("How IDs link","RISK-### <-> CTRL-### <-> GAP-### <-> CAP-###; VND-### on risks and the vendor tabs; POL-### on the Policy Register; EVD-### on controls; AUD-### on audits. See ID Key."),
 ("Adding rows","Formulas are filled down on existing rows only. When you add a record, copy the formula cells from the row above."),
 ("Residual risk","Residual = expected score after the planned CAPs are verified (see assumption A11). Control ratings show today's real position."),
 ("Compliance %","Compliance Mapping covers only the controls mapped here (54 pairs), not whole frameworks. Strict % counts Compliant only; weighted % counts Partially Compliant as half.")]
for i, (a, b) in enumerate(info, 3):
    ws.cell(i,1,a).font = BOLD; ws.cell(i,2,b).font = BASE; ws.cell(i,2).alignment = WRAP
r = len(info) + 5
ws.cell(r,1,"Tab").font = BOLD; ws.cell(r,2,"What it holds").font = BOLD
tabs = [("Company Profile","Scenario facts F01-F16 and my assumptions A1-A11"),("Lists","Dropdown values and the vendor decision matrix"),("ID Key","ID formats"),
 ("Risk Register","17 risks with inherent and residual scoring"),("Heat Map","5x5 count grid and level counts"),("Control Assessment","12 controls: design, operation, findings"),
 ("Evidence Index","EVD-001 to EVD-012"),("Gap Analysis","26 NIST CSF 2.0 requirements: current, target, gap, priority"),("Gap Summary","Average maturity by CSF function"),
 ("Vendor Register","6 vendors, tiers, decisions"),("Vendor Assessment","10-question scoring for VND-001, 002, 003"),("Policy Register","POL-001 to 008, STD-001, PRO-001"),
 ("Compliance Mapping","54 control-to-requirement pairs across 4 frameworks"),("Coverage Summary","Compliance % by framework"),("Audit Plan","AUD-001 mock audit of CTRL-002"),
 ("CAP Tracker","16 corrective actions"),("Dashboard","Headline numbers and charts"),("Integrity Checks","8 tests that must return 0")]
for i, (a, b) in enumerate(tabs, r+1):
    ws.cell(i,1,a).font = BASE; ws.cell(i,2,b).font = BASE
ws.column_dimensions["A"].width = 22; ws.column_dimensions["B"].width = 120

# ---------- Company Profile ----------
rows = [(a,b) for a,b in d.FACTS]
ws = sheet("Company Profile", ["ID","Fact (scenario - the only things known)"], rows, [8,130], freeze="A2")
n = len(rows) + 3
ws.cell(n,1,"ID").font = HF; ws.cell(n,1).fill = HDR; ws.cell(n,2,"Assumption (mine, labelled as assumptions)").font = HF; ws.cell(n,2).fill = HDR
for i,(a,b) in enumerate(d.ASSUMPTIONS, n+1):
    ws.cell(i,1,a).font = BASE; ws.cell(i,2,b).font = BASE; ws.cell(i,2).alignment = WRAP

# ---------- Lists ----------
methods = sorted({c[7] for c in d.CONTROLS} | {"Interview","Examine","Observe","Test"})
cols = {
 "Likelihood (1-5)":[1,2,3,4,5],"Impact (1-5)":[1,2,3,4,5],"Response":["Accept","Avoid","Mitigate","Transfer"],"Status":["Open","In Progress","Closed"],
 "Category":["Security","Operational","Financial","Compliance","Technical","Third-Party"],
 "Implementation status":["Implemented","Partially Implemented","Not Implemented","Not Applicable"],
 "Effectiveness":["Effective","Partially Effective","Not Effective","Not Tested"],
 "Tier|Rating":[f"{t}|{r}" for t,r,_ in d.MATRIX],"Decision":[x for *_,x in d.MATRIX],
 "Assessment method":methods,"Vendor response":["Yes","Partial","No","N/A"],
 "CAP status":["Open","In Progress","Delayed","Completed, Pending Verification","Closed"],
 "Severity":["Critical","High","Medium","Low"],
 "CAP source type":["Control assessment","Gap analysis","Risk treatment","Vendor assessment","Audit","Incident or near miss","Management review"],
 "Policy type":["Policy","Standard","Procedure"],"Policy status":["Planned","Draft","Approved","Retired"],
 "Nature":["Administrative","Technical","Physical"],"Function":["Preventive","Detective","Corrective"],
 "Maturity (0-4)":[0,1,2,3,4],"Compliance status":["Compliant","Partially Compliant","Non-Compliant","Not Assessed"]}
ws = wb.create_sheet("Lists"); LC = {}
for c,(h,vals) in enumerate(cols.items(),1):
    x = ws.cell(1,c,h); x.font = HF; x.fill = HDR; ws.column_dimensions[L(c)].width = 24; LC[h] = L(c)
    for r,v in enumerate(vals,2): ws.cell(r,c,v).font = BASE
ws.freeze_panes = "A2"
def LR(h): 
    c = LC[h]; return f"=Lists!${c}$2:${c}${len(cols[h])+1}"
assert LC["Tier|Rating"] == "H" and LC["Decision"] == "I"

# ---------- ID Key ----------
sheet("ID Key", ["Record","Format","Example","Used in"], [
 ("Risk","RISK-###","RISK-003","Risk Register"),("Control","CTRL-###","CTRL-002","Control Assessment"),("Gap","GAP-###","GAP-017","Gap Analysis"),
 ("Vendor","VND-###","VND-003","Vendor Register, Vendor Assessment"),("Policy / Standard / Procedure","POL-### / STD-### / PRO-###","POL-003","Policy Register"),
 ("Evidence","EVD-###","EVD-003","Evidence Index"),("Audit","AUD-###","AUD-001","Audit Plan"),("Corrective action","CAP-###","CAP-001","CAP Tracker"),
 ("Risk acceptance (my addition)","RA-###","RA-001","Docs/risk-acceptance-RA-001.md")], [30,28,14,40], freeze="A2")

# ---------- Risk Register ----------
H = ["Risk ID","Date identified","Risk statement","Category","Asset or process","Root cause","Likelihood","Impact","Inherent score","Inherent level","Existing controls","Control IDs","Response","Mitigation action","Owner","Target date","Status","Residual likelihood","Residual impact","Residual score","Residual level","Vendor ID","Last reviewed","CAP ID","Check","CIA property affected"]
rows = []
for r in d.RISKS:
    (i,st,cat,prop,asset,root,Li,Im,exist,ctrls,resp,act,own,tg,stat,rL,rI,vend,cap) = r
    rows.append([i,d.IDENT,st,cat,asset,root,Li,Im,None,None,exist,ctrls,resp,act,own,tg,stat,rL,rI,None,None,vend,d.OPENED,cap,None,prop])
ws = sheet("Risk Register", H, rows, [10,12,60,13,26,32,10,9,9,10,24,18,11,40,16,12,12,10,10,9,10,10,12,16,9,22], datecols=(2,16,23))
for r in range(2, len(rows)+2):
    ws[f"I{r}"] = f'=IF(AND(G{r}<>"",H{r}<>""),G{r}*H{r},"")'
    ws[f"J{r}"] = f'=IF(I{r}="","",IF(I{r}>=20,"Critical",IF(I{r}>=10,"High",IF(I{r}>=5,"Medium","Low"))))'
    ws[f"T{r}"] = f'=IF(AND(R{r}<>"",S{r}<>""),R{r}*S{r},"")'
    ws[f"U{r}"] = f'=IF(T{r}="","",IF(T{r}>=20,"Critical",IF(T{r}>=10,"High",IF(T{r}>=5,"Medium","Low"))))'
    ws[f"Y{r}"] = f'=IF(AND(T{r}<>"",I{r}<>"",T{r}>I{r}),"CHECK","")'
    for c in "IJTUY": ws[f"{c}{r}"].font = BASE; ws[f"{c}{r}"].border = BORDER; ws[f"{c}{r}"].alignment = WRAP
dv(ws,"D2:D200",LR("Category")); dv(ws,"G2:H200",LR("Likelihood (1-5)")); dv(ws,"M2:M200",LR("Response")); dv(ws,"Q2:Q200",LR("Status")); dv(ws,"R2:S200",LR("Impact (1-5)"))
level_cf(ws,"J2:J200"); level_cf(ws,"U2:U200")
ws.freeze_panes = "B2"
NR = len(rows)+1

# ---------- Heat Map ----------
ws = wb.create_sheet("Heat Map")
ws["A1"] = "Inherent risk heat map (count of risks)"; ws["A1"].font = TITLE
ws["A2"] = "Rows: likelihood 5 (top) to 1. Columns: impact 1 to 5. Shading shows the rating band of likelihood x impact."; ws["A2"].font = BASE
ws["A4"] = "L \\ I"; ws["A4"].font = BOLD
for j in range(5): ws.cell(4,2+j,j+1).font = BOLD; ws.cell(4,2+j).alignment = Alignment(horizontal="center")
for i,lk in enumerate([5,4,3,2,1]):
    ws.cell(5+i,1,lk).font = BOLD
    for j in range(5):
        c = ws.cell(5+i,2+j); c.value = f"=COUNTIFS('Risk Register'!$G$2:$G$200,$A{5+i},'Risk Register'!$H$2:$H$200,{L(2+j)}$4)"
        sc = lk*(j+1); c.fill = PatternFill("solid", fgColor=COL[d.level(sc)]); c.font = BASE; c.alignment = Alignment(horizontal="center"); c.border = BORDER
        ws.row_dimensions[5+i].height = 24
ws["A11"] = "Count by level"; ws["A11"].font = BOLD
ws["B11"] = "Inherent"; ws["C11"] = "Residual"; ws["B11"].font = BOLD; ws["C11"].font = BOLD
for i,lv in enumerate(["Low","Medium","High","Critical"],12):
    ws.cell(i,1,lv).font = BASE
    ws.cell(i,2,f"=COUNTIF('Risk Register'!$J$2:$J$200,A{i})").font = BASE
    ws.cell(i,3,f"=COUNTIF('Risk Register'!$U$2:$U$200,A{i})").font = BASE
    ws.cell(i,1).fill = PatternFill("solid", fgColor=COL[lv])
for c in "ABCDEF": ws.column_dimensions[c].width = 12

# ---------- Control Assessment ----------
H = ["Control ID","Control description","Nature","Function","Owner","Related risk IDs","Framework reference (NIST CSF 2.0)","Assessment method","Assessment date","Assessor","Sample size and population","Implementation status","Effectiveness","Finding","Evidence IDs","Remediation required","CAP ID","Next assessment date"]
rows = [[c[0],c[1],c[2],c[3],c[4],c[5],c[6],c[7],d.ASSESSED,"GRC analyst (learner)",c[8],c[9],c[10],c[11],c[12],None,d.CONTROL_CAP[c[0]],None] for c in d.CONTROLS]
ws = sheet("Control Assessment", H, rows, [10,38,13,11,15,18,18,22,12,16,30,18,16,48,14,12,10,14], datecols=(9,18))
for r in range(2,len(rows)+2):
    ws[f"P{r}"] = f'=IF(L{r}="Not Applicable","No",IF(OR(L{r}<>"Implemented",M{r}<>"Effective"),"Yes","No"))'
    ws[f"R{r}"] = f'=IF(I{r}="","",EDATE(I{r},IF(M{r}="Effective",12,6)))'
    for c in "PR": ws[f"{c}{r}"].font = BASE; ws[f"{c}{r}"].border = BORDER
    ws[f"R{r}"].number_format = DATEF
dv(ws,"C2:C100",LR("Nature")); dv(ws,"D2:D100",LR("Function")); dv(ws,"H2:H100",LR("Assessment method")); dv(ws,"L2:L100",LR("Implementation status")); dv(ws,"M2:M100",LR("Effectiveness"))
rag_cf(ws,"L2:L100",["Implemented"],["Partially Implemented"],["Not Implemented"])
rag_cf(ws,"M2:M100",["Effective"],["Partially Effective","Not Tested"],["Not Effective"])
ws["T1"] = "Summary"; ws["T1"].font = BOLD; ws["U1"] = "Count"; ws["U1"].font = BOLD
for i,v in enumerate(["Effective","Partially Effective","Not Effective","Not Tested"],2):
    ws.cell(i,20,v).font = BASE; ws.cell(i,21,f"=COUNTIF('Control Assessment'!M2:M100,\"{v}\")").font = BASE
for i,v in enumerate(["Implemented","Partially Implemented","Not Implemented"],7):
    ws.cell(i,20,v).font = BASE; ws.cell(i,21,f"=COUNTIF('Control Assessment'!L2:L100,\"{v}\")").font = BASE
ws.column_dimensions["T"].width = 24

# ---------- Evidence Index ----------
H = ["Evidence ID","Description","Source system","Date collected","Collected by","File name","Control ID","Type (simulated or requested)"]
sheet("Evidence Index", H, [list(e) for e in d.EVIDENCE], [11,70,34,13,14,34,18,30], datecols=(4,))

# ---------- Gap Analysis ----------
H = ["Gap ID","Function","Subcategory ID","Requirement (my words)","Current state and evidence","Current maturity (0-4)","Target maturity (0-4)","Gap","Priority","Related risk ID","Related control ID","Recommended action","CAP ID","Owner","Linked risk score","Priority score"]
rows = [[g[0],g[1],g[2],g[3],g[4],g[5],g[6],None,None,g[7],g[8],g[9],g[10] or "Accepted: RA-001",g[11],None,None] for g in d.GAPS]
ws = sheet("Gap Analysis", H, rows, [10,10,12,44,46,10,10,7,9,11,16,48,14,16,10,10])
for r in range(2,len(rows)+2):
    ws[f"H{r}"] = f'=IF(AND(F{r}<>"",G{r}<>""),MAX(0,G{r}-F{r}),"")'
    ws[f"I{r}"] = f'=IF(H{r}="","",IF(H{r}>=3,"High",IF(H{r}=2,"Medium",IF(H{r}=1,"Low","None"))))'
    ws[f"O{r}"] = f"=IFERROR(INDEX('Risk Register'!$I$2:$I$200,MATCH(J{r},'Risk Register'!$A$2:$A$200,0)),0)"
    ws[f"P{r}"] = f'=IF(H{r}="","",H{r}*O{r})'
    for c in "HIOP": ws[f"{c}{r}"].font = BASE; ws[f"{c}{r}"].border = BORDER
dv(ws,"F2:G100",LR("Maturity (0-4)"))
rag_cf(ws,"I2:I100",["Low","None"],["Medium"],["High"])

# ---------- Gap Summary ----------
H = ["CSF function","Average current maturity","Average target maturity","Requirements assessed"]
ws = sheet("Gap Summary", H, [[f,None,None,None] for f in ["Govern","Identify","Protect","Detect","Respond","Recover"]], [16,22,22,22], freeze="A2")
for r in range(2,8):
    ws[f"B{r}"] = f"=AVERAGEIF('Gap Analysis'!$B$2:$B$100,A{r},'Gap Analysis'!$F$2:$F$100)"
    ws[f"C{r}"] = f"=AVERAGEIF('Gap Analysis'!$B$2:$B$100,A{r},'Gap Analysis'!$G$2:$G$100)"
    ws[f"D{r}"] = f"=COUNTIF('Gap Analysis'!$B$2:$B$100,A{r})"
    for c in "BCD": ws[f"{c}{r}"].font = BASE; ws[f"{c}{r}"].number_format = "0.0" if c!="D" else "0"
def barchart(title, anchor, wsx, cats, series_refs, ytitle, pct=False, ymax=None):
    ch = BarChart(); ch.type = "col"; ch.title = title; ch.roundedCorners = False
    ch.title.overlay = False
    for ref in series_refs: ch.add_data(ref, titles_from_data=True)
    ch.set_categories(cats)
    ch.legend.position = "b"; ch.legend.overlay = False
    ch.x_axis.delete = False; ch.y_axis.delete = False
    ch.y_axis.title = ytitle; ch.y_axis.title.overlay = False
    if ymax is not None: ch.y_axis.scaling.max = ymax; ch.y_axis.scaling.min = 0
    if pct: ch.y_axis.number_format = "0%"
    ch.height = 8; ch.width = 15
    wsx.add_chart(ch, anchor); return ch
barchart("Average maturity by CSF function: current vs target","F2",ws,Reference(ws,min_col=1,min_row=2,max_row=7),[Reference(ws,min_col=2,min_row=1,max_row=7),Reference(ws,min_col=3,min_row=1,max_row=7)],"Maturity (0-4)",ymax=4)

# ---------- Vendor Register ----------
H = ["Vendor ID","Vendor","Service provided","Internal owner","Data sensitivity (1-3)","Access (1-3)","Criticality (1-3)","Replaceability (1-3)","Total score","Tier","Assessment %","Rating","Decision","Last assessed","Next review","Contract end date","Related risk IDs"]
rows = [[v[0],v[1],v[2],v[3],v[4],v[5],v[6],v[7],None,None,None,None,None,v[8],None,v[9],v[10]] for v in d.VENDORS]
ws = sheet("Vendor Register", H, rows, [10,18,28,16,11,9,10,12,8,8,11,13,30,12,12,12,20], datecols=(14,15), pctcols=(11,))
for r in range(2,len(rows)+2):
    ws[f"I{r}"] = f'=IF(COUNT(E{r}:H{r})=4,SUM(E{r}:H{r}),"")'
    ws[f"J{r}"] = f'=IF(I{r}="","",IF(I{r}>=10,"Tier 1",IF(I{r}>=7,"Tier 2","Tier 3")))'
    ws[f"K{r}"] = (f"=IFERROR(SUMIFS('Vendor Assessment'!$F$2:$F$500,'Vendor Assessment'!$A$2:$A$500,A{r})/(2*(COUNTIFS('Vendor Assessment'!$A$2:$A$500,A{r},'Vendor Assessment'!$E$2:$E$500,\"Yes\")+COUNTIFS('Vendor Assessment'!$A$2:$A$500,A{r},'Vendor Assessment'!$E$2:$E$500,\"Partial\")+COUNTIFS('Vendor Assessment'!$A$2:$A$500,A{r},'Vendor Assessment'!$E$2:$E$500,\"No\"))),\"\")")
    ws[f"L{r}"] = f'=IF(K{r}="","",IF(K{r}>=0.8,"Strong",IF(K{r}>=0.6,"Acceptable",IF(K{r}>=0.4,"Weak","Unacceptable"))))'
    ws[f"M{r}"] = f'=IFERROR(VLOOKUP(J{r}&"|"&L{r},Lists!$H$2:$I$13,2,FALSE),"")'
    ws[f"O{r}"] = f'=IF(N{r}="","",EDATE(N{r},IF(J{r}="Tier 1",12,IF(J{r}="Tier 2",24,36))))'
    for c in "IJKLMO": ws[f"{c}{r}"].font = BASE; ws[f"{c}{r}"].border = BORDER; ws[f"{c}{r}"].alignment = WRAP
    ws[f"K{r}"].number_format = "0.0%"; ws[f"O{r}"].number_format = DATEF
dv(ws,"E2:H100",'"1,2,3"')
rag_cf(ws,"J2:J100",["Tier 3"],["Tier 2"],["Tier 1"])
rag_cf(ws,"L2:L100",["Strong","Acceptable"],["Weak"],["Unacceptable"])

# ---------- Vendor Assessment ----------
rows = []
for vid in ["VND-001","VND-002","VND-003"]:
    for (n,dom,q),(resp,cm) in zip(d.QUESTIONS,d.ASSESS[vid]):
        rows.append([vid,n,dom,q,resp,None,cm])
ws = sheet("Vendor Assessment", ["Vendor ID","Question number","Domain","Question","Response","Points","Evidence or comment"], rows, [10,10,22,60,10,8,70])
for r in range(2,len(rows)+2):
    ws[f"F{r}"] = f'=IF(E{r}="Yes",2,IF(E{r}="Partial",1,IF(E{r}="No",0,"")))'; ws[f"F{r}"].font = BASE; ws[f"F{r}"].border = BORDER
dv(ws,"E2:E500",LR("Vendor response"))
ws["I1"] = "Note"; ws["I1"].font = BOLD
ws["I2"] = "VND-002 is the course worked example. VND-001 and VND-003 answers are ILLUSTRATIVE (invented, labelled in the comment column)."; ws["I2"].font = BASE; ws["I2"].alignment = WRAP; ws.column_dimensions["I"].width = 50

# ---------- Policy Register ----------
H = ["Policy ID","Title","Type","Owner","Approver","Version","Effective date","Last reviewed","Next review","Status","Review status","Risk IDs","Control IDs","Framework references","Staff acknowledged (%)","Document link or file name"]
rows = [[p[0],p[1],p[2],p[3],p[4],p[5],"On approval",d.POLICY_REVIEWED,None,"Draft",None,p[6],p[7],p[8],0,p[9]] for p in d.POLICIES]
ws = sheet("Policy Register", H, rows, [10,36,11,16,16,11,13,12,12,9,11,34,22,40,12,48], datecols=(8,9), pctcols=(15,))
for r in range(2,len(rows)+2):
    ws[f"I{r}"] = f'=IF(H{r}="","",EDATE(H{r},12))'; ws[f"I{r}"].number_format = DATEF
    ws[f"K{r}"] = f'=IF(OR(J{r}="Retired",I{r}=""),"",IF(I{r}<TODAY(),"Overdue","Current"))'
    for c in "IK": ws[f"{c}{r}"].font = BASE; ws[f"{c}{r}"].border = BORDER
dv(ws,"C2:C100",LR("Policy type")); dv(ws,"J2:J100",LR("Policy status"))
ws.conditional_formatting.add("K2:K100", CellIsRule(operator="equal", formula=['"Overdue"'], fill=PatternFill("solid", bgColor="FF7C80", fgColor="FF7C80")))

# ---------- Compliance Mapping ----------
H = ["Framework","Requirement ID","Requirement (short description)","Control ID","Control effectiveness","Compliance status","Evidence IDs","Gap ID","CAP ID","Coverage of requirement","Reference check"]
VERIFIED = {"NIST CSF 2.0":{"PR.AA-01","PR.AA-03","PR.AA-05","PR.AA-06","GV.SC-06"},
 "ISO 27001:2022":{"A.5.1","A.5.16","A.5.18","A.5.19","A.8.24"},
 "SOC 2":{"CC5.3","CC6.1","CC6.2","CC6.3","CC6.4","CC7.1","CC7.3","CC7.4","A1.2","A1.3"},
 "CIS v8":{"6","15"}}
def check(fw, req):
    return "Cross-checked against a public listing 2026-12-16 (confirm on official source)" if req in VERIFIED[fw] else "From course table; NOT independently re-checked - verify before publishing"
rows = []
ctl = {c[0]:c for c in d.CONTROLS}
for cid, lst in d.MAPPING.items():
    for fw,req,desc,cov in lst:
        gap = d.GAP_BY_REQ.get(req) if fw=="NIST CSF 2.0" else d.CTRL_GAP[cid]
        gap = gap or d.CTRL_GAP[cid]
        rows.append([fw,req,desc,cid,None,None,ctl[cid][12],gap,d.CONTROL_CAP[cid],cov,check(fw,req)])
ws = sheet("Compliance Mapping", H, rows, [16,12,46,10,18,18,16,10,10,12,52], freeze="A2")
for r in range(2,len(rows)+2):
    ws[f"E{r}"] = f"=IFERROR(VLOOKUP(D{r},'Control Assessment'!$A$2:$M$100,13,FALSE),\"\")"
    ws[f"F{r}"] = f'=IF(E{r}="","Not Assessed",IF(E{r}="Effective","Compliant",IF(E{r}="Partially Effective","Partially Compliant",IF(E{r}="Not Effective","Non-Compliant","Not Assessed"))))'
    for c in "EF": ws[f"{c}{r}"].font = BASE; ws[f"{c}{r}"].border = BORDER
rag_cf(ws,"F2:F300",["Compliant"],["Partially Compliant","Not Assessed"],["Non-Compliant"])
dv(ws,"F2:F300",LR("Compliance status"))
NMAP = len(rows)

# ---------- Coverage Summary ----------
H = ["Framework","Total pairs","Compliant","Partial","Non-compliant","% compliant (strict)","% weighted (partial = half)"]
ws = sheet("Coverage Summary", H, [[f,None,None,None,None,None,None] for f in ["NIST CSF 2.0","ISO 27001:2022","SOC 2","CIS v8"]], [18,12,12,10,14,20,24], freeze="A2")
CM = "'Compliance Mapping'"
for r in range(2,6):
    ws[f"B{r}"] = f"=COUNTIF({CM}!$A$2:$A$300,A{r})"
    ws[f"C{r}"] = f'=COUNTIFS({CM}!$A$2:$A$300,A{r},{CM}!$F$2:$F$300,"Compliant")'
    ws[f"D{r}"] = f'=COUNTIFS({CM}!$A$2:$A$300,A{r},{CM}!$F$2:$F$300,"Partially Compliant")'
    ws[f"E{r}"] = f'=COUNTIFS({CM}!$A$2:$A$300,A{r},{CM}!$F$2:$F$300,"Non-Compliant")'
    ws[f"F{r}"] = f"=IFERROR(C{r}/B{r},0)"; ws[f"G{r}"] = f"=IFERROR((C{r}+0.5*D{r})/B{r},0)"
    for c in "BCDEFG": ws[f"{c}{r}"].font = BASE
    ws[f"F{r}"].number_format = "0.0%"; ws[f"G{r}"].number_format = "0.0%"
ws["A7"] = "Method: strict % = Compliant / total mapped pairs. Weighted % counts each Partially Compliant as half. No pair is Not Applicable. 'Not Assessed' pairs count in the total but not as compliant."; ws["A7"].font = BASE
ws["A8"] = "Caution: this covers only the 12 mapped controls (54 pairs). It is not a percentage of NIST CSF (106 subcategories), ISO Annex A (93 controls) or a full SOC 2 or CIS scope."; ws["A8"].font = BASE
barchart("Compliance by framework (mapped controls only)","I2",ws,Reference(ws,min_col=1,min_row=2,max_row=5),[Reference(ws,min_col=6,min_row=1,max_row=5),Reference(ws,min_col=7,min_row=1,max_row=5)],"% of mapped pairs",pct=True,ymax=1)

# ---------- Audit Plan ----------
H = ["Audit ID","Area or control","Objective","Criteria","Period covered","Auditor","Planned date","Status","Findings count","Report link"]
sheet("Audit Plan", H, [list(a) for a in d.AUDITS], [10,28,50,32,16,26,12,10,10,34], datecols=(7,), freeze="A2")

# ---------- CAP Tracker ----------
H = ["CAP ID","Date opened","Source type","Source ID","Deficiency","Severity","Related risk ID","Root cause","Corrective action","Owner","Resources required","Interim measures","Target date","Actual completion date","Status","Delay reason","Verification method","Verified by","Verification date","Days open","Timeliness","Closure check","Suggested target","Other linked sources"]
rows = []
for c in d.CAPS:
    (i,st,sid,defi,sev,risk,root,act,own,res,interim,status,ver,verifier,other) = c
    rows.append([i,d.OPENED,st,sid,defi,sev,risk,root,act,own,res,interim,d.tgt(sev),None,status,None,ver,None,None,None,None,None,None,other])
ws = sheet("CAP Tracker", H, rows, [9,12,18,10,48,10,11,40,70,16,28,36,12,13,14,14,40,15,13,9,10,16,12,34], datecols=(2,13,14,19,23))
for r in range(2,len(rows)+2):
    ws[f"R{r}"] = None
    ws[f"T{r}"] = f'=IF(B{r}="","",IF(AND(O{r}="Closed",S{r}<>""),S{r},TODAY())-B{r})'
    ws[f"U{r}"] = f'=IF(OR(O{r}="Closed",M{r}=""),"",IF(M{r}<TODAY(),"Overdue","On track"))'
    ws[f"V{r}"] = f'=IF(O{r}="Closed",IF(OR(Q{r}="",R{r}="",S{r}=""),"Missing verification",IF(R{r}=J{r},"Verifier same as owner","OK")),"")'
    ws[f"W{r}"] = f'=IF(B{r}="","",B{r}+IF(F{r}="Critical",30,IF(F{r}="High",60,IF(F{r}="Medium",90,180))))'
    ws[f"W{r}"].number_format = DATEF; ws[f"T{r}"].number_format = "0"
    for c in "TUVW": ws[f"{c}{r}"].font = BASE; ws[f"{c}{r}"].border = BORDER
# verifier planned (who will verify) -> recorded in column R only at closure; planned verifier noted in Verification method text
for r,c in enumerate(d.CAPS,2):
    ws[f"Q{r}"] = f"{c[12]} Planned verifier: {c[13]} (not the owner)."
dv(ws,"C2:C200",LR("CAP source type")); dv(ws,"F2:F200",LR("Severity")); dv(ws,"O2:O200",LR("CAP status"))
ws.conditional_formatting.add("U2:U200", CellIsRule(operator="equal", formula=['"Overdue"'], fill=PatternFill("solid", bgColor="FF7C80", fgColor="FF7C80")))
ws.conditional_formatting.add("V2:V200", FormulaRule(formula=['AND(V2<>"",V2<>"OK")'], fill=PatternFill("solid", bgColor="FF7C80", fgColor="FF7C80")))
rag_cf(ws,"F2:F200",["Low"],["Medium"],["High","Critical"])
NC = len(rows)+1

# ---------- Dashboard ----------
ws = wb.create_sheet("Dashboard")
ws["A1"] = "Northbeach Family Clinic - GRC dashboard (fictional)"; ws["A1"].font = TITLE
ws["A3"] = "Measure"; ws["B3"] = "Value"
for c in ("A3","B3"): ws[c].font = HF; ws[c].fill = HDR
RR="'Risk Register'"; CA="'Control Assessment'"; GA="'Gap Analysis'"; VR="'Vendor Register'"; PR="'Policy Register'"; CT="'CAP Tracker'"
K = [("Total risks",f"=COUNTA({RR}!A2:A200)","0"),
 ("High and Critical risks, inherent",f'=COUNTIF({RR}!J2:J200,"High")+COUNTIF({RR}!J2:J200,"Critical")',"0"),
 ("High and Critical risks, residual (after planned treatment)",f'=COUNTIF({RR}!U2:U200,"High")+COUNTIF({RR}!U2:U200,"Critical")',"0"),
 ("Average inherent score",f"=AVERAGE({RR}!I2:I200)","0.0"),("Average residual score",f"=AVERAGE({RR}!T2:T200)","0.0"),
 ("Controls rated Effective",f'=COUNTIF({CA}!M2:M100,"Effective")/COUNTA({CA}!A2:A100)',"0%"),
 ("Average maturity, current",f"=AVERAGE({GA}!F2:F100)","0.0"),("Average maturity, target",f"=AVERAGE({GA}!G2:G100)","0.0"),
 ("Tier 1 vendors",f'=COUNTIF({VR}!J2:J100,"Tier 1")',"0"),("Tier 1 vendors not assessed",f'=COUNTIFS({VR}!J2:J100,"Tier 1",{VR}!K2:K100,"")',"0"),
 ("Policies overdue for review",f'=COUNTIF({PR}!K2:K100,"Overdue")',"0"),
 ("Open CAPs",f'=COUNTA({CT}!A2:A200)-COUNTIF({CT}!O2:O200,"Closed")',"0"),("Overdue CAPs",f'=COUNTIF({CT}!U2:U200,"Overdue")',"0")]
for i,(a,f,nf) in enumerate(K,4):
    ws.cell(i,1,a).font = BASE; c = ws.cell(i,2,f); c.font = BOLD; c.number_format = nf; ws.cell(i,1).border = BORDER; c.border = BORDER
ws.column_dimensions["A"].width = 52; ws.column_dimensions["B"].width = 12; ws.column_dimensions["C"].width = 3
# heat map mirror
ws["D3"] = "Heat map (inherent): likelihood down, impact across"; ws["D3"].font = BOLD
for j in range(5): ws.cell(4,5+j,j+1).font = BOLD
for i,lk in enumerate([5,4,3,2,1]):
    ws.cell(5+i,4,lk).font = BOLD
    for j in range(5):
        c = ws.cell(5+i,5+j,f"='Heat Map'!{L(2+j)}{5+i}"); c.fill = PatternFill("solid", fgColor=COL[d.level(lk*(j+1))]); c.font = BASE; c.alignment = Alignment(horizontal="center"); c.border = BORDER
for c in "DEFGHI": ws.column_dimensions[c].width = 9
# chart data
ws["A19"] = "Chart data (feeds the charts below)"; ws["A19"].font = BOLD
for c,h in enumerate(["Level","Inherent","Residual"],1): ws.cell(20,c,h).font = BOLD
for i,lv in enumerate(["Low","Medium","High","Critical"],21):
    ws.cell(i,1,lv).font = BASE
    ws.cell(i,2,f"=COUNTIF({RR}!$J$2:$J$200,A{i})").font = BASE; ws.cell(i,3,f"=COUNTIF({RR}!$U$2:$U$200,A{i})").font = BASE
ws.cell(26,1,"CAP status").font = BOLD; ws.cell(26,2,"Count").font = BOLD
for i,s in enumerate(cols["CAP status"],27):
    ws.cell(i,1,s).font = BASE; ws.cell(i,2,f'=COUNTIF({CT}!$O$2:$O$200,A{i})').font = BASE
ws.column_dimensions["C"].width = 9
barchart("Risks by level: inherent vs residual","A34",ws,Reference(ws,min_col=1,min_row=21,max_row=24),[Reference(ws,min_col=2,min_row=20,max_row=24),Reference(ws,min_col=3,min_row=20,max_row=24)],"Number of risks")
gs = wb["Gap Summary"]; cs = wb["Coverage Summary"]
barchart("Maturity by CSF function: current vs target","H34",ws,Reference(gs,min_col=1,min_row=2,max_row=7),[Reference(gs,min_col=2,min_row=1,max_row=7),Reference(gs,min_col=3,min_row=1,max_row=7)],"Maturity (0-4)",ymax=4)
barchart("Compliance by framework (mapped controls)","A52",ws,Reference(cs,min_col=1,min_row=2,max_row=5),[Reference(cs,min_col=6,min_row=1,max_row=5),Reference(cs,min_col=7,min_row=1,max_row=5)],"% of mapped pairs",pct=True,ymax=1)
barchart("Corrective actions by status","H52",ws,Reference(ws,min_col=1,min_row=27,max_row=31),[Reference(ws,min_col=2,min_row=26,max_row=31)],"Number of CAPs")
ws["A70"] = "Residual = expected score after planned CAPs are verified (A11). Compliance % covers mapped controls only (Coverage Summary)."; ws["A70"].font = BASE

# ---------- Integrity Checks ----------
ws = wb.create_sheet("Integrity Checks")
for c,h in enumerate(["#","Check","Result","Expect","Status"],1):
    x = ws.cell(1,c,h); x.font = HF; x.fill = HDR
CHK = [("High or Critical risks with no owner",f"=COUNTIFS({RR}!J2:J200,\"High\",{RR}!O2:O200,\"\")+COUNTIFS({RR}!J2:J200,\"Critical\",{RR}!O2:O200,\"\")"),
 ("Residual score above inherent",f'=COUNTIF({RR}!Y2:Y200,"CHECK")'),
 ("Controls needing remediation with no CAP",f'=COUNTIFS({CA}!P2:P100,"Yes",{CA}!Q2:Q100,"")'),
 ("Mapping rows pointing to an unknown control",f"=SUMPRODUCT(('Compliance Mapping'!D2:D300<>\"\")*(COUNTIF({CA}!A2:A100,'Compliance Mapping'!D2:D300)=0))"),
 ("Non-compliant mapping rows with no CAP",f"=COUNTIFS('Compliance Mapping'!F2:F300,\"Non-Compliant\",'Compliance Mapping'!I2:I300,\"\")"),
 ("Tier 1 vendors with no assessment",f'=COUNTIFS({VR}!J2:J100,"Tier 1",{VR}!K2:K100,"")'),
 ("Closed CAPs with a verification problem",f'=COUNTIFS({CT}!O2:O200,"Closed",{CT}!V2:V200,"<>OK")'),
 ("Policies with no owner",f'=COUNTIFS({PR}!A2:A100,"<>",{PR}!D2:D100,"")')]
for i,(t,f) in enumerate(CHK,2):
    ws.cell(i,1,i-1); ws.cell(i,2,t); ws.cell(i,3,f); ws.cell(i,4,0); ws.cell(i,5,f'=IF(C{i}=D{i},"PASS","FIX")')
    for c in range(1,6): ws.cell(i,c).font = BASE
ws.cell(11,2,"Overall").font = BOLD; ws.cell(11,5,'=IF(COUNTIF(E2:E9,"PASS")=8,"ALL PASS","DEFECTS")').font = BOLD
ws.cell(13,2,"Also check by eye: IDs unique, dates are real dates, dropdown values consistent, no real personal or company data.").font = BASE
rag_cf(ws,"E2:E11",["PASS","ALL PASS"],[],["FIX","DEFECTS"])
ws.column_dimensions["B"].width = 50; ws.column_dimensions["C"].width = 10; ws.column_dimensions["E"].width = 12

order = ["README","Company Profile","Lists","ID Key","Risk Register","Heat Map","Control Assessment","Evidence Index","Gap Analysis","Gap Summary","Vendor Register","Vendor Assessment","Policy Register","Compliance Mapping","Coverage Summary","Audit Plan","CAP Tracker","Dashboard","Integrity Checks"]
wb._sheets = [wb[n] for n in order]
for w in wb.worksheets:
    w.sheet_view.showGridLines = w.title in ("Heat Map","Dashboard") and False
wb.save(OUT); print("saved", OUT, "mapping rows", NMAP)
