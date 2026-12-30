import sys, os; sys.path.insert(0,'/home/user/render')
from lib import *
N=96; TURNS=5
def ext(f): return .5+.5*math.cos(2*math.pi*f/N)       # 1 = arms out, 0 = arms in
def inert(e): return 1+2.5*(.12+.88*e)**2
W=[1/inert(ext(f+.5)) for f in range(N)]; S=sum(W); ANG=[0]
for w in W: ANG.append(ANG[-1]+2*math.pi*TURNS*w/S)     # same spin total at every moment, so the rate is 1/inertia
def build():
    s=reset(); world('#7d2413',.55); sweep('#c8401d',7,-2.6)
    e=empty((0,0,0)); st=mat('#dfe3ee',.25,.9); dk=mat('#1d2438',.45); teal=mat('#1f9a90',.6)
    base=empty((0,0,-2.6))
    for k in range(5):
        a=k*2*math.pi/5+.3; rod((0,0,.32),(1.15*math.cos(a),1.15*math.sin(a),.2),.09,st,base); sph(.14,(1.15*math.cos(a),1.15*math.sin(a),.14),dk,base)
    cyl(.12,1.2,(0,0,-1.75),st); cyl(.85,.28,(0,0,-1.02),teal,e,bev=.12)
    b,hd,hm=twin(e,(0,0,-.25),'#ffb52e',s=1.12)
    pants=mat('#2b3f86',.75); shoe=mat('#fbf4ea',.5); sk=mat(SKIN,.5,sss=.15)
    for x in(-.28,.28):
        rod((x,-.15,-.8),(x,-.95,-.78),.19,pants,e); sph(.19,(x,-.95,-.78),pants,e); rod((x,-.95,-.78),(x,-1.0,-1.5),.16,pants,e); box((.3,.52,.2),(x,-1.12,-1.62),shoe,e,.08)
    arms=[]
    for q in(-1,1):
        sh=empty((q*.44,-.02,-.02),e); up=cyl(.13,1,(0,0,0),mat('#ffb52e',.75),sh,bev=.05); lo=cyl(.11,1,(0,0,0),sk,sh,bev=.05); el=sph(.135,(0,0,0),mat('#ffb52e',.75),sh); hn=sph(.17,(0,0,0),sk,sh)
        d=empty((0,0,0),sh); cyl(.06,.62,(0,0,0),st,d,(math.pi/2,0,0))
        for y in(-.3,.3): cyl(.27,.2,(0,y,0),dk,d,(math.pi/2,0,0),.05)
        arms.append((q,up,lo,el,hn,d))
    cat=mat('#33302e',.7); k=empty((2.75,-.7,-2.1)); k.rotation_euler=(0,0,-.75); k.scale=(1.35,)*3
    sph(.33,(0,0,.02),cat,k,(.9,.95,1.15)); h=empty((0,-.16,.55),k); sph(.25,(0,0,0),cat,h)
    for q in(-1,1):
        cyl(.09,.2,(q*.14,0,.22),cat,h,bev=0,r2=0); sph(.06,(q*.095,-.2,.04),mat('#d8f060',.3,emit=.3),h); sph(.03,(q*.095,-.25,.04),mat('#101010',.2),h); sph(.09,(q*.12,-.3,-.3),cat,k)
    curve([(0,.25,-.25),(.4,.4,-.3),(.7,.1,-.3),(.6,-.3,-.28)],.06,cat,k)
    area((-5,-7,7),(0,0,-.3),1300,5,'#fff0d8'); area((6,-5,2),(0,0,-.3),420,5,'#ffc0a8'); area((0,5,6),(0,0,0),500,4,'#ffffff')
    cam((0,-13.2,1.5),(0,0,-.65),43); s.render.use_motion_blur=True; s.render.motion_blur_shutter=.35
    return e,arms,h
def span(o,a,b):
    a,b=Vector(a),Vector(b); d=b-a; o.location=(a+b)/2; o.scale=(1,1,d.length); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y')
def pose(st,f,key=None):
    e,arms,h=st; x=ext(f%N); e.rotation_euler=(0,0,ANG[f] if f<=N else ANG[N]+ANG[f-N]) if f>=0 else (0,0,-(ANG[N]-ANG[N+f]))
    for q,up,lo,el,hn,d in arms:
        E=(q*(.28+.42*x),-.30*(1-x),-.32*(1-x)); H=(q*(.0+1.42*x)-q*.16*(1-x),-.68*(1-x),.02-.05*(1-x))
        span(up,(0,0,0),E); span(lo,E,H); el.location=E; hn.location=H; d.location=H
    obs=[e]+[o for a in arms for o in a[1:]]
    if key is not None:
        for o in obs:
            o.keyframe_insert('location',frame=key); o.keyframe_insert('scale',frame=key); o.keyframe_insert('rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler',frame=key)
if __name__=='__main__':
    st=build(); a=sys.argv
    for f in range(-1,N+1): pose(st,f,f)
    if 'anim' in a:
        os.makedirs('/home/user/render/spin',exist_ok=True)
        for f in range(N): C.scene.frame_set(f); render(f'/home/user/render/spin/f{f+1:04d}.png',1280,720,20)
    else:
        for f in(0,24,47): C.scene.frame_set(f); render(f'/home/user/render/spin_t{f}.png',640,360,12)
