#for loop basics
for i in range(5):
    print("Attempt",i)
    

#loop through a list 
tools = ["Nmap","Wireshark","Metasploit"]

for tool in tools:
   print("Scanning with", tool)


#Step 2 : while Loop basics 

count = 0 
while count < 5:
    print("Ping", count)
    count += 1



#infinite loop example
'''
while True:
    print("Pinging target.....")
'''



#Step 3 : break and continue

#break example 
for i in range(10):
    if i == 8:
        break
    print(i)#will stop at 2 

#continue example 

for i in range(5):
    if i == 3:
        continue
    print(i) #will skip 2


#Brute-force simulation

#brute_simulation.py

password_list = ["1234","admin12","root432","letmein23","shadow666","Vishwa_raj666"]
correct_password = "Vishwa_raj666"

for password in password_list:
    print("Trying:", password)
    if password == correct_password:
        print("Password Found:", password)
        break


#loop with input(for)multiple tries


tries = 0 
while tries < 3:
    pwd = input("Enter password: ")
    if pwd == "Vishwa_r@j666":
        print("Access Granted")
        break
    else:
        print("Wrong Password.")
        tries += 1 
        


