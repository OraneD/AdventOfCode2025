
inp = [x.strip() for x in open("input").readlines()]

def parse_rotation(rotation):
    return rotation[0], int(rotation[1:])

point = 50 
zeros = 0
p2_zeros = 0
for rotation in inp:
    direction, clicks = parse_rotation(rotation)
    if direction == "R" and point + (clicks) > 100 : 
        p2_zeros += 1  if clicks <= 100 else clicks // 100 
    elif direction == "L" and (point - (clicks)) < 1 and point != 0 : 
        p2_zeros += 1  if clicks <= 100 else clicks // 100 
    
    
    point = (point + (clicks if direction == "R" else - clicks)) % 100
    zeros += (point == 0)
    print(f"{direction}{clicks} : {point}, {p2_zeros}")


    
print(f"p1 : {zeros} , p2  {p2_zeros + zeros}")

