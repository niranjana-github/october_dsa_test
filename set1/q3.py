class solution():
  def second_high(self,n,rec):
    high=rec[0]
    sec=None
    for i in rec:
      if i>high:
        sec=high
        high=i
      if i<high:
        if sec is None or i>sec:
          sec=i
    return sec
s=solution()
print(s.second_high(9,[31, 28 ,35, 35, 29, -4, 35, 28, 30]))
