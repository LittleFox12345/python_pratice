import math
import my_module

# 1.使用math内置模块
num = 16
result = math.sqrt(num)
print(f"Square root of {num} is: {result}")

# 2.使用自定义模块
my_module.greet("Fish")


# 3.使用os内置模块
import os
cwd = os.getcwd()
print(f"Current working directory is: {cwd}")

import random
# 4.使用random内置模块，生成1-100（不包含）的随机数
random_number = random.randint(1, 100)
print(random_number)

from datetime import date
# 5.使用datetime内置模块，获取当前日期
today = date.today()
print("Today's date:", today)

import sys
# 6. import your_module to solve the import error: ModuleNotFoundError: No module named 'your_module'
sys.path.append('/path/to/directory/containing/module')

import pkgutil
# 7. 遍历当前目录下所有模块
# To print a list of installed Python modules, you can use the pkgutil module in Python.
# The walk_packages() method in pkgutil will generate a list of all the modules available in the Python environment.
for module in pkgutil.walk_packages():
    print(module.name)
