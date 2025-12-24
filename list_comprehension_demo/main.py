# 1️⃣ 把 0-9 的平方放进列表
squares = [x**2 for x in range(10)]
print(f"0-9 的平方放进列表的结果为：{squares}")

# 2️⃣ 过滤奇数并转成字符串
odd_str = [str(i) for i in range(20) if i % 2 == 1]
print(f"过滤奇数并转成字符串为：{odd_str}")


# 3️⃣ 生成1~100 中所有能被 3 整除且是偶数的数的列表
div3_even = [i for i in range(1, 101) if i % 3 == 0 and i % 2 == 0]
print(f"生成1~100 中所有能被 3 整除且是偶数的数的列表为：{div3_even}")

# 4️⃣把字符串列表 ["a","bb","ccc"] 变成其长度的列表
str_len = [len(s) for s in ["a", "bb", "ccc"]]
print(f"把字符串列表 ['a','bb','ccc'] 变成其长度的列表为: {str_len}")

# 5️⃣ 把字符串列表 ["a","bb","ccc"] 中长度大于等于2的字符串放进列表
str_len = [s for s in ["a", "bb", "ccc"] if len(s) >= 2]
print(f"把字符串列表 ['a','bb','ccc'] 中长度大于等于2的字符串放进列表: {str_len}")

print("hello, Python!") 
