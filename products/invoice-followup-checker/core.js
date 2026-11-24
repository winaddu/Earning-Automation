/* Pure CSV and invoice logic. No network, storage or DOM access. */
(function(root){
'use strict';
const HEADERS=['invoice_id','customer','due_date','amount_due','currency','status'];
function parseCSV(input){
 if(typeof input!=='string')throw Error('CSV must be text.');
 if(new TextEncoder().encode(input).length>2097152)throw Error('File is too large. Limit: 2 MB.');
 const text=input.replace(/^\uFEFF/,'');let rows=[],row=[],field='',quoted=false,closed=false;
 const endField=()=>{row.push(field);field='';closed=false;};
 const endRow=()=>{endField();if(row.some(x=>x.trim()!==''))rows.push(row);row=[];if(rows.length>5001)throw Error('Too many invoices. Limit: 5,000 data rows.');};
 for(let i=0;i<text.length;i++){
  const ch=text[i];
  if(quoted){if(ch==='"'){if(text[i+1]==='"'){field+='"';i++;}else{quoted=false;closed=true;}}else field+=ch;continue;}
  if(closed&&ch!==','&&ch!=='\r'&&ch!=='\n')throw Error('Malformed CSV: unexpected text after a closing quote.');
  if(ch==='"'){if(field!=='')throw Error('Malformed CSV: quote inside an unquoted field.');quoted=true;}
  else if(ch===',')endField();
  else if(ch==='\r'||ch==='\n'){endRow();if(ch==='\r'&&text[i+1]==='\n')i++;}
  else field+=ch;
 }
 if(quoted)throw Error('Malformed CSV: a quoted field was not closed.');
 if(field!==''||row.length||closed)endRow();
 return rows;
}
function dayNumber(value,label){
 if(typeof value!=='string'||!/^\d{4}-\d{2}-\d{2}$/.test(value))throw Error(label+' must use YYYY-MM-DD.');
 const [y,m,d]=value.split('-').map(Number);const date=new Date(0);date.setUTCFullYear(y,m-1,d);date.setUTCHours(0,0,0,0);
 if(date.getUTCFullYear()!==y||date.getUTCMonth()!==m-1||date.getUTCDate()!==d)throw Error(label+' is not a valid calendar date.');
 return date.getTime()/86400000;
}
function cents(value,row){
 if(!/^\d{1,12}(\.\d{1,2})?$/.test(value))throw Error('Row '+row+': amount_due must be a nonnegative decimal with at most 12 digits and 2 decimal places.');
 const parts=value.split('.');return BigInt(parts[0])*100n+BigInt((parts[1]||'').padEnd(2,'0'));
}
function money(value){return (value/100n).toString()+'.'+(value%100n).toString().padStart(2,'0');}
function analyzeCSV(text,asOf){
 const today=dayNumber(asOf,'As-of date');const rows=parseCSV(text);
 if(!rows.length)throw Error('CSV is empty. Include the six required column headers.');
 const headers=rows[0].map(x=>x.trim().toLowerCase());
 if(headers.length!==HEADERS.length||new Set(headers).size!==HEADERS.length||HEADERS.some(x=>!headers.includes(x)))throw Error('Headers must be invoice_id, customer, due_date, amount_due, currency, status (in any order).');
 const index=Object.fromEntries(headers.map((x,i)=>[x,i]));const seen=new Set();const overdue=[];const sums={};
 for(let i=1;i<rows.length;i++){
  const row=rows[i];const n=i+1;
  if(row.length!==headers.length)throw Error('Row '+n+': expected six columns.');
  const get=key=>row[index[key]].trim();const invoice_id=get('invoice_id');const customer=get('customer');
  if(!invoice_id||!customer)throw Error('Row '+n+': invoice_id and customer cannot be empty.');
  const identity=invoice_id.toLowerCase();if(seen.has(identity))throw Error('Row '+n+': duplicate invoice_id '+invoice_id+'.');seen.add(identity);
  const due_date=get('due_date');const due=dayNumber(due_date,'Row '+n+' due_date');
  const amount=cents(get('amount_due'),n);const currency=get('currency');const status=get('status').toLowerCase();
  if(!/^[A-Z]{3}$/.test(currency))throw Error('Row '+n+': currency must be a three-letter uppercase code such as USD or INR.');
  if(!['unpaid','partial','paid'].includes(status))throw Error('Row '+n+': status must be unpaid, partial or paid.');
  if(status==='paid'&&amount!==0n)throw Error('Row '+n+': paid invoices must have zero remaining amount_due.');
  if(status!=='paid'&&amount>0n&&due<today){
   overdue.push({invoice_id,customer,due_date,amount_due:money(amount),currency,status,days_overdue:today-due});
   sums[currency]=(sums[currency]||0n)+amount;
  }
 }
 overdue.sort((a,b)=>b.days_overdue-a.days_overdue||(a.invoice_id<b.invoice_id?-1:a.invoice_id>b.invoice_id?1:0));
 return {overdue,totals:Object.fromEntries(Object.keys(sums).sort().map(k=>[k,money(sums[k])])),summary:{total_rows:rows.length-1,overdue_count:overdue.length}};
}
function safeCell(value){let text=String(value==null?'':value);if(/^\s*[=+@-]/u.test(text)||/^[\t\r\n]/.test(text))text="'"+text;return /[",\r\n]/.test(text)?'"'+text.replace(/"/g,'""')+'"':text;}
function exportCSV(rows){
 const columns=[...HEADERS,'days_overdue'];return columns.join(',')+'\r\n'+rows.map(row=>columns.map(key=>safeCell(row[key])).join(',')).join('\r\n')+(rows.length?'\r\n':'');
}
const api={parseCSV,analyzeCSV,exportCSV};if(typeof module!=='undefined'&&module.exports)module.exports=api;else root.InvoiceChecker=api;
})(typeof globalThis!=='undefined'?globalThis:this);
