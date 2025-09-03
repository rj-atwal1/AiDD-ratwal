"""Problem 1"""
#determine if a five-digit number is a palindrome.
num = int(input("Enter a five-digit number: ")) 

def is_palindrome(n: int) -> bool:
    str_num = str(n)
    return str_num == str_num[::-1]

print(is_palindrome(num))

""" This was way easier that the first Python class we took in jumpstart. I prompted copilot with comments to get the code generation started. Then used the agent mode. copilot suggested to used string slicing to reverse the string. I think this approach works better than converting the number to a list and reversing it because it is more concise and easier to read. """
"""Problem 2""" 
# Create a code loop that will take a number (n) and return a string of n-1 spaces divided by 2 with (1) asterick in between the set of spaces. Then loop through (n) times and add an asterick and remove a space from each side of the asterick until there are no spaces left to create a diamond pattern.
# Example input: 5
# Example output:
#     *    
#    * *   
#   * * *  
#  * * * * 
# * * * * *
#  * * * * 
#   * * *  
#    * *   
#     *
n = int(input("Enter an odd number: "))
def print_diamond(n: int) -> None:
    if n % 2 == 0:
        print("Please enter an odd number.")
        return

    # Upper part of the diamond
    for i in range(n):
        spaces = ' ' * (n - i - 1)
        asterisks = '* ' * (i + 1)
        print(spaces + asterisks.strip())

    # Lower part of the diamond
    for i in range(n - 2, -1, -1):
        spaces = ' ' * (n - i - 1)
        asterisks = '* ' * (i + 1)
        print(spaces + asterisks.strip())

print_diamond(n) 

""" I used comments to get the AI to familiarze what I was wanted to achieve. The more specific I was, the better the code was genereated. copilot did not handle the spacing correctly until I added a comment that included the exact format that I was looking for."""


"""Problem 3"""
"""Goal: Calculate daily earnings starting at 1 penny, doubling each day.
• Step 1: Write a function daily salaries(days: int) -> List[int].
• Step 2: Ask Copilot in Ask mode:
▪ “Can I use bit shifting (<<) to double salary values instead of multiplication?”
• Step 3: Implement the printing logic (day by day totals) yourself.
• Step 4: Compare results with large days input (e.g., 30).
• Reflection:
▪ Did Copilot suggest float, int, or Decimal for big values?
▪ Why does it matter?
￿ AI-First Requirements for All Problems
• Begin with a comment prompt describing the goal.
• Use Copilot only on small steps, not the whole problem.
"""
def daily_salaries(days: int) -> list[int]:
    salaries = []
    for day in range(days):
        salary = 1 << day # Using bit shifting to double the salary
        salaries.append(salary) # Append the salary for the day to the list   
    return salaries

days = int(input("Enter the number of days: "))
salaries = daily_salaries(days)
for day, salary in enumerate(salaries, start=1):
    print(f"Day {day}: ${salary / 100:.2f}")
""" Once I added comments at the beginnng of the code, the AI was able to generate the code in small steps. I had to implement the printing logic myself. The AI suggested using int for big values. It matters because using float can lead to precision issues with very large numbers, while int can handle large integers accurately."""