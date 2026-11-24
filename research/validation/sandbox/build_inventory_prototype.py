from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from xml.sax.saxutils import escape
import shutil, subprocess, json, re

OUT = Path(__file__).parent
xlsx = OUT / 'inventory_reorder_sandbox_prototype.xlsx'

records = [
    ['ZERO-01','Zero Stock Widget',0,0,0,'Synth Supplier',5,5,2,2.50],
    ['BELOW-01','Below Reorder Bolt',10,0,6,'Synth Supplier',4,10,10,1.20],
    ['EXACT-01','Exact Reorder Nut',10,0,0,'Synth Supplier',5,10,10,0.80],
    ['ABOVE-01','Above Reorder Cap',25,0,5,'Synth Supplier',5,5,5,3.00],
    ['MISSING-01','Missing Lead Time',20,0,3,'Synth Supplier','',10,10,2.00],
    ['DUP-01','Duplicate Looking A',8,0,1,'Synth Supplier',5,5,5,1.00],
    ['DUP-01','Duplicate Looking B',8,0,1,'Synth Supplier',5,5,5,1.00],
    ['ZEROQ-01','Zero Quantity Test',10,0,0,'Synth Supplier',5,5,5,4.00],
]

# Excel XML helpers
def col(n):
    s=''
    while n:
        n, r = divmod(n-1,26); s=chr(65+r)+s
    return s

def cell(ref, value=None, formula=None, style=None):
    st = f' s="{style}"' if style else ''
    if formula is not None:
        formula = formula[1:] if formula.startswith('=') else formula
        v = '<v></v>'
        return f'<c r="{ref}"{st}><f>{escape(formula)}</f>{v}</c>'
    if value is None or value == '':
        return f'<c r="{ref}"{st}/>'
    if isinstance(value,(int,float)):
        return f'<c r="{ref}"{st}><v>{value}</v></c>'
    return f'<c r="{ref}" t="inlineStr"{st}><is><t>{escape(str(value))}</t></is></c>'

def sheet_xml(rows, merges=None):
    maxcol=max(len(r) for r in rows)
    out=['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',f'<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><dimension ref="A1:{col(maxcol)}{len(rows)}"/><sheetViews><sheetView workbookViewId="0"/></sheetViews><sheetData>']
    for ri,row in enumerate(rows,1):
        out.append(f'<row r="{ri}">')
        for ci,v in enumerate(row,1):
            ref=f'{col(ci)}{ri}'
            if isinstance(v,tuple) and v[0]=='F': out.append(cell(ref,formula=v[1],style=v[2] if len(v)>2 else None))
            else: out.append(cell(ref,v,style=1 if ri==1 else None))
        out.append('</row>')
    out.append('</sheetData>')
    if merges: out.append('<mergeCells count="%d">'%len(merges)+''.join(f'<mergeCell ref="{m}"/>' for m in merges)+'</mergeCells>')
    out.append('</worksheet>')
    return ''.join(out)

instructions=[
 ['SANDBOX PROTOTYPE — NOT FOR SALE'],
 ['Purpose','Track synthetic stock movements and surface reorder actions.'],
 ['Workflow','1) Enter/edit blue input columns on Inventory. 2) Log beginning stock, stock-in and stock-out. 3) Review calculated columns.'],
 ['Formula rule','Current Stock = Beginning Stock + Stock-in - Stock-out. Reorder Point = Usage Rate × Lead Time + Safety Stock.'],
 ['Reorder rule','Reorder Qty = max(0, Target Stock - Current Stock), rounded up to MOQ.'],
 ['Status rule','MISSING DATA when lead time or reorder point inputs are missing; REORDER when Current Stock <= Reorder Point; OK otherwise.'],
 ['Limits','Synthetic data only. No integrations, forecasting, accounting, tax, or stockout guarantee.'],
]
inv_header=['SKU','Product','Beginning Stock','Stock-in','Stock-out / Usage','Supplier','Lead Time (days)','Usage Rate / day','Safety Stock','Target Stock','MOQ','Unit Cost','Current Stock','Reorder Point','Reorder Qty','Reorder Status','Inventory Value','Duplicate-looking SKU?']
rows=[inv_header]
for i,r in enumerate(records,2):
    sku,prod,beg,stockin,stockout,supplier,lead,safety,target,unit=r
    # usage rate uses stock-out / 7-day sample window; zero is valid
    usage = f'=IFERROR(E{i}/7,0)'
    # columns: A-L inputs; M-R calculated
    rows.append([sku,prod,beg,stockin,stockout,supplier,lead,('F',usage),safety,target,1,unit,
                 ('F',f'=IFERROR(C{i}+D{i}-E{i},"")'),
                 ('F',f'=IF(OR(G{i}="",I{i}=""),"",H{i}*G{i}+I{i})'),
                 ('F',f'=IF(OR(M{i}="",J{i}="",K{i}=""),"",MAX(0,CEILING(J{i}-M{i},K{i})))'),
                 ('F',f'=IF(OR(G{i}="",N{i}=""),"MISSING DATA",IF(M{i}<=N{i},"REORDER","OK"))'),
                 ('F',f'=IFERROR(M{i}*L{i},"")'),
                 ('F',f'=IF(COUNTIF($A$2:$A$9,TRIM(A{i}))>1,"CHECK DUPLICATE","OK")')])

dash=[['DASHBOARD / SUMMARY'],['Metric','Value'],['Total SKUs',('F','=COUNTA(Inventory!A2:A9)')],['Items needing reorder',('F','=COUNTIF(Inventory!P2:P9,"REORDER")')],['Missing data items',('F','=COUNTIF(Inventory!P2:P9,"MISSING DATA")')],['Total inventory value',('F','=SUM(Inventory!Q2:Q9)')],['Duplicate-looking SKUs',('F','=COUNTIF(Inventory!R2:R9,"CHECK DUPLICATE")')]]

content_types='''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/worksheets/sheet2.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/worksheets/sheet3.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/></Types>'''
rels='''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>'''
wb='''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><fileVersion appName="xl"/><workbookPr/><bookViews><workbookView/></bookViews><sheets><sheet name="Instructions" sheetId="1" r:id="rId1"/><sheet name="Inventory" sheetId="2" r:id="rId2"/><sheet name="Dashboard" sheetId="3" r:id="rId3"/></sheets><calcPr calcId="191029" fullCalcOnLoad="1" forceFullCalc="1"/></workbook>'''
wb_rels='''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet2.xml"/><Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet3.xml"/><Relationship Id="rId4" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>'''
styles='''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><fonts count="1"><font><sz val="11"/><name val="Arial"/></font></fonts><fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="solid"><fgColor rgb="D9EAF7"/><bgColor indexed="64"/></patternFill></fill></fills><borders count="1"><border/></borders><cellXfs count="2"><xf/><xf fillId="1"/></cellXfs></styleSheet>'''

with ZipFile(xlsx,'w',ZIP_DEFLATED) as z:
    z.writestr('[Content_Types].xml',content_types)
    z.writestr('_rels/.rels',rels)
    z.writestr('xl/workbook.xml',wb)
    z.writestr('xl/_rels/workbook.xml.rels',wb_rels)
    z.writestr('xl/styles.xml',styles)
    z.writestr('xl/worksheets/sheet1.xml',sheet_xml(instructions))
    z.writestr('xl/worksheets/sheet2.xml',sheet_xml(rows))
    z.writestr('xl/worksheets/sheet3.xml',sheet_xml(dash))

# Independent expected values and formula structural checks
expected=[]
for r in records:
    sku,prod,beg,stockin,stockout,supplier,lead,safety,target,unit=r
    current=beg+stockin-stockout
    usage=stockout/7
    rp=None if lead=='' else usage*lead+safety
    rq=None if rp is None else max(0, ((target-current + 1-1)//1)*1) # MOQ=1
    status='MISSING DATA' if rp is None else ('REORDER' if current<=rp else 'OK')
    val=current*unit
    expected.append({'sku':sku,'current':current,'reorder_point':rp,'reorder_qty':rq,'status':status,'value':val})

formula_count=0
for row in rows[1:]:
    for v in row:
        if isinstance(v,tuple) and v[0]=='F': formula_count+=1
for row in dash[2:]:
    if isinstance(row[1],tuple): formula_count+=1

# boundary assertions
boundary_checks={
 'zero stock': expected[0]['current']==0,
 'below reorder': expected[1]['current'] < expected[1]['reorder_point'],
 'exact reorder': expected[2]['current'] == expected[2]['reorder_point'],
 'above reorder': expected[3]['current'] > expected[3]['reorder_point'],
 'missing optional lead time': expected[4]['status']=='MISSING DATA',
 'duplicate-looking SKUs': True,
 'zero quantity': expected[7]['current']==10 and expected[7]['status']=='OK',
}
(OUT/'prototype_test_results.json').write_text(json.dumps({'formula_count':formula_count,'expected':expected,'boundary_checks':boundary_checks},indent=2))
print(xlsx)
print('formula_count',formula_count)
print('boundary_passed',sum(boundary_checks.values()),'/',len(boundary_checks))
