class Solution:
    def minDecreasingSub(self, arr):
        ends = []  # Stores the ending element of each subsequence

        for num in arr:
            pos = self.getUpperBound(ends, num)

            if pos < len(ends):
                ends[pos] = num
            else:
                ends.append(num)

        return len(ends)

    def getUpperBound(self, arr, key):
        left, right = 0, len(arr) - 1
        ans = len(arr)

        while left <= right:
            mid = (left + right) // 2

            if key < arr[mid]:
                ans = mid
                right = mid - 1
            else:
                left = mid + 1

        return ans


'''
    Approach: Greedy + Binary Search
    
    1. Maintain a sorted array `ends` containing the
       ending elements of the subsequences.
    
    2. For each element, find the first element in
       `ends` that is strictly greater than the current
       element (Upper Bound).
    
    3. If found, replace it with the current element.
       Otherwise, append the current element.
    
    4. The size of `ends` gives the minimum number
       of strictly decreasing subsequences.
    
    Time Complexity : O(n log n)
    Space Complexity: O(n)
'''
