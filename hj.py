import math

jia = ["加", "相加", "+"]
jian = ["减", "相减", "-"]
cheng = ["乘", "相乘", "乘以", "*", "×"]
chu = ["除", "相除", "除以", "/", "÷"]
sin = ["sin", "正弦"]
cos = ["cos", "余弦"]
tan = ["tan", "正切"]
asin = ["asin", "反正弦"]
acos = ["acos", "反余弦"]
atan = ["atan", "反正切"]
sqrt = ["sqrt", "根号"]
log = ["log", "自然对数"]
loglo = ["log10", "loglo", "常用对数"]
exper = ["exp", "指数函数"]
exi = ["退出", "出去", "离开", "让我出去"]

while True:
    try:
        print("计算器，输入“退出”可退出")
        i = input("输入你要做的事：")
        if i in exi:
            print("再见！")
            break
        elif i in jia:
            numl = float(input("输入第一个数："))
            numer = float(input("输入第二个数："))
            print(f"结果：{numl + numer}")
        elif i in jian:
            numl = float(input("输入第一个数："))
            numer = float(input("输入第二个数："))
            print(f"结果：{numl - numer}")
        elif i in cheng:
            numl = float(input("输入第一个数："))
            numer = float(input("输入第二个数："))
            print(f"结果：{numl * numer}")
        elif i in chu:
            numl = float(input("输入第一个数："))
            numer = float(input("输入第二个数："))
            if numer == 0:
                print("绝对不可以除以0！")
            else:
                try:
                    print(f"结果：{numl / numer}")
                except Exception as e:
                    print(f"错误：{e}")
        elif i in sin:
            print("三角函数，对数，根号等只接受一个数！(-w-)")
            cof = input("是否需要弧度制？输入y即可")
            if cof == "要" or cof == "y":
                num = float(input("输入一个数："))
                num = math.radians(num)
                print(f"结果：{math.sin(num)}")
            else:
                num = float(input("输入一个数："))
                print(f"结果：{math.sin(num)}")
        elif i in cos:
            print("三角函数，对数，根号等只接受一个数！(-w-)")
            cof = input("是否需要弧度制？输入y即可")
            if cof == "要" or cof == "y":
                num = float(input("输入一个数："))
                num = math.radians(num)
                print(f"结果：{math.cos(num)}")
            else:
                num = float(input("输入一个数："))
                print(f"结果：{math.cos(num)}")
        elif i in tan:
            print("三角函数，对数，根号等只接受一个数！(-w-)")
            cof = input("是否需要弧度制？输入y即可")
            if cof == "要" or cof == "y":
                num = float(input("输入一个数："))
                num = math.radians(num)
                print(f"结果：{math.tan(num)}")
            else:
                num = float(input("输入一个数："))
                print(f"结果：{math.tan(num)}")
        elif i in sqrt:
            print("三角函数，对数，根号等只接受一个数！(-w-)")
            num = float(input("输入一个数："))
            if num < 0:
                print("根号下不能有负数，我不支持虚数")
            else:
                print(f"结果：{math.sqrt(num)}")
        elif i in asin:
            print("三角函数，对数，根号等只接受一个数！(-w-)")
            num = float(input("输入正弦值："))
            if num < -1 or num > 1:
                print("超出定义域，不予计算(qwq)")
                continue
            else:
                rad = math.asin(num)
                cof = input("输出角度值吗？输入y即可")
                if cof == "y" or cof == "要":
                    deg = math.degrees(rad)
                    print(f"结果：{deg}°")
                else:
                    print(f"结果：{rad}")
        elif i in acos:
            print("三角函数，对数，根号等只接受一个数！(-w-)")
            num = float(input("输入余弦值："))
            if num < -1 or num > 1:
                print("超出定义域，不予计算(qwq)")
                continue
            else:
                rad = math.acos(num)
                cof = input("输出角度值吗？输入y即可")
                if cof == "y" or cof == "要":
                    deg = math.degrees(rad)
                    print(f"结果：{deg}°")
                else:
                    print(f"结果：{rad}")
        elif i in atan:
            print("三角函数，对数，根号等只接受一个数！(-w-)")
            num = float(input("输入正切值："))
            rad = math.atan(num)
            cof = input("输出角度值吗？输入y即可")
            if cof == "y" or cof == "要":
                deg = math.degrees(rad)
                print(f"结果：{deg}°")
            else:
                print(f"结果：{rad}")
        elif i in log:
            print("三角函数，对数，根号等只接受一个数！(-w-)")
            num = float(input("输入一个数:"))
            if num <= 0:
                print("自然对数不能小于或等于0！！！")
            else:
                print(f"结果：{math.log(num)}")
        elif i in loglo:
            print("三角函数，对数，根号等只接受一个数！(-w-)")
            num = float(input("输入一个数:"))
            if num <= 0:
                print("常用对数不能小于或等于0！！！")
            else:
                print(f"结果：{math.log10(num)}")
        elif i in exper:
            print("三角函数，对数，根号等只接受一个数！(-w-)")
            num = float(input("输入一个数:"))
            print(f"结果：{math.exp(num)}")
    except ValueError:
        print("输入正确的数字啊喂！！！")
    except OverflowError:
        print("数值太大了qwq")
    except Exception as ex:
        print(f"错误：{ex}")
