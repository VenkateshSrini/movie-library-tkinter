import tkinter as tk
from PIL import Image, ImageTk

from data.colors import COLORS
import os

class Home:
    """It creates the Home Page."""

    # TODO - define the init method
    def __init__(self, window, bg_color, relief=tk.SUNKEN, side=tk.LEFT):
        self.side = side
        self.frame = tk.Frame(window, name='home', bg=bg_color, relief=relief)
        self.bg_color = bg_color
        self.frame_content()
        self.add_frame()
    def add_frame(self):
        self.frame.pack(side=self.side, fill=tk.BOTH, expand=True)

    def frame_content(self):
        course = tk.Label(self.frame,
                          text='Python Hands-On',
                          font=('Helvetica', 18, 'bold'),
                          fg=COLORS.BLACK,
                          bg=self.bg_color)
        course.place(x=315, y=50)

        instructor = tk.Label(self.frame,
                          text='(Musa Arda)',
                          font=('Helvetica', 18, 'bold'),
                          fg=COLORS.BLACK,
                          bg=self.bg_color)
        instructor.place(x=344, y=105)

        # TODO - render the image
        self.render_image()

        project = tk.Label(self.frame,
                              text='Capstone Project - Movie Library with Tkinter',
                              font=('Helvetica', 18, 'bold'),
                              fg=COLORS.WHITE,
                              bg=COLORS.BLACK)
        project.place(x=140, y=765)

    def render_image(self):
        image_path = self.__get_image_file_path('python_logo.png')
        load = Image.open(image_path)
        render = ImageTk.PhotoImage(load)
        img_lb = tk.Label(self.frame, image=render, bg=self.bg_color)
        img_lb.image = render
        img_lb.place(x=136, y=180)
    def __get_images_path(self):
        """Get the absolute path to the images directory"""
        # Get current file directory: Movie_Library_ASSIGNMENT/page/home/
        current_dir = os.path.dirname(os.path.abspath(__file__))
        # Go up two levels: home -> page -> Movie_Library_ASSIGNMENT
        project_dir = os.path.join(current_dir, '..', '..')
        # Join with images directory
        images_dir = os.path.join(project_dir, 'images')
        return os.path.abspath(images_dir)

    def __get_image_file_path(self, filename):
        """Get the full path to a specific image file"""
        return os.path.join(self.__get_images_path(), 'home', filename)
