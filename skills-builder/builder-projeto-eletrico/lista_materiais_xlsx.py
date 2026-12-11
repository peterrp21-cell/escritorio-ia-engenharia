import sys
from bs4 import BeautifulSoup
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
src,dst=sys.argv[1],sys.argv[2]
soup=BeautifulSoup(open(src,encoding='cp1252').read(),'html.parser')
rows=[];rede=grupo=item=None
for tr in soup.find_all('tr'):
    cells=[td.get_text(' ',strip=True).replace('\xa0',' ').strip() for td in tr.find_all('td',recursive=False)]
    if not cells: continue
    lead=0
    for c in cells:
        if c: break
        lead+=1
    vals=[c for c in cells if c]
    if not vals: continue
    if len(vals)>=6 and vals[0]!='Descrição':
        d=vals+['']*(7-len(vals))
        q=d[1]; num,_,un=q.partition(' ')
        try: num=float(num.replace(',','.'))
        except: pass
        rows.append([rede,grupo,item,d[0],num,un,d[2],d[3],d[4],d[5],d[6] if len(vals)>6 else ''])
    elif len(vals)==1:
        v=vals[0]
        if v.startswith('Lista de materiais') or 'QiBuilder' in v: continue
        if lead==0: rede=v;grupo=item=None
        elif lead==1: grupo=v;item=None
        else: item=v
wb=Workbook();ws=wb.active;ws.title='Lista de materiais'
hdr=['Rede','Grupo','Material','Especificação','Quantidade','Unidade','Fabricante','Tabela de referência','Categoria','Código do item','Observação']
ws.append(['Lista de materiais (Fiação) · gerada do AltoQi Builder']);ws['A1'].font=Font(bold=True,size=13)
ws.append([]);ws.append(hdr)
thin=Side(style='thin',color='999999')
for c in ws[3]:
    c.font=Font(bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor='1F4E78');c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True)
for r in rows: ws.append(r)
for row in ws.iter_rows(min_row=3,max_row=ws.max_row):
    for c in row: c.border=Border(top=thin,bottom=thin,left=thin,right=thin)
for col,w in zip('ABCDEFGHIJK',[12,28,34,22,12,9,12,18,11,13,16]): ws.column_dimensions[col].width=w
ws.freeze_panes='A4';ws.auto_filter.ref=f"A3:K{ws.max_row}"
ws.append([]);ws.append(['Quantitativo conforme o modelo no Builder, sem perdas. O que não foi lançado no modelo não aparece.'])
wb.save(dst);print(len(rows),'itens')
for r in rows[:5]+rows[-5:]: print(r)
