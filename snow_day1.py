elf="  gary the elf  "
print(elf.strip().title())
candy_canes=17
elves=5
print(f"Each elf gets {candy_canes//elves} and {candy_canes%elves}")

#step 2
reindeer=["dasher","dancer","prancer","vixen"]
reindeer.append("rudolph")
print(reindeer[-1])
print(reindeer[0:3])
print(sorted(reindeer))
print(f"Santa has {len(reindeer)}")

#reindeer.pop(3)
#reindeer.pop(-2)
#reindeer.remove("vixen")

#reindeer.sort()
#reindeer.pop()

#Step 3
snacks = ["cocoa","cookies"]
backup_snack=snacks[:]      #backup Snack and snacks are pointing to seperate lists
gary_snack=snacks #gary_snack and snacks are pointing to the same thing (ALIAS)
snacks.append("fruitcake")
print(snacks)
print(backup_snack)
print(gary_snack)
#snacks and gary snack have fruitcake 

#Step 4
snowman={"name":"Frosty", 
         "carrots":1}
snowman["hat"]="top hat" #adds a new value pair 
snowman["carrots"]=2  #resets the value in an existing key value pair 

for k,v in snowman.items():
    print(k,v)
for k in snowman.keys():
    print(k)
for v in snowman.values():
    print(v)

#Step 5
age=int(input("How old are you"))
print(f"you were born in {2026-age}.")
if age>=16:
    print("you can drive the sleigh")
elif age>=13 and age <=15:
    print("you can feed a reindeer")
else:
    print("you can serve cookies")

#Step 6
size=3
while size<500:
    print(size)
    size=size*2


ice_cubes=[]
for i in range(1,11):
    ice_cubes.append(i**3) #(1,11,1) the third number is the increment by how much it goes up by, if it does not have it the default is 1
    #ice_cubes[i-1]=i**3
print(ice_cubes)
print(sum(ice_cubes))
print(min(ice_cubes))
print(max(ice_cubes))

#step 7
#defines a function called describe_reindeer with two parameters, job and name. It prints a 
# sentence like My nose -glowing reindeer is named Rudolph

# final gonna test us on defining functions
def describe_reindeer(job,name):
    print(f"My {job} reindeer is named {name}")

describe_reindeer("nose-glowing","rudolph")
describe_reindeer("rudolph","nose-glowing") #wrong order
describe_reindeer(name= "rudolph", job="nose-glowing")
describe_reindeer(name="comet", job="speedy")

#step 8
#defines a function called hot_coca with a parameter
# cups and a parameter marshmallows that has a default value of 10

#the function returns (does not print) cups times marhsmallows

def hot_cocoa(cups, marshmallows=10):   
    return cups*marshmallows

total=hot_cocoa(4)
print(f"we will use {total}marshmallows")

total1=hot_cocoa(4,3)
print(f"we will use {total1}marshmallows")

#Step 9
def is_even(num):
    if num%2==0:
        return True
    else:
        return False
for i in range (1,7):
    print(is_even(i))
    #print(f"the number {i} is even: {is_even(i)}")
    if is_even(i)==True:
        print("everyone gets the same")
    else:
        print("someone will cry")


#step 10
#define a function get_formatted_name with parameters first, last, and middle. 
#give middle an empty string as its default so it's optional.
#if there is a middle name, it builds first middle last. If not, it builds first last.
#either way it returns the name in title case.

def get_formatted_name(first, last, middle=""):
    if middle=="":
        full_Name=first+"", +last
        print(full_Name.title())

#do step 18 and 19





#command k, command t for color settings


