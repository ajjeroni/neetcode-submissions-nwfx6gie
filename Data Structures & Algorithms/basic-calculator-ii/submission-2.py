class Solution:
    def calculate(self, s: str) -> int:
        # two pass
        # stack
        # we focus on mult and div first
        # as we add integers we have their proper sign for them
        # then we focus on whats left 

        no_space = []
        stack = []
        sign = 1
        p = 0
        while p < len(s):
            if s[p] != ' ':
                no_space.append(s[p])
            p += 1
        s = no_space

        def getNum(i):
            l = i
            r = l + 1
            num = int(s[l])
            while r < len(s) and s[r].isdigit():
                num = num * 10 + int(s[r])
                r += 1
            
            return [num, r - 1]
        
        p = 0
        while p < len(s):
            
            if s[p] == '/':
                nxt, p = getNum(p + 1)
                stack.append(int(stack.pop() / nxt))
            elif s[p] == '*':
                nxt, p = getNum(p + 1)
                stack.append(stack.pop() * nxt)
            elif s[p] == '+':
                sign = 1
            elif s[p] == '-':
                sign = -1
            else:
                num, p = getNum(p)
                stack.append(num * sign)
            p += 1

        return sum(stack)


        
