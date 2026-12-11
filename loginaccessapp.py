import tkinter as tk

root = tk.Tk()
root.title("Login System")
root.geometry("350x300")

correct_username = "admin"
correct_password = "python123"

tk.Label(root, text="username:").pack()
username_entry = tk.Entry(root)
username_entry.pack()

tk.Label(root, text="password:").pack()
password_entry = tk.Entry(root, show="*")
password_entry.pack() 
result_label = tk.Label(root, text="")
result_label.pack()

def login():
    username = username_entry.get()
    password = password_entry.get()

    if username == correct_username and password == correct_password:
     result_label.config(text="login succesful", fg="green")
    elif username == correct_username: 
     result_label.config(text="incorrect password", fg="red")
    else:
     result_label.config(text="access denied", fg="red")

 
tk.Button(root, text="Login", command=login).pack(pady=15)

tk.Label(root, text="username: admin / password: python123").pack()

result = tk.Label(root, text="")
result.pack()

root.mainloop()