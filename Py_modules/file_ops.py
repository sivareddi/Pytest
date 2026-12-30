
try:
    f = open("myfile.txt", "r")
    line = f.readline()
    while line:
        print(line)
        line = f.readline()
    #print(f.readlines())

finally:
    #print("Exception occured")
    f.close()