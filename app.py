import os
import json

DATA_DIR = "data"
DATA_PATH = os.path.join(DATA_DIR, "karvands.json")


course = {}
karvands = []
id = 0


# Folder and File Intialization
def creat_folder():
    os.makedirs(DATA_DIR)


def creat_file():
    global course
    course = {"bootcamp":{
                            "title" : "Karvand Python",
                            "year" : 2026
                        },
                }
    with open(DATA_PATH, 'w') as fp:
        json.dump(course,fp)

# Checking Folder and File are exist or not(so creat them)



def check_file_exist():
    global course
    global karvands
    global id
    if not os.path.exists(DATA_DIR):
        creat_folder()
        creat_file()

    elif (not os.path.exists(DATA_PATH)) or (os.path.getsize(DATA_PATH)==0):
        creat_file()

    else:
        with open(DATA_PATH, 'r') as fp:
            course =json.load(fp)
        karvands = course["karvands"]

# function for save file

def save_karvand():
    with open(DATA_PATH, 'w') as fp:
        json.dump(course, fp)


# function for gathering education (subfunction from add_karvand)
def get_education():
    educatin = {}
    educatin["degree"] = input("Enter your degree: ")
    educatin["field"] = input("Enter your field: ")

    return educatin


# function for gathering skills fields
def get_skills(argunam_name):

    
    skills = {} 

    
    skills["skills"] = argunam_name
    skills["level"] = input("Enter your skills' level: ").lower()
    print("please Enter your skills' score (between 0 to 100): ", end="")
    score = input()
    while True :
        if  (score.isdecimal()) :
            if (0 <= int(score) <= 100) :
                skills["score"] = int(score)
                break
            else: 
                score = input("please Enter a number between 0 to 100: ")
        
        else:   
            score = input("please Enter a number between 0 to 100: ")
                
    return skills



# function for add karvands (1.add karvand)
def add_karvands():
    global id
    global course
    global karvands 
    temp = []
    information ={}
    skills = []
    id += 1
    msg = "Enter a skill or otherwise enter exit: "

    information["id"] = id
    information["full_name"] = input("please enter full name: ")
    information["email"] = input("please enter Email address: ")
    information["city"] = input("please enter City name: ")
    information["education"] = get_education()




    while (arguman_skill_name := input(msg).lower()) != "exit":
        skills.append(get_skills(arguman_skill_name))

    temp.append(information)
    temp.append(skills)
    karvands.append(temp)
    course["karvands"] = karvands
    save_karvand()

# show all karvands (2.show all karvands)

def show_all():
    global karvands
    print("\n\n")
    if len(karvands) == 0:
        print("there is no karvands!")
    else :
        for obj in karvands:
            print(obj)

    print("\n\n")

# THE ***MAIN CODE***

check_file_exist()


msg ='''
1.add karvand
2.show all karvands
3.search karvand (with ID)
4.search karvand (With Skills)
5.edit karvands' informations
6.delete karvand
7.general report
8.exit

please enter a number : ''' 

while oprator:= input(msg):
    match oprator:
        case '1':
            add_karvands()
        case '2':
            show_all()
        case '3':
            pass
        case '4':
            pass
        case '5':
            pass
        case '6':
            pass
        case '7':
            pass
        case '8':
            break
        case _  :
            print("please enter a CURRECT number!!!\n")