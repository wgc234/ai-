from google import genai
import time
from PIL import Image
import pyautogui 
import os
import config 
import tkinter as tk
import threading
import io
from google.genai import types



# 设置环境变量，让 google-generativeai 库自动使用
os.environ['HTTP_PROXY'] = config.HTTP_PROXY
os.environ['HTTPS_PROXY'] = config.HTTPS_PROXY



# 初始化时创建一个空的client，每次请求时更新API密钥
client = None



hotKey=config.HOTKEY

#点击按钮截图
def click_execute():
  root.withdraw()
  time.sleep(0.2)
  screenshot = pyautogui.screenshot()
  screenshot.save("1.png")

  root.deiconify()

def warm_up_api():
    """
    在后台悄悄地进行一次轻量级API调用，以预热网络连接。
    这会"吸收"掉第一次连接的全部耗时。
    """
    global client
    try:
        print("正在预热API连接，首次启动可能需要一些时间...")
        # 获取一个API密钥来预热连接
        warm_up_key = config.get_next_api_key()
        warm_up_client = genai.Client(api_key=warm_up_key)
        warm_up_client.models.generate_content_stream(
            model='gemini-2.5-flash-lite',
            contents=["hello"]
        )
        print("API连接已预热，准备就绪！")
        # 可以在状态栏给用户一个提示
        root.after(0, lambda: status_label.config(text="API已就绪，请截图提问"))
    except Exception as e:
        # 如果预热失败（例如没网络、API Key错），直接报错给用户
        print(f"API预热失败: {e}")

def ai_chat():
    global client
    # 每次请求时获取新的API密钥并更新client
    current_api_key = config.get_next_api_key()
    client = genai.Client(api_key=current_api_key)
    
    response_text.delete(1.0, tk.END)
    print("点击了按钮")
    original_image = Image.open("1.png")

    # --- 图片优化代码开始 ---
    # 1. 计算新的尺寸，保持宽高比
    max_width = 1024
    width_percent = (max_width / float(original_image.size[0]))
    new_height = int((float(original_image.size[1]) * float(width_percent)))
    
    # 2. 缩小图片
    resized_image = original_image.resize((max_width, new_height), Image.Resampling.LANCZOS)

    # 3. 将优化后的图片保存到内存中，而不是硬盘上
    optimized_image_io = io.BytesIO()
    # 保存为JPEG格式，质量设置为85（在质量和大小之间取得良好平衡）
    # 注意：如果原始图片有透明通道(RGBA)，需要先转为RGB
    if resized_image.mode == 'RGBA':
        resized_image = resized_image.convert('RGB')
    resized_image.save(optimized_image_io, format='JPEG', quality=85)
    
    # 将IO流的指针移回开头，以便Pillow可以读取它
    optimized_image_io.seek(0) 
    
    # 使用优化后的图片对象
    image_to_send = Image.open(optimized_image_io) 
    context=prompt_entry.get()
    print(context)
    response = client.models.generate_content_stream(
      model=config.MODEL_NAME,
      contents=[image_to_send,context],
      config=types.GenerateContentConfig(
        system_instruction="你是一个天才，请用人性化的语句回复，纯文本"),

  )

    for chunk in response:
        print(chunk.text)
        response_text.insert(tk.END,chunk.text)
        root.update()
        time.sleep(0.05)
    submit_button.config(state=tk.NORMAL)

def start_chat():
    submit_button.config(state=tk.DISABLED)

    thread=threading.Thread(target=ai_chat,daemon=True)

    thread.start()


#新建一个窗口
root=tk.Tk()
root.title("AI聊天")
root.geometry("600x400")

status_label = tk.Label(root, text="正在初始化AI服务...", fg="orange")
status_label.pack(pady=5)
# ... (其他控件) ...

# 创建并启动预热线程
warm_up_thread = threading.Thread(target=warm_up_api, daemon=True)
warm_up_thread.start()

click_label=tk.Label(root,text="点击按钮截图开始对话")
click_label.pack(pady=10)

click_button=tk.Button(root,text="点击开始截图",command=click_execute)
click_button.pack(pady=10)



#定义一个聊天框输入内容
prompt_label=tk.Label(root,text="请输入内容：")
prompt_label.pack(pady=10)

prompt_entry=tk.Entry(root,width=50)
prompt_entry.pack(pady=10)


submit_button=tk.Button(root,text="提交",command=start_chat)

submit_button.pack(pady=10)


#定义一个聊天框输出内容
response_text=tk.Text(root,height=100,width=50)
response_text.pack(pady=10)

root.mainloop()

print("窗口已关闭")





    




