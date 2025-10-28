import PySimpleGUI as sg


def modify_string_pysimplegui(string1, string2, code):
    # 定义窗口布局
    layout = [
        [sg.Text("是否通过:")],
        [sg.Input(default_text=string1, key="-INPUT1-", size=(50, 1))],
        [sg.Text("代码:")],
        [sg.Multiline(
            default_text=code,
            size=(60, 10),  # 宽度60字符，高度10行
            expand_x=True,  # 水平自动扩展
            expand_y=True,  # 垂直自动扩展
            autoscroll=True  # 自动滚动到底部
        )],
        [sg.Text("原因:")],
        [sg.Multiline(
            default_text=string2,
            key="-INPUT2-",
            size=(60, 4),  # 宽度60字符，高度10行
            expand_x=True,  # 水平自动扩展
            expand_y=True,  # 垂直自动扩展
            autoscroll=True  # 自动滚动到底部
        )],
        [sg.Button("保存"), sg.Button("取消"), sg.Button("通过")]
    ]

    # 创建窗口，设置大小为 1000x500，并允许调整大小
    window = sg.Window("修改字符串", layout, size=(1500, 800), resizable=True, keep_on_top=True)

    # 读取事件和值
    event, values = window.read()

    # 处理事件
    if event == "保存":
        new_string1 = values["-INPUT1-"]
        new_string2 = values["-INPUT2-"]
        print(f"修改后的字符串 1 (是否通过): {new_string1}")
        print(f"修改后的字符串 2 (原因): {new_string2}")
        window.close()
        return new_string1, new_string2  # 返回修改后的两个字符串
    elif event == "通过":
        new_string1 = "通过"
        new_string2 = values["-INPUT2-"]
        print(f"修改后的字符串 1 (是否通过): {new_string1}")
        print(f"修改后的字符串 2 (原因): {new_string2}")
        window.close()
        return new_string1, new_string2  # 返回修改后的两个字符串
    else:  # 包括 event == "取消" 或 event == sg.WIN_CLOSED
        print("用户取消了输入")
        window.close()
        return None, None  # 返回 None 表示取消


# 示例调用
if __name__ == "__main__":
    initial_string1 = "通过"
    initial_string2 = "符合要求"
    result1, result2 = modify_string_pysimplegui(initial_string1, initial_string2)
    if result1 is not None and result2 is not None:
        print(f"调用者收到：是否通过 = {result1}, 原因 = {result2}")
    else:
        print("调用者收到：用户取消")