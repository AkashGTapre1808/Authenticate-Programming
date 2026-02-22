ef calculate_factorial_iterative(number):
  """Calculates the factorial using a for loop."""
  if number < 0:
    return "Factorial is not defined for negative numbers"
  elif number == 0:
    return 1
  else:
    factorial = 1
    for i in range(1, number + 1):
      factorial *= i
    return factorial

# Example usage:
num = 6
result = calculate_factorial_iterative(num)
print(f"The factorial of {num} is {result}")
# Output: The factorial of 6 is 720