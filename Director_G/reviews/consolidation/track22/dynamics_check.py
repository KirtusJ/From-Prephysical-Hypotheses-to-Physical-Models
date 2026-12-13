from decimal import Decimal as D
levels=['0','.4','.8','1.2']
energies=list(map(D,['1.6626','1.6067','1.6545','1.7269']))
peaks=list(map(D,['.2853','.2985','.2836','.2583']))
p=[list(map(D,line.split())) for line in ['.1719 .7486 .0795','.1921 .7524 .0555','.1915 .7521 .0564','.1782 .7454 .0764']]
for j,e,peak,row in zip(levels,energies,peaks,p):
    assert sum(row)==1
    print(j,'energy change vs 0',e-energies[0],'peak change vs 0',peak-peaks[0],
          'sector TV vs 0',sum(abs(x-y) for x,y in zip(row,p[0]))/2)
print('TVD comparing .4 and .8',sum(abs(x-y) for x,y in zip(p[1],p[2]))/2)
