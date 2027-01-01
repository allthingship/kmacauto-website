# Sharp vector badges for the KMAC service pages (replaces the low-res 179px sprite crops).
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import icons as I, rust as RU
G='#b8913f'; R='#d0021b'; N='#49a35a'
def col(s, frag, c, n=1):
    assert s.count(frag) >= 1, frag
    return s.replace(frag, f'<g stroke="{c}">{frag}</g>', n)
def suspension():
    T='stroke-width="THIN"'
    coil=''.join(f"{'M' if i==0 else 'L'}{13 if i%2 else -13} {-22+i*(41.6/8):.1f}" for i in range(9))
    return ('<rect x="-12" y="-32" width="24" height="5" rx="2.5"/><path d="M0-27V-4"/>'
            '<rect x="-6" y="-4" width="12" height="26" rx="2"/>'
            '<rect x="-12" y="22" width="24" height="5" rx="2.5"/><path d="M0 27v3"/><circle cy="33.5" r="3.5"/>'
            f'<path class="coil" d="{coil}" fill="none" stroke-linejoin="round"/>')
def body(name):
    if name=='brakes':
        s=I.brakes(); i=s.index('<path'); return s[:i]+f'<g stroke="{R}">'+s[i:]+'</g>'
    if name=='tools':
        s=I.wrench_tools(); a=s.index('<rect x="-33"'); b=s.index('<rect x="-8"')
        return s[:a]+f'<g stroke="{R}">'+s[a:b]+'</g>'+s[b:]
    if name=='tire':
        s=I.tire(); return s.replace('<circle r="6"/>',f'<circle r="6" stroke="{G}"/>')
    if name=='scanner':
        s=I.scanner(); m=re.search(r'<path d="M-10-10[^>]*/>',s).group(0); return s.replace(m,f'<g stroke="{N}">{m}</g>')
    if name=='oil':
        s=I.oil(); m=re.search(r'<path d="M29\.5[^>]*/>',s).group(0); return s.replace(m,f'<g stroke="{G}">{m}</g>')
    if name=='plug':
        s=I.plug(); m='<path d="M4 20v6.5h-6" fill="none"/>'; return s.replace(m,f'<g stroke="{R}">{m}</g>')
    if name=='battery':
        s=I.battery(); return s.replace('<path d="M-17 6h9M-12.5 1.5v9M8 6h9"/>',f'<path d="M-17 6h9M-12.5 1.5v9" stroke="{R}"/><path d="M8 6h9"/>')
    if name=='suspension':
        s=suspension(); return s.replace('<path class="coil"',f'<path stroke="{G}"')
    if name=='align':
        s=I.align(); i=s.index('<path d="M-17-15'); return s[:i]+f'<g stroke="{N}">'+s[i:]+'</g>'
    if name=='ac':
        import math
        B='#3a86c8'; arms=''
        for k in range(6):
            a=math.radians(k*60-90); c,si=math.cos(a),math.sin(a)
            x,y=25*c,25*si; arms+=f'<path d="M0 0L{x:.1f} {y:.1f}"/>'
            for r,l in ((12,7),(19,6)):
                bx,by=r*c,r*si
                for t in (-1,1):
                    b=a+t*math.radians(42); arms+=f'<path d="M{bx:.1f} {by:.1f}l{l*math.cos(b):.1f} {l*math.sin(b):.1f}"/>'
        return f'<g stroke="{B}">{arms}</g><circle r="5" stroke="#111"/>'
    if name=='windshield':
        import glass; return glass.windshield(0.3)
    if name=='wipers':
        import glass; return glass.wipers(0.3)
    if name=='rust':
        return RU.rust(G)
    raise KeyError(name)
def svg(name, label):
    sw,k=2.4,1.1
    m=sw/k
    b=body(name).replace('THINX',f"{m*.55/.8:.2f}").replace('MIDX',f"{m*.95/.8:.2f}").replace('BASEX',f"{m/.8:.2f}").replace('THIN',f"{m*.55:.2f}").replace('MID',f"{m*.72:.2f}")
    ring=f'<circle r="44" fill="#fff" stroke="{G}" stroke-width="{m*.85:.2f}"/>'
    return (f'<svg class="bdg" viewBox="-50 -50 100 100" role="img" aria-label="{label}">'
            f'<g transform="scale({k})" fill="#fff" stroke="#111" stroke-width="{m:.2f}" stroke-linecap="round">{ring}{b}</g></svg>')
# index in the old sprite -> badge name
BY_INDEX={'a':'ac','w':'windshield','x':'wipers',0:'brakes',1:'tools',2:'tire',3:'scanner',4:'oil',5:'plug',6:'battery',7:'suspension',8:'align',9:'rust'}
if __name__=='__main__':
    import cairosvg
    out=sys.argv[1]; os.makedirs(out,exist_ok=True)
    for i,n in BY_INDEX.items():
        s=svg(n,n).replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600" ',1)
        open(f'{out}/{n}.svg','w').write(s)
        cairosvg.svg2png(bytestring=s.encode(),write_to=f'{out}/{n}.png')
