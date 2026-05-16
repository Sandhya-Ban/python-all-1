s='we|are-good students/sometimes,sometimes+bad'
delimeters=['|',' ','/','-','+',',']
start=0
words=[]
for i in range(0,len(s)):
    if s[i] in delimeters:
        word=s[start:i]
        words.append(word)
        start=i+1

words.append(s[start:])
print(words)
alrd_cnt=[]
for i in words:
    if i not in alrd_cnt:
        cnt=words.count(i)
        print(i,'--',cnt)
        alrd_cnt.append(i)
    
