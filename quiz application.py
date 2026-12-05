import tkinter as tk
from tkinter import messagebox
import random

# ---------------------------------------------------------------
# Question bank: (question, [options A-D], correct letter)
# ---------------------------------------------------------------
questions = [
    ("What does CPU stand for?",
     ["A. Central Processing Unit", "B. Computer Personal Unit", "C. Central Program Utility", "D. Control Processing User"], "A"),

    ("Which part is called the brain of the computer?",
     ["A. RAM", "B. CPU", "C. Monitor", "D. Keyboard"], "B"),

    ("How many bits make one byte?",
     ["A. 4", "B. 16", "C. 8", "D. 32"], "C"),

    ("Which of these is an input device?",
     ["A. Monitor", "B. Printer", "C. Speaker", "D. Keyboard"], "D"),

    ("Which of these is an output device?",
     ["A. Monitor", "B. Mouse", "C. Scanner", "D. Keyboard"], "A"),

    ("What does RAM stand for?",
     ["A. Read Access Memory", "B. Random Access Memory", "C. Run Access Module", "D. Random Application Memory"], "B"),

    ("Which memory is temporary?",
     ["A. ROM", "B. Hard Disk", "C. RAM", "D. DVD"], "C"),

    ("Which of these is an operating system?",
     ["A. Python", "B. HTML", "C. MySQL", "D. Windows"], "D"),

    ("Which language is mainly used to create web page structure?",
     ["A. HTML", "B. Python", "C. SQL", "D. C"], "A"),

    ("Which symbol is used for comments in Python?",
     ["A. //", "B. #", "C. <!--", "D. **"], "B"),

    ("Which extension is used for Python files?",
     ["A. .java", "B. .html", "C. .py", "D. .cpp"], "C"),

    ("Which function displays output in Python?",
     ["A. input()", "B. type()", "C. print()", "D. show()"], "C"),

    ("Which function accepts user input in Python?",
     ["A. print()", "B. input()", "C. display()", "D. output()"], "B"),

    ("Which data type stores whole numbers in Python?",
     ["A. int", "B. str", "C. float", "D. bool"], "A"),

    ("Which operator is used for equality comparison in Python?",
     ["A. =", "B. ==", "C. !=", "D. +="], "B"),

    ("Which operator is used for logical AND?",
     ["A. or", "B. not", "C. and", "D. is"], "C"),

    ("Which keyword is used to define a function in Python?",
     ["A. function", "B. define", "C. fun", "D. def"], "D"),

    ("Which collection stores data in key-value pairs in Python?",
     ["A. List", "B. Tuple", "C. Dictionary", "D. Set"], "C"),

    ("Which data structure follows FIFO?",
     ["A. Stack", "B. Queue", "C. Tree", "D. Graph"], "B"),

    ("Which data structure follows LIFO?",
     ["A. Queue", "B. Array", "C. Stack", "D. Linked List"], "C"),

    ("Which language is known as a programming language?",
     ["A. HTML", "B. CSS", "C. Python", "D. XML"], "C"),

    ("Who developed the Python programming language?",
     ["A. Dennis Ritchie", "B. Guido van Rossum", "C. James Gosling", "D. Bjarne Stroustrup"], "B"),

    ("Which company developed Java?",
     ["A. Microsoft", "B. Apple", "C. Sun Microsystems", "D. IBM"], "C"),

    ("Which language is used to style web pages?",
     ["A. CSS", "B. SQL", "C. Python", "D. C"], "A"),

    ("What does URL stand for?",
     ["A. Uniform Resource Locator", "B. Universal Record Link", "C. User Resource Location", "D. Uniform Reference Link"], "A"),

    ("Which protocol is commonly used to access websites?",
     ["A. FTP", "B. HTTP", "C. SMTP", "D. POP3"], "B"),

    ("Which protocol provides secure web communication?",
     ["A. HTTP", "B. FTP", "C. HTTPS", "D. SMTP"], "C"),

    ("What does IP stand for in networking?",
     ["A. Internet Protocol", "B. Internal Program", "C. Information Process", "D. Internet Provider"], "A"),

    ("Which device connects multiple devices within a network?",
     ["A. Scanner", "B. Switch", "C. Printer", "D. Monitor"], "B"),

    ("Which network covers a small geographical area?",
     ["A. WAN", "B. MAN", "C. LAN", "D. GAN"], "C"),

    ("What does WWW stand for?",
     ["A. World Wide Web", "B. Web World Window", "C. Wide World Website", "D. World Web Work"], "A"),

    ("Which of these is a web browser?",
     ["A. MySQL", "B. Google Chrome", "C. Python", "D. Windows"], "B"),

    ("Which of these is a search engine?",
     ["A. Linux", "B. Firefox", "C. Google", "D. Java"], "C"),

    ("What does DBMS stand for?",
     ["A. Database Management System", "B. Data Backup Management Software", "C. Digital Base Memory System", "D. Database Machine Service"], "A"),

    ("Which language is used to manage relational databases?",
     ["A. HTML", "B. SQL", "C. CSS", "D. JavaScript"], "B"),

    ("Which SQL command retrieves data?",
     ["A. INSERT", "B. UPDATE", "C. SELECT", "D. DELETE"], "C"),

    ("Which SQL command adds new records?",
     ["A. INSERT", "B. SELECT", "C. DROP", "D. ALTER"], "A"),

    ("Which SQL command removes a table?",
     ["A. UPDATE", "B. DELETE", "C. SELECT", "D. DROP"], "D"),

    ("What is a primary key?",
     ["A. A duplicate value", "B. A unique identifier for a record", "C. A table name", "D. A database password"], "B"),

    ("Which database is commonly used with PHP?",
     ["A. MySQL", "B. Photoshop", "C. PowerPoint", "D. Notepad"], "A"),

    ("Which of these is an example of an open-source operating system?",
     ["A. Windows", "B. macOS", "C. Linux", "D. iOS"], "C"),

    ("Which number system uses only 0 and 1?",
     ["A. Decimal", "B. Binary", "C. Octal", "D. Hexadecimal"], "B"),

    ("What is the decimal value of binary 10?",
     ["A. 1", "B. 2", "C. 10", "D. 4"], "B"),

    ("Which number system uses base 16?",
     ["A. Binary", "B. Decimal", "C. Octal", "D. Hexadecimal"], "D"),

    ("What is the base of the decimal number system?",
     ["A. 2", "B. 8", "C. 10", "D. 16"], "C"),

    ("Which of these is a storage device?",
     ["A. Keyboard", "B. Hard Disk", "C. Mouse", "D. Monitor"], "B"),

    ("Which memory is non-volatile?",
     ["A. RAM", "B. Cache", "C. ROM", "D. Register"], "C"),

    ("What does GUI stand for?",
     ["A. Graphical User Interface", "B. General Utility Internet", "C. Global User Information", "D. Graphical Unit Input"], "A"),

    ("Which of these is an example of application software?",
     ["A. Windows", "B. Linux", "C. MS Word", "D. BIOS"], "C"),

    ("Which language is commonly used for Android app development?",
     ["A. Java", "B. HTML", "C. SQL", "D. CSS"], "A"),

    ("Which programming concept allows a class to inherit properties from another class?",
     ["A. Encapsulation", "B. Inheritance", "C. Compilation", "D. Debugging"], "B"),

    ("Which OOP concept hides internal implementation details?",
     ["A. Inheritance", "B. Polymorphism", "C. Abstraction", "D. Looping"], "C"),

    ("What is an object in object-oriented programming?",
     ["A. An instance of a class", "B. A programming error", "C. A database", "D. A loop"], "A"),

    ("Which keyword is used to create a class in Python?",
     ["A. object", "B. class", "C. create", "D. def"], "B"),

    ("Which loop executes while a condition is true?",
     ["A. for", "B. if", "C. while", "D. switch"], "C"),

    ("Which statement is used for decision-making in Python?",
     ["A. if", "B. print", "C. import", "D. return"], "A"),

    ("Which keyword stops a loop immediately?",
     ["A. continue", "B. break", "C. pass", "D. exit"], "B"),

    ("Which keyword skips the current loop iteration?",
     ["A. break", "B. return", "C. continue", "D. stop"], "C"),

    ("What is the result of 10 // 3 in Python?",
     ["A. 3", "B. 3.33", "C. 1", "D. 4"], "A"),

    ("What is the result of 10 % 3 in Python?",
     ["A. 3", "B. 1", "C. 0", "D. 2"], "B"),

    ("Which function returns the length of a list?",
     ["A. count()", "B. size()", "C. len()", "D. length()"], "C"),

    ("Which method adds an item to the end of a list?",
     ["A. append()", "B. add()", "C. insertEnd()", "D. push()"], "A"),

    ("Which Python data type cannot be changed after creation?",
     ["A. List", "B. Dictionary", "C. Set", "D. Tuple"], "D"),

    ("Which method converts a string to lowercase?",
     ["A. upper()", "B. lower()", "C. capitalize()", "D. title()"], "B"),

    ("Which operator is used for exponentiation in Python?",
     ["A. ^", "B. //", "C. **", "D. %"], "C"),

    ("What does IDE stand for?",
     ["A. Integrated Development Environment", "B. Internet Data Engine", "C. Internal Development Extension", "D. Integrated Database Editor"], "A"),

    ("Which of these is a version control system?",
     ["A. MySQL", "B. Git", "C. HTML", "D. Linux"], "B"),

    ("Which platform is commonly used to host Git repositories?",
     ["A. GitHub", "B. Google Maps", "C. YouTube", "D. Gmail"], "A"),

    ("What is debugging?",
     ["A. Writing documentation", "B. Finding and fixing errors", "C. Installing software", "D. Designing a website"], "B"),

    ("What is an algorithm?",
     ["A. A step-by-step procedure to solve a problem", "B. A computer virus", "C. A storage device", "D. A programming language"], "A"),

    ("Which of these is a flowchart symbol for a decision?",
     ["A. Rectangle", "B. Oval", "C. Diamond", "D. Parallelogram"], "C"),

    ("Which phase comes first in the software development life cycle?",
     ["A. Testing", "B. Requirement analysis", "C. Maintenance", "D. Deployment"], "B"),

    ("What is software testing used for?",
     ["A. Finding defects", "B. Increasing screen brightness", "C. Formatting text", "D. Creating hardware"], "A"),

    ("Which type of software protects a computer from malware?",
     ["A. Compiler", "B. Antivirus", "C. Browser", "D. Editor"], "B"),

    ("What is phishing?",
     ["A. A type of computer hardware", "B. A method of stealing information through deceptive messages or websites", "C. A programming language", "D. A database operation"], "B"),

    ("What does OTP stand for?",
     ["A. One Time Password", "B. Online Transfer Process", "C. Open Text Program", "D. One Type Protocol"], "A"),

    ("Which is a strong password practice?",
     ["A. Using your name", "B. Using 123456", "C. Using a unique combination of characters", "D. Sharing passwords"], "C"),

    ("What is cloud computing?",
     ["A. Storing and accessing computing services over the internet", "B. Repairing computer hardware", "C. Creating a local folder", "D. Printing documents"], "A"),

    ("Which of these is a cloud storage service?",
     ["A. Google Drive", "B. Notepad", "C. Calculator", "D. Paint"], "A"),

    ("What does AI stand for?",
     ["A. Automated Internet", "B. Artificial Intelligence", "C. Advanced Input", "D. Application Integration"], "B"),

    ("Which field focuses on enabling computers to learn from data?",
     ["A. Machine Learning", "B. Web Designing", "C. Networking", "D. Word Processing"], "A"),

    ("What does API stand for?",
     ["A. Application Programming Interface", "B. Applied Program Internet", "C. Automatic Processing Input", "D. Application Process Integration"], "A"),

    ("Which of these is a JavaScript framework?",
     ["A. React", "B. MySQL", "C. Apache", "D. Linux"], "A"),

    ("Which symbol is commonly used to end a statement in Java?",
     ["A. :", "B. ;", "C. #", "D. ,"], "B"),

    ("Which keyword is used to create an object in Java?",
     ["A. class", "B. import", "C. new", "D. public"], "C"),

    ("Which of these is a markup language?",
     ["A. Python", "B. Java", "C. HTML", "D. C++"], "C"),

    ("Which HTML tag is used for the largest heading by default?",
     ["A. <h6>", "B. <head>", "C. <h1>", "D. <p>"], "C"),

    ("Which HTML tag creates a hyperlink?",
     ["A. <img>", "B. <a>", "C. <link>", "D. <p>"], "B"),

    ("Which CSS property changes text color?",
     ["A. font-size", "B. background", "C. color", "D. margin"], "C"),

    ("Which of these is a relational database?",
     ["A. MySQL", "B. HTML", "C. CSS", "D. Python"], "A"),

    ("What is a database table made up of?",
     ["A. Slides and pages", "B. Rows and columns", "C. Images and videos", "D. Files and folders"], "B"),

    ("Which SQL clause filters records?",
     ["A. ORDER BY", "B. GROUP BY", "C. WHERE", "D. SELECT"], "C"),

    ("Which SQL command modifies existing records?",
     ["A. INSERT", "B. UPDATE", "C. CREATE", "D. DROP"], "B"),

    ("What is a foreign key?",
     ["A. A key that links related tables", "B. A key used to start a computer", "C. A duplicate table", "D. A database password"], "A"),

    ("Which network topology connects all devices to a central device?",
     ["A. Ring", "B. Bus", "C. Star", "D. Mesh"], "C"),

    ("Which device forwards data between different networks?",
     ["A. Router", "B. Keyboard", "C. Printer", "D. Scanner"], "A"),

    ("What does DNS do?",
     ["A. Converts domain names into IP addresses", "B. Stores computer files", "C. Protects the keyboard", "D. Creates passwords"], "A"),

    ("Which protocol is used to send emails?",
     ["A. SMTP", "B. HTTP", "C. FTP", "D. DHCP"], "A"),

    ("Which of these is an example of malware?",
     ["A. Spreadsheet", "B. Computer virus", "C. Web browser", "D. Operating system"], "B"),

    ("What is a compiler?",
     ["A. A tool that translates source code into another form, often machine code", "B. A device used to store data", "C. A web browser", "D. A network cable"], "A"),

    ("Which of these is an example of system software?",
     ["A. MS Word", "B. PowerPoint", "C. Operating system", "D. Calculator app"], "C")
]

# ---------------------------------------------------------------
# Settings and colours
# ---------------------------------------------------------------
TOTAL = 10
LETTERS = ["A", "B", "C", "D"]

BG = "#F2F5FA"       # window background
CARD = "#FFFFFF"     # white card
DARK = "#183153"     # headings
BLUE = "#2563EB"     # main buttons
GREEN = "#16834A"
RED = "#C62828"
ORANGE = "#D97706"
GREY = "#6B7280"

# ---------------------------------------------------------------
# Quiz data
# ---------------------------------------------------------------
selected_questions = []
user_answers = []      # one letter per question ("" = not answered)
current_question = 0

root = tk.Tk()
root.title("Computer Science Quiz")
root.geometry("820x640")
root.configure(bg=BG)
root.resizable(False, False)

# One shared variable for the radio buttons ("" = nothing selected)
answer = tk.StringVar(master=root, value="")

# Widgets that change between questions
question_label = None
question_number = None
radio_buttons = []
previous_button = None
next_button = None


def clear_screen():
    for widget in root.winfo_children():
        widget.destroy()


# ---------------------------------------------------------------
# Answer handling
# ---------------------------------------------------------------
def save_answer():
    """Save the selected option for the current question."""
    user_answers[current_question] = answer.get()


def show_question():
    """Show the current question and restore its saved answer."""
    data = selected_questions[current_question]

    question_number.config(text=f"Question {current_question + 1} of {TOTAL}")
    question_label.config(text=data[0])

    for i in range(4):
        radio_buttons[i].config(text=data[1][i])

    answer.set(user_answers[current_question])

    previous_button.config(state="disabled" if current_question == 0 else "normal")
    next_button.config(state="disabled" if current_question == TOTAL - 1 else "normal")


def previous_question():
    global current_question
    save_answer()
    if current_question > 0:
        current_question -= 1
        show_question()


def next_question():
    global current_question
    save_answer()
    if current_question < TOTAL - 1:
        current_question += 1
        show_question()


def submit_quiz():
    save_answer()

    unanswered = user_answers.count("")
    if unanswered > 0:
        ok = messagebox.askyesno(
            "Submit Quiz",
            f"You have {unanswered} unanswered question(s).\nSubmit anyway?")
        if not ok:
            return

    show_result()


# ---------------------------------------------------------------
# Result screen
# ---------------------------------------------------------------
def show_result():
    # Marks only for an exact match with the correct answer
    score = sum(1 for i in range(TOTAL)
                if user_answers[i] == selected_questions[i][2])

    clear_screen()

    frame = tk.Frame(root, bg=CARD, padx=25, pady=15)
    frame.pack(fill="both", expand=True, padx=25, pady=20)

    tk.Label(frame, text="QUIZ COMPLETED!", font=("Arial", 22, "bold"),
             bg=CARD, fg=DARK).pack(pady=(0, 4))

    tk.Label(frame, text=f"Your Score: {score} / {TOTAL}",
             font=("Arial", 20, "bold"), bg=CARD, fg=GREEN).pack(pady=2)

    tk.Label(frame,
             text=f"Correct Answers: {score}      Wrong Answers: {TOTAL - score}",
             font=("Arial", 12), bg=CARD, fg=DARK).pack(pady=2)

    if score >= 8:
        message = "Excellent Performance!"
    elif score >= 5:
        message = "Good Performance!"
    else:
        message = "Keep Practising!"

    tk.Label(frame, text=message, font=("Arial", 15, "bold"),
             bg=CARD, fg=ORANGE).pack(pady=4)

    # Restart button first (bottom) so it is never pushed off screen
    tk.Button(frame, text="Restart Quiz", font=("Arial", 12, "bold"),
              bg=BLUE, fg="white", activebackground="#1D4ED8",
              activeforeground="white", relief="flat",
              padx=25, pady=8, cursor="hand2",
              command=start_quiz).pack(side="bottom", pady=6)

    # Answer review (scrollable)
    review_frame = tk.Frame(frame, bg=CARD)
    review_frame.pack(fill="both", expand=True, pady=6)

    scrollbar = tk.Scrollbar(review_frame)
    scrollbar.pack(side="right", fill="y")

    review = tk.Text(review_frame, font=("Arial", 10), wrap="word",
                     bg="#F9FAFB", relief="flat", padx=10, pady=8,
                     yscrollcommand=scrollbar.set, height=10)
    review.pack(fill="both", expand=True)
    scrollbar.config(command=review.yview)

    review.tag_config("title", font=("Arial", 10, "bold"), foreground=DARK)
    review.tag_config("good", foreground=GREEN, font=("Arial", 10, "bold"))
    review.tag_config("bad", foreground=RED, font=("Arial", 10, "bold"))

    for i, data in enumerate(selected_questions):
        correct = data[2]
        chosen = user_answers[i]
        chosen_text = data[1][LETTERS.index(chosen)] if chosen else "Not answered"
        correct_text = data[1][LETTERS.index(correct)]

        review.insert("end", f"Q{i + 1}. {data[0]}\n", "title")
        review.insert("end", f"Your answer: {chosen_text}\n")
        review.insert("end", f"Correct answer: {correct_text}\n")

        if chosen == correct:
            review.insert("end", "Result: Correct\n", "good")
        else:
            review.insert("end", "Result: Wrong\n", "bad")
        review.insert("end", "-" * 60 + "\n\n")

    review.config(state="disabled")


# ---------------------------------------------------------------
# Quiz screen
# ---------------------------------------------------------------
def create_quiz_screen():
    global question_label, question_number
    global radio_buttons, previous_button, next_button

    clear_screen()

    tk.Label(root, text="COMPUTER SCIENCE QUIZ", font=("Arial", 22, "bold"),
             bg=BG, fg=DARK).pack(pady=(18, 8))

    card = tk.Frame(root, bg=CARD, padx=35, pady=20)
    card.pack(fill="both", expand=True, padx=40, pady=(0, 25))

    # Navigation bar (packed first at the bottom so it is always visible)
    nav = tk.Frame(card, bg=CARD)
    nav.pack(side="bottom", fill="x", pady=(10, 0))
    nav.columnconfigure(1, weight=1)

    previous_button = tk.Button(nav, text="Previous", font=("Arial", 11),
                                width=10, pady=6, cursor="hand2",
                                command=previous_question)
    previous_button.grid(row=0, column=0)

    tk.Button(nav, text="Submit Quiz", font=("Arial", 11, "bold"),
              width=14, pady=6, bg=GREEN, fg="white",
              activebackground="#0F6B3B", activeforeground="white",
              relief="flat", cursor="hand2",
              command=submit_quiz).grid(row=0, column=1)

    next_button = tk.Button(nav, text="Next", font=("Arial", 11, "bold"),
                            width=10, pady=6, bg=BLUE, fg="white",
                            activebackground="#1D4ED8",
                            activeforeground="white", relief="flat",
                            cursor="hand2", command=next_question)
    next_button.grid(row=0, column=2)

    question_number = tk.Label(card, text="", font=("Arial", 11),
                               bg=CARD, fg=GREY)
    question_number.pack(anchor="w")

    question_label = tk.Label(card, text="", font=("Arial", 15, "bold"),
                              bg=CARD, fg=DARK, wraplength=640,
                              justify="left")
    question_label.pack(anchor="w", pady=(8, 12))

    options_frame = tk.Frame(card, bg=CARD)
    options_frame.pack(fill="x")

    radio_buttons = []
    for letter in LETTERS:
        button = tk.Radiobutton(options_frame, text="", variable=answer,
            value=letter, tristatevalue="none",
            font=("Arial", 12),
            bg=CARD, fg="#333333",
            activebackground=CARD, selectcolor="white",
            wraplength=620, justify="left", anchor="w",
            command=save_answer)
        button.pack(fill="x", pady=6)
        radio_buttons.append(button)

    show_question()


def start_quiz():
    """Start (or restart) a quiz with 10 new random questions."""
    global selected_questions, user_answers, current_question

    selected_questions = random.sample(questions, TOTAL)
    user_answers = [""] * TOTAL
    current_question = 0
    answer.set("")

    create_quiz_screen()


# ---------------------------------------------------------------
# Welcome screen
# ---------------------------------------------------------------
def welcome_screen():
    clear_screen()

    frame = tk.Frame(root, bg=CARD, padx=50, pady=45)
    frame.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(frame, text="WELCOME!", font=("Arial", 26, "bold"),
             bg=CARD, fg=DARK).pack(pady=12)

    tk.Label(frame, text="Test Your Computer Science Knowledge",
             font=("Arial", 13), bg=CARD, fg=DARK).pack(pady=8)

    tk.Label(frame, text="10 Random Questions | 4 Options Each",
             font=("Arial", 11), bg=CARD, fg=GREY).pack(pady=4)

    tk.Label(frame,
             text="Choose one option for each question.\n"
                  "Marks are given only for a correct answer.",
             font=("Arial", 10), bg=CARD, fg=GREY).pack(pady=8)

    tk.Button(frame, text="Start Quiz", font=("Arial", 14, "bold"),
              bg=BLUE, fg="white", activebackground="#1D4ED8",
              activeforeground="white", relief="flat",
              padx=30, pady=10, cursor="hand2",
              command=start_quiz).pack(pady=18)


# ---------------------------------------------------------------
# Run the application
# ---------------------------------------------------------------
welcome_screen()
root.mainloop()