import sys; sys.path.insert(0,'/home/user/render')
from lib import *
import mathutils, os
N=96; RP=2.0; TOP=3.02; RO=3.72   # planet, mountain top, orbit
def ground(d,peak=True):
    n=mathutils.noise.fractal(d*1.25+Vector((3.1,1.7,.4)),1,2,4)
    h=max(0,n-.02)*.16
    a=math.acos(max(-1,min(1,d.z)))
    m=1.04*math.exp(-(a/.235)**2)*(1+.10*mathutils.noise.noise(d*9)*min(1,a/.12)) if peak else 0
    return n,h,m
def build():
    s=reset(); world('#7a3018',.8)
    bpy.ops.mesh.primitive_plane_add(size=90,location=(0,11,0),rotation=(math.pi/2,0,0)); C.object.data.materials.append(mat('#b8371a',.9))
    random.seed(5); st=mat('#fff1dc',.5,emit=.35)
    for i in range(40):
        x,z,y=random.uniform(-11,11),random.uniform(-5.6,6),random.uniform(4,9)
        if x*x+z*z>30: sph(random.choice((.06,.08,.12)),(x,y,z),st,seg=16)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=7,radius=1); o=C.object; me=o.data
    for c in('#2a8fc4','#6aa84f','#8a6a55','#ffffff'): me.materials.append(mat(c,.6 if c=='#2a8fc4' else .85))
    info=[]
    for v in me.vertices:
        d=v.co.normalized(); n,h,m=ground(d); info.append((n,h,m)); v.co=d*(RP+h+m)
    for p in me.polygons:
        k=[info[i] for i in p.vertices]; n=sum(q[0] for q in k)/3; m=sum(q[2] for q in k)/3; z=abs(p.center.normalized().z) if p.center.z<0 else 0
        p.material_index=3 if m>.62 or z>.93 else 2 if m>.2 else 1 if n>.02 or m>.03 else 0; p.use_smooth=True
    tk=mat('#6b4a2b'); lf=mat('#3f8a4a',.8)
    for th,ph in((.62,-1.9),(.8,-1.3),(1.15,-1.05),(1.0,-2.1),(1.45,-2.4),(1.3,-1.6),(.75,-.7),(1.7,-.9)):
        d=Vector((math.sin(th)*math.cos(ph),math.sin(th)*math.sin(ph),math.cos(th))); n,h,m=ground(d); e=empty(d*(RP+h+m-.02)); e.rotation_mode='QUATERNION'; e.rotation_quaternion=d.to_track_quat('Z','Y')
        cyl(.025,.12,(0,0,.05),tk,e,bev=0,seg=12); cyl(.12,.32,(0,0,.24),lf,e,bev=0,r2=.005,seg=24)
    # cannon
    c=empty((.12,-.02,TOP-.02)); ir=mat('#2b2d3a',.35,.6); wd=mat('#a5622c',.6)
    lathe([(0,-.3),(.10,-.3),(.125,-.24),(.10,-.16),(.085,.2),(.075,.3),(.1,.31),(.1,.37),(.06,.37),(.055,.2),(0,.2)],(0,0,.17),ir,c,(0,math.pi/2,0))
    for y in(-.12,.12): tor(.1,.024,(-.03,y,.1),wd,c,(math.pi/2,0,0)); cyl(.03,.04,(-.03,y,.1),wd,c,(math.pi/2,0,0))
    # gunner
    g=empty((-.42,-.05,TOP+.04)); e,h,hm=twin(g,(0,0,0),'#ffb52e',s=.35); e.rotation_euler=(0,0,.5)
    # failed shots: arcs that come down
    wh=mat('#ffe2c4',.5,emit=.25)
    for v in(.62,.83):
        p=Vector((.4,0,TOP+.14)); u=Vector((v/math.sqrt(p.z),0,0)); pts=[]; dt=.02
        for i in range(2000):
            r=p.length
            if r<RP+.03: break
            u+=-p/r**3*dt; p=p+u*dt; pts.append(tuple(p))
        for q in pts[::max(1,len(pts)//(9 if v<.7 else 17))]: sph(.032,q,wh,seg=12)
    # orbit track
    for i in range(60): a=2*math.pi*i/60; sph(.026,(RO*math.sin(a),0,RO*math.cos(a)),wh,seg=12)
    # penguin holding on at the bottom, not needing to
    pe=empty((.0,-.25,-RP-.04)); pe.rotation_euler=(math.pi,0,0); pe.scale=(1.35,)*3; bk=mat('#22242e',.5); w=mat('#ffffff',.6); og=mat('#ffb52e',.5)
    sph(.2,(0,0,.24),bk,pe,(1,.9,1.25)); sph(.17,(0,.06,.22),w,pe,(.9,.85,1.15)); sph(.14,(0,0,.54),bk,pe); sph(.1,(0,.055,.52),w,pe,(.95,.85,.85))
    cyl(.035,.12,(0,.17,.52),og,pe,(-math.pi/2,0,0),bev=0,r2=.004,seg=20)
    for x in(-1,1): sph(.02,(x*.045,.135,.56),bk,pe,seg=12); sph(.06,(x*.08,.08,.02),og,pe,(1,1.4,.4)); o=sph(.1,(x*.2,0,.28),bk,pe,(.35,.7,1.5)); o.rotation_euler=(0,x*-.5,0)
    b=empty(); b.scale=(1.4,)*3; red=mat('#ffd23f',.3,coat=.5); sph(.15,(0,0,0),red,b); bk2=mat('#1a1412',.2); ww=mat('#ffffff',.3)
    for x in(-.055,.055): sph(.045,(x,-.125,.04),ww,b,seg=20); sph(.023,(x+.01,-.163,.04),bk2,b,seg=16)
    curve([(-.05,-.14,-.045),(-.02,-.148,-.065),(.02,-.148,-.065),(.05,-.14,-.045)],.01,mat('#7a2f1e',.6),b)
    tr=[sph(.085*(1-i/9),(0,0,0),mat('#ffd9a0',.5,emit=.3),seg=16) for i in range(8)]
    area((-7,-8,8),(0,0,0),1700,5,'#fff0d8'); area((8,-6,1),(0,0,0),500,5,'#ffb8a0'); area((0,5,8),(0,0,0),500,4); area((-3,-9,-7),(0,0,-1),650,5,'#ffe0c8')
    cam((0,-17.5,2.2),(0,0,.08),44)
    return g,e,h,b,tr
def pose(st,f):
    g,e,h,b,tr=st; a=2*math.pi*(f+30)/N
    P=lambda a:(RO*math.sin(a),0,RO*math.cos(a))
    b.location=P(a); b.rotation_euler=(0,math.sin(a)*.25,0)
    for i,t in enumerate(tr): t.location=P(a-.085*(i+1.6))
    d=(a+.04+math.pi)%(2*math.pi)-math.pi; dk=math.exp(-(d/.30)**2)
    g.scale=(1+.12*dk,1+.12*dk,1-.42*dk); h.rotation_euler=(.12*dk,0,-.5+.7*math.sin(a))
if __name__=='__main__':
    st=build(); a=sys.argv
    if 'anim' in a:
        os.makedirs('/home/user/render/orbit',exist_ok=True)
        for f in range(N): pose(st,f); render(f'/home/user/render/orbit/f{f+1:04d}.png',1280,720,20)
    else:
        for f in(8,64): pose(st,f); render(f'/home/user/render/orbit_t{f}.png',960,540,16)
