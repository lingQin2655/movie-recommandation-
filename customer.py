import customtkinter as ctk
from PIL import Image
import os
import json
from Movie import Movies #from Movie.py


class Customer(Movies):
    #new object of the class
    def __init__(self, root=None, users=None, movies=None, user_favorites=None, launch_login=False):
        #hands input to the parent class, no repeat the same setup code
        super().__init__(
            root=root,
            users=users,
            movies=movies,
            user_favorites=user_favorites,
            launch_login=launch_login,
        )

    #Defines a helper method that returns a scaled logo image, defaulting to 120 px width and 100 px tall
    def logo_image(self, size=(120, 100)):
            #Finds logo.png in the exact same folder where this Python file live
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

     #function for the customer who just log in        
    
    def show_customer_dashboard(self, username):
        
        self.clear_window() #wipes away the old screen
        self.root.title("Customer Portal - Movie Recommendation") #Changes the text at the very top of the app window

        #serve as the main page wrapper
        main_container = ctk.CTkFrame(self.root, fg_color="#E5E7EB")
        main_container.pack(fill="both"  , expand=True)

        # Creates a top bar accross the top of the screen for things
        header_frame = ctk.CTkFrame(main_container, height=80, fg_color="#89B5F8", corner_radius=0)
        header_frame.pack(fill="x", side="top")
        header_frame.pack_propagate(False) # Lock the blue top bar's height at 80 pixels

        #Logo on the top of left hand side
        logo_img = self.logo_image(size=(90, 60)) #call logo_image function and resize to 90px x 60px
        #Displays the logo image inside a CTKLabel loaded,or not it will show the box with a centered "logo" label
        if logo_img:
            ctk.CTkLabel(header_frame, text="", image=logo_img).pack(side="left", padx=30) 
        else:
            logo_box = ctk.CTkFrame(header_frame, width=110, height=45, fg_color="#E5E7EB", corner_radius=8)
            logo_box.pack(side="left", padx=30)
            ctk.CTkLabel(
            logo_box, text="logo", font=("Segoe UI", 14, "bold"), text_color="#374151"
            ).place(relx=0.5, rely=0.5, anchor="center")

        # Besides the logo, allow the customer to search movie name or genre
        search_entry = ctk.CTkEntry(
            header_frame, width=380, height=40,
            placeholder_text="search movies or genre...", corner_radius=8, font=("Segoe UI", 13)
        )
        search_entry.pack(side="left", padx=60)

        #Log out button on the top of right hand side, allow customer to log out
        logout_btn = ctk.CTkButton(
            header_frame, text="Logout", width=80, height=38,
            font=("Segoe UI", 12, "bold"), fg_color="#DC2626", hover_color="#B91C1C",
            corner_radius=8, command=self.show_login_screen
        )
        logout_btn.pack(side="right", padx=25)

        #Besides the log out button, allow customer to view their favourite movie
        heart_btn = ctk.CTkButton(
            header_frame, text="♡", width=45, height=38,
            font=("Segoe UI", 18), fg_color="#F3F4F6", text_color="#1F2937",
            hover_color="#E5E7EB", corner_radius=8,
            command=lambda: self.show_favourite_heart(username)
        )
        heart_btn.pack(side="right", padx=5)

        #Besides the heart button, allow users to view their current username or manage their username and password
        profile_icon_btn = ctk.CTkButton(
            header_frame, text="👤", width=45, height=38,
            font=("Segoe UI", 16), fg_color="#F3F4F6", text_color="#1F2937",
            hover_color="#E5E7EB", corner_radius=8,
            command=lambda: self.show_customer_profile(username)
        )
        profile_icon_btn.pack(side="right", padx=5)

        #Next to the profile button
        portal_label = ctk.CTkLabel(
            header_frame, text="Customer portal", font=("Segoe UI", 13, "bold"), text_color="#F0F2F5"
        )
        portal_label.pack(side="right", padx=15)

        #create scrolllable container insie main_container
        scroll_content = ctk.CTkScrollableFrame(main_container, fg_color="#C1D7F9", width=1140, height=730)
        scroll_content.pack(fill="both", expand=True, padx=20, pady=15)

        #Left-aligned heading
        rec_title = ctk.CTkLabel(
            scroll_content, text="Today recommendation:", font=("Segoe UI", 16, "bold"), text_color="#1F2937"
        )
        rec_title.pack(anchor="w", padx=10, pady=(10, 8))

        #Recommendation movie banner
        banner_card = ctk.CTkFrame(
            scroll_content, width=1100, height=220,
            fg_color="#FDFDFD", corner_radius=15,
            border_width=1, border_color="#E5E7EB"
        )
        banner_card.pack(padx=10, pady=5)
        banner_card.pack_propagate(False)

        #Load and size the image to fit inside the card(1100 x 220)
        # Default banner image
        banner_path = "banner_movie.jpeg"

        # Read selected banner movie
        if os.path.exists("banner_db.json"):
            try:
                with open("banner_db.json", "r", encoding="utf-8") as file:
                    banner_data = json.load(file)

                banner_title = banner_data.get("banner_movie", "")
                banner_movie = self.movies.get(banner_title, {})
                selected_banner = banner_movie.get("banner", "")

                if selected_banner and os.path.isfile(selected_banner):
                    banner_path = selected_banner

            except (json.JSONDecodeError, OSError):
                pass

        raw_img = Image.open(banner_path)
        self.banner_image = ctk.CTkImage(
            light_image=raw_img,
            dark_image=raw_img,
            size=(1096, 216)
        )
        banner_label = ctk.CTkLabel(banner_card, image=self.banner_image, text="")
        banner_label.pack(expand=True, fill="both")

        #Is a list to hold movie poster image, so the system won't deleted them from memory
        self.movie_poster_images = []
        #Tracks the selected genre and put inside a list lets function or button callback update
        current_genre = ["all"]

        #A helper function that redraws the movie grid
        #If pass a selcted_genre, it saves it in current_genre. If not,it keeps current genre
        def populate_grid(selected_genre=None):
            if selected_genre is not None:
                current_genre[0] = selected_genre
            #Deletes old movie cards before draw new onws so cards do not pile out
            for widget in grid_frame.winfo_children():
                widget.destroy()

            #Takes what type in the search box and remove extra space at the end and make it lower cases
            query = search_entry.get().strip().lower()
            #Gets the genre in lowercase
            active_genre = current_genre[0].lower()
            #Get full list of movies
            all_movies = self._movies_as_list()

            #Keeps only movies matching active_genre
            if active_genre != "all":
                filtered_movies = [m for m in all_movies if m["genre"].lower() == active_genre]
            else:
                filtered_movies = all_movies
            #keeps movie where quesry appear in the movie genre ot title if not empty
            if query:
                filtered_movies = [
                    m for m in filtered_movies
                    if query in m["title"].lower() or query in m["genre"].lower()
                ]
            if query and active_genre != "all":
                grid_label.configure(text=f"Search Results for '{query}' in {active_genre.capitalize()}")
            elif query:
                grid_label.configure(text=f"Search Results for '{query}'")
            elif active_genre != "all":
                grid_label.configure(text=f"Popular Catalog — {active_genre.capitalize()} Movies")
            else:
                grid_label.configure(text="Popular Catalog")

            #if no movies match, it will appear message and stops.
            if not filtered_movies:
                msg = f"No movies found matching '{query}'." if query else f"No movies found for '{active_genre}' genre."
                ctk.CTkLabel(
                    grid_frame, text=msg, font=("Segoe UI", 13), text_color="#4B5563"
                ).pack(pady=20)
                return

            # Calculates numbers of rows are needed for 3 cards per row
            num_rows = (len(filtered_movies) + 2) // 3
            for row_idx in range(num_rows):
                row_box = ctk.CTkFrame(grid_frame, fg_color="transparent")
                row_box.pack(fill="x", pady=10)

                #Places up to 3 cards side by side in that row
                for col_idx in range(3):
                    item_index = row_idx * 3 + col_idx
                    if item_index < len(filtered_movies):
                        movie = filtered_movies[item_index]
                        m_title, m_info = movie["title"], movie["info"]

                        #A rounded card
                        card_item = ctk.CTkFrame(
                            row_box, width=350, height=240, fg_color="#FFFFFF",
                            corner_radius=12, border_width=1, border_color="#E5E7EB"
                        )
                        card_item.pack(side="left", padx=12, expand=True)
                        card_item.pack_propagate(False)


                        poster_path = movie.get("poster", "")
                        if poster_path and os.path.exists(poster_path):
                            #Valid path and file exists
                            try:
                                poster_image = Image.open(poster_path)
                                poster_ctk_image = ctk.CTkImage(
                                    light_image=poster_image, dark_image=poster_image, size=(110, 145)
                                )
                                self.movie_poster_images.append(poster_ctk_image)
                                img_widget = ctk.CTkLabel(card_item, text="", image=poster_ctk_image)
                                img_widget.pack(pady=12)
                                clickable_widgets = (card_item, img_widget)
                            #Image open fails
                            except Exception:
                                img_box = ctk.CTkFrame(card_item, width=110, height=145, fg_color="#E5E7EB", corner_radius=8)
                                img_box.pack(pady=12)
                                img_label = ctk.CTkLabel(img_box, text="Poster unavailable", font=("Segoe UI", 13, "italic"), text_color="#6B7280")
                                img_label.place(relx=0.5, rely=0.5, anchor="center")
                                clickable_widgets = (card_item, img_box, img_label)
                        #Missing path or file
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

                        # Clickable cards and live search
                        for widget in (*clickable_widgets, title_label, info_label):
                            #Click to open detail
                            widget.bind("<Button-1>", lambda _, mov=movie: self.show_movie_introduction_customer(mov, username))
                            widget.configure(cursor="hand2")

        search_entry.bind("<KeyRelease>", lambda _: populate_grid())

        #Genre filter bar
        genre_container = ctk.CTkFrame(
            scroll_content, fg_color="#89B5F8", height=60,
            corner_radius=10, border_width=1, border_color="#E5E7EB"
        )
        #Stretches the bar horizontally inside scroll_content with 
        # 10px left/right margins and 15px top/bottom spacing.
        genre_container.pack(fill="x", padx=10, pady=15)
        genre_container.pack_propagate(False)

        #Genre Label and Pill Buttons
        ctk.CTkLabel(
            genre_container, text="movie genre", font=("Segoe UI", 13, "bold"), text_color="#333333"
        ).pack(side="left", padx=20)

        #Loops through 7 genre strings to generate a row of pill-shaped filter buttons
        for g in ["all", "romantic", "action", "comedy", "sci-fi", "horror", "drama"]:
            ctk.CTkButton(
                genre_container, text=g, width=85, height=32, corner_radius=16,
                fg_color="#8EADE7", text_color="#050B15", hover_color="#4075DF",
                font=("Segoe UI", 12), border_width=1, border_color="#175ABD",
                command=lambda genre=g: populate_grid(genre) #Calls populate_grid function with that button's genre when clicked
            ).pack(side="left", padx=5)

        #Catalog Heading, Grid Container and Initial reader
        grid_label = ctk.CTkLabel(
            scroll_content, text="Popular Catalog", font=("Segoe UI", 16, "bold"), text_color="#1F2937"
        )
        grid_label.pack(anchor="w", padx=10, pady=(10, 5))

        #invisible wrapper frame where populated_grid will insert row frames and movie cards
        grid_frame = ctk.CTkFrame(scroll_content, fg_color="transparent")
        grid_frame.pack(fill="x", padx=10, pady=5)

        populate_grid("all")

    #Defines the method receiving a dictionary with keys such as title, genre and other
    def show_movie_introduction_customer(self, movie_data, username):
        #Displays full movie introduction page with rating slider and JSON persistence.
        self.clear_window()
        #shows the window title bar to include the movie's title
        self.root.title(f"{movie_data['title']} - Movie Introduction")

        main_container = ctk.CTkFrame(self.root, fg_color="#E5E7EB")
        main_container.pack(fill="both", expand=True)

        header_frame = ctk.CTkFrame(main_container, height=80, fg_color="#89B5F8", corner_radius=0)
        header_frame.pack(fill="x", side="top")
        header_frame.pack_propagate(False)

        #Left-aligned button(Back to main page)
        #that calls show_customer_dashboard function on click
        back_btn = ctk.CTkButton(
            header_frame, text="← Back to Main Page", width=160, height=38,
            font=("Segoe UI", 13, "bold"), fg_color="#3E75E3", hover_color="#2563EB",
            corner_radius=8, command=lambda: self.show_customer_dashboard(username)
        )
        back_btn.pack(side="left", padx=30)

        #Displays the movie title next to the back button
        ctk.CTkLabel(
            header_frame, text=f"Movie Details: {movie_data['title']}",
            font=("Segoe UI", 18, "bold"), text_color="#1F2937"
        ).pack(side="left", padx=20)

        #lets users scroll to see movie detail and rating the movie
        intro_scroll = ctk.CTkScrollableFrame(main_container, fg_color="#C1D7F9", width=1140, height=730)
        intro_scroll.pack(fill="both", expand=True, padx=20, pady=15)

        detail_card = ctk.CTkFrame(
            intro_scroll, width=850, fg_color="#FFFFFF",
            corner_radius=15, border_width=1, border_color="#E5E7EB"
        )
        detail_card.pack(padx=20, pady=20, expand=True)

        img_box = ctk.CTkFrame(detail_card, width=770, height=240, fg_color="#E5E7EB", corner_radius=10)
        img_box.pack(pady=20)
        img_box.pack_propagate(False)

        poster_path = movie_data.get("poster", "")
        if poster_path and os.path.exists(poster_path):
            try:
                poster_image = Image.open(poster_path)
                self.detail_poster_img = ctk.CTkImage(light_image=poster_image, dark_image=poster_image, size=(150, 210))
                ctk.CTkLabel(img_box, text="", image=self.detail_poster_img).place(relx=0.5, rely=0.5, anchor="center")
            except Exception:
                ctk.CTkLabel(
                    img_box, text=f"[{movie_data['title']} Movie Image]",
                    font=("Segoe UI", 15, "italic"), text_color="#6B7280"
                ).place(relx=0.5, rely=0.5, anchor="center")
        else:
            ctk.CTkLabel(
                img_box, text=f"[{movie_data['title']} Movie Image]",
                font=("Segoe UI", 15, "italic"), text_color="#6B7280"
            ).place(relx=0.5, rely=0.5, anchor="center")

        info_frame = ctk.CTkFrame(detail_card, fg_color="transparent")
        info_frame.pack(fill="x", padx=40, pady=5)

        title_row = ctk.CTkFrame(info_frame, fg_color="transparent")
        title_row.pack(fill="x", pady=(0, 5))

        ctk.CTkLabel(title_row, text=movie_data["title"], font=("Segoe UI", 24, "bold"), text_color="#111827").pack(side="left")

        #Ensures the user has a set of favorite movie titles
        #So customer can check and add or remove work clean without duplicates
        if username not in self.user_favorites:
            self.user_favorites[username] = set()

        #Checks whether the current movie is already favorited to set the initial button text and colors
        is_favorite = movie_data["title"] in self.user_favorites[username]

        #Flips the favorite state on click
        def toggle_favorite():
            #If the customer haven't click the button it will show "Add to Favorites"
            if movie_data["title"] in self.user_favorites[username]:
                self.user_favorites[username].remove(movie_data["title"])
                fav_btn.configure(
                    text="♡ Add to Favorites",
                    fg_color="#F3F4F6", text_color="#1F2937", hover_color="#E5E7EB"
                )
            else:
                # otherwise it will show "In Favorites" once customer already click the button
                self.user_favorites[username].add(movie_data["title"])
                fav_btn.configure(
                    text="❤️ In Favorites",
                    fg_color="#FEE2E2", text_color="#DC2626", hover_color="#FECACA"
                )

        fav_btn = ctk.CTkButton(
            title_row,
            text="❤️ In Favorites" if is_favorite else "♡ Add to Favorites",
            width=160, height=36,
            font=("Segoe UI", 12, "bold"),
            fg_color="#FEE2E2" if is_favorite else "#F3F4F6",
            text_color="#DC2626" if is_favorite else "#1F2937",
            hover_color="#FECACA" if is_favorite else "#E5E7EB",
            corner_radius=8, command=toggle_favorite
        )
        fav_btn.pack(side="right")
        # Genre and year label
        ctk.CTkLabel(
            info_frame,
            text=f"Genre Type: {movie_data['genre'].capitalize()}   |   Release Year: {movie_data['year']}",
            font=("Segoe UI", 13, "bold"), text_color="#4B5563"
        ).pack(anchor="w", pady=(0, 10))

        #Rating badge
        rating_box = ctk.CTkFrame(info_frame, fg_color="#FEF3C7", corner_radius=6)
        rating_box.pack(anchor="w", pady=5)
        #show the current score and vote count
        rating_display_lbl = ctk.CTkLabel(
            rating_box,
            text=f"Rating: {movie_data['rating']} / 10 ⭐ ({movie_data['total_votes']} votes)",
            font=("Segoe UI", 13, "bold"), text_color="#D97706"
        )
        rating_display_lbl.pack(padx=12, pady=6)
        #Description label
        ctk.CTkLabel(info_frame, text="Description", font=("Segoe UI", 15, "bold"), text_color="#1F2937").pack(anchor="w", pady=(15, 5))
        ctk.CTkLabel(
            info_frame, text=movie_data["description"], font=("Segoe UI", 13),
            text_color="#4B5563", wraplength=750, justify="left"
        ).pack(anchor="w")

        #sub card for rating controls
        ctk.CTkLabel(info_frame, text="Rate this Movie", font=("Segoe UI", 16, "bold"), text_color="#1F2937").pack(anchor="w", pady=(25, 5))

        rating_box_frame = ctk.CTkFrame(info_frame, fg_color="#F3F4F6", corner_radius=10)
        rating_box_frame.pack(fill="x", pady=5)

        slider_label = ctk.CTkLabel(rating_box_frame, text="Select Rating: 8 / 10", font=("Segoe UI", 12, "bold"), text_color="#374151")
        slider_label.pack(anchor="w", padx=20, pady=(15, 5))

        def slider_event(val):
            slider_label.configure(text=f"Select Rating: {int(val)} / 10")

        rating_slider = ctk.CTkSlider(rating_box_frame, from_=1, to=10, number_of_steps=9, command=slider_event)
        rating_slider.set(8)
        rating_slider.pack(fill="x", padx=20, pady=5)

        #It will show green status that starts empty and confirm submission after clicking "Submit Rating"
        status_lbl = ctk.CTkLabel(rating_box_frame, text="", font=("Segoe UI", 11), text_color="#059669")
        status_lbl.pack(pady=2)

        #Recalculates the weighted average and saves
        def submit_rating():
            user_rating = int(rating_slider.get())
            old_avg = movie_data["rating"]
            old_votes = movie_data["total_votes"]
            new_votes = old_votes + 1
            new_avg = round(((old_avg * old_votes) + user_rating) / new_votes, 1)

            #updates movie_data in memory
            movie_data["rating"] = new_avg
            movie_data["total_votes"] = new_votes

            #If exist in the current movie then it will updates and call save_movies function to persist change to JSON 
            if movie_data["title"] in self.movies:
                self.movies[movie_data["title"]]["rating"] = new_avg
                self.movies[movie_data["title"]]["total_votes"] = new_votes
                self.save_movies(self.movies)

            rating_display_lbl.configure(text=f"Rating: {new_avg} / 10 ⭐ ({new_votes} votes)")
            status_lbl.configure(text=f"✅ Successfully submitted your {user_rating}/10 rating!")

        submit_btn = ctk.CTkButton(
            rating_box_frame, text="Submit Rating", width=140, height=38,
            font=("Segoe UI", 12, "bold"), fg_color="#3E75E3", hover_color="#2563EB",
            corner_radius=8, command=submit_rating
        )
        submit_btn.pack(anchor="e", padx=20, pady=(5, 15))

    #Customer profile page
    def show_customer_profile(self, username):
        self.clear_window()
        self.root.title("Customer Profile - Movie Recommendation")
        # a frame that expands as the window resizes
        main_container = ctk.CTkFrame(self.root, fg_color="#E5E7EB")
        main_container.pack(fill="both", expand=True)

        header_frame = ctk.CTkFrame(main_container, height=80, fg_color="#89B5F8", corner_radius=0)
        header_frame.pack(fill="x", side="top")
        header_frame.pack_propagate(False)

        ctk.CTkLabel(header_frame, text="Customer Profile", font=("Segoe UI", 20, "bold"), text_color="#1F2937").pack(side="left", padx=30)
        #a rounded main body container
        content_area = ctk.CTkFrame(main_container, fg_color="#C1D7F9", corner_radius=12)
        content_area.pack(fill="both", expand=True, padx=20, pady=15)
        #a rounded card
        profile_card = ctk.CTkFrame(
            content_area, width=480, height=340, fg_color="#FFFFFF",
            corner_radius=15, border_width=1, border_color="#E5E7EB"
        )
        # Centers the card horizontally and vertically inside
        profile_card.place(relx=0.5, rely=0.5, anchor="center")
        #Keep it locked
        profile_card.pack_propagate(False)
        #Shows a large user icon
        ctk.CTkLabel(profile_card, text="👤", font=("Segoe UI", 54)).pack(pady=(30, 10))
        ctk.CTkLabel(profile_card, text="Account Information", font=("Segoe UI", 18, "bold"), text_color="#1F2937").pack(pady=(0, 15))
        #a fixed sixe row for account detail
        info_box = ctk.CTkFrame(profile_card, fg_color="#F3F4F6", corner_radius=8, width=360, height=50)
        info_box.pack(pady=5)
        info_box.pack_propagate(False)
        #Show username inside the row box
        ctk.CTkLabel(info_box, text=f"Username:  {username}", font=("Segoe UI", 14, "bold"), text_color="#374151").place(relx=0.5, rely=0.5, anchor="center")
        #Places a transparent button row near the bottom of profile_card
        btn_frame = ctk.CTkFrame(profile_card, fg_color="transparent")
        btn_frame.pack(side="bottom", pady=30)
        # A button that access to customer dashboard after clicked the buttin
        back_btn = ctk.CTkButton(
            btn_frame, text="Back to Main Page", width=160, height=40,
            font=("Segoe UI", 13, "bold"), fg_color="#6B7280", hover_color="#4B5563",
            corner_radius=8, command=lambda: self.show_customer_dashboard(username)
        )
        back_btn.pack(side="left", padx=10)
        #Access to show_customer_edit_profile after click the button to allow customer to edit profile
        edit_btn = ctk.CTkButton(
            btn_frame, text="Edit Profile", width=160, height=40,
            font=("Segoe UI", 13, "bold"), fg_color="#3E75E3", hover_color="#2563EB",
            corner_radius=8, command=lambda: self.show_customer_edit_profile(username)
        )
        edit_btn.pack(side="left", padx=10)

    #Customer edit profile page
    def show_customer_edit_profile(self, username):
        self.clear_window()
        #Window text bar
        self.root.title("Edit Profile - Movie Recommendation")

        main_container = ctk.CTkFrame(self.root, fg_color="#E5E7EB")
        main_container.pack(fill="both", expand=True)

        header_frame = ctk.CTkFrame(main_container, height=80, fg_color="#89B5F8", corner_radius=0)
        header_frame.pack(fill="x", side="top")
        header_frame.pack_propagate(False)
        ctk.CTkLabel(header_frame, text="Edit Profile", font=("Segoe UI", 20, "bold"), text_color="#1F2937").pack(side="left", padx=30)
        #main body area
        content_area = ctk.CTkFrame(main_container, fg_color="#C1D7F9", corner_radius=12)
        content_area.pack(fill="both", expand=True, padx=20, pady=15)

        edit_card = ctk.CTkFrame(
            content_area, width=500, height=460, fg_color="#FFFFFF",
            corner_radius=15, border_width=1, border_color="#E5E7EB"
        )
        edit_card.place(relx=0.5, rely=0.5, anchor="center")
        #Maintain size
        edit_card.pack_propagate(False)

        #Display the message at the top of the card
        ctk.CTkLabel(edit_card, text="Update Account Details", font=("Segoe UI", 18, "bold"), text_color="#1F2937").pack(pady=(25, 15))
        #Username field
        ctk.CTkLabel(edit_card, text="Username:", font=("Segoe UI", 13, "bold"), text_color="#374151").pack(anchor="w", padx=60)
        username_entry = ctk.CTkEntry(edit_card, width=380, height=38, font=("Segoe UI", 13), corner_radius=8)
        username_entry.insert(0, username)
        username_entry.pack(pady=(5, 15))
        #New password field
        ctk.CTkLabel(edit_card, text="New Password (leave blank to keep current):", font=("Segoe UI", 13, "bold"), text_color="#374151").pack(anchor="w", padx=60)
        new_pass_entry = ctk.CTkEntry(edit_card, width=380, height=38, show="*", placeholder_text="Enter new password", font=("Segoe UI", 13), corner_radius=8)
        new_pass_entry.pack(pady=(5, 15))
        #Confirm New Password field
        ctk.CTkLabel(edit_card, text="Confirm New Password:", font=("Segoe UI", 13, "bold"), text_color="#374151").pack(anchor="w", padx=60)
        confirm_pass_entry = ctk.CTkEntry(edit_card, width=380, height=38, show="*", placeholder_text="Confirm new password", font=("Segoe UI", 13), corner_radius=8)
        confirm_pass_entry.pack(pady=(5, 10))
        #Start with empty
        status_label = ctk.CTkLabel(edit_card, text="", font=("Segoe UI", 12, "bold"), text_color="#DC2626")
        status_label.pack(pady=5)

        def save_changes():
            #Read the entered username. Remove leading spaces and lowercase
            new_user = username_entry.get().strip().lower()
            #Read the entered password. Remove leading space
            new_pw = new_pass_entry.get().strip()
            confirm_pw = confirm_pass_entry.get().strip()
            #If didn't fill in the new username ,it will show the message
            if not new_user:
                status_label.configure(text="Username cannot be empty.", text_color="#DC2626")
                return
            #if new password and confirm password are not same, it show the 
            if new_pw or confirm_pw:
                if new_pw != confirm_pw:
                    status_label.configure(text="Passwords do not match!", text_color="#DC2626")
                    return
            is_valid, error_msg = self.validate_credentials(new_user, new_pw, require_password=False)
            if not is_valid:
                status_label.configure(text=error_msg, text_color="#DC2626")
                return

            #Username changed
            if new_user != username:
                if new_user in self.users:
                    status_label.configure(text="Username already taken!", text_color="#DC2626")
                    return
                #Remove the old info and update new info
                user_record = self.users.pop(username, {"password": new_pw, "role": "customer"})
                #If just changed the password
                if new_pw:
                    user_record["password"] = new_pw
                self.users[new_user] = user_record
                #Migrates favorites if present
                if username in self.user_favorites:
                    self.user_favorites[new_user] = self.user_favorites.pop(username)
            elif new_pw and username in self.users:
                self.users[username]["password"] = new_pw
            #Write updates customer record to storage
            self.save_users(self.users)
            #return to customer profile
            self.show_customer_profile(new_user)
        #Cancel button and save button
        btn_frame = ctk.CTkFrame(edit_card, fg_color="transparent")
        btn_frame.pack(side="bottom", pady=25)

        #Cancel button
        cancel_btn = ctk.CTkButton(
            btn_frame, text="Cancel", width=160, height=40,
            font=("Segoe UI", 13, "bold"), fg_color="#6B7280", hover_color="#4B5563",
            corner_radius=8, command=lambda: self.show_customer_profile(username)
        )
        cancel_btn.pack(side="left", padx=10)
        #Save button
        save_btn = ctk.CTkButton(
            btn_frame, text="Save Changes", width=160, height=40,
            font=("Segoe UI", 13, "bold"), fg_color="#16A34A", hover_color="#15803D",
            corner_radius=8, command=save_changes
        )
        save_btn.pack(side="left", padx=10)

    def show_favourite_heart(self, username):
        """Displays the user's favorite movies watchlist page."""
        self.clear_window()
        #Window title bar with username
        self.root.title(f"{username}'s Favorite Movies - Watchlist")
        #serve as the main page wrapper
        main_container = ctk.CTkFrame(self.root, fg_color="#E5E7EB")
        main_container.pack(fill="both", expand=True)

        # Creates a top bar accross the top of the screen for things
        header_frame = ctk.CTkFrame(main_container, height=80, fg_color="#89B5F8", corner_radius=0)
        header_frame.pack(fill="x", side="top")
        header_frame.pack_propagate(False)
        #Back to main page button
        back_btn = ctk.CTkButton(
            header_frame, text="← Back to Main Page", width=160, height=38,
            font=("Segoe UI", 13, "bold"), fg_color="#3E75E3", hover_color="#2563EB",
            corner_radius=8, command=lambda: self.show_customer_dashboard(username)
        )
        back_btn.pack(side="left", padx=30)
        # Display the user favorite header label next to the back button
        ctk.CTkLabel(
            header_frame, text=f"❤️ {username}'s Favourite",
            font=("Segoe UI", 18, "bold"), text_color="#1F2937"
        ).pack(side="left", padx=20)
        #lets users scroll
        scroll_content = ctk.CTkScrollableFrame(main_container, fg_color="#C1D7F9", width=1140, height=730)
        scroll_content.pack(fill="both", expand=True, padx=20, pady=15)

        #holds the empty stste card or the movie row
        grid_label = ctk.CTkLabel(scroll_content, text="Saved Favorite Movies", font=("Segoe UI", 16, "bold"), text_color="#1F2937")
        grid_label.pack(anchor="w", padx=10, pady=(10, 5))
        grid_frame = ctk.CTkFrame(scroll_content, fg_color="transparent")
        grid_frame.pack(fill="x", padx=10, pady=5)

        #Looks up the collection of favorite movie titles for username, defaulting to an empty if the user has none
        fav_titles = self.user_favorites.get(username, set())
        #Gets all available movies as a list of dictionaries
        all_movies = self._movies_as_list()
        favorite_movies = [m for m in all_movies if m["title"] in fav_titles]
        #When the user has no saved favourite
        if not favorite_movies:
            no_fav_card = ctk.CTkFrame(grid_frame, fg_color="#FFFFFF", corner_radius=12, width=800, height=200)
            no_fav_card.pack(pady=40, padx=20)
            no_fav_card.pack_propagate(False)

            #show the message "Your favourite list is empty! 💔" and 
            #Click 'Add to Favorites' on any movie introduction page to save it here."
            ctk.CTkLabel(
                no_fav_card, text="Your favourite list is empty! 💔",
                font=("Segoe UI", 20, "bold"), text_color="#1F2937"
            ).place(relx=0.5, rely=0.35, anchor="center")

            ctk.CTkLabel(
                no_fav_card, text="Click 'Add to Favorites' on any movie introduction page to save it here.",
                font=("Segoe UI", 13), text_color="#6B7280"
            ).place(relx=0.5, rely=0.55, anchor="center")
            return

        ## Calculates numbers of rows are needed for 3 cards per row
        num_rows = (len(favorite_movies) + 2) // 3
        for row_idx in range(num_rows):
            row_box = ctk.CTkFrame(grid_frame, fg_color="transparent")
            row_box.pack(fill="x", pady=10)

            #Places up to 3 cards side by side in that row
            for col_idx in range(3):
                item_index = row_idx * 3 + col_idx
                if item_index < len(favorite_movies):
                    movie = favorite_movies[item_index]
                    m_title, m_info = movie["title"], movie["info"]

                    #A rounded card
                    card_item = ctk.CTkFrame(
                        row_box, width=340, height=240, fg_color="#FFFFFF",
                        corner_radius=12, border_width=1, border_color="#E5E7EB"
                    )
                    card_item.pack(side="left", padx=12, expand=True)
                    card_item.pack_propagate(False)

                    poster_path = movie.get("poster", "")
                    if poster_path and os.path.exists(poster_path):
                        #Valid path and file exists
                        try:
                            poster_image = Image.open(poster_path)
                            poster_ctk_image = ctk.CTkImage(
                               light_image=poster_image, dark_image=poster_image, size=(110, 145)
                            )
                            self.movie_poster_images.append(poster_ctk_image)
                            img_widget = ctk.CTkLabel(card_item, text="", image=poster_ctk_image)
                            img_widget.pack(pady=12)
                            clickable_widgets = (card_item, img_widget)
                        #Image open fails
                        except Exception:
                            img_box = ctk.CTkFrame(card_item, width=110, height=145, fg_color="#E5E7EB", corner_radius=8)
                            img_box.pack(pady=12)
                            img_label = ctk.CTkLabel(img_box, text="Poster unavailable", font=("Segoe UI", 13, "italic"), text_color="#6B7280")
                            img_label.place(relx=0.5, rely=0.5, anchor="center")
                            clickable_widgets = (card_item, img_box, img_label)
                    #Missing path or file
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

                    # Clickable cards and live search
                    for widget in (*clickable_widgets, title_label, info_label):
                        widget.bind("<Button-1>", lambda _, mov=movie: self.show_movie_introduction_customer(mov, username))
                        widget.configure(cursor="hand2")


if __name__ == "__main__":
    Customer(launch_login=True)