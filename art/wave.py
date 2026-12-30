import sys; sys.path.insert(0,'/home/user/render')
from lib import *
import os
NB=13; T=16.0; FPS=24; HALF=193; N0=11; LMAX=3.9   # ball i swings N0+i times in T; second half is the first half played backward
def build():
    s=reset(); world('#5a1c0e',.6); sweep('#c8401d',y=7,z=0)
    wd=mat('#a5622c',.5); st=mat('#f3e6d6',.6); g=mat('#e9ecf5',.25,.9)
    for x in(-3.55,3.55):
        for y in(-1.15,1.15): rod((x,y*1.15,0),(x,y*.15,4.95),.09,wd)
        rod((x,-1.08,1.1),(x,1.08,1.1),.06,wd)
    box((7.6,.5,.2),(0,0,5.03),wd,None,.05)
    cols=['#ffc545','#ffb03a','#ff9a4a','#ff8a66','#ff7a8a','#f07ab8','#c98af0','#9a9cff','#6fb0ff','#5fd0ee','#5fe0c0','#8fe08a','#d0e060']
    B=[]
    for i in range(NB):
        L=LMAX*(N0/(N0+i))**2; x=-3+6*i/(NB-1); p=empty((x,0,4.95)); 
        # two strings hold each ball in one plane
        b=sph(.21,(0,0,-L),mat(cols[i],.3,coat=.6),p); q=[]
        for y in(-.17,.17): q.append(rod((y,0,0),(0,0,-L+.18),.011,st,p))
        for sx in(-1,1):
            sph(.05,(sx*.07,-.18,-L+.05),mat('#ffffff',.3),p,seg=16); sph(.026,(sx*.07,-.222,-L+.05),mat('#1a1412',.2),p,seg=12)
        B.append((p,L,i,q))
    # cat, following the longest ball
    cat=mat('#33302e',.7); k=empty((-4.9,-.9,0)); sph(.42,(0,0,.45),cat,k,(.85,.8,1.1)); h=empty((0,-.05,1.08),k); sph(.3,(0,0,0),cat,h)
    for s_ in(-1,1):
        cyl(.1,.24,(s_*.17,0,.27),cat,h,bev=0,r2=.0); sph(.07,(s_*.11,-.25,.04),mat('#d8f060',.3,emit=.3),h); sph(.034,(s_*.11,-.31,.04),mat('#101010',.2),h); sph(.11,(s_*.17,-.3,.08),cat,k)
    curve([(.3,.15,.12),(.8,.1,.1),(1.0,-.2,.2),(.9,-.4,.5)],.07,cat,k)
    area((-7,-8,9),(0,0,2),1500,5,'#fff0d8'); area((8,-5,5),(0,0,2),500,5,'#ffc8b0'); area((0,4,9),(0,0,2),500,5)
    cam((5.6,-13.6,4.4),(-.25,0,2.3),42)
    return B,h
def pose(st,f):
    B,h=st; t=f/FPS
    for p,L,i,q in B: p.rotation_euler=(.40*math.cos(2*math.pi*(N0+i)*t/T),0,0)
    h.rotation_euler=(0,0,.9+.25*math.cos(2*math.pi*N0*t/T))
if __name__=='__main__':
    st=build()
    if 'anim' in sys.argv:
        os.makedirs('/home/user/render/wave',exist_ok=True)
        for f in range(HALF): pose(st,f); render(f'/home/user/render/wave/f{f:04d}.png',1280,720,16)
        for f in range(HALF,2*(HALF-1)):
            d=f'/home/user/render/wave/f{f:04d}.png'
            if not os.path.exists(d): os.symlink(f'f{2*(HALF-1)-f:04d}.png',d)
    else:
        for f in(0,53): pose(st,f); render(f'/home/user/render/wave_t{f}.png',960,540,16)
