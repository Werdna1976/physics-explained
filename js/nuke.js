/* Nuclei and particles: shaded balls, packed clusters, element names. */
window.NK={
C:{p:["#ffb39c","#d9431c","#8c220a"],n:["#ffffff","#a9b8d8","#66769c"],e:["#d8f0ff","#2f8fe0","#125a9c"],r:["#ffb3a8","#e0321c","#8a1408"],g:["#c8f7c0","#2fa83a","#12631c"],b:["#b9ccff","#2f5fe0","#14307f"],y:["#fff3c0","#f0b020","#9a6500"],v:["#f0d6ff","#a45ad8","#5a2590"],k:["#e8ecf6","#8d96b3","#4b5472"]},
ball(x,X,Y,r,c,t,o={}){const q=NK.C[c]||c,g=x.createRadialGradient(X-r*.35,Y-r*.4,r*.08,X,Y,r);g.addColorStop(0,q[0]);g.addColorStop(.45,q[1]);g.addColorStop(1,q[2]);x.save();if(o.a!==undefined)x.globalAlpha=o.a;x.fillStyle=g;x.beginPath();x.arc(X,Y,r,0,7);x.fill();if(t)TW.text(x,t,X,Y+r*.05,o.c||(c==="n"||c==="y"?"#16203c":"#fff"),r*(o.s||1.1),"center",800);x.restore()},
glow(x,X,Y,r,c,a=.6){const g=x.createRadialGradient(X,Y,0,X,Y,r);g.addColorStop(0,c);g.addColorStop(1,c+"00");x.save();x.globalAlpha*=a;x.fillStyle=g;x.fillRect(X-r,Y-r,2*r,2*r);x.restore()},
/* n balls of radius 1 packed into a clump; returns [x,y,z] back to front */
_p:{},pack(n){if(NK._p[n])return NK._p[n];const R=(i,s)=>{const a=Math.sin(i*127.1+s*311.7)*43758.5453;return a-Math.floor(a)-.5},P=[];for(let i=0;i<n;i++)P.push([R(i,1)*4,R(i,2)*4,R(i,3)*4]);const m=n>90?60:160;for(let k=0;k<m;k++)for(let i=0;i<n;i++){for(let a=0;a<3;a++)P[i][a]*=.985;for(let j=0;j<i;j++){const d=[0,1,2].map(a=>P[i][a]-P[j][a]),L=Math.hypot(...d)||.01;if(L<1.8)for(let a=0;a<3;a++){const u=d[a]/L*(1.8-L)/2;P[i][a]+=u;P[j][a]-=u}}}return NK._p[n]=P.map((p,i)=>[...p,i]).sort((a,b)=>a[2]-b[2])},
/* draw a nucleus of Z protons and N neutrons, ball radius r */
nucleus(x,X,Y,Z,N,r,o={}){const n=Z+N,s=o.s||0;for(const[a,b,c,i]of NK.pack(n)){const p=Math.floor((i+1)*Z/n)>Math.floor(i*Z/n),j=s?Math.sin(i*9.7+(o.t||0)*31)*s:0;NK.ball(x,X+(a+j)*r,Y+(b+(s?Math.cos(i*5.3+(o.t||0)*37)*s:0))*r,r,p?"p":"n",o.sign&&p?"+":"")}},
EL:["","Hydrogen","Helium","Lithium","Beryllium","Boron","Carbon","Nitrogen","Oxygen","Fluorine","Neon","Sodium","Magnesium","Aluminum","Silicon","Phosphorus","Sulfur","Chlorine","Argon","Potassium","Calcium"],
night(x,W,H){const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,"#0a1a08");g.addColorStop(1,"#1f4014");x.fillStyle=g;x.fillRect(0,0,W,H)}
};
