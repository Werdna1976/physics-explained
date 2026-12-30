/* Space: pre-painted galaxies, a deep-space backdrop, star colors by temperature. */
window.CO={
r(i,s){const a=Math.sin(i*127.1+s*311.7)*43758.5453;return a-Math.floor(a)},
_s:{},
/* galaxy sprite. kind: s spiral, b barred, e elliptical, i irregular */
sprite(kind,seed,tint){const key=kind+seed+(tint||"");if(CO._s[key])return CO._s[key];const S=360,c=document.createElement("canvas");c.width=c.height=S;const x=c.getContext("2d"),R=CO.r,m=S/2;x.globalCompositeOperation="lighter";const dot=(X,Y,r,col,a)=>{const g=x.createRadialGradient(X,Y,0,X,Y,r);g.addColorStop(0,col);g.addColorStop(1,"rgba(0,0,0,0)");x.globalAlpha=a;x.fillStyle=g;x.fillRect(X-r,Y-r,2*r,2*r)};
if(kind==="e"){dot(m,m,m*.95,tint||"#ffcf95",.55);dot(m,m,m*.55,"#ffe2b8",.7);dot(m,m,m*.22,"#fff6e2",1)}
else if(kind==="i"){for(let i=0;i<160;i++){const a=R(i,seed)*6.28,r=Math.pow(R(i,seed+1),.7)*m*.7;dot(m+Math.cos(a)*r*1.2,m+Math.sin(a)*r*.8+Math.sin(a*3)*12,4+R(i,seed+2)*20,i%4?(tint||"#8fc0ff"):"#ff9ad0",.22)}}
else{const arms=2+seed%2,tw=3.1+R(seed,3)*1.5;dot(m,m,m*.95,tint||"#5a7ae0",.34);dot(m,m,m*.55,"#c9a8ff",.22);for(let i=0;i<1500;i++){const u=Math.pow(R(i,seed),.62),r=u*m*.93,a=(i%arms)*6.283/arms+u*tw*1.9+(R(i,seed+1)-.5)*(1.05-.35*u),q=R(i,seed+2);dot(m+Math.cos(a)*r,m+Math.sin(a)*r,q>.97?9:2+q*5,q>.965?"#ff7ab8":u<.35?"#ffe0b0":(tint||(q>.5?"#a8c8ff":"#dfe8ff")),q>.965?.7:.42)}
if(kind==="b")for(let i=0;i<70;i++){const t=(i/69-.5)*m*.75;dot(m+t,m+Math.sin(i)*3,13,"#ffd9a0",.16)}
dot(m,m,m*.34,"#ffe0a8",.75);dot(m,m,m*.14,"#fffaf0",1)}
return CO._s[key]=c},
/* draw a galaxy: size r, tilt 0..1 squash, rotation, spin */
gal(x,X,Y,r,o={}){const s=CO.sprite(o.k||"s",o.s||1,o.t);x.save();x.translate(X,Y);if(o.a!==undefined)x.globalAlpha*=o.a;x.globalCompositeOperation="lighter";x.rotate(o.rot||0);x.scale(1,o.q||.55);x.rotate(o.spin||0);x.drawImage(s,-r,-r,2*r,2*r);x.restore()},
/* deep space: gradient, colored haze, stars */
sky(x,W,H,o={}){const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,o.a||"#070a1e");g.addColorStop(1,o.b||"#141a44");x.fillStyle=g;x.fillRect(0,0,W,H);if(!o.plain){for(const[u,v,r,c]of[[.2,.25,.5,"#4a3ad0"],[.8,.75,.55,"#a03a90"],[.65,.15,.35,"#1f6ac0"]]){const q=x.createRadialGradient(u*W,v*H,0,u*W,v*H,r*W);q.addColorStop(0,c+"30");q.addColorStop(1,c+"00");x.fillStyle=q;x.fillRect(0,0,W,H)}}const n=o.n===undefined?140:o.n;for(let i=0;i<n;i++){const b=CO.r(i,5);x.globalAlpha=.25+.7*b;x.fillStyle=["#fff","#cfe0ff","#ffe2b8","#fff","#ffd0c0"][i%5];const s=b>.94?2.4:b>.7?1.7:1.1;x.fillRect(CO.r(i,1)*W,CO.r(i,2)*H,s,s)}x.globalAlpha=1},
/* color of a glowing body at T kelvin */
heat(T){T=Math.max(1000,Math.min(40000,T))/100;let r,g,b;if(T<=66){r=255;g=99.47*Math.log(T)-161.12;b=T<=19?0:138.52*Math.log(T-10)-305.04}else{r=329.7*Math.pow(T-60,-.1332);g=288.12*Math.pow(T-60,-.0755);b=255}const h=v=>Math.round(Math.max(0,Math.min(255,v))).toString(16).padStart(2,"0");return"#"+h(r)+h(g)+h(b)},
/* a star with a glow */
star(x,X,Y,r,c,o={}){const g=x.createRadialGradient(X,Y,r*.3,X,Y,r*(o.h||3));g.addColorStop(0,c);g.addColorStop(.33,c+"70");g.addColorStop(1,c+"00");x.save();x.globalAlpha*=o.a===undefined?1:o.a;x.fillStyle=g;const R=r*(o.h||3);x.fillRect(X-R,Y-R,2*R,2*R);const q=x.createRadialGradient(X,Y,0,X,Y,r);q.addColorStop(0,"#ffffff");q.addColorStop(.55,c);q.addColorStop(1,c);x.fillStyle=q;x.beginPath();x.arc(X,Y,r,0,7);x.fill();x.restore()}};
