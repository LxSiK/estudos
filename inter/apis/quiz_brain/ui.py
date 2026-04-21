from tkinter import *
from quiz_brain import QuizBrain

THEME_COLOR = "#375362"

class QuizInterface:
    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain
        self.root = Tk()
        self.root.title('Quiz')
        self.root.config(padx=20, pady=20, bg=THEME_COLOR)
        
        self.score_label = Label(text=f'Score: {self.quiz.score}', fg='white', bg=THEME_COLOR)
        self.score_label.grid(row=0, column=1)
        
        self.canvas = Canvas(width=300, height=250, bg='white')
        self.question_text = self.canvas.create_text(150, 125, text=f'', font=('Arial', 20, 'italic'),fill=THEME_COLOR, width=280)
        self.canvas.grid(row=1, column=0, columnspan=2, pady=50)
        
        true_png = PhotoImage(file='images/true.png')
        self.true_button = Button(image=true_png, command=self.true_pressed, highlightthickness=0)
        self.true_button.grid(row=2, column=0)

        false_png = PhotoImage(file='images/false.png')
        self.false_button = Button(image=false_png, command=self.false_pressed, highlightthickness=0)
        self.false_button.grid(row=2, column=1)
        
        self.get_next_question()
        self.root.mainloop()
    
    def get_next_question(self):
        self.canvas.config(bg='white')
        if self.quiz.still_has_questions():
            self.score_label.config(text=f'Score: {self.quiz.score}')
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.question_text, text=q_text)
        else:
            self.canvas.itemconfig(self.question_text, text="You've reached the end of the quiz!")
            self.true_button.config(state='disabled')
            self.false_button.config(state='disabled')

    def false_pressed(self):
        self.get_feedback(self.quiz.check_answer('False'))

    def true_pressed(self):
        self.get_feedback(self.quiz.check_answer('True'))

    def get_feedback(self, is_right: bool):
        if is_right:
            self.canvas.config(bg='green')
        else:
            self.canvas.config(bg='red')
        
        self.root.after(1000, self.get_next_question)