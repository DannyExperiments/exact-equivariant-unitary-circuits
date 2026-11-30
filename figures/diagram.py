from math import cos, sin, pi
from itertools import product
subtitle='A coherent group register'
title='A branch moves the data into one block'
formula='Two active wires, two branches'
alt='The upper and lower routes represent the identity and the swap in a two-element group. On either flag branch, moving the qubits out and back conjugates the fixed circuit by that permutation.'
notes=['The upper and lower routes represent the', 'identity and the swap in a two-element group. On', 'either flag branch, moving the qubits out and', 'back conjugates the fixed circuit by that', 'permutation.']
lines=[]
dots=[]
labels=[]
for i in range(2):
    a=(i*1.3-.65,0,1.1)
    dots.append(('focus',a))
    for g in range(2):
        x=(i^g)*1.3-.65
        b=(x,g*1.4-.7,-.55)
        lines.append(('curve' if g==0 else 'tangent',[a,b]))
        dots.append(('open',b))
labels=[('active 0',(-.65,0,1.1),-16,-20),('active 1',(.65,0,1.1),-16,-20)]
