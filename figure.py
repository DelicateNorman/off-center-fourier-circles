"""Produce a finite schematic, with channels and seams enlarged for legibility."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge,Circle,Rectangle,FancyArrowPatch
from math import sqrt,cos,sin,pi

mpl.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42})
ink='#132e43'
teal='#147771'
pale='#a2d7c4'
orange='#c54819'
void='#fffcf4'
fig=plt.figure(figsize=(7,6.45),facecolor='white')
disc=fig.add_axes([0.015,.32,.596,.66])
disc.set_aspect('equal')
disc.axis('off')
disc.set(xlim=(-1.06,1.06),ylim=(-1.06,1.06))
disc.add_patch(Circle((0,0),1,fc=teal,ec='none'))

def wedge(r0,r1,c,d):
    disc.add_patch(Wedge((0,0),r1,c-d,c+d,width=r1-r0,fc=void,ec='none'))

radii=[0,.46,.7,.88,1]
old=[]
for j in range(4):
    h=90/(2**j)
    r0,r1=radii[j:j+2]
    for c in old:
        wedge(r0-.001,r1,c,.090*(.89**j)*h)
    start=sqrt(.22*r1*r1+.78*r0*r0)
    for k in range(4*2**j):
        c=(k+.5)*h
        d=h*(.172+.034*sin(5*c*pi/180+2*j))
        wedge(start,r1,c,d)
        old.append(c)
    disc.add_patch(Circle((0,0),r1,fc='none',lw=.54,ec=ink,alpha=.75))

disc.plot(0,0,marker='o',ms=3.5,color='white')
v=1/sqrt(2)
disc.add_patch(FancyArrowPatch((.305*v,-.305*v),(1.065*v,-1.065*v),
                arrowstyle='-|>',lw=1.2,mutation_scale=9,color=orange))
disc.text(.77,-.85,'out',color=orange,fontsize=9,fontweight='bold')
disc.add_patch(FancyArrowPatch((0,.95),(0,.043),arrowstyle='-|>',
                lw=1.25,mutation_scale=10,color='white'))
disc.text(.038,.066,'in',color='white',fontsize=9,fontweight='bold')

fig.text(.622,.892,'Four radial bands',color=ink,weight='bold',fontsize=12)
fig.text(.622,.837,'4, 8, 16 and 32 sectors',color=teal,fontsize=9)
for y,color,label in [(.756,teal,'Material'),(.699,void,'Open voids and walls')]:
    fig.add_artist(Rectangle((.622,y),.034,.031,transform=fig.transFigure,
                   fc=color,ec=ink,lw=.65))
    fig.text(.67,y+.004,label,color=ink,fontsize=9)
fig.text(.622,.63,'New voids start above\na clear inner collar.\n\nOld channels narrow at\nthe next seam, keeping\ntheir center angles.',va='top',color=ink,fontsize=9,linespacing=1.39)

fig.text(.047,.299,'A seam, unwrapped',fontsize=10.8,weight='bold',color=ink)
fig.text(.95,.299,'angle increases to the right',ha='right',fontsize=8.5,color=ink)
p=fig.add_axes([.045,.058,.91,.214])
p.set(xlim=(-.09,1.09),ylim=(-.67,1))
p.set_xticks([])
p.set_yticks([])
p.set_facecolor(teal)
for c in (0,1):
    p.add_patch(Rectangle((c-.18,-.67),.36,.67,fc=void))
    p.add_patch(Rectangle((c-.04,-.01),.08,1.01,fc=void))
for c in (.25,.75):
    p.add_patch(Rectangle((c-.09,.32),.18,.68,fc=void))
for spine in p.spines.values():spine.set_color(ink)
p.axhline(0,color=ink,lw=.8)
p.axvline(.5,color=pale,lw=.7,ls=':',ymin=.41)
p.text(.25,.61,'new void',color=ink,ha='center',fontsize=8)
p.text(.75,.61,'new void',color=ink,ha='center',fontsize=8)
p.text(.045,-.36,'old void',color=ink,ha='center',fontsize=8)
p.text(.94,-.36,'old void',color=ink,ha='center',fontsize=8)
p.plot([.105,.105,.42],[.87,.155,.155],color='white',lw=1.45)
p.add_patch(FancyArrowPatch((.42,.183),(.42,-.59),arrowstyle='-|>',
                  mutation_scale=12,lw=1.45,color='white'))
p.plot(.105,.87,'o',color='white',ms=4)
p.text(.46,-.41,'gate to the inner band',va='center',fontsize=8,color='white')
p.add_patch(FancyArrowPatch((1,-.18),(1,.9),arrowstyle='-|>',mutation_scale=10,
                          lw=1.4,color=orange))
fig.text(.05,.016,'Inner radius',color=ink,fontsize=8)
fig.text(.95,.016,'Schematic only; channel widths exaggerated',ha='right',color=ink,fontsize=8)
fig.savefig('channels.pdf',metadata={'Creator':'Matplotlib','Title':'Annular construction'})
fig.savefig('channels.png',dpi=152)
