python3 gen.py && timeout 60 node $S/shot3.js && python3 -c "
from PIL import Image;import glob,os
W=Image.new('RGB',(3*620,2*1102))
for k,f in enumerate(sorted(glob.glob('img/*.jpg'))): W.paste(Image.open(f).resize((620,1102)),(k%3*620,k//3*1102))
W.save(os.environ['S']+'/posts.png')"
