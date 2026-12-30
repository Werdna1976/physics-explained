import sys; sys.path.insert(0,'/home/user/render')
from lib import *
import numpy as np
a=sys.argv; WHICH=a[1].split(','); SC=float(a[2]); SAM=int(a[3])
def siren():
    reset(); world('#8fdcd0',.5); sweep('#0f8a7a',7)
    area((-5,-7,8),(0,0,1.5),1000,4,'#fff3e2'); area((7,-5,4),(0,0,1.5),380,4,'#dbe8ff'); area((0,4,8),(0,0,1.5),350,3); cam((1.6,-13,4.6),(.05,0,1.75),44)
    cr=mat('#fff3df',.4,coat=.5); pk=mat('#ff7d96',.35,coat=.6); rd=mat('#d9431c',.4,coat=.5); bk=mat('#141a33',.5); gl=mat('#a9e2f7',.1,coat=1); br=mat('#4a2c18',.6); go=mat('#ffc545',.4,coat=.4); tl=mat('#15a390',.4,coat=.4)
    box((2.5,1.5,1.75),(-.45,0,1.5),cr,None,.16); box((1.25,1.46,1.05),(1.3,0,1.13),pk,None,.2); box((.62,1.3,.55),(1.02,0,1.8),pk,None,.14)
    box((.5,1.38,.4),(1.12,0,1.83),gl,None,.08); box((3.7,1.56,.22),(.1,0,.62),rd,None,.08)
    box((1.35,.12,.72),(-.55,-.74,1.62),br,None,.05); box((1.6,.36,.08),(-.55,-.88,1.24),go,None,.03)
    for i in range(6): box((.262,.55,.07),(-1.2+i*.262,-.95,2.06),tl if i%2 else mat('#ffffff',.5),None,.03,(.5,0,0))
    e,h,hm=twin(None,(-.55,-.86,1.42),'#ffffff','#5a3420',.46)
    for x in(-1.05,1.25):
        for y in(-.72,.72): cyl(.42,.28,(x,y,.42),bk,None,(math.pi/2,0,0),.07); cyl(.18,.32,(x,y,.42),cr,None,(math.pi/2,0,0),.03)
    sph(.12,(1.92,-.45,.95),mat('#fff1b0',.2,emit=2),None,(.5,1,1))
    cyl(.02,1.0,(-.55,0,2.9),mat('#d99a4a',.6),None,bev=0,r2=.42); sph(.5,(-.55,0,3.62),mat('#ff9fb2',.45,coat=.3)); sph(.38,(-.55,0,4.12),mat('#fffaf0',.45,coat=.3)); sph(.13,(-.55,0,4.55),mat('#d9341c',.2,coat=1))
    m=mat('#ffe08a',.35,coat=.6); src=.6
    for i in range(1,6):
        R=.85+i*.62; cx=src-.52*R*1.0
        tor(R,.045,(cx+.55,2.2,1.9),m,rot=(math.pi/2,0,0))
def plate():
    reset(); world('#ffd9a0',.45); sweep('#e8850c',7)
    area((-4,-6,8),(0,0,1.6),1000,3.2,'#fff3e2'); area((7,-4,5),(0,0,1.6),420,4,'#dbe8ff'); area((0,4,8),(0,0,1.6),300,3); cam((.4,-8.6,8.2),(0,-.1,1.55),47)
    dk=mat('#123f3a',.25,.35,coat=.8); st=mat('#cfd6e6',.25,.9); wd=mat('#7a4320',.5,coat=.4)
    box((5.2,5.2,.09),(0,0,2),dk,None,.03); cyl(.11,1.9,(0,0,1),st); cyl(.9,.22,(0,0,.11),wd,None,bev=.08); sph(.16,(0,0,2.08),st,None,(1,1,.6))
    rng=np.random.default_rng(3); n,mm=3,5; pts=[]
    f=lambda x,y: np.cos(n*np.pi*x)*np.cos(mm*np.pi*y)-np.cos(mm*np.pi*x)*np.cos(n*np.pi*y)
    P=rng.random((400000,2)); g=np.abs(f(P[:,0],P[:,1])); P=P[rng.random(len(P))<np.exp(-(g/.085)**2)][:26000]
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.021,location=(0,0,-9)); g0=C.object; g0.data.materials.append(mat('#fff1d0',.8))
    me=D.meshes.new('p'); me.from_pydata([((x-.5)*5.1,(y-.5)*5.1,2.055+rng.random()*.02) for x,y in P],[],[]); o=D.objects.new('p',me); C.collection.objects.link(o); o.instance_type='VERTS'; g0.parent=o; g0.location=(0,0,0)
    # violin bow resting on the edge
    rod((2.65,-3.0,2.15),(2.65,1.9,3.5),.05,wd); rod((2.65,-3.0,1.98),(2.65,1.85,3.28),.03,mat('#fffaf0',.6)); box((.12,.5,.25),(2.65,-2.75,2.12),mat('#141a33',.3),None,.03,(.27,0,0))
for w in WHICH: globals()[w](); render(f'/home/user/render/o_{w}.png',int(1200*SC),int(900*SC),SAM)
