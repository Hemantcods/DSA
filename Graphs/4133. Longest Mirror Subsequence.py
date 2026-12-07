from collections import defaultdict

class Solution:
    def longestMirrorSubsequence(self, nums: list[int]) -> int:
        n = len(nums)
        # pdp[i][sum] = set of possible lengths
        # using nums[0:i]
        # sdp[i][sum] = set of possible lengths
        # using nums[i:n]
        pdp = [defaultdict(set) for _ in range(n + 1)]
        sdp = [defaultdict(set) for _ in range(n + 1)]
        pdp[0][0].add(0)
        sdp[n][0].add(0)
        # Build prefix DP
        for i in range(1, n + 1):
            x = nums[i - 1]
            for s, lengths in pdp[i - 1].items():
                for l in lengths:
                    # Don't take
                    pdp[i][s].add(l)
                    # Take
                    pdp[i][s + x].add(l + 1)
        # Build suffix DP
        for i in range(n - 1, -1, -1):
            x = nums[i]
            for s, lengths in sdp[i + 1].items():
                for l in lengths:
                    # Don't take
                    sdp[i][s].add(l)
                    # Take
                    sdp[i][s + x].add(l + 1)
        ans = 1
        # Even length: anchor is a gap
        for i in range(n + 1):
            common_sums = pdp[i].keys() & sdp[i].keys()
            for s in common_sums:
                common_lengths = pdp[i][s] & sdp[i][s]
                if common_lengths:
                    ans = max(ans, 2 * max(common_lengths))
        # Odd length: anchor is an element
        for i in range(n):
            common_sums = pdp[i].keys() & sdp[i + 1].keys()
            for s in common_sums:
                common_lengths = (
                    pdp[i][s] & sdp[i + 1][s]
                )
                if common_lengths:
                    ans = max(ans, 2 * max(common_lengths) + 1)
        return ans