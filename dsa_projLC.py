#1541. Minimum Insertions to Balance a Parentheses String

class Solution:
    def minInsertions(self, s: str) -> int:
        n=len(s)
        i=0
        stk=[]
        l=0
        ans=0
        while i<n:
            if s[i]=='(':
                stk.append(i)
                l += 1
                i += 1
            else:
                if l:
                    if (i+1)>=n or s[i+1]!=')':
                        ans += 1
                        i += 1
                    else:
                        i += 2
                    stk.pop()
                    l -= 1
                else:
                    if (i+1)>=n or s[i+1]!=')':
                        ans += 2
                        i += 1
                    else:
                        ans += 1
                        i += 2
        return ans + 2*l



#LC- 301. Remove Invalid Parentheses

class Solution:
    def removeInvalidParentheses(self, s: str) -> List[str]:
        ans=[]
        
        def get_min(s,n):
            stk=[]
            i=0
            while i<n:
                if s[i] not in '()':
                    i += 1
                    continue
                if stk==[] or s[i]=='(':
                    stk.append(s[i])
                else:
                    if stk[-1]=='(':
                        stk.pop()
                    else:
                        stk.append(s[i])
                i += 1
            return len(stk)
        
        def inValid(s,rem,n,d):
            if rem==0:
                m=get_min(s,n)
                if m==0 :
                    ans.append(s)

                return
            for i in range(n):
                if s[i] not in '()':
                    continue
                lft=s[:i]
                ryt=s[i+1:]
                if d.get(lft+ryt)==None:
                    inValid(lft+ryt,rem-1,n-1,d)
                    d[lft+ryt]=1
            return
        
        n=len(s)
        minrem=get_min(s,n)
        inValid(s,minrem,n,{})
        return ans


    #3727. Maximum Alternating Sum of Squares
    def maxAlternatingSum(self, nums: List[int]) -> int:
        n=len(nums)
        for i in range(n):
            nums[i] *= nums[i]
        nums.sort()
        s=sum(nums)
        sub=0
        for i in range(n//2):
            sub += nums[i]
        return s-2*sub

    #3723. Maximize Sum of Squares of Digits
    def maxSumOfSquares(self, num: int, sum: int) -> str:
        if 9*num<sum:
            return ''
        quotient = sum//9
        remainder = sum % 9
        if remainder:
            ans='9'*quotient + str(remainder)
            ans += '0'*(num-(quotient+1))
        else:
            ans='9'*quotient
            ans += '0'*(num-quotient)
        return ans
                
    
    #2913. Subarrays Distinct Element Sum of Squares I
    def sumCounts(self, nums: List[int]) -> int:
        n=len(nums)
        ans=0
        for i in range(n):
            d={}
            v=0
            for j in range(i,n):
                if d.get(nums[j],-1)==-1:
                    v += 1
                d[nums[j]]=1
                ans += v*v
        return ans


     #1569. Number of Ways to Reorder Array to Get Same BST
    def numOfWays(self, nums: List[int]) -> int:
        self.m=10**9+7
        n=len(nums)
        pascal=[[1 for j in range(i+1)]for i in range(n+1)]
        for i in range(2,n):
            for j in range(1,i):
                pascal[i][j]=(pascal[i-1][j]+pascal[i-1][j-1])%self.m
        

        def dfs(a,n):
            if n<=2:
                return 1
            a1,a2=[],[]
            l1,l2=0,0
            for i in a[1:]:
                if i>a[0]:
                    a1.append(i)
                    l1 += 1 
                else:
                    a2.append(i)
                    l2 += 1 
            val=pascal[n-1][l1]
            return ((val*dfs(a1,l1)%self.m)*dfs(a2,l2))%self.m

        ans=dfs(nums,n)
        return ans%self.m-1


    #3942. Minimum Operations to Sort a Permutation
    def minOperations(self, nums: List[int]) -> int:
        ind0=-1
        n=len(nums)
        for i in range(n):
            if nums[i]==0:
                ind0=i
                break
        prev,next=(n+(ind0-1))%n,(ind0+1)%n
        if nums[prev]==1:
            f=1
            val=1
        else:
            f=-1
            val=n-1
        for i in range(prev,-1,-1):
            if nums[i]!=val:
                return -1
            val += f
            val=(n+val)%n
        for i in range(n-1,next-1,-1):
            if nums[i]!=val:
                return -1
            val += f
            val=(n+val)%n
        if nums[0]-nums[n-1]==-n+1:
            return 0
        elif nums[0]-nums[n-1]==n-1:
            return 1
        if f==1:
            return min(ind0+2,n-ind0)
        return min(ind0,n-ind0+2)



    #3619. Count Islands With Total Value Divisible by K
    def countIslands(self, grid: List[List[int]], k: int) -> int:
        def dfs(a,i,j,r,c):
            v=a[i][j]
            a[i][j]=0
            if (i+1)<r and a[i+1][j]:
                v += dfs(a,i+1,j,r,c)
            if (i-1)>=0 and a[i-1][j]:
                v += dfs(a,i-1,j,r,c)
            if (j+1)<c and a[i][j+1]:
                v += dfs(a,i,j+1,r,c)
            if (j-1)>=0 and a[i][j-1]:
                v += dfs(a,i,j-1,r,c)
            return v
                
        r=len(grid)
        c=len(grid[0])
        count = 0
        for i in range(r):
            for j in range(c):
                if grid[i][j]:
                    v = dfs(grid,i,j,r,c)
                    if v%k==0:
                        count += 1
        return count


    #3963. Create Grid With Exactly One Path
    def createGrid(self, m: int, n: int) -> list[str]:
        a=[]
        for i in range(m):
            l=''
            for j in range(n):
                if i==0 or j==n-1:
                    l += '.'
                else:
                    l += '#'
            a.append(l)
        return a

    #3882. Minimum XOR Path in a Grid
    def minCost(self, grid: list[list[int]]) -> int:
        n,m=len(grid),len(grid[0])
        dp=[[[False for k in range(1024)] for i in range(m)] for j in range(n)]
        dp[0][0][grid[0][0]]=True
        for i in range(1,m):
            for k in range(1024):
                if dp[0][i-1][k]:
                    dp[0][i][k^grid[0][i]]=True
        for i in range(1,n):
            for k in range(1024):
                if dp[i-1][0][k]:
                    dp[i][0][k^grid[i][0]]=True
        for i in range(1,n):
            for j in range(1,m):
                for k in range(1024):
                    if dp[i-1][j][k]:
                        dp[i][j][k^grid[i][j]]=True
                    if dp[i][j-1][k]:
                        dp[i][j][k^grid[i][j]]=True
        mini=1024
        for i in range(1023,-1,-1):
            if dp[n-1][m-1][i]:
                mini=i
        return minis


    #462. Minimum Moves to Equal Array Elements II
    def minMoves2(self, nums: list[int]) -> int:
        n=len(nums)
        nums.sort()
        if n<=2:
            return -nums[0]+nums[-1]
        
        a1,a2=0,0
        for i in nums:
            a1 += abs(i-nums[n//2])
            a2 += abs(i-nums[n//2-1])
        return min(a1,a2)


    #3736. Minimum Moves to Equal Array Elements III
    def minMoves(self, nums: List[int]) -> int:
        ans=0
        v=max(nums)
        for i in nums:
            ans += v-i
        return ans


    #1385. Find the Distance Value Between Two Arrays
    def findTheDistanceValue(self, arr1: List[int], arr2: List[int], d: int) -> int:
        def binary(a,n,t):
            i,j=0,n-1
            while i<=j:
                mid=(i+j)//2
                if a[mid]>t:
                    j=mid-1
                elif a[mid]==t:
                    return mid
                else:
                    i=mid+1
            return i%n

        n=len(arr2)
        arr2.sort()
        res=0
        for i in arr1:
            ind=binary(arr2,n,i-d)
            if (arr2[ind]>(i+d)) or (arr2[ind]<(i-d)):
                res += 1
        return res


    #1524. Number of Sub-arrays With Odd Sum - 15 Nov
    def numOfSubarrays(self, arr: list[int]) -> int:
        l1,l2=0,0
        m=10**9+7
        v=0
        n=len(arr)
        ans=0
        for i in range(n):
            x=arr[i]
            v += 1
            if x&1:
                #print(l1,l2,v)
                ans += (l1*(v-1))
                ans += v
                ans += l2
                l2,l1=l1,v+l2
                v=0
                ans %= m
        if l1:
            ans += (l1*v)
        return ans%m

    
    #2243. Calculate Digit Sum of a String
    def digitSum(self, s: str, k: int) -> str:
        def fun(s,k):
            c=0
            ans=0
            v=0
            curr=''
            for i in s:
                c += 1
                v += int(i)
                if c==k:
                    curr += str(v)
                    v=0
                    c=0
            if c:
                curr += str(v)
            return curr

        n=len(s)
        while n>k:
            s=fun(s,k)
            n=len(s)
        return s


    #2914. Minimum Number of Changes to Make Binary String Beautiful
    def minChanges(self, s: str) -> int:
        ans=0
        v=1
        n=len(s)
        f=0
        for i in range(1,n):
            if s[i]==s[i-1]:
                v += 1
            else:
                v += f
                if v&1:
                    f=1
                    ans += 1
                else:
                    f=0
                v=1
        v += f
        if v&1:
            ans += 1
        return ans



class ProductOfNumbers:
    #1352. Product of the Last K Numbers
    def __init__(self):
        self.arr=[1]
        self.len=0

    def add(self, num: int) -> None:
        if num==0:
            self.arr=[1]
            self.len=0
        else:
            self.arr.append(self.arr[-1]*num)
            self.len += 1

    def getProduct(self, k: int) -> int:
        if self.len<k:
            return 0
        else:
            #print(self.arr)
            return self.arr[-1]//self.arr[self.len-k]


    
    #3360. Stone Removal Game
    def canAliceWin(self, n: int) -> bool:
        x=10
        f=False
        while n>=x:
            n -= x
            x -= 1
            f = f^True
        return f


class Cashier:
    #1357. Apply Discount Every n Orders
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n=n
        self.dic={}
        self.dis=discount
        l=len(prices)
        for i in range(l):
            self.dic[products[i]]=prices[i]
        self.count=0


    def getBill(self, product: list[int], amount: list[int]) -> float:
        bill=0
        self.count += 1
        l=len(amount)
        for i in range(l):
            bill += amount[i]*self.dic[product[i]]
        if self.count==self.n:
            self.count=0
            bill *= ((100-self.dis)/100)
        return bill

