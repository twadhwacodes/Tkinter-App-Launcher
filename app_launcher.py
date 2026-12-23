import tkinter as tk
import webbrowser

# Function to open URLs
def open_app(url):
    webbrowser.open(url)

# Initialize the main window
root = tk.Tk()
root.title("My App Launcher")
root.geometry("400x300")
root.configure(bg="light blue")

# Add a title label
title_label = tk.Label(
    root, 
    text="Quick App Launcher", 
    font=("Arial", 16, "bold"), 
    bg="#f0f0f0", 
    fg="#333333"
)
title_label.pack(pady=20)

# Dictionary of apps/websites you want to include (Name: URL)
apps = {
    "Google": "https://www.google.com",
    "YouTube": "https://www.youtube.com",
    "GitHub": "https://www.github.com",
    "Wikipedia": "https://www.wikipedia.org"
}

# Dynamically create buttons for each app
for app_name, url in apps.items():
    button = tk.Button(
        root, 
        text=f"Open {app_name}", 
        font=("Arial", 11),
        width=20,
        height=1,
        bg="#4CAF50",  # Green background
        fg="white",    # White text
        activebackground="#45a049", # Darker green when clicked
        activeforeground="white",
        cursor="hand2", # Changes cursor to a hand pointer
        # Using a lambda function to pass the specific URL to the function
        command=lambda u=url: open_app(u)
    )
    button.pack(pady=8)

# Run the GUI application
root.mainloop()
