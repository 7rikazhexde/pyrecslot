"""A plain window over the whole screen, so that nothing of the desktop is filmed or recorded.

Started and ended by film.py.
"""

import tkinter as tk

root = tk.Tk()
root.title("pyrecslot-backdrop")
root.overrideredirect(True)
root.configure(bg="#101418", cursor="arrow")
root.geometry(f"{root.winfo_screenwidth()}x{root.winfo_screenheight()}+0+0")
root.attributes("-topmost", True)
root.after(150_000, root.destroy)  # never longer than a take
root.mainloop()
