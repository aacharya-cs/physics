import sys
f,outf=sys.argv[1],sys.argv[2]
t=open(f).read(); src=open(outf).read()
mag,el=src.split('% ELECTRIC DIPOLE'); mag=mag.replace('% BAR MAGNET\n','')
head=t.split('\\draw[B line')[0]
mid=t[t.index('\\end{scope}'):t.index('\\draw[E line')]
end=t[t.index('  \\pic at (1,0) {pos charge};'):]
open(f,'w').write(head+mag.strip()+'\n'+mid+el.strip()+'\n'+end)
