class Solution():
  def pivot(self,n,rec):
    lsum=0
    rsum=0
    t=0
    for i in rec:
      t=t+i

    for i in range(n):
      rsum=t-lsum-rec[i]
      
      if lsum==rsum:
        return i
      else:
        lsum=lsum+rec[i]
    return -1

s=Solution()
print(s.pivot(6,[3,-2,5,4,1,5]))
