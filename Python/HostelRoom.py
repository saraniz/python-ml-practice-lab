hostel = {
    10: "Amie",
    20: "Ds",
    25: "ASD",
    30: "pop"
}

def add_student(key,value):
    hostel[key] = value
    print(f"{value} added successfully")

def remove_student(key):
    hostel.pop(key)
    print(f"removed successfully")

def search(key):

    if key in hostel:
        print(f"Room {key} belongs to {hostel[key]}")
    else:
        print("Room not found")

def show():
    for x in hostel.keys():
        print(x)

add_student(85,"hima")
remove_student(10)
search(20)
show()