import customtkinter as ctk
from tkinter import messagebox, filedialog
from PIL import Image
import json
import os



ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("blue")


class Movies:
    """Base application and shared UI class."""
    def __init__(self, root=None, users=None, movies=None, user_favorites=None, launch_login=True):
        if root is None:
            self.root = ctk.CTk()
            self.root.title("Movie Recommendation System")
            self.root.geometry("1200x850")
            self.root.resizable(False, False)
            self.root.configure(fg_color="#F0F2F5")
            owns_root = True
        else:
            self.root = root
            owns_root = False

        self.current_username = None
        self.users_file = "users_db.json"
        self.movies_file = "movies_db.json"

        self.users = users if users is not None else self.load_users()
        self.movies = movies if movies is not None else self.load_movies()
        self.user_favorites = user_favorites if user_favorites is not None else {}
        self.movie_poster_images = []
        self.detail_poster_img = None

        if launch_login:
            self.show_login_screen()

        if owns_root:
            self.root.mainloop()

    # --- DATA PERSISTENCE & VALIDATION ---
    def load_users(self):
        """Loads users from JSON file and ensures default admins always exist."""
        default_users = {
            "simjy123": {"password": "JySim1192", "role": "admin"},
            "limxq345": {"password": "Limxq0089", "role": "admin"},
        }

        if os.path.exists(self.users_file):
            try:
                with open(self.users_file, "r", encoding="utf-8") as file:
                    users = json.load(file)
                    for k, v in default_users.items():
                        if k not in users:
                            users[k] = v
                    return users
            except Exception:
                return default_users

        self.save_users(default_users)
        return default_users

    def save_users(self, users_data):
        """Saves the current user dictionary to the JSON file."""
        with open(self.users_file, "w", encoding="utf-8") as file:
            json.dump(users_data, file, indent=4)

    def load_movies(self):
        """Loads movies from movies_db.json, seeding defaults if missing."""
        default_movies = {
            "Inception": {
                "year": "2010",
                "genre": "sci-fi",
                "description": (
                    "A thief who steals corporate secrets through the use of dream-sharing "
                    "technology is given the inverse task of planting an idea into the mind of a C.E.O."
                ),
                "poster": "",
                "rating": 8.8,
                "total_votes": 1250,
            }
        }

        if os.path.exists(self.movies_file):
            try:
                with open(self.movies_file, "r", encoding="utf-8") as file:
                    return json.load(file)
            except Exception:
                return default_movies

        self.save_movies(default_movies)
        return default_movies

    def save_movies(self, movies_data):
        """Saves the movies dictionary to movies_db.json."""
        with open(self.movies_file, "w", encoding="utf-8") as file:
            json.dump(movies_data, file, indent=4)

    def validate_credentials(self, username, password, require_password=True):
        if not username:
            return False, "Username cannot be empty."

        if not username.isalnum():
            return False, "Username can only contain letters and numbers (no spaces or symbols)."

        if not (any(c.isalpha() for c in username) and any(c.isdigit() for c in username)):
            return False, "Username must contain both alphabet letters and numbers (e.g., user123)."

        if require_password or password:
            if not password:
                return False, "Password cannot be empty."

            if not password.isalnum():
                return False, "Password can only contain letters and numbers (no spaces or symbols)."

            if not (9 <= len(password) <= 12):
                return False, "Password must be more than 8 characters and at most 12 characters (9–12 chars)."

            if not (any(c.isalpha() for c in password) and any(c.isdigit() for c in password)):
                return False, "Password must contain both alphabet letters and digits (e.g., Pass12345)."

        return True, ""

    def _movies_as_list(self):
        """Converts self.movies dict into a list of movie dicts for UI views."""
        return [
            {
                "title": title,
                "genre": data.get("genre", "N/A"),
                "year": data.get("year", "N/A"),
                "info": f"{data.get('genre', 'N/A').capitalize()} | {data.get('year', 'N/A')}",
                "rating": data.get("rating", 0.0),
                "total_votes": data.get("total_votes", 0),
                "description": data.get("description", "No description available."),
                "poster": data.get("poster", ""),
            }
            for title, data in self.movies.items()
        ]

    def clear_window(self):
        """Removes all widgets from the current window."""
        for widget in self.root.winfo_children():
            widget.destroy()

    #Add logo image after have class
    def logo_image(self, size=(120, 100)):
        logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo.png")
        if not os.path.exists(logo_path):
            return None
        try:
            pil_image = Image.open(logo_path)
            self.logo_img = ctk.CTkImage(
                light_image=pil_image,
                dark_image=pil_image,
                size=size,
            )
            return self.logo_img
        except Exception:
            return None

    # --- AUTHENTICATION SCREENS ---
    def show_login_screen(self):
        """Displays the login form card."""
        self.clear_window()
        self.root.title("Movie Recommendation - Login")

        card = ctk.CTkFrame(
            self.root, width=500, height=600, corner_radius=50,
            fg_color="#AECFFB", border_width=1, border_color="#ABCDF9"
        )
        card.place(relx=0.5, rely=0.5, anchor="center")

        try:
            pil_image = Image.open("logo.png")
            self.logo_img = ctk.CTkImage(light_image=pil_image, dark_image=pil_image, size=(120, 100))
            logo_label = ctk.CTkLabel(card, text="", image=self.logo_img)
            logo_label.place(relx=0.5, y=50, anchor="center")
        except Exception:
            pass

        ctk.CTkLabel(
            card, text="System Login", font=("Segoe UI", 26, "bold"), text_color="#1A1A1A"
        ).place(relx=0.5, y=100, anchor="center")

        ctk.CTkLabel(
            card, text="Enter your credentials to continue", font=("Segoe UI", 13), text_color="#6E7781"
        ).place(relx=0.5, y=140, anchor="center")

        ctk.CTkLabel(
            card, text="Username", font=("Segoe UI", 13, "bold"), text_color="#333333"
        ).place(x=60, y=180)

        self.username_entry = ctk.CTkEntry(
            card, width=360, height=42, corner_radius=10,
            placeholder_text="Enter your username", font=("Segoe UI", 13)
        )
        self.username_entry.place(x=60, y=210)

        ctk.CTkLabel(
            card, text="Password", font=("Segoe UI", 13, "bold"), text_color="#333333"
        ).place(x=60, y=270)

        self.password_entry = ctk.CTkEntry(
            card, width=360, height=42, corner_radius=10,
            placeholder_text="Enter your password", show="•", font=("Segoe UI", 13)
        )
        self.password_entry.place(x=60, y=300)

        ctk.CTkButton(
            card, text="Login", width=360, height=45, corner_radius=10,
            font=("Segoe UI", 15, "bold"), fg_color="#2563EB", hover_color="#1D4ED8",
            cursor="hand2", command=self.verify_login
        ).place(x=60, y=380)

        ctk.CTkButton(
            card, text="Don't have an account? Sign Up", font=("Segoe UI", 12, "underline"),
            fg_color="transparent", text_color="#2563EB", hover_color="#F3F4F6",
            cursor="hand2", command=self.show_signup_screen
        ).place(relx=0.5, y=470, anchor="center")

    def show_signup_screen(self):
        """Displays the Sign Up (Registration) form card."""
        self.clear_window()
        self.root.title("Movie Recommendation - Sign Up")

        card = ctk.CTkFrame(
            self.root, width=480, height=520, corner_radius=20,
            fg_color="#AECFFB", border_width=1, border_color="#ABCDF9"
        )
        card.place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(
            card, text="Create New Account", font=("Segoe UI", 26, "bold"), text_color="#1A1A1A"
        ).place(relx=0.5, y=55, anchor="center")

        ctk.CTkLabel(
            card, text="Sign up to explore recommendations", font=("Segoe UI", 13), text_color="#6E7781"
        ).place(relx=0.5, y=95, anchor="center")

        ctk.CTkLabel(
            card, text="Choose Username", font=("Segoe UI", 13, "bold"), text_color="#333333"
        ).place(x=60, y=145)

        self.new_username_entry = ctk.CTkEntry(
            card, width=360, height=42, corner_radius=10,
            placeholder_text="Choose a unique username", font=("Segoe UI", 13)
        )
        self.new_username_entry.place(x=60, y=175)

        ctk.CTkLabel(
            card, text="Choose Password", font=("Segoe UI", 13, "bold"), text_color="#333333"
        ).place(x=60, y=235)

        self.new_password_entry = ctk.CTkEntry(
            card, width=360, height=42, corner_radius=10,
            placeholder_text="Choose a password", show="•", font=("Segoe UI", 13)
        )
        self.new_password_entry.place(x=60, y=265)

        ctk.CTkButton(
            card, text="Sign Up", width=360, height=45, corner_radius=10,
            font=("Segoe UI", 15, "bold"), fg_color="#16A34A", hover_color="#15803D",
            cursor="hand2", command=self.register_user
        ).place(x=60, y=345)

        ctk.CTkButton(
            card, text="Back to Login", font=("Segoe UI", 12, "underline"),
            fg_color="transparent", text_color="#2563EB", hover_color="#F3F4F6",
            cursor="hand2", command=self.show_login_screen
        ).place(relx=0.5, y=430, anchor="center")

    def register_user(self):
        """Validates input, registers a customer user, and writes to JSON."""
        username = self.new_username_entry.get().strip().lower()
        password = self.new_password_entry.get().strip()

        is_valid, error_msg = self.validate_credentials(username, password, require_password=True)
        if not is_valid:
            messagebox.showerror("Validation Error", error_msg)
            return

        if username in self.users:
            messagebox.showerror("Error", "Username already exists. Please choose another.")
            return

        self.users[username] = {"password": password, "role": "customer"}
        self.save_users(self.users)

        messagebox.showinfo("Success", "Account created successfully! Please log in.")
        self.show_login_screen()

    def verify_login(self):
        """Authenticates user and routes to Admin or Customer."""
        username = self.username_entry.get().strip().lower()
        password = self.password_entry.get().strip()

        if username in self.users and self.users[username]["password"] == password:
            role = self.users[username]["role"]
            messagebox.showinfo("Success", f"Logged in successfully as {role.capitalize()}!")

            if role == "customer":
                from customer import Customer
                customer_app = Customer(
                    root=self.root,
                    users=self.users,
                    movies=self.movies,
                    user_favorites=self.user_favorites,
                    launch_login=False,
                )
                customer_app.show_customer_dashboard(username)
        else:
            messagebox.showerror("Error", "Invalid username or password.")

if __name__ == "__main__":
    Movies()