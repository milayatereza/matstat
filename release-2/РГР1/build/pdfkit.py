import io, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import *
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
D="/usr/share/fonts/truetype/dejavu/"
for n,f in [("S","DejaVuSerif.ttf"),("S-B","DejaVuSerif-Bold.ttf"),("S-I","DejaVuSerif-Italic.ttf"),("S-BI","DejaVuSerif-BoldItalic.ttf")]:
    pdfmetrics.registerFont(TTFont(n,D+f))
pdfmetrics.registerFontFamily("S",normal="S",bold="S-B",italic="S-I",boldItalic="S-BI")
matplotlib.rcParams['mathtext.fontset']='dejavuserif'; matplotlib.rcParams['font.family']='DejaVu Serif'
base=ParagraphStyle("b",fontName="S",fontSize=10,leading=14.5,spaceAfter=3)
H1=ParagraphStyle("h1",parent=base,fontName="S-B",fontSize=14,leading=18,spaceBefore=8,spaceAfter=6)
H2=ParagraphStyle("h2",parent=base,fontName="S-B",fontSize=11.5,leading=15,spaceBefore=7,spaceAfter=3)
BOX=ParagraphStyle("box",parent=base,backColor=colors.HexColor("#eef3fb"),borderColor=colors.HexColor("#8aa4d6"),borderWidth=.7,borderPadding=5,spaceBefore=6,spaceAfter=9,leftIndent=5,rightIndent=5)
ANS=ParagraphStyle("ans",parent=base,backColor=colors.HexColor("#eaf6ea"),borderColor=colors.HexColor("#6aa56a"),borderWidth=.7,borderPadding=5,spaceBefore=6,spaceAfter=9,leftIndent=5,rightIndent=5)
CELL=ParagraphStyle("c",parent=base,fontSize=9,leading=11.5,alignment=1,spaceAfter=0)
_cnt=[0]
def P(t,s=base): return Paragraph(t,s)
def F(tex,size=13,w=None):
    """display formula via mathtext"""
    fig=plt.figure(figsize=(0.1,0.1)); fig.text(0,0,f"${tex}$",fontsize=size)
    b=io.BytesIO(); fig.savefig(b,format="png",dpi=220,bbox_inches="tight",pad_inches=0.04,transparent=True); plt.close(fig); b.seek(0)
    from PIL import Image as PI
    im=PI.open(b); wpx,hpx=im.size; b.seek(0)
    k=72/220; mw=168*mm/(wpx*k); mw=min(1,mw); img=Image(b,width=wpx*k*mw,height=hpx*k*mw); img.hAlign="CENTER"
    return [Spacer(1,2),img,Spacer(1,4)]
def T(rows,cw=None,hdr=1,fs=9,bold_last=False):
    data=[[Paragraph(str(c),CELL) for c in r] for r in rows]
    t=Table(data,colWidths=cw,repeatRows=hdr)
    st=[("GRID",(0,0),(-1,-1),.5,colors.black),("BACKGROUND",(0,0),(-1,hdr-1),colors.HexColor("#dfe7f5")),("VALIGN",(0,0),(-1,-1),"MIDDLE"),("TOPPADDING",(0,0),(-1,-1),2.5),("BOTTOMPADDING",(0,0),(-1,-1),2.5)]
    if bold_last: st.append(("BACKGROUND",(0,-1),(-1,-1),colors.HexColor("#f3f3f3")))
    t.setStyle(TableStyle(st)); t.hAlign="CENTER"; return t
def IMG(p,w=165*mm):
    from PIL import Image as PI
    a,b=PI.open(p).size; i=Image(p,width=w,height=w*b/a); i.hAlign="CENTER"; return i
def doc(path,title):
    def foot(c,d):
        c.setFont("S",8); c.drawCentredString(A4[0]/2,10*mm,f"{title} — стр. {d.page}")
    return SimpleDocTemplate(path,pagesize=A4,leftMargin=20*mm,rightMargin=16*mm,topMargin=16*mm,bottomMargin=18*mm,title=title),foot
