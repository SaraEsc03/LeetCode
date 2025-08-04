class Solution:
    def findMatrix(self, nums):
        matrix = []
        sol = []

        def solution(nums):
            if len(nums) == 0:
                return

            for x in nums[:]:  
                if x not in sol:
                    sol.append(x)
                    nums.remove(x)
            matrix.append(sol[:])
            sol.clear() 

            solution(nums)

        solution(nums)
        return matrix
    
nums = [1, 3, 4, 1, 2, 3, 1]
sol = Solution()
resultado = sol.findMatrix(nums)
print(resultado)