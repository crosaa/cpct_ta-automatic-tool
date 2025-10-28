import os
import main
import requests
import time
import pyautogui
import json
from selenium import webdriver
from dotenv import load_dotenv
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from bs4 import BeautifulSoup
import pyautogui
import pyperclip
from main import *

load_dotenv()
api_key = os.getenv("DASHSCOPE_API_KEY")
base_url = "https://dashscope.aliyuncs.com/compatible-mode/v1"


# Function to call DashScope API
def call_dashscope_api(messages):
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    # Format messages for DashScope API
    payload = {
        "model": "qwen3-max",  # Specify the model, e.g., Qwen-Max
        "messages": [
            {"role": "system", "content": messages[0]["content"]},  # Changed .content to ["content"]
            {"role": "user", "content": messages[1]["content"]}  # Changed .content to ["content"]
        ],
        "max_tokens": 512,
        "temperature": 0,  # Equivalent to do_sample=False
        "top_p": 1,
        "frequency_penalty": 1.03  # Equivalent to repetition_penalty
    }

    try:
        response = requests.post(
            f"{base_url}/chat/completions",
            headers=headers,
            json=payload
        )
        response.raise_for_status()
        result = response.json()
        return result["choices"][0]["message"]["content"]
    except requests.exceptions.RequestException as e:
        print(f"Error calling DashScope API: {e}")
        return None



def check_once():

# Get order and code from main.content_input()
    edge_options = Options()
    # edge_options.add_argument("--headless")  # 无头模式（注释掉以调试）
    # service = Service('path/to/msedgedriver')  # 替换为EdgeDriver路径（如果不在PATH）
    driver = webdriver.Edge(options=edge_options)

    try:
        # 步骤1: 访问登录页面
        login_url = 'http://cpct2025-mirror.uflab.org:19000/login'
        driver.maximize_window()
        driver.get(login_url)
        time.sleep(0.5)  # 等待JS加载

        # 步骤2: 模拟用户输入用户名和密码
        try:
            username_field = driver.find_element(By.NAME, 'Username')
            password_field = driver.find_element(By.NAME, 'Password')
            # 输入用户名并触发input事件
            username_field.send_keys(os.getenv("USER_NAME"))
            driver.execute_script("arguments[0].dispatchEvent(new Event('input', { bubbles: true }))", username_field)
            # 输入密码并触发input事件
            password_field.send_keys(os.getenv("USER_PASSWORD"))
            driver.execute_script("arguments[0].dispatchEvent(new Event('input', { bubbles: true }))", password_field)
            # print("已模拟用户输入用户名和密码")
            pyautogui.click(318, 467)
            # mouse_position = pyautogui.position()
            # print(f"当前鼠标坐标：{mouse_position}")  # 输出格式如 Point(x=123, y=456)

        except Exception as e:
            print(f"找不到用户名或密码输入框: {e}")
            driver.quit()
            exit()

        # 步骤3: 点击“登录”按钮
        try:
            time.sleep(0.5)  # 增加延迟避免多次点击
        except Exception as e:
            print(f"登录按钮点击失败: {e}")
            print("当前页面内容:", driver.page_source[:500])
            driver.quit()
            exit()

        # 步骤5: 访问/mark页面并打印完整内容
        mark_url = 'http://cpct2025-mirror.uflab.org:19000/mark'
        driver.get(mark_url)
        time.sleep(1)  # 等待页面加载
            # print("\n=== /mark 页面完整内容 ===")
            # if 'An unhandled error has occurred' in driver.page_source:
            #     print("Mark页面报错: An unhandled error has occurred")
            # print("Mark页面内容:\n", driver.page_source)
        pyautogui.click(310, 696)
        pyautogui.hotkey('ctrl', 'a')
        pyautogui.hotkey('ctrl', 'c')
        time.sleep(0.5)
        clipboard_content = pyperclip.paste()
        # print("剪贴板内容：", clipboard_content)

        html_content = driver.page_source  # Replace with your Selenium driver.page_source

        # Parse the HTML content
        soup = BeautifulSoup(html_content, 'html.parser')

        # Debugging: Print the HTML to verify its content
        # print("HTML Content Preview:")
        # print(soup.prettify())  # Print first 1000 characters for inspection

        # Find the <p> tag containing "批次"
        batch_paragraph = None
        for p in soup.find_all('p'):
            if '批次' in p.get_text():
                batch_paragraph = p
                break

        # Check if batch_paragraph was found
        if batch_paragraph:
            # Extract the text within the <b> tag
            bold_tag = batch_paragraph.find('b')
            if bold_tag:
                batch_text = bold_tag.get_text()
                # print("Extracted batch text:", batch_text)
            else:
                batch_text = "error"
                # print("Error: No <b> tag found inside the paragraph with '批次'.")
        else:
            batch_text = "error"
            # print("Error: No paragraph containing '批次' was found in the HTML.")

        # Assign to variable
        batch_text_variable = batch_text if 'batch_text' in locals() else "Not found"
    finally:
        # driver.quit()  # 关闭浏览器
        pass
    print(clipboard_content)
    #----------------------------------------------------------------------------------------------------
    order = batch_text
    code = clipboard_content

    # Create the order message
    order_message = "这是题目的要求，判断宽松一些，忽略逻辑问题，只看结果，数据范围较小" + order + "下面是代码" + code + "判断代码是否符合要求，只输出两个字通过或者三个字不通过，然后给出原因"

    # Define messages
    messages = [
        {"content": "You're a helpful assistant", "type": "SystemMessage"},
        {"content": order_message, "type": "HumanMessage"}
    ]

    # Call DashScope API
    response = call_dashscope_api(messages)
    time.sleep(0.5)

    # driver.minimize_window()
    string1, string2 = response.split('\n', 1)
    string1, string2 = modify_string_pysimplegui(string1, string2, code)
    # driver.maximize_window()

    time.sleep(0.5)

    if "不通过" in string1:
        pyautogui.click(396, 803)
        pyperclip.copy(string2)
        pyautogui.click(789, 148)
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(0.1)
        pyautogui.hotkey('enter')
    elif "通过" in string1:
        pyautogui.click(315, 804)

    time.sleep(0.5)
    driver.quit()

if __name__ == "__main__":
    check_once()