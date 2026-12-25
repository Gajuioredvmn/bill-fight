import sys; sys.path.insert(0,'/home/claude/w/t'); from pw import *
g=Page('t/th.html',1500,1250); g.wait()
ids=g.ev("ids('hair')"); print(ids); g.ev("([i,c])=>go(i,c,'head')",[ids,6]); g.shot('/home/claude/w/t/hair.jpg')
ids=g.ev("ids('outfit')"); print(ids); g.ev("([i,c])=>go(i,c,'body')",[ids,7]); g.shot('/home/claude/w/t/outfit.jpg'); g.close()
