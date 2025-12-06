
import numpy as np
inp = open("input").read().split(",")

def analyse_id_p1(start, end):
    false_ids = []
    for i in range(int(start), int(end) +1):
        str_i = str(i)
        right, left = str_i[len(str_i)//2:], str_i[:len(str_i)//2]
        if right == left : 
            false_ids.append(int(right + left))
    return false_ids

def analyse_id_p2(start,end):
    false_ids = []
    for i in range(int(start), int(end) +1):
        str_i = str(i)
        lst_i = [int(x) for x in str_i]
        lst_i = np.array(lst_i)
        for j in range(1, len(lst_i) + 1):
            if len(lst_i)  % j > 0 :
                continue
            else :
                repetitions = len(lst_i) // j 
                arrays = np.array_split(lst_i, repetitions)
                if  len(arrays) > 1 and all(np.array_equal(arrays[0], a) for a in arrays) :
                    false_ids.append(i)
                    break

    return false_ids
                


p1 = 0
p2=0
for ids in inp :
    start, end = ids.split("-")
    false_ids_p1 = analyse_id_p1(start,end)
    false_ids_p2 = analyse_id_p2(start,end)
    p1 += sum(false_ids_p1) if false_ids_p1 != [] else 0
    p2 += sum(false_ids_p2) if false_ids_p2 != [] else 0
print(p1)
print(p2)
