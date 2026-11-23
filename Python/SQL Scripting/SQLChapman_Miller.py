#nicholas chapman-miller

import os
import sqlite3

#program updates a database called sweigartcats.db in the downloads folder

#get path to current user's download folder
downloads_path = os.path.join(os.path.expanduser('~'), 'Downloads')

#change dir to downloads folder
os.chdir(downloads_path)

#connection to database
conn = sqlite3.connect("sweigartcats.db")

#create cursor for sql commands
cursor = conn.cursor()

#list all cats with oragne fur ordered by birthdate
cursor.execute("SELECT * FROM cats WHERE fur = 'orange' ORDER BY birthdate")

#get results for display
results = cursor.fetchall()

print("Listing all cats with orange fur, ordered by birthdate....\n")

for cat in results:
    print(cat)


#list black cats that weigh more than 4.5
cursor.execute("SELECT * FROM cats WHERE fur = 'black' AND weight_kg > 4.5")

results = cursor.fetchall()

print("Listing all cats with black fur that weight_kg more than 4.5 kg....\n")

for cat in results:
    print(cat)


##################
# add cats to db #
##################

print("Adding cats to database....")

cursor.execute("""
    INSERT INTO cats (name, fur, birthdate, weight_kg)
    VALUES ('Elvis', 'black and white', '2023-04-15', 5.2)
""")

cursor.execute("""
    INSERT INTO cats (name, fur, birthdate, weight_kg)
    VALUES ('Mr. Whiskers', 'gray tabby', '2022-12-05', 7.5)
""")

cursor.execute("""
    INSERT INTO cats (name, fur, birthdate, weight_kg)
    VALUES ('Abby', 'calico', '2019-10-30', 6.5)
""")


#####################
# update cats in db #
#####################

print("Updating cat weights in database....")

cursor.execute("""
    UPDATE cats
    SET weight_kg = 6.2
    WHERE name = 'Powder'
""")


cursor.execute("""
    UPDATE cats
    SET weight_kg = 6.0
    WHERE name = 'Mango'
""")


cursor.execute("""
    UPDATE cats
    SET weight_kg = 4.8
    WHERE name = 'Hunter'
""")

#######################
# delete cats from db #
#######################

print("Deleting cats from the database....")

cursor.execute("DELETE FROM cats WHERE name = 'Rocco'")

cursor.execute("DELETE FROM cats WHERE name = 'Casper'")

cursor.execute("DELETE FROM cats WHERE name = 'Java'")

#save all changes to db
conn.commit()


####################
# display all cats #
####################

print("\nDisplaying all cats after database changes...\n")

cursor.execute("SELECT * FROM cats")

results = cursor.fetchall()

for cat in results:
    print(cat)

#close db connection
conn.close()