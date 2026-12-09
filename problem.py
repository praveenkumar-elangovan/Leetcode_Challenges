#Remove Duplicates from Sorted Array

def removeDuplicates(self, nums: list[int]) -> int:
        k = 1
        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1]:
                nums[k] = nums[i]
                k += 1

        return k


#remove elements

def removeElement(self, nums: list[int], val: int) -> int:
        k = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
        return k


 #Find the Index of the First Occurrence in a String

def strStr(self, haystack: str, needle: str) -> int:
        n = len(haystack)
        m = len(needle)

        for i in range(n - m + 1):
            if haystack[i:i + m] == needle:
                return i

        return -1


 # Search Insert Position

def searchInsert(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) 

            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1


 #Length of Last Word

def lengthOfLastWord(self, s: str) -> int:
        return len(s.split()[-1])


 #plus one

def plusOne(self, digits: list[int]) -> list[int]:
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0
        return [1] + digits     



 #Sqrt


def mySqrt(self, x: int) -> int:
        i = 0
        while (i + 1) * (i + 1) <= x:
            i = i + 1
        return i   


 #  merge sorted array

def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None: 
        i, j, k = m - 1, n - 1, m + n - 1

        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1
            k -= 1



nums1 = [1, 2, 3, 0, 0, 0]
Solution().merge(nums1, 3, [2, 5, 6], 3)
print(nums1)


nums1 = [1]
Solution().merge(nums1, 1, [], 0)
print(nums1)

nums1 = [0]
Solution().merge(nums1, 0, [1], 1)
print(nums1)     



            





