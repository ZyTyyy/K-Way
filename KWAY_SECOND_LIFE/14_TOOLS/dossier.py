"""Support éditorial de phase 1. Windows, Python avec ReportLab 4.4.9."""
from pathlib import Path
import math
import os
import random
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor

root=Path(__file__).resolve().parents[1]
file=root/'01_CREATIVE_DIRECTION/output/pdf/Choisir_la_realisation_v001.pdf'
file.parent.mkdir(exist_ok=True,parents=True)
for font,name in dict(T='ariblk',B='arialbd',S='arial',I='georgiai',G='georgia').items():
    fm.registerFont(TTFont(font,str(Path(os.environ['WINDIR'])/'Fonts'/(name+'.ttf'))))
W,H=960,600
c=canvas.Canvas(str(file),pagesize=(W,H),pageCompression=1,invariant=1)
c.setTitle('K-Way Second Life  /  Choisir la réalisation')
c.setAuthor('Étude créative indépendante')
ink='#102137'
teal='#17334C'
paper='#F6F2E9'
white='#FFFFFF'
orange='#FF672B'
rust='#AC360D'
blue='#264EBF'
muted='#485E72'
pale='#C2D3DF'
sun='#FFCE43'
rng=random.Random(1988)

def fill(col): c.setFillColor(HexColor(col))
def line(x,y,a,b,col,lw=1):
    c.setLineWidth(lw)
    c.setStrokeColor(HexColor(col))
    c.line(x,H-y,a,H-b)
def rect(x,y,w,h,col):
    fill(col)
    c.rect(x,H-y-h,w,h,fill=1,stroke=0)
def dot(x,y,r,col):
    fill(col)
    c.circle(x,H-y,r,fill=1,stroke=0)
def poly(pts,col):
    p=c.beginPath()
    p.moveTo(pts[0][0],H-pts[0][1])
    for x,y in pts[1:]:
        p.lineTo(x,H-y)
    p.close()
    fill(col)
    c.drawPath(p,fill=1,stroke=0)
def typ(x,y,s,size=16,f='S',col=ink,w=None,r=False):
    width=fm.stringWidth(s,f,size)
    if w and width>w+0.1: raise ValueError((s,width,w))
    c.setFont(f,size)
    fill(col)
    if r: c.drawRightString(x,H-y,s)
    else: c.drawString(x,H-y,s)
def wrap(x,y,s,w,size=16,lead=22,col=ink,f='S'):
    row=''
    for word in s.split():
        trial=(row+' '+word).strip()
        if fm.stringWidth(trial,f,size)>w:
            typ(x,y,row,size,f,col,w)
            y+=lead
            row=word
        else: row=trial
    typ(x,y,row,size,f,col,w)
    return y
def label(x,y,s,col=ink): typ(x,y,s,10.5,'B',col)
def title(x,y,s,size=48,col=ink): typ(x,y,s,size,'T',col)
def frame(i,section,dark=False):
    col=paper if dark else ink
    sub=pale if dark else muted
    label(45,40,'K-WAY     /     SECOND LIFE',col)
    label(318,40,section,sub)
    typ(914,40,'13   12   2026      /      0'+str(i),11,'B',col,r=True)
    line(45,56,915,56,sub,.55)
    line(45,548,915,548,sub,.55)
    typ(45,574,'Concept indépendant proposé à K-Way    /    Offre fictive',11,'B',col)
    typ(914,574,'DIRECTION DE CRÉATION      /      V. 01',10,'B',col,r=True)
    c.showPage()
def stitches(x,y,s,rot=0):
    c.saveState()
    c.translate(x,H-y)
    c.rotate(rot)
    c.scale(s,s)
    c.setLineCap(1)
    for a,b in [(0,42),(43,85),(86,119)]:
        low=14 if a==86 else -4
        for t,z in [(a,0),(b,low)]:
            c.setFillColor(HexColor('#BC3C1D'))
            c.circle(t,z,5.3,stroke=0,fill=1)
        for v,color,k in [(-2,'#A03918',6),(0,ink,7),(1.6,'#426590',1.2)]:
            c.setLineWidth(k)
            c.setStrokeColor(HexColor(color))
            c.bezier(a,v,a+10,v+4,b-14,low+v+4,b,low+v)
    c.restoreState()
def rainfall(x,y,w,h,count,col):
    for i in range(count):
        a,b=rng.uniform(x+7,x+w),rng.uniform(y,y+h-30)
        t=rng.uniform(3,26)
        line(a,b,a-t*.22,b+t,col,rng.uniform(.25,.9))
def swatch(x,y,w,h):
    rect(x,y,w,h,orange)
    poly([(x,y+h*.68),(x+w,y+h*.25),(x+w,y+h*.38),(x,y+h*.82)],'#F05A22')
    poly([(x,y+h*.82),(x+w,y+h*.38),(x+w,y+h*.6),(x,y+h*.9)],'#FF783D')
    for i in range(0,int(h),5): line(x,y+i,x+w,y+i,'#EA501C',.21)
    for i in range(0,int(w),5): line(x+i,y,x+i,y+h,'#FF945B',.24)
    for d in [0,6]:
        for i in range(3,int(w)-8,10):
            a=y+h*.76-i*.1+d
            line(x+i,a,x+i+6,a-.6,'#AA3315',1)
            line(x+i,a-1,x+i+6,a-1.6,'#FFB688',.65)
    stitches(x+w*.23,y+h*.48,w/225,6)

# 01
rect(0,0,W,H,ink)
rainfall(525,2,430,210,120,'#406380')
poly([(392,600),(553,271),(960,121),(960,600)],'#B63C20')
poly([(405,600),(553,271),(960,121),(960,600)],orange)
poly([(405,600),(553,271),(960,121),(583,308)],'#FF8C52')
poly([(583,308),(960,121),(960,163)],'#FF743A')
poly([(553,271),(583,308),(405,600)],'#EC4B15')
poly([(405,600),(802,423),(960,404),(960,600)],'#F04E1E')
poly([(405,600),(866,508),(960,404),(960,600)],'#FF7633')
for i in range(55):
    line(438+i*9.7,587-i*3.1,443+i*9.7,585.4-i*3.1,'#AC3410',1.3)
    line(440+i*9.7,594-i*3.1,445+i*9.7,592.4-i*3.1,'#FFD391',1)
stitches(589,389,2.4,17)
label(49,52,'K-WAY     /     PROPOSITION INDÉPENDANTE',paper)
typ(910,52,'PARIS     /     13 DÉCEMBRE 2026',10.5,'B',paper,r=True)
title(42,200,'Second',93,paper)
title(42,289,'Life',93,paper)
typ(49,370,'« Tiens, prends mon k-way. »',25,'I',paper)
typ(50,492,'Trois propositions de réalisation',16,'B',paper)
typ(50,515,'Film 3D    /    Direction de création',14,'S',pale)
label(50,568,'OFFRE FICTIVE     /     DOCUMENT DE TRAVAIL',pale)
c.showPage()

# 02
rect(0,0,W,H,paper)
title(42,129,'On veut le retrouver.',46)
title(42,190,'Mais le rendre ?',46)
typ(47,218,'On dit « mon k-way » même quand l’étiquette dit autre chose.',16,'I',ink)
swatch(540,221,375,290)
label(47,252,'LE PARADOXE',rust)
wrap(47,285,'Plus on s’attache à une veste, plus on a de raisons de la garder au fond d’un carton. Le film doit donner une bonne raison de rouvrir ce carton, puis de laisser partir la veste.',437,17,23)
label(47,395,'LA PROPOSITION À ÉTUDIER',rust)
wrap(47,426,'La boutique reprendrait tout coupe-vent contre un avoir sur un nouveau K-Way. Les K-Way éligibles seraient restaurés, numérotés et revendus. Les autres marques seraient orientées vers une filière de recyclage adaptée.',442,16,21)
frame(2,'L’IDÉE DE CAMPAGNE')

def arches():
    rect(45,192,405,325,ink)
    rainfall(45,195,404,316,260,'#496B86')
    colors=[orange,'#E74350','#3364D9',sun,'#319473','#B997EF','#EF7690']
    for j in range(5):
        for i in range(6):
            x=59+i*63
            y=264+j*53-17*math.sin(1.05*i-j*.65)+rng.random()*5
            if (i,j) in [(0,1),(5,3),(4,0),(1,4)]: continue
            if (i,j) in [(2,2),(3,2)]: continue
            k=colors[(i+2*j)%7]
            lift=rng.uniform(5,25)
            poly([(x,y),(x+18,y-lift),(x+37,y-lift-3),(x+55,y+1),(x+30,y-lift+6)],k)
            dot(x+6,y+5,2.4,paper)
            dot(x+49,y+5,2.4,paper)
    poly([(158,361),(191,320),(229,314),(271,371),(225,334)],orange)
    dot(170,368,4,paper)
    dot(259,375,4,paper)
def pocket():
    rect(45,192,405,325,blue)
    for i in range(0,398,7): line(45+i,192,45+i,517,'#5074D1',.4)
    c.saveState()
    c.translate(227,H-336)
    c.rotate(12)
    rect(-130,H-111,260,147,paper)
    rect(-121,H-102,242,129,ink)
    rect(-119,H-100,238,125,paper)
    typ(-101,H-73,'U N    T O U R',11,'B',ink)
    typ(-103,H-16,'1988',52,'G',ink)
    typ(84,H-13,'N° 07',12,'B',ink,r=True)
    for t in range(12): line(95,H-99+t*11,95,H-94+t*11,ink,.5)
    c.restoreState()
    poly([(45,362),(450,309),(450,517),(45,517)],'#173782')
    poly([(45,376),(450,323),(450,517),(45,517)],'#2357C2')
    for i in range(39):
        x=51+i*10
        line(x,384-i*1.31,x+5,383.4-i*1.31,paper,.85)
        line(x,394-i*1.31,x+5,393.4-i*1.31,paper,.65)
    rect(327,391,68,31,orange)
    stitches(342,409,.32)
def score():
    rect(45,192,405,325,ink)
    rainfall(47,193,403,320,235,'#355572')
    for j,col in enumerate([orange,sun,'#3D7DEC','#27AB8B','#E65B6D','#EB7DB9','#BC9EEA']):
        y=248+j*37
        for i in range(89):
            a=67+4.1*i
            amp=math.exp(-((i-12-10*j)/10)**2)
            v=(.9+amp*26)*(.3+.70*abs(math.cos(i*1.87)))
            line(a,y-v,a,y+v,col,2)
def route(i,letter,t,dur,mode,question,body,last,reason,graphic):
    rect(0,0,W,H,paper)
    label(47,93,'PISTE  '+letter+'      /      '+mode+'      /      '+dur+' S',rust)
    title(43,157,t,45)
    graphic()
    x=488
    y=wrap(x,220,question,418,23,29,ink,'I')
    y=wrap(x,y+35,body,418,16,21)
    y=wrap(x,y+29,last,418,16,21)
    if y>449:raise ValueError((t,y))
    line(x,459,914,459,muted,.55)
    wrap(x,482,reason,417,14.4,19,rust,'B')
    frame(i,'TROIS FILMS POSSIBLES')
route(3,'A','L’autre manche','78','LE GESTE',
      'Et si, pour se mettre à l’abri, il fallait inviter quelqu’un ?',
      'Dans un carton, une femme reconnaît trois points de fil bleu sur une veste orange. « Alors… rapportez-les tous ! » Devant la boutique, sa fille lève une manche. Elle attend. Sa mère se baisse, prend l’autre et se glisse dessous.',
      'Le père tend une manche jaune à un cycliste. Les voisins s’imitent. Vue des toits, la rue entière vient de se couvrir de petits abris de couleur.',
      'Notre choix. Une invitation que les spectateurs peuvent refaire à deux.',arches)
route(4,'B','Les fonds de poche','68','LA MÉMOIRE',
      '« Vous avez fait les poches ? »',
      'Au comptoir, une pièce tombe. On entend un manège. Dans trois foyers, une clé, un ticket et deux coquillages font revenir des sons que l’on croyait oubliés.',
      'La fille prend le ticket de 1988 et le glisse dans la poche de sa mère. Celle-ci peut confier la veste. Après sa remise en état, un autre propriétaire glisse un marron dans la poche vide. Puis un deuxième.',
      'La piste la plus intime. Le petit bruit des deux marrons répond aux coquillages.',pocket)
route(5,'C','L’accord de pluie','84','LA MUSIQUE',
      'Reconnaîtriez-vous le son de la pluie sur votre veste ?',
      'Sept vestes blanches sur un portant. Sept timbres. Un cycliste secoue sa manche rouge. Trois coups. Une fenêtre répond, puis une rue. Les cordes se retirent au sommet de la vague.',
      'Il reste la pluie sur le nylon. Au portant des vestes restaurées, un cintre se vide. Sa note manque. On l’entend à nouveau, dehors, sur les épaules de quelqu’un.',
      'La piste la plus spectaculaire. Il faudra vérifier qu’elle reste intelligible sans le son.',score)

# 06
rect(0,0,W,H,ink)
title(43,138,'Le dernier point de travers.',44,paper)
typ(47,183,'C’est ainsi qu’on saura que c’est bien elle.',22,'I',pale)
for j,(cap,body) in enumerate([
    ('Dans le carton','Le pouce ralentit sur la couture. La tirette retombe après la main. On a le temps de se souvenir de sa propre veste.'),
    ('À la boutique','Deux vestes de marques différentes, deux avoirs. Sur la veste orange, un renfort intérieur préserve les trois points bleus.'),
    ('Un autre soir','À un arrêt de bus, le nouveau propriétaire tend la manche à une inconnue sous la pluie. Le fil entre dans le cadre avant le visage.')]):
    x=46+j*298
    if j==0:swatch(x,224,269,87)
    if j==1:
        rect(x,224,269,87,'#DA4B1E')
        rect(x+65,235,139,65,'#EE692B')
        for k in range(14):line(x+69+9*k,242,x+74+9*k,242,paper,.8)
        for k in range(14):line(x+69+9*k,291,x+74+9*k,291,paper,.8)
        for k in range(5):
            for a in [x+71,x+197]:line(a,246+9*k,a,250+9*k,paper,.8)
        typ(x+85,272,'Nº    0 0 0 1',15,'B',ink)
    if j==2:
        rect(x,224,269,87,teal)
        rainfall(x,224,269,87,52,'#50718F')
        poly([(x,247),(x+166,230),(x+204,290),(x,311)],orange)
        stitches(x+65,271,.7,7)
    typ(x,353,cap,21,'B',paper)
    wrap(x,387,body,263,15.2,21,pale)
typ(45,516,'« Tiens. »',26,'I',paper)
typ(188,514,'Le même mot ouvre le film et trouve enfin son destinataire.',16,'S',paper)
frame(6,'A      /      LE DÉNOUEMENT',True)

# 07
rect(0,0,W,H,paper)
title(42,129,'La décision à prendre',43)
typ(47,181,'Quelle image doit rester le lendemain ?',24,'I',ink)
for j,(a,b,d) in enumerate([
    ('A','Deux inconnus sous une veste','Le geste partagé rend la seconde vie visible.'),
    ('B','Un ticket rendu à sa mère','Le souvenir aide à se séparer du vêtement.'),
    ('C','La pluie fait chanter la rue','La musique donne son échelle au mouvement.')]):
    y=239+j*49
    line(46,y-30,914,y-30,'#A1AEB1',.65)
    typ(50,y,a,18,'T',rust)
    typ(94,y,b,17,'B',ink)
    typ(483,y,d,15,'S',muted,430)
rect(46,367,868,98,ink)
label(63,391,'APRÈS LE CHOIX',sun)
wrap(63,420,'Écrire et découper le film choisi. Puis éprouver quatre secondes dans le carton. D’abord trois images de contrôle, ensuite le mouvement si les mains et le tissu convainquent.',820,16,21,paper)
typ(47,496,'Signature de travail à soumettre à la marque',12.5,'B',rust)
typ(47,528,'« Tous les k-way sont des K-Way. »',22,'I',ink)
frame(7,'ARBITRAGE')
c.save()
print(file)
