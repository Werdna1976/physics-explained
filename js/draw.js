/* Shared drawing bits: arrows, ovals, eyes, small vehicles */
const DR={
arrow(x,a,b,c,w=8){const t=Math.atan2(b[1]-a[1],b[0]-a[0]),l=Math.hypot(b[0]-a[0],b[1]-a[1]),h=Math.min(w*3.2,l*.7);if(l<4)return;TW.line(x,[a,[b[0]-Math.cos(t)*h*.7,b[1]-Math.sin(t)*h*.7]],c,w);x.fillStyle=c;x.beginPath();x.moveTo(...b);x.lineTo(b[0]-Math.cos(t-.45)*h,b[1]-Math.sin(t-.45)*h);x.lineTo(b[0]-Math.cos(t+.45)*h,b[1]-Math.sin(t+.45)*h);x.fill()},
blob(x,X,Y,a,b,c,r=0){x.fillStyle=c;x.beginPath();x.ellipse(X,Y,a,b,r,0,7);x.fill()},
box(x,X,Y,w,h,r,c){x.fillStyle=c;x.beginPath();x.roundRect(X,Y,w,h,r);x.fill()},
clip(x,W,H,c,r=16){x.beginPath();x.roundRect(0,0,W,H,r);x.clip();x.fillStyle=c;x.fillRect(0,0,W,H)},
car(x,X,Y,s,c){this.box(x,X-s,Y-s*.62,s*2,s*.45,s*.14,c);this.box(x,X-s*.55,Y-s,s*1.05,s*.5,s*.16,c);this.box(x,X-s*.42,Y-s*.9,s*.36,s*.28,s*.06,"#dff0f9");this.box(x,X+s*.02,Y-s*.9,s*.36,s*.28,s*.06,"#dff0f9");for(const q of[-.55,.55]){this.blob(x,X+q*s,Y-s*.17,s*.2,s*.2,"#141a33");this.blob(x,X+q*s,Y-s*.17,s*.08,s*.08,"#fff")}}
};
