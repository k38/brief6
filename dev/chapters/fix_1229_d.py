# 12/29 火の光の中心を、まきと炎がふれる所まで下げる（fix_1229_c.py のあと）。当てるのは1回だけ（もう当ててある）。
import sys;sys.path.insert(0,'chapters')
from lib import rep,save
rep("hikariHi(sp,g,s<.36?.13:.17)","hikariHi(sp,g,s<.36?.03:.0)")
rep("d<0?d*2.7:d","d<0?d*3.6:d")
rep("y+Math.max(h,0)+.04*s,z+.03]),3));","y+Math.max(h,0)+.015*s,z+.03]),3));")
save()
