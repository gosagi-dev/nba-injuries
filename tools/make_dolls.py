import json,glob,os,sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B=np.asarray(Image.open('/mnt/user-data/uploads/Claude/nba-injuries/body/body.png').convert('RGB')).astype(np.float32)
H,W,_=B.shape
r,g,b=B[...,0],B[...,1],B[...,2]
bg=(g>r+28)&(g>b+22)
alpha=np.where(bg,0,255).astype(np.uint8)
alpha=np.asarray(Image.fromarray(alpha).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2)))
NECK=690
mx=np.max(B,axis=2); mn=np.min(B,axis=2); sat=(mx-mn)/(mx+1)
yy=np.arange(H)[:,None]*np.ones((1,W))
cloth=(sat<0.12)&(mx>120)&(yy>NECK-20)&(yy<1420)&(~bg)
skin=(r>g*1.1)&(g>b*1.05)&(~bg)&(yy>NECK-30)&(mx>40)
bodyskin=B[skin].mean(axis=0)
L=(0.3*r+0.59*g+0.11*b)/235.0
data=json.load(open('/mnt/project-files/nba-injuries/data/injuries.json'))
TEAMS={t[0]:t for t in data['teams']}
SK=json.load(open('/mnt/project-files/nba-injuries/data/skin.json'))
hx=lambda h:np.array([int(h.lstrip('#')[i:i+2],16) for i in (0,2,4)],np.float32)
try: FONT=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',64)
except: FONT=ImageFont.load_default()
def head(pid):
    im=Image.open(f'/mnt/user-data/uploads/Claude/nba-injuries/heads/{pid}.png').convert('RGBA'); w,h=im.size
    A=np.asarray(im)[...,3]
    rows=np.where((A>128).any(axis=1))[0]; y0=rows[0]
    # face centre: middle of the silhouette at eye level
    ey=int(h*0.36); r=np.where(A[ey]>128)[0]; cx=(r[0]+r[-1])/2 if len(r) else w/2
    chin=int(h*0.655); bot=int(h*0.72)
    half=int(h*0.42)
    c=im.crop((int(cx-half),max(0,y0-2),int(cx+half),bot))
    a=np.asarray(c).astype(np.float32).copy(); hh,ww=a.shape[:2]
    X=np.abs(np.arange(ww)[None,:]-ww/2); Y=np.arange(hh)[:,None]+max(0,y0-2)
    cy=h*0.38; rx=h*0.27; ry=chin-cy
    e=np.sqrt((X/rx)**2+(np.maximum(Y-cy,0)/ry)**2)
    m=np.clip((1-e)*14,0,1)
    m=np.where(Y<cy,1.0,m)
    neck=np.clip((h*0.075-X)/5,0,1)*(Y>h*0.55)
    m=np.maximum(m,neck)
    fade=np.clip((bot-Y)/(h*0.05),0,1)
    a[...,3]*=m*fade
    return Image.fromarray(a.astype(np.uint8)),h
def make(p):
    t=TEAMS[p['team']]; c=hx(t[2]); alt='#'+t[3].lstrip('#'); pc='#'+t[2].lstrip('#')
    out=B.copy()
    col=np.clip(c[None,None,:]*np.clip(L,0.25,1.15)[...,None]*1.08+np.clip(L-0.95,0,1)[...,None]*120,0,255)
    out[cloth]=col[cloth]
    if str(p['id']) in SK:
        ps=hx(SK[str(p['id'])]); lum=lambda a:(0.3*a[...,0]+0.59*a[...,1]+0.11*a[...,2])
        k=(lum(B[skin])/lum(bodyskin))[:,None]
        out[skin]=np.clip(ps[None,:]*np.minimum(k,1.25)+np.clip(k-1.25,0,3)*40,0,255)
    img=Image.fromarray(out.astype(np.uint8)).convert('RGBA'); img.putalpha(Image.fromarray(alpha))
    d=np.asarray(img).copy(); d[:NECK-8,:,3]=0; img=Image.fromarray(d)
    # chest text
    dr=ImageDraw.Draw(img); txt=p['team']; ink=alt if alt.lower()!=pc.lower() else '#ffffff'
    dr.text((540,900),txt,font=FONT,fill=ink,anchor='mm')
    hd,hwid=head(p['id']); s=1060/hwid
    hd=hd.resize((int(hd.width*s),int(hd.height*s)),Image.LANCZOS)
    img.alpha_composite(hd,(int(540-hd.width/2),int(NECK+30-hd.height)))
    X0=49; crop=img.crop((X0,0,X0+982,1920)).resize((330,645),Image.LANCZOS)
    return crop
if __name__=='__main__':
    os.makedirs('/mnt/project-files/nba-injuries/dolls',exist_ok=True)
    ps=data['players']
    if len(sys.argv)>1: ps=[p for p in ps if str(p['id']) in sys.argv[1:]]
    for p in ps:
        make(p).save(f"/mnt/project-files/nba-injuries/dolls/{p['id']}.webp",'WEBP',quality=82,method=6)
    print(len(ps))
