import turtle
import random


screen = turtle.Screen()
screen.setup(430, 430)
screen.title("Snake Game")

snake = turtle.Turtle()
snake.shape("circle")
snake.penup()
snake.speed(0)

food = turtle.Turtle()
food.shape("circle")
food.penup()
food.speed(0)
food.goto(random.randint(-180, 180), random.randint(-180, 180))

body = []
game_active = True


def game_over():
    global game_active
    game_active = False

    game_over_text = turtle.Turtle()
    game_over_text.speed(0)
    game_over_text.color("red")
    game_over_text.penup()
    game_over_text.hideturtle()
    game_over_text.goto(0, 0)
    game_over_text.write("LOOSE!", align="center",font=('Arial',20,'normal'))


def move():
    if not game_active:
        return

    prev_x = snake.xcor()
    prev_y = snake.ycor()

    snake.forward(20)

    if snake.distance(food) < 20:
        food.goto(random.randint(-180, 180), random.randint(-180, 180))

        new_segment = turtle.Turtle()
        new_segment.shape("circle")
        new_segment.penup()
        new_segment.speed(0)
        body.append(new_segment)

        if len(body) == 1:
            new_segment.goto(prev_x, prev_y)
        else:
            last_segment = body[-2]
            new_segment.goto(last_segment.xcor(), last_segment.ycor())

    for i in range(len(body) - 1, 0, -1):
        x = body[i - 1].xcor()
        y = body[i - 1].ycor()
        body[i].goto(x, y)

    if len(body) > 0:
        body[0].goto(prev_x, prev_y)

    if (snake.xcor() > 190 or snake.xcor() < -190 or
            snake.ycor() > 190 or snake.ycor() < -190):
        game_over()

    for segment in body:
        if segment.distance(snake) < 10:
            game_over()

    if game_active:
        screen.ontimer(move, 100)

def go_up():
    if game_active and snake.heading() != 270:
        snake.setheading(90)


def go_down():
    if game_active and snake.heading() != 90:
        snake.setheading(270)


def go_left():
    if game_active and snake.heading() != 0:
        snake.setheading(180)


def go_right():
    if game_active and snake.heading() != 180:
        snake.setheading(0)

screen.listen()
screen.onkey(go_up, "Up")
screen.onkey(go_down, "Down")
screen.onkey(go_left, "Left")
screen.onkey(go_right, "Right")

move()

screen.mainloop()