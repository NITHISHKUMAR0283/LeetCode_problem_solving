class Solution(object):
    def distributeCookies(self, cookies, k):

        cookies.sort(reverse=True)
        minimum = [float("inf")]

        def explore(children, curr_cookie):
            if curr_cookie == len(cookies):
                minimum[0] = min(minimum[0], max(children))
                return

            seen = set()
            for c in range(k):
                if children[c] in seen:
                    continue
                if children[c] + cookies[curr_cookie] >= minimum[0]:
                    continue

                seen.add(children[c])
                children[c] += cookies[curr_cookie]
                explore(children, curr_cookie + 1)
                children[c] -= cookies[curr_cookie]

        children = [0] * k
        explore(children, 0)
        return minimum[0]