# Hero picture: giraffe builder holding a web page (drawn in SVG over the photo, so it stays sharp and follows the language).
# Fictional restaurant "Chez Gérard" and fictional 555 number: an illustration, not a client.
PHOTO = ""
CARD_ICONS = [
 '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM18 18h3v3h-3zM14 20h1M20 14h1"/>',
 '<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M8 3v4M16 3v4M3 10h18"/>',
 '<path d="M6 8h12l-1 13H7L6 8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
]
INK='#16160f';Y='#FFD60A';G='#e7e5df';G2='#d4d2cb'
L={'fr':dict(url='www.votre-entreprise.com',logo='CHEZ GÉRARD',nav=['Menu','Réserver','Contact'],h=['La meilleure table','du quartier'],btn='Voir le menu',cards=['Menu QR','Réservation','Livraison']),
   'en':dict(url='www.your-business.com',logo='CHEZ GÉRARD',nav=['Menu','Book','Contact'],h=['The best table','in town'],btn='See the menu',cards=['QR menu','Bookings','Delivery']),
   'es':dict(url='www.tu-negocio.com',logo='CHEZ GÉRARD',nav=['Menú','Reservar','Contacto'],h=['La mejor mesa','del barrio'],btn='Ver el menú',cards=['Menú QR','Reservas','A domicilio'])}
PHONE='514 555-0123'
# Drawn phone (the ☎ character turns into a red emoji on iPhone).
PHONE_PATH = "M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"
def phone_icon(cx, cy, size):
    k = size / 24
    return f'<path d="{PHONE_PATH}" transform="translate({cx-12*k:.1f} {cy-12*k:.1f}) scale({k:.3f})" fill="#1d1d1b"/>'

def t(x,y,txt,fs,fam='Inter,Arial,sans-serif',w=600,c=INK,anchor='start'):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-weight="{w}" font-size="{fs:.1f}" fill="{c}" text-anchor="{anchor}">{txt}</text>'
def rr(x,y,w,h,r,fill,extra=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r:.1f}" fill="{fill}" {extra}/>'
def soc(cx,cy,r,kind):
    o=f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{Y}"/>'
    if kind=='f': o+=t(cx,cy+r*0.42,'f',r*1.25,'Arial',800,'#fff','middle')
    else: o+=f'<rect x="{cx-r*.5:.1f}" y="{cy-r*.5:.1f}" width="{r:.1f}" height="{r:.1f}" rx="{r*.28:.1f}" fill="none" stroke="#fff" stroke-width="{r*.16:.1f}"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*.23:.1f}" fill="none" stroke="#fff" stroke-width="{r*.16:.1f}"/>'
    return o
def chrome(x,y,w,lang,s):
    o=[]
    for i,c in enumerate([G2,G2,Y]): o.append(f'<circle cx="{x+44*s+i*36*s:.1f}" cy="{y+48*s:.1f}" r="{12*s:.1f}" fill="{c}" stroke="{INK}" stroke-width="3"/>')
    px=x+170*s; pw=w-200*s
    o.append(rr(px,y+20*s,pw,56*s,28*s,'#fff',f'stroke="{G2}" stroke-width="3"'))
    a=L[lang]['url']; fs=min(40*s,pw/(len(a)*0.56+2))
    o.append(t(px+28*s,y+48*s+fs*0.36,a,fs))
    return ''.join(o)
def page(x,y,w,yend,lang,uid,row=True,bottom=None,two=True,sc=None):
    """content inside the white page body from y to yend"""
    d=L[lang]; s=sc or w/960; o=[]; P=40*s
    # header
    hy=y+62*s
    o.append(t(x+P,hy,d['logo'],46*s,'Oswald,Impact,sans-serif',700))
    o.append(f'<circle cx="{x+w-P-262*s:.1f}" cy="{hy-13*s:.1f}" r="{17*s:.1f}" fill="{Y}"/>'+phone_icon(x+w-P-262*s,hy-13*s,18*s))
    o.append(t(x+w-P,hy,PHONE,32*s,w=800,anchor='end'))
    ny=hy+52*s
    nx=x+P
    for n in d['nav']:
        o.append(t(nx,ny,n,25*s,w=600,c='#55534c')); nx+=len(n)*15*s+44*s
    o.append(soc(x+w-P-18*s,ny-9*s,18*s,'i')); o.append(soc(x+w-P-62*s,ny-9*s,18*s,'f'))
    # photo
    py=ny+28*s
    rowh=170*s if row else 0
    ph=(yend-py)-(rowh+ (24*s if row else 0))-P*0.6
    cid=f'c{uid}'
    o.append(f'<clipPath id="{cid}"><rect x="{x+P:.1f}" y="{py:.1f}" width="{w-2*P:.1f}" height="{ph:.1f}" rx="{18*s:.1f}"/></clipPath>')
    o.append(f'<g clip-path="url(#{cid})"><image href="{PHOTO}" x="{x+P:.1f}" y="{py:.1f}" width="{w-2*P:.1f}" height="{ph:.1f}" preserveAspectRatio="xMidYMid slice"/>'
             f'<rect x="{x+P:.1f}" y="{py+ph*0.35:.1f}" width="{w-2*P:.1f}" height="{ph*0.65:.1f}" fill="url(#gr{uid})"/></g>')
    o.append(f'<linearGradient id="gr{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".72"/></linearGradient>')
    # stars pill
    o.append(rr(x+P+20*s,py+20*s,230*s,46*s,23*s,'#fff'))
    o.append(t(x+P+40*s,py+52*s,'★★★★★',28*s,'Arial',700,'#f5b400'))
    o.append(t(x+P+196*s,py+52*s,'4,9' if lang!='en' else '4.9',24*s,w=800))
    # headline + button
    hs=62*s
    by=py+ph-28*s-62*s
    lines=d['h'] if two else [' '.join(d['h'])]
    ly=by-22*s-(len(lines)-1)*hs*1.02
    for i,l in enumerate(lines): o.append(t(x+P+28*s,ly+i*hs*1.02,l.upper(),hs,'Oswald,Impact,sans-serif',700,'#fff'))
    bw=len(d['btn'])*17*s+60*s
    o.append(rr(x+P+28*s,by,bw,62*s,31*s,Y,f'stroke="{INK}" stroke-width="3"'))
    o.append(t(x+P+28*s+bw/2,by+41*s,d['btn'],28*s,w=800,anchor='middle'))
    # row of cards
    if row:
        ry=py+ph+24*s; cw=(w-2*P-2*24*s)/3
        for i in range(3):
            cx=x+P+i*(cw+24*s)
            if bottom and bottom[0]=='hole' and i==1: continue
            if bottom and bottom[0]=='slot' and i==1:
                o.append(rr(cx,ry,cw,rowh,16*s,'none',f'stroke="{INK}" stroke-width="5" stroke-dasharray="20 14"')); continue
            o.append(rr(cx,ry,cw,rowh,16*s,'#f3f2ee'))
            o.append(rr(cx+20*s,ry+22*s,46*s,46*s,12*s,Y))
            ip=CARD_ICONS[i]
            o.append(f'<svg x="{cx+27*s:.1f}" y="{ry+29*s:.1f}" width="{32*s:.1f}" height="{32*s:.1f}" viewBox="0 0 24 24" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{ip}</svg>')
            o.append(t(cx+20*s,ry+110*s,d['cards'][i],27*s,w=800))
            o.append(rr(cx+20*s,ry+128*s,cw*0.6,12*s,6*s,G2))
    return ''.join(o)
def frame(x,y,w,h,s): return rr(x,y,w,h,30*s,'#fff',f'stroke="{INK}" stroke-width="7"')+f'<path d="M{x+3} {y+96*s:.1f} H{x+w-3}" stroke="{INK}" stroke-width="5"/>'
def giraffe(lang):
    d=L[lang]; o=[]
    for i,c in enumerate([G2,G2,Y]): o.append(f'<circle cx="{110+i*40}" cy="308" r="13" fill="{c}" stroke="{INK}" stroke-width="3"/>')
    a=d['url']; fs=min(46,int(780/(len(a)*0.56)))
    o.append(t(230,308+fs*0.36,a,fs))
    x,y,w,h=62,412,960,960
    o.append(rr(x,y,w,h,0,'#fff',f'stroke="{INK}" stroke-width="7"'))
    o.append(page(x,y,w,y+h,lang,'g'+lang))
    return ''.join(o)

def hero_svg(lang, img, photo, label):
    global PHOTO
    PHOTO = photo
    return (f'<svg class="hero-svg" viewBox="0 0 1600 2000" preserveAspectRatio="xMidYMin slice" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}">'
            f'<image href="{img}" width="1600" height="2000" preserveAspectRatio="xMidYMid slice"/>{giraffe(lang)}</svg>')
