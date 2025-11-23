import customtkinter as ctk

class runCalculator:
    def __init__(self, root):
        self.root = root #pass in the actual object

        #set background color
        self.root.configure(fg_color = "#000000")

        #initialize size and title
        self.root.geometry("400x500")
        self.root.title("Calculator")

        #define our states:
        self.STATES = {
            "FIRSTNUM" : "FIRSTNUM",
            "OPERAND" : "OPERAND",
            "SECONDNUM" : "SECONDNUM",
            "EQUALSTATE" : "EQUALSTATE",
            "UNDEFINED" : "UNDEFINED"
        }

        #initialize state to FIRSTNUM
        self.currentState = self.STATES["FIRSTNUM"]

        #initialize our things to hold
        self.firstnum = ""
        self.operand = ""
        self.secondnum = ""
        self.prevans = ""

        #initialize display UI for ease of backend implementation
        self.root.grid_rowconfigure((0, 1, 2, 3, 4, 5), weight = 1)
        self.root.grid_columnconfigure((0, 1, 2, 3), weight = 1)
        self.display = ctk.CTkLabel(self.root, text = "", font = ("Arial", 35))
        self.display.grid(row=0, column=0, columnspan=4, sticky = "ew", padx=5, pady=5)

        #setup ui function?
        self.setupUI()
        #grid configuration is done outside of UI implementation because
        #i implemented a display in the init function
    def setupUI(self):
        print("hi")
        #misc buttons
        self.clearButton = ctk.CTkButton(self.root, text = "Clear", fg_color = "#2B2B2B", command = self.clear, font=("Arial", 30))
        self.clearButton.grid(row=1, column=0, padx=5, pady=5, sticky="nsew")
        self.answerButton = ctk.CTkButton(self.root, text = "Ans", fg_color = "#2B2B2B", command = self.previousAnswer, font=("Arial", 30))
        self.answerButton.grid(row=1, column=1, padx=5, pady=5, sticky="nsew")
        self.deleteButton = ctk.CTkButton(self.root, text = "\u232b", fg_color = "#2B2B2B", command = self.deleteChar, font=("Arial", 30))
        self.deleteButton.grid(row=1, column=2, padx=5, pady=5, sticky="nsew")
        
        #operators
        self.addButton = ctk.CTkButton(self.root, text = "+", fg_color = "#2B2B2B", command=lambda: self.pressOperand("+"), font=("Arial", 30))
        self.addButton.grid(row=1, column=3, padx=5, pady=5, sticky="nsew")
        self.minusButton = ctk.CTkButton(self.root, text = "-", fg_color = "#2B2B2B", command=lambda: self.pressOperand("-"), font=("Arial", 30))
        self.minusButton.grid(row=2, column=3, padx=5, pady=5, sticky="nsew")
        self.multiplyButton = ctk.CTkButton(self.root, text = "x", fg_color = "#2B2B2B", command=lambda: self.pressOperand("*"), font=("Arial", 30))
        self.multiplyButton.grid(row=3, column=3, padx=5, pady=5, sticky="nsew")
        self.divideButton = ctk.CTkButton(self.root, text = "\u00f7", fg_color = "#2B2B2B", command=lambda: self.pressOperand("/"), font=("Arial", 30))
        self.divideButton.grid(row=4, column=3, padx=5, pady=5, sticky="nsew")

        #equals operator
        self.equalsButton = ctk.CTkButton(self.root, text = "=", command = self.equals_operator, font=("Arial", 30))
        self.equalsButton.grid(row=5, column=3, padx=5, pady=5, sticky="nsew")

        #numbers
        self.sevenButton = ctk.CTkButton(self.root, text = "7", fg_color = "#4F4F4F", command=lambda: self.pressNum("7"), font=("Arial", 30))
        self.sevenButton.grid(row=2, column=0, padx=5, pady=5, sticky="nsew")
        self.eightButton = ctk.CTkButton(self.root, text = "8", fg_color = "#4F4F4F", command=lambda: self.pressNum("8"), font=("Arial", 30))
        self.eightButton.grid(row=2, column=1, padx=5, pady=5, sticky="nsew")
        self.nineButton = ctk.CTkButton(self.root, text = "9", fg_color = "#4F4F4F", command=lambda: self.pressNum("9"), font=("Arial", 30))
        self.nineButton.grid(row=2, column=2, padx=5, pady=5, sticky="nsew")
        self.fourButton = ctk.CTkButton(self.root, text = "4", fg_color = "#4F4F4F", command=lambda: self.pressNum("4"), font=("Arial", 30))
        self.fourButton.grid(row=3, column=0, padx=5, pady=5, sticky="nsew")
        self.fiveButton = ctk.CTkButton(self.root, text = "5", fg_color = "#4F4F4F", command=lambda: self.pressNum("5"), font=("Arial", 30))
        self.fiveButton.grid(row=3, column=1, padx=5, pady=5, sticky="nsew")
        self.sixButton = ctk.CTkButton(self.root, text = "6", fg_color = "#4F4F4F", command=lambda: self.pressNum("6"), font=("Arial", 30))
        self.sixButton.grid(row=3, column=2, padx=5, pady=5, sticky="nsew")
        self.oneButton = ctk.CTkButton(self.root, text = "1", fg_color = "#4F4F4F", command=lambda: self.pressNum("1"), font=("Arial", 30))
        self.oneButton.grid(row=4, column=0, padx=5, pady=5, sticky="nsew")
        self.twoButton = ctk.CTkButton(self.root, text = "2", fg_color = "#4F4F4F", command=lambda: self.pressNum("2"), font=("Arial", 30))
        self.twoButton.grid(row=4, column=1, padx=5, pady=5, sticky="nsew")
        self.threeButton = ctk.CTkButton(self.root, text = "3", fg_color = "#4F4F4F", command=lambda: self.pressNum("3"), font=("Arial", 30))
        self.threeButton.grid(row=4, column=2, padx=5, pady=5, sticky="nsew")
        self.zeroButton = ctk.CTkButton(self.root, text = "0", fg_color = "#4F4F4F", command=lambda: self.pressNum("0"), font=("Arial", 30))
        self.zeroButton.grid(row=5, column=0, columnspan=2, padx=5, pady=5, sticky="nsew")
        self.decimalButton = ctk.CTkButton(self.root, text = ".", fg_color = "#4F4F4F", command = self.decimal, font=("Arial", 30))
        self.decimalButton.grid(row=5, column=2, padx=5, pady=5, sticky="nsew")


    #update the display everytime something happens
    def update_display(self):
        current_text = self.firstnum + " " + self.operand + " " + self.secondnum
        self.display.configure(text = current_text)

    def pressNum(self, input_num):
        if self.currentState == self.STATES["FIRSTNUM"]:
            self.firstnum = self.firstnum + input_num
        elif self.currentState == self.STATES["OPERAND"]:
            self.currentState = self.STATES["SECONDNUM"]
            self.secondnum = input_num
        elif self.currentState == self.STATES["SECONDNUM"]:
            self.secondnum = self.secondnum + input_num
        elif self.currentState == self.STATES["EQUALSTATE"] or self.currentState == self.STATES["UNDEFINED"]:
            self.clear()
            self.currentState = self.STATES["FIRSTNUM"]
            self.firstnum = input_num
        self.update_display()

    #return if '.' is in the number already
    def decimal(self):
        if self.currentState == self.STATES["FIRSTNUM"]:
            if '.' in self.firstnum:
                return
            if self.firstnum == "":
                self.firstnum = "0."
            else:
                self.firstnum = self.firstnum + "."
        elif self.currentState == self.STATES["SECONDNUM"]:
            if '.' in self.secondnum:
                return
            if self.secondnum == "":
                self.secondnum = "0."
            else:
                self.secondnum = self.secondnum + "."
        if self.currentState == self.STATES["EQUALSTATE"] or self.currentState == self.STATES["UNDEFINED"]:
            return
        self.update_display()

    #if self.firstnum ends with '.' then this function can not do anything
    def pressOperand(self, input_operand):
        #three safeties
        if self.firstnum.endswith('.'):
            return
        if self.firstnum == "":
            return
        if self.currentState == self.STATES["EQUALSTATE"]:
            self.clear()
            self.firstnum = self.prevans
        if self.currentState == self.STATES["UNDEFINED"]:
            return
        self.currentState = self.STATES["OPERAND"]
        self.operand = input_operand
        self.update_display()

    #states are changed if you reach the end of secondnum or operator
    def deleteChar(self):
        if self.currentState == self.STATES["FIRSTNUM"]:
            self.firstnum = self.firstnum[:-1]
        elif self.currentState == self.STATES["OPERAND"]:
            self.operand = self.operand[:-1]
            self.currentState = self.STATES["FIRSTNUM"]
        elif self.currentState == self.STATES["SECONDNUM"]:
            self.secondnum = self.secondnum[:-1]
            if self.secondnum == "":
                self.currentState = self.STATES["OPERAND"]
        elif self.currentState == self.STATES["EQUALSTATE"] or self.currentState == self.STATES["UNDEFINED"]:
            return
        self.update_display()

    def clear(self):
        self.firstnum = ""
        self.operand = ""
        self.secondnum = ""
        self.currentState = self.STATES["FIRSTNUM"]
        self.update_display()
    
    def equals_operator(self):
        #safety
        if self.secondnum == "" or self.firstnum == "":
            return
        self.currentState = self.STATES["EQUALSTATE"]
        value = 0
        if (self.operand == "+"):
            value = float(self.firstnum) + float(self.secondnum)
        elif (self.operand == "-"):
            value = float(self.firstnum) - float(self.secondnum)
        elif (self.operand == "*"):
            value = float(self.firstnum) * float(self.secondnum)
        elif (self.operand == "/"):
            if (self.secondnum == "0"):
                value = "UNDEFINED"
                self.currentState = "UNDEFINED"
            else:
                value = float(self.firstnum) / float(self.secondnum)
        #this rounding leads to bugs, might need to implement a tolerance
        roundedval = str(round(value, 6))
        if roundedval.endswith(".0"):
            roundedval = roundedval[:-2]
        finaltext = self.firstnum + " " + self.operand + " " + self.secondnum + " = " + roundedval
        self.display.configure(text = finaltext)
        self.prevans = roundedval
        #self.clear()
    
    def previousAnswer(self):
        if self.currentState == self.STATES["UNDEFINED"] or self.prevans == "UNDEFINED":
            return
        elif self.currentState == self.STATES["FIRSTNUM"]:
            self.firstnum = self.prevans
        elif self.currentState == self.STATES["OPERAND"]:
            self.currentState = self.STATES["SECONDNUM"]
            self.secondnum = self.prevans
        elif self.currentState == self.STATES["SECONDNUM"]:
            self.secondnum = self.prevans
        elif self.currentState == self.STATES["EQUALSTATE"]:
            self.currentState = self.STATES["FIRSTNUM"]
            self.clear()
            self.firstnum = self.prevans
        self.update_display()
        
#for safety?
if __name__ == "__main__":
    root = ctk.CTk()
    calculatorApp = runCalculator(root)
    root.mainloop()