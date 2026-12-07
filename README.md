# Movie Recommendation System

## 1. Project Overview

The Movie Recommendation System is a Python-based desktop application developed using CustomTkinter. It provides an interactive platform for users to browse movies, view movie information, search for movies, manage their favourite movies, and submit ratings.

The system also includes an Admin module that allows administrators to manage movie information, upload movie posters and banners, and maintain the movie catalog.

## 2. Technologies Used

- **Python** – Main programming language.
- **CustomTkinter** – Used to create the graphical user interface (GUI).
- **Tkinter** – Used for message boxes and file selection dialogs.
- **Pillow (PIL)** – Used to load and display movie posters, banners, and images.
- **JSON** – Used for storing user information, movie information, banner settings, and other application data.

## 3. System Features

### 3.1 Admin Module

The Admin module provides the following functions:

- **Admin Dashboard** – Displays the movie catalog.
- **Add Movie** – Allows administrators to add new movies with their title, genre, year, description, poster, and banner.
- **Edit Movie** – Allows administrators to update existing movie information and images.
- **Delete Movie** – Allows administrators to remove movies from the catalog with a confirmation message.
- **Manage Movies** – Displays the available movies and provides access to movie management functions.
- **Search Movies** – Allows administrators to search for movies by title or genre.
- **Manage Banner** – Allows administrators to select and change the featured movie banner.
- **Input Validation** – Checks required fields, movie titles, duplicate entries, and year values before saving movie information.

### 3.2 Customer Module

The Customer module provides the following functions:

- **Customer Dashboard** – Displays the available movies in the catalog.
- **Search Movies** – Allows customers to search for movies.
- **Genre Filtering** – Allows customers to filter movies by genre.
- **Movie Introduction** – Displays detailed movie information, including its poster, title, genre, year, description, and rating.
- **Favourite Movies** – Allows customers to add movies to and manage their favourite list.
- **Movie Rating** – Allows customers to submit ratings for movies.
- **Customer Profile** – Allows customers to view and update their profile information.

## 4. Project File Structure

The project contains the following main files and folders:

| File / Folder | Description |
|---|---|
| `Movie.py` | Contains the shared movie-related functions and data management methods. |
| `admin.py` | Contains the Admin module and movie management functions. |
| `customer.py` | Contains the Customer module and customer-related functions. |
| `users_db.json` | Stores user account information. |
| `movies_db.json` | Stores movie information, including ratings and vote counts. |
| `banner_db.json` | Stores the currently selected banner movie. |
| `movie_posters/` | Stores movie poster and banner image files. |
| `logo.png` | Application logo. |

## 5. Installation and Setup

### Requirements

- Python
- CustomTkinter
- Pillow

### Install Required Libraries

Open the terminal and execute:

```bash
pip install customtkinter Pillow
```

### Run the Application

1. Open the project folder in Visual Studio Code.
2. Ensure that all required Python files, JSON files, and image folders are available.
3. Select the Python interpreter with the required libraries installed.
4. Run the main application Python file to launch the system.

## 6. Data Storage

The application uses JSON files to store and manage information.

- `users_db.json` stores user account information.
- `movies_db.json` stores movie details and rating information.
- `banner_db.json` stores the selected banner movie.

Movie images are stored separately in the `movie_posters` folder. This allows the application to load the corresponding images when displaying movie information.

## 7. Notes

- Ensure that the required JSON files and image folders are available before running the application.
- Do not manually rename or delete movie image files while they are being referenced by the movie database.
- Ensure that the required Python libraries are installed in the selected Python environment.
