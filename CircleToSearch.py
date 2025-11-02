import tkinter as tk
from PIL import ImageGrab, ImageTk
import keyboard
import threading


class CircleToSearch:
    def __init__(self):
        self.root = None
        self.canvas = None
        self.screenshot = None
        self.drawing = False
        self.start_x = None
        self.start_y = None
        self.current_shape = None
        self.shapes = []
        
    def capture_screen(self):
        """Capture the entire screen"""
        return ImageGrab.grab()
    
    def activate(self):
        """Activate the circle to search overlay"""
        # Create fullscreen transparent window
        self.root = tk.Tk()
        self.root.attributes('-fullscreen', True)
        self.root.attributes('-topmost', True)
        self.root.attributes('-alpha', 0.3)  # Semi-transparent
        self.root.configure(bg='black')
        
        # Capture screenshot
        screenshot = self.capture_screen()
        
        # Create canvas
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        self.canvas = tk.Canvas(
            self.root,
            width=screen_width,
            height=screen_height,
            bg='black',
            highlightthickness=0,
            cursor='cross'
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # Convert screenshot to PhotoImage and display
        screenshot = screenshot.resize((screen_width, screen_height))
        self.screenshot = ImageTk.PhotoImage(screenshot)
        self.canvas.create_image(0, 0, anchor=tk.NW, image=self.screenshot)
        
        # Bind mouse events
        self.canvas.bind('<ButtonPress-1>', self.on_mouse_down)
        self.canvas.bind('<B1-Motion>', self.on_mouse_drag)
        self.canvas.bind('<ButtonRelease-1>', self.on_mouse_up)
        
        # Bind keyboard events
        self.root.bind('<Escape>', self.deactivate)
        
        # Add instruction text
        self.canvas.create_text(
            screen_width // 2,
            30,
            text="Draw circles or shapes on the screen. Press ESC to exit.",
            font=('Arial', 16, 'bold'),
            fill='white',
            tags='instruction'
        )
        
        self.root.mainloop()
    
    def on_mouse_down(self, event):
        """Start drawing when mouse button is pressed"""
        self.drawing = True
        self.start_x = event.x
        self.start_y = event.y
        
    def on_mouse_drag(self, event):
        """Draw the shape while dragging"""
        if self.drawing:
            # Remove previous temporary shape
            if self.current_shape:
                self.canvas.delete(self.current_shape)
            
            # Calculate circle/oval bounds
            x1 = min(self.start_x, event.x)
            y1 = min(self.start_y, event.y)
            x2 = max(self.start_x, event.x)
            y2 = max(self.start_y, event.y)
            
            # Draw oval (circle if dragged evenly)
            self.current_shape = self.canvas.create_oval(
                x1, y1, x2, y2,
                outline='#00FF00',  # Bright green
                width=3,
                tags='shape'
            )
    
    def on_mouse_up(self, event):
        """Finalize the shape when mouse is released"""
        if self.drawing:
            self.drawing = False
            if self.current_shape:
                self.shapes.append(self.current_shape)
                self.current_shape = None
    
    def deactivate(self, event=None):
        """Close the overlay"""
        if self.root:
            self.root.quit()
            self.root.destroy()
            self.root = None
            self.canvas = None
            self.shapes = []
    
    def wait_for_hotkey(self):
        """Wait for Ctrl+Space to activate"""
        print("Circle to Search is running...")
        print("Press Ctrl+Space to activate")
        print("Press Ctrl+Q to quit the application")
        
        # Register hotkeys
        keyboard.add_hotkey('ctrl+space', self.activate)
        keyboard.add_hotkey('ctrl+q', self.quit_app)
        
        # Keep the program running
        keyboard.wait()
    
    def quit_app(self):
        """Quit the entire application"""
        print("Quitting Circle to Search...")
        if self.root:
            self.deactivate()
        keyboard.unhook_all()
        exit()


def main():
    app = CircleToSearch()
    app.wait_for_hotkey()


if __name__ == "__main__":
    main()
