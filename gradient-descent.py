# writing a Python program to minimize f(x) = x ^ 2 using Gradient descent Algorithm

class Solution:
    def get_minimizier(self, iteration: int, learning_rate: float, initial_value: float)-> float:
        minimizer = initial_value

        for _ in range(iteration):
            derivative = 2 * minimizer
            minimizer -= learning_rate * derivative

        return round(minimizer, 2)

minimizer = Solution().get_minimizier(1000, 0.01, 10)