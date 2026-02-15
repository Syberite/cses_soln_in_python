# Problem: Palindrome Reorder
# Contest: CSES - CSES Problem Set
# URL: https://cses.fi/problemset/task/1755
# Memory Limit: 512 MB
# Time Limit: 1000 ms

import sys
from collections import deque
import heapq

s = input()
l = len(s)
s = [i for i in s]
a = [0]*l
d = {}
for i in s:
    if i not in d:
        d[i]=1
    else:
        d[i] += 1
#check if soln exists
c = 0
i = 0
for j in d.keys():
    if d[j] % 2 == 1:
        c+=1
        if c>= 2:
            
            break
        else:
            a[l//2] = j
            d[j]-=1
        
    while(d[j] >= 2):
        a[i] = j
        a[l-i-1] = j
        i+=1
        d[j]-=2
if 0 in a:
    print("NO SOLUTION")
else:
    print("".join(a))
        
    
    
        
        
    
    

