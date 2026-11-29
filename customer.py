import customtkinter as ctk
from PIL import Image
import os
from Movie import Movies


class Customer(Movies):
    """Customer portal inheriting shared functionality from Movie."""

    def __init__(self, root=None, username=None, start_loop=False):
        super().__init__(root=root, username=username, start_loop=start_loop)

    def show_customer_dashboard(self):
        self.clear_window()
        self.root.title("Customer Portal - Movie Recommendation")

        main_container = ctk.CTkFrame(self.root, fg_color="#E5E7EB")
        main_container.pack(fill="both", expand=True)

        self.build_header(
            main_container,
            role_label="Customer portal",
            on_profile=self.show_profile,
            extra_right_buttons=[
                {
                    "text": "♡",
                    "font": ("Segoe UI", 18),
                    "command": self.show_favourite_heart,
                }
            ],
        )

        scroll_content = ctk.CTkScrollableFrame(
            main_container, fg_color="#C1D7F9", width=1140, height=730
        )
        scroll_content.pack(fill="both", expand=True, padx=20, pady=15)

        self.build_recommendation_banner(scroll_content)
        self.build_genre_bar(scroll_content)
        self.build_catalog_section(scroll_content, on_movie_select=self.show_movie_introduction)

    def show_profile(self):
        self.render_profile_card(
            page_title="Customer Profile",
            on_back=self.show_customer_dashboard,
            on_edit=self.show_edit_profile,
        )

    def show_edit_profile(self):
        self.render_edit_profile_card(
            fallback_role="customer",
            on_cancel=self.show_profile,
            on_saved=lambda _new_user: self.show_profile(),
        )

    def show_movie_introduction(self, movie_data):
        self.clear_window()
        self.root.title(f"{movie_data['title']} - Movie Introduction")

        main_container = ctk.CTkFrame(self.root, fg_color="#E5E7EB")
        main_container.pack(fill="both", expand=True)

        header_frame = ctk.CTkFrame(main_container, height=80, fg_color="#89B5F8", corner_radius=0)
        header_frame.pack(fill="x", side="top")
        header_frame.pack_propagate(False)

        ctk.CTkButton(
            header_frame,
            text="← Back to Main Page",
            width=160,
            height=38,
            font=("Segoe UI", 13, "bold"),
            fg_color="#3E75E3",
            hover_color="#2563EB",
            corner_radius=8,
            command=self.show_customer_dashboard,
        ).pack(side="left", padx=30)

        ctk.CTkLabel(
            header_frame,
            text=f"Movie Details: {movie_data['title']}",
            font=("Segoe UI", 18, "bold"),
            text_color="#1F2937",
        ).pack(side="left", padx=20)

        intro_scroll = ctk.CTkScrollableFrame(
            main_container, fg_color="#C1D7F9", width=1140, height=730
        )
        intro_scroll.pack(fill="both", expand=True, padx=20, pady=15)

        detail_card = ctk.CTkFrame(
            intro_scroll,
            width=850,
            fg_color="#FFFFFF",
            corner_radius=15,
            border_width=1,
            border_color="#E5E7EB",
        )
        detail_card.pack(padx=20, pady=20, expand=True)

        img_box = ctk.CTkFrame(detail_card, width=770, height=240, fg_color="#E5E7EB", corner_radius=10)
        img_box.pack(pady=20)
        img_box.pack_propagate(False)

        poster_path = movie_data.get("poster", "")
        if poster_path and os.path.exists(poster_path):
            try:
                poster_image = Image.open(poster_path)
                self.detail_poster_img = ctk.CTkImage(
                    light_image=poster_image, dark_image=poster_image, size=(150, 210)
                )
                ctk.CTkLabel(img_box, text="", image=self.detail_poster_img).place(
                    relx=0.5, rely=0.5, anchor="center"
                )
            except Exception:
                ctk.CTkLabel(
                    img_box,
                    text=f"[{movie_data['title']} Movie Image]",
                    font=("Segoe UI", 15, "italic"),
                    text_color="#6B7280",
                ).place(relx=0.5, rely=0.5, anchor="center")
        else:
            ctk.CTkLabel(
                img_box,
                text=f"[{movie_data['title']} Movie Image]",
                font=("Segoe UI", 15, "italic"),
                text_color="#6B7280",
            ).place(relx=0.5, rely=0.5, anchor="center")

        info_frame = ctk.CTkFrame(detail_card, fg_color="transparent")
        info_frame.pack(fill="x", padx=40, pady=5)

        title_row = ctk.CTkFrame(info_frame, fg_color="transparent")
        title_row.pack(fill="x", pady=(0, 5))

        ctk.CTkLabel(
            title_row,
            text=movie_data["title"],
            font=("Segoe UI", 24, "bold"),
            text_color="#111827",
        ).pack(side="left")

        if not hasattr(self, "user_favorites"):
            self.user_favorites = {}
        if self.current_username not in self.user_favorites:
            self.user_favorites[self.current_username] = set()

        is_favorite = movie_data["title"] in self.user_favorites[self.current_username]

        def toggle_favorite():
            if movie_data["title"] in self.user_favorites[self.current_username]:
                self.user_favorites[self.current_username].remove(movie_data["title"])
                fav_btn.configure(
                    text="♡ Add to Favorites",
                    fg_color="#F3F4F6",
                    text_color="#1F2937",
                    hover_color="#E5E7EB",
                )
            else:
                self.user_favorites[self.current_username].add(movie_data["title"])
                fav_btn.configure(
                    text="❤️ In Favorites",
                    fg_color="#FEE2E2",
                    text_color="#DC2626",
                    hover_color="#FECACA",
                )

        fav_btn = ctk.CTkButton(
            title_row,
            text="❤️ In Favorites" if is_favorite else "♡ Add to Favorites",
            width=160,
            height=36,
            font=("Segoe UI", 12, "bold"),
            fg_color="#FEE2E2" if is_favorite else "#F3F4F6",
            text_color="#DC2626" if is_favorite else "#1F2937",
            hover_color="#FECACA" if is_favorite else "#E5E7EB",
            corner_radius=8,
            command=toggle_favorite,
        )
        fav_btn.pack(side="right")

        ctk.CTkLabel(
            info_frame,
            text=f"Genre Type: {movie_data['genre'].capitalize()}   |   Release Year: {movie_data['year']}",
            font=("Segoe UI", 13, "bold"),
            text_color="#4B5563",
        ).pack(anchor="w", pady=(0, 10))

        rating_box = ctk.CTkFrame(info_frame, fg_color="#FEF3C7", corner_radius=6)
        rating_box.pack(anchor="w", pady=5)

        rating_display_lbl = ctk.CTkLabel(
            rating_box,
            text=f"Rating: {movie_data['rating']} / 10 ⭐ ({movie_data['total_votes']} votes)",
            font=("Segoe UI", 13, "bold"),
            text_color="#D97706",
        )
        rating_display_lbl.pack(padx=12, pady=6)

        ctk.CTkLabel(
            info_frame,
            text="Description",
            font=("Segoe UI", 15, "bold"),
            text_color="#1F2937",
        ).pack(anchor="w", pady=(15, 5))

        ctk.CTkLabel(
            info_frame,
            text=movie_data["description"],
            font=("Segoe UI", 13),
            text_color="#4B5563",
            wraplength=750,
            justify="left",
        ).pack(anchor="w")

        ctk.CTkLabel(
            info_frame,
            text="Rate this Movie",
            font=("Segoe UI", 16, "bold"),
            text_color="#1F2937",
        ).pack(anchor="w", pady=(25, 5))

        rating_box_frame = ctk.CTkFrame(info_frame, fg_color="#F3F4F6", corner_radius=10)
        rating_box_frame.pack(fill="x", pady=5)

        slider_label = ctk.CTkLabel(
            rating_box_frame,
            text="Select Rating: 8 / 10",
            font=("Segoe UI", 12, "bold"),
            text_color="#374151",
        )
        slider_label.pack(anchor="w", padx=20, pady=(15, 5))

        def slider_event(val):
            slider_label.configure(text=f"Select Rating: {int(val)} / 10")

        rating_slider = ctk.CTkSlider(
            rating_box_frame, from_=1, to=10, number_of_steps=9, command=slider_event
        )
        rating_slider.set(8)
        rating_slider.pack(fill="x", padx=20, pady=5)

        status_lbl = ctk.CTkLabel(
            rating_box_frame, text="", font=("Segoe UI", 11), text_color="#059669"
        )
        status_lbl.pack(pady=2)

        def submit_rating():
            user_rating = int(rating_slider.get())
            old_avg = movie_data["rating"]
            old_votes = movie_data["total_votes"]
            new_votes = old_votes + 1
            new_avg = round(((old_avg * old_votes) + user_rating) / new_votes, 1)

            movie_data["rating"] = new_avg
            movie_data["total_votes"] = new_votes

            if movie_data["title"] in self.movies:
                self.movies[movie_data["title"]]["rating"] = new_avg
                self.movies[movie_data["title"]]["total_votes"] = new_votes
                self.save_movies(self.movies)

            rating_display_lbl.configure(
                text=f"Rating: {new_avg} / 10 ⭐ ({new_votes} votes)"
            )
            status_lbl.configure(
                text=f"✅ Successfully submitted your {user_rating}/10 rating!"
            )

        ctk.CTkButton(
            rating_box_frame,
            text="Submit Rating",
            width=140,
            height=38,
            font=("Segoe UI", 12, "bold"),
            fg_color="#3E75E3",
            hover_color="#2563EB",
            corner_radius=8,
            command=submit_rating,
        ).pack(anchor="e", padx=20, pady=(5, 15))

    def show_favourite_heart(self):
        self.clear_window()
        self.root.title(f"{self.current_username}'s Favorite Movies - Watchlist")

        main_container = ctk.CTkFrame(self.root, fg_color="#E5E7EB")
        main_container.pack(fill="both", expand=True)

        header_frame = ctk.CTkFrame(main_container, height=80, fg_color="#89B5F8", corner_radius=0)
        header_frame.pack(fill="x", side="top")
        header_frame.pack_propagate(False)

        ctk.CTkButton(
            header_frame,
            text="← Back to Main Page",
            width=160,
            height=38,
            font=("Segoe UI", 13, "bold"),
            fg_color="#3E75E3",
            hover_color="#2563EB",
            corner_radius=8,
            command=self.show_customer_dashboard,
        ).pack(side="left", padx=30)

        ctk.CTkLabel(
            header_frame,
            text=f"❤️ {self.current_username}'s Watchlist",
            font=("Segoe UI", 18, "bold"),
            text_color="#1F2937",
        ).pack(side="left", padx=20)

        scroll_content = ctk.CTkScrollableFrame(
            main_container, fg_color="#C1D7F9", width=1140, height=730
        )
        scroll_content.pack(fill="both", expand=True, padx=20, pady=15)

        ctk.CTkLabel(
            scroll_content,
            text="Saved Favorite Movies",
            font=("Segoe UI", 16, "bold"),
            text_color="#1F2937",
        ).pack(anchor="w", padx=10, pady=(10, 5))

        grid_frame = ctk.CTkFrame(scroll_content, fg_color="transparent")
        grid_frame.pack(fill="x", padx=10, pady=5)

        if not hasattr(self, "user_favorites"):
            self.user_favorites = {}
        fav_titles = self.user_favorites.get(self.current_username, set())

        all_movies = self._movies_as_list()
        favorite_movies = [m for m in all_movies if m["title"] in fav_titles]

        if not favorite_movies:
            no_fav_card = ctk.CTkFrame(
                grid_frame, fg_color="#FFFFFF", corner_radius=12, width=800, height=200
            )
            no_fav_card.pack(pady=40, padx=20)
            no_fav_card.pack_propagate(False)

            ctk.CTkLabel(
                no_fav_card,
                text="Your watchlist is empty! 💔",
                font=("Segoe UI", 20, "bold"),
                text_color="#1F2937",
            ).place(relx=0.5, rely=0.35, anchor="center")

            ctk.CTkLabel(
                no_fav_card,
                text="Click 'Add to Favorites' on any movie introduction page to save it here.",
                font=("Segoe UI", 13),
                text_color="#6B7280",
            ).place(relx=0.5, rely=0.55, anchor="center")
            return

        num_rows = (len(favorite_movies) + 2) // 3
        for row_idx in range(num_rows):
            row_box = ctk.CTkFrame(grid_frame, fg_color="transparent")
            row_box.pack(fill="x", pady=10)

            for col_idx in range(3):
                item_index = row_idx * 3 + col_idx
                if item_index < len(favorite_movies):
                    movie = favorite_movies[item_index]
                    m_title, m_info = movie["title"], movie["info"]

                    card_item = ctk.CTkFrame(
                        row_box,
                        width=350,
                        height=260,
                        fg_color="#FFFFFF",
                        corner_radius=12,
                        border_width=1,
                        border_color="#E5E7EB",
                    )
                    card_item.pack(side="left", padx=12, expand=True)
                    card_item.pack_propagate(False)

                    img_box = ctk.CTkFrame(
                        card_item, width=110, height=145, fg_color="#E5E7EB", corner_radius=8
                    )
                    img_box.pack(pady=12)
                    img_label = ctk.CTkLabel(
                        img_box,
                        text="movie image",
                        font=("Segoe UI", 13, "italic"),
                        text_color="#6B7280",
                    )
                    img_label.place(relx=0.5, rely=0.5, anchor="center")

                    title_label = ctk.CTkLabel(
                        card_item,
                        text=m_title,
                        font=("Segoe UI", 13, "bold"),
                        text_color="#111827",
                    )
                    title_label.pack(anchor="w", padx=20)

                    info_label = ctk.CTkLabel(
                        card_item, text=m_info, font=("Segoe UI", 11), text_color="#6B7280"
                    )
                    info_label.pack(anchor="w", padx=20)

                    for widget in (card_item, img_box, img_label, title_label, info_label):
                        widget.bind(
                            "<Button-1>", lambda e, mov=movie: self.show_movie_introduction(mov)
                        )
                        widget.configure(cursor="hand2")