import tkinter as tk
import logging
import json

# 导入tkinter库用于创建图形用户界面
# 导入logging库用于记录程序运行日志
# 导入json库用于处理JSON格式数据


# 日志级别映射字典
# 将字符串形式的日志级别映射到logging模块对应的标准级别常量
logs = {
    "debug": logging.DEBUG,
    "info": logging.INFO,
    "warning": logging.WARNING,
    "error": logging.ERROR,
    "critical": logging.CRITICAL
}


# 读取配置文件并初始化日志系统
try:
    # 打开并加载JSON格式的配置文件
    with open("../config.json", "r", encoding="utf-8") as config:
        config = json.load(config)
        # 从配置中获取日志级别，如果未设置则默认为info级别
        log_level = logs.get(config.get("loggings", {}).get("level", "info"), logging.INFO)
        # 从配置中获取日志文件路径，如果未设置则使用默认路径
        filename = config.get("loggings", {}).get("filename", "../log/log.log")
        # 配置基础日志设置，包括日志级别和输出文件
        logging.basicConfig(level=log_level,
                            filename=filename)
        # 记录初始化日志
        logging.info("Init...")

# 处理配置文件不存在的异常情况
except FileNotFoundError:
    logging.error("No config.json")

# 处理其他可能的异常情况
except Exception as e:
    logging.error(e)


# 读取保存的游戏数据
try:
    # 打开并读取保存的数据文件
    with open("../save/save", "r", encoding="utf-8") as save:
        # 将读取的内容转换为整数并赋值给press_number变量
        press_number = int(save.read())
        # 记录成功加载保存数据的日志
        logging.info(f"Load save: {press_number}")

# 处理保存文件不存在的情况，将press_number初始化为0
except FileNotFoundError:
    press_number = 0
    logging.warning("No save")

# 处理其他可能的异常情况
except Exception as e:
    logging.error(e)



root = tk.Tk()
root.title("按！")
root.geometry("400x400")

title = tk.Label(root, text="按下下面这个按钮！")
number = tk.Label(root, text=f"已按下 {press_number} 次")

# 重新布局界面元素
title.pack_forget()
number.pack_forget()
title.pack(side="top")
number.pack(side="top")


def press():
    """
    处理按钮点击事件，增加点击次数并保存到文件

    参数:
        无

    返回值:
        无
    """
    global press_number, number
    press_number = press_number + 1
    # 将当前点击次数保存到save文件
    with open("../save/save", "w", encoding="utf-8") as save:
        save.write(str(press_number))
    number.config(text=f"已按下 {press_number} 次")
    logging.debug(f"Save: {press_number}")


def clear():
    """
    清零点击次数并保存到文件

    参数:
        无

    返回值:
        无
    """
    global press_number, number
    press_number = 0
    # 将清零后的次数保存到save文件
    with open("../save/save", "w", encoding="utf-8") as save:
        save.write(str(press_number))
    number.config(text=f"已按下 {press_number} 次")
    logging.debug(f"Save: {press_number}")


def backup():
    """
    将当前点击次数备份到backup文件

    参数:
        无

    返回值:
        无
    """
    # 将当前点击次数写入backup文件
    with open("../save/backup", "w", encoding="utf-8") as backup:
        backup.write(str(press_number))
    logging.debug(f"Backup: {press_number}")


def load():
    """
    从backup文件加载点击次数，并同步到save文件

    参数:
        无

    返回值:
        无
    """
    global press_number, number
    # 从backup文件读取点击次数
    with open("../save/backup", "r", encoding="utf-8") as backup:
        press_number = int(backup.read())
    # 同步到save文件
    with open("../save/save", "w", encoding="utf-8") as save:
        save.write(str(press_number))
    number.config(text=f"已按下 {press_number} 次")
    logging.debug(f"Load: {press_number}")


# 创建清空记录按钮并放置在窗口底部
button_clear = tk.Button(root, text="清空记录", command=clear)
button_clear.pack(side="bottom")

# 创建按钮容器框架并放置在窗口底部
button_frame = tk.Frame(root)
button_frame.pack(side="bottom")

# 创建主要操作按钮并放置在窗口中
button_press = tk.Button(root, text="按介个按钮", command=press)
button_press.pack()

# 在按钮框架内创建备份记录按钮并水平排列在左侧
button_backup = tk.Button(button_frame, text="备份记录", command=backup)
button_backup.pack(side="left")

# 在按钮框架内创建加载记录按钮并水平排列在左侧
button_load = tk.Button(button_frame, text="加载记录", command=load)
button_load.pack(side="left")

# 启动GUI事件循环
root.mainloop()
