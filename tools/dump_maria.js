const {JSDOM,VirtualConsole}=require('jsdom');const fs=require('fs');
const d=new JSDOM(fs.readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,url:'https://x.test/lessons/a.html',virtualConsole:new VirtualConsole()});
d.window.fetch=()=>Promise.reject(1);
setTimeout(()=>{const w=d.window;fs.writeFileSync(process.argv[3],JSON.stringify(w.eval('({TO,ING,BARE,EXTRA,POSTS,COMMENTS,OWN})')));process.exit(0)},800);
