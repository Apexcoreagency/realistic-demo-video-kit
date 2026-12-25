// Showcase: 32 seconds that walk through the kit's devices and app screens.
// Built by build.sh. Each block shows how to time a screen with (t, a) and move the camera.
const pill=(t,at,txt,top=222,bg='#000',col='#fff')=>C(top,`<div class="pill" style="background:${bg};color:${col};font-size:38px;padding:16px 28px;${pop(t,at,0.3,14)}">${txt}</div>`);
const SCENES=[
  // 0–4 s: update notifications pile up on a lock screen
  {a:0,b:4,f:t=>deskBg()+phone(t,0,lockScreen(t,0.4),{dark:true})+pill(t,0.3,'🔔 Your tools update every week')},
  // 4–16 s: one laptop: a real clip plays on YouTube, then Zapier, then Make fails
  {a:4,b:16,f:t=>{let scr,cur='',chip='';
    if(t<8){const fr=1+Math.min(119,Math.floor((t-4)*30));
      scr=browser(['<span style="color:#FF0033">▶</span>&nbsp;Automation tutorial','New Tab'],0,'youtube.com/watch?v=tutorial',ytPage(t,fr,lerp(0.05,0.3,(t-4)/4),false));
      chip=pill(t,4.6,'📺 You learn from a tutorial…',1110);}
    else if(t<12){cur=cursor(t,[[8.25,480,470],[8.95,700,210]],[9.0]);
      scr=browser(['YouTube','<span style="color:#FF4F00">✱</span>&nbsp;Zap editor'],1,'zapier.com/editor',zapEditor(t,8.3))+cur;
      chip=t>=9.75?pill(t,9.75,'🤔 …but the option is gone',1110):'';}
    else{cur=t<14.56?cursor(t,[[12.2,520,520],[13.35,96,586]],[13.5]):cursor(t,[[14.56,96,586],[15.6,330,382]],[]);
      scr=browser(['YouTube','Zapier','<span style="color:#6D00CC">◆</span>&nbsp;Scenario | Make'],2,'make.com/scenarios/new',makeEditor(t,12.2))+cur;
      chip=t>=14.6?pill(t,14.6,'❌ The tutorial doesn\'t match anymore',1110,'#C8102E'):'';}
    return deskBg()+laptop(t,4,scr,[[4,1,0,0],[4.6,1.35,174,-49],[7.6,1.35,174,-49],[8.0,1.05,0,0],[9.3,1.05,0,0],[9.6,1.45,-258,-38],[11.8,1.45,-258,-38],[12.1,1.15,22,-58],[14.56,1.15,22,-58],[14.95,1.4,22,-58]])+chip;}},
  // 16–20 s: a community answers in Discord
  {a:16,b:20,f:t=>deskBg()+phone(t,16,discordScr(t,16.4),{dark:true})+pill(t,16.2,'💬 Communities have the answers')},
  // 20–24 s: a Reddit reply gets upvoted and the post is marked solved
  {a:20,b:24,f:t=>deskBg()+phone(t,20,redditThread(t,20.4))+pill(t,20.2,'💡 Answers you won\'t find in a tutorial')},
  // 24–28 s: a client chat, labelled EXAMPLE CHAT inside the screen
  {a:24,b:28,f:t=>deskBg()+phone(t,24,waScr(t,24.4))+pill(t,24.2,'🧠 Understand the problem first')},
  // 28–32 s: the call to action is demonstrated: a DM is typed and sent
  {a:28,b:32,f:t=>deskBg()+phone(t,28,dmScr(t,28.4,{name:'Your Name',handle:'@yourhandle'}))+pill(t,28.2,'📩 DM me to join')},
];
