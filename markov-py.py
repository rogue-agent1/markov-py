#!/usr/bin/env python3
"""Markov chain text generator."""
import sys,random
from collections import defaultdict

class MarkovChain:
    def __init__(self,order=2,seed=42):self.order=order;self.chain=defaultdict(list);self.rng=random.Random(seed)
    def train(self,text):
        words=text.split()
        for i in range(len(words)-self.order):
            key=tuple(words[i:i+self.order])
            self.chain[key].append(words[i+self.order])
    def generate(self,n=20,start=None):
        if start:key=tuple(start[:self.order])
        else:key=self.rng.choice(list(self.chain.keys()))
        result=list(key)
        for _ in range(n):
            if key not in self.chain:break
            word=self.rng.choice(self.chain[key])
            result.append(word);key=tuple(result[-self.order:])
        return' '.join(result)

def main():
    if len(sys.argv)>1 and sys.argv[1]=="--test":
        mc=MarkovChain(2)
        text="the cat sat on the mat the cat ate the rat the dog sat on the rug"
        mc.train(text)
        assert len(mc.chain)>0
        out=mc.generate(10)
        assert len(out.split())>=3
        # All generated pairs should be from training
        words=out.split()
        for i in range(len(words)-2):
            key=(words[i],words[i+1])
            if key in mc.chain:assert words[i+2] in mc.chain[key]
        # Order 1
        mc1=MarkovChain(1);mc1.train("a b a c a b a d")
        assert 'b' in mc1.chain[('a',)] or 'c' in mc1.chain[('a',)]
        print("All tests passed!")
    else:
        mc=MarkovChain(2)
        mc.train("to be or not to be that is the question whether tis nobler to suffer")
        print(mc.generate(15))
if __name__=="__main__":main()
