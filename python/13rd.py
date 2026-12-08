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

## 변수 선언 부분 ##
inFp, outFp = None, None # 입력 파일(원본)과 출력 파일(결과)을 연결할 파일 객체 변수 초기화
inStr, outStr = "", "" # 파일에서 읽어 온 한 줄(inStr)과 변환된 한 줄(outStr)을 저장할
문자열 변수
i = 0 # 한 줄 내의 각 문자 위치를 가리킬 인덱스 변수
secu = 0 # 암호화(+100) 또는 암호 해석(-100)에 사용할 이동 값(키 값)
## 메인 코드 부분 ##
secuYN = input(" 1. 암호화 2. 암호 해석 중 선택 : ") # 사용자에게 작업 종류 입력받기 (문자열 형
태로 저장)
inFname = input("입력 파일명을 입력하세요 : ") # 읽어 들일 원본 파일의 경로와 이름 입력받
기
outFname = input("출력 파일명을 입력하세요 : ") # 변환 결과를 저장할 새 파일의 경로와 이름
입력받기
if secuYN == "1" : # '1'(암호화)을 선택한 경우
secu = 100 # 각 문자의 유니코드 값에 100을 더하도록 설정
elif secuYN == "2" : # '2'(암호 해석)를 선택한 경우
secu = -100 # 각 문자의 유니코드 값에서 100을 빼서 원래 문자로 복원하도록 설정
inFp = open(inFname, 'r', encoding = 'utf-8') # 원본 파일을 읽기 모드('r')로 열기 (한글
깨짐 방지용 utf-8 지정)
outFp = open(outFname, 'w', encoding = 'utf-8') # 결과 파일을 쓰기 모드('w')로 열기
while True : # 파일 끝(EOF)에 도달할 때까지 한 줄씩 반
복 처리
inStr = inFp.readline() # 입력 파일에서 한 줄을 읽어 inStr에 저장
if not inStr : # 더 이상 읽을 내용이 없으면(빈 문자열
""이 반환되면)
break # while 반복문을 종료
outStr = "" # 새로 변환할 한 줄의 문자열을 담기 위해 매
반복마다 초기화
for i in range(0, len(inStr)) : # 읽어 온 한 줄의 글자 수(len)만큼 0번 인
덱스부터 반복
ch = inStr[i] # i번째 위치의 글자 1개를 추출
chNum = ord(ch) # 추출한 글자를 고유 숫자(유니코드 값)로 변
환
chNum = chNum + secu # 변환된 숫자에 암호화(+100) 또는 해석
(-100) 수치 적용
ch2 = chr(chNum) # 계산된 숫자를 다시 문자로 변환
outStr = outStr + ch2 # 변환된 한 글자를 출력용 한 줄 문자열
(outStr) 뒤에 이어 붙임
outFp.write(outStr) # 한 줄의 모든 글자 변환이 끝나면 출력 파일
에 기록
outFp.close() # 출력 파일 닫기 (파일을 닫아야 버퍼의 내용
이 최종 저장됨)
inFp.close() # 입력 파일 닫기
print('%s --> %s 변환 완료' % (inFname, outFname)) # 변환 완료 안내 메시지 출력