# 案例1. 生成1-20的平方列表。
#方式一:传统方式
s=[]
for i in range(1,21):
    s.append(i*i)
print("1-20的平方列表:",s)
#方式二:列表推导式  语法格式1:[要插入的值 for i in 序列/列表]
s=[i*i for i in range(1,21)]
print("1-20的平方列表:",s)



#案例2. 从如下数字列表中提取所有偶数，并计算其平方，组成一个新的列表。
# 定义列表
num_list = [19, 23, 54, 64, 87, 20, 109, 232, 123, 43, 26, 55, 72]
#方式一:传统方式
new_list = []
for num in num_list:
    if num%2==0:
        new_list.append(num*num)
print("新列表:",new_list)
#方式二:列表推导式  语法格式2:[要插入的值 for i in 序列/列表 if 条件]
new_list = [num**2 for num in num_list if num%2==0]
print("新列表:",new_list)