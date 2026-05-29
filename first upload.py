import tkinter as tk
from tkinter import ttk, messagebox
# DONNÉES
eleves = []
# FONCTIONS
def refresh_table(data=None):
    for row in table.get_children():
        table.delete(row)
    source = data if data is not None else eleves
    for e in source:
        table.insert("", "end", values=e)
def existe(ID):
    for i in range(len(eleves)):
        if eleves[i][0]==ID:
            return True
    return False
def ajouter():
    ID = id_entry.get()
    while not len(ID)<=5 or not ID.isdigit():
        messagebox.showerror("Erreur", "L'ID de l'élève doit être 5 chiffres max")
        return
    while existe(ID):
        messagebox.showerror("Erreur", "ID déjà existant")
        return
    nom = nom_entry.get()
    prenom = prenom_entry.get()
    email = email_entry.get()
    while not '@' in email or not '.com' in email:
        messagebox.showerror("Erreur", "Email invalide")
        return
    tel = tel_entry.get()
    while len(tel)!=8:
        messagebox.showerror("Erreur", "Numéro de téléphone invalide ( 8 chiffres)")
        return
    moyenne = moyenne_entry.get()
    if not ID or not nom or not prenom:
        messagebox.showerror("Erreur", "Champs obligatoires")
        return
    try:
        moyenne = float(moyenne)
    except:
        messagebox.showerror("Erreur", "Moyenne invalide")
        return
    eleves.append([ID, nom, prenom, email, tel, moyenne])
    refresh_table()
    clear_entries()
def clear_entries():
    id_entry.delete(0, tk.END)
    nom_entry.delete(0, tk.END)
    prenom_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    tel_entry.delete(0, tk.END)
    moyenne_entry.delete(0, tk.END)
def supprimer():
    selected = table.selection()
    if not selected:
        return
    values = table.item(selected[0], "values")
    ID = values[0]
    global eleves
    eleves = [e for e in eleves if e[0] != ID]
    refresh_table()
def rechercher():
    key = search_entry.get()
    result = []
    for e in eleves:
        if key.lower() in e[0].lower():
            result.append(e)
    refresh_table(result)
def afficher_admis():
    result = [e for e in eleves if float(e[5]) >= 10]
    refresh_table(result)
def afficher_tous():
    refresh_table()
def modifier():
    selected = table.selection()
    if not selected:
        return
    values = table.item(selected[0], "values")
    ID = values[0]
    for e in eleves:
        if e[0] == ID:
            e[1] = nom_entry.get() or e[1]
            e[2] = prenom_entry.get() or e[2]
            e[3] = email_entry.get() or e[3]
            e[4] = tel_entry.get() or e[4]
            if moyenne_entry.get():
                e[5] = float(moyenne_entry.get())
    refresh_table()
# interface
root = tk.Tk()
root.title("Gestion des élèves")
root.geometry("1000x600")
#forme
tk.Label(root, text="ID").grid(row=0, column=0)
id_entry = tk.Entry(root)
id_entry.grid(row=0, column=1)
tk.Label(root, text="Nom").grid(row=1, column=0)
nom_entry = tk.Entry(root)
nom_entry.grid(row=1, column=1)
tk.Label(root, text="Prénom").grid(row=2, column=0)
prenom_entry = tk.Entry(root)
prenom_entry.grid(row=2, column=1)
tk.Label(root, text="Email").grid(row=3, column=0)
email_entry = tk.Entry(root)
email_entry.grid(row=3, column=1)
tk.Label(root, text="Téléphone").grid(row=4, column=0)
tel_entry = tk.Entry(root)
tel_entry.grid(row=4, column=1)
tk.Label(root, text="Moyenne").grid(row=5, column=0)
moyenne_entry = tk.Entry(root)
moyenne_entry.grid(row=5, column=1)
#boutons
tk.Button(root, text="Ajouter", command=ajouter).grid(row=6, column=0)
tk.Button(root, text="Supprimer", command=supprimer).grid(row=6, column=1)
tk.Button(root, text="Modifier", command=modifier).grid(row=6, column=2)
tk.Button(root, text="Admis", command=afficher_admis).grid(row=7, column=0)
tk.Button(root, text="Tous", command=afficher_tous).grid(row=7, column=1)
#research
search_entry = tk.Entry(root)
search_entry.grid(row=8, column=0)
tk.Button(root, text="Rechercher", command=rechercher).grid(row=8, column=1)
#tableau
table = ttk.Treeview(root, columns=("ID","Nom","Prenom","Email","Tel","Moyenne"), show="headings")
for col in ("ID","Nom","Prenom","Email","Tel","Moyenne"):
    table.heading(col, text=col)
    table.column(col, width=120)
table.grid(row=10, column=0, columnspan=6)
root.mainloop()