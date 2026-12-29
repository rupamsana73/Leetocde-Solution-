import numpy as np

class Solution(object):
    def maxProfit(self, n, edges, score):
        # pre[v] = bitmask of nodes that must come before v
        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        size = 1 << n
        masks = np.arange(size, dtype=np.int32)

        # cnt[mask] = number of nodes in mask
        cnt = np.zeros(size, dtype=np.int8)
        for v in xrange(n):
            cnt += ((masks >> v) & 1).astype(np.int8)

        dp = np.full(size, -1, dtype=np.int32)   # -1 = unreachable
        dp[0] = 0

        for k in xrange(n):
            # reachable masks with exactly k nodes
            layer = masks[(cnt == k) & (dp >= 0)]

            for v in xrange(n):
                bit = 1 << v
                ok = ((layer & bit) == 0) & ((layer & pre[v]) == pre[v])
                cur = layer[ok]
                nxt = cur | bit
                dp[nxt] = np.maximum(dp[nxt], dp[cur] + score[v] * (k + 1))

        return int(dp[size - 1])
        