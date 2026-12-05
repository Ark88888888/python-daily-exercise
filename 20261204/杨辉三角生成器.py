def triangles(n):
    list=[]
    list1=[1]
    for i in range(n):
        for j in range(i+1):
            if j == 0:
                list.append(1)
            elif j == 1:
                list.append(i)
            elif j == i:
                list.append(1)
            else:
                list.append(list1[j-1]+list1[j])

        yield list
        list1=list
        list = []

if __name__=='__main__':
    a=triangles(10)
    for i in a:
        print(i)








# def yanghui_generator(n):
#     row = [1]
#     for j in range(n):
#         yield row
#         new_row = [1]
#         for i in range(j):
#             new_row.append(row[i] + row[i + 1])
#         new_row.append(1)
#         row = new_row
#
#
# # 打印前 8 行
# for r in yanghui_generator(8):
#     print(r)
