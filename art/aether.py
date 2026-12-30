import sys; sys.path.insert(0,'/home/user/render')
from lib import *
import numpy as np
a=sys.argv; WHICH=a[1].split(','); SC=float(a[2]); SAM=int(a[3])
def studio(wall,amb,look,loc,lens,p=900,st=.4):
    reset(); world(amb,st); sweep(wall,7)
    area((-5,-7,8),look,p,4,'#fff3e2'); area((7,-5,4),look,p*.35,4,'#dbe8ff'); area((0,4,8),look,p*.45,3); cam(loc,look,lens)
def jelly():
    studio('#ffb347','#ffd9a0',(0,0,1.45),(0,-11.5,4.6),50,900,.6)
    wh=mat('#fffaf0',.25,coat=.6); je=mat('#8ff0dc',.04,trans=1,coat=.8); je.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.12
    for r,z in((2.95,.08),(2.5,.13)): cyl(r,.12,(0,0,z),wh,None,(0,0,0),.05)
    # fluted mold
    n=180; prof=[(1.0,.2),(1.04,.35),(1.02,.9),(.95,1.6),(.86,2.3),(.79,2.75),(.7,2.92),(.5,2.99),(0,3.0)]; V=[];F=[]
    for r,z in prof:
        for i in range(n):
            q=2*math.pi*i/n; f=1+.055*math.cos(14*q)*(1 if r>.6 else r/.6); V.append((2.02*r*f*math.cos(q),2.02*r*f*math.sin(q),z))
    for j in range(len(prof)-1):
        for i in range(n): F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    F.append(tuple(range(n))[::-1]); me=D.meshes.new('j'); me.from_pydata(V,[],F); o=D.objects.new('j',me); C.collection.objects.link(o); o.data.materials.append(je)
    for p in o.data.polygons: p.use_smooth=True
    # earth inside, front half
    c=Vector((.0,-.75,1.6)); R=.78; W=512; y,x=np.mgrid[0:W,0:2*W]; la=(y/W-.5)*math.pi; lo=x/(2*W)*2*math.pi; h=np.zeros_like(la); rng=np.random.default_rng(11)
    X=np.cos(la)*np.cos(lo);Y=np.cos(la)*np.sin(lo);Z=np.sin(la)
    for k in range(60):
        d=rng.normal(size=3); d/=np.linalg.norm(d); f=2+k*.18; h+=np.sin(f*(d[0]*X+d[1]*Y+d[2]*Z)*1.7+rng.uniform(0,7))/f
    land=np.clip((h-np.quantile(h,.66))*14,0,1)[...,None]; ice=np.clip((np.abs(la)-1.22)*14,0,1)[...,None]; s=np.array(lin('#1f7fe0')[:3]); g=np.array(lin('#4fb84f')[:3]); px=np.ones((W,2*W,4),np.float32); px[...,:3]=(s*(1-land)+g*land)*(1-ice)+ice*.95
    im=D.images.new('e',2*W,W,float_buffer=True); im.colorspace_settings.name='Linear Rec.709'; im.pixels.foreach_set(px.ravel()); im.update()
    m=mat('#ffffff',.5); nt=m.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=im; p=nt.nodes['Principled BSDF']; nt.links.new(t.outputs[0],p.inputs['Base Color']); nt.links.new(t.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=.55
    bpy.ops.mesh.primitive_uv_sphere_add(radius=R,segments=64,ring_count=32,location=c,rotation=(.3,.35,1.2)); q=C.object; q.data.materials.append(m)
    for f in q.data.polygons: f.use_smooth=True
    sph(.16,(.95,-1.05,2.1),mat('#d9d5cc',.7,emit=.3))
    st=mat('#dfe5ee',.2,1); rod((2.9,-1.9,.1),(4.1,-.4,.14),.05,st); sph(.33,(2.7,-2.15,.12),st,None,(.8,1.15,.25))
def table():
    studio('#2a4a3a','#7fae95',(0,0,1.15),(0,-9.6,6.6),47,1000,.55)
    st=mat('#b9a88c',.85); wd=mat('#6a4426',.55,coat=.3); hg=mat('#dfe6ee',.05,1); br=mat('#d9a548',.25,.95); mi=mat('#eef4fa',.04,1); gl=mat('#bfe8ff',.04,trans=1); bm=mat('#ffe04d',.4,emit=5); dk=mat('#26304a',.4,coat=.5)
    cyl(2.9,.5,(0,0,.25),wd,None,(0,0,0),.06); cyl(2.6,.03,(0,0,.52),hg); tor(2.72,.12,(0,0,.52),wd)
    rz=.32; e=empty((0,0,0)); e.rotation_euler=(0,0,rz)
    cyl(2.2,.16,(0,0,.62),wd,e,(0,0,0),.04); box((3.7,3.7,.62),(0,0,1.0),st,e,.06); z=1.62
    def mir(x,y,ang,m=mi):
        h=empty((x,y,1.31),e); h.rotation_euler=(0,0,ang); cyl(.17,.08,(0,0,.04),br,h); rod((0,0,.05),(0,0,.16),.05,br,h); cyl(.23,.07,(0,0,.33),br,h,(math.pi/2,0,0)); cyl(.2,.03,(0,-.035,.33),m,h,(math.pi/2,0,0))
    mir(1.55,0,-math.pi/2); mir(0,1.55,0)
    h=empty((0,0,1.31),e); h.rotation_euler=(0,0,math.pi/4); box((.62,.05,.5),(0,0,.31),gl,h,.01); box((.7,.12,.08),(0,0,.04),br,h)
    rod((-1.6,0,z),(1.5,0,z),.028,bm,e); rod((0,0,z),(0,1.5,z),.028,bm,e); rod((0,0,z),(0,-1.45,z),.028,bm,e)
    cyl(.26,.5,(-1.62,0,z),dk,e,(0,math.pi/2,0),.03); box((.1,.1,.35),(-1.62,0,1.45),br,e)
    rod((0,-1.35,z),(0,-2.05,z+.0),.13,br,e); rod((0,-2.0,z),(0,-2.16,z),.17,dk,e); rod((0,-1.6,1.3),(0,-1.6,z),.05,br,e)
for w in WHICH: globals()[w](); render(f'/home/user/render/o_{w}.png',int(1200*SC),int(900*SC),SAM)
