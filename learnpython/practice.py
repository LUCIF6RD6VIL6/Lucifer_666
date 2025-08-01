'''
#brute_force simulator.py

password = ['1234', 'abcd', 'qwerty', 'password', 'letmein','cyber_hero', 'iloveyou', 'admin', 'welcome', '12345678']

#Get username 
username = input("Enter target username: ")

print(f"starting brute force attack on {username}...\n")

#loop through passwords 
for attempt in password:
    print(f"Trying password: {attempt}")
  

    if attempt == 'cyber_hero':
        print(f"\n Success! Password for {username} is : {attempt}")
        break 
    else: 
        print("\n Failed to crack password.")
        '''

password = ['1234', 'abcd', 'qwerty', 'password', 'letmein', 'iloveyou', 'admin', 'welcome', '12345678','cyber_hero']

max_attempts = 1
attempts = 0 

while password in password: 
    print(f"Trying password: {password}")
    attempts += 1


    
   
       