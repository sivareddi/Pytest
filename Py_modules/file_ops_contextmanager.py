with open("myfile.txt", "r") as file_reader:
    list = file_reader.readlines()
    print(list)

with open("myfile.txt", "r") as file_reader:
    print("-----------------------")
    list2 = file_reader.read().split("\n")
    print(list2)

with open("myfile.txt", "r") as file_reader:
    print("-----------------------")
    for line in file_reader:
        print(line.strip())