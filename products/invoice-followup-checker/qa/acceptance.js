'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const {analyzeCSV,exportCSV,parseCSV}=require('/work/core.js');
const header='invoice_id,customer,due_date,amount_due,currency,status\n';
const csv=header+[
'INV-100,"ACME, East",2026-11-01,100,USD,unpaid',
'INV-101,Shop B,2026-11-20,2500.50,INR,partial',
'INV-102,Paid,2026-11-01,0,USD,paid',
'INV-103,Due today,2026-11-22,90,USD,unpaid',
'INV-104,Future,2026-12-01,75,EUR,unpaid',
'INV-105,Small,2026-11-21,12.34,USD,unpaid',
'INV-106,Zero,2026-11-01,0,EUR,unpaid',
'INV-107,Old,2026-10-31,25.10,EUR,partial',
'INV-108,Decimals A,2026-11-20,0.10,USD,unpaid',
'INV-109,Decimals B,2026-11-20,0.20,USD,unpaid',
'INV-110,Large amount,2026-11-15,999999999999.99,USD,unpaid',
'INV-111,=2+2,2026-11-10,10,USD,unpaid'].join('\r\n');
test('independent practical fixture: exact overdue list and currency totals',()=>{
 const r=analyzeCSV(csv,'2026-11-22');
 assert.equal(r.summary.total_rows,12);assert.equal(r.summary.overdue_count,8);
 assert.deepEqual(r.overdue.map(x=>x.invoice_id),['INV-107','INV-100','INV-111','INV-110','INV-101','INV-108','INV-109','INV-105']);
 assert.equal(r.overdue[0].days_overdue,22);
 assert.equal(r.totals.USD,'1000000000122.63');assert.equal(r.totals.INR,'2500.50');assert.equal(r.totals.EUR,'25.10');
});
test('strict date validity and no rollover',()=>{
 for(const date of ['2026-02-30','2026-13-01','2026-1-01','not-a-date'])assert.throws(()=>analyzeCSV(header+'I,C,'+date+',1,USD,unpaid','2026-11-22'));
 assert.throws(()=>analyzeCSV(header+'I,C,2026-11-01,1,USD,unpaid','2026-02-30'));
});
test('invalid money and inconsistent paid records fail closed',()=>{
 for(const amount of ['-1','1.001','1e3','NaN','Infinity','1000000000000'])assert.throws(()=>analyzeCSV(header+'I,C,2026-11-01,'+amount+',USD,unpaid','2026-11-22'));
 assert.throws(()=>analyzeCSV(header+'I,C,2026-11-01,10,USD,paid','2026-11-22'));
});
test('duplicate IDs including case variants do not double count',()=>{
 assert.throws(()=>analyzeCSV(header+'I,C,2026-11-01,1,USD,unpaid\ni,C,2026-11-01,2,USD,unpaid','2026-11-22'));
});
test('CSV BOM quoted commas escaped quotes and multiline fields',()=>{
 const r=analyzeCSV('\uFEFF'+header+'I,"A, ""B""\nC",2026-11-01,1,USD,unpaid','2026-11-22');
 assert.equal(r.overdue[0].customer,'A, "B"\nC');
 assert.throws(()=>parseCSV(header+'I,"broken'));
 assert.throws(()=>analyzeCSV('invoice_id,customer,due_date,amount_due,currency,currency\nI,C,2026-11-01,1,USD,unpaid','2026-11-22'));
});
test('export neutralizes formula-like customer fields while preserving currencies',()=>{
 const r=analyzeCSV(csv,'2026-11-22');const output=exportCSV(r.overdue);
 assert.ok(output.includes("'=2+2"));assert.ok(output.includes('INR'));
 const parsed=parseCSV(output);assert.equal(parsed.length,9);
});
test('customer markup is treated as data by core',()=>{
 const r=analyzeCSV(header+'I,<img src=x>,2026-11-01,1,USD,unpaid','2026-11-22');
 assert.equal(r.overdue[0].customer,'<img src=x>');
});
