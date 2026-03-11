#!/usr/bin/env python3
"""Robin Hood hashing demo."""
import sys
class RHHash:
    def __init__(self,sz=16): self.sz=sz; self.keys=[None]*sz; self.vals=[None]*sz; self.cnt=0
    def _h(self,k): return hash(k)%self.sz
    def _dist(self,i,k): return (i-self._h(k))%self.sz
    def put(self,k,v):
        i,d=self._h(k),0
        while self.keys[i] is not None:
            if self.keys[i]==k: self.vals[i]=v; return
            ed=self._dist(i,self.keys[i])
            if d>ed: self.keys[i],k=k,self.keys[i]; self.vals[i],v=v,self.vals[i]; d=ed
            i=(i+1)%self.sz; d+=1
        self.keys[i]=k; self.vals[i]=v; self.cnt+=1
    def get(self,k):
        i=self._h(k)
        for d in range(self.sz):
            if self.keys[i] is None: return None
            if self.keys[i]==k: return self.vals[i]
            if self._dist(i,self.keys[i])<d: return None
            i=(i+1)%self.sz
    def display(self):
        for i in range(self.sz):
            if self.keys[i] is not None:
                print(f"  [{i}] {self.keys[i]}={self.vals[i]} (dist={self._dist(i,self.keys[i])})")
h=RHHash()
for line in sys.stdin:
    p=line.split()
    if p[0]=='put': h.put(p[1],p[2])
    elif p[0]=='get': print(h.get(p[1]))
    elif p[0]=='show': h.display()
