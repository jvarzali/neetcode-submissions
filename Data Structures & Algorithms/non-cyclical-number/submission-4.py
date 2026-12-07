class Solution:
    def isHappy(self, n: int) -> bool:
        def ans(x: int) -> int:
            a = 0
            
            while x >= 10:
                a += (x % 10) ** 2
                x = x // 10

            return a + (x ** 2)
        
        if n == 1:
            return True

        hashset = set()
        hashset.add(n)
        x = ans(n)

        while x not in hashset:
            if x == 1:
                return True
            hashset.add(x)
            x = ans(x)


        return False