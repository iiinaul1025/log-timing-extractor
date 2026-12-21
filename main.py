import glob,re;f,=glob.glob('/input/*');open('/output/'+f[7:-2]+'out','w').write('%d'%sum(map(int,re.findall('took=(\d+)ms',open(f).read()))))
