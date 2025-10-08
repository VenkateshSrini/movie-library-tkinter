import tkinter as tk
from data.colors import COLORS
from PIL import Image, ImageTk
import os

class MovieDetail:
    """Page to hold movie detail."""

    # TODO - define the init method
    def __init__(self, windows, bg_color, imdbID=None, movies=[], relief=tk.SUNKEN, side=tk.LEFT):
        self.frame = tk.Frame(windows, name='movieDetail', bg=bg_color, relief=relief)
        self.imdbID = imdbID
        self.movies = movies
        self.side = side
        self.movie = {}
        # TODO - call the add_frame method
        self.add_frame()

    def add_frame(self):
        self.add_content()
        self.add_page_title('Movie Detail')
        self.frame.pack(side=self.side, fill=tk.BOTH, expand=True)

    def add_page_title(self, title):
        if self.imdbID != None:
            lbl = tk.Label(self.frame, text=self.movie['Title'], height=3,
                           bg=COLORS.BLACK, fg=COLORS.WHITE, font=('Arial', 12, 'bold'))
            lbl.grid(row=0, column=0, columnspan=8, padx=1, pady=(0, 8), sticky='we')
        else:
            lbl = tk.Label(self.frame, text=title, height=3,
                       bg=COLORS.BLACK, fg=COLORS.WHITE, font=('Arial', 12, 'bold'))
            lbl.pack(fill=tk.BOTH, padx=(1, 0))


    def add_content(self):
        if self.imdbID != None:
            self.render_image()
            self.get_movie()
            self.render_keys()
            self.render_values()
        else:
            pass
    
    def __get_images_poster_file_path(self, large_poster_file_name):
        """Get the absolute path to the images directory"""
        current_dir = os.path.dirname(os.path.abspath(__file__))
        # Go up two levels: home -> page -> study, then into images
        poster_large_dir = os.path.join(current_dir, '..', '..', 'images','posters_large',large_poster_file_name)
        return os.path.abspath(poster_large_dir)
    def render_image(self):
        # TODO - render the large image
        try:
            poster_image_path = self.__get_images_poster_file_path(f'{self.imdbID}.jpg')
            
        except Exception as e:
            poster_image_path = self.__get_images_poster_file_path('no_image.jpg')
            
        finally:
            img_loader = Image.open(poster_image_path)
            image_render = ImageTk.PhotoImage(img_loader)
            lbl_img = tk.Label(self.frame, image=image_render, bg=COLORS.ORANGE)
            lbl_img.image = image_render  # keep a reference!
            lbl_img.grid(row=1, column=0, pady=(0, 10), columnspan=2)

    def get_movie(self):
        # TODO - assign the incoming movie to self.movie (you will look in self.movies list)
        self.movie = next(( selected_movie for selected_movie in self.movies if selected_movie['imdbID'] == self.imdbID), None)

    def render_keys(self):
        for i, key in enumerate(self.movie.keys()):
            txt = str(key)
            lbl = tk.Label(self.frame, text=txt, height=2, width=12, anchor='w')
            self.fill_bg(lbl, i)
            lbl.grid(row=i+2, column=0, padx=(10, 1))

    def fill_bg(self, widget, i):
        # check if the row (i) is odd
        if i % 2 == 1:
            widget.configure(bg=COLORS.LIST_ODD_LINE)
        else:
            widget.configure(bg=COLORS.LIST_EVEN_LINE)

    def render_values(self):
        # TODO - render the values
        for i, value in enumerate(self.movie.values()):
            txt = str(value)
            lbl = tk.Label(self.frame, text=txt, height=2, width=80, anchor='w',
                           font=("Arial", 10))
            self.fill_bg(lbl, i)
            lbl.grid(row=i+2, column=1, padx=(0, 8))