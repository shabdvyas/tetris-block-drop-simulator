# Tetris Block Drop Simulator
import random
SHAPES={"I":[(0,0),(0,1),(0,2),(0,3)],"O":[(0,0),(0,1),(1,0),(1,1)],
"T":[(0,0),(0,1),(0,2),(1,1)],"S":[(0,1),(0,2),(1,0),(1,1)],
"Z":[(0,0),(0,1),(1,1),(1,2)],"J":[(0,0),(1,0),(1,1),(1,2)],"L":[(0,2),(1,0),(1,1),(1,2)]}
def rotate(cells):
    return [(x,-y) for y,x in cells]
def normalise(cells):
    my=min(y for y,x in cells);mx=min(x for y,x in cells)
    return sorted((y-my,x-mx) for y,x in cells)
class Tetris:
    def __init__(self,w=10,h=20):
        self.w=w;self.h=h;self.board=[[0]*w for _ in range(h)];self.score=0;self.lines=0
    def collides(self,cells,oy,ox):
        for y,x in cells:
            ny,nx=oy+y,ox+x
            if nx<0 or nx>=self.w or ny>=self.h:return True
            if ny>=0 and self.board[ny][nx]:return True
        return False
    def drop(self,name,col,rotations=0):
        cells=SHAPES[name]
        for _ in range(rotations%4):cells=normalise(rotate(cells))
        oy=-max(y for y,x in cells)
        if self.collides(cells,oy,col):return False
        while not self.collides(cells,oy+1,col):oy+=1
        for y,x in cells:
            if oy+y>=0:self.board[oy+y][col+x]=1
        full=[i for i,row in enumerate(self.board) if all(row)]
        for i in full:self.board.pop(i);self.board.insert(0,[0]*self.w)
        self.lines+=len(full);self.score+=[0,100,300,500,800][len(full)]
        return True
    def render(self):
        return "\n".join("".join("#" if c else "." for c in row) for row in self.board[-12:])
if __name__=="__main__":
    rng=random.Random(7);g=Tetris()
    for name in "IOTSZJL"*3:
        g.drop(name,rng.randrange(0,7),rng.randrange(4))
    print(g.render());print(f"Score: {g.score}  Lines cleared: {g.lines}")
    print("T rotated:",normalise(rotate(SHAPES["T"])))
