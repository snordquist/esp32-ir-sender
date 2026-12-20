"""Rechnet aus Bauteilpins, Brücken und Drähten die Netze aus – Gegenprobe des Lötplans."""
par={}
def f(a):
    par.setdefault(a,a)
    while par[a]!=a: a=par[a]
    return a
def u(a,b): par[f(a)]=f(b)
# USB-Buchse am A-Ende: vorn in Reihe 10 steckt die CLK-Reihe des ESP, hinten in Reihe 1 die 5V-Reihe.
R10=['CLK','SD0','SD1','GPIO15','GPIO2','GPIO0','GPIO4','GPIO16','GPIO17','GPIO5','GPIO18','GPIO19','GND','GPIO21','RX','TX','GPIO22','GPIO23','GND']
R1=['5V','CMD','SD3','SD2','GPIO13','GND','GPIO12','GPIO14','GPIO27','GPIO26','GPIO25','GPIO33','GPIO32','GPIO35','GPIO34','SVN','SVP','EN','3V3']
pins={}
for i,n in enumerate(R10): pins[(i+1,10)]='ESP.'+n
for i,n in enumerate(R1): pins[(i+1,1)]='ESP.'+n
comp={'R22a':[(1,9),(1,5)],'R22b':[(3,8),(3,4)],'R220':[(5,9),(5,5)],'R470':[(14,9),(14,5)],'R68gr':[(6,9),(6,5)],'R68bl':[(7,9),(7,5)],
 'Elko+':[(10,8)],'Elko-':[(11,8)],'IR1':[(12,12),(13,12)],'IR2':[(15,12),(16,12)],'IReckeR':[(1,13),(1,14)],'IReckeL':[(20,13),(20,14)],
 'Status':[(2,12),(3,12),(4,12),(5,12)],'TSOP':[(6,12),(7,12),(8,12)],'BC337':[(17,12),(18,12),(19,12)]}
lab={'IR1':['A','K'],'IR2':['A','K'],'IReckeR':['A','K'],'IReckeL':['A','K'],'Status':['rot','K','gruen','blau'],'TSOP':['OUT','GND','VS'],'BC337':['C','B','E'],'R22a':['1','2'],'R22b':['1','2'],'R220':['1','2'],'R470':['1','2'],'R68gr':['1','2'],'R68bl':['1','2'],'Elko+':['+'],'Elko-':['-']}
for c,l in comp.items():
    for p,n in zip(l,lab[c]): pins[p]=f'{c}.{n}'
br=[[(5,10),(5,9)],[(14,10),(14,9)],[(13,12),(14,12),(15,12)],[(16,12),(17,12)]]
wi=[[(1,5),(12,12)],[(14,5),(18,12)],[(5,5),(2,12)],[(9,10),(7,5)],[(11,10),(6,5)],[(7,9),(5,12)],[(6,9),(4,12)],[(19,1),(8,12)],[(8,10),(6,12)],[(13,10),(7,12)],[(7,12),(19,12)],[(1,9),(3,8)],[(3,4),(1,13)],[(1,14),(20,13)],[(20,14),(17,12)],[(3,8),(10,8)],[(11,8),(13,10)],[(3,12),(7,12)],[(1,1),(1,9)]]
for l in br+wi:
    for a,b in zip(l,l[1:]): u(a,b)
for p in pins: f(p)
# Masse liegt in Reihe 10 an M10 und S10. F10 ist GPIO0 und muss frei bleiben, sonst startet der ESP im Download-Modus.
# In Reihe 1 ist B1 neben 5V CMD (Flash), auch wenn manche Boards dort „GND“ oder „CND“ aufdrucken.
nets={}
for p in pins: nets.setdefault(f(p),[]).append(pins[p])
for n in sorted(nets.values(),key=len,reverse=True):
    if len(n)>1: print(' – '.join(sorted(n)))
used=[p for l in br+wi for p in l]
print('Brücken oder Drähte an verbotenen Pins:',[ (p,pins.get(p)) for p in used if p in pins and pins[p].startswith('ESP') and pins[p].split('.')[1] in('CLK','SD0','SD1','CMD','SD2','SD3','GPIO0','GPIO12')])
