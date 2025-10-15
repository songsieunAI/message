import tkinter as tk
from tkinter import messagebox

def show_message():
    """
    "message" 버튼 클릭 시 메시지 박스를 표시합니다.
    """
    messagebox.showinfo("메시지", "오늘 하루도 수고 많으셨습니다! 힘내세요! :)")

# 메인 윈도우 생성
window = tk.Tk()
window.title("집 언제 가지?")
window.geometry("300x150")

# "message" 버튼 생성
message_button = tk.Button(window, text="message", command=show_message, height=2, width=15)

# 버튼을 윈도우에 배치
message_button.pack(pady=40)

# 윈도우 실행
window.mainloop()
