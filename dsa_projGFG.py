class Solution:  
    #GFG - Max Path Sum Between Two Leaves      
    def maxPathSum(self, root):
        # code here
        def maxleafsum(root):
            if root==None:
                return float('-inf'), float('-inf')
                
            if root.left==None and root.right==None:
                return float('-inf'), root.data
                
            ra,rytleaf=maxleafsum(root.right)
            la,lftleaf=maxleafsum(root.left)
            ans=max(ra,la,rytleaf+lftleaf+root.data)
            return ans, max(rytleaf+root.data, lftleaf+root.data)
            
        ans=maxleafsum(root)
        if ans[0]==float('-inf'):
            return -1
        return ans[0]
        
    #Maximum Frequency with K Increments

    def maxFrequency(self, arr, k):
        arr.sort()

        left = 0
        total = 0
        ans = 1

        for right in range(len(arr)):
            total += arr[right]

            # Cost to make all elements in the window equal to arr[right]
            cost = arr[right] * (right - left + 1) - total

            # If cost exceeds k, shrink the window
            while cost > k:
                total -= arr[left]
                left += 1
                cost = arr[right] * (right - left + 1) - total

            ans = max(ans, right - left + 1)

        return ans

    #Minimum Operations to Reach n

    def minOperation(self, n):
        return n.bit_length() + n.bit_count() - 1

    #Minimum Squares with Full Cuts
    def minSquares(self, n, m):
        def dfs(m=m,n=n):
            if m==0 or n==0:
                return 0
            if m==1 or n==1:
                return max(m,n)
            if n<m:
                m,n=n,m
            return dfs(m,n%m)+n//m
        return dfs()

    #Adding Ones
    def update(self, n: int, updates: list[int]) -> list[int]:
        ans=[0 for i in range(n)]
        for i in updates:
            ans[i-1] += 1
        for i in range(1,n):
            ans[i] += ans[i-1]
        return ans

    #Roll Characters of String
    def findRollOut(self, s, roll):
        n = len(s)
        changes = [0] * (n + 1)
        for i in roll:
            changes[i] -= 1
        arr = []
        r = len(roll)
        for c, d in zip(s, changes):
            r += d
            arr.append(chr(ord("a") + (ord(c) - ord("a") + r) % 26))
        return "".join(arr)

    #Maximum Without 3 Consecutive Set Bits
    def maxValue(self, n: int) -> int:
        def fun(n,i):
            if (1<<i)>n:
                return 0,0
            ans,c=fun(n,i+1)
            if n&(1<<i):
                c += 1
            else:
                c=0
            if c==3:
                c=0
            else:
                ans += ((1<<i)&n)
            return ans,c
            
        res=fun(n,0)
        return res[0]
            
    #Successful Binary Searches Irrespective of Pivot
    def countAlwaysFound(self, arr):
        from itertools import accumulate
        n = len(arr)
        prefix_max = list(accumulate(arr, max, initial = 0))
        suffix_min, count = arr[-1] + 1, 0
        for i in range(n - 1, -1, -1):
            if arr[i] < suffix_min:
                suffix_min = arr[i]
                if prefix_max[i] < arr[i]:
                    count += 1
        return count
        

    #Shortest Path From 1 To n
    def minimumStep (self, n):
        ret=-1
        while n:
            ret+=1
            if n%3==0:
                n//=3
            else:
                n-=1
        return ret


     #Palindrome with Replacement

    def minimumSum(self, s: str) -> int:
        s = list(s)
        low, high = 0, len(s) - 1
        total = 0

        while low < high:
            if s[low] != s[high]:
                if s[low] == '?':
                    s[low] = s[high]
                elif s[high] == '?':
                    s[high] = s[low]
                else:
                    return -1
            low += 1
            high -= 1

        prev = '?'
        for c in s:
            if c != '?':
                if prev != '?':
                    total += abs(ord(c) - ord(prev))
                prev = c

        return total
        

    #Minimize Max Min Diff with Subarray Removal
    def minDiff(self, k: int, arr: list[int]) -> int:
        from itertools import accumulate
        if k == 0:
            return max(arr) - min(arr)
        n = len(arr)
        if k == n - 1:
            return 0
        prefix_min = list(accumulate(arr[:n - k], min, initial=10**9))
        prefix_max = list(accumulate(arr[:n - k], max, initial=1))
        diff = prefix_max[-1] - prefix_min[-1]
        suffix_min = suffix_max = arr[-1]
        for i in range(n - 1, k - 1, -1):
            if arr[i] < suffix_min:
                suffix_min = arr[i]
            elif arr[i] > suffix_max:
                suffix_max = arr[i]
            diff = min(diff, max(prefix_max[i - k], suffix_max) - min(prefix_min[i - k], suffix_min))
        return diff

    
    #Maximum Weight Transformation of String
    def getMaxWeight(self, s):
        n = len(s)
        dp = [0]*(n+1)

        for i in range(n):
            dp[i+1] = dp[i] + 1
            if i == 0:
                continue

            dp[i+1] = max(dp[i+1], dp[i-1] + 4 - int(s[i] == s[i-1]))

        return dp[-1]
        

    #Nth in Concatenated Decimal String
    def nthCharacter(self, n):
        digit = 1
        l = 9*10**(digit-1)*digit
        while n - l >= 0:
            n -= l
            digit += 1
            l = 9*10**(digit-1)*digit

        k = n//digit
        r = n%digit
        final_number = 10**(digit-1) - 1 + n//digit + (1 if r > 0 else 0)
        return str(final_number)[r-1]

    #Largest Sum Cycle
    def largestSumCycle(self, edge):
        ans = -1
        def dfs(v, path = {}, sum=0):
            nonlocal edge, ans
            if v == -1:
                return 

            sum += v
            if v in path:
                ans = max(ans, sum - path[v])
                return
            path[v] = sum
            dfs(edge[v], path, sum)
            edge[v] = -1
            path.pop(v)

        for i in edge:
            if edge[i] != -1:
                dfs(i)
        return ans


    #Count Tree Paths With Limited Max Edge Weight
    def maximumWeight(self, n, edges, queries):
        from operator import itemgetter
        parent = list(range(n + 1))
        size = [1] * (n + 1)
        size[0] = 0

        def find(u: int) -> int:
            if parent[u] != u:
                parent[u] = find(parent[u])
            return parent[u]

        edges.sort(key=itemgetter(2))
        q_order = sorted(range(len(queries)), key=queries.__getitem__)
        answers = [0] * len(queries)
        e_i = count = 0
        for q_i in q_order:
            w = queries[q_i]
            while e_i < n - 1 and edges[e_i][2] <= w:
                u, v, _ = edges[e_i]
                u, v = find(u), find(v)
                if u != v:
                    count += size[u] * size[v]
                    size[u] += size[v]
                    parent[v] = u
                e_i += 1
            answers[q_i] = count
        return answers


     #Minimum Days
    def getMinimumDays(self, s: str, p: list[int]) -> int:
        s = list(s)
        day = 0
        n=len(s)
        for i in range(n-1):

            if s[i] != "?" and s[i] == s[i+1]:
                while s[i] == s[i+1]:
                    s[p[day]] = "?"
                    day += 1
        return day


    #K-th Missing in Natural Numbers
    def findKthSmall(self, arr, k):
        i = 0
        start = 0
        arr.sort()
        n=len(arr)
        while i < n and start + k >= arr[i]:
            k -= (arr[i] - start - 1)
            start = arr[i]
            i += 1
        return start + k


    #Character at Position in Infinite String
    def posInfinite(self, s: str, pos: int) -> str:
        if pos <= len(s):
            return s[pos - 1]

        lengths = [len(s)]
        step = 1

        while lengths[-1] < pos:
            lengths.append(2 * lengths[-1] + step)
            step += 1

        for i in range(len(lengths) - 1, 0, -1):
            prev_len = lengths[i - 1]

            if pos <= prev_len:
                continue

            elif pos <= prev_len + i:
                return '$'

            else:
                pos = 2 * prev_len + i + 1 - pos

        return s[pos - 1]


    #Range Vowel Count Queries
    def countVowels(self, s: str, queries: list[list[int]]) -> list[int]:
        n = len(s)
        vowels = {'a', 'e', 'i', 'o', 'u'}

        pref = [0]*(n+1)
        for i in range(n):
            pref[i+1] = pref[i] + (s[i] in vowels)

        res = [pref[r+1]-pref[l] for l, r in queries]
        return res



    #Count Paths Between Two Vertices
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        from collections import defaultdict
        edg=defaultdict(set)
        for ix,arr in enumerate(adj):
            for nxt in arr:
                edg[nxt].add(ix)
        from functools import cache
        @cache
        def dp(cur=v):
            nonlocal edg,u
            if cur==u:
                return 1
            ret=0
            for prv in edg[cur]:
                ret+=dp(prv)
                ret%=10**9+7
            return ret
        return dp()
