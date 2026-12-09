import tkinter as tk
import customtkinter as ctk
import random 

marker = 'X' # маркер для 2 игроков
hod_ai = False
    
def confBTNxy(row,col,state,all_button,label_move,board,cnt_hm_win,cnt_ai_win,RL, start_button):
    """Отображение маркера на кнопке"""
    global marker, hod_ai

    if hod_ai == True: # чтоб не перебиватб ход пк
        return
    
    if state["mode"] == 1:

        if board[row][col] != '':
            label_move.configure(text="Клетка занята")
            return #если клетка занята , тр блок хода
        
        if state["mode_now"] != RL:
            if state["mode_now"] == "L":
                 marker = "X"
            elif state["mode_now"] == "R":
                 marker = "O"
            label_move.configure(text=f"Очередь ходить - {marker} - ")
            return
        
        if RL == "L":
            start_button.configure(state='normal',text="Перезапуск")
            board[row][col] = "X"
            all_button[row][col].configure(text="X",command='')
            state["mode_now"] = "R"
            label_move.configure(text=f"1V1")

        elif RL == "R":
             start_button.configure(state='normal',text="Перезапуск")
             board[row][col] = "O"
             all_button[row][col].configure(text="O",command='')
             state["mode_now"] = "L"
             label_move.configure(text=f"1V1")

        win_line =[]
        win_marker = ''
        for i in range(len(board)):

            if board[i][0] == board[i][1] == board[i][2] != "":
                    win_line += [all_button[i][0],all_button[i][1],all_button[i][2]]
                    win_marker = board[i][0]
            elif board[0][i] == board[1][i] == board[2][i] != '':
                    win_line += [all_button[0][i], all_button[1][i], all_button[2][i]]
                    win_marker = board[1][i]

        if board[0][0] == board[1][1] == board[2][2] != '':
            win_line += [all_button[0][0],all_button[1][1],all_button[2][2]]
            win_marker = board[0][0]
        elif board[0][2] == board[1][1] == board[2][0] != '':
            win_line += [all_button[0][2],all_button[1][1],all_button[2][0]]
            win_marker = board[0][2]

        if win_line:
            
            for i in range(len(board)):
                for j in range(len(board[0])):
                    all_button[i][j].configure(command='')
                    if all_button[i][j] not in win_line:
                        all_button[i][j].configure(text_color="#383336",fg_color="#403538",border_color="#AE9199")
                
            win_line[0].configure(text="W")
            win_line[1].configure(text="I")
            win_line[2].configure(text="N")
                    
            label_move.configure(text=f"Победа - {marker} -")



    else: # - -- если у нас не два игрока
        if state['XO'] == "":
            label_move.configure(text="Не выбран маркер")
            return

        if state['XO'] != '':
            all_button[row][col].configure(text=state['XO'],command='')
            board[row][col] = state['XO']

    # - - - - - проверка на победу - - - - -
        win_line =[]
        win_marker = ''
        for i in range(len(board)):

            if board[i][0] == board[i][1] == board[i][2] != "":
                    win_line += [all_button[i][0],all_button[i][1],all_button[i][2]]
                    win_marker = board[i][0]
            elif board[0][i] == board[1][i] == board[2][i] != '':
                    win_line += [all_button[0][i], all_button[1][i], all_button[2][i]]
                    win_marker = board[1][i]
        if board[0][0] == board[1][1] == board[2][2] != '':
            win_line += [all_button[0][0],all_button[1][1],all_button[2][2]]
            win_marker = board[0][0]
        elif board[0][2] == board[1][1] == board[2][0] != '':
            win_line += [all_button[0][2],all_button[1][1],all_button[2][0]]
            win_marker = board[0][2]

        if win_line:
            
            for i in range(len(board)):
                for j in range(len(board[0])):
                    all_button[i][j].configure(command='')
                    if all_button[i][j] not in win_line:
                        all_button[i][j].configure(text_color="#383336",fg_color="#403538",border_color="#AE9199")
                
            win_line[0].configure(text="W")
            win_line[1].configure(text="I")
            win_line[2].configure(text="N")
                    
            if win_marker == state["XO"]:
                label_move.configure(text="Победа ваша")
                state["chw"] += 1
                state["AH_move"] += 1
                cnt_hm_win.configure(text=str(state["chw"]))
                return
                
            if win_marker == state["AI_XO"]:
                label_move.configure(text="Победа компьютера")
                state["caw"] += 1
                state["AH_move"] += 1
                cnt_ai_win.configure(text=str(state["caw"]))
                return
            # - - - - - переполнение - - - - -
            if state["chw"] > 99999 or state["caw"] > 99999:
                            state["chw"] = 0
                            state["caw"] = 0
                            state["AH_move"] = 0
                            cnt_ai_win.configure(text=str(state["caw"]))
                            cnt_hm_win.configure(text=str(state["chw"]))

        n = 0
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == "":
                    n += 1
        if n == 0: 
            label_move.configure(text="Ничья")
            state["AH_move"] += 1
            return
        
        with open("tictactoe_results.txt",'w',encoding='utf-8') as f:
                    f.write(f"AI_WIN-{state['caw']}\n")
                    f.write(f"HM_WIN-{state['chw']}\n")
                    f.write(f"AH_move-{state['AH_move']}\n")

        state["move_now"] += 1
        hod_ai = True
        label_move.configure(text="Ход компьютера")
        label_move.after(650, lambda: ai_move(state, all_button, label_move, board, cnt_hm_win, cnt_ai_win))


def lvl(s,lvlMed,lvlHard,state,start_button,label_move):
    """Выбор сложности"""

    if state["mode"] == 1:
         label_move.configure(text="Выбран режим на двоих")
         return
    
    label_move.configure(text="Ожидание игры")
    state["lvl"] = s
    start_button.configure(state='normal',text="Перезапуск")
    if s == "medium":
        lvlMed.configure(text_color="#F3C1D0")
        lvlHard.configure(text_color="#965D6E")
    if s == "hard":
        lvlHard.configure(text_color="#F3C1D0")
        lvlMed.configure(text_color="#965D6E")


i = False
def plr2(lvlHard,lvlMed,O,X,start_button,state,player2,clear_ttt,choice_XO,all_button,label_move):
     """Режим для двух игроков"""
     global i, marker

     lvlMed.configure(text_color="#965D6E")
     lvlHard.configure(text_color="#965D6E")
     state['lvl'] = ""
    
     label_move.configure(text=f"текущий ход - {marker} -")
     i = not i
     if i:

        lvlHard.grid_remove()
        lvlMed.grid_remove()
        X.configure(text="X - ЛКМ", width=65,command='')
        O.configure(text="O - ПКМ", width=65,command='')
        start_button.configure(state='normal',text="Перезапуск")
        state["mode"] = 1
        player2.configure(text_color="#F3C1D0")

     else:
        player2.configure(text_color="#965D6E")
        X.configure(command=lambda: choice_XO("X"))
        O.configure(command=lambda: choice_XO("O"))
        state["mode"] = 0
        clear_ttt()
        

def grade_board(board,state):
    win = ''

    for i in range(len(board)):
    
        if board[i][0] == board[i][1] == board[i][2] != "":
            win = board[i][0]
        elif board[0][i] == board[1][i] == board[2][i] != '':
            win = board[0][i]

    if board[0][0] == board[1][1] == board[2][2] != '':
        win = board[0][0]

    elif board[0][2] == board[1][1] == board[2][0] != '':
        win = board[0][2]

    if win:    
        if win == state["AI_XO"]:
            return 1
        else:
            return -1
        
    for i in range(len(board)):
        for j in range(len(board[0])):
            if board[i][j] == "":
                return None # продолжение игры
    return 0

def minimax(board,state,VH_max,height):
     grade = grade_board(board,state)
     coord = None
     med_height = 3 # cебя и игрока ( регулирует сложность для медиума - увеличит глубину захода )
     best_coords = []

     if grade is not None:
        if grade == 1:
            return 10 - height   # чем быстрее победа, тем выше оценка
        elif grade == -1:
            return -10 + height  # чем позже проигрыш, тем лучше защита
        return 0

     if state["lvl"]  == 'medium':
        if height >= med_height: # остановка глубины для медиум
            return 0  
        
     if VH_max == 1:
        best = -100 # сохранил бы хоть что-то при плохом исходе (-1 > -2)
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == '':
                    board[i][j] = state["AI_XO"]
                    best_result = minimax(board,state,0,height+1)
                    board[i][j] = ''

                    if best_result > best:
                         best = best_result
                         best_coords = [[i, j]] #перезапишем, чтоб сбросить плохие оценки 
                    elif best_result == best:
                         best_coords.append([i,j])
                         

        if height == 0: 
             return random.choice(best_coords)
                    
        return best
     
     else:  
        best = 100
        for i in range(len(board)):
             for j in range(len(board[0])):
                if board[i][j] == '':
                    board[i][j] = state['XO']
                    best_result = minimax(board,state,1,height + 1)
                    board[i][j] = ""
                    best = min(best_result,best)
        return best



def ai_move(state, all_button, label_move, board, cnt_hm_win, cnt_ai_win):
     global hod_ai
     hod_ai = False
     
     row, col = minimax(board,state,1,0)
     board[row][col] = state["AI_XO"]
     all_button[row][col].configure(text=state["AI_XO"], command='')

     state["move_now"] += 1
     label_move.configure(text="Ваш ход")
     
     # - - - - - проверка на победу - - - - -
     win_line =[]
     win_marker = ''
     for i in range(len(board)):

        if board[i][0] == board[i][1] == board[i][2] != "":
                win_line += [all_button[i][0],all_button[i][1],all_button[i][2]]
                win_marker = board[i][0]
        elif board[0][i] == board[1][i] == board[2][i] != '':
                win_line += [all_button[0][i], all_button[1][i], all_button[2][i]]
                win_marker = board[1][i]
     if board[0][0] == board[1][1] == board[2][2] != '':
        win_line += [all_button[0][0],all_button[1][1],all_button[2][2]]
        win_marker = board[0][0]
     elif board[0][2] == board[1][1] == board[2][0] != '':
        win_line += [all_button[0][2],all_button[1][1],all_button[2][0]]
        win_marker = board[0][2]


     n = 0
     for i in range(len(board)):
         for j in range(len(board[0])):
            if board[i][j] == "":
                n += 1
     if win_line:
        
        for i in range(len(board)):
            for j in range(len(board[0])):
                all_button[i][j].configure(command='')
                if all_button[i][j] not in win_line:
                    all_button[i][j].configure(text_color="#383336",fg_color="#403538",border_color="#AE9199")
            
        win_line[0].configure(text="W")
        win_line[1].configure(text="I")
        win_line[2].configure(text="N")
                
        if win_marker == state["XO"]:
            label_move.configure(text="Победа ваша")
            state["chw"] += 1
            state["AH_move"] += 1
            cnt_hm_win.configure(text=str(state["chw"]))
            
            
        if win_marker == state["AI_XO"]:
            label_move.configure(text="Победа компьютера")
            state["caw"] += 1
            state["AH_move"] += 1
            cnt_ai_win.configure(text=str(state["caw"]))

        # - - - - - переполнение - - - - -
        if state["chw"] > 99999 or state["caw"] > 99999:
                        state["chw"] = 0
                        state["caw"] = 0
                        state["AH_move"] = 0
                        cnt_ai_win.configure(text=str(state["caw"]))
                        cnt_hm_win.configure(text=str(state["chw"]))


     elif n == 0: 
        label_move.configure(text="Ничья")
        state["AH_move"] += 1

     with open("tictactoe_results.txt",'w',encoding='utf-8') as f:
                f.write(f"AI_WIN-{state['caw']}\n")
                f.write(f"HM_WIN-{state['chw']}\n")
                f.write(f"AH_move-{state['AH_move']}\n")
