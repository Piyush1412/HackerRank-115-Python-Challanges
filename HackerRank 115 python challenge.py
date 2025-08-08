#1. Say "Hello, World!" With Python
#🔗 https://www.hackerrank.com/challenges/py-hello-world
#🧠 Solution:

print("Hello, World!")


#2. Python If-Else
#🔗 https://www.hackerrank.com/challenges/py-if-else
#🧠 Solution:
n = int(input())
if n % 2 == 1 or (n in range(6, 21)):
    print("Weird")
else:
    print("Not Weird")


#3. Arithmetic Operators
#🔗 https://www.hackerrank.com/challenges/python-arithmetic-operators
#🧠 Solution:
a = int(input())
b = int(input())
print(a + b)
print(a - b)
print(a * b)


#4. Python: Division
#🔗 https://www.hackerrank.com/challenges/python-division
#🧠 Solution:
a = int(input())
b = int(input())
print(a // b)
print(a / b)


#5. Loops
#🔗 https://www.hackerrank.com/challenges/python-loops
#🧠 Solution:
n = int(input())
for i in range(n):
    print(i * i)


#6. Write a function
#🔗 https://www.hackerrank.com/challenges/write-a-function
#🧠 Solution:
def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


#7. Print Function
#🔗 https://www.hackerrank.com/challenges/python-print
#🧠 Solution:
n = int(input())
for i in range(1, n + 1):
    print(i, end='')


#8. List Comprehensions
#🔗 https://www.hackerrank.com/challenges/list-comprehensions
#🧠 Solution:
x = int(input())
y = int(input())
z = int(input())
n = int(input())

print([[i, j, k] for i in range(x + 1) 
                  for j in range(y + 1) 
                  for k in range(z + 1) 
                  if i + j + k != n])


#9. Find the Runner-Up Score!
#🔗 https://www.hackerrank.com/challenges/find-second-maximum-number-in-a-list
#🧠 Solution:
n = int(input())
arr = list(map(int, input().split()))
print(sorted(set(arr))[-2])


#10. Nested Lists
#🔗 https://www.hackerrank.com/challenges/nested-list
#🧠 Solution:
records = []
for _ in range(int(input())):
    name = input()
    score = float(input())
    records.append([name, score])

second_lowest = sorted(set([score for name, score in records]))[1]
names = sorted([name for name, score in records if score == second_lowest])
print("\n".join(names))


#11. Finding the percentage
#🔗 https://www.hackerrank.com/challenges/finding-the-percentage
#🧠 Solution:
n = int(input())
student_marks = {}
for _ in range(n):
    line = input().split()
    name, scores = line[0], list(map(float, line[1:]))
    student_marks[name] = scores
query_name = input()
print("{:.2f}".format(sum(student_marks[query_name]) / 3))


#12. Lists
#🔗 https://www.hackerrank.com/challenges/python-lists
#🧠 Solution:
N = int(input())
arr = []
for _ in range(N):
    cmd = input().split()
    if cmd[0] == 'insert':
        arr.insert(int(cmd[1]), int(cmd[2]))
    elif cmd[0] == 'print':
        print(arr)
    elif cmd[0] == 'remove':
        arr.remove(int(cmd[1]))
    elif cmd[0] == 'append':
        arr.append(int(cmd[1]))
    elif cmd[0] == 'sort':
        arr.sort()
    elif cmd[0] == 'pop':
        arr.pop()
    elif cmd[0] == 'reverse':
        arr.reverse()


#13. Tuples
#🔗 https://www.hackerrank.com/challenges/python-tuples
#🧠 Solution:
n = int(input())
t = tuple(map(int, input().split()))
print(hash(t))


#14. sWAP cASE
#🔗 https://www.hackerrank.com/challenges/swap-case
#🧠 Solution:
def swap_case(s):
    return s.swapcase()

if __name__ == '__main__':
    s = input()
    result = swap_case(s)
    print(result)


#15. String Split and Join
#🔗 https://www.hackerrank.com/challenges/python-string-split-and-join
#🧠 Solution:
def split_and_join(line):
    return "-".join(line.split())

if __name__ == '__main__':
    line = input()
    result = split_and_join(line)
    print(result)

#16. What's Your Name?
#🔗 https://www.hackerrank.com/challenges/whats-your-name
#🧠 Solution:
def print_full_name(first, last):
    print("Hello {} {}! You just delved into python.".format(first, last))

if __name__ == '__main__':
    first_name = input()
    last_name = input()
    print_full_name(first_name, last_name)


#17. Mutations
#🔗 https://www.hackerrank.com/challenges/python-mutations
#🧠 Solution:
def mutate_string(string, position, character):
    return string[:position] + character + string[position+1:]

if __name__ == '__main__':
    s = input()
    i, c = input().split()
    s_new = mutate_string(s, int(i), c)
    print(s_new)


#18. Find a string
#🔗 https://www.hackerrank.com/challenges/find-a-string
#🧠 Solution:
def count_substring(string, sub_string):
    count = 0
    for i in range(len(string) - len(sub_string) + 1):
        if string[i:i+len(sub_string)] == sub_string:
            count += 1
    return count


#19. String Validators
#🔗 https://www.hackerrank.com/challenges/string-validators
#🧠 Solution:
if __name__ == '__main__':
    s = input()
    print(any(c.isalnum() for c in s))
    print(any(c.isalpha() for c in s))
    print(any(c.isdigit() for c in s))
    print(any(c.islower() for c in s))
    print(any(c.isupper() for c in s))


#20. Text Alignment
#🔗 https://www.hackerrank.com/challenges/text-alignment
#🧠 Solution:
thickness = int(input())
c = 'H'

# Top cone
for i in range(thickness):
    print((c*i).rjust(thickness-1)+c+(c*i).ljust(thickness-1))

# Top pillars
for i in range(thickness+1):
    print((c*thickness).center(thickness*2)+(c*thickness).center(thickness*6))

# Middle belt
for i in range((thickness+1)//2):
    print((c*thickness*5).center(thickness*6))

# Bottom pillars
for i in range(thickness+1):
    print((c*thickness).center(thickness*2)+(c*thickness).center(thickness*6))

# Bottom cone
for i in range(thickness):
    print(((c*(thickness-i-1)).rjust(thickness)+c+(c*(thickness-i-1)).ljust(thickness)).rjust(thickness*6))


#21. Text Wrap
#🔗 https://www.hackerrank.com/challenges/text-wrap
#🧠 Solution:
import textwrap

def wrap(string, max_width):
    return textwrap.fill(string, max_width)


#22. Designer Door Mat
#🔗 https://www.hackerrank.com/challenges/designer-door-mat
#🧠 Solution:
n, m = map(int, input().split())
for i in range(1, n, 2):
    print(('.|.' * i).center(m, '-'))
print('WELCOME'.center(m, '-'))
for i in range(n-2, -1, -2):
    print(('.|.' * i).center(m, '-'))


#23. String Formatting
#🔗 https://www.hackerrank.com/challenges/python-string-formatting
#🧠 Solution:
def print_formatted(number):
    width = len(bin(number)) - 2
    for i in range(1, number+1):
        print(str(i).rjust(width), oct(i)[2:].rjust(width), hex(i)[2:].upper().rjust(width), bin(i)[2:].rjust(width))


#24. Alphabet Rangoli
#🔗 https://www.hackerrank.com/challenges/alphabet-rangoli
#🧠 Solution:
def print_rangoli(size):
    import string
    alpha = string.ascii_lowercase
    lines = []
    for i in range(size):
        s = "-".join(alpha[size-1:i:-1] + alpha[i:size])
        lines.append(s.center(4*size-3, "-"))
    print('\n'.join(lines[::-1] + lines[1:]))


#25. Capitalize!
#🔗 https://www.hackerrank.com/challenges/capitalize
#🧠 Solution:
def solve(s):
    return ' '.join(word.capitalize() for word in s.split(' '))


#26. The Minion Game
#🔗 https://www.hackerrank.com/challenges/the-minion-game
#🧠 Solution:
def minion_game(string):
    vowels = "AEIOU"
    kevin = sum(len(string) - i for i in range(len(string)) if string[i] in vowels)
    stuart = sum(len(string) - i for i in range(len(string)) if string[i] not in vowels)
    if kevin > stuart:
        print("Kevin", kevin)
    elif kevin < stuart:
        print("Stuart", stuart)
    else:
        print("Draw")


#27. Merge the Tools!
#🔗 https://www.hackerrank.com/challenges/merge-the-tools
#🧠 Solution:
def merge_the_tools(string, k):
    for i in range(0, len(string), k):
        seen = ""
        for c in string[i:i+k]:
            if c not in seen:
                seen += c
        print(seen)


#28. Introduction to Sets
#🔗 https://www.hackerrank.com/challenges/py-introduction-to-sets
#🧠 Solution:
def average(array):
    return sum(set(array)) / len(set(array))


#29. No Idea!
#🔗 https://www.hackerrank.com/challenges/no-idea
#🧠 Solution:
n, m = map(int, input().split())
arr = list(map(int, input().split()))
A = set(map(int, input().split()))
B = set(map(int, input().split()))
print(sum((i in A) - (i in B) for i in arr))


#30. Symmetric Difference
#🔗 https://www.hackerrank.com/challenges/symmetric-difference
#🧠 Solution:
m = int(input())
a = set(map(int, input().split()))
n = int(input())
b = set(map(int, input().split()))
result = sorted(a ^ b)
print('\n'.join(map(str, result)))

#31. Set .add()
#🔗 https://www.hackerrank.com/challenges/py-set-add
#🧠 Solution:
n = int(input())
countries = set()
for _ in range(n):
    countries.add(input())
print(len(countries))


#32. Set .discard(), .remove() & .pop()
#🔗 https://www.hackerrank.com/challenges/py-set-discard-remove-pop
#🧠 Solution:
n = int(input())
s = set(map(int, input().split()))
for _ in range(int(input())):
    cmd = input().split()
    if cmd[0] == "pop":
        s.pop()
    elif cmd[0] == "remove":
        s.remove(int(cmd[1]))
    elif cmd[0] == "discard":
        s.discard(int(cmd[1]))
print(sum(s))


#33. Set .union() Operation
#🔗 https://www.hackerrank.com/challenges/py-set-union
#🧠 Solution:
n = int(input())
english = set(input().split())
b = int(input())
french = set(input().split())
print(len(english.union(french)))


#34. Set .intersection() Operation
#🔗 https://www.hackerrank.com/challenges/py-set-intersection-operation
#🧠 Solution:
n = int(input())
english = set(input().split())
b = int(input())
french = set(input().split())
print(len(english & french))


#35. Set .difference() Operation
#🔗 https://www.hackerrank.com/challenges/py-set-difference-operation
#🧠 Solution:
n = int(input())
english = set(input().split())
b = int(input())
french = set(input().split())
print(len(english - french))



#36. Set .symmetric_difference() Operation
#🔗 https://www.hackerrank.com/challenges/py-set-symmetric-difference-operation
#🧠 Solution:
n = int(input())
english = set(input().split())
b = int(input())
french = set(input().split())
print(len(english ^ french))


#37. Set Mutations
#🔗 https://www.hackerrank.com/challenges/py-set-mutations
#🧠 Solution:
n = int(input())
A = set(map(int, input().split()))
for _ in range(int(input())):
    cmd, _ = input().split()
    other = set(map(int, input().split()))
    if cmd == "update":
        A.update(other)
    elif cmd == "intersection_update":
        A.intersection_update(other)
    elif cmd == "difference_update":
        A.difference_update(other)
    elif cmd == "symmetric_difference_update":
        A.symmetric_difference_update(other)
print(sum(A))


#38. The Captain's Room
#🔗 https://www.hackerrank.com/challenges/py-the-captains-room
#🧠 Solution:
k = int(input())
rooms = list(map(int, input().split()))
room_set = set(rooms)
print((sum(room_set) * k - sum(rooms)) // (k - 1))


#39. Check Subset
#🔗 https://www.hackerrank.com/challenges/py-check-subset
#🧠 Solution:
for _ in range(int(input())):
    _, A = input(), set(input().split())
    _, B = input(), set(input().split())
    print(A.issubset(B))


#40. Check Strict Superset
#🔗 https://www.hackerrank.com/challenges/py-check-strict-superset
#🧠 Solution:
A = set(input().split())
print(all(A > set(input().split()) for _ in range(int(input()))))


#41. Collections.Counter()
#🔗 https://www.hackerrank.com/challenges/collections-counter
#🧠 Solution:
from collections import Counter
n = int(input())
sizes = Counter(map(int, input().split()))
total = 0
for _ in range(int(input())):
    size, price = map(int, input().split())
    if sizes[size]:
        total += price
        sizes[size] -= 1
print(total)


#42. DefaultDict Tutorial
#🔗 https://www.hackerrank.com/challenges/defaultdict-tutorial
#🧠 Solution:
from collections import defaultdict
n, m = map(int, input().split())
d = defaultdict(list)
for i in range(1, n + 1):
    d[input()].append(i)
for _ in range(m):
    word = input()
    print(' '.join(map(str, d[word])) or '-1')


#43. Collections.namedtuple()
#🔗 https://www.hackerrank.com/challenges/collections-namedtuple
#🧠 Solution:
from collections import namedtuple
n = int(input())
fields = input().split()
Student = namedtuple('Student', fields)
print("{:.2f}".format(sum(int(Student(*input().split()).MARKS) for _ in range(n)) / n))


#44. Collections.OrderedDict()
#🔗 https://www.hackerrank.com/challenges/py-collections-ordereddict
#🧠 Solution:
from collections import OrderedDict
d = OrderedDict()
for _ in range(int(input())):
    *item, price = input().split()
    name = " ".join(item)
    d[name] = d.get(name, 0) + int(price)
for k, v in d.items():
    print(k, v)


#45. Word Order
#🔗 https://www.hackerrank.com/challenges/word-order
#🧠 Solution:
from collections import OrderedDict
d = OrderedDict()
for _ in range(int(input())):
    word = input()
    d[word] = d.get(word, 0) + 1
print(len(d))
print(*d.values())


#46. Collections.deque()
#🔗 https://www.hackerrank.com/challenges/py-collections-deque
#🧠 Solution:
from collections import deque
d = deque()
for _ in range(int(input())):
    cmd = input().split()
    if cmd[0] == 'append':
        d.append(cmd[1])
    elif cmd[0] == 'appendleft':
        d.appendleft(cmd[1])
    elif cmd[0] == 'pop':
        d.pop()
    elif cmd[0] == 'popleft':
        d.popleft()
print(*d)


#47. Company Logo
#🔗 https://www.hackerrank.com/challenges/most-commons
#🧠 Solution:
from collections import Counter
s = input()
for char, freq in sorted(Counter(sorted(s)).items(), key=lambda x: (-x[1], x[0]))[:3]:
    print(char, freq)


#48. Piling Up!
#🔗 https://www.hackerrank.com/challenges/piling-up
#🧠 Solution:
from collections import deque
for _ in range(int(input())):
    input()
    d = deque(map(int, input().split()))
    last = float('inf')
    while d:
        if d[0] >= d[-1] and d[0] <= last:
            last = d.popleft()
        elif d[-1] >= d[0] and d[-1] <= last:
            last = d.pop()
        else:
            break
    print("Yes" if not d else "No")


#49. Calendar Module
#🔗 https://www.hackerrank.com/challenges/calendar-module
#🧠 Solution:
import calendar
month, day, year = map(int, input().split())
print(calendar.day_name[calendar.weekday(year, month, day)].upper())


#50. Time Delta
#🔗 https://www.hackerrank.com/challenges/python-time-delta
#🧠 Solution:
from datetime import datetime as dt
def time_delta(t1, t2):
    fmt = "%a %d %b %Y %H:%M:%S %z"
    delta = abs(dt.strptime(t1, fmt) - dt.strptime(t2, fmt))
    return str(int(delta.total_seconds()))


#51. Exceptions
#🔗 https://www.hackerrank.com/challenges/exceptions
#🧠 Solution:
for _ in range(int(input())):
    try:
        a, b = map(int, input().split())
        print(a // b)
    except Exception as e:
        print("Error Code:", e)


#52. Zipped!
#🔗 https://www.hackerrank.com/challenges/zipped
#🧠 Solution:
n, x = map(int, input().split())
scores = [list(map(float, input().split())) for _ in range(x)]
for student in zip(*scores):
    print(sum(student) / x)


#53. Athlete Sort
#🔗 https://www.hackerrank.com/challenges/sort-by-second-element
#🧠 Solution:
n, m = map(int, input().split())
arr = [list(map(int, input().split())) for _ in range(n)]
k = int(input())
arr.sort(key=lambda x: x[k])
for row in arr:
    print(*row)


#54. ginortS
#🔗 https://www.hackerrank.com/challenges/ginorts
#🧠 Solution:
s = input()
print(''.join(sorted(s, key=lambda c: (c.isdigit() - c.islower(), c.isdigit() and int(c) % 2 == 0, c))))


#55. Map and Lambda Function
#🔗 https://www.hackerrank.com/challenges/map-and-lambda-expression
#🧠 Solution:
cube = lambda x: x ** 3
def fibonacci(n):
    a, b = 0, 1
    res = []
    for _ in range(n):
        res.append(a)
        a, b = b, a + b
    return res
print(list(map(cube, fibonacci(int(input())))))


#56. Validating Email Addresses With a Filter
#🔗 https://www.hackerrank.com/challenges/validate-list-of-email-address-with-filter
#🧠 Solution:
import re
def fun(s):
    return re.match(r'^[\w-]+@[A-Za-z0-9]+\.[a-zA-Z]{1,3}$', s)

def filter_mail(emails):
    return list(filter(fun, emails))


#57. Reduce Function
#🔗 https://www.hackerrank.com/challenges/reduce-function
#🧠 Solution:
from functools import reduce
def product(fracs):
    t = reduce(lambda x, y: x * y, fracs)
    return t.numerator, t.denominator

from fractions import Fraction
fracs = [Fraction(*map(int, input().split())) for _ in range(int(input()))]
result = product(fracs)
print(*result)


#58. Validating Roman Numerals
#🔗 https://www.hackerrank.com/challenges/validate-a-roman-number
#🧠 Solution:
import re
print(bool(re.match(r"^M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$", input())))


#59. Validating phone numbers
#🔗 https://www.hackerrank.com/challenges/validating-the-phone-number
#🧠 Solution:
import re
for _ in range(int(input())):
    print("YES" if re.match(r"^[789]\d{9}$", input()) else "NO")


#60. Validating and Parsing Email Addresses
#🔗 https://www.hackerrank.com/challenges/validate-list-of-email-addresses
#🧠 Solution:
import re
import email.utils
for _ in range(int(input())):
    name, addr = email.utils.parseaddr(input())
    if re.match(r'^[a-zA-Z][\w\.-]+@[A-Za-z]+\.[a-zA-Z]{1,3}$', addr):
        print(email.utils.formataddr((name, addr)))

#61. Hex Color Code
#🔗 https://www.hackerrank.com/challenges/hex-color-code
#🧠 Solution:
import re
for _ in range(int(input())):
    line = input()
    matches = re.findall(r'(?<=.)#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})\b', line)
    for match in matches:
        print(f"#{match}")


#62. HTML Parser - Part 1
#🔗 https://www.hackerrank.com/challenges/html-parser-part-1
#🧠 Solution:
from html.parser import HTMLParser

class MyHTMLParser(HTMLParser):
    def handle_starttag(self, tag, attrs):
        print("Start :", tag)
        for attr in attrs:
            print("->", attr[0], ">", attr[1])

    def handle_endtag(self, tag):
        print("End   :", tag)

    def handle_startendtag(self, tag, attrs):
        print("Empty :", tag)
        for attr in attrs:
            print("->", attr[0], ">", attr[1])

parser = MyHTMLParser()
for _ in range(int(input())):
    parser.feed(input())


#63. HTML Parser - Part 2
#🔗 https://www.hackerrank.com/challenges/html-parser-part-2
#🧠 Solution:
from html.parser import HTMLParser

class MyHTMLParser(HTMLParser):
    def handle_comment(self, data):
        print(">>> Multi-line Comment" if "\n" in data else ">>> Single-line Comment")
        print(data)

    def handle_data(self, data):
        if data.strip():
            print(">>> Data")
            print(data)

html = ""
for _ in range(int(input())):
    html += input().rstrip() + '\n'

parser = MyHTMLParser()
parser.feed(html)
parser.close()


#64. Detect HTML Tags, Attributes and Attribute Values
#🔗 https://www.hackerrank.com/challenges/html-attribute-parser
#🧠 Solution:
from html.parser import HTMLParser

class MyHTMLParser(HTMLParser):
    def handle_starttag(self, tag, attrs):
        print(tag)
        for attr in attrs:
            print("->", attr[0], ">", attr[1])

parser = MyHTMLParser()
for _ in range(int(input())):
    parser.feed(input())


#65. Validating UID
#🔗 https://www.hackerrank.com/challenges/validating-uid
#🧠 Solution:
import re
for _ in range(int(input())):
    uid = input()
    print("Valid" if (re.match(r'^(?=(?:.*[A-Z]){2,})(?=(?:.*\d){3,})(?!.*(.).*\1)[A-Za-z\d]{10}$', uid)) else "Invalid")


#66. Validating Credit Card Numbers
#🔗 https://www.hackerrank.com/challenges/validating-credit-card-number
#🧠 Solution:
import re
for _ in range(int(input())):
    s = input()
    print("Valid" if re.match(r'^(?!.*(\d)(-?\1){3})[456]\d{3}(-?\d{4}){3}$', s) else "Invalid")


#67. Validating Postal Codes
#🔗 https://www.hackerrank.com/challenges/validating-postalcode
#🧠 Solution:
import re
regex_integer_in_range = r"^[1-9][0-9]{5}$"
regex_alternating_repetitive_digit_pair = r"(?=(\d)\d\1)"

P = input()
print(bool(re.match(regex_integer_in_range, P)) 
      and len(re.findall(regex_alternating_repetitive_digit_pair, P)) < 2)


#68. Matrix Script
#🔗 https://www.hackerrank.com/challenges/matrix-script
#🧠 Solution:
import re
n, m = map(int, input().split())
matrix = [input() for _ in range(n)]
decoded = ''.join([matrix[i][j] for j in range(m) for i in range(n)])
print(re.sub(r'(?<=\w)([^\w\d]+)(?=\w)', ' ', decoded))


#69. XML 1 - Find the Score
#🔗 https://www.hackerrank.com/challenges/xml-1-find-the-score
#🧠 Solution:
def get_attr_number(node):
    return len(node.attrib) + sum(get_attr_number(child) for child in node)


#70. XML2 - Find the Maximum Depth
#🔗 https://www.hackerrank.com/challenges/xml2-find-the-maximum-depth
#🧠 Solution:
maxdepth = 0
def depth(elem, level):
    global maxdepth
    maxdepth = max(maxdepth, level)
    for child in elem:
        depth(child, level + 1)


#71. Standardize Mobile Number Using Decorators
#🔗 https://www.hackerrank.com/challenges/standardize-mobile-number-using-decorators
#🧠 Solution:
def wrapper(f):
    def fun(l):
        f(["+91 {} {}".format(p[-10:-5], p[-5:]) for p in l])
    return fun

@wrapper
def sort_phone(l):
    print(*sorted(l), sep='\n')


#72. Decorators 2 - Name Directory
#🔗 https://www.hackerrank.com/challenges/decorators-2-name-directory
#🧠 Solution:
def person_lister(f):
    def inner(people):
        return map(f, sorted(people, key=lambda x: int(x[2])))
    return inner

@person_lister
def name_format(person):
    return "Mr. {} {}".format(person[0], person[1]) if person[3] == "M" else "Ms. {} {}".format(person[0], person[1])


#73. Arrays
#🔗 https://www.hackerrank.com/challenges/np-arrays
#🧠 Solution:
import numpy
def arrays(arr):
    return numpy.array(arr[::-1], float)


#74. Shape and Reshape
#🔗 https://www.hackerrank.com/challenges/np-shape-reshape
#🧠 Solution:
import numpy as np
print(np.array(input().split(), int).reshape(3, 3))


#75. Transpose and Flatten
#🔗 https://www.hackerrank.com/challenges/np-transpose-and-flatten
#🧠 Solution:
import numpy as np
n, m = map(int, input().split())
arr = np.array([input().split() for _ in range(n)], int)
print(arr.transpose())
print(arr.flatten())


#76. Concatenate
#🔗 https://www.hackerrank.com/challenges/np-concatenate
#🧠 Solution:
import numpy as np
n, m, p = map(int, input().split())
arr1 = np.array([input().split() for _ in range(n)], int)
arr2 = np.array([input().split() for _ in range(m)], int)
print(np.concatenate((arr1, arr2), axis=0))


#77. Zeros and Ones
#🔗 https://www.hackerrank.com/challenges/np-zeros-and-ones
#🧠 Solution:
import numpy as np
dims = tuple(map(int, input().split()))
print(np.zeros(dims, int))
print(np.ones(dims, int))



#78. Eye and Identity
#🔗 https://www.hackerrank.com/challenges/np-eye-and-identity
#🧠 Solution:
import numpy as np
np.set_printoptions(legacy='1.13')
n, m = map(int, input().split())
print(np.eye(n, m, k=0))



#79. Array Mathematics
#🔗 https://www.hackerrank.com/challenges/np-array-mathematics
#🧠 Solution:
import numpy as np
n, m = map(int, input().split())
a = np.array([input().split() for _ in range(n)], int)
b = np.array([input().split() for _ in range(n)], int)
print(a + b)
print(a - b)
print(a * b)
print(a // b)
print(a % b)
print(a ** b)


#80. Floor, Ceil and Rint
#🔗 https://www.hackerrank.com/challenges/floor-ceil-and-rint
#🧠 Solution:
import numpy as np
np.set_printoptions(sign=' ')
arr = np.array(input().split(), float)
print(np.floor(arr))
print(np.ceil(arr))
print(np.rint(arr))


#81. Sum and Prod
#🔗 https://www.hackerrank.com/challenges/np-sum-and-prod
#🧠 Solution:
import numpy as np
n, m = map(int, input().split())
arr = np.array([input().split() for _ in range(n)], int)
print(np.prod(np.sum(arr, axis=0)))



#82. Min and Max
#🔗 https://www.hackerrank.com/challenges/np-min-and-max
#🧠 Solution:
import numpy as np
n, m = map(int, input().split())
arr = np.array([input().split() for _ in range(n)], int)
print(np.max(np.min(arr, axis=1)))


#83. Mean, Var, and Std
#🔗 https://www.hackerrank.com/challenges/np-mean-var-and-std
#🧠 Solution:
import numpy as np
n, m = map(int, input().split())
arr = np.array([input().split() for _ in range(n)], int)
print(np.mean(arr, axis=1))
print(np.var(arr, axis=0))
print(round(np.std(arr), 11))


#84. Dot and Cross
#🔗 https://www.hackerrank.com/challenges/np-dot-and-cross
#🧠 Solution:
import numpy as np
n = int(input())
a = np.array([input().split() for _ in range(n)], int)
b = np.array([input().split() for _ in range(n)], int)
print(np.dot(a, b))


#85. Inner and Outer
#🔗 https://www.hackerrank.com/challenges/np-inner-and-outer
#🧠 Solution:
import numpy as np
a = np.array(input().split(), int)
b = np.array(input().split(), int)
print(np.inner(a, b))
print(np.outer(a, b))


#86. Polynomials
#🔗 https://www.hackerrank.com/challenges/np-polynomials
#🧠 Solution:
import numpy as np
coeffs = list(map(float, input().split()))
x = float(input())
print(np.polyval(coeffs, x))


#87. Linear Algebra
#🔗 https://www.hackerrank.com/challenges/np-linear-algebra
#🧠 Solution:
import numpy as np
n = int(input())
arr = np.array([input().split() for _ in range(n)], float)
print(round(np.linalg.det(arr), 2))


#88. Birthday Cake Candles
#🔗 https://www.hackerrank.com/challenges/birthday-cake-candles
#🧠 Solution:
def birthdayCakeCandles(candles):
    return candles.count(max(candles))


#89. Number Line Jumps
#🔗 https://www.hackerrank.com/challenges/kangaroo
#🧠 Solution:
def kangaroo(x1, v1, x2, v2):
    return "YES" if v1 != v2 and (x2 - x1) % (v1 - v2) == 0 and (x2 - x1) / (v1 - v2) >= 0 else "NO"


#90. Viral Advertising
#🔗 https://www.hackerrank.com/challenges/strange-advertising
#🧠 Solution:
def viralAdvertising(n):
    shared, liked, total = 5, 0, 0
    for _ in range(n):
        liked = shared // 2
        total += liked
        shared = liked * 3
    return total


#91. Insertion Sort - Part 1
#🔗 https://www.hackerrank.com/challenges/insertionsort1
#🧠 Solution:
def insertionSort1(n, arr):
    val = arr[-1]
    i = n - 2
    while i >= 0 and arr[i] > val:
        arr[i + 1] = arr[i]
        print(*arr)
        i -= 1
    arr[i + 1] = val
    print(*arr)


#92. Insertion Sort - Part 2
#🔗 https://www.hackerrank.com/challenges/insertionsort2
#🧠 Solution:
def insertionSort2(n, arr):
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
        print(*arr)


#93. Correctness and the Loop Invariant
#🔗 https://www.hackerrank.com/challenges/correctness-invariant
#🧠 Solution:
def insertionSort(arr):
    for i in range(1, len(arr)):
        j = i
        while j > 0 and arr[j] < arr[j - 1]:
            arr[j], arr[j - 1] = arr[j - 1], arr[j]
            j -= 1
    print(*arr)


#94. Running Time of Algorithms
#🔗 https://www.hackerrank.com/challenges/runningtime
#🧠 Solution:
def runningTime(arr):
    shifts = 0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i
        while j > 0 and arr[j - 1] > key:
            arr[j] = arr[j - 1]
            j -= 1
            shifts += 1
        arr[j] = key
    return shifts


#95. Quicksort 1 - Partition
#🔗 https://www.hackerrank.com/challenges/quicksort1
#🧠 Solution:
def quickSort(arr):
    pivot = arr[0]
    left = [x for x in arr[1:] if x < pivot]
    equal = [x for x in arr if x == pivot]
    right = [x for x in arr[1:] if x > pivot]
    return left + equal + right


#96. Quicksort 2 - Sorting
#🔗 https://www.hackerrank.com/challenges/quicksort2
#🧠 Solution:
def quickSort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[0]
    left = quickSort([x for x in arr[1:] if x < pivot])
    right = quickSort([x for x in arr[1:] if x >= pivot])
    result = left + [pivot] + right
    print(*result)
    return result


#97. Counting Sort 1
#🔗 https://www.hackerrank.com/challenges/countingsort1
#🧠 Solution:
def countingSort(arr):
    count = [0] * 100
    for num in arr:
        count[num] += 1
    return count


#98. Counting Sort 2
#🔗 https://www.hackerrank.com/challenges/countingsort2
#🧠 Solution:
def countingSort(arr):
    count = [0] * 100
    for num in arr:
        count[num] += 1
    result = []
    for i in range(100):
        result.extend([i] * count[i])
    return result


#99. The Full Counting Sort
#🔗 https://www.hackerrank.com/challenges/countingsort4
#🧠 Solution:
def countSort(arr):
    n = len(arr)
    output = [[] for _ in range(100)]
    for i in range(n):
        x, s = int(arr[i][0]), arr[i][1]
        if i < n // 2:
            output[x].append('-')
        else:
            output[x].append(s)
    print(' '.join(sum(output, [])))


#100. Find the Median
#🔗 https://www.hackerrank.com/challenges/find-the-median
#🧠 Solution:
def findMedian(arr):
    arr.sort()
    return arr[len(arr) // 2]


#101. Closest Numbers
#🔗 https://www.hackerrank.com/challenges/closest-numbers
#🧠 Solution:
def closestNumbers(arr):
    arr.sort()
    min_diff = float('inf')
    result = []
    for i in range(len(arr) - 1):
        diff = arr[i + 1] - arr[i]
        if diff < min_diff:
            min_diff = diff
            result = [arr[i], arr[i + 1]]
        elif diff == min_diff:
            result += [arr[i], arr[i + 1]]
    return result


#102. Merge the Tools!
#🔗 https://www.hackerrank.com/challenges/merge-the-tools
#🧠 Solution:
def merge_the_tools(string, k):
    for i in range(0, len(string), k):
        seen = ''
        for c in string[i:i + k]:
            if c not in seen:
                seen += c
        print(seen)


#103. Alphabet Rangoli
#🔗 https://www.hackerrank.com/challenges/alphabet-rangoli
#🧠 Solution:
def print_rangoli(size):
    import string
    alpha = string.ascii_lowercase
    lines = []
    for i in range(size):
        s = '-'.join(alpha[size-1:i:-1] + alpha[i:size])
        lines.append(s.center(4*size-3, '-'))
    print('\n'.join(lines[::-1] + lines[1:]))


#104. Capitalize!
#🔗 https://www.hackerrank.com/challenges/capitalize
#🧠 Solution:
def solve(s):
    return ' '.join(word.capitalize() for word in s.split(' '))


#105. Minion Game
#🔗 https://www.hackerrank.com/challenges/the-minion-game
#🧠 Solution:
def minion_game(string):
    vowels = 'AEIOU'
    kevin = sum(len(string) - i for i in range(len(string)) if string[i] in vowels)
    stuart = sum(len(string) - i for i in range(len(string)) if string[i] not in vowels)
    if kevin > stuart:
        print("Kevin", kevin)
    elif stuart > kevin:
        print("Stuart", stuart)
    else:
        print("Draw")


#106. Merge Sort: Counting Inversions
#🔗 https://www.hackerrank.com/challenges/ctci-merge-sort
#🧠 Solution:
def countInversions(arr):
    def merge_sort(arr):
        if len(arr) <= 1:
            return arr, 0
        mid = len(arr) // 2
        left, inv_left = merge_sort(arr[:mid])
        right, inv_right = merge_sort(arr[mid:])
        merged, inv_split = merge(left, right)
        return merged, inv_left + inv_right + inv_split

    def merge(left, right):
        result = []
        i = j = inv = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                inv += len(left) - i
                j += 1
        result += left[i:]
        result += right[j:]
        return result, inv

    _, count = merge_sort(arr)
    return count


#107. Grid Challenge
#🔗 https://www.hackerrank.com/challenges/grid-challenge
#🧠 Solution:
def gridChallenge(grid):
    grid = [sorted(row) for row in grid]
    for col in range(len(grid[0])):
        for row in range(len(grid) - 1):
            if grid[row][col] > grid[row+1][col]:
                return 'NO'
    return 'YES'


#108. Caesar Cipher
#🔗 https://www.hackerrank.com/challenges/caesar-cipher-1
#🧠 Solution:
def caesarCipher(s, k):
    result = ''
    k %= 26
    for c in s:
        if c.islower():
            result += chr((ord(c) - ord('a') + k) % 26 + ord('a'))
        elif c.isupper():
            result += chr((ord(c) - ord('A') + k) % 26 + ord('A'))
        else:
            result += c
    return result


#109. Strong Password
#🔗 https://www.hackerrank.com/challenges/strong-password
#🧠 Solution:
def minimumNumber(n, password):
    count = 0
    if not any(c.isdigit() for c in password):
        count += 1
    if not any(c.islower() for c in password):
        count += 1
    if not any(c.isupper() for c in password):
        count += 1
    if not any(c in '!@#$%^&*()-+' for c in password):
        count += 1
    return max(count, 6 - n)


#110. Mars Exploration
#🔗 https://www.hackerrank.com/challenges/mars-exploration
#🧠 Solution:
def marsExploration(s):
    return sum(1 for i, c in enumerate(s) if c != "SOS"[i % 3])


#111. HackerRank in a String!
#🔗 https://www.hackerrank.com/challenges/hackerrank-in-a-string
#🧠 Solution:
def hackerrankInString(s):
    target = "hackerrank"
    idx = 0
    for c in s:
        if idx < len(target) and c == target[idx]:
            idx += 1
    return "YES" if idx == len(target) else "NO"


#112. Pangrams
#🔗 https://www.hackerrank.com/challenges/pangrams
#🧠 Solution:
def pangrams(s):
    return 'pangram' if set(s.lower()) >= set('abcdefghijklmnopqrstuvwxyz') else 'not pangram'


#113. Weighted Uniform Strings
#🔗 https://www.hackerrank.com/challenges/weighted-uniform-string
#🧠 Solution:
def weightedUniformStrings(s, queries):
    weights = set()
    prev_char = ''
    curr_weight = 0
    for c in s:
        if c == prev_char:
            curr_weight += ord(c) - ord('a') + 1
        else:
            curr_weight = ord(c) - ord('a') + 1
            prev_char = c
        weights.add(curr_weight)
    return ["Yes" if q in weights else "No" for q in queries]


#114. Funny String
#🔗 https://www.hackerrank.com/challenges/funny-string
#🧠 Solution:
def funnyString(s):
    r = s[::-1]
    return "Funny" if all(abs(ord(s[i]) - ord(s[i-1])) == abs(ord(r[i]) - ord(r[i-1])) for i in range(1, len(s))) else "Not Funny"


#115. Gemstones
#🔗 https://www.hackerrank.com/challenges/gem-stones
#🧠 Solution:
def gemstones(arr):
    sets = [set(s) for s in arr]
    return len(set.intersection(*sets))




