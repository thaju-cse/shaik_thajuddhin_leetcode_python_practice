class Solution:
    def bestClosingTime(self, customers: str) -> int:
        n_penalty = customers.count('N')
        y_penalty = 0
        previous_min_penalty = n_penalty + y_penalty
        temp_penalty = 0
        i = len(customers)
        ans = i
        for v in customers[::-1]:
            i -= 1
            if v == 'Y':
                y_penalty += 1
                # n_penalty -= 1
            else:
                n_penalty -= 1
            temp_penalty = y_penalty + n_penalty

            if temp_penalty <= previous_min_penalty:
                previous_min_penalty = temp_penalty
                ans = i
        return ans


            
