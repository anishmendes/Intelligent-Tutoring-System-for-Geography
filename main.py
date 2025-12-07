import tkinter as tk
from tkinter import messagebox, ttk, Radiobutton, Frame, Canvas
from PIL import ImageTk, Image
import random
from ontology_loader import load_quiz_data
from quiz_logic import Quiz

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🌍 Geography ITS: World Capitals")
        self.root.geometry("700x600")
        self.root.configure(bg="#f8f9fa")
        self.theme = "light"
        self.current_q = None
        self.var = tk.StringVar()
        self.questions = load_quiz_data("geography_quiz.owl")
        if not self.questions:
            messagebox.showerror("Error", "No questions loaded. Run generate_owl.py.")
            return
        self.quiz = Quiz(self.questions)
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.setup_ui()
        self.load_question()
        self.apply_theme()

    def apply_theme(self):
        if self.theme == "dark":
            bg = "#2c3e50"
            fg = "#ecf0f1"
            btn_bg = "#34495e"
            self.root.configure(bg=bg)
            self.style.configure("TButton", background=btn_bg, foreground=fg)
            self.style.configure("Horizontal.TProgressbar", background="#34495e")
        else:
            bg = "#f8f9fa"
            fg = "#2c3e50"
            btn_bg = "#3498db"
            self.root.configure(bg=bg)
            self.style.configure("TButton", background=btn_bg, foreground=fg)
            self.style.configure("Horizontal.TProgressbar", background="#3498db")
        self.update_theme_recursive(self.root)

    def update_theme_recursive(self, parent):
        bg = "#2c3e50" if self.theme == "dark" else "#f8f9fa"
        fg = "#ecf0f1" if self.theme == "dark" else "#2c3e50"
        for child in parent.winfo_children():
            try:
                child.configure(bg=bg, fg=fg)  # Skip if unsupported
            except tk.TclError:
                pass  # Ignore for ttk/progress
            self.update_theme_recursive(child)

    def setup_ui(self):
        # Theme toggle
        toggle_btn = tk.Button(self.root, text="🌙 Dark Mode", command=self.toggle_theme)
        toggle_btn.pack(side=tk.TOP, anchor=tk.NE, padx=10, pady=5)

        # Header (centered)
        header = tk.Label(self.root, text="🌍 World Capitals Quiz", font=("Arial", 20, "bold"))
        header.pack(pady=15)

        # Progress + Score (centered)
        progress_frame = Frame(self.root)
        progress_frame.pack(pady=10)
        self.progress = ttk.Progressbar(progress_frame, length=500, mode="determinate")
        self.progress.pack(anchor="center")
        self.score_label = tk.Label(progress_frame, text="Score: 0/10", font=("Arial", 14, "bold"))
        self.score_label.pack(anchor="center")

        # Main frame (centered)
        self.main_frame = Frame(self.root)
        self.main_frame.pack(expand=True, fill=tk.BOTH, pady=20)

        # Feedback (centered)
        self.feedback_label = tk.Label(self.root, text="", font=("Arial", 12), wraplength=650)
        self.feedback_label.pack(pady=10)

        # Submit (centered)
        self.next_btn = ttk.Button(self.root, text="Submit Answer", command=self.submit_and_next)
        self.next_btn.pack(pady=20, anchor="center")

        # Confetti (hidden)
        self.confetti_canvas = Canvas(self.root, width=700, height=100, highlightthickness=0)
        self.confetti_canvas.pack_forget()

    def toggle_theme(self):
        self.theme = "dark" if self.theme == "light" else "light"
        self.apply_theme()

    def load_question(self):
        self.current_q = self.quiz.get_current_question()
        if self.current_q:
            # Progress
            prog_val = (self.quiz.current / self.quiz.total) * 100
            self.progress["value"] = prog_val

            # Clear
            for widget in self.main_frame.winfo_children():
                widget.destroy()
            self.var.set("")

            # Flag (centered)
            try:
                img = ImageTk.PhotoImage(Image.open(f"flags/{self.current_q['country'].lower().replace(' ', '_')}.png").resize((100, 60)))
                img_label = tk.Label(self.main_frame, image=img)
                img_label.image = img
                img_label.pack(anchor="center")
            except:
                pass

            # Question (centered)
            q_label = tk.Label(self.main_frame, text=self.current_q['question'], font=("Arial", 16), wraplength=600)
            q_label.pack(anchor="center", pady=10)

            # Options (grid, centered)
            options_frame = Frame(self.main_frame)
            options_frame.pack(anchor="center", expand=True)
            for idx, opt in enumerate(self.current_q['options']):
                rb = Radiobutton(options_frame, text=opt, variable=self.var, value=str(idx), font=("Arial", 11), selectcolor="#e8f5e8")
                rb.grid(row=idx//2, column=idx%2, sticky=tk.W, padx=10, pady=5)

            self.next_btn.config(text="Submit Answer", state="normal")
            # Fade-in
            self.main_frame.alpha = 0
            self.fade_in(1)

        else:
            self.end_quiz()

    def fade_in(self, alpha):
        self.main_frame.alpha = min(1, self.main_frame.alpha + 0.1)
        if self.main_frame.alpha < 1:
            self.root.after(50, lambda: self.fade_in(self.main_frame.alpha))

    def submit_and_next(self):
        if not self.var.get():
            messagebox.showwarning("Select", "Choose an option!")
            return

        selected_idx = int(self.var.get())
        self.quiz.submit_answer(selected_idx)
        q = self.current_q
        is_correct = selected_idx == q['correct_idx']
        msg = 'Correct! 🎉' if is_correct else f'Incorrect. Correct: {q["options"][q["correct_idx"]]} 📚'
        self.feedback_label.config(text=msg, fg="green" if is_correct else "red")

        # Highlight score update
        self.score_label.config(text=f"Score: {self.quiz.get_score()}", fg="green" if is_correct else "red")
        self.root.after(1000, lambda: self.score_label.config(fg="#34495e" if self.theme == "light" else "#ecf0f1"))

        if self.quiz.is_complete():
            self.next_btn.config(text="Finish Quiz", command=self.end_quiz)
            if self.quiz.score >= 8:
                self.show_confetti()
        else:
            self.next_btn.config(state="disabled")
            self.root.after(2000, self.advance)

    def advance(self):
        self.load_question()

    def show_confetti(self):
        self.confetti_canvas.pack(pady=10, anchor="center")
        colors = ["red", "blue", "green", "yellow", "purple"]
        for _ in range(50):
            x, y = random.randint(0, 700), random.randint(0, 100)
            self.confetti_canvas.create_oval(x, y, x+5, y+5, fill=random.choice(colors))
        self.root.after(3000, self.confetti_canvas.pack_forget)

    def end_quiz(self):
        feedback = self.quiz.get_feedback()
        messagebox.showinfo("Quiz Complete", f"🎉 Final Score: {self.quiz.get_score()}\n\n{feedback}\n\nReview in Protégé for ontology details!")
        self.root.quit()

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()