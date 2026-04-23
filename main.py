from pyscript import display
from js import document

class Classmate:
    def __init__(self, name, section, favorite_subject): # input their name, section, and favorite subject
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self): # string with the classmates name, section, and favorite subject
        return f"Hello, my name is {self.name}. I am from {self.section} and my favorite subject is {self.favorite_subject}."


classmates = [ # list of classmates to display on the page
    Classmate("Pauline", "10 Topaz", "English"),
    Classmate("Zion", "10 Topaz", "Social Studies"),
    Classmate("Alexi", "10 Topaz", "Math"),
    Classmate("Margaux", "10 Topaz", "Science"),
    Classmate("Mary", "10 Topaz", "Music")
]

# shows the introductions of all classmates on the page
def show_classmates(event=None): # event=None lets the function be called without an event to prevent errors
    output_div = document.getElementById("output")
    output_div.innerHTML = ""

    for c in classmates: # loop through classmates and display their introductions
        output_div.innerHTML += f"<p>{c.introduce()}</p>"

def add_classmate(event=None): # adds the new classmate based on the input values from the form
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    subject = document.getElementById("subject").value

    new_c = Classmate(name, section, subject) # create new classmate with the input values
    classmates.append(new_c) # add new classmate to the list of classmates

    show_classmates()