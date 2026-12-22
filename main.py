import os,re
f=os.listdir('/input')[0]
print(sum(map(int,re.findall(r'took=(\d{1,30})ms',open('/input/'+f).read()))),file=open('/output/'+f[:-3]+'.out','w'))
