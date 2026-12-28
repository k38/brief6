/* 第5章の作業：あいている南の門を、どうする？（図は上が北、右が東） */
WORKS.minami5=async function(){
 const W=$('#wk');W.classList.add('on');const D='<div class="wkday">ニカイアの北の陣　夜</div>',TI='<path d="M0 0 h100 v70 h-100z" fill="#6f7a58"/><path d="M0 0 H22 Q30 20 24 38 T20 70 H0z" fill="#4a7ea0"/><path d="M26 70 Q40 55 56 60 T100 56 V70z" fill="#565f42"/><path d="M27 20 h38 v28 h-38z" fill="#d8c8a8" stroke="#8a7a5a" stroke-width="3"/><path d="M33 26 h7 v5 h-7z M46 25 h7 v5 h-7z M35 37 h7 v5 h-7z M52 36 h7 v5 h-7z" fill="#a5674c"/><path d="M42 46 h8 v5 h-8z" fill="#ffd25a"/><circle cx="10" cy="10" r="8" fill="#1c2444" opacity=".8"/><path d="M10 3 l2.6 4.4 h-5.2z" fill="#ffd25a"/><text x="10" y="15.4" font-size="7.6" font-weight="700" text-anchor="middle" fill="#fff">北</text>',TE=(x,y,c='#b03028')=>`<path d="M${x-5} ${y+4} l5 -9 l5 9z" fill="${c}" stroke="#e8dcc0" stroke-width="1"/>`,YJ=(p,c='#fff')=>`<path d="${p}" stroke="${c}" stroke-width="2.4" fill="none"/>`;
 await wkAsk(D,'あいている南の門を、どうする？','北にはボエモン、東にはゴドフロワの陣。南の門の前だけは、まだだれもいない。敵は、あすの朝、南の山からおりてくる。（図は、上が北、右が東）',[
  {k:'zen',n:'北の陣をからにして、みんなで南へ動く',svg:NO2D(TI+TE(76,34,'#c8a03a')+'<path d="M38 13 l5 -9 l5 9z M50 13 l5 -9 l5 9z" fill="none" stroke="#e8dcc0" stroke-dasharray="2 2"/>'+YJ('M66 8 Q92 14 88 40 T58 56 M66 57 l-8 -1 l5 -7'))},
  {k:'yama',n:'夜のうちに、山へ攻めこむ',svg:NO2D(TI+TE(42,12)+TE(76,34,'#c8a03a')+YJ('M84 38 Q88 52 74 62 M82 61 l-8 1 l3 -8')+'<circle cx="50" cy="66" r="2.4" fill="#3fc0a8"/><circle cx="60" cy="67" r="2.4" fill="#3fc0a8"/><circle cx="68" cy="66" r="2.4" fill="#3fc0a8"/>')},
  {k:'ok',n:'おくれているレーモンの軍へ、馬で使いを走らせる',svg:NO2D(TI+TE(42,12)+TE(76,34,'#c8a03a')+TE(92,10,'#c8302a')+YJ('M52 9 H82 M76 4 l7 5 l-7 5')+YJ('M94 18 Q98 50 58 55 M66 59 l-8 -4 l7 -5','#ffd25a'))}],
  {zen:'北の門の前が、がらあきになる。町の中の兵がとび出してきて、こんどは後ろからおそわれる。',yama:'知らない山の、まっ暗な道。敵は、わたしたちより、ずっとよく道を知っている。'});
 await wkOk(D,'これだ！','レーモンの軍は、もう近くまで来ている。夜どおし歩けば、夜明けには南の門に着く。ボエモンとゴドフロワは、いつでもかけつけられるように、馬に鞍をつけて待つ。','使いを出す');W.classList.remove('on');
};
