

import tkinter as tk
from tkinter import messagebox

MAX_TASKS = 10                         # 할 일의 최대 개수를 10개로 설정한다.
MAX_LENGTH = 20                        # 할 일의 최대 글자 수를 20자로 설정한다.
tasks = []                             # 할 일 목록을 저장할 리스트를 만든다.
done = []                              # 완료 여부를 저장할 리스트를 만든다.


def clean_text(text):                  # 입력 내용을 정리하는 함수를 만든다.
    return text.strip()                # 입력 내용의 앞뒤 공백을 제거한다.


def add_task():                        # 할 일을 추가하는 함수를 만든다.
    text = clean_text(entry.get())     # 입력창의 내용을 가져와 공백을 정리한다.

    if text == "":                     # 입력 내용이 비어 있는지 확인한다.
        messagebox.showwarning("경고", "할 일을 입력하세요.")  # 입력이 비어 있으면 경고창을 띄운다.
        return                         # 함수를 종료한다.

    if len(text) > MAX_LENGTH:         # 글자 수가 20자를 초과하는지 확인한다.
        messagebox.showinfo("알림", f"할 일은 {MAX_LENGTH}자 이내로 입력하세요.")  # 글자 수 제한 안내창을 띄운다.
        return                         # 함수를 종료한다.

    if len(tasks) >= MAX_TASKS:        # 할 일이 최대 개수에 도달했는지 확인한다.
        messagebox.showinfo("알림", f"할 일은 최대 {MAX_TASKS}개까지 가능합니다.")  # 최대 개수 제한 안내창을 띄운다.
        return                         # 함수를 종료한다.

    if text in tasks:                  # 같은 내용이 이미 있는지 확인한다.
        messagebox.showinfo("알림", "이미 같은 할 일이 있습니다.")  # 중복 입력 안내창을 띄운다.
        return                         # 함수를 종료한다.

    tasks.append(text)                 # 새로운 할 일을 목록에 추가한다.
    done.append(False)                 # 새 할 일을 미완료 상태로 저장한다.
    entry.delete(0, tk.END)            # 입력창의 내용을 지운다.
    refresh_list()                     # 할 일 목록을 새로 업데이트한다.


def toggle_done():                     # 완료 상태를 변경하는 함수를 만든다.
    selected = listbox.curselection()  # 목록에서 선택한 항목을 가져온다.

    if not selected:                   # 항목이 선택되지 않았는지 확인한다.
        messagebox.showwarning("경고", "완료할 항목을 선택하세요.")  # 항목을 선택하라는 경고창을 띄운다.
        return                         # 함수를 종료한다.

    index = selected[0]                # 선택한 항목의 번호를 가져온다.
    done[index] = not done[index]      # 완료와 미완료 상태를 반대로 변경한다.
    refresh_list()                     # 변경된 목록을 업데이트한다.


def delete_task():                     # 할 일을 삭제하는 함수를 만든다.
    selected = listbox.curselection()  # 선택한 항목을 가져온다.

    if not selected:                   # 항목이 선택되지 않았는지 확인한다.
        messagebox.showwarning("경고", "삭제할 항목을 선택하세요.")  # 삭제할 항목을 선택하라는 경고창을 띄운다.
        return                         # 함수를 종료한다.

    index = selected[0]                # 선택한 항목의 번호를 가져온다.
    del tasks[index]                   # 선택한 할 일을 목록에서 삭제한다.
    del done[index]                    # 삭제한 항목의 완료 상태도 삭제한다.
    refresh_list()                     # 목록을 새로 업데이트한다.


def clear_done():                      # 완료된 항목을 모두 삭제하는 함수를 만든다.
    i = len(tasks) - 1                 # 마지막 항목의 번호를 설정한다.
    while i >= 0:                      # 처음까지 거꾸로 반복한다.
        if done[i]:                    # 해당 항목이 완료되었는지 확인한다.
            del tasks[i]               # 완료된 할 일을 삭제한다.
            del done[i]                # 해당 항목의 완료 상태도 삭제한다.
        i -= 1                         # 이전 항목으로 이동한다.
    refresh_list()                     # 목록을 새로 업데이트한다.


def count_done():                      # 완료된 항목 수를 계산하는 함수를 만든다.
    return done.count(True)            # 완료된 항목의 개수를 반환한다.


def count_pending():                   # 미완료 항목 수를 계산하는 함수를 만든다.
    return len(tasks) - count_done()   # 전체 개수에서 완료 개수를 뺀다.


def refresh_list():                    # 목록 화면을 업데이트하는 함수를 만든다.
    listbox.delete(0, tk.END)          # 기존 목록 화면을 모두 지운다.
    done_count = count_done()          # 완료된 항목 수를 계산한다.

    for i, task in enumerate(tasks):   # 모든 할 일을 하나씩 반복한다.
        mark = "[v]" if done[i] else "[ ]"  # 완료 여부에 따라 표시 기호를 정한다.
        listbox.insert(tk.END, f"{mark} {task}")  # 할 일을 목록 화면에 표시한다.

    rate = done_count / len(tasks) * 100 if tasks else 0  # 완료 달성률을 백분율로 계산한다.
    status.config(text=f"전체 {len(tasks)}개 / 완료 {done_count}개 / 미완료 {count_pending()}개 / 달성률 {rate:.0f}%")  # 전체, 완료, 미완료 개수와 달성률을 표시한다.


root = tk.Tk()                         # 프로그램의 기본 창을 만든다.
root.title("할 일 관리 프로그램")      # 프로그램 창의 제목을 설정한다.
root.geometry("380x440")               # 프로그램 창의 크기를 설정한다.


title_label = tk.Label(root, text="할 일 목록", font=("맑은 고딕", 14, "bold"))  # 할 일 목록이라는 제목을 만든다.
title_label.pack(pady=8)               # 제목을 화면에 배치한다.


entry = tk.Entry(root, width=30, font=("맑은 고딕", 11))  # 할 일을 입력하는 입력창을 만든다.
entry.pack(pady=4)                     # 입력창을 화면에 배치한다.
entry.bind("<Return>", lambda event: add_task()) #Enter 키를 누르면 할 일을 추가한다


button_frame = tk.Frame(root)          # 버튼들을 배치할 공간을 만든다.
button_frame.pack(pady=4)              # 버튼 공간을 화면에 배치한다.
tk.Button(button_frame, text="추가", width=8, command=add_task).grid(row=0, column=0, padx=3)  # 할 일 추가 버튼을 만든다.
tk.Button(button_frame, text="완료 표시", width=8, command=toggle_done).grid(row=0, column=1, padx=3)  # 완료 상태 변경 버튼을 만든다.
tk.Button(button_frame, text="삭제", width=8, command=delete_task).grid(row=0, column=2, padx=3)  # 선택한 할 일을 삭제하는 버튼을 만든다.
tk.Button(button_frame, text="완료 항목 지우기", width=18, command=clear_done).grid(row=1, column=0, columnspan=3, pady=4)  # 완료된 항목을 모두 삭제하는 버튼을 만든다.


listbox = tk.Listbox(root, width=40, height=12, font=("맑은 고딕", 11))  # 할 일 목록을 보여주는 화면을 만든다.
listbox.pack(pady=6)                   # 목록 화면을 프로그램 창에 배치한다.


status = tk.Label(root, text="", font=("맑은 고딕", 10))  # 상태 정보를 표시할 문구를 만든다.
status.pack(pady=4)                    # 상태 정보를 화면에 배치한다.


refresh_list()                         # 프로그램 시작 시 목록을 업데이트한다.
root.mainloop()                        # 프로그램 창을 계속 실행한다.
 