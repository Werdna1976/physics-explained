import sys; sys.path.insert(0,'/home/user/render')
from lib import *
import numpy as np
a=sys.argv; WHICH=a[1].split(','); SC=float(a[2]); SAM=int(a[3])
def studio(wall,amb,look=(0,0,1.6),loc=(0,-12,3.2),lens=50,p=900,st=.55):
    s=reset(); world(amb,st); sweep(wall,5)
    area((-5,-6,8),look,p,4,'#fff3e2'); area((6,-5,3),look,p*.3,4,'#dbe8ff'); area((0,3,8),look,p*.4,3); cam(loc,look,lens)
def film(o,nm,ior=1.33):
    for k in o.data.materials:
        i=k.node_tree.nodes['Principled BSDF'].inputs
        i['Thin Film Thickness'].default_value=nm; i['Thin Film IOR'].default_value=ior
def bubble():
    studio('#1b2a6b','#4c66d0',(0,0,1.9),(0,-11.5,2.6),52,1100,.35)
    m=mat('#ffffff',.0,trans=1); m.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.02
    n=m.node_tree; p=n.nodes['Principled BSDF']; tc=n.nodes.new('ShaderNodeTexCoord'); w=n.nodes.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=.55; w.inputs['Distortion'].default_value=1.6
    r=n.nodes.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value=.25; r.inputs['From Max'].default_value=.75; r.inputs['To Min'].default_value=180; r.inputs['To Max'].default_value=760
    n.links.new(tc.outputs['Object'],w.inputs['Vector']); n.links.new(w.outputs[0],r.inputs['Value']); n.links.new(r.outputs[0],p.inputs['Thin Film Thickness']); p.inputs['Thin Film IOR'].default_value=1.9
    for c,q in(((.55,0,2.5),1.35),((-2.3,.8,1.6),.72),((2.75,.6,1.35),.5),((-1.15,-.6,3.75),.36),((2.6,.9,3.7),.42)): o=sph(q,c,m,seg=96); o.visible_shadow=False
    e,h,hm=twin(None,(-3.3,-.6,.62),'#ffb52e',s=.95); e.rotation_euler=(0,0,.8)
    y=mat('#e4572e',.4,coat=.4); tor(.34,.05,(-1.75,-1.0,1.35),y,rot=(math.pi/2,0,.9)); rod((-1.9,-1.12,1.03),(-2.35,-1.3,.25),.05,y)
    for x,y0,z,s0,pw in((-3,-6,5.5,2.2,260),(3.5,-5,5,1.6,200)): area((x,y0,z),(0,0,2),pw,s0)
def phones():
    studio('#d9431c','#ff9d7a',(0,0,1.95),(0,-11.5,2.7),54)
    e,h,hm=twin(None,(0,0,1.35),'#2050c0',s=1.75)
    blk=mat('#fff6ea',.35,coat=.5); pad=mat('#141a33',.6); H=(0,0,.68)
    pts=[(.56*math.cos(t),0,.68+.62*math.sin(t)) for t in np.linspace(.0,math.pi,15)]; curve(pts,.055,blk,e)
    for q in(-1,1): cyl(.23,.15,(q*.56,0,.66),pad,e,(0,math.pi/2,0),.05); cyl(.2,.13,(q*.66,0,.66),blk,e,(0,math.pi/2,0),.05)
    # noise and its mirror image
    for sg,col,x0,x1 in((1,'#ffc545',-6.2,-1.65),(-1,'#8fe0ff',-6.2,-1.65)):
        t=np.linspace(x0,x1,70); curve([(u,-.2*sg,2.55+sg*.55*math.sin((u-x0)*4.1)*min(1,(u-x0)/.8)) for u in t],.06,mat(col,.35,coat=.4))
    curve([(1.65,0,2.55),(3,0,2.55),(5,0,2.55),(6.5,0,2.55)],.06,mat('#ffffff',.35,coat=.4))
def specs():
    studio('#0f6f63','#3fb8a6',(0,0,.95),(1.1,-9.5,3.0),52)
    fr=mat('#e4572e',.3,coat=.6)
    for q,refl in((-1,True),(1,False)):
        tor(1.05,.11,(q*1.3,0,1.2),fr,rot=(math.pi/2,0,0))
        if refl: g=mat('#eef6ff',.03,1); g.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.55
        else: g=mat('#ffffff',.0,trans=1); g.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.02
        o=cyl(1.0,.05,(q*1.3,0,1.2),g,rot=(math.pi/2,0,0),bev=0); o.visible_shadow=False
        curve([(q*2.33,0,1.45),(q*2.5,.3,1.5),(q*2.45,1.6,1.45),(q*2.4,2.9,1.3),(q*2.4,3.3,.7)],.075,fr)
    curve([(-.32,-.05,1.45),(-.15,-.08,1.62),(.15,-.08,1.62),(.32,-.05,1.45)],.09,fr)
    for i,(c,x,z) in enumerate((('#ffc545',-1.7,.5),('#8b35e0',-.9,.4),('#ffc545',.95,.5),('#2b7fd4',1.75,.4))): sph(z,(x,2.6,z),mat(c,.4,coat=.4))
    area((-3.5,-7,5),(-1.3,0,1.2),500,2.6)
def morpho():
    studio('#f2a71b','#ffd98a',(0,0,2.0),(0,-11,3.6),43,800)
    m=mat('#0a6cff',.28,.55,coat=.7); dk=mat('#10102a',.5); wt=mat('#ffffff',.5)
    def wing(q,pts,z,ma,inset=1,dy=0):
        P=np.array(pts); c=P.mean(0); P=c+(P-c)*inset; n=len(P)
        me=D.meshes.new('w'); V=[(q*x,dy-.28*abs(x),y) for x,y in P]; me.from_pydata(V,[],[tuple(range(n))]); o=D.objects.new('w',me); C.collection.objects.link(o); me.materials.append(ma)
        s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.06; b=o.modifiers.new('b','BEVEL'); b.width=.02
    def blob(cx,cy,rx,ry,ang,sq=.0,n=90):
        t=np.linspace(0,2*math.pi,n,endpoint=False); r=1+sq*np.cos(2*t)+.06*np.cos(3*t); x=rx*np.cos(t)*r; y=ry*np.sin(t)*r; c,s=math.cos(ang),math.sin(ang); return np.stack([cx+x*c-y*s,cy+x*s+y*c],1)
    for q in(-1,1):
        up=blob(1.75,2.95,1.75,1.0,.42); lo=blob(1.25,1.35,1.2,.95,-.5)
        wing(q,up,0,dk,1,.06); wing(q,up,0,m,.87,-.02); wing(q,lo,0,dk,1,.12); wing(q,lo,0,m,.85,.04)
        for a0 in(.75,.45,.15): 
            x,y=2.0+1.52*math.cos(a0)*.98,3.03+1.0*math.sin(a0)+.36*math.cos(a0); sph(.055,(q*x,-.28*x-.05,y),wt,seg=16)
        curve([(q*.06,-.1,3.05),(q*.3,-.25,3.6),(q*.62,-.3,3.95)],.022,dk); sph(.06,(q*.62,-.3,3.95),dk,seg=16)
    sph(.2,(0,-.12,2.3),dk,None,(.85,.85,3.4)); sph(.2,(0,-.14,3.05),dk)
def card():
    # Young's 1803 test: a sunbeam through a pinhole, split by the edge of a card
    s=reset(); world('#2a3470',.55); sweep('#26306e',5)
    area((-3,-7,7),(0,0,1.6),800,4,'#ffe2b8'); area((6,-5,4),(1,0,1.6),350,4,'#9fb6ff'); cam((.6,-10.6,7.4),(.45,-.35,1.55),37)
    wood=mat('#8a4b22',.6); lt=mat('#ffe9a8',emit=3.2)
    for z,h in((.95,1.9),(3.4,2.1)): box((.3,3.2,h),(-4.6,0,z),wood,None,.05)
    box((.22,3.2,.62),(-4.6,0,2.15),mat('#a65c2c',.6),None,.04); 
    e,h,hm=twin(None,(2.2,1.1,1.25),'#7a3fb0','#d9d4c8',1.45); e.rotation_euler=(-.12,0,-.45)
    rod((-4.5,-.9,2.1),(-.2,-.9,2.0),.055,lt); sph(.13,(-4.42,-.9,2.1),lt)
    box((1.5,.045,1.1),(.5,-.9,2.0),mat('#ff7a52',.6),None,.015)
    sph(.17,(1.35,-.8,1.75),mat(SKIN,.5,sss=.15)); curve([(1.45,-.7,1.72),(1.9,-.2,1.5),(2.0,.7,1.3)],.13,mat('#7a3fb0',.75))
    for y in(-1.08,-.72): rod((-.2,y,2.0),(4.75,y+(.12 if y<-.9 else -.12),1.97),.03,lt)
    # paper screen with fringes facing the camera side
    W=1024; u=np.linspace(-1,1,W); I=np.cos(u*17)**2*np.exp(-(u*1.35)**2); c0=np.array(lin('#1b2050')[:3]); c1=np.array(lin('#ffd24a')[:3])
    im=D.images.new('f',W,4,float_buffer=True); px=np.ones((4,W,4),np.float32); px[:,:,:3]=c0+(c1-c0)*I[None,:,None]; im.colorspace_settings.name='Linear Rec.709'; im.pixels.foreach_set(px.ravel()); im.update()
    m=mat('#ffffff',.7); n=m.node_tree; t=n.nodes.new('ShaderNodeTexImage'); t.image=im; p=n.nodes['Principled BSDF']; n.links.new(t.outputs[0],p.inputs['Base Color']); n.links.new(t.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=1.3
    bpy.ops.mesh.primitive_plane_add(size=1,location=(5.0,-.9,2.0),rotation=(math.pi/2,0,-.95)); q=C.object; q.scale=(2.3,1.7,1); q.data.materials.append(m)
    b=box((2.6,.08,2.0),(5.05,-.83,2.0),mat('#fff6ea',.6),None,.03,(0,0,-.95)); cyl(.07,1.1,(5.05,-.8,.5),wood); cyl(.5,.12,(5.05,-.8,.06),wood)
for w in WHICH: globals()[w](); render(f'/home/user/render/o_{w}.png',int(1200*SC),int(900*SC),SAM)
