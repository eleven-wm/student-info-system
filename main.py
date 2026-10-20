# 学生信息管理系统 - Python版
import os

FILE_NAME = "students.txt"


def input_student():
    """录入学生信息并保存到文件"""
    no = int(input("请输入学号: "))

    # 检查学号是否已存在
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split()
                if len(parts) >= 1 and int(parts[0]) == no:
                    print("该学号已存在，不能重复录入！")
                    return

    name = input("请输入姓名: ")
    specialty = input("请输入专业: ")
    grade = input("请输入年级: ")
    address = input("请输入地址: ")

    with open(FILE_NAME, "a", encoding="utf-8") as f:
        f.write(f"{no} {name} {specialty} {grade} {address}\n")

    print("学生信息录入成功！")


def search_by_no():
    """根据学号查找学生信息"""
    no = int(input("请输入要查找的学号: "))
    found = False

    if not os.path.exists(FILE_NAME):
        print("无法打开文件！")
        return

    with open(FILE_NAME, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) < 5:
                continue
            s_no = int(parts[0])
            name = parts[1]
            specialty = parts[2]
            grade = parts[3]
            address = parts[4]

            if s_no == no:
                print(f"学号: {s_no}")
                print(f"姓名: {name}")
                print(f"专业: {specialty}")
                print(f"年级: {grade}")
                print(f"地址: {address}")
                found = True
                break

    if not found:
        print("未找到该学号的学生信息！")


def search_by_specialty():
    """根据专业查找学生信息"""
    specialty = input("请输入要查找的专业: ")
    found = False

    if not os.path.exists(FILE_NAME):
        print("无法打开文件！")
        return

    with open(FILE_NAME, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) < 5:
                continue
            s_no = int(parts[0])
            name = parts[1]
            s_specialty = parts[2]
            grade = parts[3]
            address = parts[4]

            if s_specialty == specialty:
                print(f"学号: {s_no}")
                print(f"姓名: {name}")
                print(f"专业: {s_specialty}")
                print(f"年级: {grade}")
                print(f"地址: {address}")
                print("------------------------")
                found = True

    if not found:
        print("未找到该专业的学生信息！")


def modify_student():
    """根据学号修改学生信息"""
    no = int(input("请输入要修改的学生学号: "))
    found = False
    students = []

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split()
                if len(parts) < 5:
                    continue
                students.append(parts)

    new_students = []
    for s in students:
        s_no = int(s[0])
        if s_no == no:
            name = input("请输入新的姓名: ")
            specialty = input("请输入新的专业: ")
            grade = input("请输入新的年级: ")
            address = input("请输入新的地址: ")
            new_students.append([str(no), name, specialty, grade, address])
            found = True
        else:
            new_students.append(s)

    with open(FILE_NAME, "w", encoding="utf-8") as f:
        for s in new_students:
            f.write(" ".join(s) + "\n")

    if not found:
        print("未找到该学号的学生信息！")
    else:
        print("学生信息修改成功！")


def delete_student():
    """根据学号删除学生信息"""
    no = int(input("请输入要删除的学生学号: "))
    found = False
    students = []

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split()
                if len(parts) < 5:
                    continue
                students.append(parts)

    new_students = []
    for s in students:
        s_no = int(s[0])
        if s_no == no:
            found = True
            continue
        new_students.append(s)

    with open(FILE_NAME, "w", encoding="utf-8") as f:
        for s in new_students:
            f.write(" ".join(s) + "\n")

    if not found:
        print("未找到该学号的学生信息！")
    else:
        print("学生信息删除成功！")


def statistics():
    """统计学生总数"""
    if not os.path.exists(FILE_NAME):
        print("无法打开文件！")
        return

    total = 0
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                total += 1

    print(f"学生总数: {total}")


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
        choice = input("请输入你的选择: ")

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
