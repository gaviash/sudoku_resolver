from tkinter import *
from tkinter import ttk

def verif(grille,k,x,y):
    for i in range(0,9):
        if grille[i][x] == k and i != y:
            return False
        
    for i in range(0,9):
        if grille[y][i] == k and i != x:
            return False
    

    for i in range((y//3)*3,(y//3)*3+3):
        for j in range((x//3)*3,(x//3)*3+3): 
            if grille[i][j] == k :
                return False
    return True

def sudoku(grille,x = 0,y = 0):
    if y == 9 :
        return True
    elif x == 9 :
        return sudoku(grille,0,y+1)
    elif grille[y][x] != 0 :
        return sudoku(grille,x+1,y)
    else :
        for i in range(1,10):
            if verif(grille,i,x,y):
                grille[y][x] = i
                if sudoku(grille,x+1,y):
                  return True
            grille[y][x] = 0
        return False


def move_focus(event):
    """Déplacer le focus entre les Entry de la grille."""
    current_row = racine.focus_get().grid_info()["row"]
    current_col = racine.focus_get().grid_info()["column"]

    if event.keysym == "Up":
        new_row = current_row - 1 if current_row > 1 else 9
        new_col = current_col
    elif event.keysym == "Down":
        new_row = current_row + 1 if current_row < 9 else 1
        new_col = current_col
    elif event.keysym == "Left":
        new_row = current_row
        new_col = current_col - 1 if current_col > 1 else 9
    elif event.keysym == "Right":
        new_row = current_row
        new_col = current_col + 1 if current_col < 9 else 1
    else:
        return

    for entry in entries[new_row - 1][new_col - 1:]:
        if entry["state"] != "disabled":
            entry.focus()
            return


def guiresolve():
    grillegui = []
    for table in entries :
        ligne = []
        for entry in table:
            valeur = entry.get()
            if valeur == "":
                ligne.append(0)
            else :
                ligne.append(int(valeur))
        grillegui.append(ligne)
    sudoku(grillegui)
    for i in range(0,9):
        for j in range(0,9):
            entries[i][j].delete(0,END)
            entries[i][j].insert(0," "+str(grillegui[i][j]))


racine = Tk()
racine.title("Sudoku Resolver")
racine.geometry("680x630")
resoudre = Button(racine,text = "Résoudre",fg = "black", command= guiresolve)
resoudre.grid(row=5,column=12)
entry_frame = Frame(racine)
entry_frame.grid(row=3, column=2)
entries = []

for i in range(1,10):
   row_entries = []
   for j in range(1,10):
        px = 1
        py = 1
        if j % 3 == 0:
            px = (1, 9) 
        if i % 3 == 0:
            py = (1, 9)
        entry = ttk.Entry(racine, width=2,font=('Arial',40))
        entry.grid(row=i, column=j, padx=px, pady=py)
        row_entries.append(entry)
   entries.append(row_entries)

racine.bind("<Up>", move_focus)
racine.bind("<Down>", move_focus)
racine.bind("<Left>", move_focus)
racine.bind("<Right>", move_focus)

racine.mainloop()


