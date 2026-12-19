"""Rechnet aus Bauteilpins, Brücken und Drähten die Netze aus – Gegenprobe des Lötplans."""
par={}
def f(a):
    par.setdefault(a,a)
    while par[a]!=a: a=par[a]
    return a
def u(a,b): par[f(a)]=f(b)
A={1:'5V',2:'CMD',3:'SD3',4:'SD2',5:'GPIO13',6:'GND',7:'GPIO12',8:'GPIO14',9:'GPIO27',10:'GPIO26',11:'GPIO25',12:'GPIO33',13:'GPIO32',14:'GPIO35',15:'GPIO34',16:'SVN',17:'SVP',18:'EN',19:'3V3'}
pins={}
for h,n in A.items(): pins[(h,10)]='ESP.'+n
comp={'R22a':[(1,9),(1,5)],'R22b':[(3,8),(3,4)],'R220':[(5,9),(5,5)],'R470':[(14,9),(14,5)],'R68gr':[(6,9),(6,5)],'R68bl':[(7,9),(7,5)],
 'Elko+':[(10,8)],'Elko-':[(11,8)],'IR1':[(12,12),(13,12)],'IR2':[(15,12),(16,12)],'IReckeR':[(1,13),(1,14)],'IReckeL':[(20,13),(20,14)],
 'Status':[(2,12),(3,12),(4,12),(5,12)],'TSOP':[(6,12),(7,12),(8,12)],'BC337':[(17,12),(18,12),(19,12)]}
lab={'IR1':['A','K'],'IR2':['A','K'],'IReckeR':['A','K'],'IReckeL':['A','K'],'Status':['rot','K','gruen','blau'],'TSOP':['OUT','GND','VS'],'BC337':['C','B','E'],'R22a':['1','2'],'R22b':['1','2'],'R220':['1','2'],'R470':['1','2'],'R68gr':['1','2'],'R68bl':['1','2'],'Elko+':['+'],'Elko-':['-']}
for c,l in comp.items():
    for p,n in zip(l,lab[c]): pins[p]=f'{c}.{n}'
br=[[(1,10),(1,9)],[(5,10),(5,9)],[(13,10),(13,9),(14,9)],[(13,12),(14,12),(15,12)],[(16,12),(17,12)]]
wi=[[(1,5),(12,12)],[(14,5),(18,12)],[(5,5),(2,12)],[(9,10),(7,5)],[(11,10),(6,5)],[(7,9),(5,12)],[(6,9),(4,12)],[(19,10),(8,12)],[(8,10),(6,12)],[(6,10),(7,12)],[(7,12),(19,12)],[(1,9),(3,8)],[(3,4),(1,13)],[(1,14),(20,13)],[(20,14),(17,12)],[(3,8),(10,8)],[(11,8),(6,10)],[(3,12),(7,12)]]
for l in br+wi:
    for a,b in zip(l,l[1:]): u(a,b)
for p in pins: f(p)
# Auf der Leiste in Reihe 10 ist nur F10 Masse. B10 neben 5V ist CMD (Flash), auch wenn manche Boards dort „GND“ oder „CND“ aufdrucken.
nets={}
for p in pins: nets.setdefault(f(p),[]).append(pins[p])
for n in sorted(nets.values(),key=len,reverse=True):
    if len(n)>1: print(' – '.join(sorted(n)))
used=[p for l in br+wi for p in l]
print('Brücken oder Drähte an verbotenen Pins:',[ (p,pins.get(p)) for p in used if p in pins and pins[p].startswith('ESP') and pins[p].split('.')[1] in('CMD','SD2','SD3','GPIO12')])
