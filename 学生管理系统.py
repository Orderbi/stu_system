# 导入二级必考标准库
import random
import time
import turtle

# 全局变量：存储学生信息，格式：[{学号:xxx, 姓名:xxx, 成绩:xxx}, ...]
student_list = []
# 数据文件路径
DATA_FILE = "student_scores.txt"


# 功能1：启动时加载本地数据
def load_data():
    """从本地文件加载学生数据"""
    global student_list
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            student_list = []
            for line in f:
                stu_info = line.strip().split(",")
                if len(stu_info) == 3:
                    stu_id, name, score = stu_info
                    student = {
                        "学号": stu_id,
                        "姓名": name,
                        "成绩": int(score)
                    }
                    student_list.append(student)
        print(f"数据加载成功，共加载{len(student_list)}名学生信息")
    except FileNotFoundError:
        print("数据文件不存在，将创建新文件")
        student_list = []
    except ValueError:
        print("数据文件格式错误，已初始化空数据")
        student_list = []
    except Exception as e:
        print(f"加载数据出错：{e}")
        student_list = []


# 功能2：保存数据到本地文件
def save_data():
    """将学生数据保存到本地文件"""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            for stu in student_list:
                f.write(f"{stu['学号']},{stu['姓名']},{stu['成绩']}\n")
        print("数据保存成功")
    except Exception as e:
        print(f"保存数据出错：{e}")


# 功能3：添加学生信息
def add_student():
    """添加单个学生信息"""
    try:
        stu_id = input("请输入学生学号：").strip()
        # 学号去重校验
        for stu in student_list:
            if stu["学号"] == stu_id:
                print("该学号已存在！")
                return
        name = input("请输入学生姓名：").strip()
        score = int(input("请输入学生成绩（0-100）：").strip())
        if score < 0 or score > 100:
            print("成绩必须在0-100之间！")
            return
        # 添加到列表
        student_list.append({"学号": stu_id, "姓名": name, "成绩": score})
        print("学生信息添加成功")
        save_data()
    except ValueError:
        print("成绩必须是整数！")
    except Exception as e:
        print(f"添加学生出错：{e}")


# 功能4：批量生成测试数据
def generate_test_data():
    """批量生成随机学生测试数据"""
    try:
        count = int(input("请输入要生成的学生数量：").strip())
        if count <= 0:
            print("数量必须大于0！")
            return
        # 可选清空原有数据
        is_clear = input("是否清空原有数据？(y/n)：").strip().lower()
        if is_clear == "y":
            student_list.clear()
        # 生成数据
        for i in range(count):
            stu_id = f"2026{i + 1:03d}"
            name = f"学生{i + 1}"
            score = random.randint(0, 100)
            student_list.append({"学号": stu_id, "姓名": name, "成绩": score})
        print(f"成功生成{count}条测试数据")
        save_data()
    except ValueError:
        print("数量必须是整数！")
    except Exception as e:
        print(f"生成测试数据出错：{e}")


# 功能5：查询学生信息
def query_student():
    """按学号或姓名模糊查询学生信息"""
    keyword = input("请输入要查询的学号或姓名：").strip()
    result = [stu for stu in student_list if keyword in stu["学号"] or keyword in stu["姓名"]]
    if not result:
        print("未找到匹配的学生信息")
        return
    # 格式化输出
    print("=" * 50)
    print(f"学号\t\t姓名\t成绩")
    print("-" * 50)
    for stu in result:
        print(f"{stu['学号']}\t{stu['姓名']}\t{stu['成绩']}")
    print("=" * 50)


# 功能6：修改学生成绩
def modify_score():
    """修改学生成绩"""
    stu_id = input("请输入要修改的学生学号：").strip()
    for stu in student_list:
        if stu["学号"] == stu_id:
            try:
                new_score = int(input("请输入新的成绩（0-100）：").strip())
                if new_score < 0 or new_score > 100:
                    print("成绩必须在0-100之间！")
                    return
                stu["成绩"] = new_score
                print("成绩修改成功")
                save_data()
                return
            except ValueError:
                print("成绩必须是整数！")
                return
    print("未找到该学号的学生")


# 功能7：删除学生信息
def delete_student():
    """删除学生信息"""
    stu_id = input("请输入要删除的学生学号：").strip()
    for i in range(len(student_list)):
        if student_list[i]["学号"] == stu_id:
            del student_list[i]
            print("学生信息删除成功")
            save_data()
            return
    print("未找到该学号的学生")


# 功能8：成绩统计分析
def stat_score():
    """统计班级成绩情况"""
    if not student_list:
        print("暂无学生数据，无法统计")
        return
    # 提取成绩列表
    scores = [stu["成绩"] for stu in student_list]
    # 核心统计指标
    avg_score = sum(scores) / len(scores)
    max_score = max(scores)
    min_score = min(scores)
    # 分数段统计
    level_90 = len([s for s in scores if s >= 90])
    level_80 = len([s for s in scores if 80 <= s < 90])
    level_70 = len([s for s in scores if 70 <= s < 80])
    level_60 = len([s for s in scores if 60 <= s < 70])
    level_fail = len([s for s in scores if s < 60])
    # 输出结果
    print("=" * 50)
    print(f"班级总人数：{len(student_list)}")
    print(f"平均分：{avg_score:.2f}")
    print(f"最高分：{max_score}")
    print(f"最低分：{min_score}")
    print("-" * 50)
    print(f"90分及以上：{level_90}人")
    print(f"80-89分：{level_80}人")
    print(f"70-79分：{level_70}人")
    print(f"60-69分：{level_60}人")
    print(f"不及格：{level_fail}人")
    print("=" * 50)
    print(f"统计时间：{time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())}")


# 功能9：turtle绘制成绩分布柱状图（二级必考）
def draw_score_chart():
    """使用turtle绘制成绩分布柱状图"""
    if not student_list:
        print("暂无学生数据，无法绘制图表")
        return
    # 统计分数段
    scores = [stu["成绩"] for stu in student_list]
    level_data = [
        ("90+", len([s for s in scores if s >= 90])),
        ("80-89", len([s for s in scores if 80 <= s < 90])),
        ("70-79", len([s for s in scores if 70 <= s < 80])),
        ("60-69", len([s for s in scores if 60 <= s < 70])),
        ("<60", len([s for s in scores if s < 60]))
    ]
    max_count = max([item[1] for item in level_data])
    if max_count == 0:
        print("无有效数据")
        return

    # 初始化turtle
    turtle.title("成绩分布柱状图")
    turtle.setup(width=800, height=600)
    turtle.pensize(2)
    turtle.speed(5)
    # 柱状图参数
    bar_width = 80
    bar_space = 40
    start_x = -300
    start_y = -200
    # 绘制坐标轴
    turtle.penup()
    turtle.goto(start_x - 20, start_y)
    turtle.pendown()
    turtle.goto(start_x + 5 * (bar_width + bar_space), start_y)
    turtle.write("分数段", font=("宋体", 12))
    turtle.penup()
    turtle.goto(start_x - 20, start_y)
    turtle.pendown()
    turtle.goto(start_x - 20, start_y + max_count * 30 + 20)
    turtle.write("人数", font=("宋体", 12))

    # 绘制柱状图
    color_list = ["#FF6B6B", "#4ECDC4", "#45B7D1", "#96CEB4", "#FFEAA7"]
    for i, (level, count) in enumerate(level_data):
        x = start_x + i * (bar_width + bar_space)
        height = count * 30
        # 绘制柱子
        turtle.penup()
        turtle.goto(x, start_y)
        turtle.pendown()
        turtle.fillcolor(color_list[i])
        turtle.begin_fill()
        for _ in range(2):
            turtle.forward(bar_width)
            turtle.left(90)
            turtle.forward(height)
            turtle.left(90)
        turtle.end_fill()
        # 标注分数段
        turtle.penup()
        turtle.goto(x + bar_width / 2, start_y - 20)
        turtle.pendown()
        turtle.write(level, align="center", font=("宋体", 12))
        # 标注人数
        turtle.penup()
        turtle.goto(x + bar_width / 2, start_y + height + 5)
        turtle.pendown()
        turtle.write(str(count), align="center", font=("宋体", 12))

    turtle.hideturtle()
    turtle.done()


# 功能10：显示系统菜单
def show_menu():
    """显示系统功能菜单"""
    print("\n" + "=" * 50)
    print("        学生成绩管理系统 V2.0")
    print("=" * 50)
    print("1. 添加学生信息")
    print("2. 批量生成测试数据")
    print("3. 查询学生信息")
    print("4. 修改学生成绩")
    print("5. 删除学生信息")
    print("6. 成绩统计分析")
    print("7. 绘制成绩分布柱状图")
    print("0. 退出系统")
    print("=" * 50)


# 系统主函数
def main():
    """系统入口"""
    print("欢迎使用学生成绩管理系统，正在加载数据...")
    load_data()
    # 循环显示菜单
    while True:
        show_menu()
        try:
            choice = input("请输入您的功能选择（0-7）：").strip()
            if choice == "0":
                print("感谢使用，系统正在退出...")
                save_data()
                break
            elif choice == "1":
                add_student()
            elif choice == "2":
                generate_test_data()
            elif choice == "3":
                query_student()
            elif choice == "4":
                modify_score()
            elif choice == "5":
                delete_student()
            elif choice == "6":
                stat_score()
            elif choice == "7":
                draw_score_chart()
            else:
                print("输入错误，请输入0-7之间的数字！")
        except Exception as e:
            print(f"系统出错：{e}")
        # 暂停，方便用户查看结果
        input("\n按回车键继续...")


# 程序入口
if __name__ == "__main__":
    main()