# s1 = 72
# s2 = 85
# r = f'小明的成绩从去年的{s1}分提到了今年的{s2}分'
# print(r, '%.2f' %(s1 / s2))

# L = [
#     ['Apple', 'Google', 'Microsoft'],
#     ['Java', 'Python', 'Ruby', 'PHP'],
#     ['Adam', 'Bart', 'Bob']
# ]

# # 打印Apple:
# print(L[0][0])
# # 打印Python:
# print(L[1][1])
# # 打印Bob:
# print(L[2][2])

# age = int(input("请输入你的年龄"))
# if age > 18:
#     print('adult')
# else:
#     print('child')

# L = ['Bart', 'Lisa', 'Adam']
# for name in L:
#     print(name)
# import math

# def quadratic(a,b,c):
#     x = (-b + math.sqrt(b*b - 4*a*c)) / (2*a)
#     y = (-b - math.sqrt(b*b - 4*a*c)) / (2*a)
#     return x,y

# print('quadratic(2, 3, 1) =', quadratic(2, 3, 1))
# print('quadratic(1, 3, -4) =', quadratic(1, 3, -4))

# if quadratic(2, 3, 1) != (-0.5, -1.0):
#     print('测试失败')
# elif quadratic(1, 3, -4) != (1.0, -4.0):
#     print('测试失败')
# else:
#     print('测试成功')

# def mul(*numbers):
#     if not numbers:
#         raise TypeError('not number')
#     product = 1
#     for num in numbers:
#         product *= num
#     return product

# # 测试
# print('mul(5) =', mul(5))
# print('mul(5, 6) =', mul(5, 6))
# print('mul(5, 6, 7) =', mul(5, 6, 7))
# print('mul(5, 6, 7, 9) =', mul(5, 6, 7, 9))
# if mul(5) != 5:
#     print('mul(5)测试失败!')
# elif mul(5, 6) != 30:
#     print('mul(5, 6)测试失败!')
# elif mul(5, 6, 7) != 210:
#     print('mul(5, 6, 7)测试失败!')
# elif mul(5, 6, 7, 9) != 1890:
#     print('mul(5, 6, 7, 9)测试失败!')
# else:
#     try:
#         mul()
#         print('mul()测试失败!')
#     except TypeError:
#         print('测试成功!')

# def move(n, a, b, c):
#     if n <= 0:
#         return
#     if n == 1:
#         print(a, '-->', c)
#         return

#     move(n - 1, a, c, b)
#     print(a, '-->', c)
#     move(n - 1, b, a, c)

# # 期待输出:
# # A --> C
# # A --> B
# # C --> B
# # A --> C
# # B --> A
# # B --> C
# # A --> C
# move(3, 'A', 'B', 'C')
# def trim(s):
#     if s [1:2] == ' ':
#         s = s[2:]
#     if s [-2:-1] ==' ':
#         s = s[ :-2]   
#     return s

# # 测试:
# if trim('hello  ') != 'hello':
#     print(trim('hello  '))
#     print('测试失败!')
# elif trim('  hello') != 'hello':
#     print(trim('  hello'))
#     print('测试失败!')
# elif trim('  hello  ') != 'hello':
#     print('测试失败!')
# elif trim('  hello  world  ') != 'hello  world':
#     print('测试失败!')
# elif trim('') != '':
#     print('测试失败!')
# elif trim('    ') != '':
#     print('测试失败!')
# else:
#     print('测试成功!')

# def findMinAndMax(L):

#     if L == []:
#         return (None, None)
#     else:
#         min = L[0]
#         max = L[0]
#         for i in L:
#             if min > i:
#                 min = i
#             if max < i:
#                 max = i
#     return(min,max)

    

# # 测试
# if findMinAndMax([]) != (None, None):
#     print('测试失败!')
# elif findMinAndMax([7]) != (7, 7):
#     print(findMinAndMax([7]))
#     print('测试失败!')
# elif findMinAndMax([7, 1]) != (1, 7):
#     print('测试失败!')
# elif findMinAndMax([7, 1, 3, 9, 5]) != (1, 9):
#     print('测试失败!')
# else:
#     print('测试成功!')

# L1 = ['Hello', 'World', 18, 'Apple', None]
# L2 = [s.lower() for s in L1 if isinstance(s,str)]

# # 测试:
# print(L2)
# if L2 == ['hello', 'world', 'apple']:
#     print('测试通过!')
# else:
#     print('测试失败!')
# is_odd = lambda n: n % 2 ==1

# L = list(filter(is_odd, range(1, 20)))

# print(L)

# class Student(object):
#     def __init__(self, name, gender):
#         self.__name = name
#         self.__gender = gender

#     def get_gender(self):
#         return self.__gender
    
#     def set_gender(self, gender):
#         self.__gender = gender

# # 测试:
# bart = Student('Bart', 'male')
# if bart.get_gender() != 'male':
#     print('测试失败!')
# else:
#     bart.set_gender('female')
#     if bart.get_gender() != 'female':
#         print('测试失败!')
#     else:
#         print('测试成功!')

# class Student(object):
#     count = 0

#     def __init__(self, name):
#         self.name = name
#         Student.count +=1

# # 测试:
# if Student.count != 0:
#     print('测试失败!')
# else:
#     bart = Student('Bart')
#     if Student.count != 1:
#         print('测试失败!')
#     else:
#         lisa = Student('Bart')
#         if Student.count != 2:
#             print('测试失败!')
#         else:
#             print('Students:', Student.count)
#             print('测试通过!')
import random

# class BasePage:

#     def __init__(self, driver, url):
#         self.url = url
#         self.driver = driver

#     def open(self):
#         print(f"正在打开浏览器 {self.driver} 访问 {self.url}")
#         num = random.random()
#         if num <0.5:
#             print('打开成功')
#         else:
#             raise ValueError("网络连接超时")


# class LoginPage(BasePage):
#     def __init__(self,driver, url,username,password):
#         super().__init__(driver, url)
#         self.username = username
#         self.password = password

#     def login(self):
#         print(f"用户 {self.username}")

# user1 = LoginPage('edge', 'www.ai.com', 'EE','123')
# t = 1
# try:
#     user1.open()
# except Exception as e:
#     print("捕捉到异常，正在重试...")
#     print(f"异常信息: {e}")
#     t = 0
# if(t ==1):
#     user1.login()
# else:
#     None

class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        self.nums = nums
        self.target = target

        seen = {}
    # enumerate 可以同时拿到下标(i)和数值(num)
        for i, num in enumerate(nums):
        # 计算我们需要寻找的那个数字
            complement = target - num
        
        # 检查账本：那个数字之前出现过吗？
            if complement in seen:
            # 如果出现过，直接返回：[那个数字的下标, 当前下标]
                return [seen[complement], i]
        
        # 如果没找到，就把当前这个数字和下标记录下来，供后面查询
            seen[num] = i
        
        return [] # 如果没找到（根据题目保证有解，这行其实不会执行）


nums = [2, 7, 11, 15]
target = 9

solution = Solution()
print(solution.twoSum(nums, target))