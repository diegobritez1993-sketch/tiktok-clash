import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from camara import CamEpisode
K="capturas/kit_creador/"
def build_events(keep, header, header_color, stickers, cards, pills, end_pill):
    ev=[]; n=len(keep)
    # header topic pill on first segments after intro
    side=0
    for i,(a,b) in enumerate(keep):
        if i==0: continue
        if i%2==1 and stickers:
            st=stickers[(i//2)%len(stickers)]
            ev.append(dict(t0=a+0.05,t1=b,kind="sticker",path=st,x=190,y=1640,h=280,flip=False)); side+=1
        elif i%4==2 and cards:
            c=cards[(i//4)%len(cards)]
            ev.append(dict(t0=a+0.05,t1=b,kind="card",path=c,x=210,y=1600,w=320,rot=-4)); side+=1
    for frac,text,col in pills:
        i=min(n-1,max(1,int(round(frac*(n-1))))); a,b=keep[i]
        ev.append(dict(t0=a+0.05,t1=b,kind="pill",text=text,color=col,y=300,size=60))
    a,b=keep[-1]; ev.append(dict(t0=a,t1=b,kind="pill",text=end_pill,color=(214,140,0),y=300,size=80))
    return ev

def dynamize(ep, looks_cycle=("pop", "teal", "bw", "warm"), every=3):
    """Transiciones, punch-ins y filtros de color repartidos por tramo (sin transcripción)."""
    ep.transitions = [a for i, (a, b) in enumerate(ep.keep) if i and i % every == 0]
    ep.punch = [(a + b) / 2 for i, (a, b) in enumerate(ep.keep) if i % 2 == 1 and b - a > 0.9]
    ep.looks = {i: looks_cycle[(i // every) % len(looks_cycle)] for i in range(1, len(ep.keep)) if i % every == 0}
    return ep
