#program
    
#list = [1,2,3,4,5,6,7,8,9,10]
#item = 7
#print(binary_num([1,2,3,4,5,6,7,9,10],7)
class solution(object):
    def firstbadversion(self,n):
        low=1
        high=n
        while(low==high):
            mid=(high+low)//2
            version=mid
            if isbadversion(version):
                high=mid
                return true
            else:
                low=mid+1
        return False
                     


