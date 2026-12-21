from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from pathlib import Path
loc=Path('/System/Library/Fonts/Supplemental')
fonts=[loc/'Arial.ttf',loc/'Arial Bold.ttf']
if not fonts[0].is_file():
    loc=Path('/usr/share/fonts/truetype/dejavu')
    fonts=[loc/'DejaVuSans.ttf',loc/'DejaVuSans-Bold.ttf']
for f,n in zip(fonts,('base','bold')):fm.registerFont(TTFont(n,str(f)))
c=canvas.Canvas('framework.pdf',pagesize=(252,232),invariant=1)
def box(x,y,w,h,col):
    c.setFillColor(HexColor('#'+col));c.rect(x,y,w,h,stroke=0,fill=1)
def word(x,y,s,width=108,size=8.3,col='17344A',bold=False):
    font='bold' if bold else 'base';size=min(size,width/fm.stringWidth(s,font,1))
    c.setFont(font,size);c.setFillColor(HexColor('#'+col));c.drawString(x,y,s)
def down(x,y):
    c.setStrokeColor(HexColor('#5C737E'));c.setLineWidth(.7);c.line(x,y,x,y-8)
    c.line(x,y-8,x+2,y-5.5);c.line(x,y-8,x-2,y-5.5)
a,b='16405A','006554'
for i,(heading,color,blocks) in enumerate([
 ('TRAIN OFFLINE',a,[
  ('Describe the task','Schema, legal actions,','policy and desired result'),
  ('Generate examples','Vary state, instruction,','target and permission.'),
  ('Verify each label','Check the expected result','and protected state.'),
  ('Train the small model','Learn to assign roles','and flag conflicts.')]),
 ('RUN ON THE DEVICE',b,[
  ('Read local state','Parse typed records and','keep relevant fields.'),
  ('Combine inputs','User request, task guide','and compact state'),
  ('Predict a plan','Identify targets, values','and possible conflicts.'),
  ('Check and respond','Enforce policy, validate','state and show a preview.')])]):
    x=131*i
    box(x,213,121,19,color)
    word(x+6,219,heading,109,8.4,'FFFFFF',True)
    for j,(h,r,s) in enumerate(blocks):
        y=171-51*j
        box(x,y,121,40,'EDF3F7' if i==0 else 'EAF6F1')
        word(x+6,y+28,h,109,8.6,color,True)
        word(x+6,y+16,r,109,8.1)
        word(x+6,y+6,s,109,8.1)
        if j!=3:down(x+60.5,y-1.25)
word(0,5,'Only the model and device-specific software need to ship.',251,8.1,'304E60')
c.showPage();c.save()
