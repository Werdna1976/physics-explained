import sys; sys.path.insert(0,'/home/user/render')
from lib import *
N=96; PUSH=22; VC=.03; VA=.07  # couch is heavier, so it leaves more slowly
def build():
    s=reset(); world('#5a1c0e',.5)
    bpy.ops.mesh.primitive_plane_add(size=80,location=(0,9,0),rotation=(math.pi/2,0,0)); C.object.data.materials.append(mat('#b8371a',.9))
    random.seed(11); st=mat('#fff1dc',.5,emit=.35); wr=mat('#ffd9c8',.6)
    for i in range(34):
        x,z,y=random.uniform(-9.5,9.5),random.uniform(-4.6,5),random.uniform(3,7.5)
        sph(random.choice((.06,.08,.12)),(x,y,z),st,seg=16)
        if i%5==0: rod((x,y,z),(x,y,9),.008,wr)
    # planet corner
    p=sph(5.2,(-7.6,5.5,-6.6),mat('#ffb52e',.6),seg=96); tor(6.6,.22,(-7.6,5.5,-6.6),mat('#ffe2a8',.5),None,(1.25,.25,0)); 
    # couch
    ce=empty((0,0,0)); c=empty((0,0,0),ce); g=mat('#1f8f86',.7); g2=mat('#27a89d',.7); leg=mat('#7a4a22',.5)
    box((3.3,1.25,.5),(0,0,-.25),g,c,.12); box((3.3,.42,1.5),(0,.6,.35),g,c,.18)
    for x in(-1.72,1.72): box((.45,1.3,1.05),(x,0,.08),g,c,.18)
    for x in(-.77,.77): box((1.46,1.05,.36),(x,-.08,.14),g2,c,.14); box((1.42,.3,.95),(x,.33,.62),g2,c,.14)
    for x in(-1.5,1.5):
        for y in(-.45,.45): cyl(.08,.36,(x,y,-.66),leg,c)
    cat=mat('#33302e',.7); k=empty((.55,-.15,.62),c)   # the cat did not agree to this
    sph(.33,(0,0,0),cat,k,(1.35,.9,.85)); h=empty((-.42,-.12,.3),k); sph(.24,(0,0,0),cat,h)
    for q in(-1,1): 
        o=cyl(.09,.2,(q*.13,0,.22),cat,h,bev=0,r2=.0); sph(.055,(q*.09,-.2,.03),mat('#d8f060',.3,emit=.3),h); sph(.027,(q*.09,-.245,.03),mat('#101010',.2),h)
    curve([(.4,.05,0),(.75,0,.1),(.85,0,.5),(.7,0,.7)],.06,cat,k)
    # astronaut
    ae=empty((0,0,0)); a=empty((0,0,0),ae); wh=mat('#fbf4ea',.45,coat=.3); org=mat('#ffb52e',.5)
    e,hd,hm=twin(a,(0,0,0),'#fbf4ea',s=1.05)
    gl=mat('#ffffff',.0,trans=1); gl.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.03; o=sph(.72,(0,0,.74),gl,a,seg=64); o.visible_shadow=False
    tor(.45,.09,(0,0,.24),org,a); box((.75,.35,.85),(0,.5,-.12),wh,a,.12)
    arms=[]
    for y in(-.33,.33):
        ar=empty((-.3,y,.02),a); cyl(.13,.85,(-.42,0,0),wh,ar,(0,math.pi/2,0),.1); sph(.17,(-.9,0,0),org,ar); arms.append(ar)
    legs=[]
    for y in(-.2,.2):
        l=empty((.05,y,-.55),a); cyl(.16,.75,(0,0,-.36),wh,l,bev=.1); box((.42,.28,.2),(-.06,0,-.8),org,l,.08); legs.append(l)
    area((-6,-8,8),(0,0,0),1500,5,'#fff0d8'); area((7,-6,2),(0,0,0),500,5,'#ffb8a0'); area((0,4,7),(0,0,0),500,4,'#ffffff')
    cam((0,-15.5,1.1),(0,0,.25),44)
    return ce,c,ae,a,arms,legs
def pose(st,f):
    ce,c,ae,a,arms,legs=st; u=max(0,f-PUSH); w=min(1,max(0,(f-PUSH+7)/7)) if f<PUSH else 1
    ext=.5-.5*math.cos(math.pi*w)            # arms straighten during the push
    ce.location=(-1.0-VC*u,0,-.15); c.rotation_euler=(0,-.0011*u,.12)
    ae.location=(1.72+.42*ext+VA*u,-.1,.35+.0*u); a.rotation_euler=(0,.10+.0075*u,-.32)
    for i,ar in enumerate(arms): ar.scale=(.55+.45*ext,1,1) if f<PUSH+4 else (1,1,1); ar.rotation_euler=(0,.05+min(.5,.012*u)*(1 if i else -1),0)
    for i,l in enumerate(legs): l.rotation_euler=(0,-.25+.2*i+min(.3,.006*u)*(1 if i else -1),0)
if __name__=='__main__':
    st=build(); a=sys.argv
    if 'anim' in a:
        import os; os.makedirs('/home/user/render/shove',exist_ok=True)
        for f in range(N): pose(st,f); render(f'/home/user/render/shove/f{f+1:04d}.png',1280,720,20)
    elif 'still' in a: pose(st,46); render('/home/user/render/shove_still.png',1600,900,64)
    else:
        for f in(8,60): pose(st,f); render(f'/home/user/render/shove_t{f}.png',800,450,12)
