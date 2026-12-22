import os,re
x=os.listdir('/input')[0]
print(sum(map(int,re.findall(r'took=(\d{1,30})ms',open('/input/'+x).read()))),file=open('/output/'+x[:-3]+'.out','w'))
