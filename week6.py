with open('fileReadExample.txt','r')as file:
    content = file.readline()
    while content:
        print(content.strip())
        content=file.readline()

with open('fileReadExample.txt','r') as file:
    # read one line at a time
    content = file.readlines()
    print(content)

    for i in content:
        print(i.strip())

with open('output.txt','w') as file:
    file.write('hello,word!!\n')
    file.write('This is a file writing example.\n')

lines = [
    'Line 1: Hello World!\n'
    'Line 2: Welcome to Python programming.\n'
    'Line 3: This is the file writing example.\n'
]

with open('output.txt','w') as file:
    # Write the list of strings to the file
    file.writelines(lines)


with open('output.txt','a') as file:
    # append a single string to the file
    file.write('This is an appended line using write().\n')

fruit = ["Apple","Kiwi","Strawberry","Mango"]
file=open("fruit.txt","w")
for i in fruit:
    file.write(i+"\n")
file.close

fruitlist=[]
file=open("fruit.txt","r")
fruitlist=file.read().split(",")
print(fruitlist)
file.close()


gameScores = [['Alexis', 1, 19], ['Seema', 1, 29], ['Seema', 2, 44], ['Lois', 1,10], 
['Alexis', 2, 17], ['Alexis', 3, 36], ['Dion', 1, 23], ['Emma', 1, 27],
 ['Emma', 2, 48]]
file=open("game.txt","w")
for i in gameScores:
    file.write(str(i)+",")
file.close()

text="Python is an amazing language"
words=text.split()
print(words)

csv_text = "apple,banana,grape,orange"
fruits=csv_text.split(',')
print(fruits)

date ='2026.2.15'
parts = date.split('-')
print(parts)

text="a quick brown fox jumps over the lazy dog"
result= text.split(' ',3)
print(result)

with open("test.txt","r") as file:
    content = file.read()
    word_count=len(content.split())
    print(f"Number of words in the file: {word_count}")