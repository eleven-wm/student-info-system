# 学生信息管理系统 - Python版（修复版）
# 修复记录：
#   BUG-001 学号输入非数字崩溃       -> 新增 input_student_id() 做异常捕获
#   BUG-002 字段含空格导致错位/丢失   -> 存储格式改为 JSON Lines，字段任意字符均可保存
#   BUG-003 专业名前后空格匹配失败   -> 查询时对输入和文件字段统一 strip()
#   BUG-004 文件不存在时写空文件     -> 修改/删除前先判断文件是否存在，不存在直接提示返回
#   BUG-005 统计把损坏行也算入       -> load_students() 跳过无法解析的行，统计基于有效记录数
import os
import json

FILE_NAME = "students.txt"


def input_student_id(prompt: str):
    """安全读取学号：去除首尾空白、非整数/空值时返回 None，避免 int() 崩溃"""
    raw = input(prompt).strip()
    if not raw:
        print("学号不能为空！")
        return None
    try:
        return int(raw)
    except ValueError:
        print("学号必须为整数，请重新输入！")
        return None


def load_students():
    """从文件读取全部学生记录，返回 list[dict]；文件不存在或损坏行自动跳过"""
    if not os.path.exists(FILE_NAME):
        return []
    students = []
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                s = json.loads(line)
                if all(k in s for k in ("no", "name", "specialty", "grade", "address")):
                    students.append(s)
            except json.JSONDecodeError:
                # 损坏行跳过，不影响其他记录
                continue
    return students


def save_students(students):
    """以 JSON Lines 格式写回文件（每行一个 JSON 对象，ensure_ascii=False 保留中文）"""
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        for s in students:
            f.write(json.dumps(s, ensure_ascii=False) + "\n")


def input_student():
    """录入学生信息并保存到文件"""
    no = input_student_id("请输入学号: ")
    if no is None:
        return

    # 检查学号是否已存在
    students = load_students()
    for s in students:
        if s["no"] == no:
            print("该学号已存在，不能重复录入！")
            return

    name = input("请输入姓名: ").strip()
    specialty = input("请输入专业: ").strip()
    grade = input("请输入年级: ").strip()
    address = input("请输入地址: ")   # 地址允许包含空格，不做 strip

    students.append({
        "no": no,
        "name": name,
        "specialty": specialty,
        "grade": grade,
        "address": address,
    })
    save_students(students)
    print("学生信息录入成功！")


def search_by_no():
    """根据学号查找学生信息"""
    no = input_student_id("请输入要查找的学号: ")
    if no is None:
        return

    if not os.path.exists(FILE_NAME):
        print("无法打开文件！")
        return

    students = load_students()
    found = False
    for s in students:
        if s["no"] == no:
            print(f"学号: {s['no']}")
            print(f"姓名: {s['name']}")
            print(f"专业: {s['specialty']}")
            print(f"年级: {s['grade']}")
            print(f"地址: {s['address']}")
            found = True
            break

    if not found:
        print("未找到该学号的学生信息！")


def search_by_specialty():
    """根据专业查找学生信息（对专业名做 strip，避免前后空格导致匹配失败）"""
    keyword = input("请输入要查找的专业: ").strip()
    if not keyword:
        print("专业名不能为空！")
        return

    if not os.path.exists(FILE_NAME):
        print("无法打开文件！")
        return

    students = load_students()
    found = False
    for s in students:
        if s["specialty"].strip() == keyword:
            print(f"学号: {s['no']}")
            print(f"姓名: {s['name']}")
            print(f"专业: {s['specialty']}")
            print(f"年级: {s['grade']}")
            print(f"地址: {s['address']}")
            print("------------------------")
            found = True

    if not found:
        print("未找到该专业的学生信息！")


def modify_student():
    """根据学号修改学生信息"""
    if not os.path.exists(FILE_NAME):
        print("无法打开文件！")
        return

    no = input_student_id("请输入要修改的学生学号: ")
    if no is None:
        return

    students = load_students()
    found = False
    for s in students:
        if s["no"] == no:
            s["name"] = input("请输入新的姓名: ").strip()
            s["specialty"] = input("请输入新的专业: ").strip()
            s["grade"] = input("请输入新的年级: ").strip()
            s["address"] = input("请输入新的地址: ")
            found = True
            break   # 学号唯一，改完即退出

    if not found:
        print("未找到该学号的学生信息！")
        return

    save_students(students)
    print("学生信息修改成功！")


def delete_student():
    """根据学号删除学生信息"""
    if not os.path.exists(FILE_NAME):
        print("无法打开文件！")
        return

    no = input_student_id("请输入要删除的学生学号: ")
    if no is None:
        return

    students = load_students()
    new_students = [s for s in students if s["no"] != no]

    if len(new_students) == len(students):
        print("未找到该学号的学生信息！")
        return

    save_students(new_students)
    print("学生信息删除成功！")


def statistics():
    """统计学生总数（基于成功解析的有效记录）"""
    if not os.path.exists(FILE_NAME):
        print("无法打开文件！")
        return
    students = load_students()
    print(f"学生总数: {len(students)}")


def main():
    while True:
        print("\n学生信息管理系统")
        print("1. 录入学生信息")
        print("2. 根据学号查找学生信息")
        print("3. 根据专业查找学生信息")
        print("4. 修改学生信息")
        print("5. 删除学生信息")
        print("6. 统计信息")
        print("0. 退出")
        choice = input("请输入你的选择: ").strip()

        if choice == "1":
            input_student()
        elif choice == "2":
            search_by_no()
        elif choice == "3":
            search_by_specialty()
        elif choice == "4":
            modify_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            statistics()
        elif choice == "0":
            print("退出系统！")
            break
        else:
            print("无效的选择，请重新输入！")


if __name__ == "__main__":
    main()
