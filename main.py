from turtle import Screen
from snake import Snake
import time
from food import Food
from scoreboard import Scoreboard

#Set up tools
screen = Screen()
screen.setup(width= 600, height=600)
screen.bgcolor("black")
screen.title('Hungry SNAKE')
screen.tracer(0)

snake = Snake()
food = Food()
scoreboard = Scoreboard()

"""Todo: Will eventually have to inject an event that evaluates the latest segment position, 
minuses 20 off of it, then adds a new segment to that position. Will have to take into account 
X or Y depending on where the trailing segment is"""

screen.update()
screen.listen()

screen.onkey(snake.move_up, 'Up')
screen.onkey(snake.move_down, 'Down')
screen.onkey(snake.move_right, 'Right')
screen.onkey(snake.move_left, 'Left')

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()

    #Detect collision w food
    if snake.head.distance(food) < 15:
        food.refresh()
        snake.extend()
        scoreboard.increase_score()

    #Detect collision with wall
    if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280:
        game_is_on = False
        scoreboard.game_over()

    #Detech collision with tail
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            game_is_on = False
            scoreboard.game_over()



screen.exitonclick()