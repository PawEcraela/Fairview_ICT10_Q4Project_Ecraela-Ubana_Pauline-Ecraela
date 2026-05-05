import matplotlib.pyplot as plt
from pyscript import document, display
import numpy as np

class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):    # when you choose from the list, and you click the button- this function will run
        return f"Hi! I am {self.name} from {self.section}. My fav subject is {self.favorite_subject}."

classmates_list = [  
    Classmate("Aurora", "Topaz", "Science"),
    Classmate("Marley", "Topaz", "Social Studies"),
    Classmate("Alexi", "Topaz", "Music"),
    Classmate("Zion", "Topaz", "English"),
    Classmate("Audrey", "Topaz", "Math")
]

def display_all():  # display all classmates
    output_div = document.getElementById("display-area")
    if output_div:
        output_div.innerHTML = "" 
        for person in classmates_list:
            new_line = document.createElement("p")
            new_line.className = "intro-text"
            new_line.innerText = person.introduce()
            output_div.appendChild(new_line)

def add_classmate_func(event):
    name = document.getElementById("input_name").value
    section = document.getElementById("input_section").value
    subject = document.getElementById("input_subject").value

    if name and section and subject:
        new_student = Classmate(name, section, subject)
        classmates_list.append(new_student)
        display_all()

days = np.array(['Mon', 'Tue', 'Wed', 'Thu', 'Fri'])
absence_counts = np.array([0, 0, 0, 0, 0])

def update_graph(event):  # update the graph with new data
    plot_div = document.getElementById('plot-area')
    if not plot_div:
        return

    day_select = document.getElementById('daySelect')
    absences_input = document.getElementById('absences')
    
    if day_select and absences_input:
        day_index = int(day_select.value)
        new_absences = int(absences_input.value)
        absence_counts[day_index] = new_absences

    # plot styling
    fig, ax = plt.subplots(figsize=(5, 3), facecolor='#fffecc')
    ax.plot(days, absence_counts, marker='o', color='#ffa8c9', linewidth=3, markersize=8)
    ax.set_title("Weekly Absences", color='#555', fontweight='bold')
    ax.set_facecolor('#fffecc')
    
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    plot_div.innerHTML = ""
    display(fig, target="plot-area")

# only run display_all if the element exists (Classmate page)
if document.getElementById("display-area"):
    display_all()

# only run update_graph if the element exists (Attendance page)
if document.getElementById('plot-area'):
    update_graph(None)