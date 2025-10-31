from operator import itemgetter
class Biblioteka:
 def __init__(self,id,nazvanie):
  self.id=id
  self.nazvanie=nazvanie
class Yazyk:
 def __init__(self,id,nazvanie,stroki,bibl_id):
  self.id=id
  self.nazvanie=nazvanie
  self.stroki=stroki
  self.bibl_id=bibl_id
class YazykBiblioteka:
 def __init__(self,yaz_id,bibl_id):
  self.yaz_id=yaz_id
  self.bibl_id=bibl_id
biblioteki=[
 Biblioteka(1,'NumPy_lib'),
 Biblioteka(2,'Pandas_lib'),
 Biblioteka(3,'PyTorch'),
 Biblioteka(4,'SciPy_lib'),
 Biblioteka(5,'Plotly')
]
yazyki=[
 Yazyk(1,'Python',15000,1),
 Yazyk(2,'C++',8000,2),
 Yazyk(3,'Java',12000,3),
 Yazyk(4,'Rust',4000,4),
 Yazyk(5,'C',6000,4),
 Yazyk(6,'Go',5000,5)
]
svyazi=[
 YazykBiblioteka(1,1),
 YazykBiblioteka(2,2),
 YazykBiblioteka(3,3),
 YazykBiblioteka(4,4),
 YazykBiblioteka(5,4),
 YazykBiblioteka(6,5),
 YazykBiblioteka(1,2),
 YazykBiblioteka(3,5)
]
# Связь один-ко-многим
odin_ko_mnogim=[]
for b in biblioteki:
 for y in yazyki:
  if y.bibl_id==b.id:
   odin_ko_mnogim.append((y.nazvanie,y.stroki,b.nazvanie))
# Связь многие-ко-многим
vrem=[]
for b in biblioteki:
 for s in svyazi:
  if b.id==s.bibl_id:
   vrem.append((b.nazvanie,s.bibl_id,s.yaz_id))
mnogie_ko_mnogim=[]
for b_nazv,b_id,y_id in vrem:
 for y in yazyki:
  if y.id==y_id:
   mnogie_ko_mnogim.append((y.nazvanie,y.stroki,b_nazv))
# Задание D1
print('Zadanie D1:')
res1=[]
for b in biblioteki:
 if b.nazvanie.endswith('lib'):
  sp_yaz=[]
  for y in yazyki:
   if y.bibl_id==b.id:
    sp_yaz.append(y.nazvanie)
  res1.append((b.nazvanie,sp_yaz))
print(res1)
# Задание D2
print('\nZadanie D2:')
res2=[]
for b in biblioteki:
 sp=[]
 for troika in odin_ko_mnogim:
  if troika[2]==b.nazvanie:
   sp.append(troika)
 if len(sp)>0:
  summ=0
  for troika in sp:
   summ+=troika[1]
  sred=summ/len(sp)
  res2.append((b.nazvanie,round(sred,2)))
res2=sorted(res2,key=itemgetter(1))
print(res2)
# Задание D3
print('\nZadanie D3:')
res3={}
for b in biblioteki:
 if b.nazvanie.startswith('P'):
  sp_yaz=[]
  for troika in mnogie_ko_mnogim:
   if troika[2]==b.nazvanie:
    sp_yaz.append(troika[0])
  res3[b.nazvanie]=sp_yaz
print(res3)
