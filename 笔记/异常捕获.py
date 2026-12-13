"""
异常捕获:try except
捕获所有异常：Exception
捕获特定异常，其他异常正常报错
异常类型速查表
异常名称               触发条件        实例
ZeroDivisionError     除以0         10 / 0
ValueError            类型转换失败   int("abc")
TypeError             类型不匹配     "1" + 1
IndexError            索引越界       [1,2][5]
KeyError              字典键异常     {"a":1}["b"]
FileNotFoundError     文件不存在     open("xxx.txt")
NameError             变量未定义     print(a)(a 没定义)
AttributeError        属性不存在     "abc".length()
else：在程序没有发生异常时运行  finally：不管有没有发生异常，都运行
raise 主动抛出异常
"""


# def div(a,b):
#     if b == 0:
#         raise ZeroDivisionError ('除数输入不能为0')
#     return  a/b
#
# try:
#     print(div(3,0))
# except ZeroDivisionError as e:#这样会显示报错division by zero这里要写前面抛出的异常，也可以写exception捕获所有异常
#     print(e)
# except ZeroDivisionError:#这样会直接打印错误
#     print("除数不能为0")
# else:
#     print("没有发生异常")
# finally:
# #     print('运行结束')
# def lix(x):
#     x = int("abc")
#     return x
# print(x)

# 用户输入两个数字，计算它们的商。如果用户输入非数字或除数为 0，
# 程序不要崩溃，而是提示用户重新输入
# def li(a,b):
# while True:
#     try:
#         a = int(input('请输入被除数:'))
#         b = int(input('请输入除数'))
#         m = a / b
#         print(m)
#     except ZeroDivisionError:
#         print('除数不能为0')
#     except ValueError:
#         print('除数不能为非数字')
#     else:
#         break



# 实现的功能: 搭建框架, 定义功能函数如下:
# 1. 定义: 显示所有学员信息功能的 show_all_students 函数
# 2. 定义: 查询单个学员信息功能的 search_student 函数
# 3. 定义: 修改学员信息功能的 modify_student 函数
# 4. 定义: 删除学员信息功能的 delete_student 函数
# 5. 定义: 添加学员信息功能的 add_student 函数
# 6. 定义：算出学员的平均年龄功能的 average_age 函数
# 7. 定义：按年龄或者学号排序功能的 sort_students 函数
# 8. 定义：按年龄区间筛选学员信息功能的 find_by_age_range 函数
import re
import re
import ast



# 文件路径（根据你的实际情况修改）
FILE_PATH = "../../python/.venv/day05/students_message.txt"

# 辅助函数：读取文件并转换为字典列表
def show_all_students():
    students = []
    try:
        with open(FILE_PATH, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    # 使用 ast.literal_eval 安全地将字符串转换为字典
                    students.append(ast.literal_eval(line))
    except FileNotFoundError:
        print("数据文件不存在，将创建新文件。")
    return students
print(show_all_students())

def search_student(stu_id):
    students = show_all_students()
    for i in students:
        if i['stu_id'] == stu_id:
            print(f"学生的信息是：",i)
            return i
    print(f"未找到该学生信息")
    return None
search_student(stu_id='001')

def modify_student(stu_id,name_new=None,age_new=None):
    students = show_all_students()
    for i in students:
        if i['stu_id'] == stu_id:
            if name_new == None:





# def show_all_students():
#     with open("students_message.txt", "r+", encoding='utf-8') as f:
#         lines = f.readlines()
#         return lines
# lines = show_all_students()
# print(lines)





