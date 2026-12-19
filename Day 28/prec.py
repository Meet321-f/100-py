# Problem Statement: Ek string s di hogi. Aapko bina kisi repeating character ke sabse lambi substring ki length batani hai.

class Solution:
    def lengthOfLongestSubstring(self , s:str) -> int:
        char_set = set()
        left = 0
        max_length = 0

        for right in range(len(s)):
            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1

            char_set.add(s[right])
            max_length = max(max_length , right - left + 1)

        return max_length
        
sol = Solution()
s = "stringstringssss"
print(sol.lengthOfLongestSubstring(s))

# fixed Size window
# maximum sum of subarray of size k
class Solution:
    def maxSum(self , arr , k: int) -> int:
        n = len(arr)
        if n < k:
            return -1

        max_sum = 0
        window_sum = sum(arr[::k])

        for i in range(k, n):
            window_sum = window_sum - arr[ i - k] + arr[i]
            max_sum = max(max_sum , window_sum)
        return max_sum

sol = Solution()
arr = [4, 2, 7, 1, 8, 3, 5]
k = 3

print(sol.maxSum(arr , k))


