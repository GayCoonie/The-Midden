import sys; from look import *
st,out=sys.argv[1:3]
E='🐈🐘🍕🎹🦆🍄🐕🎻🎸🐟🌵🍎🍌🚗🚲🚀🎈🐧🐢🌲🌴🍺🍷🍔🎩👑👓👞🎁🔨🔧🪚🐎🐇🐖🐄🦋🐝🕷🐌🦈🐬🥕🌽🍇🍍🍓🥐🍞🧀🥚🍗🌮🍣🍦🍩🍪🎂☕🍴🏰⛪🕌🗼🗽🚜🚁⛵🚂🚌🎺🎷🥁🎯🎳🏀⚽🏈🎾🏐🎱⚾🧦👕👗👒👜🪑🛏🛁🚿🚽🔑🔦💡🕯📷📺📻🔭🔬🧲🧪🧬💉💊🩺🦷👁👂👃🦶🧠🦴'
D={}
for i,c in enumerate(E):
    D[c]=scene(f'k u 50 50 92 {c}'); 
    if i<44: D[c+'_']=scene(f'k h 50 50 92 {c};w u 50 50 92 {c}')
sheet(st,D,out,s=.075,cols=20,label=False)
