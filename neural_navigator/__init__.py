from collections import deque
import random
import re

def ground(command, landmarks):
    match=re.fullmatch(r"(?:go to|navigate to|find) (?:the )?([a-z0-9 _-]+)",command.strip().lower())
    if not match:
        raise ValueError("unsupported command")
    target=match.group(1).strip()
    matches=[p for name,p in landmarks if name.lower()==target]
    if len(matches)!=1:
        raise ValueError("unknown or ambiguous target")
    return matches[0]

def route(start, goal, size, blocked=()):
    blocked=set(blocked)
    def valid(p):
        return 0<=p[0]<size[0] and 0<=p[1]<size[1] and p not in blocked
    if not valid(start) or not valid(goal):
        return None
    q=deque([start]);prev={start:None}
    while q:
        p=q.popleft()
        if p==goal:
            path=[]
            while p is not None:
                path.append(p);p=prev[p]
            return path[::-1]
        x,y=p
        for n in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]:
            if valid(n) and n not in prev:
                prev[n]=p;q.append(n)
    return None

def navigate(command,landmarks,start,size,blocked=()):
    goal=ground(command,landmarks)
    path=route(start,goal,size,blocked)
    if path is None:
        raise ValueError("target unreachable")
    return path

def trial(seed=42,steps=100):
    if steps<1:
        raise ValueError("steps must be positive")
    rng=random.Random(seed)
    cases=[("go to the lab",True),("find office",True),("find mug",False),
           ("go somewhere",False),("navigate to storage",False)]
    landmarks=[("lab",(3,0)),("office",(3,3)),("mug",(1,1)),("mug",(2,2)),("storage",(1,2))]
    correct=accepted=0
    for _ in range(steps):
        command,expected=rng.choice(cases)
        try:
            navigate(command,landmarks,(0,0),(4,4),{(1,2)})
            actual=True
        except ValueError:
            actual=False
        correct+=actual==expected;accepted+=actual
    return {"cases":steps,"correct_decisions":correct,"accepted":accepted,
            "scope":"constructed grammar cases, not natural-language generalization"}
