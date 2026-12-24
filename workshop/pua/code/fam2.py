"""fam2.py - weather, moon, folders and files with a sign, calendars, homes, people with a sign, keyboards, geometry"""
from fam1 import *
def cloud(dx=0,dy=0,s=100): return f'@wcloud {50+dx} {50+dy} {s}'
def rays(cx,cy,r0,r1,n,a0=0,a1=360,w=6.5):
    k=n if a1-a0==360 else n-1
    return ';'.join(f'L{w} l {cx+r0*math.cos(math.radians(a0+(a1-a0)*i/k)):.1f} {cy-r0*math.sin(math.radians(a0+(a1-a0)*i/k)):.1f} {cx+r1*math.cos(math.radians(a0+(a1-a0)*i/k)):.1f} {cy-r1*math.sin(math.radians(a0+(a1-a0)*i/k)):.1f}' for i in range(n))
MOON='d M62 8 A44 44 0 1 0 92 66 A36 36 0 0 1 62 8 Z'
add(f'''
wcloud: B d M28 82 A21 21 0 0 1 24 40.5 A28 28 0 0 1 76 36 A23.5 23.5 0 0 1 76 82 Z
cloud: B d M27 80 A21.5 21.5 0 0 1 22 38 A30 30 0 0 1 78 34 A23.5 23.5 0 0 1 76 80 Z
sun: B c 50 50 21; {rays(50,50,32,45,8)}
sun_big: B c 50 50 26
moon: B {MOON}
w_day: B c 30 30 14; {rays(30,30,20,29,5,55,235,5.5)}
w_night: B d M34 4 A21 21 0 1 0 50 34 A18 18 0 0 1 34 4 Z
w_alt: B d M66 6 A17 17 0 1 0 84 32 A15 15 0 0 1 66 6 Z
bolt: K p 56 0 28 52 48 52 40 98 76 38 54 38 66 0
drop: K d M50 10 C64 38 74 50 74 66 A24 24 0 0 1 26 66 C26 50 36 38 50 10 Z
flake: L6 l 50 10 50 90; L6 l 15 30 85 70; L6 l 15 70 85 30
flake6: L6 l 50 6 50 94; L6 l 12 28 88 72; L6 l 12 72 88 28; L5 l 38 12 50 24 62 12; L5 l 38 88 50 76 62 88; L5 l 12 46 28 38 26 20; L5 l 88 54 72 62 74 80; L5 l 12 54 28 62 26 80; L5 l 88 46 72 38 74 20
gust: L6 d M4 40 H62 A11 11 0 1 0 51 29; L6 d M4 56 H82 A12 12 0 1 1 70 68; L6 d M14 72 H50 A9 9 0 1 1 41 81
wind_small: L6 l 4 34 26 34; L6 l 0 50 20 50; L6 l 6 66 24 66
''')
W_={'rain':'l 30 68 24 88; l 50 68 44 88; l 70 68 64 88','showers':'l 34 68 29 82; l 56 76 51 92; l 72 68 67 82','sprinkle':'d1','rain_mix':'mix','rain_wind':'wind','snow':'snow','hail':'hail','lightning':'bolt','thunderstorm':'thunder','storm_showers':'storm','sleet':'sleet','sleet_storm':'sleetst','snow_thunderstorm':'snowth','snow_wind':'snowwind','cloudy_gusts':'gusts','cloudy_windy':'windy','cloudy':'','fog':'fog','light_wind':'lw','windy':'w','cloudy_high':'high','haze':'haze'}
def fall(k):
    d=lambda x,y,s=20:f'@drop {x} {y} {s}'; f=lambda x,y,s=20:f'@flake {x} {y} {s}'; b=lambda x=50,y=76,s=46:f'@@bolt {x} {y} {s}'
    return {'rain':'L6 l 32 70 24 92; L6 l 52 70 44 92; L6 l 72 70 64 92','showers':'L6 l 32 70 27 82; L6 l 50 78 45 92; L6 l 70 70 65 82','sprinkle':';'.join((d(30,78),d(50,88),d(70,78))),
     'rain_mix':';'.join((f(30,80,22),'L6 l 54 70 47 92',f(72,82,22))),'rain_wind':'L6 l 40 70 20 90; L6 l 60 70 40 90; L6 l 80 70 60 90','snow':';'.join((f(28,78,23),f(50,88,23),f(72,78,23))),'hail':'K c 30 78 6; K c 50 88 6; K c 70 78 6',
     'lightning':b(),'thunderstorm':b(50,78,48)+';L6 l 28 72 21 90; L6 l 78 72 71 90','storm_showers':b(50,78,46)+';L6 l 28 72 24 82; L6 l 78 72 74 82','sleet':';'.join(('L6 l 32 70 26 88','K c 50 88 5.5','L6 l 72 70 66 88')),
     'sleet_storm':b(50,78,46)+';L6 l 28 72 22 88; K c 76 82 5.5','snow_thunderstorm':b(50,78,46)+';'+f(24,82,22)+';'+f(77,82,22),'snow_wind':f(34,80,22)+';'+f(60,84,22)+';L5 l 72 74 92 74; L5 l 76 88 96 88','cloudy_gusts':'L6 d M20 80 H72 A8 8 0 1 0 64 72; L6 l 14 94 60 94','cloudy_windy':'L6 l 18 80 70 80; L6 l 30 93 84 93','fog':'L6 l 12 76 88 76; L6 l 20 91 80 91'}[k]
NOFALL=('cloudy','cloudy_high','partly_cloudy')
def wx(who,k):
    """a sky: who = day, night, night_alt or ''"""
    top={'day':'w_day','night':'w_night','night_alt':'w_alt','':None}[who]
    low=k not in NOFALL
    if k=='sunny': return '@sun'
    if k=='clear': return '@moon'
    c=('HB' if top else 'B')+' '+('d M30 66 A17 17 0 0 1 28 32.5 A23 23 0 0 1 71 29 A19 19 0 0 1 71 66 Z' if low else 'd M32 84 A19 19 0 0 1 30 46 A26 26 0 0 1 77 42 A21.5 21.5 0 0 1 77 84 Z')
    if k=='cloudy_high': return (f'@{top} 54 60 104;' if top else '')+'HB d M30 40 A13 13 0 0 1 29 14 A18 18 0 0 1 60 12 A14 14 0 0 1 60 40 Z'
    if low and top=='w_day': t=f'@w_day 42 38 88;'
    elif low and top: t=f'@{top} {42 if top=="w_night" else 56} 46 88;'
    else: t=f'@{top};' if top else ''
    if k=='fog' and who: pass
    return t+c+(';'+fall(k) if low else '')
@gen
def wsky(n):
    if n.startswith('weather-'):
        r=n[8:]
        m=re.fullmatch(r'(?:(day|night_alt|night)_)?(\w+)',r); w,k=m[1] or '',m[2]
        if k in W_ and k not in('light_wind','windy','haze') and k!='' : return wx(w,k)
        if r=='night_alt_partly_cloudy' or r=='night_partly_cloudy': return '@moon 40 40 76; HB d M40 90 A15 15 0 0 1 39 60 A20 20 0 0 1 74 57 A16.5 16.5 0 0 1 74 90 Z' if 'alt' not in r else '@w_alt 50 58 110; HB d M20 90 A15 15 0 0 1 19 60 A20 20 0 0 1 54 57 A16.5 16.5 0 0 1 54 90 Z'
        m=re.fullmatch(r'direction_(\w+)',r)
        if m: return turned('L12 l 50 86 50 20; L12 l 24 46 50 18 76 46',{**DIR}[m[1]])
        m=re.fullmatch(r'wind_(north|south|east|west|north_west|north_east|south_west|south_east)',r)
        if m:
            a={'north':0,'north_east':45,'east':90,'south_east':135,'south':180,'south_west':225,'west':270,'north_west':315}[m[1]]+180
            return turned('L6 c 50 50 43; K p 50 16 72 74 50 62 28 74',a)
        m=re.fullmatch(r'wind_beaufort_(\d+)',r)
        if m: return f'L6 l 6 28 46 28; L6 l 6 46 40 46; L6 l 6 64 34 64;K t 72 50 {60 if len(m[1])==1 else 44} {m[1]}'
        m=re.fullmatch(r'time_(\d+)',r)
        if m: a=math.radians(30*int(m[1])); return f'L7 c 50 50 43; L7 l 50 50 {50+22*math.sin(a):.1f} {50-22*math.cos(a):.1f}; L6 l 50 50 50 18'
        m=re.fullmatch(r'moon_(alt_)?(new|full|first_quarter|third_quarter|(waxing|waning)_(crescent|gibbous)_(\d))',r)
        if m:
            i=0 if m[2]=='new' else 14 if m[2]=='full' else 7 if m[2]=='first_quarter' else 21 if m[2]=='third_quarter' else {'waxing_crescent':0,'waxing_gibbous':7,'waning_gibbous':14,'waning_crescent':21}[m[3]+'_'+m[4]]+int(m[5])
            return moon(i/28,bool(m[1]))
    m=re.fullmatch(r'moon_(new|full|first_quarter|last_quarter|waxing_crescent|waxing_gibbous|waning_gibbous|waning_crescent)',n)
    if m: return moon({'new':0,'waxing_crescent':.125,'first_quarter':.25,'waxing_gibbous':.375,'full':.5,'waning_gibbous':.625,'last_quarter':.75,'waning_crescent':.875}[m[1]],True)
    m=re.fullmatch(r'weather_(cloudy|fog|hail|lightning|lightning_rainy|night_partly_cloudy|partly_cloudy|partly_lightning|partly_rainy|partly_snowy|partly_snowy_rainy|pouring|rainy|snowy|snowy_rainy|snowy_heavy|hazy)',n)
    if m:
        k=m[1]
        if k=='night_partly_cloudy': return '@moon 40 40 76; HB d M40 90 A15 15 0 0 1 39 60 A20 20 0 0 1 74 57 A16.5 16.5 0 0 1 74 90 Z'
        who='day' if k.startswith('partly_') else ''; k=k.replace('partly_','')
        if k=='hazy': return f'B c 50 34 17; {rays(50,34,24,32,7,0,180,5.5)}; HL6 l 10 58 90 58; HL6 l 20 74 80 74; HL6 l 34 90 66 90'
        return wx(who,{'cloudy':'cloudy','fog':'fog','hail':'hail','lightning':'lightning','lightning_rainy':'thunderstorm','pouring':'rain','rainy':'sprinkle','snowy':'snow','snowy_rainy':'rain_mix','snowy_heavy':'snow'}[k]) if k!='snowy_heavy' else wx('','snow')+';@flake 39 78 1'
def moon(p,line):
    """phase p: 0 new, .5 full; the lit part is black"""
    R=42; k=math.cos(2*math.pi*p); pts=[]; s=1 if p<=.5 else -1
    for i in range(41): a=math.pi*i/40; pts.append((50+s*R*math.sin(a),50-R*math.cos(a)))
    for i in range(41): a=math.pi*(1-i/40); pts.append((50+s*R*k*math.sin(a),50-R*math.cos(a)))
    t='' if p in(0,1) else 'K p '+' '.join(f'{x:.1f} {y:.1f}' for x,y in pts)
    if p==.5: t='K c 50 50 42'
    return (t+';' if t else '')+('L5 c 50 50 43' if line else ('L3 c 50 50 42' if p==0 else ''))
add(f'''
weather_sunny,weather-day_sunny: @sun
weather_night,weather-night_clear: @moon
weather_sunset: L7 l 4 76 96 76; B d M26 66 A24 24 0 0 1 74 66 Z; {rays(50,66,34,46,5,0,180)}; L7 l 26 91 74 91
weather_sunset_up: L7 l 4 60 24 60; L7 l 76 60 96 60; B d M29 60 A21 21 0 0 1 71 60 Z; {rays(50,60,30,42,5,20,160)}; L7 l 50 96 50 74; L7 l 36 84 50 71 64 84
weather_sunset_down: L7 l 4 60 24 60; L7 l 76 60 96 60; B d M29 60 A21 21 0 0 1 71 60 Z; {rays(50,60,30,42,5,20,160)}; L7 l 50 70 50 94; L7 l 36 82 50 95 64 82
weather-sunrise: L7 l 4 62 96 62; B d M29 62 A21 21 0 0 1 71 62 Z; {rays(50,62,30,42,5,0,180)}; L7 l 50 96 50 76; L7 l 36 86 50 73 64 86
weather-sunset: L7 l 4 62 96 62; B d M29 62 A21 21 0 0 1 71 62 Z; {rays(50,62,30,42,5,0,180)}; L7 l 50 72 50 94; L7 l 36 82 50 95 64 82
weather-moonrise: L7 l 4 66 96 66; B d M56 14 A24 24 0 1 0 74 48 A20 20 0 0 1 56 14 Z; L7 l 50 96 50 78; L7 l 36 88 50 75 64 88
weather-moonset: L7 l 4 66 96 66; B d M56 14 A24 24 0 1 0 74 48 A20 20 0 0 1 56 14 Z; L7 l 50 74 50 95; L7 l 36 84 50 97 64 84
weather_windy,weather-windy: L7 d M4 38 H64 A13 13 0 1 0 51 25; L7 d M4 54 H82 A13 13 0 1 1 69 67; L7 d M12 70 H48 A10 10 0 1 1 38 80
weather_windy_variant: L7 d M6 46 H70 A12 12 0 1 0 58 34; L7 d M22 62 H78 A11 11 0 1 1 67 73; L7 l 6 62 12 62; L7 l 12 30 36 30; L7 l 34 78 44 78
weather-strong_wind: L7 d M4 34 H64 A13 13 0 1 0 51 21; L7 d M4 50 H84 A12 12 0 1 0 73 38; L7 d M4 66 H70 A13 13 0 1 1 57 79
weather_dust,weather-dust: L7 d M4 40 H60 A12 12 0 1 0 48 28; L7 d M4 56 H80 A12 12 0 1 1 68 68; K c 14 72 4.5; K c 30 74 4.5; K c 46 78 4.5; K c 78 34 4.5; K c 92 42 4.5; K c 22 26 4.5
weather-sandstorm: L7 l 6 20 40 20; L7 l 54 20 60 20; L7 l 20 36 90 36; L7 l 6 52 50 52; L7 l 64 52 74 52; L7 l 30 68 94 68; L7 l 8 84 16 84; L7 l 30 84 64 84
weather_hurricane,weather-hurricane,hurricane: B d M74 8 C46 4 22 20 22 48 A28 28 0 0 0 26 64 C22 78 16 86 8 90 C46 100 78 82 78 50 A28 28 0 0 0 73 34 C74 22 78 14 88 8 Z; D c 50 50 13
weather_tornado,weather-tornado,tornado: L8 l 8 12 92 12; L8 l 18 30 84 30; L8 l 32 48 76 48; L8 l 40 66 66 66; L8 l 46 82 58 82; K c 50 95 4.5
weather_sunny_overcast: @w_day; HB d M32 84 A19 19 0 0 1 30 46 A26 26 0 0 1 77 42 A21.5 21.5 0 0 1 77 84 Z
weather-day_sunny_overcast: @sun 50 46 84; HL6.5 l 8 78 92 78; HL6.5 l 24 92 76 92
weather-day_light_wind,weather-day_windy: @sun 42 42 80; HL6 d M26 70 H84 A9 9 0 1 0 75 61; HL6 l 14 84 72 84
weather-day_haze: B c 50 34 17; {rays(50,34,24,32,7,0,180,5.5)}; HL6 l 10 58 90 58; HL6 l 20 74 80 74; HL6 l 34 90 66 90
weather-day_fog: @sun 50 38 74; HL6.5 l 8 62 92 62; HL6.5 l 14 77 86 77; HL6.5 l 24 92 76 92
weather-night_fog: @moon 50 36 66; HL6.5 l 8 62 92 62; HL6.5 l 14 77 86 77; HL6.5 l 24 92 76 92
weather-celsius: L6 c 22 26 12; L10 a 66 52 28 50 310
weather-fahrenheit: L6 c 22 26 12; L10 l 86 24 46 24 46 86; L10 l 46 54 76 54
weather-degrees: L9 c 50 32 20
weather-cloud: @cloud
weather-cloud_down: B d M30 62 A17 17 0 0 1 28 28.5 A23 23 0 0 1 71 25 A19 19 0 0 1 71 62; HL7 l 50 48 50 92; HL7 l 36 80 50 94 64 80
weather-cloud_up: B d M30 62 A17 17 0 0 1 28 28.5 A23 23 0 0 1 71 25 A19 19 0 0 1 71 62; HL7 l 50 94 50 48; HL7 l 36 60 50 46 64 60
weather-cloud_refresh: @cloud 50 40 92; @@sg_sync 56 76 44
weather-horizon: L7 l 4 72 96 72; B d M24 62 A26 26 0 0 1 76 62 Z; {rays(50,62,35,47,5,0,180)}
weather-horizon_alt: L7 l 4 72 96 72; B d M24 82 A26 26 0 0 0 76 82 Z; {rays(50,62,14,40,5,0,180)}
weather-refresh: @refresh
weather-refresh_alt: @sync
weather-raindrop: @drop
weather-raindrops: @drop 34 60 64; @drop 72 30 44; @drop 74 74 40
weather-sleet: B d M30 66 A17 17 0 0 1 28 32.5 A23 23 0 0 1 71 29 A19 19 0 0 1 71 66 Z; L6 l 32 70 26 88; K c 50 88 5.5; L6 l 72 70 66 88
weather-thermometer: @thermometer
weather-thermometer_exterior: @thermometer 36 50 96; @sun 76 28 44
weather-thermometer_internal: @thermometer 36 50 96; @home 76 28 44
weather-smoke: L7 d M30 94 C10 80 46 70 30 52 C18 38 40 30 34 8; L7 d M54 94 C34 80 70 70 54 52 C42 38 64 30 58 8; L7 d M78 94 C58 80 94 70 78 52 C66 38 88 30 82 8
weather-smog: L6 d M10 40 Q20 30 30 40 T50 40 T70 40 T90 40; L6 l 10 58 60 58; L6 l 72 58 90 58; L6 l 24 74 90 74; L6 l 10 90 40 90; L6 l 52 90 78 90; L6 d M20 22 Q30 12 40 22 T60 22 T80 22
weather-solar_eclipse: L5 c 50 50 25; K c 54 50 21; {rays(50,50,33,45,8)}
weather-lunar_eclipse: L6 c 50 50 42; K c 50 50 34; W5 a 50 50 24 110 200
weather-meteor: B c 30 70 22; L7 l 46 52 92 8; L6 l 34 42 62 14; L6 l 58 68 86 40
weather-hot: @sun 50 62 74; L6 q 30 26 22 16 32 8; L6 q 52 20 44 10 54 2; L6 q 74 26 66 16 76 8
weather-aliens: E 👾
weather-alien: E 👽
weather-snowflake_cold: @flake6
weather-stars: K p 36 14 46 46 78 56 46 66 36 98 26 66 -4 56 26 46; K p 76 4 82 20 98 26 82 32 76 48 70 32 54 26 70 20
weather-barometer: L6 c 50 50 43; {rays(50,50,28,36,7,-30,210,5)}; K p 32 34 58 48 48 58; K c 52 54 8
weather-humidity: @drop 36 46 88; L6 l 90 60 62 92; L5 c 64 64 7; L5 c 88 88 7
weather-na: K t 50 50 56 N/A
weather-flood,home_flood,house_flood: @home 50 40 84; HL6 q 4 80 20 74 36 80 52 74 68 80 84 74 98 80; HL6 q 4 94 20 88 36 94 52 88 68 94 84 88 98 94
weather-umbrella: @umbrella
weather-wind_direction: L6 c 50 56 38; K p 50 6 64 34 36 34; K c 50 56 12
weather-tsunami: E 🌊
weather-earthquake: L6 p 50 8 94 44 82 44 82 92 18 92 18 44 6 44; L6 l 54 40 42 56 58 66 46 92
weather-fire: @fire
weather-volcano: E 🌋
weather-train: @train
weather-small_craft_advisory: L7 l 18 4 18 96; B p 22 8 90 30 22 52
weather-gale_warning: L7 l 18 4 18 96; B p 22 6 84 24 22 42; B p 22 48 84 66 22 84
weather-storm_warning: L7 l 18 4 18 96; B R 22 10 66 52; D R 44 26 22 20
weather-hurricane_warning: L7 l 18 4 18 96; B R 22 6 56 38; D R 42 18 16 14; B R 22 52 56 38; D R 42 64 16 14
weather_partly_cloudy_: @w_day
''')
# ---- keys of a keyboard, floors, medals
@gen
def small(n):
    m=re.fullmatch(r'keyboard_(f\d+|esc)',n)
    if m: return f'B R 6 14 88 72 9; D t 50 50 {40 if len(m[1])==2 else 30} {m[1].upper()}'
    m=re.fullmatch(r'home_floor_(\w+)',n)
    if m: k={'negative_1':'-1'}.get(m[1],m[1].upper()); return f'B p 50 6 95 46 84 46 84 92 16 92 16 46 5 46; D t 50 62 {40 if len(k)==1 else 34} {k}'
    m=re.fullmatch(r'circle_slice_(\d)',n)
    if m:
        k=int(m[1]); 
        if k==8: return 'L6 c 50 50 43; K c 50 50 33'
        a=math.radians(45*k); P=[(50,50)]+[(50+33*math.sin(a*i/30),50-33*math.cos(a*i/30)) for i in range(31)]; return 'L6 c 50 50 43; K p '+' '.join(f'{x:.1f} {y:.1f}' for x,y in P)
    m=re.fullmatch(r'hexagon_slice_(\d)',n)
    if m:
        P=[(50+30*math.sin(math.radians(60*i)),50-30*math.cos(math.radians(60*i))) for i in range(int(m[1])+1)]; P=[(50,50)]+P if int(m[1])<6 else P; return 'L6 p 50 5 90 27.5 90 72.5 50 95 10 72.5 10 27.5; K p '+' '.join(f'{x:.1f} {y:.1f}' for x,y in P)
    m=re.fullmatch(r'lightbulb_on_(\d+)',n)
    if m: k=int(m[1])/100; y=66-52*k; return lambda s:[*get('lightbulb',False),*clipk(get('lightbulb',True),y)]
    m=re.fullmatch(r'fan_speed_(\d)',n)
    if m: return f'@fan 42 42 82; HK t 82 78 44 {m[1]}'
    m=re.fullmatch(r'size_(\w+)',n)
    if m: t=m[1].upper(); return lab(t,{1:86,2:62,3:50}.get(len(t),38))
    m=re.fullmatch(r'gauge(_empty|_low|_full)?',n)
    if m: a=math.radians({'_empty':200,'_low':150,'_full':-20}.get(m[1],60)); return f'B d M50 8 A44 44 0 0 1 84 80 H16 A44 44 0 0 1 50 8 Z; D8 l 50 56 {50+30*math.cos(a):.1f} {56-30*math.sin(a):.1f}; D c 50 56 8'
    m=re.fullmatch(r'(fast_forward|rewind)_(\d+)',n)
    if m: r=m[1]=='rewind'; return ('L8 a 50 50 38 120 400; K p 34 0 34 34 12 16' if r else 'L8 a 50 50 38 140 420; K p 66 0 66 34 88 16')+f'; K t 50 52 30 {m[2]}'
    m=re.fullmatch(r'surround_sound_(\d)_(\d)',n)
    if m: return f'B R 4 16 92 68 8; D t 50 50 38 {m[1]}.{m[2]}'
    m=re.fullmatch(r'keyboard_(\w)_',n)
def clipk(items,y):
    from kit import clip,box; return clip([shape(geo(items),'k')],box(0,y,100,100))
CAL='B d M8 18 Q8 13 13 13 H87 Q92 13 92 18 V88 Q92 93 87 93 H13 Q8 93 8 88 Z; K R 22 4 11 18 2; K R 67 4 11 18 2; '
add(f'''
calendar_blank: {CAL} D6 l 10 34 90 34
calendar: {CAL} D6 l 10 34 90 34; D R 54 58 22 22
calendar_today: {CAL} D6 l 10 34 90 34; D R 22 46 22 22
calendar_month: {CAL} D6 l 10 34 90 34; {';'.join(f'D R {20+22*i} {44+16*j} 13 10' for i in range(3) for j in range(3))}
calendar_text: {CAL} D6 l 10 34 90 34; D6 l 24 54 76 54; D6 l 24 72 58 72
calendar_multiple: B R 22 10 72 66 5; D6 l 22 28 94 28; K R 34 3 9 14; K R 72 3 9 14; L7 l 8 30 8 91 76 91
calendar_multiple_check: @calendar_multiple; D8 l 42 50 54 62 76 40
calendar_check: {CAL} D6 l 10 34 90 34; D9 l 30 64 44 78 72 48
calendar_remove: {CAL} D6 l 10 34 90 34; D9 l 34 48 66 80; D9 l 66 48 34 80
calendar_plus: {CAL} D6 l 10 34 90 34; D9 l 50 44 50 84; D9 l 30 64 70 64
calendar_minus: {CAL} D6 l 10 34 90 34; D9 l 30 64 70 64
calendar_question: {CAL} D6 l 10 34 90 34; D t 50 64 38 ?
calendar_alert: {CAL} D6 l 10 34 90 34; D R 45 42 10 26; D c 50 79 6
calendar_star: {CAL} D6 l 10 34 90 34; D p 50 42 56 57 72 58 60 68 64 84 50 75 36 84 40 68 28 58 44 57
calendar_heart: {CAL} D6 l 10 34 90 34; D d M50 84 C36 72 27 64 28 54 C29 45 43 43 50 54 C57 43 71 45 72 54 C73 64 64 72 50 84 Z
calendar_account: {CAL} D6 l 10 34 90 34; D c 50 52 9; D d M30 84 C30 70 42 66 50 66 C58 66 70 70 70 84 Z
calendar_clock: @calendar_blank; @@clock 74 72 50
calendar_range: {CAL} D6 l 10 34 90 34; D R 20 50 12 12; D R 44 50 12 12; D R 68 50 12 12
calendar_multiselect: {CAL} D6 l 10 34 90 34; D R 22 46 22 14; D R 56 66 22 14
calendar_week: {CAL} D6 l 10 34 90 34; D R 18 52 64 18
calendar_week_begin: {CAL} D6 l 10 34 90 34; D R 18 46 14 38
calendar_week_end: {CAL} D6 l 10 34 90 34; D R 68 46 14 38
calendar_weekend: {CAL} D6 l 10 34 90 34; D R 18 46 12 38; D R 70 46 12 38
calendar_expand_horizontal: {CAL} D6 l 10 34 90 34; D6 l 22 64 78 64; D6 l 34 52 22 64 34 76; D6 l 66 52 78 64 66 76
calendar_collapse_horizontal: {CAL} D6 l 10 34 90 34; D6 l 18 64 42 64; D6 l 32 54 42 64 32 74; D6 l 82 64 58 64; D6 l 68 54 58 64 68 74
calendar_arrow_left: {CAL} D6 l 10 34 90 34; D7 l 72 64 30 64; D7 l 46 48 30 64 46 80
calendar_arrow_right: {CAL} D6 l 10 34 90 34; D7 l 28 64 70 64; D7 l 54 48 70 64 54 80
calendar_cursor: @calendar_blank; @@cursor_default 72 70 56
calendar_start: {CAL} D6 l 10 34 90 34; D7 l 22 46 22 84; D6 l 78 65 38 65; D6 l 52 52 38 65 52 78
calendar_end: {CAL} D6 l 10 34 90 34; D7 l 78 46 78 84; D6 l 22 65 62 65; D6 l 48 52 62 65 48 78
calendar_import: {CAL} D6 l 10 34 90 34; D7 l 50 42 50 82; D7 l 34 68 50 84 66 68
calendar_export: {CAL} D6 l 10 34 90 34; D7 l 50 86 50 46; D7 l 34 60 50 44 66 60
calendar_edit: @calendar_blank; @@sg_edit 74 72 50
calendar_sync: @calendar_blank; @@sg_sync 72 72 48
calendar_refresh: @calendar_blank; @@sg_sync 72 72 48
calendar_lock: @calendar_blank; @@sg_lock 74 72 46
calendar_lock_open: @calendar_blank; @@sg_lock_open 74 72 46
calendar_search: @calendar_blank; @@sg_search 72 72 52
calendar_filter: @calendar_blank; @@filter 74 74 46
calendar_badge: @calendar_blank; HK c 80 78 15
calendar_alert_: @calendar
calendar_cog: @calendar_blank; @@cog 72 72 50
''')
''
