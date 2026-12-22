"""Rational cubic attached to the level-nine parameter u. Arguments X,Y,R,W."""
from fractions import Fraction as Q
def coeff(u):
 v=u**3;Z=1-3*v;D2=12*v-3
 return {
 '3000':1-u-4*v+6*u*v,
 '2100':-3-9*u+30*v+36*u*v-72*v*v,
 '2010':3*Z,
 '1200':3*D2*(1-u-4*v+6*u*v),
 '1020':6*u,
 '1011':12*u*(1-v),
 '1002':-3*u*(1-17*v+34*v*v),
 '0300':D2*(-1-3*u+10*v+12*u*v-24*v*v),
 '0210':-3*D2*Z,
 '0120':6*u*D2,
 '0111':24*u*v*D2,
 '0102':u*(-9+63*v-180*v*v+288*v**3),
 '0030':-3-u,
 '0021':6*u-18*v-24*u*v,
 '0012':-3*u+9*v+33*u*v-63*v*v-84*u*v*v,
 '0003':-u+3*v+3*u*v+3*v*v+24*u*v*v-60*v**3-80*u*v**3,
 }
def value(u,X,Y,R,W):
 from math import prod
 return sum(c*prod(q**int(e) for q,e in zip((X,Y,R,W),key)) for key,c in coeff(u).items())
if __name__=='__main__':
 import descent as D
 P=D.polynomials(D.compact)
 for u in range(2,20):
  f={tuple(map(int,k)):v%D.p for k,v in coeff(u).items()}
  assert D.at(P,u)==f
 print('Checked finite-field derivation')
