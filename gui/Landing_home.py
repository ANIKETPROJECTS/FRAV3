import tkinter as tk
from tkinter import ttk, font, filedialog
import sys
import os


# Add parent directory to path to import app.py
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


# Import PIL for image handling
try:
    from PIL import Image, ImageTk
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False


from app import ProjectManager


class LandingPage:
    def __init__(self, root):
        self.root = root
        self.root.title("Welcome to Vidhyut")
        self.root.geometry("1400x900")
        self.root.state('zoomed')  # Maximize window
       
        # Initialize project manager
        self.project_manager = ProjectManager()
       
        # Color scheme
        self.header_bg = "#3d5a6c"
        self.sidebar_bg = "#2c3e50"
        self.content_bg = "#e8e8e8"
        self.card_bg = "#ffffff"
        self.button_color = "#2196F3"
        self.button_hover = "#1976D2"
        self.sidebar_hover = "#34495e"
       
        # Create UI
        self.create_sidebar()
        self.create_header()
        self.create_content()
   
    def create_sidebar(self):
        """Create the left sidebar with navigation links"""
        sidebar_frame = tk.Frame(self.root, bg=self.sidebar_bg, width=200)
        sidebar_frame.pack(side=tk.LEFT, fill=tk.Y)
        sidebar_frame.pack_propagate(False)
       
        # Logo area
        logo_container = tk.Frame(sidebar_frame, bg=self.sidebar_bg)
        logo_container.pack(pady=(30, 40))
       
        # Load logo image - path is gui/assets/logovd.png
        logo_loaded = False
       
        try:
            # Get the direct path to logo in gui/assets folder
            current_dir = os.path.dirname(os.path.abspath(__file__))
            logo_path = os.path.join(current_dir, "assets", "Group 4.png")
           
            print(f"Loading logo from: {logo_path}")
           
            if os.path.exists(logo_path):
                # Use Tkinter's built-in PhotoImage (works for PNG without Pillow)
                self.logo_photo = tk.PhotoImage(file=logo_path)
               
                # Subsample to resize if too large (reduce by factor)
                width = self.logo_photo.width()
                height = self.logo_photo.height()
               
                # Calculate subsample factor to fit in sidebar (max 160px width)
                if width > 160:
                    factor = width // 160 + 1
                    self.logo_photo = self.logo_photo.subsample(factor, factor)
                
                logo_label = tk.Label(
                    logo_container,
                    image=self.logo_photo,
                    bg=self.sidebar_bg
                )
                logo_label.pack()
                logo_loaded = True
                print("Logo loaded successfully!")
            else:
                print(f"Logo file not found at: {logo_path}")
               
        except Exception as e:
            print(f"Error loading logo: {e}")
       
        # Fallback to text if image not loaded
        if not logo_loaded:
            logo_label = tk.Label(
                logo_container,
                text="Vidhyut",
                font=("Arial", 18, "bold"),
                bg=self.sidebar_bg,
                fg="white"
            )
            logo_label.pack()
       
        # Navigation links
        self.create_nav_link(sidebar_frame, "Home", self.go_home)
        self.create_nav_link(sidebar_frame, "Learn", self.go_learn)
       
        # Separator line
        separator = tk.Frame(sidebar_frame, bg="#4a5f7a", height=1)
        separator.pack(fill=tk.X, padx=20, pady=15)
       
        # License link
        self.create_nav_link(sidebar_frame, "License", self.go_license)
   
    def create_nav_link(self, parent, text, command):
        """Create a navigation link in sidebar"""
        link_frame = tk.Frame(parent, bg=self.sidebar_bg)
        link_frame.pack(fill=tk.X, pady=5)
       
        # Try to load icon for the link (only PNG/GIF supported, NOT SVG)
        icon_photo = None
        try:
            current_dir = os.path.dirname(os.path.abspath(__file__))
           
            # Map link names to their PNG icon files
            icon_map = {
                "Home": "home.png",      # Use home.png instead of SVG
                "Learn": "reading-book.png",    # Use learn.png instead of SVG
                "License": "certificate.png" # Use license.png instead of SVG
            }
           
            if text in icon_map:
                icon_path = os.path.join(current_dir, "assets", icon_map[text])
                print(f"Looking for {text} icon at: {icon_path}")
               
                # Only try to load if file exists and is PNG/GIF (NOT SVG)
                if os.path.exists(icon_path) and icon_path.lower().endswith(('.png', '.gif')):
                    icon_photo = tk.PhotoImage(file=icon_path)
                    # Resize icon to 20x20 if needed
                    if icon_photo.width() > 20:
                        factor = icon_photo.width() // 20 + 1
                        icon_photo = icon_photo.subsample(factor, factor)
                else:
                    print(f"Icon not found or not PNG/GIF: {icon_path}")
        except Exception as e:
            print(f"Could not load icon for {text}: {e}")
       
        link_button = tk.Button(
            link_frame,
            text=f"  {text}" if not icon_photo else text,  # Add spacing if no icon
            image=icon_photo if icon_photo else None,
            compound=tk.LEFT if icon_photo else None,
            font=("Arial", 12),
            bg=self.sidebar_bg,
            fg="white",
            activebackground=self.sidebar_hover,
            activeforeground="white",
            relief=tk.FLAT,
            cursor="hand2",
            anchor="w",
            padx=30,
            pady=10,
            command=command
        )
        link_button.pack(fill=tk.X)
       
        # Keep reference to icon image to prevent garbage collection
        if icon_photo:
            link_button.image = icon_photo
       
        # Hover effect
        link_button.bind("<Enter>", lambda e: link_button.config(bg=self.sidebar_hover))
        link_button.bind("<Leave>", lambda e: link_button.config(bg=self.sidebar_bg))
   
    def create_header(self):
        """Create the header section with title"""
        # Main container for header and content
        main_container = tk.Frame(self.root, bg=self.header_bg)
        main_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
       
        # Header frame
        self.header_frame = tk.Frame(main_container, bg=self.header_bg, height=200)
        self.header_frame.pack(fill=tk.X)
        self.header_frame.pack_propagate(False)
       
        # Title - Line 1: "Vidhyut" (bold)
        title_font_bold = font.Font(family="Arial", size=44, weight="bold")
        title_label1 = tk.Label(
            self.header_frame,
            text="Vidhyut",
            font=title_font_bold,
            bg=self.header_bg,
            fg="white"
        )
        title_label1.pack(pady=(35, 0))
       
        # Title - Line 2: "Decoding Transformer Health" (normal/lighter)
        title_font_normal = font.Font(family="Arial", size=34, weight="normal")
        title_label2 = tk.Label(
            self.header_frame,
            text="Decoding Transformer Health",
            font=title_font_normal,
            bg=self.header_bg,
            fg="white"
        )
        title_label2.pack(pady=(3, 15))
       
        # Store main container for content
        self.main_container = main_container
   
    def create_content(self):
        """Create the main content area"""
        content_frame = tk.Frame(self.main_container, bg=self.content_bg)
        content_frame.pack(fill=tk.BOTH, expand=True)
       
        # Button and dropdown area
        button_area = tk.Frame(content_frame, bg=self.content_bg)
        button_area.pack(pady=(30, 10))
       
        # Main Application button
        main_button = tk.Button(
            button_area,
            text="Go to Main Application",
            font=("Arial", 13),
            bg=self.button_color,
            fg="white",
            activebackground=self.button_hover,
            activeforeground="white",
            relief=tk.FLAT,
            cursor="hand2",
            padx=32,
            pady=10,
            command=self.go_to_main_application
        )
        main_button.pack()
       
        # Hover effect
        main_button.bind("<Enter>", lambda e: main_button.config(bg=self.button_hover))
        main_button.bind("<Leave>", lambda e: main_button.config(bg=self.button_color))
       
        # Dropdown menu with custom styling
        dropdown_frame = tk.Frame(content_frame, bg=self.content_bg)
        dropdown_frame.pack(pady=(10, 20))
       
        dropdown_label = tk.Label(
            dropdown_frame,
            text="Select Mode:",
            font=("Arial", 11),
            bg=self.content_bg,
            fg="#333333"
        )
        dropdown_label.pack(side=tk.LEFT, padx=(0, 10))
       
        # Create custom style for combobox to remove highlight
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Custom.TCombobox',
                       fieldbackground='white',
                       background='white',
                       selectbackground='white',
                       selectforeground='black')
       
        self.mode_var = tk.StringVar()
        mode_dropdown = ttk.Combobox(
            dropdown_frame,
            textvariable=self.mode_var,
            values=["Cloud", "Device"],
            width=20,
            state="readonly",
            font=("Arial", 11),
            style='Custom.TCombobox'
        )
        mode_dropdown.pack(side=tk.LEFT)
        mode_dropdown.set("Cloud")
       
        # Bind dropdown selection to function
        mode_dropdown.bind("<<ComboboxSelected>>", self.on_mode_selected)
       
        # Remove focus after selection to clear highlight
        def on_click(event):
            content_frame.focus()
        mode_dropdown.bind("<<ComboboxSelected>>", lambda e: [self.on_mode_selected(e), content_frame.focus()])
       
        # Recent Projects title
        projects_title = tk.Label(
            content_frame,
            text="Recent Projects",
            font=("Arial", 24, "bold"),
            bg=self.content_bg,
            fg="#333333"
        )
        projects_title.pack(pady=(25, 18))
       
        # Projects container - LEFT ALIGNED
        projects_container = tk.Frame(content_frame, bg=self.content_bg)
        projects_container.pack(anchor="w", padx=40, pady=10)
       
        # Get projects from app.py
        projects = self.project_manager.get_recent_projects()
       
        # Create project cards
        for i, project in enumerate(projects):
            self.create_project_card(projects_container, project, i)
   
    def create_project_card(self, parent, project, index):
        """Create a project card - LEFT ALIGNED"""
        # Card frame with border
        card_frame = tk.Frame(
            parent,
            bg=self.card_bg,
            relief=tk.SOLID,
            borderwidth=1,
            highlightbackground="#cccccc",
            highlightthickness=1,
            width=280,
            height=130
        )
        card_frame.grid(row=index, column=0, padx=10, pady=12, sticky="w")
        card_frame.grid_propagate(False)
       
        # Inner padding frame
        inner_frame = tk.Frame(card_frame, bg=self.card_bg)
        inner_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=18)
       
        # Project name
        name_label = tk.Label(
            inner_frame,
            text=project["name"],
            font=("Arial", 16, "bold"),
            bg=self.card_bg,
            fg="#000000",
            anchor="w"
        )
        name_label.pack(anchor="w")
       
        # Project description
        desc_label = tk.Label(
            inner_frame,
            text=project["description"],
            font=("Arial", 11),
            bg=self.card_bg,
            fg="#666666",
            anchor="w",
            wraplength=240,
            justify="left"
        )
        desc_label.pack(anchor="w", pady=(5, 12))
       
        # Bottom row with status and button
        bottom_frame = tk.Frame(inner_frame, bg=self.card_bg)
        bottom_frame.pack(fill=tk.X, side=tk.BOTTOM)
       
        # Status label
        status_label = tk.Label(
            bottom_frame,
            text=f"Status: {project['status']}",
            font=("Arial", 9),
            bg=self.card_bg,
            fg="#999999"
        )
        status_label.pack(side=tk.LEFT)
       
        # View Details button
        view_button = tk.Button(
            bottom_frame,
            text="View Details",
            font=("Arial", 10),
            bg=self.button_color,
            fg="white",
            activebackground=self.button_hover,
            activeforeground="white",
            relief=tk.FLAT,
            cursor="hand2",
            padx=18,
            pady=6,
            command=lambda p=project: self.view_project_details(p)
        )
        view_button.pack(side=tk.RIGHT)
       
        # Button hover effect
        view_button.bind("<Enter>", lambda e: view_button.config(bg=self.button_hover))
        view_button.bind("<Leave>", lambda e: view_button.config(bg=self.button_color))
       
        # Card hover effect
        def on_enter(e):
            card_frame.config(highlightbackground="#999999", highlightthickness=2)
       
        def on_leave(e):
            card_frame.config(highlightbackground="#cccccc", highlightthickness=1)
       
        card_frame.bind("<Enter>", on_enter)
        card_frame.bind("<Leave>", on_leave)
   
    # Navigation functions
    def on_mode_selected(self, event):
        """Handle dropdown selection"""
        selected_mode = self.mode_var.get()
       
        if selected_mode == "Cloud":
            self.handle_cloud_mode()
        elif selected_mode == "Device":
            self.handle_device_mode()
   
    def handle_cloud_mode(self):
        """Handle Cloud mode selection - Connect to cloud"""
        print("Cloud mode selected - Connecting to cloud services...")
        # Add your actual cloud connection logic here
        # For example:
        # - Authenticate with cloud service
        # - Load cloud projects
        # - Sync data with cloud
        self.show_message("Cloud Mode", "Cloud mode activated!\n\nConnecting to cloud services...")
   
    def handle_device_mode(self):
        """Handle Device mode selection - Open file explorer"""
        print("Device mode selected - Opening file explorer...")
       
        # Open file dialog to browse files
        file_path = filedialog.askopenfilename(
            title="Select a file from your device",
            filetypes=[
                ("All Files", "*.*"),
                ("Text Files", "*.txt"),
                ("CSV Files", "*.csv"),
                ("Excel Files", "*.xlsx *.xls"),
                ("PDF Files", "*.pdf"),
                ("Image Files", "*.png *.jpg *.jpeg *.gif")
            ]
        )
       
        if file_path:
            print(f"Selected file: {file_path}")
            file_name = os.path.basename(file_path)
            self.show_message("Device Mode", f"File selected:\n{file_name}\n\nPath: {file_path}")
        else:
            print("No file selected")
            # Don't show message if user cancels
   
    def go_home(self):
        """Navigate to home"""
        print("Navigating to Home...")
        self.show_message("Home", "You are already on the home page")
   
    def go_learn(self):
        """Navigate to learn section"""
        print("Navigating to Learn...")
        self.show_message("Learn", "Opening learning resources...")
   
    def go_license(self):
        """Navigate to license"""
        print("Navigating to License...")
        self.show_message("License", "Opening license information...")
   
   


    def go_to_main_application(self):
        """
        Navigate to main application - ONLY opens Main_page.py
        """
        mode = self.mode_var.get()
        print(f"Navigating to Main Application in {mode} mode...")


        try:
            import Main_page


            # Close window
            self.root.destroy()


            # Start main page
            Main_page.main()


        except ImportError as e:
            print(f"Error: Could not import Main_page.py - {e}")
            self.show_message(
                "Error",
                "Could not load Main Application.\n\n"
                f"Error: {e}"
            )


        except Exception as e:
            print(f"Error launching Main Application: {e}")
            self.show_message(
                "Error",
                f"Error launching Main Application:\n\n{e}"
            )


   
    def view_project_details(self, project):
        """View details of a specific project"""
        print(f"Viewing details for: {project['name']}")
        self.show_message("Project Details", f"Opening {project['name']}...")
   
    def show_message(self, title, message):
        """Show a simple message window"""
        msg_window = tk.Toplevel(self.root)
        msg_window.title(title)
        msg_window.geometry("400x150")
        msg_window.transient(self.root)
        msg_window.grab_set()
       
        msg_label = tk.Label(
            msg_window,
            text=message,
            font=("Arial", 12),
            pady=30
        )
        msg_label.pack()
       
        ok_button = tk.Button(
            msg_window,
            text="OK",
            font=("Arial", 11),
            bg=self.button_color,
            fg="white",
            padx=30,
            pady=8,
            command=msg_window.destroy
        )
        ok_button.pack()




def main():
    root = tk.Tk()
    app = LandingPage(root)
    root.mainloop()


if __name__ == "__main__":
    main()