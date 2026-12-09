import tkinter as tk
import customtkinter as ctk
from logic_game import *

def switch_screen(wiget1,wiget2,root,state,lvlMed,lvlHard):
    """Смена окон"""
    for i in wiget1:
        i.grid_remove()

    for j in wiget2:
        if state["mode"] == 1 and (j == lvlMed or j == lvlHard):
            continue
        j.grid()
    root.update_idletasks()

def clear_main(X,O,label_move,start_button,board,all_button,lvlHard,lvlMed,player2,state):
    """Возварт объектов в стоковое состояние"""

    if state['mode'] == 0:
        X.configure(state="normal",text='X',width=25)
        X.grid()
        O.configure(state="normal",text='O',width=25)
        O.grid()
        lvlHard.configure(state="normal")
        lvlHard.grid()
        lvlMed.configure(state="normal")
        lvlMed.grid()
        player2.configure(state="normal")
        if state["lvl"] == "hard":
            lvlHard.configure(text_color="#F3C1D0")
            lvlMed.configure(text_color="#965D6E")
        elif state["lvl"] == "medium":
            lvlMed.configure(text_color="#F3C1D0")
            lvlHard.configure(text_color="#965D6E")


    label_move.configure(text="Ожидание игры")
    start_button.configure(state="disabled",text="-----")



    