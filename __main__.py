from philh_myftp_biz.terminal.Args import Args
from philh_myftp_biz.pc import loc
from . import cache, Word
from random import choice
import shlex

if len(cache) < Args['lines']:

    train_txt = loc.script.child('train.txt')

    for line in train_txt.open().readlines()[:Args['lines']]:

        try:
            rline: list[str] = shlex.split(line.lower())
        except ValueError:
            continue

        for x, rword in enumerate(rline):
            if rword != "":
                word = Word(
                    rline = rline,
                    index = x
                )
                print(word)
                cache += word

word  = choice(cache.read())
while True:
    
    print(' ' + word.word, flush=True, end="")

    if word.next:
        word = word.next[0]
    else:
        print('.', flush=True)
        word  = choice(cache.read())

