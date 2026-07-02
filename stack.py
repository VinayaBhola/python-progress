class solution(object):
   def dailytemp(self, temp):
        n=len(temp)
        result= [0] * n
        for i in range(n):
            for j in range(i + 1, n):
                if temp[j] > temp[i]:
                    result[i] =j - i
                    break
        return result
print(solution().dailytemp([45,67,63,56,97]))
'''class solution(object):
    def dailytemp(self, temp):
        n = len(temp)
        result = [0] * n
        for i in range(n):
            for j in range(i + 1, n):
                if temp[j] > temp[i]:
                    result[i] = j - i
                    break
        return result
print(solution().dailytemp([74,75,76]))'''
             
   