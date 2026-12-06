import customtkinter as ctk
from tkinter import messagebox, filedialog
from PIL import Image
import json
import os


ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("blue")

class Movies:
    #Base application and shared UI class
    #allow the class to run standalone
    def __init__(self, root=None, users=None, movies=None, user_favorites=None, launch_login=True):
        if root is None:

            self.root = ctk.CTk() # creates the main CTK window
            self.root.title("Movie Recommendation System")# sets the window title bar text
            self.root.geometry("1200x850") #sets window size
            self.root.resizable(False, False) #locks width and height window
            self.root.configure(fg_color="#F0F2F5") # set color as background color
            owns_root = True #own root window
        #if root already provide, it reuses that window and sets
        else:
            self.root = root
            owns_root = False

        self.current_username = None #track the user currently logged in before login
        #Reading and saing data
        self.users_file = "users_db.json" 
        self.movies_file = "movies_db.json"

        #Use the user or movies argument if passed in,otherwise call function to load data
        self.users = users if users is not None else self.load_users() 
        self.movies = movies if movies is not None else self.load_movies()
        self.rename_existing_movie_images()
        # Default it to an empty dictionary
        self.user_favorites = user_favorites if user_favorites is not None else {}
        #A list that keeps all the movie poster pictures safe in memory
        self.movie_poster_images = []
        # Holds the big poster picture
        self.detail_poster_img = None

        # show the login page
        if launch_login:
            self.show_login_screen()

        #keeps the app window open and waiting for clicks.
        if owns_root:
            self.root.mainloop()

    # Data Persistence and validation
    def load_users(self):
        #Dictionary of backup admin account which have username,password and role
        default_users = {
            "simjy123": {"password": "JySim1192", "role": "admin"},
            "limxq345": {"password": "Limxq0089", "role": "admin"},
        }
        #Check if user json already existing
        if os.path.exists(self.users_file):
            try:
                #open user json file safely in read mode
                with open(self.users_file, "r", encoding="utf-8") as file:
                    #Converts the JSON text inside the file into dictionary
                    users = json.load(file)
                    #Check default admin username = k and account info =v
                    for k, v in default_users.items():
                        if k not in users:
                            users[k] = v
                    return users #Returns the loaded dictionary with all users plus the default admins
            except Exception:
                return default_users
        #create a file with default admin if user json did not exiating
        self.save_users(default_users)
        return default_users

    def save_users(self, users_data):
        #Saves the current user dictionary to the JSON file
        with open(self.users_file, "w", encoding="utf-8") as file:
            json.dump(users_data, file, indent=4)

    def load_movies(self):
        #Loads movies from movies_db.json, seeding defaults if missing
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
                # open it in read mode = r and parse it 
                with open(self.movies_file, "r", encoding="utf-8") as file:
                    return json.load(file)
            #If does not exist
            except Exception:
                return default_movies
        #call function to create file
        self.save_movies(default_movies)
        return default_movies
    
    def rename_existing_movie_images(self):
        rename_tasks = []
        source_paths = set()
        destination_paths = set()

        # Prepare all rename tasks
        for title, movie_data in self.movies.items():
            safe_title = "".join(
                char for char in title
                if char not in '<>:"/\\|?*'
            ).strip().rstrip(".")

            if not safe_title:
                safe_title = "movie"

            for field, suffix in (
                ("poster", ""),
                ("banner", "_banner")
            ):
                old_path = movie_data.get(field, "")

                if not old_path or not os.path.isfile(old_path):
                    continue

                folder = os.path.dirname(old_path)
                extension = os.path.splitext(old_path)[1]

                new_path = os.path.join(
                    folder,
                    f"{safe_title}{suffix}{extension}"
                )

                if os.path.normcase(old_path) == os.path.normcase(new_path):
                    continue

                rename_tasks.append((title, field, old_path, new_path))
                source_paths.add(os.path.normcase(old_path))
                destination_paths.add(os.path.normcase(new_path))

        # Prevent duplicate filenames
        if len(destination_paths) != len(rename_tasks):
            print("Image renaming cancelled: duplicate destination filenames.")
            return

        # Prevent overwriting files that do not belong to this rename process
        for _, _, old_path, new_path in rename_tasks:
            if (
                os.path.exists(new_path)
                and os.path.normcase(new_path) not in source_paths
            ):
                print(f"Image renaming cancelled: {new_path} already exists.")
                return

        temporary_files = []
        try:
            # First rename all images to temporary filenames
            for index, (title, field, old_path, new_path) in enumerate(rename_tasks):
                temp_path = old_path + f".rename_tmp_{index}"

                if os.path.exists(temp_path):
                    raise FileExistsError(temp_path)

                os.rename(old_path, temp_path)
                temporary_files.append(
                    (title, field, old_path, new_path, temp_path)
                )

            # Then rename temporary files to their final filenames
            for title, field, old_path, new_path, temp_path in temporary_files:
                os.rename(temp_path, new_path)
                self.movies[title][field] = new_path

            if temporary_files:
                self.save_movies(self.movies)
                print("Existing movie images renamed successfully.")

        except Exception as e:
            # Restore original filenames if something goes wrong
            for title, field, old_path, new_path, temp_path in reversed(temporary_files):
                current_path = (
                    new_path if os.path.exists(new_path)
                    else temp_path if os.path.exists(temp_path)
                    else None
                )

                if current_path:
                    try:
                        os.rename(current_path, old_path)
                    except OSError:
                        pass

            print(f"Unable to rename movie images: {e}")


    #Save movie to Movie JSON file 
    def save_movies(self, movies_data):
        """Saves the movies dictionary to movies_db.json."""
        with open(self.movies_file, "w", encoding="utf-8") as file:
            json.dump(movies_data, file, indent=4)

    #check the username and password follow the rules
    def validate_credentials(self, username, password, require_password=True):
        #Reject empty string 
        if not username:
            return False, "Username cannot be empty."

        #Ensures every character is either a letter or digit
        if not username.isalnum():
            return False, "Username can only contain letters and numbers (no spaces or symbols)."
        #loops through each character = c in username and checks at least 1 letter and 1 digits
        if not (any(c.isalpha() for c in username) and any(c.isdigit() for c in username)):
            return False, "Username must contain both alphabet letters and numbers (e.g., user123)."

        # checks password whenever a password is required or password was typed 
        if require_password or password:
            if not password:
                return False, "Password cannot be empty."

            if not password.isalnum():
                return False, "Password can only contain letters and numbers (no spaces or symbols)."

            #require check wheteher the password is between 9 to 12 character
            if not (9 <= len(password) <= 12):
                return False, "Password must be more than 8 characters and at most 12 characters (9–12 chars)."

            if not (any(c.isalpha() for c in password) and any(c.isdigit() for c in password)):
                return False, "Password must contain both alphabet letters and digits (e.g., Pass12345)."

        return True, ""

    def _movies_as_list(self):
        #Converts self.movies dict into a list of movie dicts for UI views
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
        #Removes all widgets from the current window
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

    # Authentication screens
    def show_login_screen(self):
        #Displays the login form card
        self.clear_window() #wipes away the old screen
        self.root.title("Movie Recommendation - Login")

        #rounded container
        card = ctk.CTkFrame(
            self.root, width=500, height=600, corner_radius=50,
            fg_color="#AECFFB", border_width=1, border_color="#ABCDF9"
        )
        #Place center of card
        card.place(relx=0.5, rely=0.5, anchor="center")

        #Display the logo on the top of center
        try:
            pil_image = Image.open("logo.png")
            self.logo_img = ctk.CTkImage(light_image=pil_image, dark_image=pil_image, size=(120, 100))
            logo_label = ctk.CTkLabel(card, text="", image=self.logo_img)
            logo_label.place(relx=0.5, y=50, anchor="center")
        except Exception:
            pass

        #Display main title and subtitle
        ctk.CTkLabel(
            card, text="System Login", font=("Segoe UI", 26, "bold"), text_color="#1A1A1A"
        ).place(relx=0.5, y=100, anchor="center")

        ctk.CTkLabel(
            card, text="Enter your credentials to continue", font=("Segoe UI", 13), text_color="#6E7781"
        ).place(relx=0.5, y=140, anchor="center")
        #Places the Username label
        ctk.CTkLabel(
            card, text="Username", font=("Segoe UI", 13, "bold"), text_color="#333333"
        ).place(x=60, y=180)
        self.username_entry = ctk.CTkEntry(
            card, width=360, height=42, corner_radius=10,
            placeholder_text="Enter your username", font=("Segoe UI", 13)
        )
        self.username_entry.place(x=60, y=210)

        #Place the Password label
        ctk.CTkLabel(
            card, text="Password", font=("Segoe UI", 13, "bold"), text_color="#333333"
        ).place(x=60, y=270)
        self.password_entry = ctk.CTkEntry(
            card, width=360, height=42, corner_radius=10,
            placeholder_text="Enter your password", show="•", font=("Segoe UI", 13)
        )
        self.password_entry.place(x=60, y=300)
        #Login button
        ctk.CTkButton(
            card, text="Login", width=360, height=45, corner_radius=10,
            font=("Segoe UI", 15, "bold"), fg_color="#2563EB", hover_color="#1D4ED8",
            cursor="hand2", command=self.verify_login
        ).place(x=60, y=380)
        # Sign up button
        ctk.CTkButton(
            card, text="Don't have an account? Sign Up as Customer", font=("Segoe UI", 12, "underline"),
            fg_color="transparent", text_color="#2563EB", hover_color="#F3F4F6",
            cursor="hand2", command=self.show_signup_screen
        ).place(relx=0.5, y=470, anchor="center")

    def show_signup_screen(self):
        #Displays the Sign Up (Registration) form card
        self.clear_window()
        self.root.title("Movie Recommendation - Sign Up")

        card = ctk.CTkFrame(
            self.root, width=480, height=520, corner_radius=20,
            fg_color="#AECFFB", border_width=1, border_color="#ABCDF9"
        )
        card.place(relx=0.5, rely=0.5, anchor="center")

        #Places the centered heading and subtitle
        ctk.CTkLabel(
            card, text="Create New Account", font=("Segoe UI", 26, "bold"), text_color="#1A1A1A"
        ).place(relx=0.5, y=55, anchor="center")
        
        ctk.CTkLabel(
            card, text="Sign up to explore recommendations", font=("Segoe UI", 13), text_color="#6E7781"
        ).place(relx=0.5, y=95, anchor="center")

        # create username and password and saves them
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

        #Sign up button and call register_user function when clicked
        ctk.CTkButton(
            card, text="Sign Up", width=360, height=45, corner_radius=10,
            font=("Segoe UI", 15, "bold"), fg_color="#16A34A", hover_color="#15803D",
            cursor="hand2", command=self.register_user
        ).place(x=60, y=345)

        #Back to Login button , return to login page
        ctk.CTkButton(
            card, text="Back to Login", font=("Segoe UI", 12, "underline"),
            fg_color="transparent", text_color="#2563EB", hover_color="#F3F4F6",
            cursor="hand2", command=self.show_login_screen
        ).place(relx=0.5, y=430, anchor="center")

     #Customer Register
    
    def register_user(self):
        #Validates input, registers a customer user, and writes to JSON
        username = self.new_username_entry.get().strip().lower()
        password = self.new_password_entry.get().strip()

        is_valid, error_msg = self.validate_credentials(username, password, require_password=True)
        #if false, it will show an error pop-up with error message
        if not is_valid:
            messagebox.showerror("Validation Error", error_msg)
            return
        #Checks whether username is already a key in self.users
        if username in self.users:
            messagebox.showerror("Error", "Username already exists. Please choose another.")
            return
        #add the new customer and save it
        self.users[username] = {"password": password, "role": "customer"}
        self.save_users(self.users)

        messagebox.showinfo("Success", "Account created successfully! Please log in.")
        self.show_login_screen()

    def verify_login(self):
        #Authenticates user and routes to admin or customer
        username = self.username_entry.get().strip().lower()
        password = self.password_entry.get().strip()

        #if username and password are correct, then it will go to dashboard according the role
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

            elif role == "admin":
                from admin import Admin

                admin_app = Admin(
                    root=self.root,
                    users=self.users,
                    movies=self.movies,
                    user_favorites=self.user_favorites,
                    launch_login=False,
                )

                admin_app.current_username = username
                admin_app.show_admin_dashboard(username)
            
        #if not correct, it will show the message
        else:
            messagebox.showerror("Error", "Invalid username or password.")

if __name__ == "__main__":
    Movies()