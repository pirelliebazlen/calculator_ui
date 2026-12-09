""" Calculator UI using Tkinker """
"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
import tkinter as tk
from calculator import add, sub, mul, div


class CalculatorUI:

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Calculatrice")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e1e")

        # Variable liée à l'écran d'affichage
        self.display_var = tk.StringVar(value="0")

        self._create_display()
        self._create_buttons()

    def _create_display(self):
        """Crée le rectangle d'affichage en haut."""
        display_frame = tk.Frame(self.root, bg="#1e1e1e", padx=10, pady=15)
        display_frame.pack(fill="x")

        display = tk.Entry(
            display_frame,
            textvariable=self.display_var,
            font=("Helvetica", 28, "bold"),
            bg="#2d2d2d",
            fg="#ffffff",
            bd=0,
            justify="right",
            state="readonly",
            readonlybackground="#2d2d2d",
        )
        display.pack(fill="x", ipady=15, padx=5)

    def _create_buttons(self):
        """Crée la grille de boutons (scientifique + pavé numérique PC)."""
        btn_frame = tk.Frame(self.root, bg="#1e1e1e", padx=10, pady=5)
        btn_frame.pack()

        styles = {
            "num": {
                "bg": "#3c3c3c",
                "fg": "#000000",
                "activebackground": "#505050",
            },  # <-- fg en noir
            "op": {
                "bg": "#ff9f0a",
                "fg": "#000000",
                "activebackground": "#ffb340",
            },  # <-- fg en noir
            "sci": {
                "bg": "#2c3e50",
                "fg": "#000000",
                "activebackground": "#34495e",
            },  # <-- fg en noir
            "clear": {
                "bg": "#a5a5a5",
                "fg": "#000000",
                "activebackground": "#c0c0c0",
            },
        }

        # (texte, ligne, colonne, colspan, rowspan, style, callback)
        buttons = [
            # Ligne 0 : Fonctions scientifiques
            ("sin", 0, 0, 1, 1, "sci", lambda: self.on_scientific("sin")),
            ("cos", 0, 1, 1, 1, "sci", lambda: self.on_scientific("cos")),
            ("tg", 0, 2, 1, 1, "sci", lambda: self.on_scientific("tg")),
            ("√", 0, 3, 1, 1, "sci", lambda: self.on_scientific("√")),
            ("xʸ", 0, 4, 1, 1, "sci", lambda: self.on_operator("^")),
            # Ligne 1 : Effacer et opérateurs hauts (style pavé numérique)
            ("C", 1, 0, 2, 1, "clear", self.on_clear),
            ("⌫", 1, 2, 1, 1, "clear", self.on_backspace),
            ("/", 1, 3, 1, 1, "op", lambda: self.on_operator("/")),
            ("*", 1, 4, 1, 1, "op", lambda: self.on_operator("*")),
            # Ligne 2 : 7 8 9 -
            ("7", 2, 0, 1, 1, "num", lambda: self.on_digit("7")),
            ("8", 2, 1, 1, 1, "num", lambda: self.on_digit("8")),
            ("9", 2, 2, 1, 1, "num", lambda: self.on_digit("9")),
            ("-", 2, 3, 1, 1, "op", lambda: self.on_operator("-")),
            ("(", 2, 4, 1, 1, "sci", lambda: self.on_digit("(")),
            # Ligne 3 : 4 5 6 +
            ("4", 3, 0, 1, 1, "num", lambda: self.on_digit("4")),
            ("5", 3, 1, 1, 1, "num", lambda: self.on_digit("5")),
            ("6", 3, 2, 1, 1, "num", lambda: self.on_digit("6")),
            ("+", 3, 3, 1, 1, "op", lambda: self.on_operator("+")),
            (")", 3, 4, 1, 1, "sci", lambda: self.on_digit(")")),
            # Ligne 4 : 1 2 3 et touche = sur 2x2 cases
            ("1", 4, 0, 1, 1, "num", lambda: self.on_digit("1")),
            ("2", 4, 1, 1, 1, "num", lambda: self.on_digit("2")),
            ("3", 4, 2, 1, 1, "num", lambda: self.on_digit("3")),
            ("=", 4, 3, 2, 2, "op", self.on_equals),
            # Ligne 5 : 0 (large) et . (point décimal)
            ("0", 5, 0, 2, 1, "num", lambda: self.on_digit("0")),
            (".", 5, 2, 1, 1, "num", lambda: self.on_digit(".")),
        ]

        for text, row, col, colspan, rowspan, style_key, callback in buttons:
            style = styles[style_key]
            btn = tk.Button(
                btn_frame,
                text=text,
                font=("Helvetica", 16, "bold"),
                width=5,
                height=2,
                bd=0,
                fg=style["fg"],
                bg=style["bg"],
                activebackground=style["activebackground"],
                activeforeground=style["fg"],
                command=callback,
            )
            btn.grid(
                row=row,
                column=col,
                columnspan=colspan,
                rowspan=rowspan,
                sticky="nsew",
                padx=3,
                pady=3,
            )

    # =========================================================================
    # CALLBACKS À COMPLÉTER
    # =========================================================================

    def set_display(self, text: str):
        """Méthode utilitaire pour mettre à jour le texte affiché à l'écran."""
        self.display_var.set(text)

    def get_display(self) -> str:
        """Méthode utilitaire pour lire le texte actuellement affiché."""
        return self.display_var.get()

    def on_digit(self, char: str):
        """Appelé lors d'un clic sur un chiffre (0-9), un point (.) ou une parenthèse."""
        print(f"Touche saisie : {char}")
        # TODO : Ajouter le caractère à l'affichage

    def on_operator(self, operator: str):
        """Appelé lors d'un clic sur un opérateur binaire (+, -, *, /, ^)."""
        print(f"Opérateur sélectionné : {operator}")
        # TODO : Gérer l'opérateur (ex: sauvegarder le premier opérande et l'opérateur)

    def on_scientific(self, func_name: str):
        """Appelé lors d'un clic sur une fonction unaire (sin, cos, tg, √)."""
        print(f"Fonction scientifique : {func_name}")
        # TODO : Appeler la fonction correspondante du module calculator et afficher le résultat

    def on_equals(self):
        """Appelé lors d'un clic sur la touche '='."""
        print("Calcul demandé (=)")
        # TODO : Exécuter le calcul (add, sub, mul, div, pow...) et afficher le résultat

    def on_clear(self):
        """Appelé lors d'un clic sur la touche 'C' (Tout effacer)."""
        print("Réinitialisation (C)")
        self.set_display("0")

    def on_backspace(self):
        """Appelé lors d'un clic sur la touche '⌫' (Effacer le dernier caractère)."""
        print("Retour arrière (⌫)")
        # TODO : Supprimer le dernier caractère affiché


if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorUI(root)
    root.mainloop()
