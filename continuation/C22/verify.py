from pathlib import Path
import re
import subprocess
p=Path(__file__).resolve().parents[2]/'paper'
labels={m for f in p.glob('*.tex') for m in re.findall(r'\\label\{([^}]+)\}',f.read_text())}
snips=['split-control','kummer-image','factor-signs','pointed-return']
sniplabels=[m for name in snips for m in re.findall(r'\\label\{([^}]+)\}',(Path(__file__).parent/(name+'.tex')).read_text())]
assert not (set(sniplabels)&labels) and len(set(sniplabels))==len(sniplabels)
refs=set()
for name in snips:
    t=(Path(__file__).parent/(name+'.tex')).read_text()
    refs.update(re.findall(r'\\(?:eq)?ref\{([^}]+)\}',t))
    assert not (refs-labels-set(sniplabels))
    assert t.count('{')==t.count('}') and t.count('$')%2==0
    assert re.findall(r'\\begin\{([^}]+)\}',t)==re.findall(r'\\end\{([^}]+)\}',t)
    print(name,'source labels, braces, math shifts and environments verified')
mac=(p/'macros.tex').read_text()
txt=r"\documentclass[11pt]{article}\usepackage{amsmath,amssymb,amsthm}\DeclareFontShape{TU}{lmr}{m}{it}{<->ssub*lmr/m/n}{}\DeclareFontShape{TU}{lmr}{b}{n}{<->ssub*lmr/m/n}{}\DeclareFontShape{TU}{lmr}{bx}{n}{<->ssub*lmr/m/n}{}"+'\n'
for enc,family,shape,font in [('OT1','cmr','n','cmr10'),('OML','cmm','it','cmmi10'),('OMS','cmsy','n','cmsy10'),('OMX','cmex','n','cmex10')]:
    txt+=r'\DeclareFontShape{'+enc+'}{'+family+'}{m}{'+shape+'}{<->'+font+'}{}\n'
txt+=r'\DeclareFontShape{OT1}{cmr}{bx}{n}{<->cmr10}{}\setlength{\textwidth}{162mm}\DeclareMathSizes{10.95}{10.95}{10.95}{10.95}'+'\n'
txt+=mac[mac.index(r'\newtheorem{mainclaim}'):mac.index(r'\renewcommand{\paragraph}')]
txt+='\n'+r'\begin{document}'+'\n'
txt+='\n'.join(r'\label{'+x+'}' for x in sorted(labels&refs))
for name in snips:
    txt+='\n'+(Path(__file__).parent/(name+'.tex')).read_text()+'\n'
txt+=r'\end{document}'+'\n'
r=subprocess.run(['tectonic','--only-cached','--untrusted','--outfmt','aux','-'],input=txt,text=True,capture_output=True)
print((r.stdout+'\n'+r.stderr)[-1200:])
print('tectonic exit code',r.returncode)
assert r.returncode==0
