class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        s=set()
        visited=set()
        n=min(n,6)
        def solve(press,state):
            key = (press, tuple(state))
            if key in visited:
                return
            visited.add(key)
            if press==0:
                s.add(tuple(state))
                return 
            # button 1
            solve(press-1,[not x for x in state])
            # button 2
            solve(press-1,[not x if index%2==1 else x for index,x in enumerate(state)])
            # button 3
            solve(press-1,[not x if index%2==0 else x for index,x in enumerate(state)])
            # button 4
            solve(press-1,[not x if index%3==0 else x for index,x in enumerate(state)])
            return 
        solve(presses,[True]*n)
        return len(s)