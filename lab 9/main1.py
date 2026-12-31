from circle import circle
def create_user_circle():
    print("Enter information for Circle")
    radius = float(input("Enter radius: "))
    xpos = float(input("Enter x position: "))
    ypos = float(input("Enter y position: "))
    x1pos = float(input("Enter x position of circle2: "))
    y1pos = float(input("Enter y position of circle2: "))
    radius1 = float(input("Enter radius of circle2: "))
    mycir = circle()
    mycir.x1 = x1pos
    mycir.y1 = y1pos
    mycir.radius = radius1
    mycir.radius = radius
    mycir.x = xpos
    mycir.y= ypos
    return mycir

def print_circle_info(mycir, name):

    print("-"*20,"CIRCLE INFO","-"*20)
    print(f"Information for {name}")
    print(f"location: ({mycir.x}, {mycir.y})")
    print(f"Diameter: {mycir.diameter()}")
    print(f"area: {mycir.area()}")
    print(f"distance between circles: {mycir.dist_to_center()}")
    if mycir.is_overlap():
        print("overlaps")
    else:
        print("does not overlap")

def main():
    mycir = create_user_circle()
    name = "circle"
    print_circle_info(mycir, name)

main()