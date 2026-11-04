from philh_myftp_biz.terminal.Args import Args
from philh_myftp_biz.json import List
from functools import cached_property
from philh_myftp_biz.pc import loc
from dataclasses import dataclass

#=======================================================

Args.Arg('lines', 20, None, int)

#=======================================================

_cachef = loc.script.child('cache.pkl')

try:
    _cachef.PKL.read()
except (AttributeError, EOFError):
    _cachef.delete()

cache: List['Word'] = _cachef.PKL.List

#=======================================================

@dataclass
class Word:
    
    rline: list[str]
    index: int
    
    @cached_property
    def word(self) -> str:
        return self.rline[self.index].strip(' ().,?\\/\n-:').replace('.', '')

    @cached_property
    def line(self) -> list['Word']:
        return cache.filtered(lambda w: w.rline==self.rline).read()

    @cached_property
    def next(self) -> 'None|Word':
        if len(self.line) > self.index+1:
            return self.line[self.index+1]

    @cached_property
    def nexts(self) -> list['Word']:
        return [w.next for w in self.instances if w.next]

    def __repr__(self) -> str:
        return f'Word({self.word})'

    @cached_property
    def instances(self) -> list['Word']:
        return [f for f in cache if f.word==self.word]

#=======================================================