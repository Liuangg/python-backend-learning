"""
Day 8：模块与包 - 学习案例
==========================================
学习内容：
1. import 语句的各种用法
2. 标准库的使用（datetime, random, os）
3. 自定义模块的导入
"""

print("=" * 60)
print("Day 8：模块与包 - 学习案例")
print("=" * 60)

# ========== 第一部分：import 语句 ==========
print("\n" + "=" * 60)
print("第一部分：import 语句")
print("=" * 60)

print("\n【方式1：导入整个模块】")
print("-" * 60)
print("""
import datetime
import random
import os

# 使用时需要加模块名前缀
now = datetime.datetime.now()
number = random.randint(1, 10)
current_dir = os.getcwd()
""")

# 实际演示
import datetime
import random
import os

now = datetime.datetime.now()
print(f"当前时间：{now}")

number = random.randint(1, 10)
print(f"随机数（1-10）：{number}")

current_dir = os.getcwd()
print(f"当前目录：{current_dir}")

print("\n【方式2：导入模块并起别名】")
print("-" * 60)
print("""
import datetime as dt
import random as rd

# 使用别名
now = dt.datetime.now()
number = rd.randint(1, 10)
""")

# 实际演示
import datetime as dt
import random as rd

now = dt.datetime.now()
print(f"当前时间（使用别名）：{now}")

number = rd.randint(1, 10)
print(f"随机数（使用别名）：{number}")

print("\n【方式3：从模块导入特定函数/类】")
print("-" * 60)
print("""
from datetime import datetime, timedelta
from random import randint, choice
from os import getcwd, listdir

# 直接使用，不需要模块名前缀
now = datetime.now()
number = randint(1, 10)
current_dir = getcwd()
""")

# 实际演示
from datetime import datetime, timedelta
from random import randint, choice
from os import getcwd, listdir

now = datetime.now()
print(f"当前时间（直接导入）：{now}")

number = randint(1, 10)
print(f"随机数（直接导入）：{number}")

current_dir = getcwd()
print(f"当前目录（直接导入）：{current_dir}")

print("\n【方式4：从模块导入所有内容（不推荐）】")
print("-" * 60)
print("""
from datetime import *
from random import *

# 可以直接使用，但容易造成命名冲突
now = datetime.now()
number = randint(1, 10)
""")

print("⚠️ 注意：不推荐使用 from ... import *，因为：")
print("1. 容易造成命名冲突")
print("2. 不清楚函数来自哪个模块")
print("3. 代码可读性差")

# ========== 第二部分：datetime 标准库 ==========
print("\n" + "=" * 60)
print("第二部分：datetime 标准库")
print("=" * 60)

print("\n【1. 获取当前时间】")
print("-" * 60)

from datetime import datetime, date, time, timedelta

# 获取当前日期时间
now = datetime.now()
print(f"当前日期时间：{now}")

# 获取当前日期
today = date.today()
print(f"当前日期：{today}")

# 格式化日期时间
formatted = now.strftime("%Y-%m-%d %H:%M:%S")
print(f"格式化后：{formatted}")

print("\n【2. 创建指定日期时间】")
print("-" * 60)

# 创建指定日期
birthday = date(2000, 1, 1)
print(f"生日：{birthday}")

# 创建指定日期时间
event_time = datetime(2024, 1, 20, 14, 30, 0)
print(f"事件时间：{event_time}")

print("\n【3. 日期时间计算】")
print("-" * 60)

# 计算时间差
delta = timedelta(days=7, hours=3, minutes=30)
future_time = now + delta
print(f"7天3小时30分钟后：{future_time}")

# 计算两个日期的差值
date1 = date(2024, 1, 1)
date2 = date(2024, 1, 20)
diff = date2 - date1
print(f"日期差：{diff.days} 天")

print("\n【4. 解析字符串为日期时间】")
print("-" * 60)

# 从字符串解析日期时间
date_str = "2024-01-20 14:30:00"
parsed_date = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
print(f"解析后的日期：{parsed_date}")

# ========== 第三部分：random 标准库 ==========
print("\n" + "=" * 60)
print("第三部分：random 标准库")
print("=" * 60)

print("\n【1. 生成随机整数】")
print("-" * 60)

from random import randint, randrange

# 生成指定范围内的随机整数（包含两端）
number1 = randint(1, 10)
print(f"随机整数（1-10，包含两端）：{number1}")

# 生成指定范围内的随机整数（不包含右端）
number2 = randrange(1, 10)
print(f"随机整数（1-10，不包含10）：{number2}")

print("\n【2. 生成随机浮点数】")
print("-" * 60)

from random import random, uniform

# 生成 0.0 到 1.0 之间的随机浮点数
float1 = random()
print(f"随机浮点数（0.0-1.0）：{float1}")

# 生成指定范围内的随机浮点数
float2 = uniform(1.5, 5.5)
print(f"随机浮点数（1.5-5.5）：{float2}")

print("\n【3. 从序列中随机选择】")
print("-" * 60)

from random import choice, choices, sample

# 从列表中随机选择一个元素
fruits = ["苹果", "香蕉", "橙子", "葡萄"]
fruit = choice(fruits)
print(f"随机选择的水果：{fruit}")

# 从列表中随机选择多个元素（可重复）
selected = choices(fruits, k=3)
print(f"随机选择3个（可重复）：{selected}")

# 从列表中随机选择多个元素（不重复）
selected_unique = sample(fruits, k=2)
print(f"随机选择2个（不重复）：{selected_unique}")

print("\n【4. 打乱列表顺序】")
print("-" * 60)

from random import shuffle

numbers = [1, 2, 3, 4, 5]
print(f"原始列表：{numbers}")

shuffle(numbers)  # 直接修改原列表
print(f"打乱后：{numbers}")

# ========== 第四部分：os 标准库 ==========
print("\n" + "=" * 60)
print("第四部分：os 标准库")
print("=" * 60)

print("\n【1. 获取当前工作目录】")
print("-" * 60)

import os

current_dir = os.getcwd()
print(f"当前工作目录：{current_dir}")

print("\n【2. 列出目录内容】")
print("-" * 60)

# 列出当前目录的所有文件和文件夹
items = os.listdir(".")
print(f"当前目录内容：{items[:5]}...")  # 只显示前5个

print("\n【3. 检查路径是否存在】")
print("-" * 60)

# 检查文件或目录是否存在
file_exists = os.path.exists("Day7_文件操作和异常处理_练习.py")
print(f"文件是否存在：{file_exists}")

# 检查是否为文件
is_file = os.path.isfile("Day7_文件操作和异常处理_练习.py")
print(f"是否为文件：{is_file}")

# 检查是否为目录
is_dir = os.path.isdir(".")
print(f"是否为目录：{is_dir}")

print("\n【4. 路径操作】")
print("-" * 60)

import os.path

# 拼接路径
file_path = os.path.join("my_utils", "file_util.py")
print(f"拼接路径：{file_path}")

# 获取文件名
filename = os.path.basename(file_path)
print(f"文件名：{filename}")

# 获取目录名
dirname = os.path.dirname(file_path)
print(f"目录名：{dirname}")

# 分离文件名和扩展名
name, ext = os.path.splitext("test.txt")
print(f"文件名：{name}，扩展名：{ext}")

print("\n【5. 创建和删除目录】")
print("-" * 60)

# 创建目录（如果不存在）
test_dir = "test_dir"
if not os.path.exists(test_dir):
    os.mkdir(test_dir)
    print(f"创建目录：{test_dir}")

# 删除目录（如果存在）
if os.path.exists(test_dir):
    os.rmdir(test_dir)
    print(f"删除目录：{test_dir}")

# ========== 第五部分：自定义模块导入 ==========
print("\n" + "=" * 60)
print("第五部分：自定义模块导入")
print("=" * 60)

print("\n【导入自定义模块】")
print("-" * 60)

# 假设 my_utils 目录下有 file_util.py 和 str_util.py
# 可以这样导入：

print("""
# 方式1：导入整个模块
import my_utils.file_util
result = my_utils.file_util.read_file("test.txt")

# 方式2：从模块导入特定函数
from my_utils.file_util import read_file
result = read_file("test.txt")

# 方式3：导入模块并起别名
import my_utils.file_util as file_util
result = file_util.read_file("test.txt")
""")

# 实际演示（如果文件存在）
try:
    # 尝试导入自定义模块
    from my_utils import file_util
    print("✅ 成功导入 my_utils.file_util 模块")
except ImportError as e:
    print(f"⚠️ 导入失败（这是正常的，因为模块可能不存在）：{e}")

# ========== 第六部分：实际应用案例 ==========
print("\n" + "=" * 60)
print("第六部分：实际应用案例")
print("=" * 60)

print("\n【案例1：生成随机用户ID】")
print("-" * 60)

def generate_user_id():
    """生成随机用户ID"""
    from random import randint
    from datetime import datetime
    
    # 生成时间戳部分
    timestamp = datetime.now().strftime("%Y%m%d")
    
    # 生成随机数部分
    random_part = randint(1000, 9999)
    
    # 组合成用户ID
    user_id = f"USER_{timestamp}_{random_part}"
    return user_id

user_id = generate_user_id()
print(f"生成的用户ID：{user_id}")

print("\n【案例2：检查日志文件是否存在】")
print("-" * 60)

def check_log_file(filename):
    """检查日志文件是否存在，如果不存在则创建"""
    import os
    from datetime import datetime
    
    if os.path.exists(filename):
        print(f"✅ 日志文件 {filename} 已存在")
        # 获取文件大小
        size = os.path.getsize(filename)
        print(f"   文件大小：{size} 字节")
    else:
        print(f"⚠️ 日志文件 {filename} 不存在，将创建")
        # 创建文件并写入初始内容
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"日志文件创建时间：{datetime.now()}\n")

check_log_file("test_app.log")

print("\n【案例3：随机选择幸运用户】")
print("-" * 60)

def select_lucky_users(users, count=3):
    """从用户列表中随机选择幸运用户"""
    from random import sample
    
    if len(users) < count:
        return users
    
    lucky_users = sample(users, count)
    return lucky_users

users = ["张三", "李四", "王五", "赵六", "钱七"]
lucky = select_lucky_users(users, count=2)
print(f"所有用户：{users}")
print(f"幸运用户：{lucky}")

# ========== 总结 ==========
print("\n" + "=" * 60)
print("总结")
print("=" * 60)

print("""
✅ 学习要点：

1. import 语句的四种方式：
   - import 模块名
   - import 模块名 as 别名
   - from 模块名 import 函数/类
   - from 模块名 import *（不推荐）

2. datetime 标准库：
   - 获取当前时间：datetime.now()
   - 格式化时间：strftime()
   - 解析时间：strptime()
   - 时间计算：timedelta

3. random 标准库：
   - 随机整数：randint(), randrange()
   - 随机浮点数：random(), uniform()
   - 随机选择：choice(), choices(), sample()
   - 打乱顺序：shuffle()

4. os 标准库：
   - 目录操作：getcwd(), listdir(), mkdir(), rmdir()
   - 路径操作：path.join(), path.basename(), path.dirname()
   - 文件检查：path.exists(), isfile(), isdir()

5. 自定义模块导入：
   - 导入方式与标准库相同
   - 注意模块路径和 Python 路径
""")

print("\n" + "=" * 60)
