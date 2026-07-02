import os
import json

DATA_DIR = "data"
DATA_PATH = os.path.join(DATA_DIR, "karvands.json")


course = {}
karvands = []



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
            pass
        case '2':
            pass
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