"""
打印国际象棋棋盘
■	□	■	□	■	□	■	□
□	■	□	■	□	■	□	■
■	□	■	□	■	□	■	□
□	■	□	■	□	■	□	■
■	□	■	□	■	□	■	□
□	■	□	■	□	■	□	■
■	□	■	□	■	□	■	□
□	■	□	■	□	■	□	■
"""
for i in range(1,9):
    for j in range(1,9):
        match (i+j)%2 :
            case 0 :
                print("■",end="\t")
            case 1 :
                print("□",end="\t")
    print()
