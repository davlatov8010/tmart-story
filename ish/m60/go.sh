# go.sh batch.py -> render + varaq
export S=${S:-/tmp/tmart-ish}; mkdir -p $S; rm -rf $S/m60; python3 $1 || exit 1; K=${2:-$(ls $S/m60 | sed 's/.html//')}
timeout 80 node shot.js $K && K="$K" python3 -c "
import os;from PIL import Image
K=os.environ['K'].split();n=5;r=-(-len(K)//n);W=Image.new('RGB',(n*400,r*711))
for i,k in enumerate(K): W.paste(Image.open(f'img/{k}.jpg').resize((396,704)),(i%n*400,i//n*711))
W.save(os.environ['S']+'/posts.png')"
