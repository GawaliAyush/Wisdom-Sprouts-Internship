# from collections import Counter, defaultdict
# import math


# # Q1. Reverse a number without converting it into a string.
# def q1_reverse_number(n):
#     sign = -1 if n < 0 else 1
#     n = abs(n)
#     rev = 0
#     while n > 0:
#         digit = n % 10
#         rev = rev * 10 + digit
#         n //= 10
#     return sign * rev
# # print(q1_reverse_number(-1234))  # -4321


# # Q2. Check whether a number is a palindrome.
# def q2_number_palindrome(n):
#     if n < 0:
#         return False
#     return n == q1_reverse_number(n)
# # print(q2_number_palindrome(121))  # True


# # Q3. Check whether a number is an Armstrong number.
# def q3_armstrong(n):
#     if n < 0:
#         return False
#     digits = str(n)
#     power = len(digits)
#     return sum(int(digit) ** power for digit in digits) == n
# # print(q3_armstrong(153))  # True


# # Q4. Find the factorial of a number using a loop.
# def q4_factorial(n):
#     if n < 0:
#         raise ValueError("Factorial is not defined for negative integers.")
#     result = 1
#     for i in range(2, n + 1):
#         result *= i
#     return result
# # print(q4_factorial(5))  # 120


# # Q5. Generate the Fibonacci series up to N terms.
# def q5_fibonacci(n):
#     if n < 0:
#         raise ValueError("N cannot be negative.")
#     a, b = 0, 1
#     series = []
#     for _ in range(n):
#         series.append(a)
#         a, b = b, a + b
#     return series
# # print(q5_fibonacci(7))  # [0, 1, 1, 2, 3, 5, 8]


# # Q6. Check whether a number is prime.
# def q6_is_prime(n):
#     if n < 2:
#         return False
#     for i in range(2, math.isqrt(n) + 1):
#         if n % i == 0:
#             return False
#     return True
# # print(q6_is_prime(29))  # True


# # Q7. Print all prime numbers between 1 and 100.
# def q7_primes_1_to_100():
#     return [n for n in range(1, 101) if q6_is_prime(n)]
# # print(q7_primes_1_to_100())


# # Q8. Find the GCD and LCM of two numbers.
# def q8_gcd_lcm(a, b):
#     gcd_value = math.gcd(a, b)
#     lcm_value = 0 if a == 0 or b == 0 else abs(a * b) // gcd_value
#     return gcd_value, lcm_value
# # print(q8_gcd_lcm(12, 18))  # (6, 36)


# # Q9. Reverse a string without using slicing.
# def q9_reverse_string(s):
#     result = ""
#     for char in s:
#         result = char + result
#     return result
# # print(q9_reverse_string("Python"))  # nohtyP


# # Q10. Check whether a string is a palindrome.
# def q10_string_palindrome(s):
#     left, right = 0, len(s) - 1
#     while left < right:
#         if s[left] != s[right]:
#             return False
#         left += 1
#         right -= 1
#     return True
# # print(q10_string_palindrome("madam"))  # True


# # Q11. Count vowels, consonants, digits and special characters in a string.
# def q11_count_characters(s):
#     vowels = consonants = digits = special = 0
#     for char in s:
#         if char.isalpha():
#             if char.lower() in "aeiou":
#                 vowels += 1
#             else:
#                 consonants += 1
#         elif char.isdigit():
#             digits += 1
#         else:
#             special += 1
#     return {
#         "vowels": vowels,
#         "consonants": consonants,
#         "digits": digits,
#         "special_characters": special
#     }
# # print(q11_count_characters("Hello 123!"))


# # Q12. Find the frequency of each character in a string.
# def q12_character_frequency(s):
#     return dict(Counter(s))
# # print(q12_character_frequency("banana"))  # {'b': 1, 'a': 3, 'n': 2}


# # Q13. Find the first non-repeating character in a string.
# def q13_first_non_repeating(s):
#     counts = Counter(s)
#     for char in s:
#         if counts[char] == 1:
#             return char
#     return None
# # print(q13_first_non_repeating("swiss"))  # w


# # Q14. Remove duplicate characters from a string, preserving order.
# def q14_remove_duplicate_characters(s):
#     result = ""
#     seen = set()
#     for char in s:
#         if char not in seen:
#             result += char
#             seen.add(char)
#     return result
# # print(q14_remove_duplicate_characters("programming"))  # progamin


# # Q15. Check whether two strings are anagrams.
# def q15_are_anagrams(a, b):
#     a_clean = "".join(char.lower() for char in a if char.isalnum())
#     b_clean = "".join(char.lower() for char in b if char.isalnum())
#     return Counter(a_clean) == Counter(b_clean)
# # print(q15_are_anagrams("listen", "silent"))  # True


# # Q16. Find the longest word in a sentence.
# def q16_longest_word(sentence):
#     words = sentence.split()
#     if not words:
#         return ""
#     return max(words, key=len)
# # print(q16_longest_word("Python is easy to learn"))  # Python


# # Q17. Find the second-largest distinct element without using sort().
# def q17_second_largest(numbers):
#     largest = second = None
#     for value in numbers:
#         if largest is None or value > largest:
#             if value != largest:
#                 second = largest
#             largest = value
#         elif value != largest and (second is None or value > second):
#             second = value
#     return second
# # print(q17_second_largest([10, 5, 8, 10, 3]))  # 8


# # Q18. Remove duplicate elements from a list without using set().
# def q18_remove_duplicates(items):
#     result = []
#     for item in items:
#         if item not in result:
#             result.append(item)
#     return result
# # print(q18_remove_duplicates([1, 2, 2, 3, 1]))  # [1, 2, 3]


# # Q19. Find common elements between two lists (without duplicates).
# def q19_common_elements(a, b):
#     result = []
#     for item in a:
#         if item in b and item not in result:
#             result.append(item)
#     return result
# # print(q19_common_elements([1, 2, 3], [2, 3, 4]))  # [2, 3]


# # Q20. Move all zeros to the end, preserving the order of other elements.
# def q20_move_zeros(numbers):
#     nonzero = [value for value in numbers if value != 0]
#     return nonzero + [0] * (len(numbers) - len(nonzero))
# # print(q20_move_zeros([0, 1, 0, 3, 12]))  # [1, 3, 12, 0, 0]


# # Q21. Find the missing number in a list containing numbers from 1 to N.
# def q21_missing_number(numbers, n):
#     return n * (n + 1) // 2 - sum(numbers)
# # print(q21_missing_number([1, 2, 4, 5], 5))  # 3


# # Q22. Maximum difference where the larger element appears after the smaller.
# def q22_max_difference(numbers):
#     if len(numbers) < 2:
#         return None
#     minimum = numbers[0]
#     best = None
#     for value in numbers[1:]:
#         difference = value - minimum
#         if best is None or difference > best:
#             best = difference
#         minimum = min(minimum, value)
#     return best
# # print(q22_max_difference([2, 3, 10, 6, 4, 8]))  # 8


# # Q23. Rotate a list to the right by K positions.
# def q23_rotate_right(numbers, k):
#     if not numbers:
#         return []
#     k %= len(numbers)
#     if k == 0:
#         return numbers[:]
#     return numbers[-k:] + numbers[:-k]
# # print(q23_rotate_right([1, 2, 3, 4, 5], 2))  # [4, 5, 1, 2, 3]


# # Q24. Find all unique pairs whose sum equals a target.
# def q24_pairs_with_sum(numbers, target):
#     seen = set()
#     pairs = set()
#     for value in numbers:
#         other = target - value
#         if other in seen:
#             pairs.add(tuple(sorted((value, other))))
#         seen.add(value)
#     return sorted(pairs)
# # print(q24_pairs_with_sum([1, 2, 3, 4, 5], 6))  # [(1, 5), (2, 4)]


# # Q25. Count the frequency of each word in a paragraph.
# def q25_word_frequency(paragraph):
#     words = paragraph.lower().split()
#     cleaned = [word.strip(".,!?;:'\"()[]{}") for word in words]
#     return dict(Counter(word for word in cleaned if word))
# # print(q25_word_frequency("Python is easy. Python is useful."))


# # Q26. Merge two dictionaries; add values for keys present in both.
# def q26_merge_dictionaries(first, second):
#     result = first.copy()
#     for key, value in second.items():
#         result[key] = result.get(key, 0) + value
#     return result
# # print(q26_merge_dictionaries({"a": 10, "b": 20}, {"b": 5, "c": 7}))


# # Q27. Sort a dictionary based on its values.
# def q27_sort_dictionary(data):
#     return dict(sorted(data.items(), key=lambda item: item[1]))
# # print(q27_sort_dictionary({"a": 3, "b": 1, "c": 2}))


# # Q28. Find the student with the highest marks.
# def q28_top_student(students):
#     if not students:
#         return None
#     return max(students, key=lambda student: student["marks"])
# # print(q28_top_student([{"name": "Asha", "marks": 85}, {"name": "Ravi", "marks": 92}]))


# # Q29. Group words based on their first character.
# def q29_group_by_first_character(words):
#     groups = defaultdict(list)
#     for word in words:
#         if word:
#             groups[word[0].lower()].append(word)
#     return dict(groups)
# # print(q29_group_by_first_character(["apple", "ant", "bat", "ball"]))


# # Q30. Convert two lists into a dictionary.
# def q30_lists_to_dictionary(keys, values):
#     if len(keys) != len(values):
#         raise ValueError("Both lists must have the same length.")
#     return dict(zip(keys, values))
# # print(q30_lists_to_dictionary(["name", "age"], ["Asha", 20]))


# # Q31. Recursive function to calculate factorial.
# def q31_recursive_factorial(n):
#     if n < 0:
#         raise ValueError("Factorial is not defined for negative integers.")
#     if n <= 1:
#         return 1
#     return n * q31_recursive_factorial(n - 1)
# # print(q31_recursive_factorial(5))  # 120


# # Q32. Recursive function to find the sum of digits.
# def q32_sum_of_digits(n):
#     n = abs(n)
#     if n < 10:
#         return n
#     return n % 10 + q32_sum_of_digits(n // 10)
# # print(q32_sum_of_digits(1234))  # 10


# # Q33. Implement your own map() function without using built-in map().
# def q33_my_map(function, iterable):
#     result = []
#     for item in iterable:
#         result.append(function(item))
#     return result
# # print(q33_my_map(lambda x: x * x, [1, 2, 3]))  # [1, 4, 9]


# # Q34. Return a new list containing only even numbers.
# def q34_even_numbers(numbers):
#     result = []
#     for number in numbers:
#         if number % 2 == 0:
#             result.append(number)
#     return result
# # print(q34_even_numbers([1, 2, 3, 4, 5, 6]))  # [2, 4, 6]


# # Q35. Flatten a nested list (works for lists nested to any depth).
# def q35_flatten(nested):
#     result = []
#     for item in nested:
#         if isinstance(item, list):
#             result.extend(q35_flatten(item))
#         else:
#             result.append(item)
#     return result
# # print(q35_flatten([1, [2, [3, 4]], 5]))  # [1, 2, 3, 4, 5]


# # Q36. Student Management System.
# def q36_student_management():
#     students = {}

#     while True:
#         print("\\n1.Add  2.Display  3.Search  4.Update  5.Delete  0.Exit")
#         choice = input("Choice: ")

#         if choice == "1":
#             student_id = input("Student ID: ")
#             if student_id in students:
#                 print("ID already exists.")
#                 continue
#             name = input("Name: ")
#             marks = float(input("Marks: "))
#             students[student_id] = {"name": name, "marks": marks}
#             print("Student added.")

#         elif choice == "2":
#             if not students:
#                 print("No student records.")
#             for student_id, details in students.items():
#                 print(student_id, details)

#         elif choice == "3":
#             student_id = input("Student ID to search: ")
#             print(students.get(student_id, "Student not found."))

#         elif choice == "4":
#             student_id = input("Student ID to update: ")
#             if student_id in students:
#                 students[student_id]["name"] = input("New name: ")
#                 students[student_id]["marks"] = float(input("New marks: "))
#                 print("Student updated.")
#             else:
#                 print("Student not found.")

#         elif choice == "5":
#             student_id = input("Student ID to delete: ")
#             if students.pop(student_id, None) is None:
#                 print("Student not found.")
#             else:
#                 print("Student deleted.")

#         elif choice == "0":
#             break
#         else:
#             print("Invalid choice.")


# # Q37. Bank Account Management.
# def q37_bank_account_management():
#     account = None

#     while True:
#         print("\\n1.Create account  2.Deposit  3.Withdraw  4.Check balance  5.Display  0.Exit")
#         choice = input("Choice: ")

#         if choice == "1":
#             if account is not None:
#                 print("An account already exists in this session.")
#                 continue
#             name = input("Account holder name: ")
#             account_number = input("Account number: ")
#             account = {"name": name, "number": account_number, "balance": 0.0}
#             print("Account created.")

#         elif choice in {"2", "3", "4", "5"}:
#             if account is None:
#                 print("Create an account first.")
#                 continue

#             if choice == "2":
#                 amount = float(input("Deposit amount: "))
#                 if amount <= 0:
#                     print("Amount must be positive.")
#                 else:
#                     account["balance"] += amount
#                     print("Deposit successful.")

#             elif choice == "3":
#                 amount = float(input("Withdrawal amount: "))
#                 if amount <= 0:
#                     print("Amount must be positive.")
#                 elif amount > account["balance"]:
#                     print("Insufficient balance.")
#                 else:
#                     account["balance"] -= amount
#                     print("Withdrawal successful.")

#             elif choice == "4":
#                 print("Balance:", account["balance"])

#             elif choice == "5":
#                 print("Account details:", account)

#         elif choice == "0":
#             break
#         else:
#             print("Invalid choice.")


# # Q38. Employee Salary Management.
# def q38_employee_salary_management():
#     employees = {}

#     while True:
#         print("\\n1.Add employee  2.Display salary details  0.Exit")
#         choice = input("Choice: ")

#         if choice == "1":
#             employee_id = input("Employee ID: ")
#             if employee_id in employees:
#                 print("Employee ID already exists.")
#                 continue
#             name = input("Name: ")
#             basic = float(input("Basic salary: "))
#             hra = float(input("HRA: "))
#             allowance = float(input("Other allowance: "))
#             deduction_rate = float(input("Deduction percentage: "))
#             gross = basic + hra + allowance
#             deductions = gross * deduction_rate / 100
#             net = gross - deductions
#             employees[employee_id] = {
#                 "name": name,
#                 "basic": basic,
#                 "HRA": hra,
#                 "allowance": allowance,
#                 "gross_salary": gross,
#                 "deduction": deductions,
#                 "net_salary": net
#             }
#             print("Employee added.")

#         elif choice == "2":
#             if not employees:
#                 print("No employee records.")
#             for employee_id, details in employees.items():
#                 print("\\nEmployee ID:", employee_id)
#                 for key, value in details.items():
#                     print(key, ":", value)

#         elif choice == "0":
#             break
#         else:
#             print("Invalid choice.")


# # Q39. Library Management System.
# def q39_library_management():
#     books = {}  # book_id: {"title": ..., "available": True/False}

#     while True:
#         print("\\n1.Add book  2.Display available  3.Issue  4.Return  5.Search title  0.Exit")
#         choice = input("Choice: ")

#         if choice == "1":
#             book_id = input("Book ID: ")
#             if book_id in books:
#                 print("Book ID already exists.")
#             else:
#                 title = input("Book title: ")
#                 books[book_id] = {"title": title, "available": True}
#                 print("Book added.")

#         elif choice == "2":
#             available_books = [
#                 (book_id, details) for book_id, details in books.items()
#                 if details["available"]
#             ]
#             if not available_books:
#                 print("No books currently available.")
#             for book_id, details in available_books:
#                 print(book_id, "-", details["title"])

#         elif choice == "3":
#             book_id = input("Book ID to issue: ")
#             if book_id not in books:
#                 print("Book not found.")
#             elif not books[book_id]["available"]:
#                 print("Book is already issued.")
#             else:
#                 books[book_id]["available"] = False
#                 print("Book issued.")

#         elif choice == "4":
#             book_id = input("Book ID to return: ")
#             if book_id not in books:
#                 print("Book not found.")
#             elif books[book_id]["available"]:
#                 print("This book was not issued.")
#             else:
#                 books[book_id]["available"] = True
#                 print("Book returned.")

#         elif choice == "5":
#             query = input("Enter title to search: ").lower()
#             matches = [
#                 (book_id, details) for book_id, details in books.items()
#                 if query in details["title"].lower()
#             ]
#             if not matches:
#                 print("No matching books.")
#             for book_id, details in matches:
#                 status = "Available" if details["available"] else "Issued"
#                 print(book_id, "-", details["title"], "-", status)

#         elif choice == "0":
#             break
#         else:
#             print("Invalid choice.")


# # Q40. Task Management Application.
# def q40_task_management():
#     tasks = {}  # task_id: {"description": ..., "completed": False}
#     next_id = 1

#     while True:
#         print("\\n1.Add  2.View all  3.Update  4.Delete  5.Mark completed")
#         print("6.View completed  7.View pending  0.Exit")
#         choice = input("Choice: ")

#         if choice == "1":
#             description = input("Task description: ")
#             tasks[next_id] = {"description": description, "completed": False}
#             print("Task added with ID:", next_id)
#             next_id += 1

#         elif choice == "2":
#             if not tasks:
#                 print("No tasks.")
#             for task_id, task in tasks.items():
#                 status = "Completed" if task["completed"] else "Pending"
#                 print(task_id, task["description"], "-", status)

#         elif choice == "3":
#             task_id = int(input("Task ID to update: "))
#             if task_id in tasks:
#                 tasks[task_id]["description"] = input("New description: ")
#                 print("Task updated.")
#             else:
#                 print("Task not found.")

#         elif choice == "4":
#             task_id = int(input("Task ID to delete: "))
#             if tasks.pop(task_id, None) is None:
#                 print("Task not found.")
#             else:
#                 print("Task deleted.")

#         elif choice == "5":
#             task_id = int(input("Task ID to mark completed: "))
#             if task_id in tasks:
#                 tasks[task_id]["completed"] = True
#                 print("Task marked completed.")
#             else:
#                 print("Task not found.")

#         elif choice in {"6", "7"}:
#             wanted_status = choice == "6"
#             found = False
#             for task_id, task in tasks.items():
#                 if task["completed"] == wanted_status:
#                     status = "Completed" if wanted_status else "Pending"
#                     print(task_id, task["description"], "-", status)
#                     found = True
#             if not found:
#                 print("No matching tasks.")

#         elif choice == "0":
#             break
#         else:
#             print("Invalid choice.")


# # To run a solution, call its function, for example:
# print(q1_reverse_number(1234))
# print(q8_gcd_lcm(12, 18))

# # To run one of the menu-driven applications:
# q36_student_management()
# q37_bank_account_management()
# q38_employee_salary_management()
# q39_library_management()
# q40_task_management()
