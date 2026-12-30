import sys; sys.path.insert(0,'/home/user/render')
from lib import *
import os,random
HALF=145; FPS=24; R=.185; X,Y,Z=2.6,.62,1.45; CZ=1.85   # gas opens up, mixes, then the whole film runs backward
def sim():
    random.seed(8); P=[]; n=0
    while len(P)<84 and n<200000:
        n+=1; s=-1 if len(P)%2 else 1
        c=Vector((s*random.uniform(R+.07,X-R),random.uniform(-Y+R,Y-R),random.uniform(-Z+R,Z-R)))
        if all((c-q[0]).length>2*R+.005 for q in P):
            v=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1)))*2.5; P.append([c,v,s])
    out=[]; SUB=20; h=1/FPS/SUB; open_=14
    for f in range(HALF):
        out.append([tuple(p[0]) for p in P])
        for _ in range(SUB):
            for p in P:
                a=p[0].x; p[0]=p[0]+p[1]*h
                for i,L in enumerate((X,Y,Z)):
                    if p[0][i]>L-R: p[0][i]=L-R; p[1][i]=-abs(p[1][i])
                    if p[0][i]<R-L: p[0][i]=R-L; p[1][i]=abs(p[1][i])
                if f<open_:
                    s=p[2]
                    if p[0].x*s<R+.05: p[0].x=s*(R+.05); p[1].x=s*abs(p[1].x)
            for i in range(len(P)):
                for j in range(i):
                    d=P[i][0]-P[j][0]; l=d.length
                    if 0<l<2*R:
                        u=(P[i][1]-P[j][1]).dot(d)/l
                        if u<0: P[i][1]-=d/l*u; P[j][1]+=d/l*u
                        e=(2*R-l)/2; P[i][0]+=d/l*e; P[j][0]-=d/l*e
    return out,[p[2] for p in P]
def build():
    reset(); world('#c07818',.7); sweep('#f0a326',y=5.5,z=0)
    w=mat('#fff3df',.45,coat=.3); br=mat('#7a3b1a',.5)
    box((2*X+.5,.12,2*Z+.5),(0,Y+.08,CZ),mat('#ffe3ae',.6),None,.03)
    for z in(-1,1): box((2*X+.6,2*Y+.3,.2),(0,0,CZ+z*(Z+.1)),w,None,.07)
    for x in(-1,1): box((.2,2*Y+.3,2*Z+.3),(x*(X+.1),0,CZ),w,None,.07)
    for x in(-1,1): box((.5,1.1,.3),(x*2.1,0,.13),br,None,.08)
    div=box((.08,2*Y-.02,2*Z),(0,0,CZ),br,None,.02)
    q,s=sim(); hot=mat('#e5341d',.32,coat=.5); cold=mat('#2468d4',.32,coat=.5)
    B=[sph(R,(0,0,0),hot if k<0 else cold,seg=32) for k in s]
    # clock
    k=empty((3.95,-.1,3.35)); cyl(.72,.22,(0,0,0),br,k,(math.pi/2,0,0)); cyl(.6,.06,(0,-.12,0),mat('#fffaf0',.4),k,(math.pi/2,0,0))
    for i in range(12):
        a=i*math.pi/6; sph(.03 if i%3 else .05,(math.sin(a)*.49,-.16,math.cos(a)*.49),br,k,seg=12)
    H=[]
    for l,r,c in((.44,.028,'#1b1b2e'),(.29,.04,'#e5341d')):
        e=empty((0,-.19,0),k); rod((0,0,-.06),(0,0,l),r,mat(c,.4),e); H.append(e)
    sph(.06,(0,-.2,0),br,k); rod((3.95,0,0),(3.95,0,2.7),.09,br); cyl(.5,.14,(3.95,0,.07),br)
    area((-6,-8,8),(0,0,1.8),1300,4.5,'#fff2dc'); area((7,-6,4),(0,0,1.8),450,4,'#ffd9b0'); area((0,-3,7.5),(0,0,1),350,3)
    cam((.75,-12.6,3.1),(.55,0,1.95),42)
    return q,B,div,H
def pose(st,f):
    q,B,div,H=st
    for b,c in zip(B,q[f]): b.location=(c[0],c[1],c[2]+CZ)
    u=min(1,max(0,(f-3)/16)); u=u*u*(3-2*u); div.location.z=CZ+u*(2*Z+3.5)
    H[0].rotation_euler=(0,2*math.pi*2*f/(HALF-1)*1.0,0); H[1].rotation_euler=(0,.9+2*math.pi*2*f/(HALF-1)/12,0)
if __name__=='__main__':
    st=build()
    if 'anim' in sys.argv:
        os.makedirs('/home/user/render/mix',exist_ok=True)
        for f in range(HALF): pose(st,f); render(f'/home/user/render/mix/f{f:04d}.png',1280,720,16)
        for f in range(HALF,2*(HALF-1)):
            d=f'/home/user/render/mix/f{f:04d}.png'
            if not os.path.exists(d): os.symlink(f'f{2*(HALF-1)-f:04d}.png',d)
    else:
        for f in(0,11,140): pose(st,f); render(f'/home/user/render/mix_t{f}.png',960,540,16)
