import sys; sys.path.insert(0,'/home/user/render')
from lib import *
import numpy as np
LAM,DS,L=1.05,3.3,8.2; K=2*math.pi/LAM; HW=7.2; Y0=-3.4; AMP=.17
S1=(-DS/2,0.);S2=(DS/2,0.)
def field(x,y,ph):
    x=np.asarray(x,float);y=np.asarray(y,float)
    inc=AMP*np.cos(K*y-ph)*(1-np.exp(-((y-Y0)/.35)**2)*0)
    out=0
    for sx,sy in(S1,S2):
        r=np.hypot(x-sx,y-sy); ob=np.clip((y-sy)/np.maximum(r,.05),0,1)
        out=out+AMP*1.25*np.cos(K*r-ph)/np.sqrt(1+r*.42)*(.35+.65*ob)
    return np.where(y<0,inc,out)
def avg(x,y): return sum(field(x,y,p)**2 for p in np.linspace(0,2*math.pi,24,endpoint=False))/24
def build():
    s=reset(); world('#16306f',.45)
    sweep('#13307a',y=L+6,z=-2.2)
    # water
    nx,ny=360,290; X=np.linspace(-HW,HW,nx);Y=np.linspace(Y0,L,ny); gx,gy=np.meshgrid(X,Y)
    v=np.stack([gx.ravel(),gy.ravel(),np.zeros(nx*ny)],1)
    a=(np.arange(ny-1)[:,None]*nx+np.arange(nx-1)[None]).ravel(); f=np.stack([a,a+1,a+nx+1,a+nx],1)
    me=D.meshes.new('w');me.from_pydata(v.tolist(),[],f.tolist());me.update();o=D.objects.new('w',me);C.collection.objects.link(o)
    me.materials.append(mat('#1f8fe0',.12,coat=.6)); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    # tray
    tr=mat('#f4efe4',.5)
    box((2*HW+1.1,L-Y0+1.1,.5),(0,(L+Y0)/2,-1.15),tr,bev=.12)
    for x in(-HW-.28,HW+.28): box((.55,L-Y0+1.1,1.75),(x,(L+Y0)/2,-.4),tr,bev=.14)
    box((2*HW+1.1,.55,1.3),(0,Y0-.28,-.65),tr,bev=.14)
    # wall with two gaps
    red=mat('#e4572e',.5); g=.62; h=1.7; z=-.05
    e1=-DS/2-g/2; box((e1+HW,.36,h),((e1-HW)/2,0,z),red,bev=.08); box((HW+e1,.36,h),(-(e1-HW)/2,0,z),red,bev=.08); box((DS-g,.36,h),(0,0,z),red,bev=.08)
    # screen with the time-averaged brightness on it
    W=1024; xs=np.linspace(-HW,HW,W); I=avg(xs,np.full(W,L)); I=(I/I.max()); I=I**1.1
    c0=np.array(lin('#0a1a4a')[:3]);c1=np.array(lin('#ffc02e')[:3]); im=D.images.new('s',W,4,float_buffer=True)
    px=np.ones((4,W,4),np.float32); px[:,:,:3]=c0+(c1-c0)*I[None,:,None]; im.colorspace_settings.name='Linear Rec.709'; im.pixels.foreach_set(px.ravel()); im.update()
    m=mat('#ffffff',.6); n=m.node_tree; t=n.nodes.new('ShaderNodeTexImage'); t.image=im; p=n.nodes['Principled BSDF']
    n.links.new(t.outputs[0],p.inputs['Base Color']); n.links.new(t.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=.55
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,L+.02,1.75),rotation=(math.pi/2,0,0)); q=C.object; q.scale=(2*HW,3.9,1); q.data.materials.append(m)
    box((2*HW+1.1,.5,4.7),(0,L+.3,1.5),tr,bev=.14)
    # ducks
    ds=[]
    yb=5.2; xs=np.linspace(0,6,4001); A=avg(xs,np.full(4001,yb)); lo=np.argmin(np.where((xs>2.3)&(xs<4.9),A,9)); 
    for x,ang in((0.0,2.6),(-float(xs[lo]),2.2),(1.75,3.6)):
        e=empty((x,yb,0)); y=mat('#ffcf1f',.35,coat=.4); b=empty((0,0,0),e); b.rotation_euler=(0,0,ang)
        sph(.46,(0,0,.17),y,b,(1.25,.95,.78)); sph(.3,(.38,0,.66),y,b); sph(.2,(-.52,0,.34),y,b,(1.2,.8,.7)); sph(.13,(.7,0,.62),mat('#ff7a1a',.4),b,(1.2,1,.45))
        for q in(-1,1): sph(.05,(.58,q*.17,.75),mat('#111111',.2),b); sph(.24,(-.08,q*.4,.22),y,b,(1.1,.4,.65))
        ds.append((e,x,yb))
    # Thomas Young, watching from the side
    e,hd,hm=twin(None,(HW+1.9,4.3,1.0),'#7a3fb0','#d9d4c8',1.75); e.rotation_euler=(0,0,-.75)
    wh=mat('#ffffff',.6); cyl(1.05,3,(HW+1.9,4.3,-1.6),mat('#c98a3c',.6),bev=.1)
    for i,(a,b) in enumerate(((0,.2),(.1,.1),(-.1,.1),(0,.02))): sph(.12,(a,-.4,b),wh,e,(1,.6,.9),20)
    area((-9,-6,13),(0,3,0),1500,6,'#fff1dc'); area((10,-4,9),(0,3,0),500,7,'#a9c8ff'); area((0,L-1,9),(0,2,0),350,5,'#ffffff')
    cam((1.0,-13.4,11.4),(1.0,3.2,.1),36)
    return me,gx.ravel(),gy.ravel(),ds
def pose(st,fr,N):
    me,x,y,ds=st; ph=2*math.pi*fr/N
    z=field(x,y,ph); co=np.stack([x,y,z],1); me.vertices.foreach_set('co',co.ravel()); me.update()
    for e,dx,dy in ds:
        h=1e-2; f=lambda a,b: float(field(a,b,ph)); e.location.z=f(dx,dy)
        e.rotation_euler=(math.atan((f(dx,dy+h)-f(dx,dy-h))/(2*h))*.7,-math.atan((f(dx+h,dy)-f(dx-h,dy))/(2*h))*.7,0)
if __name__=='__main__':
    a=sys.argv; st=build(); N=60
    if 'anim' in a:
        import os; os.makedirs('tank',exist_ok=True)
        for fr in range(N): pose(st,fr,N); render(f'/home/user/render/tank/f{fr+1:04d}.png',1280,720,24)
    elif 'still' in a: pose(st,8,N); render('/home/user/render/tank_still.png',1920,1080,96)
    else: pose(st,8,N); render('/home/user/render/tank_test.png',960,540,16)
