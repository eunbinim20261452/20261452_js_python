# inFp = None 
# inStr = ""

# inFp = open("C:\\Users\\Admin\\Documents\\data1.txt" ,"r" , encoding="utf-8")

# for i in range(4) :
#      inStr = inFp.readline()
#      print(inStr, end=" ")

# inFp.close()

outFp = None
outStr = "file="
outFp = open("C:\\Users\\Admin\\Documents\\data2.txt","w" , encoding="utf-8")

while True :
    outStr = input("내용 입력 : ")12
    if outStr !="" :
        outFp.writelines(outStr + "\n")
    else :
        break

outFp.close()
print("---정상적으로 파일에 씁")