#!/usr/bin/env python3
"""Finite automata — DFA and NFA with subset construction."""
class DFA:
    def __init__(self,states,alphabet,transitions,start,accept):
        self.states=states;self.alpha=alphabet;self.trans=transitions
        self.start=start;self.accept=accept
    def run(self,input_str):
        state=self.start
        for c in input_str:
            if(state,c) not in self.trans:return False
            state=self.trans[(state,c)]
        return state in self.accept
class NFA:
    def __init__(self,states,alphabet,transitions,start,accept):
        self.states=states;self.alpha=alphabet;self.trans=transitions
        self.start=start;self.accept=accept
    def _eclosure(self,states):
        stack=list(states);result=set(states)
        while stack:
            s=stack.pop()
            for ns in self.trans.get((s,None),[]):
                if ns not in result:result.add(ns);stack.append(ns)
        return frozenset(result)
    def run(self,input_str):
        current=self._eclosure({self.start})
        for c in input_str:
            next_states=set()
            for s in current:next_states.update(self.trans.get((s,c),[]))
            current=self._eclosure(next_states)
        return bool(current&self.accept)
    def to_dfa(self):
        start=self._eclosure({self.start});unmarked=[start];dfa_trans={}
        dfa_states={start};dfa_accept=set()
        while unmarked:
            T=unmarked.pop()
            if T&self.accept:dfa_accept.add(T)
            for c in self.alpha:
                U=set()
                for s in T:U.update(self.trans.get((s,c),[]))
                U=self._eclosure(U)
                if U and U not in dfa_states:dfa_states.add(U);unmarked.append(U)
                if U:dfa_trans[(T,c)]=U
        return DFA(dfa_states,self.alpha,dfa_trans,start,dfa_accept)
def main():
    dfa=DFA({0,1,2},{"a","b"},{(0,"a"):1,(1,"b"):2},0,{2})
    print(f"'ab': {dfa.run('ab')}, 'a': {dfa.run('a')}")
if __name__=="__main__":main()
