def get_num_words(file_contents):
    words=file_contents.split()
    return len(words)
def get_num_char(file_contents):
    char_dect={}
    for i in file_contents:
        char_dect[i.lower()]=char_dect.get(i.lower(),0) +1
    return char_dect
def sorting(items):
    return items["num"]
def inserting_in_list(char_dect):
    ans=[]
    for key,value in char_dect.items():
        temp={"char":key,"num":value}
        ans.append(temp)
    ans.sort(reverse=True,key=sorting)
    return ans
