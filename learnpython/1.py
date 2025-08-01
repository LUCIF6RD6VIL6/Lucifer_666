#Variables 
name = "Cyber Warrior"
age = 21
height = 5.6
is_hacker = True
#output 
print("Name:", name)
print("Age:",age)
print("Height:",height)
print("Are you a hacker?",is_hacker)


alias = "ShadowByte"
skills = "Python, Linux, Nmap"
level = "Beginner"

print("Hacker Profile")
print("Alias:",alias)
print("Skills:",skills)
print("Level:",level)
print(type(alias))
print(type(skills))
print(type(level))


#day 2 start 
name = input("Enter your hacker name: ")
print("Welcome,", name)
 
#step 2 conditional statements 
age = int(input("Enter your age: "))

if age >= 18:
    print("You are ready to start ethical hacking!")
else:
    print("Learn the basics first, young padawan.")

#step 3 combine input + if-else 
level = input("Enter your hacking level (beginner/intermediate/expert): ")

if level == "beginner":
    print("Start with Python and networking.")
elif level == "intermediate":
    print("Time to dig into tools like Nmap and Scapy.")
elif level == "expert":
    print("Explore exploit dev and bug bounty.")
else:
    print("Unknown level. Please enter correctly.")



    #Hacker Challenge: Password Checker

username = input("Enter username: ")
password = input("Enter password: ")

if password == "Kalbharav666":
    print("Access Granted. Welcome,",username)
else:
    print("Access Denied.")



coise = input("Continue? (yes/no) ").lower()

if coise == "yes":
    print("Moving ahead...")
else:
    print("Stopping here.")
    