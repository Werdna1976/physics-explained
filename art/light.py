import sys; sys.path.insert(0,'/home/user/render')
from lib import *
import numpy as np
a=sys.argv; WHICH=a[1].split(','); SC=float(a[2]); SAM=int(a[3])
def studio(wall,amb,look,loc,lens,p=900,st=.4):
    reset(); world(amb,st); sweep(wall,7)
    area((-5,-7,8),look,p,4,'#fff3e2'); area((7,-5,4),look,p*.35,4,'#dbe8ff'); area((0,4,8),look,p*.3,3); cam(loc,look,lens)
def fiber():
    studio('#0b3a52','#2f7f8f',(0,0,1.9),(0,-12,3.0),48,650,.3)
    gl=mat('#c9fff2',.05,trans=1,coat=1); core=mat('#5dffb0',.3,emit=2.2); blk=mat('#141a33',.35,coat=.5); go=mat('#ffc545',.4,coat=.5)
    t=np.linspace(0,1,60); th=t*4*math.pi+math.pi*.9
    P=[(-3.6+6.1*u+1.15*math.cos(q)*math.sin(math.pi*u),-.5+1.0*math.sin(q*.5)*math.sin(math.pi*u),1.75+1.15*math.sin(q)*math.sin(math.pi*u)+.55*u) for u,q in zip(t,th)]
    o=curve(P,.15,gl); o.visible_shadow=False; curve(P,.05,core)
    a0,b0=Vector(P[0]),Vector(P[3]); d=(b0-a0).normalized(); rod(a0-d*1.5,a0+d*.15,.3,blk); rod(a0-d*.35,a0+d*.17,.31,go)
    e=Vector(P[-1]); sph(.17,e,mat('#d8ffec',.2,emit=9)); l=D.lights.new('p','POINT'); l.energy=260; l.color=(.35,1,.65); l.shadow_soft_size=.25; q=D.objects.new('p',l); q.location=e+Vector((.25,-.5,.1)); C.collection.objects.link(q)
    ch,h,hm=twin(None,(3.75,.5,.75),'#e4572e','#3a2413',1.2); ch.rotation_euler=(0,0,-.35)
def spot():
    studio('#5b2a8a','#8f63c9',(0,0,1.9),(1.0,-11.5,3.3),46,520,.3)
    wood=mat('#8a4b22',.55,coat=.3); co=mat('#ffc545',.25,.85); wh=mat('#fff6ea',.7)
    W=512; y,x=np.mgrid[-1:1:W*1j,-1:1:W*1j]; r=np.hypot(x,y); R=.52
    I=1/(1+np.exp(-(r-R)/.018))*(1+.32*np.cos((r-R)*95)*np.exp(-(r-R).clip(0)*7)*(r>R))+1.15*np.exp(-(r/.045)**2)+.12*np.cos(r*120)**2*np.exp(-(r/.16)**2)*(r<R)
    I=np.clip(I*np.exp(-(r/1.05)**6),0,1.3)/1.3; px=np.ones((W,W,4),np.float32); c0=np.array(lin('#1a0b30')[:3]); c1=np.array(lin('#ff5a3c')[:3]); px[:,:,:3]=c0+(c1-c0)*I[...,None]+np.clip(I-.8,0,1)[...,None]*.6
    im=D.images.new('f',W,W,float_buffer=True); im.colorspace_settings.name='Linear Rec.709'; im.pixels.foreach_set(px.ravel()); im.update()
    m=mat('#ffffff',.7); n=m.node_tree; t=n.nodes.new('ShaderNodeTexImage'); t.image=im; p=n.nodes['Principled BSDF']; n.links.new(t.outputs[0],p.inputs['Base Color']); n.links.new(t.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=1.1
    rz=-.62
    bpy.ops.mesh.primitive_plane_add(size=1,location=(2.35,.2,2.35),rotation=(math.pi/2,0,rz)); q=C.object; q.scale=(3.3,3.3,1); q.data.materials.append(m); dv=Vector((math.sin(rz),-math.cos(rz),0))*-1
    box((3.7,.16,3.7),Vector((2.35,.2,2.35))+dv*.1,wh,None,.05,(0,0,rz)); 
    for s in(-1,1): rod(Vector((2.35,.2,.5))+dv*.1+Vector((math.cos(rz),math.sin(rz),0))*s*1.3,Vector((2.35,.2,0))+dv*.1+Vector((math.cos(rz),math.sin(rz),0))*s*1.5-Vector((0,s*.2,0)),.08,wood)
    cyl(.62,.07,(-1.35,-.6,2.35),co,None,(math.pi/2,0,.75),.02); rod((-1.35,-.6,1.75),(-1.35,-.6,.1),.035,wood); cyl(.45,.12,(-1.35,-.6,.06),wood)
    dk=mat('#141a33',.35,coat=.6); d=Vector((-1,-.02,0)); rod((-4.6,-1.3,2.35),(-3.5,-1.06,2.35),.3,dk); rod((-3.6,-1.08,2.35),(-3.45,-1.05,2.35),.31,co); rod((-4.05,-1.18,2.1),(-4.05,-1.18,.1),.06,wood); cyl(.5,.12,(-4.05,-1.18,.06),wood)
    bm=mat('#ff6a4a',.4,emit=1.6); rod((-3.45,-1.05,2.35),(-1.5,-.66,2.35),.045,bm)
for w in WHICH: globals()[w](); render(f'/home/user/render/o_{w}.png',int(1200*SC),int(900*SC),SAM)
