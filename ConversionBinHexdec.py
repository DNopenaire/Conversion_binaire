import tkinter as tk
from tkinter import messagebox

# === CONVERSIONS ===

def ip_vers_binaire(ip_adresse):
    octets = ip_adresse.strip().split('.')
    if len(octets) != 4:
        return "Erreur : L'adresse IP doit contenir 4 octets."
    try:
        binaire_octets = [bin(int(o))[2:].zfill(8) for o in octets if 0 <= int(o) <= 255]
        if len(binaire_octets) != 4:
            return "Erreur : Chaque octet doit être entre 0 et 255."
        return '.'.join(binaire_octets)
    except ValueError:
        return "Erreur : L'adresse IP contient des caractères non numériques."

def binaire_vers_ip(binaire_adresse):
    octets = binaire_adresse.strip().split('.')
    if len(octets) != 4:
        return "Erreur : L'adresse binaire doit contenir 4 octets."
    try:
        ip_octets = [str(int(b, 2)) for b in octets if len(b) == 8 and set(b).issubset({'0', '1'})]
        if len(ip_octets) != 4:
            return "Erreur : Chaque octet binaire doit avoir 8 bits (0 ou 1)."
        return '.'.join(ip_octets)
    except ValueError:
        return "Erreur : Format binaire incorrect."

def ip_vers_hexadecimal(ip_adresse):
    octets = ip_adresse.strip().split('.')
    try:
        hex_parts = [hex(int(o))[2:].zfill(2) for o in octets if 0 <= int(o) <= 255]
        if len(hex_parts) != 4:
            return "Erreur : IP invalide."
        return "0x" + ''.join(hex_parts).upper()
    except ValueError:
        return "Erreur : L'adresse IP contient des caractères non numériques."

def ip_vers_decimal(ip_adresse):
    octets = ip_adresse.strip().split('.')
    try:
        total = sum(int(octets[i]) << (8 * (3 - i)) for i in range(4))
        return str(total)
    except (ValueError, IndexError):
        return "Erreur : IP invalide."

# === INTERFACE ===

def copier_resultat():
    resultat = label_resultat.cget("text").split(":", 1)[-1].strip()
    if resultat:
        fenetre.clipboard_clear()
        fenetre.clipboard_append(resultat)
        messagebox.showinfo("Copié", "Résultat copié dans le presse-papiers.")

def convertir_ip_vers_binaire():
    ip = entree_ip.get()
    afficher_resultat("Binaire", ip_vers_binaire(ip))

def convertir_binaire_vers_ip():
    binaire = entree_ip.get()
    afficher_resultat("IP", binaire_vers_ip(binaire))

def convertir_ip_vers_hexadecimal():
    ip = entree_ip.get()
    afficher_resultat("Hexadécimal", ip_vers_hexadecimal(ip))

def convertir_ip_vers_decimal():
    ip = entree_ip.get()
    afficher_resultat("Décimal", ip_vers_decimal(ip))

def afficher_resultat(titre, texte):
    label_resultat.config(text=f"{titre} : {texte}")

def reset_champs():
    entree_ip.delete(0, tk.END)
    label_resultat.config(text="")

# === FENÊTRE ===

fenetre = tk.Tk()
fenetre.title("Convertisseur Adresse IP")
fenetre.geometry("500x370")
fenetre.resizable(False, False)

# === MODE SOMBRE ===
bg_color = "#2e2e2e"
fg_color = "#ffffff"
btn_color = "#444444"
entry_bg = "#3e3e3e"

fenetre.configure(bg=bg_color)

# === WIDGETS ===

label_instruction = tk.Label(fenetre, text="Entrez une adresse IP ou une adresse binaire :", font=("Arial", 12), bg=bg_color, fg=fg_color)
label_instruction.pack(pady=10)

entree_ip = tk.Entry(fenetre, font=("Arial", 12), width=40, bg=entry_bg, fg=fg_color, insertbackground="white")
entree_ip.pack(pady=5)

frame_boutons = tk.Frame(fenetre, bg=bg_color)
frame_boutons.pack(pady=10)

btn1 = tk.Button(frame_boutons, text="IP → Binaire", width=18, bg=btn_color, fg=fg_color, command=convertir_ip_vers_binaire)
btn2 = tk.Button(frame_boutons, text="Binaire → IP", width=18, bg=btn_color, fg=fg_color, command=convertir_binaire_vers_ip)
btn3 = tk.Button(frame_boutons, text="IP → Hexadécimal", width=18, bg=btn_color, fg=fg_color, command=convertir_ip_vers_hexadecimal)
btn4 = tk.Button(frame_boutons, text="IP → Décimal", width=18, bg=btn_color, fg=fg_color, command=convertir_ip_vers_decimal)

btn1.grid(row=0, column=0, padx=5, pady=5)
btn2.grid(row=0, column=1, padx=5, pady=5)
btn3.grid(row=1, column=0, padx=5, pady=5)
btn4.grid(row=1, column=1, padx=5, pady=5)

label_resultat = tk.Label(fenetre, text="", font=("Arial", 12), fg="#00ffcc", bg=bg_color)
label_resultat.pack(pady=10)

btn_copier = tk.Button(fenetre, text="Copier le résultat", command=copier_resultat, bg=btn_color, fg=fg_color, width=20)
btn_copier.pack(pady=5)

btn_reset = tk.Button(fenetre, text="Reset", command=reset_champs, bg=btn_color, fg=fg_color, width=20)
btn_reset.pack(pady=5)

# === LANCEMENT ===
fenetre.mainloop()
