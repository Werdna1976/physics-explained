/* Quantum helpers: glow colors, photon colors, energy numbers. */
window.QN={
/* brightness of a hot object at wavelength l (micrometers), temperature T (kelvin), relative */
planck:(l,T)=>{const u=14387.8/(l*T);return u>500?0:1/(Math.pow(l,5)*(Math.exp(u)-1))},
old:(l,T)=>T/(14387.8*Math.pow(l,4)),
peak:T=>2897.8/T,
/* the color a glowing thing looks, as [r,g,b] 0..255, and how strongly it glows in visible light, 0..1 */
bb(T){const t=Math.max(10,T/100);let r=t<=66?255:329.7*Math.pow(t-60,-.1332),g=t<=66?99.47*Math.log(t)-161.12:288.12*Math.pow(t-60,-.0755),b=t>=66?255:t<=19?0:138.52*Math.log(t-10)-305.04;return[r,g,b].map(v=>Math.max(0,Math.min(255,v)))},
vis:T=>Math.max(0,Math.min(1,(T-750)/900)),
css:(c,a=1)=>`rgba(${c.map(v=>Math.round(v)).join(",")},${a})`,
eV:nm=>1239.84/nm,
/* wavelength in nm to a drawable color; ultraviolet and infrared get stand-in colors */
col:nm=>nm<385?"#c9a4ff":nm>745?"#a0473c":LX.css(nm),
/* rainbow band between two x positions, X maps micrometers to pixels */
band(x,X,y,h,a=1){x.save();x.globalAlpha=a;for(let n=380;n<750;n+=5){x.fillStyle=LX.css(n);x.fillRect(X(n/1000),y,X((n+5.6)/1000)-X(n/1000),h)}x.restore()},
rand:(i,s=1)=>{const a=Math.sin(i*127.1+s*311.7)*43758.5453;return a-Math.floor(a)},
wave(x,X,Y,l,len,amp,c,w,ph=0){x.strokeStyle=c;x.lineWidth=w;x.lineCap="round";x.beginPath();for(let i=0;i<=60;i++){const q=i/60,e=Math.sin(Math.PI*q),px=X+q*len,py=Y+Math.sin(q*len/l*6.283+ph)*amp*e;i?x.lineTo(px,py):x.moveTo(px,py)}x.stroke()},
/* a real quantum wave on a line, stepped by the Schrodinger equation (Crank-Nicolson). x runs 0..1 over n points */
sim(n,V){const S={n,V:V||new Float64Array(n),re:new Float64Array(n),im:new Float64Array(n),t:0,abs:null,
 packet(x0,w,k){for(let i=0;i<n;i++){const x=i/(n-1),g=Math.exp(-(((x-x0)/w)**2)/2);S.re[i]=g*Math.cos(k*x);S.im[i]=g*Math.sin(k*x)}S.norm();return S},
 norm(){let s=0;S.re[0]=S.im[0]=S.re[n-1]=S.im[n-1]=0;for(let i=0;i<n;i++)s+=S.re[i]**2+S.im[i]**2;s=1/Math.sqrt(s/(n-1)||1);for(let i=0;i<n;i++){S.re[i]*=s;S.im[i]*=s}},
 P:i=>S.re[i]**2+S.im[i]**2,
 odds(a,b){let s=0;for(let i=Math.round(a*(n-1));i<=Math.round(b*(n-1));i++)s+=S.P(i);return s/(n-1)},
 pick(){let r=Math.random()*S.odds(0,1)*(n-1),i=0;while(i<n-1&&(r-=S.P(i))>0)i++;return i/(n-1)},
 /* units: hbar = mass = 1, so a wave exp(ikx) moves at speed k */
 step(dt,m=1){const h2=(n-1)*(n-1),a=dt*h2/4,cr=new Float64Array(n),ci=new Float64Array(n),dr=new Float64Array(n),di=new Float64Array(n);for(let q=0;q<m;q++){cr[0]=ci[0]=dr[0]=di[0]=0;for(let i=1;i<n-1;i++){const b=dt*S.V[i]/2+2*a,A=S.abs?S.abs[i]*dt/2:0,L=S.re,M=S.im;/* (1+iH/2)f'=(1-iH/2)f, off-diagonal -i a */const Rr=L[i]*(1-A)+b*M[i]-a*(M[i-1]+M[i+1]),Ri=M[i]*(1-A)-b*L[i]+a*(L[i-1]+L[i+1]);/* row: -ia f[i-1] + (1+A+ib) f[i] - ia f[i+1] = R *//* subtract (-ia)*c[i-1]: -(-ia)(cr+ici)= ia*cr - a*ci */const er=1+A-a*ci[i-1],ei=b+a*cr[i-1],E=er*er+ei*ei;cr[i]=-a*ei/E;ci[i]=-a*er/E;const gr=Rr-a*di[i-1],gi=Ri+a*dr[i-1];dr[i]=(gr*er+gi*ei)/E;di[i]=(gi*er-gr*ei)/E}S.re[n-1]=S.im[n-1]=0;for(let i=n-2;i>0;i--){S.re[i]=dr[i]-(cr[i]*S.re[i+1]-ci[i]*S.im[i+1]);S.im[i]=di[i]-(cr[i]*S.im[i+1]+ci[i]*S.re[i+1])}S.t+=dt}}};return S},
/* color for an arrow's direction */
hue:(a,l=62)=>`hsl(${((a*57.2958)%360+360)%360} 85% ${l}%)`,
/* draw |wave|^2 as a filled hill, colored by the arrow's direction */
hill(x,S,X,y,h,o={}){const n=S.n;for(let i=0;i<n-1;i++){const p=S.P(i),q=S.P(i+1);if(p<1e-4&&q<1e-4)continue;x.fillStyle=o.c||QN.hue(Math.atan2(S.im[i],S.re[i]));x.beginPath();const a=X(i/(n-1)),b=X((i+1)/(n-1))+.7;x.moveTo(a,y);x.lineTo(a,y-p*h);x.lineTo(b,y-q*h);x.lineTo(b,y);x.fill()}const L=[];for(let i=0;i<n;i++)L.push([X(i/(n-1)),y-S.P(i)*h]);TW.line(x,L,o.l||"#fff",o.w||3)}
};
