from re import*
from glob import*
f=glob('/input/*')[0]
open('/output/'+f[7:-3]+'.out','w').write(str(sum(map(int,findall('took=(\d{1,30})ms',open(f).read())))))
