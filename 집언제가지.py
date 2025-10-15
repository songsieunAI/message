import tkinter as tk

def add_text_to_editor():
    """
    "message" 버튼 클릭 시 텍스트 에디터에 "button clicked"를 추가합니다.
    """
    text_editor.insert(tk.END, "button clicked\n")

# 메인 윈도우 생성
window = tk.Tk()
window.title("집 언제 가지?")
window.geometry("300x200")

# 텍스트 에디터 생성
text_editor = tk.Text(window, height=5, width=30)
text_editor.pack(pady=10)

# "message" 버튼 생성
message_button = tk.Button(window, text="message", command=add_text_to_editor, height=2, width=15)

# 버튼을 윈도우에 배치
message_button.pack(pady=5)

# 윈도우 실행
window.mainloop()
