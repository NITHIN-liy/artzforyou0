import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
from tkinter import font as tkFont
from PIL import Image, ImageDraw, ImageTk
from collections import defaultdict

class Viblez:
    users = {}
    profiles = {}
    posts = {}
    followers = defaultdict(set)
    following = defaultdict(set)
    chats = defaultdict(list)
    active_user = None
    root = None

    @classmethod
    def customize_button(cls, button):
        button.configure(
            bg='#1C3F95', fg='white', font=('Arial', 12, 'bold'),
            relief='flat', bd=0, cursor='hand2'
        )
        button.configure(highlightthickness=0)

    @classmethod
    def customize_follow_button(cls, button):
        button.configure(
            bg='#1C3F95', fg='white', font=('Arial', 12, 'bold'),
            relief='flat', bd=0, cursor='hand2'
        )
        button.configure(highlightthickness=0)

    @classmethod
    def customize_following_button(cls, button):
        button.configure(
            bg='black', fg='white', font=('Arial', 12, 'bold'),
            relief='flat', bd=0, cursor='hand2'
        )
        button.configure(highlightthickness=0)

    @classmethod
    def set_dark_theme_label(cls, label):
        label.configure(fg='#E0E0E0', font=('Arial', 14))

    @classmethod
    def set_dark_theme_entry(cls, entry):
        entry.configure(bg='#1E1E1E', fg='white', insertbackground='white',
                       relief='solid', bd=1, highlightthickness=0)
        entry.configure(highlightbackground='#3A3A3A')

    @classmethod
    def set_dark_theme_text(cls, text_widget):
        text_widget.configure(bg='#1E1E1E', fg='white', insertbackground='white',
                             relief='solid', bd=1, highlightthickness=0)
        text_widget.configure(highlightbackground='#3A3A3A')

    @classmethod
    def create_frame(cls, title):
        frame = tk.Toplevel()
        frame.title(title)
        frame.state('zoomed')  # Maximize
        frame.configure(bg='#0A0A0A')
        frame.protocol("WM_DELETE_WINDOW", lambda: frame.destroy())
        return frame

    @classmethod
    def draw_profile_icon(cls, color_hex, size):
        img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        color_rgb = tuple(int(color_hex.lstrip('#')[i:i+2], 16) for i in (0, 2, 4))
        draw.ellipse([0, 0, size, size], fill=color_rgb)
        draw.ellipse([0, 0, size-1, size-1], outline='gray', width=1)
        return ImageTk.PhotoImage(img)

    @classmethod
    def draw_camera_icon(cls, size, video):
        img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        if video:
            draw.rectangle([5, 8, 25, 22], fill='green')
            draw.polygon([[25, 13], [29, 15], [25, 17]], fill='green')
        else:
            draw.rectangle([5, 8, 25, 22], fill='blue')
            draw.line([25, 14, 28, 17], fill='blue', width=2)
        draw.rectangle([5, 8, 25, 22], outline='gray', width=1)
        return ImageTk.PhotoImage(img)

    @classmethod
    def draw_camera_real_icon(cls, size):
        img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        draw.rectangle([6, 8, 24, 22], fill='darkgray')
        draw.rectangle([6, 8, 24, 22], outline='gray', width=1)
        draw.ellipse([10, 12, 16, 18], fill='lightgray')
        return ImageTk.PhotoImage(img)

    @classmethod
    def draw_emoji_icon(cls, size):
        img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        draw.ellipse([0, 0, size, size], fill='yellow')
        draw.ellipse([0, 0, size-1, size-1], outline='black', width=1)
        draw.ellipse([size//4, size//3, size//4+3, size//3+3], fill='black')
        draw.ellipse([size*2//3, size//3, size*2//3+3, size//3+3], fill='black')
        draw.arc([size//4, size//2, size//4+size//2, size//2+size//3], 0, -180, fill='black', width=2)
        return ImageTk.PhotoImage(img)

    @classmethod
    def chat_key(cls, a, b):
        ab = sorted([a, b])
        return f"{ab[0]}_{ab[1]}"

    @classmethod
    def _keyboard_action(cls, key, target):
        if key == 'Back':
            current = target.get()
            if current:
                target.delete(0, tk.END)
                target.insert(0, current[:-1])
        else:
            target.insert(tk.END, key)

    @classmethod
    def _backspace(cls, target):
        current = target.get()
        if current:
            target.delete(0, tk.END)
            target.insert(0, current[:-1])

    @classmethod
    def create_on_screen_keyboard(cls, target_entry):
        kb_frame = tk.Frame(bg='#222222')
        keys = [
            'Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P',
            'A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L', 'Back',
            'Z', 'X', 'C', 'V', 'B', 'N', 'M', '.', '@', '_',
            '1', '2', '3', '4', '5', '6', '7', '8', '9', '0'
        ]
        
        for key in keys:
            btn = tk.Button(kb_frame, text=key, font=('Arial', 14, 'bold'),
                          bg='#222222', fg='white', relief='flat', bd=1,
                          command=lambda k=key: cls._keyboard_action(k, target_entry))
            btn.pack(side='left', padx=2, pady=2, fill='both', expand=True)
        return kb_frame

    @classmethod
    def create_numeric_keyboard(cls, target_entry):
        kb_frame = tk.Frame(bg='#222222')
        keys = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '+', '-',
                '*', '/', '%', '=', '(', ')', '[', ']', '{', '}', '<', '>']
        
        for key in keys:
            btn = tk.Button(kb_frame, text=key, font=('Arial', 14, 'bold'),
                          bg='#222222', fg='white', relief='flat', bd=1,
                          command=lambda k=key: target_entry.insert(tk.END, k))
            btn.pack(side='left', padx=2, pady=2, fill='both', expand=True)
        
        back_btn = tk.Button(kb_frame, text='Back', font=('Arial', 14, 'bold'),
                           bg='#222222', fg='white', relief='flat', bd=1,
                           command=lambda: cls._backspace(target_entry))
        back_btn.pack(side='left', padx=2, pady=2, fill='both', expand=True)
        
        space_btn = tk.Button(kb_frame, text='Space', font=('Arial', 14, 'bold'),
                            bg='#222222', fg='white', relief='flat', bd=1,
                            command=lambda: target_entry.insert(tk.END, ' '))
        space_btn.pack(side='left', padx=2, pady=2, fill='both', expand=True)
        return kb_frame

    @classmethod
    def show_user_details_dialog(cls, user):
        up = cls.profiles.get(user)
        if not up:
            return
        
        dialog = tk.Toplevel()
        dialog.title("Account Details")
        dialog.configure(bg='#0A0A0A')
        dialog.geometry("400x300")
        dialog.transient(cls.root)
        dialog.grab_set()
        
        icon = cls.draw_profile_icon('#FFA500', 60)
        icon_label = tk.Label(dialog, image=icon, bg='#0A0A0A')
        icon_label.pack(pady=10)
        
        details_frame = tk.Frame(dialog, bg='#0A0A0A')
        details_frame.pack(pady=10, padx=20, fill='both', expand=True)
        
        tk.Label(details_frame, text=f"User: {up.username}", 
                fg='#E0E0E0', bg='#0A0A0A', font=('Arial', 12)).pack(anchor='w')
        tk.Label(details_frame, text=f"Name: {up.name}", 
                fg='#E0E0E0', bg='#0A0A0A', font=('Arial', 12)).pack(anchor='w')
        tk.Label(details_frame, text=f"Age: {up.age}", 
                fg='#E0E0E0', bg='#0A0A0A', font=('Arial', 12)).pack(anchor='w')
        tk.Label(details_frame, text=f"Category: {up.category}", 
                fg='#E0E0E0', bg='#0A0A0A', font=('Arial', 12)).pack(anchor='w')
        tk.Label(details_frame, text=f"Description: {up.description}", 
                fg='#E0E0E0', bg='#0A0A0A', font=('Arial', 12)).pack(anchor='w')
        
        tk.Button(dialog, text="Close", command=dialog.destroy,
                 bg='#1C3F95', fg='white', font=('Arial', 12, 'bold')).pack(pady=10)

class UserProfile:
    def __init__(self, username, name, age, phone, category, description=""):
        self.username = username
        self.name = name
        self.age = age
        self.phone = phone
        self.category = category
        self.description = description
        self.user_posts = []
        self.comments_received = []

    def add_post(self, post_title):
        self.user_posts.append(post_title)

    def get_user_posts(self):
        return self.user_posts

    def get_posts_count(self):
        return len(self.user_posts)

    def add_comment(self, comment):
        self.comments_received.append(comment)

    def get_comments_received(self):
        return self.comments_received

class Post:
    def __init__(self, title, owner):
        self.title = title
        self.owner = owner
        self.likes = 0
        self.comments = []
        self.users_who_liked = set()

    def add_comment(self, comment):
        self.comments.append(comment)

    def get_comments(self):
        return self.comments

    def add_like(self, user):
        if user not in self.users_who_liked:
            self.users_who_liked.add(user)
            self.likes += 1

    def remove_like(self, user):
        if user in self.users_who_liked:
            self.users_who_liked.remove(user)
            self.likes -= 1

    def has_user_liked(self, user):
        return user in self.users_who_liked

# Screen functions
def show_login_screen():
    frame = Viblez.create_frame("Login or Register")
    
    tk.Button(frame, text="Login", command=lambda: [frame.destroy(), show_login_form()],
             bg='#1C3F95', fg='white', font=('Arial', 12, 'bold')).place(x=690, y=250, width=150, height=50)
    tk.Button(frame, text="Register", command=lambda: [frame.destroy(), show_register_form()],
             bg='#1C3F95', fg='white', font=('Arial', 12, 'bold')).place(x=690, y=340, width=150, height=50)
    tk.Label(frame, text="--- OR ---", fg='#E0E0E0', bg='#0A0A0A').place(x=690, y=400, width=150, height=50)
    tk.Button(frame, text="Exit", command=frame.quit,
             bg='#1C3F95', fg='white', font=('Arial', 12, 'bold')).place(x=690, y=460, width=150, height=50)

def show_login_form():
    frame = Viblez.create_frame("Login")
    
    tk.Label(frame, text="Email or Phone:", fg='#E0E0E0', bg='#0A0A0A').place(x=550, y=300, width=150, height=30)
    identifier_entry = tk.Entry(frame, bg='#1E1E1E', fg='white', insertbackground='white')
    identifier_entry.place(x=690, y=300, width=150, height=50)
    
    tk.Label(frame, text="Password:", fg='#E0E0E0', bg='#0A0A0A').place(x=550, y=400, width=100, height=30)
    password_entry = tk.Entry(frame, show="*", bg='#1E1E1E', fg='white', insertbackground='white')
    password_entry.place(x=690, y=400, width=150, height=50)
    
    def login():
        identifier = identifier_entry.get()
        password = password_entry.get()
        if identifier in Viblez.users and Viblez.users[identifier] == password:
            Viblez.active_user = identifier
            Viblez.followers.setdefault(identifier, set())
            Viblez.following.setdefault(identifier, set())
            messagebox.showinfo("Success", "Login successful!")
            frame.destroy()
            show_home_page()
        else:
            messagebox.showerror("Error", "Login failed. Please register.")
            frame.destroy()
            show_register_form()
    
    tk.Button(frame, text="Login", command=login, bg='#1C3F95', fg='white', font=('Arial', 12, 'bold')).place(x=690, y=500, width=150, height=50)
    tk.Button(frame, text="Back", command=lambda: [frame.destroy(), show_login_screen()],
             bg='#1C3F95', fg='white', font=('Arial', 12, 'bold')).place(x=690, y=600, width=150, height=50)

def show_register_form():
    frame = Viblez.create_frame("Register")
    
    tk.Label(frame, text="Email or Phone:", fg='#E0E0E0', bg='#0A0A0A').place(x=550, y=200, width=150, height=30)
    identifier_entry = tk.Entry(frame, bg='#1E1E1E', fg='white', insertbackground='white')
    identifier_entry.place(x=690, y=200, width=150, height=50)
    
    tk.Label(frame, text="Password:", fg='#E0E0E0', bg='#0A0A0A').place(x=550, y=300, width=100, height=30)
    password_entry = tk.Entry(frame, show="*", bg='#1E1E1E', fg='white', insertbackground='white')
    password_entry.place(x=690, y=300, width=150, height=50)
    
    def register():
        identifier = identifier_entry.get()
        password = password_entry.get()
        if identifier in Viblez.users:
            messagebox.showerror("Error", "User already registered.")
        else:
            Viblez.profiles[identifier] = UserProfile(identifier, "", 0, "", "")
            Viblez.users[identifier] = password
            Viblez.followers[identifier] = set()
            Viblez.following[identifier] = set()
            messagebox.showinfo("Success", "Registration successful!")
            frame.destroy()
            show_login_screen()
    
    tk.Button(frame, text="Register", command=register, bg='#1C3F95', fg='white', font=('Arial', 12, 'bold')).place(x=690, y=400, width=150, height=50)
    tk.Button(frame, text="Back", command=lambda: [frame.destroy(), show_login_screen()],
             bg='#1C3F95', fg='white', font=('Arial', 12, 'bold')).place(x=690, y=500, width=150, height=50)

def show_home_page():
    frame = Viblez.create_frame("Home Page")
    y_pos = 250
    
    def logout():
        Viblez.active_user = None
        frame.destroy()
        show_login_screen()
    
    btn_commands = [
        ("Create Profile", lambda: [frame.destroy(), show_create_profile_screen()]),
        ("View Profile", lambda: [frame.destroy(), show_profile_screen()]),
        ("Upload Post", lambda: [frame.destroy(), show_upload_post_screen()]),
        ("View Posts", lambda: [frame.destroy(), show_posts_screen()]),
        ("Check Accounts", lambda: [frame.destroy(), show_check_accounts_screen()]),
        ("Chat", lambda: [frame.destroy(), show_following_accounts_screen()]),
        ("Logout", logout)
    ]
    
    for text, cmd in btn_commands:
        tk.Button(frame, text=text, command=cmd,
                 bg='#1C3F95', fg='white', font=('Arial', 12, 'bold')).place(x=690, y=y_pos, width=150, height=50)
        y_pos += 90

# Placeholder functions for other screens (implement similarly)
def show_create_profile_screen():
    messagebox.showinfo("Info", "Create Profile screen - implement fields for name, age, etc.")

def show_profile_screen():
    messagebox.showinfo("Info", "Profile screen - displays user profile data")

def show_upload_post_screen():
    messagebox.showinfo("Info", "Upload Post screen - enter post title")

def show_posts_screen():
    messagebox.showinfo("Info", "View Posts screen - list all posts")

def show_check_accounts_screen():
    messagebox.showinfo("Info", "Check Accounts - follow/unfollow users")

def show_following_accounts_screen():
    messagebox.showinfo("Info", "Chat - select users to chat with")

if __name__ == "__main__":
    Viblez.root = tk.Tk()
    Viblez.root.withdraw()
    show_login_screen()
    Viblez.root.mainloop()
