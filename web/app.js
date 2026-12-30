(() => {
  "use strict";
  const $ = (id) => document.getElementById(id);
  let cues = [];
  let videoUrl = null;
  const status = (message) => { $("status").textContent = message; };
  const pad = (n, size=2) => String(n).padStart(size, "0");
  const toMs = (value) => {
    const m = value.trim().match(/^(\d+):(\d{2}):(\d{2})[,.](\d{3})$/);
    if (!m || Number(m[2]) > 59 || Number(m[3]) > 59) throw new Error("زمان‌بندی SRT نامعتبر است: " + value);
    return (((+m[1] * 60 + +m[2]) * 60 + +m[3]) * 1000 + +m[4]);
  };
  const toTime = (ms) => {
    const h=Math.floor(ms/3600000); ms%=3600000;
    const m=Math.floor(ms/60000); ms%=60000;
    const s=Math.floor(ms/1000); const milli=ms%1000;
    return pad(h)+":"+pad(m)+":"+pad(s)+","+pad(milli,3);
  };
  function parseSrt(source) {
    const blocks=source.replace(/\r/g,"").trim().split(/\n\s*\n/).filter(Boolean);
    return blocks.map((block,index)=>{
      const lines=block.split("\n");
      if(lines.length<2) throw new Error("بلوک زیرنویس "+(index+1)+" ناقص است.");
      const number=Number(lines[0].trim());
      const timing=lines[1].match(/^\s*(\S+)\s+-->\s+(\S+)/);
      if(!Number.isInteger(number)||!timing) throw new Error("ساختار SRT در بلوک "+(index+1)+" نامعتبر است.");
      const start=toMs(timing[1]),end=toMs(timing[2]);
      if(end<=start) throw new Error("زمان پایان باید بعد از زمان شروع باشد.");
      return {id:"cue-"+String(number).padStart(6,"0"),start_ms:start,end_ms:end,text:lines.slice(2).join("\n").trim()};
    });
  }
  function serializeSrt(items) {
    return items.map((c,i)=>(i+1)+"\n"+toTime(c.start_ms)+" --> "+toTime(c.end_ms)+"\n"+c.text.trim()).join("\n\n")+"\n";
  }
  function render() {
    $("cueList").replaceChildren();
    $("empty").hidden=cues.length>0;
    $("cueCount").textContent=cues.length+" زیرنویس";
    $("exportSrt").disabled=!cues.length;
    $("exportJson").disabled=!cues.length;
    cues.forEach((cue,index)=>{
      const card=document.createElement("article"); card.className="cue";
      const meta=document.createElement("div"); meta.className="cue-meta";
      meta.textContent=cue.id+"\n"+toTime(cue.start_ms)+" → "+toTime(cue.end_ms);
      const area=document.createElement("textarea"); area.value=cue.text; area.setAttribute("aria-label","متن زیرنویس "+(index+1));
      area.addEventListener("input",()=>{cues[index].text=area.value;});
      card.append(meta,area); $("cueList").append(card);
    });
  }
  function download(name,content,type="application/json;charset=utf-8") {
    const blob=new Blob([content],{type}); const url=URL.createObjectURL(blob);
    const a=document.createElement("a"); a.href=url; a.download=name; a.click();
    setTimeout(()=>URL.revokeObjectURL(url),1000);
  }
  $("srtFile").addEventListener("change",async(e)=>{
    const file=e.target.files[0]; if(!file)return;
    try { cues=parseSrt(await file.text()); render(); status("SRT بارگذاری شد"); }
    catch(err){status("خطا: "+err.message); alert(err.message);}
  });
  $("videoFile").addEventListener("change",(e)=>{
    const file=e.target.files[0]; if(!file)return;
    if(videoUrl) URL.revokeObjectURL(videoUrl);
    videoUrl=URL.createObjectURL(file); $("preview").src=videoUrl; $("preview").hidden=false;
  });
  $("exportSrt").addEventListener("click",()=>download("persian-subtitles.srt","\ufeff"+serializeSrt(cues),"text/plain;charset=utf-8"));
  $("exportJson").addEventListener("click",()=>{
    const size=Math.max(1,Math.min(100,Number($("batchSize").value)||40));
    const profile=$("profile").value;
    const batches=[];
    for(let i=0;i<cues.length;i+=size){
      batches.push({schema_version:1,source_language:"en",target_language:"fa",profile,batch_index:batches.length+1,total_batches:Math.ceil(cues.length/size),items:cues.slice(i,i+size).map(c=>({id:c.id,text:c.text}))});
    }
    download("chatgpt-translation-batches.json",JSON.stringify({project:"PersianSubtitleLab",batches},null,2));
    status("بسته ترجمه آماده شد");
  });
  $("jsonFile").addEventListener("change",async(e)=>{
    const file=e.target.files[0]; if(!file)return;
    try{
      const parsed=JSON.parse(await file.text());
      const batches=Array.isArray(parsed.batches)?parsed.batches:[parsed];
      const translated=batches.flatMap(b=>b.items||[]);
      const map=new Map();
      for(const item of translated){
        if(!item||typeof item.id!=="string"||typeof item.text!=="string"||!item.text.trim()) throw new Error("آیتم ترجمه ناقص است.");
        if(map.has(item.id)) throw new Error("شناسه تکراری: "+item.id);
        map.set(item.id,item.text.trim());
      }
      const expected=new Set(cues.map(c=>c.id));
      for(const id of expected) if(!map.has(id)) throw new Error("ترجمه شناسه "+id+" وجود ندارد.");
      for(const id of map.keys()) if(!expected.has(id)) throw new Error("شناسه اضافی: "+id);
      cues=cues.map(c=>({...c,text:map.get(c.id)})); render(); status("ترجمه وارد شد؛ زمان‌بندی اصلی حفظ شد");
    }catch(err){status("خطا در JSON");alert("ورود ترجمه ناموفق بود: "+err.message);}
  });
  $("clear").addEventListener("click",()=>{
    if(!confirm("تمام زیرنویس‌های بارگذاری‌شده از صفحه پاک شوند؟"))return;
    cues=[]; $("srtFile").value=""; $("jsonFile").value=""; render(); status("پروژه پاک شد");
  });
})();
