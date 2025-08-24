import tkinter as tk
import time

def handle_submission():
  user_input=question_entry.get()
  ai_response=f"你刚才输入的是：'{user_input}'.这是ai的模拟回答"

  response_text.delete(1.0,tk.END)

  for char in ai_response:
    response_text.insert(tk.END,char)
    root.update()
    time.sleep(0.05)



root=tk.Tk()
root.title("输出与输入示例")
root.geometry("500x300")

prompt_label=tk.Label(root,text="请输入问题：")
prompt_label.pack(pady=10)

question_entry=tk.Entry(root,width=50)
question_entry.pack(pady=5)

# 提交按钮
submit_button=tk.Button(root,text="提交",command=handle_submission)
submit_button.pack(pady=10)

# 输出文本框（Text）
response_text=tk.Text(root,height=10,width=50)
response_text.pack(pady=10)


root.mainloop()


print("窗口已关闭")
