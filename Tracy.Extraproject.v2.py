
# imports
from turtle import *

# colors and extra things
bgcolor("brown")


# title
color("white")
penup()
goto(-250, 350)
pendown()
write("Sam's movies", font=("Courier", 24, "bold"))

# top rectangle
length = 670
width = 50

penup()
goto(-350, 250)
setheading(0)
pendown()
color("gold", "gold")
begin_fill()

for _ in range(2):
    forward(length)
    left(90)
    forward(width)
    left(90)

end_fill()

# left side rectangle
penup()
goto(-350, 250)
setheading(0)
pendown()
color("gold", "gold")
begin_fill()

for _ in range(2):
    forward(20)
    right(90)
    forward(525)
    right(90)

end_fill()

# right side rectangle
penup()
goto(300, 250)
setheading(0)
pendown()
color("gold", "gold")
begin_fill()

for _ in range(2):
    forward(20)
    right(90)
    forward(525)
    right(90)

end_fill()

# bottom rectangle
penup()
goto(-350, -275)
pendown()
color("gold", "gold")
begin_fill()

for _ in range(2):
    forward(670)
    right(90)
    forward(50)
    right(90)

end_fill()

# horizontal shelves
y = 90

for shelf in range(2):
    penup()
    goto(-330, y)
    setheading(0)
    pendown()
    color("gold", "gold")
    begin_fill()

    for _ in range(2):
        forward(630)
        right(90)
        forward(15)
        right(90)

    end_fill()
    y = y - 165

# create boxes (4 per row, 3 rows)
hideturtle()
x = -320
y = 215

for row in range(3):
    for box in range(4):
        # go to the corner of the box
        setheading(0)
        penup()
        goto(x, y)
        pendown()

        # draw the box
        color("black", "white")
        pensize(3)
        begin_fill()
        for i in range(4):
            forward(125)
            right(90)
        end_fill()

        # move right for the next box
        x = x + 158

    # new row
    x = -320
    y = y - 165

# dictionary
myMovies = {
    "Interstellar": "Christopher Nolan",
    "Soul": "Pete Docter",
    "Avengers Infinity War": "Russo brother",
    "Star Wars: Episode III": "George Lucas",
    "Backrooms": "Kane Parsons",
    "Spider-Man: ATSV": "Joaquin",
    "Big Hero 6": "Chris Williams",
    "Cars 3": "Brian Fee",
    "Spider-Man NWH": "Jon Watts",
    "The Odyssey": "Christopher Nolan",
    "The Batman": "Matt Reeves",
    "John Wick 1": "Chad Stahelski",
}

# write the movies in the boxes
color("black")
x = -320
y = 215
count = 0

for movie in myMovies:
    director = myMovies[movie]

    # move to the top of the box
    penup()
    goto(x + 6, y - 22)

    # write the movie name cut into 3 pieces so it fits
    write(movie[0:12], font=("Courier", 5, "bold"))
    goto(x + 6, y - 36)
    write(movie[12:24], font=("Courier", 5, "bold"))
    goto(x + 6, y - 50)
    write(movie[24:36], font=("Courier", 5, "bold"))

    # write the director
    goto(x + 6, y - 78)
    write("director:", font=("Courier", 8, "bold"))
    goto(x + 6, y - 92)
    write(director[0:12], font=("Courier", 8, "bold"))
    goto(x + 6, y - 106)
    write(director[12:24], font=("Courier", 8, "bold"))
    goto(x + 6, y - 120)
    write(director[24:36], font=("Courier", 8, "bold"))

    # move onto the next box
    x = x + 158
    count = count + 1

    # after 4 boxes, go to the next row
    if count == 4:
        x = -320
        y = y - 165
        count = 0

done()
