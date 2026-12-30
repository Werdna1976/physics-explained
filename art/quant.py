import sys; sys.path.insert(0,'/home/user/render')
from lib import *
a=sys.argv; WHICH=a[1].split(','); SC=float(a[2]); SAM=int(a[3])
def studio(wall,amb,look,loc,lens,p=900,st=.45):
    reset(); world(amb,st); sweep(wall,7)
    area((-5,-7,8),look,p,4,'#fff3e2'); area((7,-5,4),look,p*.35,4,'#dbe8ff'); area((0,4,8),look,p*.4,3); cam(loc,look,lens)
def glow(p,e,col=(1,.8,.4)):
    l=D.lights.new('p','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=.25; q=D.objects.new('p',l); q.location=p; C.collection.objects.link(q)
def gmat(c,ior=1.1,**k):
    g=mat(c,.04,trans=1,**k); g.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=ior; return g

def gradmat(stops,e,axis=0):
    m=mat('#ffffff',.5); n=m.node_tree.nodes; l=m.node_tree.links; p=n['Principled BSDF']; t=n.new('ShaderNodeTexCoord'); s=n.new('ShaderNodeSeparateXYZ'); r=n.new('ShaderNodeValToRGB'); l.new(t.outputs['Generated'],s.inputs[0]); l.new(s.outputs[axis],r.inputs[0])
    c=r.color_ramp
    while len(c.elements)<len(stops): c.elements.new(.5)
    for q,(a,h) in zip(c.elements,stops): q.position=a; q.color=lin(h)
    l.new(r.outputs[0],p.inputs['Base Color']); l.new(r.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=e; return m
def poker():
    studio('#4a1c42','#a06a98',(0,0,1.7),(0,-10.6,4.2),50,330,.3)
    ir=mat('#3b3f4a',.38,.85); wd=mat('#6b3f22',.55)
    lathe([(0,0),(1.25,0),(1.3,.1),(1.25,1.0),(1.15,1.05),(0,1.05)],(0,.2,0),wd)
    for z in(.25,.8): tor(1.285,.045,(0,.2,z),ir)
    box((1.7,1.0,.35),(0,.1,1.22),ir,None,.08); box((.9,.65,.5),(0,.1,1.55),ir,None,.12); box((2.6,1.05,.42),(-.1,.1,1.95),ir,None,.06); o=cyl(.42,1.5,(1.75,.1,1.98),ir,None,(0,math.pi/2,0),.02,.04); o.scale=(.5,1,1)
    gm=gradmat([(0,'#ffd873'),(.35,'#ff9a1f'),(.7,'#f2480c'),(1,'#a81a06')],1.9,2)
    P=[]
    for i in range(33): a=math.radians(-62+i*304/32); P.append((math.cos(a+math.pi)*.66,0,math.sin(a+math.pi)*.78))
    e=empty((-.1,-.05,2.98)); e.rotation_euler=(-.12,math.radians(90)*0,.12)
    c=curve(P,.13,gm,e); c.scale=(1,.62,1)
    for i in(5,8,11,21,24,27): p=P[i]; sph(.035,(p[0],-.085,p[2]),mat('#4a0c04',.8),e)
    glow((-.1,-.9,3.0),130,(1,.5,.2)); glow((-.1,.5,2.9),60,(1,.5,.2))
    import random; random.seed(4); sp=mat('#ffc860',.4,emit=9)
    for i in range(46): a=random.uniform(0,6.28); r=random.uniform(.5,2.6); sph(random.choice((.012,.018,.026)),(-.1+math.cos(a)*r,-.5+random.uniform(-.6,.6),2.7+abs(math.sin(a))*r*.75),sp)
    ham=mat('#8a919f',.3,.9); box((.5,.42,.42),(-2.35,-1.0,.24),ham,None,.07); rod((-2.35,-1.0,.24),(-3.7,-2.0,.1),.075,wd)
def zinc():
    studio('#4a1c42','#9a6a98',(0,0,1.7),(0,-11,3.6),50,420,.35)
    zn=mat('#cfd6e2',.18,1.0); br=mat('#d9a548',.25,.95); dk=mat('#3a2036',.4,coat=.5)
    cyl(1.0,.12,(.6,0,.06),br,None,(0,0,0),.04); rod((.6,0,.1),(.6,0,1.0),.09,br); cyl(1.45,.13,(.6,0,1.05),zn,None,(0,0,0),.04)
    e=empty((-2.35,-.2,3.55)); e.rotation_euler=(0,math.radians(128),0)
    lathe([(0,-.9),(.36,-.88),(.42,-.7),(.42,.2),(.58,.45),(.6,.55),(.5,.55),(.36,.3),(0,.3)],(0,0,0),dk,e); tor(.6,.05,(0,0,.53),br,e); cyl(.48,.04,(0,0,.42),mat('#b06aff',.3,emit=9),e,(0,0,0),0); tor(.43,.04,(0,0,-.5),br,e); tor(.43,.04,(0,0,-.1),br,e)
    rod((-2.7,-.2,3.8),(-3.3,-.1,3.1),.06,br); rod((-3.3,-.1,3.1),(-3.3,-.1,.1),.07,br); cyl(.65,.12,(-3.3,-.1,.06),br,None,(0,0,0),.04)
    glow((-1.4,-.4,2.75),160,(.65,.3,1)); pv=mat('#c58aff',.3,emit=4.5)
    d=Vector((.6,0,1.1))-Vector((-1.9,-.2,3.2)); L=d.length; u=d.normalized(); n=Vector((u.z,0,-u.x))
    for off,s in((-.28,.3),(.0,.62),(.3,.12)):
        P=[Vector((-1.9,-.2,3.2))+n*off+u*(L*(s+ i/60*.2))+n*(.11*math.sin(i/60*6.28*4)*math.sin(i/60*math.pi)) for i in range(61)]; curve(P,.028,pv)
    eb=mat('#4fb0ff',.2,emit=1.6,coat=1)
    for p,r in(((.2,-.4,1.75),.13),((.95,-.5,2.3),.14),((1.6,-.1,1.9),.13),((1.3,.2,3.05),.14),((2.35,-.4,2.75),.15),((.5,.2,2.85),.12),((2.1,-.2,3.75),.14)): sph(r,p,eb); glow(p,5,(.4,.7,1))
def bohr():
    studio('#4a1c42','#a878a4',(0,0,2.05),(0,-11.2,3.1),50,800,.45)
    br=mat('#d9a548',.22,.95); wd=mat('#5a2f1c',.35,coat=.6); rd=mat('#e0401c',.25,coat=.9); bl=mat('#c9d4ea',.3,coat=.7)
    lathe([(0,0),(1.15,0),(1.2,.1),(1.05,.25),(.5,.34),(0,.34)],(0,0,0),wd); rod((0,0,.3),(0,0,.95),.07,br); sph(.1,(0,0,.93),br)
    c=(0,0,2.45); tor(1.5,.05,c,br,None,(math.pi/2,0,0))
    a=tor(1.12,.04,c,br,None,(math.pi/2-.55,.35,0)); tor(.74,.035,c,br,None,(math.pi/2+.6,-.5,0)); rod((0,0,3.92),(0,0,2.4),.018,br)
    import random; random.seed(2)
    for i in range(13):
        z=1-2*(i+.5)/13; t=i*2.4; r=math.sqrt(1-z*z); sph(.15,(c[0]+math.cos(t)*r*.2,c[1]+math.sin(t)*r*.2,c[2]+z*.2),rd if i%2 else bl)
    el=mat('#4fb0ff',.2,emit=2.4,coat=1); q=math.radians(38); p=(math.cos(q)*1.5,0,2.45+math.sin(q)*1.5); sph(.17,p,el); glow((p[0],-.5,p[2]),30,(.4,.7,1))
    from mathutils import Euler,Vector as V
    v=V((1.12*math.cos(2.5),1.12*math.sin(2.5),0)); v.rotate(Euler((math.pi/2-.55,.35,0))); sph(.13,V(c)+v,el); glow(V(c)+v+V((0,-.4,0)),12,(.4,.7,1))
def nickel():
    studio('#4a1c42','#a878a4',(0,0,.7),(-3.2,-9.4,6.4),52,700,.5)
    ni=mat('#e2e6ee',.13,1.0); R=.4; s=.8
    for k in range(3):
        for j in range(-5,8):
            for i in range(-7,8): 
                x=i*s+(j%2)*s/2+(k%2)*.2; y=j*s*.866+(k%2)*.35
                if k<2 or (abs(x)<9): sph(R,(x,y,R*.9-(2-k)*.62),ni,None,(1,1,1),28)
    el=mat('#4fb0ff',.2,emit=3,coat=1); sph(.2,(-.4,-.6,2.7),el); glow((-.4,-.6,2.6),90,(.4,.7,1))
    w=mat('#7fd0ff',.3,emit=2.2)
    for i in range(5): 
        r=.55+i*.55; t=tor(r,.035-.004*i,(-.4,-.6,1.12+.02*i),w)
for w in WHICH: globals()[w](); render(f'/home/user/render/o_{w}.png',int(1200*SC),int(900*SC),SAM)
