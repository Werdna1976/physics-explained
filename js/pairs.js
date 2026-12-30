/* Entangled pairs: random answers that follow cos^2 of the angle between two filters, and how to draw the equipment. */
window.PR={
agree:d=>Math.cos(d*Math.PI/180)**2,
/* one pair: [left passes, right passes], filters at angles a and b in degrees */
fire:(a,b)=>{const l=Math.random()<.5?1:0;return[l,Math.random()<PR.agree(a-b)?l:1-l]},
filter(x,X,Y,r,a,c="#c79cf0",sq=.42){x.save();x.translate(X,Y);x.scale(sq,1);DR.blob(x,0,0,r*1.12,r*1.12,"#5b6884");DR.blob(x,0,0,r,r,"#241030");x.beginPath();x.arc(0,0,r*.94,0,7);x.clip();x.rotate(a*Math.PI/180);for(let i=-6;i<=6;i++)TW.line(x,[[i*r*.16,-r],[i*r*.16,r]],c,r*.045);x.restore();x.save();x.translate(X,Y);x.scale(sq,1);x.rotate(a*Math.PI/180);TW.line(x,[[0,-r*1.32],[0,-r*1.1]],"#ffc545",r*.12);TW.line(x,[[0,r*1.1],[0,r*1.32]],"#ffc545",r*.12);x.restore()},
source(x,X,Y,s,t){DR.box(x,X-44*s,Y-30*s,88*s,60*s,14*s,"#92307d");DR.box(x,X-54*s,Y-9*s,108*s,18*s,6*s,"#6b1f5c");DR.blob(x,X,Y,17*s,17*s,"#ffe9a8");const p=.5+.5*Math.sin(t*5);x.globalAlpha=.35*p;DR.blob(x,X,Y,28*s,28*s,"#ffc545");x.globalAlpha=1},
photon(x,X,Y,r,t,c="#ffe9a8"){const g=x.createRadialGradient(X,Y,0,X,Y,r*3);g.addColorStop(0,c);g.addColorStop(1,"rgba(255,197,69,0)");x.fillStyle=g;x.fillRect(X-r*3,Y-r*3,r*6,r*6);DR.blob(x,X,Y,r,r,"#fff")},
lamp(x,X,Y,r,v){DR.blob(x,X,Y,r*1.25,r*1.25,"#5b6884");DR.blob(x,X,Y,r,r,v===null?"#1d2440":v?"#7fe0a0":"#ff8f7a");if(v!==null){if(v){TW.line(x,[[X-r*.42,Y+r*.02],[X-r*.1,Y+r*.36],[X+r*.45,Y-r*.34]],"#103a20",r*.2)}else{TW.line(x,[[X-r*.34,Y-r*.34],[X+r*.34,Y+r*.34]],"#4a1208",r*.2);TW.line(x,[[X+r*.34,Y-r*.34],[X-r*.34,Y+r*.34]],"#4a1208",r*.2)}}},
night(x,W,H){const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,"#1a0818");g.addColorStop(1,"#3a1233");x.fillStyle=g;x.fillRect(0,0,W,H)}
};
