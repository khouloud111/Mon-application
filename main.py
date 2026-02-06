# CustomTkinter + API Météo
import customtkinter as ctk
import requests

# -------------------------
# Config interface
# -------------------------
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("dark-blue")

# -------------------------
# Fenêtre météo
# -------------------------
def open_weather_window(user):
    weather_window = ctk.CTk()
    weather_window.geometry("400x300")
    weather_window.title(f"Météo - {user}")

      # Barre de navigation en haut à gauche
    nav_frame = ctk.CTkFrame(master=weather_window)
    nav_frame.pack(fill="x", pady=(6, 0), padx=6, anchor="nw")

    # Flèche simple alignée à gauche (utilise un Label)
    arrow_label = ctk.CTkLabel(nav_frame, text="←")
    arrow_label.pack(side="left", anchor="w")

    # Fonction: Retour
    def return_to_login():
        # Ferme uniquement la fenêtre météo
        weather_window.destroy()
    

    # Rendre cliquable la flèche via binding
    def on_arrow_click(event):
        return_to_login()

    arrow_label.bind("<Button-1>", on_arrow_click)

    # Message de bienvenue
    welcome_label = ctk.CTkLabel(weather_window, text=f"Bienvenue {user} !")
    welcome_label.pack(pady=10)

    # Champ pour entrer la ville
    city_entry = ctk.CTkEntry(weather_window, placeholder_text="Entrez une ville")
    city_entry.pack(pady=10)

    # Labels pour afficher la météo
    temp_label = ctk.CTkLabel(weather_window, text="")
    temp_label.pack(pady=5)
    desc_label = ctk.CTkLabel(weather_window, text="")
    desc_label.pack(pady=5)

    # Fonction pour récupérer la météo
    def get_weather():
        city = city_entry.get()
        api_key = "VOTRE_API_KEY_ICI"  # ← Remplace par ta clé OpenWeatherMap
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={api_key}&lang=fr"

        try:
            response = requests.get(url)
            data = response.json()

            if response.status_code == 200:
                temp = data['main']['temp']
                desc = data['weather'][0]['description']
                temp_label.configure(text=f"Température : {temp}°C")
                desc_label.configure(text=f"Description : {desc}")
            else:
                temp_label.configure(text="Ville non trouvée")
                desc_label.configure(text="")
        except:
            temp_label.configure(text="Erreur API")
            desc_label.configure(text="")

    # Bouton pour chercher la météo
    search_btn = ctk.CTkButton(weather_window, text="Chercher météo", command=get_weather)
    search_btn.pack(pady=10)

    weather_window.mainloop()

# -------------------------
# Fenêtre login
# -------------------------
login = ctk.CTk()
login.geometry("500x350")
login.title("Login")

# Fonction connexion
def connexion():
    identifiant = champ1.get()
    motdepasse = champ2.get()

    if not identifiant or not identifiant.isalpha():
        message_label.configure(text="Identifiant invalide (que des lettres)", text_color="red")
        var_checkbox.set(False)
        champ1.focus_set()  # place le focus sur le champ pour corriger rapidement
    elif len(motdepasse) < 4:
        message_label.configure(text="Mot de passe trop court", text_color="red")
        var_checkbox.set(False)
        champ2.focus_set()
    else:
    
    # Connexion réussie
        message_label.configure(text="Connexion réussie", text_color="green")
        var_checkbox.set(True)

    # Option actuelle: ferme le login et ouvre la météo
        login.destroy()  # Ferme la fenêtre login
        open_weather_window(identifiant)  # Ouvre la fenêtre météo
# Frame principale
frame = ctk.CTkFrame(master=login)
frame.pack(pady=20, padx=60, fill="both", expand=True)

# Titre
label = ctk.CTkLabel(master=frame, text="Se connecter")
label.pack(pady=12, padx=10)

# Champ identifiant
champ1 = ctk.CTkEntry(master=frame, placeholder_text="Identifiant")
champ1.pack(pady=12)

# Champ mot de passe
champ2 = ctk.CTkEntry(master=frame, placeholder_text="Mot de passe", show="*")
champ2.pack(pady=12)

# Label message erreur/succès
message_label = ctk.CTkLabel(master=frame, text="")
message_label.pack(pady=5)

# Checkbox "Se souvenir de moi"
var_checkbox = ctk.BooleanVar()
checkbox = ctk.CTkCheckBox(master=frame, text="Se souvenir de moi", variable=var_checkbox)
checkbox.pack(pady=12)

# Bouton connexion
button = ctk.CTkButton(master=frame, text="Connexion", command=connexion)
button.pack(pady=12)

# Lancer l'application
login.mainloop()
