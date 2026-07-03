import os
import json

DATA_DIR = "data"
DATA_PATH = os.path.join(DATA_DIR, "karvands.json")
REPORT_DIR = "data"
REPORT_PATH = os.path.join(REPORT_DIR, "report.json")
#globals variables
course = {}
karvands = []
id = 0
# function for finding last id

def find_id():
    global course
    id = len(karvands)
    return id 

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
        json.dump(course,fp,indent=4)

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


        id = find_id()
        

# function for save file

def save_karvand():
    with open(DATA_PATH, 'w') as fp:
        json.dump(course, fp,indent=2)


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


# function for searching for karvand with id (3.search karvand (with id))
def search_karvand_id():
    global karvands

    searched_id = input("Enter an id for searching a karvands: ")
    if searched_id.isdecimal():
        searched_id = int(searched_id)

        for karvand in karvands :
            if karvand[0]["id"] == searched_id : 
                print(karvand)
                return karvand
            
        print("The karvand was not found with that id !")
        return 0
    
        
# function for searching fo karvand with name of skill (4.search karvand (with skill))

def search_karvand_skill():
    global karvands
    Is_empty = 0
    searched_skill = input("please enter one skill for searching : ")

    for karvand_infos in karvands:
        for skills_list in karvand_infos[1:]:
            for skills_dict in skills_list:
                if skills_dict:
                    # print(skills_dict)
                    if searched_skill.lower() == skills_dict["skills"].lower():
                        print("\n\n")
                        print(karvand_infos)
                        Is_empty = 1
                        break
        
    
    
    if Is_empty == 0:
           print("karvand was not found with that skill")  




# function for editting karvands (5.edit karvand)
def edit_karvand():
    global course
    global karvands
    
    if edited_karvand := search_karvand_id():
        while object := input("pleas Enter an object to edit (email , city ,degree ,field )): "):
            match object.lower():

                case 'email':
                    index = karvands.index(edited_karvand)
                    edited_karvand[0]["email"] = input("Enter one new email: ")
                    karvands[index] = edited_karvand
                    course["karvands"] = karvands
                    save_karvand()
                    break
                case 'city':
                    index = karvands.index(edited_karvand)
                    edited_karvand[0]["city"] = input("Enter one new city: ")
                    karvands[index] = edited_karvand
                    course["karvands"] = karvands
                    save_karvand()
                    break
                case"degree":
                    index = karvands.index(edited_karvand)
                    edited_karvand[0]["education"]["degree"] = input("Enter one new degree: ")
                    karvands[index] = edited_karvand
                    course["karvands"] = karvands
                    save_karvand()
                    break
                case"field":
                    index = karvands.index(edited_karvand)
                    edited_karvand[0]["education"]["field"] = input("Enter one new field: ")
                    karvands[index] = edited_karvand
                    course["karvands"] = karvands
                    save_karvand()
                    break
                case _:
                    print("your object was not FOUND! sorry.")
   

# function for removing a karvand  (6.delete karvand)              

def delete_karvand():
    global course
    global karvands

    if deleted_karvand := search_karvand_id():
        karvands.remove(deleted_karvand)
        course["karvands"] = karvands
        save_karvand()
        print("The above karvand was deleted!")




# function for make report (7.general report)

def report_general():
    global karvands
    karvands_num = 0
    total_skills = 0
    skill_scores = 0
    city_list = []
    skill_list = []


    karvands_num = len(karvands)
    if karvands_num == 0 :
        print("there is no karvand!!!!")
        return
    

    for karvand_infos in karvands:
        if (len(karvand_infos) >= 1) :

            city_list.append(karvand_infos[0]["city"])

            for skills_list in karvand_infos[1:]:
                if (len(skills_list)>= 1):
                    for skills_dict in skills_list:

                        total_skills += 1 
                        skill_list.append(skills_dict["skills"])
                        skill_scores += skills_dict["score"]



    if skill_list:
        skill_set = set(skill_list)
        slill_avrage = skill_scores / total_skills

        print("\n\n\n")
        print(f"total_karvands : {karvands_num}")
        print(f"total_skills : {total_skills}")
        print(f"average_skill_score : {slill_avrage}")
        print(f"cities : {city_list}")
        print(f"unique_skills : {skill_set}")


        report = {"total_karvands : " : karvands_num ,"total_skills : " :  total_skills ,"average_skill_score : " : slill_avrage,"cities is : " : city_list,"unique_skills : " : list(skill_set)}
        
        with open(REPORT_PATH, 'w') as fp:
            json.dump(report,fp , indent=4)       
    else:
        print("there is NO data about skill!!!! ")

  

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
            search_karvand_id()
        case '4':
            search_karvand_skill()
        case '5':
            edit_karvand()
        case '6':
            delete_karvand()
        case '7':
            report_general()
        case '8':
            break
        case _  :
            print("please enter a CURRECT number!!!\n")