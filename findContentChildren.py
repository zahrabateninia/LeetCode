#  455 Assign Cookies

# Each child can receive at most one cookie.
# Each cookie can be given to at most one child.
# A child is satisfied only if cookie_size >= greed_factor.
# You want to satisfy as many children as possible.

# Give the smallest suitable cookie to the least greedy child.


def findContentChildren(self, g: list[int], s: list[int]) -> int:
    g.sort()
    s.sort()

    i = 0  # pointer for children
    j = 0  # pointer for cookies

    content = 0

    while i < len(g) and j < len(s):
        if s[j] >= g[i]:
            # This cookie satisfies this child
            content += 1
            i += 1

        # Use this cookie and move to the next one
        j += 1

    return content
