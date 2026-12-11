import sys
from rembg import remove, new_session
from PIL import Image
U='/root/.claude/uploads/4e6aba6b-eb61-5be3-a829-01c9d84b783e/'
files=['8758df8e-image.jpg','6d077b05-image.webp','a3013225-image.jpg','62076262-image.jpg','1145b13d-image.jpg','e735df15-image.jpg','8202e2d1-image.jpg','1a09d3b1-image.jpg','449814dc-image.jpg']
s=new_session(sys.argv[1])
for i,f in enumerate(files,1):
    im=Image.open(U+f).convert('RGB')
    o=remove(im,session=s)
    bb=o.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox()
    o=o.crop(bb); o.thumbnail((700,700),Image.LANCZOS); o.save(f'cut/p{i}.png'); print(i,o.size,flush=True)
