money = 5000000
name = input("请输入您的用户名：")
def query(show_header):
    if show_header:
        print("------------查询余额------------")
    print(f"{name}，您的余额还剩余：{money}")

def saving(money_in):
    global money
    money += money_in
    print("----------------存款----------------")
    print(f"{name}您好，您存款金额为：{money_in}")
    query(False)

def out(money_out):
    global money
    money -= money_out
    print("----------------取款----------------")
    print(f"{name}您好，您取款金额为：{money_out}")
    query(False)
def main():
    print("---------------主菜单---------------")
    print("查询余额\t[输入1]")
    print("存款\t\t[输入2]")
    print("取款\t\t[输入3]")
    print("退出\t\t[输入4]")
    return input("请输入您的选择：")
while True:
    keyboard_input = main()
    if keyboard_input == "1":
        query(False)

        continue
    elif keyboard_input == "2":
        num = int(input("您要存入的金额为："))
        saving(num)
        continue
    elif keyboard_input == "3":
        num = int(input("您要取出的金额为："))
        out(num)
        continue
    elif keyboard_input == "4":
        print("感谢您的使用！")
        break