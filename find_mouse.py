import pyautogui
import time

time.sleep(5)
mouse_position = pyautogui.position()
print(f"当前鼠标坐标：{mouse_position}")  # 输出格式如 Point(x=123, y=456)