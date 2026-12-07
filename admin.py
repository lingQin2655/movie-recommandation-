from tkinter import messagebox, filedialog
from PIL import Image
from Movie import Movies
import customtkinter
import customtkinter as ctk
import json
import os
import shutil
import uuid



class Admin(Movies):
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
                
    def show_admin_dashboard(self, username):
        self.current_username = username
        self.clear_window()
        self.logo_image(size=(90, 60))
        self.root.title("Admin Portal - Movie Management")

        # Main container filling the window
        main_container = ctk.CTkFrame(self.root, fg_color="#E5E7EB")
        main_container.pack(fill="both", expand=True)

        #top header frame with logo, search bar, and profile/logout buttons
        header_frame = ctk.CTkFrame(main_container, height=80, fg_color="#89B5F8", corner_radius=0)
        header_frame.pack(fill="x", side="top")
        header_frame.pack_propagate(False)

        # Logo on the left
        if hasattr(self, 'logo_img') and self.logo_img:
            logo_label = ctk.CTkLabel(header_frame, text="", image=self.logo_img)
            logo_label.pack(side="left", padx=30)
        else:
            logo_box = ctk.CTkFrame(header_frame, width=110, height=45, fg_color="#E5E7EB", corner_radius=8)
            logo_box.pack(side="left", padx=30)
            ctk.CTkLabel(logo_box, text="logo", font=("Segoe UI", 14, "bold"), text_color="#374151").place(relx=0.5, rely=0.5, anchor="center")

        # Search bar in the center
        search_entry = ctk.CTkEntry(
            header_frame,
            width=380,
            height=40,
            placeholder_text="search movies or genre...",
            corner_radius=8,
            font=("Segoe UI", 13)
        )
        search_entry.pack(side="left", padx=60)

        # Right side: Logout and Profile icon
        logout_btn = ctk.CTkButton(
            header_frame, text="Logout", width=80, height=38, 
            font=("Segoe UI", 12, "bold"), fg_color="#DC2626", hover_color="#B91C1C", 
            corner_radius=8, command=self.show_login_screen
        )
        logout_btn.pack(side="right", padx=25)


        profile_icon_btn = ctk.CTkButton(
            header_frame, 
            text="👤", 
            width=45, 
            height=38, 
            font=("Segoe UI", 16), 
            fg_color="#F3F4F6", 
            text_color="#1F2937", 
            hover_color="#E5E7EB", 
            corner_radius=8,
            command=lambda: messagebox.showinfo("Profile", f"Logged in as: {self.current_username}\nRole: Admin")
        )
        profile_icon_btn.pack(side="right", padx=5)

        portal_label = ctk.CTkLabel(header_frame, text="Admin portal", font=("Segoe UI", 13, "bold"), text_color="#F0F2F5")
        portal_label.pack(side="right", padx=15)

        # --- 2. SCROLLABLE CONTENT AREA ---
        scroll_content = ctk.CTkScrollableFrame(main_container, fg_color="#C1D7F9", width=1140, height=730)
        scroll_content.pack(fill="both", expand=True, padx=20, pady=15)

        # --- 3. BANNER SECTION ---
        rec_title = ctk.CTkLabel(scroll_content, text="Today recommendation:", font=("Segoe UI", 16, "bold"), text_color="#1F2937")
        rec_title.pack(anchor="w", padx=10, pady=(10, 8))

        banner_card = ctk.CTkFrame(
            scroll_content, 
            width=1100, height=220, 
            fg_color="#FDFDFD", 
            corner_radius=15, 
            border_width=1, border_color="#E5E7EB")
        banner_card.pack(padx=10, pady=5)
        banner_card.pack_propagate(False)

        # Display selected banner movie
        banner_title = self.load_banner()
        banner_movie = self.movies.get(banner_title, {})
        banner_path = banner_movie.get("banner", "")

        if banner_path and os.path.isfile(banner_path):
            try:
                raw_img = Image.open(banner_path)

                self.admin_banner_image = ctk.CTkImage(
                    light_image=raw_img,
                    dark_image=raw_img,
                    size=(1096, 216)
                )

                ctk.CTkLabel(
                    banner_card,
                    image=self.admin_banner_image,
                    text=""
                ).pack(expand=True, fill="both")

            except Exception:
                ctk.CTkLabel(
                    banner_card,
                    text="Banner image unavailable",
                    font=("Segoe UI", 20, "bold")
                ).place(relx=0.5, rely=0.5, anchor="center")
        else:
            ctk.CTkLabel(
                banner_card,
                text="No banner selected",
                font=("Segoe UI", 20, "bold")
            ).place(relx=0.5, rely=0.5, anchor="center")

        grid_label = ctk.CTkLabel(
            scroll_content,
            text="Movie Catalog",
            font=("Segoe UI", 16, "bold"),
            text_color="#1F2937"
        )
        grid_label.pack(anchor="w", padx=10, pady=(15, 5))

        #Admin movie management buttons
        button_frame = ctk.CTkFrame(scroll_content, fg_color="transparent")
        button_frame.pack(pady=20)

        ctk.CTkButton(
            button_frame,
            text="Add New Movie",
            width = 200,
            height = 45,
            command = self.show_add_movie_screen
        ).pack(side = "left", padx = 15)

        ctk.CTkButton(
            button_frame,
            text = "Manage Movies",
            width = 200, 
            height = 45,
            fg_color = "#2563EB",
            hover_color = "#1D4ED8",
            command = self.show_admin_movie_list
        ).pack(side = "left", padx = 15)

        ctk.CTkButton(
            button_frame,
            text = "Change Banner",
            width = 200,
            height = 45,
            command = self.show_manage_banner
        ).pack(side = "left", padx=15)

        grid_frame = ctk.CTkFrame(
            scroll_content,
            fg_color="transparent"
        )
        grid_frame.pack(fill="x", padx=10, pady=5)

        ctk.CTkButton(
            button_frame,
            text="Movie Report",
            width=200,
            height=45,
            command=self.show_movie_report
        ).pack(side="left", padx=15)
        
        movie_list = list(self.movies.items())

        # --- 4. MOVIES LIST SECTION ---

        # Keep poster image references
        self.movie_poster_images = []

        # Display all movies initially
        self.display_movie_list(grid_frame, movie_list)

        # Search movies when user types
        search_entry.bind(
            "<KeyRelease>",
            lambda event: self.search_movies(search_entry, grid_frame)
        )

    def display_movie_list(self, grid_frame, movie_list):
        # Clear existing movie cards
        for widget in grid_frame.winfo_children():
            widget.destroy()

        # Keep poster image references
        self.movie_poster_images = []

        if not movie_list:
            ctk.CTkLabel(
                grid_frame,
                text="No movies found.",
                font=("Segoe UI", 13),
                text_color="#6B7280"
            ).pack(pady=20)
            return

        for row_idx in range((len(movie_list) + 2) // 3):
            row_box = ctk.CTkFrame(
                grid_frame,
                fg_color="transparent"
            )
            row_box.pack(fill="x", pady=10)

            for col_idx in range(3):
                item_index = row_idx * 3 + col_idx

                if item_index < len(movie_list):
                    m_title, m_data = movie_list[item_index]

                    card_item = ctk.CTkFrame(
                        row_box,
                        width=350,
                        height=240,
                        fg_color="#FFFFFF",
                        corner_radius=12,
                        border_width=1,
                        border_color="#E5E7EB"
                    )
                    card_item.pack(
                        side="left",
                        padx=12,
                        expand=True
                    )
                    card_item.pack_propagate(False)

                    # Movie Poster
                    poster_path = m_data.get("poster", "")

                    if poster_path and os.path.exists(poster_path):
                        try:
                            poster_image = Image.open(poster_path)

                            poster_ctk_image = ctk.CTkImage(
                                light_image=poster_image,
                                dark_image=poster_image,
                                size=(110, 145)
                            )

                            self.movie_poster_images.append(poster_ctk_image)

                            ctk.CTkLabel(
                                card_item,
                                text="",
                                image=poster_ctk_image
                            ).pack(pady=12)

                        except Exception:
                            img_box = ctk.CTkFrame(
                                card_item,
                                width=110,
                                height=145,
                                fg_color="#E5E7EB",
                                corner_radius=8
                            )
                            img_box.pack(pady=12)

                            ctk.CTkLabel(
                                img_box,
                                text="Poster unavailable",
                                font=("Segoe UI", 13, "italic"),
                                text_color="#6B7280"
                            ).place(
                                relx=0.5,
                                rely=0.5,
                                anchor="center"
                            )

                    else:
                        img_box = ctk.CTkFrame(
                            card_item,
                            width=110,
                            height=145,
                            fg_color="#E5E7EB",
                            corner_radius=8
                        )
                        img_box.pack(pady=12)

                        ctk.CTkLabel(
                            img_box,
                            text="movie image",
                            font=("Segoe UI", 13, "italic"),
                            text_color="#6B7280"
                        ).place(
                            relx=0.5,
                            rely=0.5,
                            anchor="center"
                        )

                    # Movie Title
                    ctk.CTkLabel(
                        card_item,
                        text=m_title,
                        font=("Segoe UI", 13, "bold"),
                        text_color="#111827"
                    ).pack(anchor="w", padx=20)

                    # Genre and Year
                    m_info = (
                        f"{m_data.get('genre', 'N/A')} | "
                        f"{m_data.get('year', 'N/A')}"
                    )

                    ctk.CTkLabel(
                        card_item,
                        text=m_info,
                        font=("Segoe UI", 11),
                        text_color="#6B7280"
                    ).pack(anchor="w", padx=20)

                    # Make movie card clickable
                    self.bind_click_recursive(
                        card_item,
                        lambda event, mov=m_title: self.show_admin_movie_detail(mov)
                    )

    def search_movies(self, search_entry, grid_frame):
        query = search_entry.get().strip().lower()

        filtered_movies = [
            (title, data)
            for title, data in self.movies.items()
            if query in title.lower()
            or query in data.get("genre", "").lower()
        ]

        self.display_movie_list(grid_frame, filtered_movies)
          
    #---------------- admin main functionalities -----------------  
    def show_add_movie_screen(self):
        self.clear_window()
        self.root.title("Admin - Add Movie")

        card = ctk.CTkFrame(
            self.root,
            width=600,
            height = 800,
            corner_radius=20,
            fg_color="#FFFFFF"
        )
        card.place(relx=0.5, rely=0.5, anchor="center")

        # Page Title
        ctk.CTkLabel(
            card,
            text="Add New Movie",
            font=("Segoe UI", 24, "bold")
        ).place(relx=0.5, y=40, anchor="center")

        # Movie Title
        ctk.CTkLabel(
            card,
            text="Movie Title",
            font=("Segoe UI", 13, "bold")
        ).place(x=50, y=90)

        self.movie_title_entry = ctk.CTkEntry(
            card,
            width=500,
            height=40,
            placeholder_text="Enter movie title"
        )
        self.movie_title_entry.place(x=50, y=120)

        # Genre
        ctk.CTkLabel(
            card,
            text="Genre",
            font=("Segoe UI", 13, "bold")
        ).place(x=50, y=175)

        self.movie_genre_entry = ctk.CTkEntry(
            card,
            width=500,
            height=40,
            placeholder_text="Enter movie genre"
        )
        self.movie_genre_entry.place(x=50, y=205)

        # Release Year
        ctk.CTkLabel(
            card,
            text="Year",
            font=("Segoe UI", 13, "bold")
        ).place(x=50, y=260)

        self.movie_year_entry = ctk.CTkEntry(
            card,
            width=500,
            height=40,
            placeholder_text="Enter release year"
        )
        self.movie_year_entry.place(x=50, y=290)

        # Description
        ctk.CTkLabel(
            card,
            text="Description",
            font=("Segoe UI", 13, "bold")
        ).place(x=50, y=345)

        self.movie_desc_entry = ctk.CTkTextbox(
            card,
            width=500,
            height=100
        )
        self.movie_desc_entry.place(x=50, y=375)

        # Movie Poster
        ctk.CTkLabel(
            card,
            text="Movie Poster",
            font=("Segoe UI", 13, "bold")
        ).place(x=50, y=495)

        self.poster_path = None
        self.banner_path = None

        self.poster_label = ctk.CTkLabel(
            card,
            text="No poster selected",
            width=200,
            height=65,
            fg_color="#E5E7EB",
            corner_radius=10
        )
        self.poster_label.place(x=50, y=525)

        # Choose Poster Button
        ctk.CTkButton(
            card,
            text="Choose Poster",
            width=180,
            height=40,
            command=self.select_poster
        ).place(x=300, y=537)

        # Banner Image
        ctk.CTkLabel(
            card,
            text="Banner Image",
            font=("Segoe UI", 13, "bold")
        ).place(x=50, y=595)

        self.banner_label = ctk.CTkLabel(
            card,
            text="No banner selected",
            width=200,
            height=40,
            fg_color="#E5E7EB",
            corner_radius=10
        )
        self.banner_label.place(x=50, y=625)

        # Choose Banner Button
        ctk.CTkButton(
            card,
            text="Choose Banner",
            width=180,
            height=40,
            command=self.select_banner
        ).place(x=300, y=625)

        # Add Movie Button
        ctk.CTkButton(
            card,
            text="Add Movie",
            width=500,
            height=40,
            fg_color="#2563EB",
            command=self.save_new_movie
        ).place(x=50, y=700)

        # Back to Dashboard Button
        ctk.CTkButton(
            card,
            text="Back to Dashboard",
            width=500,
            height=35,
            fg_color="#6B7280",
            command=lambda: self.show_admin_dashboard(self.current_username)
        ).place(x=50, y=750)

    def save_new_movie(self):
        # Get movie details
        title = self.movie_title_entry.get().strip()
        genre = self.movie_genre_entry.get().strip()
        year = self.movie_year_entry.get().strip()
        desc = self.movie_desc_entry.get("1.0", "end").strip()

        # Check required fields
        if not title or not genre or not year or not desc:
            messagebox.showerror("Error", "All fields are required!")
            return

        # Check year validation
        if not year.isdigit():
            messagebox.showerror(
                "Invalid Year",
                "Year must contain numbers only."
            )
            return

        year_number = int(year)

        if year_number < 1888 or year_number > 2026:
            messagebox.showerror(
                "Invalid Year",
                "Please enter a valid movie year (1888-2026)."
            )
            return

        # Check duplicate movie title
        if title in self.movies:
            messagebox.showerror(
                "Error",
                "Movie already exists in the catalog."
            )
            return

        # Check poster selection
        if not self.poster_path or not os.path.isfile(self.poster_path):
            messagebox.showerror(
                "Error",
                "Please select a valid movie poster."
            )
            return

        if not self.banner_path or not os.path.isfile(self.banner_path):
            messagebox.showerror(
                "Error",
                "Please select a valid banner image."
            )
            return

        # Create movie_posters folder
        os.makedirs("movie_posters", exist_ok=True)

        # Get poster extension
        extension = os.path.splitext(self.poster_path)[1].lower()

        # Clean movie title for filename
        safe_title = "".join(
            char for char in title
            if char not in '<>:"/\\|?*'
        ).strip().rstrip(".")

        if not safe_title:
            messagebox.showerror(
                "Error",
                "Movie title cannot be used as a poster filename."
            )
            return

        # Use movie title as poster filename
        poster_filename = f"{safe_title}{extension}"
        poster_dest = os.path.join("movie_posters", poster_filename)

        banner_extension = os.path.splitext(self.banner_path)[1].lower()
        banner_filename = f"{safe_title}_banner{banner_extension}"
        banner_dest = os.path.join("movie_posters", banner_filename)

        # Avoid overwriting an existing poster or banner
        if os.path.exists(poster_dest) or os.path.exists(banner_dest):
            messagebox.showerror(
                "Error",
                "A poster or banner with this filename already exists. Please use another movie title."
            )
            return

        # Copy poster into project folder
        try:
            shutil.copy2(self.poster_path, poster_dest)
            shutil.copy2(self.banner_path, banner_dest)

            # Save movie details
            self.movies[title] = {
                "year": year,
                "genre": genre,
                "description": desc,
                "poster": poster_dest,
                "banner": banner_dest
            }

            self.save_movies(self.movies)

        except Exception as e:
            if os.path.exists(poster_dest):
                os.remove(poster_dest)

            if os.path.exists(banner_dest):
                os.remove(banner_dest)

            self.movies.pop(title, None)

            messagebox.showerror(
                "Error",
                f"Unable to save movie:\n{e}"
            )
            return

        messagebox.showinfo(
            "Success",
            f"Movie '{title}' added successfully!"
        )

        self.show_admin_movie_list()

    def select_poster(self):
        #select poster image for the movie from user's local files
        file_path = filedialog.askopenfilename(
            title="Select Movie Poster",
            filetypes=[("Image Files", "*.png *.jpg *.jpeg")
            ]
        )

        if file_path:
            self.poster_path = file_path

            self.poster_label.configure(
                text=os.path.basename(file_path)
            )

    def select_banner(self):
        #select banner image for the movie from user's local files
        file_path = filedialog.askopenfilename(
            title="Select Banner Image",
            filetypes=[
                ("Image Files", "*.png *.jpg *.jpeg")
            ]
        )

        if file_path:
            self.banner_path = file_path

            self.banner_label.configure(
                text=os.path.basename(file_path)
            )
    
    def show_admin_movie_list(self):
        ##Admin catalog view to delete movies
        self.clear_window()
        self.root.title("Admin - Manage Movies")

        #card frame design
        card = ctk.CTkFrame(
            self.root, width=750, height=650, 
            corner_radius=20, 
            fg_color="#FFFFFF", 
            border_width=1, border_color="#E1E4E8")
        card.place(relx=0.5, rely=0.5, anchor="center")

        #section title
        ctk.CTkLabel(
            card, 
            text="Movie Catalog Management", 
            font=("Segoe UI", 22, "bold"), 
            text_color="#1A1A1A"
        ).place(relx=0.5, y=40, anchor="center")

        #movie list frame with scrollable functionality
        scroll_frame = ctk.CTkScrollableFrame(card, width=670, height=430, fg_color="#F9FAFB")
        scroll_frame.place(relx=0.5, y=90, anchor="n")

        if not self.movies:
            ctk.CTkLabel(
                scroll_frame, 
                text="No movies available.", 
                font=("Segoe UI", 14), 
                text_color="#6E7781").pack(pady=30)
        else:
            # Display each movie with delete button
            for title, data in self.movies.items():
                row = ctk.CTkFrame(
                    scroll_frame, 
                    fg_color="#FFFFFF", 
                    corner_radius=10, 
                    border_width=1, border_color="#E5E7EB")
                row.pack(fill="x", pady=5, padx=5)

                # Movie info label
                info_text = f"🎬 {title} ({data.get('year', 'N/A')}) - Genre: {data.get('genre', 'N/A')}"
                ctk.CTkLabel(
                    row, 
                    text=info_text, 
                    font=("Segoe UI", 13, "bold"), 
                    text_color="#111827").pack(side="left", padx=15, pady=12)

                # Admin delete button
                del_btn = ctk.CTkButton(
                    row, 
                    text="Delete", 
                    width=80, 
                    height=30, 
                    fg_color="#DC2626", hover_color="#B91C1C", 
                    font=("Segoe UI", 11, "bold"), 
                    command=lambda t=title: self.delete_movie(t))
                del_btn.pack(side="right", padx=15, pady=12)

        ctk.CTkButton(
            card, 
            text="Back to Dashboard", 
            width=200, height=40, 
            fg_color="#6B7280", hover_color="#4B5563", 
            font=("Segoe UI", 13, "bold"), 
            command=lambda: self.show_admin_dashboard(self.current_username)
        ).place(relx=0.5, y=580, anchor="center")

    def show_admin_movie_detail(self, title):
        #Admin view to show detailed information about a specific movie
        self.clear_window()

        movie_data = self.movies.get(title)
        if not movie_data:
            messagebox.showerror("Error", "Movie not found.")
            self.show_admin_dashboard(self.current_username)
            return

        self.root.title(f"{title} - Movie Details")

        # Main container for the movie detail view
        main_container = ctk.CTkFrame(self.root, fg_color="#E5E7EB")
        main_container.pack(fill="both", expand=True)

        header_frame = ctk.CTkFrame(
            main_container, height=80,
            fg_color="#89B5F8", corner_radius=0
        )
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)

        ctk.CTkButton(
            header_frame,
            text="← Back to Dashboard",
            width=160,
            height=38,
            command=lambda: self.show_admin_dashboard(self.current_username)
        ).pack(side="left", padx=30)

        # Showing movies title in the header 
        ctk.CTkLabel(
            header_frame,
            text=f"Movie Details: {title}",
            font=("Segoe UI", 18, "bold"),
            text_color="#1F2937"
        ).pack(side="left", padx=20)

        intro_scroll = ctk.CTkScrollableFrame(
            main_container,
            fg_color="#C1D7F9"
        )
        intro_scroll.pack(fill="both", expand=True, padx=20, pady=15)

        detail_card = ctk.CTkFrame(
            intro_scroll,
            width=850,
            fg_color="#FFFFFF",
            corner_radius=15,
            border_width=1,
            border_color="#E5E7EB"
        )
        detail_card.pack(padx=20, pady=20, expand=True)

        img_box = ctk.CTkFrame(
            detail_card,
            width=770,
            height=240,
            fg_color="#E5E7EB",
            corner_radius=10
        )
        img_box.pack(pady=20)
        img_box.pack_propagate(False)

        poster_path = movie_data.get("poster", "")

        #display poster image
        if poster_path and os.path.isfile(poster_path):
            try:
                poster_image = Image.open(poster_path)
                self.detail_poster_img = ctk.CTkImage(
                    light_image=poster_image,
                    dark_image=poster_image,
                    size=(150, 210)
                )
                ctk.CTkLabel(
                    img_box,
                    text="",
                    image=self.detail_poster_img
                ).place(relx=0.5, rely=0.5, anchor="center")
            except Exception:
                ctk.CTkLabel(
                    img_box,
                    text="Poster unavailable"
                ).place(relx=0.5, rely=0.5, anchor="center")
        else:
            ctk.CTkLabel(
                img_box,
                text="Poster unavailable"
            ).place(relx=0.5, rely=0.5, anchor="center")

        # ---- Movie Information Section ----
        info_frame = ctk.CTkFrame(
            detail_card,
            fg_color="transparent"
        )
        info_frame.pack(fill="x", padx=40, pady=10)

        ctk.CTkLabel(
            info_frame,
            text=title,
            font=("Segoe UI", 24, "bold"),
            text_color="#111827"
        ).pack(anchor="w", pady=(0, 10))

        ctk.CTkLabel(
            info_frame,
            text=f"Genre Type: {movie_data.get('genre', 'N/A').capitalize()}   |   Release Year: {movie_data.get('year', 'N/A')}",
            font=("Segoe UI", 13, "bold"),
            text_color="#4B5563"
        ).pack(anchor="w", pady=(0, 10))

        ctk.CTkLabel(
            info_frame,
            text="Description",
            font=("Segoe UI", 15, "bold"),
            text_color="#1F2937"
        ).pack(anchor="w", pady=(15, 5))

        ctk.CTkLabel(
            info_frame,
            text=movie_data.get("description", "No description available."),
            font=("Segoe UI", 13),
            text_color="#4B5563",
            wraplength=750,
            justify="left"
        ).pack(anchor="w")

        # admin functionality buttons for editing the movie
        ctk.CTkButton(
            info_frame,
            text="Edit Movie",
            width=180,
            height=42,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            command=lambda: self.show_edit_movie_screen(title)
        ).pack(anchor="e", pady=25)
    
    def show_edit_movie_screen(self, title):
        # Admin view to edit an existing movie's details
        if title not in self.movies:
            messagebox.showerror("Error", "Movie not found.")
            self.show_admin_dashboard(self.current_username)
            return

        self.editing_movie_title = title
        movie_data = self.movies[title]
        poster_name = os.path.basename(movie_data.get("poster", ""))
        banner_name = os.path.basename(movie_data.get("banner", ""))

        self.clear_window()
        self.root.title("Admin - Edit Movie")

        card = ctk.CTkFrame(
            self.root,
            width=650,
            height=780,
            corner_radius=20,
            fg_color="#FFFFFF"
        )
        card.place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(
            card,
            text="Edit Movie",
            font=("Segoe UI", 24, "bold")
        ).place(relx=0.5, y=35, anchor="center")

        # Edit Movie Title
        ctk.CTkLabel(
            card, text="Movie Title",
            font=("Segoe UI", 13, "bold")
        ).place(x=50, y=80)

        self.edit_title_entry = ctk.CTkEntry(
            card, width=550, height=38
        )
        self.edit_title_entry.place(x=50, y=108)
        self.edit_title_entry.insert(0, title)

        # Edit Genre
        ctk.CTkLabel(
            card, text="Genre",
            font=("Segoe UI", 13, "bold")
        ).place(x=50, y=155)

        self.edit_genre_entry = ctk.CTkEntry(
            card, width=550, height=38
        )
        self.edit_genre_entry.place(x=50, y=183)
        self.edit_genre_entry.insert(
            0, movie_data.get("genre", "")
        )

        # Edit Year
        ctk.CTkLabel(
            card, text="Year",
            font=("Segoe UI", 13, "bold")
        ).place(x=50, y=230)

        self.edit_year_entry = ctk.CTkEntry(
            card, width=550, height=38
        )
        self.edit_year_entry.place(x=50, y=258)
        self.edit_year_entry.insert(
            0, movie_data.get("year", "")
        )

        # Edit Description
        ctk.CTkLabel(
            card, text="Description",
            font=("Segoe UI", 13, "bold")
        ).place(x=50, y=305)

        self.edit_desc_entry = ctk.CTkTextbox(
            card, width=550, height=110
        )
        self.edit_desc_entry.place(x=50, y=333)
        self.edit_desc_entry.insert(
            "1.0", movie_data.get("description", "")
        )

        # Edit Poster Image
        ctk.CTkLabel(
            card, text="Movie Poster",
            font=("Segoe UI", 13, "bold")
        ).place(x=50, y=465)

        self.edit_poster_path = None
        self.edit_banner_path = None

        self.edit_poster_label = ctk.CTkLabel(
            card,
            text=f"Current Poster: {poster_name or 'No poster'}",
            width=300,
            height=35,
            fg_color="#E5E7EB",
            corner_radius=8
        )
        self.edit_poster_label.place(x=50, y=493)

        ctk.CTkButton(
            card,
            text="Choose New Poster",
            width=180,
            command=self.select_edit_poster
        ).place(x=380, y=493)

        # Edit Banner Image
        ctk.CTkLabel(
            card, text="Banner Image",
            font=("Segoe UI", 13, "bold")
        ).place(x=50, y=545)

        self.edit_banner_label = ctk.CTkLabel(
            card,
            text=f"Current Banner: {banner_name or 'No banner'}",
            width=300,
            height=35,
            fg_color="#E5E7EB",
            corner_radius=8
        )
        self.edit_banner_label.place(x=50, y=573)

        ctk.CTkButton(
            card,
            text="Choose New Banner",
            width=180,
            command=self.select_edit_banner
        ).place(x=380, y=573)

        # Save Changes
        ctk.CTkButton(
            card,
            text="Save Changes",
            width=550,
            height=42,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            command=self.save_edited_movie
        ).place(x=50, y=650)

        # Back to Movie Details
        ctk.CTkButton(
            card,
            text="Cancel",
            width=550,
            height=38,
            fg_color="#6B7280",
            command=lambda: self.show_admin_movie_detail(
                self.editing_movie_title
            )
        ).place(x=50, y=705)

    def select_edit_poster(self):
        # select new poster image for the movie from user's local files
        file_path = filedialog.askopenfilename(
            title="Select New Movie Poster",
            filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
        )

        if file_path:
            self.edit_poster_path = file_path
            self.edit_poster_label.configure(
                text=os.path.basename(file_path)
            )

    def select_edit_banner(self):
        # select new banner image for the movie from user's local files
        file_path = filedialog.askopenfilename(
            title="Select New Banner Image",
            filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
        )

        if file_path:
            self.edit_banner_path = file_path
            self.edit_banner_label.configure(
                text=os.path.basename(file_path)
            )
    
    def save_edited_movie(self):
        # Save the edited movie details after validation and file handling
        old_title = self.editing_movie_title

        new_title = self.edit_title_entry.get().strip()
        genre = self.edit_genre_entry.get().strip()
        year = self.edit_year_entry.get().strip()
        description = self.edit_desc_entry.get("1.0", "end").strip()

        if not new_title or not genre or not year or not description:
            messagebox.showerror("Error", "All fields are required!")
            return

        if not year.isdigit():
            messagebox.showerror("Error", "Year must contain numbers only.")
            return

        if new_title != old_title and new_title in self.movies:
            messagebox.showerror("Error", "Another movie already uses this title.")
            return

        # Keep original data for rollback
        old_data = self.movies[old_title].copy()
        movie_data = old_data.copy()

        old_poster = old_data.get("poster", "")
        old_banner = old_data.get("banner", "")

        new_poster = old_poster
        new_banner = old_banner
        created_files = []

        # Create movie_posters folder if it doesn't exist
        try:
            os.makedirs("movie_posters", exist_ok=True)

            if self.edit_poster_path:
                ext = os.path.splitext(self.edit_poster_path)[1].lower()
                new_poster = os.path.join(
                    "movie_posters", f"{uuid.uuid4().hex}_poster{ext}"
                )
                shutil.copy2(self.edit_poster_path, new_poster)
                created_files.append(new_poster)

            if self.edit_banner_path:
                ext = os.path.splitext(self.edit_banner_path)[1].lower()
                new_banner = os.path.join(
                    "movie_posters", f"{uuid.uuid4().hex}_banner{ext}"
                )
                shutil.copy2(self.edit_banner_path, new_banner)
                created_files.append(new_banner)

            movie_data.update({
                "year": year,
                "genre": genre,
                "description": description,
                "poster": new_poster,
                "banner": new_banner
            })

            # Update movie title key
            del self.movies[old_title]
            self.movies[new_title] = movie_data

            self.save_movies(self.movies)

            # Update selected banner title if necessary
            if self.load_banner() == old_title:
                with open("banner_db.json", "w", encoding="utf-8") as file:
                    json.dump(
                        {"banner_movie": new_title},
                        file,
                        indent=4
                    )

        except Exception as e:
            # Restore original movie data
            self.movies.pop(new_title, None)
            self.movies[old_title] = old_data

            for path in created_files:
                if os.path.exists(path):
                    os.remove(path)

            self.save_movies(self.movies)

            messagebox.showerror(
                "Error",
                f"Unable to update movie:\n{e}"
            )
            return

        # Remove old images only when they have been replaced
        for old_path, new_path in (
            (old_poster, new_poster),
            (old_banner, new_banner)
        ):
            if old_path and old_path != new_path and os.path.isfile(old_path):
                try:
                    os.remove(old_path)
                except OSError:
                    pass

        messagebox.showinfo(
            "Success",
            f"Movie '{new_title}' updated successfully!"
        )

        self.show_admin_movie_detail(new_title)
    
    def delete_movie(self, title):
        if title not in self.movies:
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete '{title}'?"
        )

        if confirm:
            #Get poster path 
            poster_path = self.movies[title].get("poster")
            banner_path = self.movies[title].get("banner")

            # Check whether the deleted movie is currently used as Banner
            if self.load_banner() == title:
                with open("banner_db.json", "w", encoding="utf-8") as file:
                    json.dump({"banner_movie": ""}, file, indent=4)

            #Delete movie details
            del self.movies[title]
            self.save_movies(self.movies)

            for image_path in (poster_path, banner_path):
                if image_path and os.path.exists(image_path):
                    try:
                        os.remove(image_path)
                    except Exception as e:
                        messagebox.showwarning(
                            "Warning",
                            f"Movie deleted but failed to remove image:\n{e}"
                        )

            messagebox.showinfo(
                "Deleted",
                f"Movie '{title}' has been deleted."
            )
            self.show_admin_movie_list()

    def bind_click_recursive(self, widget, callback):
        # Bind a click event to a widget and all its child widgets recursively
        widget.bind("<Button-1>", callback)

        for child in widget.winfo_children():
            self.bind_click_recursive(child, callback)

    def load_banner (self):
        # Load the current banner movie title from the banner_db.json file
        if os.path.exists("banner_db.json"):
            with open  ("banner_db.json", "r", encoding = "utf-8") as file:
                data = json.load(file)
                return data.get("banner_movie", "")

        return ""

    def show_manage_banner(self):
        # Admin view to manage the banner movie selection
        self.clear_window()
        self.root.title("Admin - Manage Banner")

        card = ctk.CTkFrame(
            self.root,
            width=600,
            height=400,
            corner_radius=20,
            fg_color="#FFFFFF"
        )
        card.place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(
            card,
            text="Manage Banner",
            font=("Segoe UI", 24, "bold")
        ).place(relx=0.5, y=50, anchor="center")

        if not self.movies:
            ctk.CTkLabel(
                card,
                text="No movies available. Please add a movie first."
            ).place(relx=0.5, y=150, anchor="center")
        else:
            current_banner = self.load_banner()

            movie_options = list(self.movies.keys())

            # Determine the selected movie for the banner option menu
            selected_movie = (
                current_banner
                if current_banner in movie_options
                else movie_options[0]
            )

            self.banner_option = ctk.CTkOptionMenu(
                card,
                values=movie_options,
                width=350
            )
            self.banner_option.set(selected_movie)
            self.banner_option.place(relx=0.5, y=160, anchor="center")

            ctk.CTkButton(
                card,
                text="Save Banner",
                width=200,
                height=40,
                command=lambda: self.save_banner(
                    self.banner_option.get()
                )
            ).place(relx=0.5, y=230, anchor="center")

        ctk.CTkButton(
            card,
            text="Back to Dashboard",
            width=200,
            height=40,
            fg_color="#6B7280",
            command=lambda: self.show_admin_dashboard(self.current_username)
        ).place(relx=0.5, y=320, anchor="center")

    def save_banner(self, title):
        # Save the selected banner movie title to the banner_db.json file
        banner_data = {
            "banner_movie": title
        }

        with open("banner_db.json", "w", encoding="utf-8") as file:
            json.dump(banner_data, file, indent=4)

        messagebox.showinfo(
            "Success",
            f"Banner changed to '{title}'!"
        )

        self.show_admin_dashboard(self.current_username)

    def show_movie_report(self):
        # Admin view to display a report of movies sorted by average rating
        self.clear_window()
        self.root.title("Admin - Movie Report")

        card = ctk.CTkFrame(
            self.root,
            width=900,
            height=650,
            corner_radius=20,
            fg_color="#FFFFFF"
        )
        card.place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(
            card,
            text="Movie Report",
            font=("Segoe UI", 24, "bold")
        ).pack(pady=20)

        # Sort movies by average rating
        sorted_movies = sorted(
            self.movies.items(),
            key=lambda item: item[1].get("rating", 0),
            reverse=True
        )

        # Report headings
        header = ctk.CTkFrame(card, fg_color="#E5E7EB")
        header.pack(fill="x", padx=30, pady=5)

        ctk.CTkLabel(
            header, text="Movie Title", width=300,
            font=("Segoe UI", 13, "bold")
        ).pack(side="left", padx=10, pady=10)

        ctk.CTkLabel(
            header, text="Average Rating", width=180,
            font=("Segoe UI", 13, "bold")
        ).pack(side="left", padx=10)

        ctk.CTkLabel(
            header, text="Total Votes", width=150,
            font=("Segoe UI", 13, "bold")
        ).pack(side="left", padx=10)

        # Movie report rows
        for title, data in sorted_movies:
            row = ctk.CTkFrame(card, fg_color="#F9FAFB")
            row.pack(fill="x", padx=30, pady=3)

            ctk.CTkLabel(
                row, text=title, width=300
            ).pack(side="left", padx=10, pady=10)

            ctk.CTkLabel(
                row, text=str(data.get("rating", 0)), width=180
            ).pack(side="left", padx=10)

            ctk.CTkLabel(
                row, text=str(data.get("total_votes", 0)), width=150
            ).pack(side="left", padx=10)

        # Back button
        ctk.CTkButton(
            card,
            text="Back to Dashboard",
            width=200,
            height=40,
            fg_color="#6B7280",
            command=lambda: self.show_admin_dashboard(self.current_username)
        ).pack(pady=25)

