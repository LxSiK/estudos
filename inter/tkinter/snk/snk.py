from turtle import Screen
from snake import Snake
from food import Food
from score import Score
import time

snake = Snake()
food = Food()
score = Score()

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor('yellow')
screen.title('Python - Snake ~~~')
screen.tracer(0)
screen.onkey(snake.up, 'Up')
screen.onkey(snake.down, 'Down')
screen.onkey(snake.left, 'Left')
screen.onkey(snake.right, 'Right')
screen.listen()

on = True
while on:
    screen.update()
    time.sleep(0.1)
    snake.tail_move()

    if snake.head.distance(food) <= 15:
        food.create_food()
        score.increase_score()
        snake.add_snake(snake.tail.position())
    
    if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280:
        score.game_over()
        on = False
    
    for segment in snake.snake[1:]:
        if snake.head.distance(segment) < 10:
            score.game_over()
            on = False

screen.exitonclick()