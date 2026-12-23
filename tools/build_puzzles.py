import csv,io,sys,json,random,collections,chess,chess.engine,zstandard
from concurrent.futures import ThreadPoolExecutor
src,out=sys.argv[1:3]
GEN={'short','long','veryLong','oneMove','middlegame','endgame','opening','crushing','advantage','master','masterVsMaster','superGM','equality','mate'}
random.seed(7)
rows=[]
r=zstandard.ZstdDecompressor().stream_reader(open(src,'rb'))
def lines():
    t=io.TextIOWrapper(r,'utf8')
    try:
        for l in t: yield l
    except Exception as e: print('stream ended early:',type(e).__name__)
for d in csv.DictReader(lines()):
    try:
        if not(1500<=int(d['Rating'])<2000 and int(d['RatingDeviation'])<=85 and int(d['Popularity'])>=90 and int(d['NbPlays'])>=1000): continue
        if 'oneMove' in d['Themes'].split(): continue
        rows.append(d)
    except (ValueError,TypeError,KeyError): pass
print('candidates',len(rows)); random.shuffle(rows)
def check(d):
    e=chess.engine.SimpleEngine.popen_uci('/usr/games/stockfish')
    try:
        b=chess.Board(d['FEN']); m=d['Moves'].split(); b.push_uci(m[0])
        for i in range(1,len(m),2):
            mv=chess.Move.from_uci(m[i])
            if mv not in b.legal_moves: return False
            inf=e.analyse(b,chess.engine.Limit(depth=16),multipv=2)
            best=inf[0]['pv'][0]
            if best!=mv:
                c=b.copy(); c.push(mv)
                if not c.is_checkmate(): return False
            s=inf[0]['score'].pov(b.turn).score(mate_score=100000)
            if s<150 and 'equality' not in d['Themes']: return False
            if len(inf)>1 and not b.is_checkmate():
                s2=inf[1]['score'].pov(b.turn).score(mate_score=100000)
                if s<90000 and s-s2<120: return False   # demand one clearly best move
            b.push(mv)
            if i+1<len(m): b.push_uci(m[i+1])
        return True
    finally: e.quit()
PER=20; got=collections.Counter(); theme=collections.Counter(); keep=[]; tried=passed=0
def slot(d): return ('b' if d['FEN'].split()[1]=='w' else 'w',int(d['Rating'])//50)
def main(d): return next((t for t in d['Themes'].split() if t not in GEN),'other')
pool=iter(rows)
with ThreadPoolExecutor(4) as ex:
    while len(keep)<PER*20:
        batch=[]
        for d in pool:
            if got[slot(d)]<PER and theme[main(d)]<45: batch.append(d)
            if len(batch)==24: break
        if not batch: break
        for d,ok in zip(batch,ex.map(check,batch)):
            tried+=1; passed+=ok
            if ok and got[slot(d)]<PER and theme[main(d)]<45:
                got[slot(d)]+=1; theme[main(d)]+=1
                keep.append(dict(id=d['PuzzleId'],fen=d['FEN'],moves=d['Moves'],r=int(d['Rating']),side=slot(d)[0],themes=[t for t in d['Themes'].split()]))
print('checked',tried,'passed',passed,'kept',len(keep)); print(sorted(got.items())); print(theme.most_common())
open(out,'w').write('[\n'+',\n'.join(json.dumps(k,separators=(',',':')) for k in keep)+'\n]\n')
