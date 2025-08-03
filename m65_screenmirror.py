import os.path
from subprocess import run, DEVNULL
from tempfile import TemporaryDirectory
from time import monotonic
from tkinter import Tk, PhotoImage, Label

delay = 1

def get_image():
    global image, kbdbuf
    args = ['m65', '-S'+fn]
    if kbdbuf:
        args.append('-t'+kbdbuf)
    process = run(args, stdout=DEVNULL, stderr=DEVNULL)
    kbdbuf = ""
    image = PhotoImage(file=fn)

def update():
    global last
    get_image()
    label.configure(image=image)
    now = monotonic()
    tk.title('m65_screenmirror %.3f fps' % (1.0/(now-last),))
    last = now
    tk.after(delay, update)

def type(str):
    global kbdbuf
    kbdbuf += str
    
def onKeyPress(key):
    if key.keysym == 'Return':
        type("~M")
    elif key.keysym == 'Escape':
        type("~C")
    elif key.keysym == 'Down':
        type("~D")
    elif key.keysym == 'Up':
        type("~U")
    elif key.keysym == 'Left':
        type("~L")
    elif key.keysym == 'Right':
        type("~R")
    elif key.keysym == 'Home':
        type("~H")
    elif key.keysym == 'Delete':
        type("~T")
    elif key.keysym == 'F1':
        type("~1")
    elif key.keysym == 'F3':
        type("~3")
    elif key.keysym == 'F5':
        type("~5")
    elif key.keysym == 'F7':
        type("~7")
    elif key.char:
        type(key.char)

with TemporaryDirectory() as tmp:
    fn = os.path.join(tmp, "screenshot.png")
    kbdbuf = ""
    tk = Tk()
    last = monotonic()
    get_image()
    label = Label(image=image)
    label.pack()
    tk.bind('<KeyPress>', onKeyPress)
    tk.after(50, update)
    tk.mainloop()
