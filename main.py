"""
This is the main file of Movie Library:
Pages:
    1- Home
    2- Movie List
    3- Movie Detail

https://www.imdb.com/chart/top/
"""

from widget import Window, LeftFrame, RightFrame

if __name__ == '__main__':

    # Root Window
    # TODO - Create the root object by calling Window class
    root = Window("Movie Library")

    # LEFT FRAME
    # TODO - Create the left frame by calling LeftFrame class
    left_frame = LeftFrame(root.window,"left_frame")
    left_frame.add_frame()  # Add frame to window first
    left_frame.add_menus()  # Then add button to frame
    # RIGHT FRAME
    # TODO - Create the right frame by calling RightFrame class
    right_frame = RightFrame(root.window,"right_frame")
   
    # start root window -> mainloop()
    # TODO - start the main window (root)
    root.start_method()

