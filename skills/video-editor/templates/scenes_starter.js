// Your video's scenes. Each scene: {a: start seconds, b: end seconds, f: t => HTML for time t}.
// Helpers: C(top, html) centres html at a height; pop(t, at) animates an element in at time `at`;
// deskBg(), phone(t, at, screen), laptop(t, at, screen, camKeys), browser(tabs, activeTab, url, content)
// and every app screen in screens.js. Times are seconds on your edited video's timeline.
const SCENES=[
  // 0.0–3.0 s: a hook line in a white box
  {a:0.0,b:3.0,f:t=>C(700,`<div class="box" style="${pop(t,0.2)}">Your hook line here</div>`)},
  // 3.0–7.0 s: a phone shows a Discord help channel; messages start arriving at 3.4 s
  {a:3.0,b:7.0,f:t=>deskBg()+phone(t,3.0,discordScr(t,3.4),{dark:true})
    +C(222,`<div class="pill" style="${pop(t,3.2,0.3,12)}">💬 Communities have the answers</div>`)},
];
