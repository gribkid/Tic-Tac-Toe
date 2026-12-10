import tkinter as tk
from customtkinter import CTkButton, CTkLabel
from buttons_ttt import *
from logic_game import *
from intrsfl import *

init_tttresults_file() 

root = tk.Tk()
root.title("Tic tac toe AI")
root.geometry("400x540")
root.resizable(False,False)
root.configure(bg="#2F2C2C")

# - - - - - - - - - - - - - - - - - - - - - - Main - - - - - - - - - - - - - - - - - - - - - - 

main_frame = tk.Frame(bg="#383336",width=300, height=400,highlightthickness=1,highlightbackground="#59464D",padx=30,pady=40)
root.grid_rowconfigure(1,weight=1)
root.grid_columnconfigure(1, weight=1)
main_frame.grid(row=1,column=1,pady=(0,0))

label_move = tk.Label(text="Ожидание игры",font=("jura",15,"bold"),bg="#2F2C2C",fg="#685359")
label_move.grid(row=0,column=1,pady=(30,0))

# - - - - - - - - - - - - - - Игровые кнопки - - - - - - - - - - - - - -

all_button = []
for row in range(3):
    row_arr = []
    for col in range(3):
        CBTN = CTkButton(main_frame,command=lambda r=row, c=col:confBTNxy(r,c,state,all_button,label_move,board,cnt_hm_win,cnt_ai_win,"L",start_button),text="", width=70, height=80,corner_radius=7,font=("jura",25,"bold"),text_color_disabled="#F3C1D0",fg_color="#685359",hover_color="#965D6E",border_color="#F3C1D0",border_width=1,cursor="cross",text_color="#DCE4EE")
        row_arr.append(CBTN)
        CBTN.grid(row=row, column=col,padx=8,pady=8)
        CBTN.bind("<Button-2>", lambda e, r=row, c=col: confBTNxy(r, c, state, all_button, label_move, board, cnt_hm_win, cnt_ai_win, "R",start_button))
        CBTN.bind("<Button-3>", lambda e, r=row, c=col: confBTNxy(r, c, state, all_button, label_move, board, cnt_hm_win, cnt_ai_win, "R",start_button)) # для винды 
    all_button.append(row_arr)
# - - - - - - - - - - - - - - Ф кнопки - - - - - - - - - - - - - -

start_button = CTkButton(root,state="disabled",command=lambda: clear_ttt(), text="-----", width=120, height=35,corner_radius=4,font=("jura",18,"bold"),text_color="#965D6E",fg_color="#383336",hover_color="#59464D",border_color="#59464D",border_width=1)
stata_button = CTkButton(root,command=lambda: switch_screen(main_wigets,stata_wigets,root,state,lvlMed,lvlHard), text="Стата", width=120, height=35,corner_radius=4,font=("jura",18,"bold"),text_color="#965D6E",fg_color="#383336",hover_color="#59464D",border_color="#59464D",border_width=1)
start_button.grid(row=2,column=1,padx=(10,170),pady=(0,25))
stata_button.grid(row=2,column=1,padx=(170,10),pady=(0,25))

# - - - - - - - - - - - - - - X|O - - - - - - - - - - - - - -

X = CTkButton(root, command=lambda: choice_XO("X"),text="X", width=25, height=25, corner_radius=4, font=("jura", 13, "bold"), text_color="#965D6E", fg_color="#383336", hover_color="#59464D", border_color="#59464D", border_width=1,text_color_disabled="#F3C1D0")
X.grid(row=0, column=1, sticky="ne", padx=(0, 1), pady=(5, 0))

O = CTkButton(root,command=lambda: choice_XO("O"), text="O", width=25, height=25, corner_radius=4, font=("jura", 13, "bold"), text_color="#965D6E", fg_color="#383336", hover_color="#59464D", border_color="#59464D", border_width=1,text_color_disabled="#F3C1D0")
O.grid(row=0, column=1, sticky="ne", padx=(0, 1), pady=(33, 0))

# - - - - - - - - - - - - - - LVL - - - - - - - - - - - - - -

lvlMed = CTkButton(root,command=lambda:lvl("medium",lvlMed,lvlHard,state,start_button,label_move),text="M", width=25, height=25, corner_radius=4, font=("jura", 13, "bold"), text_color="#965D6E", fg_color="#383336", hover_color="#59464D", border_color="#59464D", border_width=1,text_color_disabled="#F3C1D0")
lvlMed.grid(row=0, column=1, sticky="nw", padx=(0, 1), pady=(5, 0))

lvlMed.bind("<Enter>", lambda x: lvlMed.configure(text="Medium", width=65))
lvlMed.bind("<Leave>", lambda x: lvlMed.configure(text="M", width=25))

lvlHard = CTkButton(root,command=lambda:lvl("hard",lvlMed,lvlHard,state,start_button,label_move), text="H", width=25, height=25, corner_radius=4, font=("jura", 13, "bold"), text_color="#965D6E", fg_color="#383336", hover_color="#59464D", border_color="#59464D", border_width=1,text_color_disabled="#F3C1D0")
lvlHard.grid(row=0, column=1, sticky="nw", padx=(0, 1), pady=(33, 0))

lvlHard.bind("<Enter>", lambda x: lvlHard.configure(text="Hard", width=65))
lvlHard.bind("<Leave>", lambda x: lvlHard.configure(text="H", width=25))

player2 = CTkButton(root,command=lambda:plr2(lvlHard,lvlMed,O,X,start_button,state,player2,clear_ttt,choice_XO,all_button,label_move), text="2", width=25, height=25, corner_radius=4, font=("jura", 13, "bold"), text_color="#965D6E", fg_color="#383336", hover_color="#59464D", border_color="#59464D", border_width=1,text_color_disabled="#F3C1D0")
player2.grid(row=0, column=1, sticky="nw", padx=(0, 1), pady=(61, 0))

player2.bind("<Enter>", lambda x: player2.configure(text="2 player", width=65))
player2.bind("<Leave>", lambda x: player2.configure(text="2", width=25))

main_wigets = [main_frame,label_move,start_button,stata_button,X,O,lvlMed,lvlHard,player2]

# - - - - - - - - - - - - - - - - - - - - - - Stata - - - - - - - - - - - - - - - - - - - - - -

back_button = CTkButton(root,text="Назад",command=lambda: switch_screen(stata_wigets,main_wigets,root,state,lvlMed,lvlHard), width=120, height=35,corner_radius=4,font=("jura",18,"bold"),text_color="#965D6E",fg_color="#383336",hover_color="#59464D",border_color="#59464D",border_width=1)
back_button.grid(row=2,column=1,padx=0,pady=(0,25))
back_button.grid_remove()

# - - - - - - - - - - - - - - Стат поле - - - - - - - - - - - - - -

stata_frame = tk.Frame(bg="#383336",width=300, height=400,highlightthickness=1,highlightbackground="#59464D",padx=5,pady=20)
stata_frame.grid(row=1,column=1)
stata_frame.columnconfigure(0,weight=1)
stata_frame.grid_propagate(False)
stata_frame.grid_remove()

# - - - - - - - - - - - - - - Cтатистика - - - - - - - - - - - - - -

label_stat = tk.Label(text="Статистика",font=("jura",15,"bold"),bg="#2F2C2C",fg="#685359")
label_stat.grid(row=0,column=1,pady=(30,0))
label_stat.grid_remove()

ai_win = tk.Label(stata_frame,text="Победы компьютера: ",font=("jura",16,"bold"),bg="#2F2C2C",fg="#685359")
ai_win.grid(row=0,column=0,pady=30)

cnt_ai_win = CTkLabel(stata_frame, text='', font=("jura", 35, "bold"), fg_color="#685359", border_color="#F3C1D0",border_width=3,width=180,height=70,corner_radius=6)
cnt_ai_win.grid(row=1,column=0,pady=(0,20))


hm_win = tk.Label(stata_frame,text="Ваши победы: ",font=("jura",16,"bold"),bg="#2F2C2C",fg="#685359")
hm_win.grid(row=2,column=0,pady=(20,30))
cnt_hm_win = CTkLabel(stata_frame, text='', font=("jura", 35, "bold"), fg_color="#685359", border_color="#F3C1D0",border_width=3,width=180,height=70,corner_radius=6)
cnt_hm_win.grid(row=3,column=0,pady=(0,30))

stata_wigets = [back_button,stata_frame,label_stat]



# - - - - - - - - - - - - - - - - - - - - - - Board - - - - - - - - - - - - - - - - - - - - - -

state = {
    "XO": "",
    "AI_XO": "",
    "lvl":"",
    "caw": 0,
    "chw": 0,
    "AH_move": 0, # чья очередь ходить
    "move_now":0,
    "mode":0,
    "mode_now": "L"
}

board = [
    ['', '', ''],
    ['', '', ''],
    ['', '', '']
]


with open("tictactoe_results.txt",'r',encoding="utf-8") as f:
    line = f.readlines()
    state['caw'] = int(line[0].split("-")[1])
    state['chw'] = int(line[1].split("-")[1])
    state['AH_move'] = int(line[2].split("-")[1])

cnt_hm_win.configure(text=str(state['chw']))
cnt_ai_win.configure(text=str(state['caw']))

# - - - - - - - - - - - - - - - - - - - - - - Функции - - - - - - - - - - - - - - - - - - - - - -


def choice_XO(s):
    """Выбор Х или О"""
    if state['lvl'] == '':
        label_move.configure(text="Выберите уровень сложности")
        return
    
    state["XO"] = s
    if state['XO'] != "":
        player2.grid_remove()
        if state['XO'] == "X":
            state['AI_XO'] = "O"
            X.configure(state="disabled")
            O.grid_remove()
        if state['XO'] == "O":
            state['AI_XO'] = "X"
            O.configure(state="disabled")
            X.grid_remove()
        start_button.configure(state='normal',text="Перезапуск")

        if state['AH_move'] % 2 == 0:
            label_move.configure(text="Ваш ход")
        else: 
            label_move.configure(text="Ход компьютера")
            label_move.after(650, lambda: ai_move(state, all_button, label_move, board, cnt_hm_win, cnt_ai_win))
        if state["lvl"] == "hard":
            lvlMed.grid_remove()
        elif state["lvl"] == "medium":
            lvlHard.grid_remove()
    

def clear_ttt():
    """Перезапуск игры"""
    state['XO'] = ""
    state['AI_XO'] = ''
    state['move_now'] = 0
    if state["XO"] == '':
        player2.grid()
    clear_main(X,O,label_move,start_button,board,all_button,lvlHard,lvlMed,player2,state)

    for i in range(len(board)):
            for j in range(len(board[0])):
                board[i][j] = ''
                all_button[i][j].configure(text='',command=lambda r=i, c=j:confBTNxy(r,c,state,all_button,label_move,board,cnt_hm_win,cnt_ai_win,"L", start_button),fg_color="#685359",text_color="#DCE4EE",border_color="#F3C1D0")

root.mainloop()
  
    
