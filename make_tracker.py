from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

F = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DV", F + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", F + "DejaVuSans-Bold.ttf"))

OUT = str(__import__("pathlib").Path(__file__).with_name("Winter Plan Tracker 2026-27 (two tracks).pdf"))
ACC = colors.HexColor("#2F6FB3")
GRID = colors.HexColor("#B8BEC6")
GATE = colors.HexColor("#E8F0FA")

cell = ParagraphStyle("c", fontName="DV", fontSize=7.4, leading=8.9)
head = ParagraphStyle("h", fontName="DVB", fontSize=7.8, leading=9.2, textColor=colors.white)
title = ParagraphStyle("t", fontName="DVB", fontSize=14, leading=17)
sub = ParagraphStyle("s", fontName="DV", fontSize=8, leading=10, textColor=colors.HexColor("#555555"))
small = ParagraphStyle("sm", fontName="DV", fontSize=7.2, leading=8.8)
smallb = ParagraphStyle("smb", fontName="DVB", fontSize=7.6, leading=9)

P = lambda t, s=cell: Paragraph(t, s)
BOX = "☐"

rows = [
    ("Pre", "by Dec 25", "Order nothing; set up Python/Julia envs", "—",
     "Install F16Model.jl or AeroBenchVVPython; run one trim + one sim", False),
    ("1", "Dec 26 – Jan 1", "<i>Pro Git</i> Ch 1–3, 5; practise rebase, squash, pre-commit, CI. MML Ch 2 linear algebra",
     "DDSE Ch 1 SVD", "PySINDy + PyKoopman tutorials; read contributing guides and open issues", False),
    ("2", "Jan 2 – 8", "MML Ch 3–4: projections, eigen, <b>SVD</b>",
     "DDSE Ch 4 regression", "Choose host project; open first issue or claim good-first-issue", "G1"),
    ("3", "Jan 9 – 15", "MML Ch 6: probability, Bayes, covariance, <b>multivariate Gaussian</b>",
     "DDSE Ch 7 DMD, SINDy", "Generate F-16 flight data with excitation inputs; first SINDy fits", False),
    ("4", "Jan 16 – 22", "MML Ch 8–9: maximum likelihood, regression; Strogatz Ch 2–3",
     "DDSE Ch 7 (cont.)", "<b>First PR submitted</b>", False),
    ("5", "Jan 23 – 29", "Strogatz Ch 5–6: linear systems, phase plane; MML Ch 7 optimization",
     "DDSE Ch 7 Koopman", "SINDy validation on held-out manoeuvres", False),
    ("6", "Jan 30 – Feb 5", "Strogatz Ch 7–8: limit cycles, bifurcations; Lagrange multipliers, KKT",
     "Skim DDSE Ch 8–9; HOML PyTorch basics", "EDMD with control on the F-16", False),
    ("7", "Feb 6 – 12", "<i>Modern Robotics</i> Ch 2–3: configuration space, SO(3)/SE(3)",
     "HOML building and training nets", "Neural ODE baseline in PyTorch (write it yourself)", "G2"),
    ("8", "Feb 13 – 19", "<i>Modern Robotics</i> Ch 4 + Lagrangian/Hamiltonian review",
     "DDSE Ch 10 data-driven control", "MPC on each identified model vs MPC on true model", False),
    ("9", "Feb 20 – 26", "<i>Modern Robotics</i> Ch 8: dynamics of open chains",
     "HOML training deep nets well", "Robustness tests of each MPC under noise and model error; <b>PR 2</b>", False),
    ("10", "Feb 27 – Mar 5", "Optional: Kalman filter (linear, EKF, UKF)",
     "DDSE physics-informed ML", "Final F-16 benchmark; <b>PR 3</b>", False),
    ("11", "Mar 6 – 12", "Light: re-derive what the write-up needs",
     "—", "Write-up, plots, upstream example notebooks", False),
    ("12", "Mar 13 – 19", "Light", "—", "Posts, CONTRIBUTIONS.md, tidy repos", False),
]

hdr = ["Wk", "Dates", "Morning theory (2–3 h)", "Book reading", "Afternoon project (flagship + PRs)", "Done"]
data = [[P(h, head) for h in hdr]]
for wk, d, th, rd, pj, gate in rows:
    tag = ""
    if gate == "G1":
        tag = "<br/><font color='#2F6FB3'><b>◆ Gate 1:</b> host project chosen, first issue opened</font>"
    if gate == "G2":
        tag = "<br/><font color='#2F6FB3'><b>◆ Gate 2:</b> 3 models fitted, 1 PR merged</font>"
    done = f"{BOX} T   {BOX} P"
    data.append([P(f"<b>{wk}</b>"), P(d), P(th), P(rd), P(pj + tag), P(done)])

W = landscape(A4)[0] - 2 * 20
cw = [22, 66, 250, 140, 250, 0]
cw[-1] = W - sum(cw)
t = Table(data, colWidths=cw, repeatRows=1)
st = [
    ("BACKGROUND", (0, 0), (-1, 0), ACC),
    ("GRID", (0, 0), (-1, -1), 0.5, GRID),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ("LEFTPADDING", (0, 0), (-1, -1), 3.5), ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
]
for i, r in enumerate(rows, start=1):
    if r[5]:
        st.append(("BACKGROUND", (0, i), (-1, i), GATE))
    elif i % 2 == 0:
        st.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#F6F7F9")))
t.setStyle(TableStyle(st))

# Bottom strip: PR tracker | books | rules
pr_rows = [[P("<b>PR log</b>", smallb), P("<b>Repo</b>", smallb), P("<b>Link / #</b>", smallb), P("<b>Status</b>", smallb)]]
for n in ["1", "2", "3", "4"]:
    pr_rows.append([P(n, small), P("", small), P("", small), P(f"{BOX} open {BOX} merged", small)])
prt = Table(pr_rows, colWidths=[30, 80, 110, 82], rowHeights=[11] + [13] * 4)
prt.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, GRID), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                         ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
                         ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#EEF1F5"))]))

books = P("<b>Books</b><br/>MML = <i>Mathematics for Machine Learning</i> (Deisenroth et al., free)<br/>"
          "DDSE = <i>Data-Driven Science and Engineering</i> (Brunton &amp; Kutz)<br/>"
          "HOML = <i>Hands-On ML</i>, PyTorch edition (Géron)<br/>"
          "Strogatz = <i>Nonlinear Dynamics and Chaos</i> · <i>Modern Robotics</i> (Lynch &amp; Park, free) · <i>Pro Git</i><br/>"
          "Chapter numbers from memory — check against your editions.", small)
rules = P("<b>Rules</b><br/>Theory in the morning, project in the afternoon.<br/>"
          "Close every chapter with code in a repo.<br/>"
          "One host project all winter (PySINDy or PyKoopman); don't switch.<br/>"
          "Small merged PR beats large stalled PR.<br/>"
          "Done column: T = theory track, P = project track.<br/>"
          "<b>Host project:</b> ______________________", small)
bottom = Table([[prt, books, rules]], colWidths=[310, 260, W - 570])
bottom.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                            ("RIGHTPADDING", (1, 0), (1, 0), 10), ("RIGHTPADDING", (0, 0), (0, 0), 10)]))

story = [
    P("Winter plan tracker — open-source physics, control and physical AI", title),
    P("Dec 26, 2026 – Mar 19, 2027 · Flagship: data-driven F-16 dynamics (SINDy, Koopman, neural ODE) + MPC · "
      "Two tracks: theory mornings, project afternoons", sub),
    Spacer(1, 6), t, Spacer(1, 7), bottom,
]
doc = SimpleDocTemplate(OUT, pagesize=landscape(A4), leftMargin=20, rightMargin=20, topMargin=18, bottomMargin=14,
                        title="Winter plan tracker 2026-27")
doc.build(story)
print(OUT)
