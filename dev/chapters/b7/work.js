/* 第2章の作業：車のかべを、どうやぶる？ */
WORKS.kuruma=async function(){
 show('tes','kuruma');const A=SC.tes.api;A.reset();const W=$('#wk');W.classList.add('on');const D=t=>`<div class="wkday">槍をつき出した車${t?'　'+t:''}</div>`,KM=[14,34,54].map(y=>`<path d="M80 ${y-6} h12 v11 h-12z" fill="#8a6844"/><circle cx="83" cy="${y+7}" r="3" fill="#4a3422"/><circle cx="90" cy="${y+7}" r="3" fill="#4a3422"/><path d="M80 ${y-3} H66 M80 ${y+2} H66" stroke="#e8ecf0" stroke-width="1.8"/>`).join('');
 await wkAsk(D(),'車のかべを、どうやぶる？','皇帝の軍の前に、槍をつき出した車がならんでいる。騎士の突撃を、正面から止めるつもりだ。',[
  {k:'mae',n:'もっと速く走って、正面からつきやぶる',svg:NO2D(KM+[16,36,56].map(y=>KB2D(28,y)).join('')+'<path d="M40 35 H60 M54 29 l7 6 l-7 6" stroke="#fff" stroke-width="2.4" fill="none"/>')},
  {k:'matu',n:'車がこわれるまで、遠くで待つ',svg:NO2D(KM+KB2D(16,24)+KB2D(16,48)+'<path d="M36 24 h16 l-6 10 l6 10 h-16 l6 -10z" fill="#e8dcc0" stroke="#8a6a3a" stroke-width="2"/>')},
  {k:'ok',n:'左右に分かれて、横からまわりこむ',svg:NO2D(KM+KB2D(22,24)+KB2D(22,48)+'<path d="M34 18 Q60 -4 92 5 M86 0 l7 5 l-7 5 M34 54 Q60 74 92 66 M86 61 l7 5 l-7 4" stroke="#fff" stroke-width="2.2" fill="none"/>')}],
  {mae:'走ってきたいきおいのまま、馬が槍にささってしまう。それこそ、皇帝が待っていることだ。',matu:'遠い国から来た軍は、食べ物が少ない。待てば待つほど、こちらが苦しくなる。'});
 await wkOk(D(),'これだ！','車は重くて、すぐには向きを変えられない。強いのは正面だけだ。横へまわってしまえば、ただの荷車と同じになる。','まわりこむ');
 const PL=['左の隊','右の隊','はさみうち'];for(let i=0;i<3;i++){let ok=false;while(!ok){ok=await wkGauge(D(PL[i]),['まずは左の隊。槍のとどかない所を、大きくまわる。印が緑の所に来たら、合図しよう。','つぎは右の隊。左と、足なみをそろえて。','車のうしろへ、両がわから、いっせいに！'][i],2.2+i*.4,'行け！',[['ドドドッ','ドドドドッ','ガシャーン！'][i],'ばらばら…']);await A.mawaru(i,ok);
   if(!ok){wkSet(`${D(PL[i])}<p class="ng">隊が、のびてしまった。もう一度。</p>`);await wait(800);}else await wait(300);}}
 wkSet(`${D()}<b class="t">車のかべを、やぶった！</b><p>車を守っていた兵は、うしろからおそわれて、くずれていった。</p><button class="wkgo" data-v="1">つぎへ</button>`);await wkWait('button');W.classList.remove('on');
};
