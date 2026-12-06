import re
src=open('sphere.out').read()
blocks=re.split(r'^% ',src,flags=re.M)[1:]
labs=[r'(a) paramagnet, $\mu_r=3$',r'(b) diamagnet, $\mu_r=0.4$',r'(c) superconductor, $\mu_r\to0$']
fills=['fill=cTeal!12','fill=cMoon','fill=cMoon']
s=open(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','..','..','figures','vol4','mm_sphere_field.tex')).read().split('\\begin{tikzpicture}')[0]
s+='\\begin{tikzpicture}[x=1.1cm,y=1.1cm]\n'
for k,blk in enumerate(blocks):
    lines=blk.split('\n',1)[1].strip()
    sh=4.25*k
    s+=r'''\begin{scope}[shift={(%.2f,0)}]
  \begin{scope}
  \clip (-1.95,-2.0) rectangle (1.95,2.0);
  \draw[outline,%s] (0,0) circle[radius=1];
'''%(sh,fills[k])+lines+'\n'+r'''  \end{scope}
  \node[anchor=north] at (0,-2.05) {%s};
\end{scope}
'''%labs[k]
s+=r'''\draw[bfield] (-2.35,-1.2) -- (-2.35,-0.2) node[midway,left] {$\B_0$};
\end{tikzpicture}
'''
open(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','..','..','figures','vol4','mm_sphere_field.tex'),'w').write(s)
