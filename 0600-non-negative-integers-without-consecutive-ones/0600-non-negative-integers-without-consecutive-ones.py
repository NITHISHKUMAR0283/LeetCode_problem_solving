class Solution(object):
    def findIntegers(self, num):
        f = [0] * 32
        f[0] = 1
        f[1] = 2
        for i in range(2, len(f)):
            f[i] = f[i - 1] + f[i - 2]

        i = 30
        total = 0
        prev_bit = 0

        while i >= 0:
            if (num & (1 << i)) != 0:
                total += f[i]
                if prev_bit == 1:
                    total -= 1
                    break
                prev_bit = 1
            else:
                prev_bit = 0
            i -= 1

        return total + 1