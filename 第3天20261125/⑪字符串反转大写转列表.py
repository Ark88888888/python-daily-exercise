# 2.将用户输入的10个字符串，反转后全部转换为大写，然后记录在列表中，最后将列表内容，追历输出出来。
list=[]
for i in range(10):
    a1=input(f"请输入字符串{i+1}:")
    a2=a1[-1::-1]
    a3=a2.upper()
    list1=a3.split()
    list=list+list1
for c in list:
    print(c)