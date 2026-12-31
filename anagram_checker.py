result=""
def CheckAnagram(str1, str2):
    global result
    if sorted(str1)==sorted(str2):
        result="Anagram"
    else:
        result="Not Anagram"
def validateAnagram():
    global result
    str1=input("Enter the first String:")
    str2=input("Enter the second String:")
    CheckAnagram(str1,str2)
    print("the strings are:",result)

if __name__=="__main__":
    validateAnagram()
