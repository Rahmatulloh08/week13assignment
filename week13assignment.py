characters="""Jon Snow 
Daenerys Targaryen
Jaime Lannister 
Tywin Lannister
Tyrion Lannister
Eddard Stark
Robb Stark
Arya Stark
Sansa Stark
Catelyn Stark
Robert Baratheon
Stannis Baratheon
Renly Baratheon
Joffrey Baratheon
Tommen Baratheon"""
with open ("characters.txt", "w") as f:
    f.write("Available characters:\n")
    f.write(characters)
import requests
name=input("Please enter the name: ")
if name =="":
    place=input("Please enter the place: ")
parametrs={
    "name": name
}
response=requests.get('https://anapioficeandfire.com/api/characters', params=parametrs)
if response.status_code==200:
    data=response.json()
    try:
        character=data[0]
        print(character['name'])
        print(character['gender'])
        print(character['culture'])
        print(character['born'])
        print(character['titles'])
    except:
        print("No Character Found")
elif response.status_code==404:
    print("404 Error: Page Not Found")
elif response.status_code==500:
    print("500 Error: Please Check the Network")