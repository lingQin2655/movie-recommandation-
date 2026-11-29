import customtkinter as ctk
from tkinter import messagebox, filedialog
from PIL import Image
import json
import os



ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("blue")


class Movies:
    """Base application and shared UI class."""

    GENRES = ["all", "romantic", "action", "comedy", "sci-fi", "horror", "drama"]

    def __init__(self, root=None, username=None, start_loop=True):
        if root is None:
            self.root = ctk.CTk()
            self.root.title("Movie Recommendation System")
            self.root.geometry("1200x850")
            self.root.resizable(False, False)
            self.root.configure(fg_color="#F0F2F5")
        else:
            self.root = root

        self.current_username = username
        self.movie_poster_images = []
        self.current_genre = "all"
        self.search_entry = None
        self.grid_frame = None
        self.grid_label = None

        self.users_file = "users_db.json"
        self.users = self.load_users()

        self.movies_file = "movies_db.json"
        self.movies = self.load_movies()

        if start_loop:
            self.show_login_screen()
            self.root.mainloop()

    def load_users(self):
        """Loads users from a JSON file and ensures default admins always exist."""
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
        else:
            self.save_users(default_users)
            return default_users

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

    def save_users(self, users_data):
        """Saves the current user dictionary to the JSON file."""
        with open(self.users_file, "w", encoding="utf-8") as file:
            json.dump(users_data, file, indent=4)

    def load_movies(self):
        """Loads movies from movies_db.json, seeding defaults if the file does not exist."""
        default_movies = {
            "Inception": {
                "year": "2010",
                "genre": "sci-fi",
                "description": "A thief who steals corporate secrets through the use of dream-sharing technology is given the inverse task of planting an idea into the mind of a C.E.O.",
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
        else:
            self.save_movies(default_movies)
            return default_movies

    def save_movies(self, movies_data):
        """Saves the movies dictionary to movies_db.json."""
        with open(self.movies_file, "w", encoding="utf-8") as file:
            json.dump(movies_data, file, indent=4)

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

    # --- LOGIN & SIGN UP ---
    def show_login_screen(self):
        """Displays the modern login form card with an image."""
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
            print("Could not load image. Make sure 'logo.png' is in the folder.")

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
        """Validates input, registers user, and writes to file."""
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
        from customer import Customer

        username = self.username_entry.get().strip().lower()
        password = self.password_entry.get().strip()

        if username in self.users and self.users[username]["password"] == password:
            role = self.users[username]["role"]
            messagebox.showinfo("Success", f"Logged in successfully as {role.capitalize()}!")

            if role == "customer":
                Customer(self.root, username=username, start_loop=False).show_customer_dashboard()
        else:
            messagebox.showerror("Error", "Invalid username or password.")


    def get_logo_image(self, size=(120, 60)):
        """Loads logo.png once and returns a CTkImage, or None if missing."""
        if hasattr(self, "logo_img") and self.logo_img is not None:
            return self.logo_img

        logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo.png")
        if os.path.exists(logo_path):
            try:
                pil_image = Image.open(logo_path)
                self.logo_img = ctk.CTkImage(
                    light_image=pil_image,
                    dark_image=pil_image,
                    size=size,
                )
                return self.logo_img
            except Exception as e:
                print(f"Could not load logo.png: {e}")

        self.logo_img = None
        return None

    # --- SHARED UI BUILDERS FOR SUBCLASSES ---
    def build_header(self, main_container, role_label, on_profile, extra_right_buttons=None):
        header_frame = ctk.CTkFrame(main_container, height=80, fg_color="#89B5F8", corner_radius=0)
        header_frame.pack(fill="x", side="top")
        header_frame.pack_propagate(False)

        logo_image = self.get_logo_image(size=(110, 50))
        if logo_image:
            logo_label = ctk.CTkLabel(header_frame, text="", image=logo_image)
            logo_label.pack(side="left", padx=30)
        else:
            logo_box = ctk.CTkFrame(header_frame, width=110, height=45, fg_color="#E5E7EB", corner_radius=8)
            logo_box.pack(side="left", padx=30)
            ctk.CTkLabel(
                logo_box, text="logo", font=("Segoe UI", 14, "bold"), text_color="#374151"
                ).place(relx=0.5, rely=0.5, anchor="center")

        self.search_entry = ctk.CTkEntry(
            header_frame, width=380, height=40,
            placeholder_text="search movies or genre...", corner_radius=8, font=("Segoe UI", 13)
        )
        self.search_entry.pack(side="left", padx=60)
        self.search_entry.bind("<KeyRelease>", lambda event: self.populate_grid())

        logout_btn = ctk.CTkButton(
            header_frame, text="Logout", width=80, height=38,
            font=("Segoe UI", 12, "bold"), fg_color="#DC2626", hover_color="#B91C1C",
            corner_radius=8, command=self.show_login_screen
        )
        logout_btn.pack(side="right", padx=25)

        if extra_right_buttons:
            for btn_cfg in extra_right_buttons:
                btn = ctk.CTkButton(
                    header_frame,
                    text=btn_cfg["text"],
                    width=btn_cfg.get("width", 45),
                    height=btn_cfg.get("height", 38),
                    font=btn_cfg.get("font", ("Segoe UI", 16)),
                    fg_color=btn_cfg.get("fg_color", "#F3F4F6"),
                    text_color=btn_cfg.get("text_color", "#1F2937"),
                    hover_color=btn_cfg.get("hover_color", "#E5E7EB"),
                    corner_radius=8,
                    command=btn_cfg["command"],
                )
                btn.pack(side="right", padx=5)

        profile_icon_btn = ctk.CTkButton(
            header_frame, text="👤", width=45, height=38,
            font=("Segoe UI", 16), fg_color="#F3F4F6", text_color="#1F2937",
            hover_color="#E5E7EB", corner_radius=8, command=on_profile
        )
        profile_icon_btn.pack(side="right", padx=5)

        ctk.CTkLabel(
            header_frame, text=role_label,
            font=("Segoe UI", 13, "bold"), text_color="#F0F2F5"
        ).pack(side="right", padx=15)

    def build_recommendation_banner(self, parent):
        ctk.CTkLabel(
            parent, text="Today recommendation:",
            font=("Segoe UI", 16, "bold"), text_color="#1F2937"
        ).pack(anchor="w", padx=10, pady=(10, 8))

        banner_card = ctk.CTkFrame(
            parent, width=1100, height=220,
            fg_color="#FDFDFD", corner_radius=15,
            border_width=1, border_color="#E5E7EB"
        )
        banner_card.pack(padx=10, pady=5)
        banner_card.pack_propagate(False)

        ctk.CTkLabel(
            banner_card, text="recommendation movie",
            font=("Segoe UI", 26, "bold"), text_color="#1A1A1A"
        ).place(relx=0.5, rely=0.45, anchor="center")

        ctk.CTkLabel(
            banner_card, text="Explore today's hand-picked top trending movie feature!",
            font=("Segoe UI", 13), text_color="#6E7781"
        ).place(relx=0.5, rely=0.62, anchor="center")

    def build_genre_bar(self, parent):
        genre_container = ctk.CTkFrame(
            parent, fg_color="#89B5F8", height=60,
            corner_radius=10, border_width=1, border_color="#E5E7EB"
        )
        genre_container.pack(fill="x", padx=10, pady=15)
        genre_container.pack_propagate(False)

        ctk.CTkLabel(
            genre_container, text="movie genre",
            font=("Segoe UI", 13, "bold"), text_color="#333333"
        ).pack(side="left", padx=20)

        for g in self.GENRES:
            g_btn = ctk.CTkButton(
                genre_container, text=g, width=85, height=32, corner_radius=16,
                fg_color="#759EF1", text_color="#374151", hover_color="#3E75E3",
                font=("Segoe UI", 12), border_width=1, border_color="#D1D5DB",
                command=lambda genre=g: self.populate_grid(genre)
            )
            g_btn.pack(side="left", padx=5)

    def build_catalog_section(self, parent, on_movie_select):
        self.grid_label = ctk.CTkLabel(
            parent, text="Popular Catalog",
            font=("Segoe UI", 16, "bold"), text_color="#1F2937"
        )
        self.grid_label.pack(anchor="w", padx=10, pady=(10, 5))

        self.grid_frame = ctk.CTkFrame(parent, fg_color="transparent")
        self.grid_frame.pack(fill="x", padx=10, pady=5)

        self.populate_grid("all", on_movie_select=on_movie_select)

    def populate_grid(self, selected_genre=None, on_movie_select=None):
        if selected_genre is not None:
            self.current_genre = selected_genre

        if on_movie_select is not None:
            self._on_movie_select = on_movie_select

        for widget in self.grid_frame.winfo_children():
            widget.destroy()

        self.movie_poster_images = []
        query = self.search_entry.get().strip().lower() if self.search_entry else ""
        active_genre = self.current_genre.lower()
        all_movies = self._movies_as_list()

        if active_genre != "all":
            filtered_movies = [m for m in all_movies if m["genre"].lower() == active_genre]
        else:
            filtered_movies = all_movies

        if query:
            filtered_movies = [
                m for m in filtered_movies
                if query in m["title"].lower() or query in m["genre"].lower()
            ]

        if query and active_genre != "all":
            self.grid_label.configure(text=f"Search Results for '{query}' in {active_genre.capitalize()}")
        elif query:
            self.grid_label.configure(text=f"Search Results for '{query}'")
        elif active_genre != "all":
            self.grid_label.configure(text=f"Popular Catalog — {active_genre.capitalize()} Movies")
        else:
            self.grid_label.configure(text="Popular Catalog")

        if not filtered_movies:
            msg = f"No movies found matching '{query}'." if query else f"No movies found for '{active_genre}' genre."
            ctk.CTkLabel(
                self.grid_frame, text=msg,
                font=("Segoe UI", 13), text_color="#4B5563"
            ).pack(pady=20)
            return

        num_rows = (len(filtered_movies) + 2) // 3
        for row_idx in range(num_rows):
            row_box = ctk.CTkFrame(self.grid_frame, fg_color="transparent")
            row_box.pack(fill="x", pady=10)

            for col_idx in range(3):
                item_index = row_idx * 3 + col_idx
                if item_index < len(filtered_movies):
                    movie = filtered_movies[item_index]
                    m_title, m_info = movie["title"], movie["info"]

                    card_item = ctk.CTkFrame(
                        row_box, width=320, height=495, fg_color="#FFFFFF",
                        corner_radius=12, border_width=1, border_color="#E5E7EB"
                    )
                    card_item.pack(side="left", padx=12, expand=True)
                    card_item.pack_propagate(False)

                    poster_path = movie.get("poster", "")
                    if poster_path and os.path.exists(poster_path):
                        try:
                            poster_image = Image.open(poster_path)
                            poster_ctk_image = ctk.CTkImage(
                                light_image=poster_image, dark_image=poster_image, size=(270, 400)
                            )
                            self.movie_poster_images.append(poster_ctk_image)
                            img_widget = ctk.CTkLabel(card_item, text="", image=poster_ctk_image)
                            img_widget.pack(pady=12)
                            clickable_widgets = (card_item, img_widget)
                        except Exception:
                            img_box = ctk.CTkFrame(card_item, width=110, height=145, fg_color="#E5E7EB", corner_radius=8)
                            img_box.pack(pady=12)
                            img_label = ctk.CTkLabel(img_box, text="Poster unavailable", font=("Segoe UI", 13, "italic"), text_color="#6B7280")
                            img_label.place(relx=0.5, rely=0.5, anchor="center")
                            clickable_widgets = (card_item, img_box, img_label)
                    else:
                        img_box = ctk.CTkFrame(card_item, width=110, height=145, fg_color="#E5E7EB", corner_radius=8)
                        img_box.pack(pady=12)
                        img_label = ctk.CTkLabel(img_box, text="movie image", font=("Segoe UI", 13, "italic"), text_color="#6B7280")
                        img_label.place(relx=0.5, rely=0.5, anchor="center")
                        clickable_widgets = (card_item, img_box, img_label)

                    title_label = ctk.CTkLabel(card_item, text=m_title, font=("Segoe UI", 13, "bold"), text_color="#111827")
                    title_label.pack(anchor="w", padx=20)

                    info_label = ctk.CTkLabel(card_item, text=m_info, font=("Segoe UI", 11), text_color="#6B7280")
                    info_label.pack(anchor="w", padx=20)

                    for widget in (*clickable_widgets, title_label, info_label):
                        widget.bind("<Button-1>", lambda e, mov=movie: self._on_movie_select(mov))
                        widget.configure(cursor="hand2")

    def render_profile_card(self, page_title, on_back, on_edit):
        self.clear_window()
        self.root.title(f"{page_title} - Movie Recommendation")

        main_container = ctk.CTkFrame(self.root, fg_color="#E5E7EB")
        main_container.pack(fill="both", expand=True)

        header_frame = ctk.CTkFrame(main_container, height=80, fg_color="#89B5F8", corner_radius=0)
        header_frame.pack(fill="x", side="top")
        header_frame.pack_propagate(False)
        ctk.CTkLabel(header_frame, text=page_title, font=("Segoe UI", 20, "bold"), text_color="#1F2937").pack(side="left", padx=30)

        content_area = ctk.CTkFrame(main_container, fg_color="#C1D7F9", corner_radius=12)
        content_area.pack(fill="both", expand=True, padx=20, pady=15)

        profile_card = ctk.CTkFrame(
            content_area, width=480, height=340, fg_color="#FFFFFF",
            corner_radius=15, border_width=1, border_color="#E5E7EB"
        )
        profile_card.place(relx=0.5, rely=0.5, anchor="center")
        profile_card.pack_propagate(False)

        ctk.CTkLabel(profile_card, text="👤", font=("Segoe UI", 54)).pack(pady=(30, 10))
        ctk.CTkLabel(profile_card, text="Account Information", font=("Segoe UI", 18, "bold"), text_color="#1F2937").pack(pady=(0, 15))

        info_box = ctk.CTkFrame(profile_card, fg_color="#F3F4F6", corner_radius=8, width=360, height=50)
        info_box.pack(pady=5)
        info_box.pack_propagate(False)
        ctk.CTkLabel(
            info_box, text=f"Username:  {self.current_username}",
            font=("Segoe UI", 14, "bold"), text_color="#374151"
        ).place(relx=0.5, rely=0.5, anchor="center")

        btn_frame = ctk.CTkFrame(profile_card, fg_color="transparent")
        btn_frame.pack(side="bottom", pady=30)

        ctk.CTkButton(
            btn_frame, text="Back to Main Page", width=160, height=40,
            font=("Segoe UI", 13, "bold"), fg_color="#6B7280", hover_color="#4B5563",
            corner_radius=8, command=on_back
        ).pack(side="left", padx=10)

        ctk.CTkButton(
            btn_frame, text="Edit Profile", width=160, height=40,
            font=("Segoe UI", 13, "bold"), fg_color="#3E75E3", hover_color="#2563EB",
            corner_radius=8, command=on_edit
        ).pack(side="left", padx=10)

    def render_edit_profile_card(self, fallback_role, on_cancel, on_saved):
        self.clear_window()
        self.root.title("Edit Profile - Movie Recommendation")

        main_container = ctk.CTkFrame(self.root, fg_color="#E5E7EB")
        main_container.pack(fill="both", expand=True)

        header_frame = ctk.CTkFrame(main_container, height=80, fg_color="#89B5F8", corner_radius=0)
        header_frame.pack(fill="x", side="top")
        header_frame.pack_propagate(False)
        ctk.CTkLabel(header_frame, text="Edit Profile", font=("Segoe UI", 20, "bold"), text_color="#1F2937").pack(side="left", padx=30)

        content_area = ctk.CTkFrame(main_container, fg_color="#C1D7F9", corner_radius=12)
        content_area.pack(fill="both", expand=True, padx=20, pady=15)

        edit_card = ctk.CTkFrame(
            content_area, width=500, height=460, fg_color="#FFFFFF",
            corner_radius=15, border_width=1, border_color="#E5E7EB"
        )
        edit_card.place(relx=0.5, rely=0.5, anchor="center")
        edit_card.pack_propagate(False)

        ctk.CTkLabel(edit_card, text="Update Account Details", font=("Segoe UI", 18, "bold"), text_color="#1F2937").pack(pady=(25, 15))

        ctk.CTkLabel(edit_card, text="Username:", font=("Segoe UI", 13, "bold"), text_color="#374151").pack(anchor="w", padx=60)
        username_entry = ctk.CTkEntry(edit_card, width=380, height=38, font=("Segoe UI", 13), corner_radius=8)
        username_entry.insert(0, self.current_username)
        username_entry.pack(pady=(5, 15))

        ctk.CTkLabel(edit_card, text="New Password (leave blank to keep current):", font=("Segoe UI", 13, "bold"), text_color="#374151").pack(anchor="w", padx=60)
        new_pass_entry = ctk.CTkEntry(edit_card, width=380, height=38, show="*", placeholder_text="Enter new password", font=("Segoe UI", 13), corner_radius=8)
        new_pass_entry.pack(pady=(5, 15))

        ctk.CTkLabel(edit_card, text="Confirm New Password:", font=("Segoe UI", 13, "bold"), text_color="#374151").pack(anchor="w", padx=60)
        confirm_pass_entry = ctk.CTkEntry(edit_card, width=380, height=38, show="*", placeholder_text="Confirm new password", font=("Segoe UI", 13), corner_radius=8)
        confirm_pass_entry.pack(pady=(5, 10))

        status_label = ctk.CTkLabel(edit_card, text="", font=("Segoe UI", 12, "bold"), text_color="#DC2626")
        status_label.pack(pady=5)

        def save_changes():
            old_user = self.current_username
            new_user = username_entry.get().strip().lower()
            new_pw = new_pass_entry.get().strip()
            confirm_pw = confirm_pass_entry.get().strip()

            if not new_user:
                status_label.configure(text="Username cannot be empty.", text_color="#DC2626")
                return

            if new_pw or confirm_pw:
                if new_pw != confirm_pw:
                    status_label.configure(text="Passwords do not match!", text_color="#DC2626")
                    return

            is_valid, error_msg = self.validate_credentials(new_user, new_pw, require_password=False)
            if not is_valid:
                status_label.configure(text=error_msg, text_color="#DC2626")
                return

            if new_user != old_user:
                if new_user in self.users:
                    status_label.configure(text="Username already taken!", text_color="#DC2626")
                    return
                user_record = self.users.pop(old_user, {"password": new_pw, "role": fallback_role})
                if new_pw:
                    user_record["password"] = new_pw
                self.users[new_user] = user_record
                if hasattr(self, "user_favorites") and old_user in self.user_favorites:
                    self.user_favorites[new_user] = self.user_favorites.pop(old_user)
            elif new_pw and old_user in self.users:
                self.users[old_user]["password"] = new_pw

            self.save_users(self.users)
            self.current_username = new_user
            on_saved(new_user)

        btn_frame = ctk.CTkFrame(edit_card, fg_color="transparent")
        btn_frame.pack(side="bottom", pady=25)

        ctk.CTkButton(
            btn_frame, text="Cancel", width=160, height=40,
            font=("Segoe UI", 13, "bold"), fg_color="#6B7280", hover_color="#4B5563",
            corner_radius=8, command=on_cancel
        ).pack(side="left", padx=10)

        ctk.CTkButton(
            btn_frame, text="Save Changes", width=160, height=40,
            font=("Segoe UI", 13, "bold"), fg_color="#16A34A", hover_color="#15803D",
            corner_radius=8, command=save_changes
        ).pack(side="left", padx=10)


if __name__ == "__main__":
    Movie()