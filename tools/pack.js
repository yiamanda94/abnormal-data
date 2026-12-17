// 用與工具相同的 SheetJS 讀法（dense、raw、defval ''），挑「欄位吻合且列數最多」的分頁，裁掉用不到的欄位
const XLSX=require('xlsx');const fs=require('fs'),path=require('path');
const NEED={f1:['打卡時間','工作完成日期','店家代碼'],f2:['打卡時間','打卡地址(GPS)'],f3:h=>h.includes('營業所/課')&&(h.includes('人員名稱')||h.includes('執行人員'))};
function pick(wb,need){let best=null;for(const n of wb.SheetNames){const rows=XLSX.utils.sheet_to_json(wb.Sheets[n],{header:1,raw:true,defval:''});
 for(let i=0;i<Math.min(15,rows.length);i++){const h=rows[i].map(x=>String(x).trim());if(typeof need==='function'?need(h):need.every(k=>h.includes(k))){if(!best||rows.length>best.rows.length)best={h,rows:rows.slice(i+1)};break}}}return best}
const KEEP={
 f1:k=>/^(營業處|業務員|執行人員|店家代碼|店家名稱|打卡時間|工作完成日期|是否衛星訊號異常|工作ID)$/.test(k)||/^通路/.test(k)||/型態/.test(k)||['店家類型','店家類別','店型','客戶類型'].includes(k),
 f2:k=>/^(日期|類型|打卡時間|店家|店家名稱|營業處|營業所\/課|執行人員|業務員|錯誤距離|客戶地址\(目的地\)|打卡地址\(GPS\))$/.test(k)||/型態/.test(k),
 f3:k=>/^(人員名稱|執行人員|營業所\/課|店家代碼|店碼|客戶代碼|通路|通路別|通路類別|店家通路|通路名稱)$/.test(k)};
const [,,f1,f2,f3,out]=process.argv;const t={},files={};
for(const [k,f] of [['f1',f1],['f2',f2],['f3',f3]]){if(!f||f==='-')continue;
 const buf=fs.readFileSync(f),wb=/\.csv$/i.test(f)?XLSX.read(buf.toString('utf8'),{type:'string',raw:true,dense:true}):XLSX.read(buf,{type:'buffer',dense:true});
 const b=pick(wb,NEED[k]);if(!b)throw new Error('找不到欄位：'+f);
 const idx=[],c=[];b.h.forEach((h,j)=>{if(h&&KEEP[k](h)&&!c.includes(h)){idx.push(j);c.push(h)}});
 let r=b.rows.filter(x=>x.some(v=>v!==''&&v!=null)).map(x=>idx.map(j=>{const v=x[j];return v===''||v==null?null:v}));
 if(k==='f1'){const id=c.indexOf('工作ID');if(id>=0){const s=new Set();r=r.filter(x=>{const v=x[id];if(v==null)return true;if(s.has(v))return false;s.add(v);return true})}}
 if(k==='f3'&&c.includes('執行人員')&&!c.some(h=>/^(店家代碼|店碼|客戶代碼)$/.test(h))){} 
 t[k==='f1'?'plan':k==='f2'?'anom':'f3']={c,r};files[k]=path.basename(f);console.error(k,path.basename(f),r.length,'列',c.join('|'))}
const now=new Date(Date.now()+8*3600e3).toISOString().slice(0,16).replace('T',' ');
fs.writeFileSync(out,JSON.stringify({createdAt:now,files,t}));
// 摘要（給排程檢查與回報）：各檔列數、工作規劃打卡時間區間（Excel 序號轉日期）
const pl=t.plan,ic=pl?pl.c.indexOf('打卡時間'):-1,ds=[];if(pl&&ic>=0)pl.r.forEach(r=>{let v=r[ic];if(typeof v==='number')v=new Date(Math.round((v-25569)*864e5)).toISOString().slice(0,10);else if(v)v=String(v).slice(0,10).replace(/\//g,'-');if(v)ds.push(v)});ds.sort();
console.log(JSON.stringify({createdAt:now,plan:pl?pl.r.length:0,anom:t.anom?t.anom.r.length:0,f3:t.f3?t.f3.r.length:0,planFrom:ds[0]||'',planTo:ds[ds.length-1]||'',files}));
