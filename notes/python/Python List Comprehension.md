# 📌 2025年12月21日 主题：Python List Comprehension

## 🤔 什么是 List Comprehension？
<details>
<summary>点击展开答案（自己先尝试写出来再点）</summary>

- **定义**：用简洁的表达式创建列表，一行代码完成 `for` + `if` 的组合。
- **语法**：`[expression for item in iterable if condition]`
- **优势**：代码更短、可读性高、执行速度通常比 `for` 循环快。

</details>

## 📝 常见用法示例
```python
# 1️⃣ 把 0-9 的平方放进列表
squares = [x**2 for x in range(10)]

# 2️⃣ 过滤奇数并转成字符串
odd_str = [str(i) for i in range(20) if i % 2 == 1]
```

## 🛠️ 小练习
<details>
<summary>不看答案，手写代码实现下面的任务，然后在 PyCharm 中运行验证。</br>
    1.生成1~100 中所有能被 3 整除且是偶数的数的列表。</br>
    2.把字符串列表 ["a","bb","ccc"] 变成其长度的列表。
</summary>
   
- **练习 1**
    div3_even = [i for i in range(1, 101) if i % 3 == 0 and i % 2 == 0]

- **练习 2**
    words = ["a", "bb", "ccc"]
    lengths = [len(w) for w in words]

</details>

## ✅ 完成情况
- [ ] 纸上写出答案
- [ ] 在 PyCharm 中实现并运行
- [ ] 加入项目 list_comprehension_demo/（下方链接）

## 📂 项目链接
- 项目目录：/Users/xiaoyugan/PycharmProjects/python_practice/list_comprehension_demo/
- 入口文件：[list_comprehension_demo/main.py](../../list_comprehension_demo/main.py)


