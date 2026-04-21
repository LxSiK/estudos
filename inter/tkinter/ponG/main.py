from turtle import Screen
from p_nG import P_nG
from ball import Ball
from score import Score


screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor('black')
screen.title('ponG')
screen.tracer(0)
screen.listen()


P_GNS = []
ping = P_nG()
ping.set(350, 0)
P_GNS.append(ping)

pong = P_nG()
pong.set(-350, 0)
P_GNS.append(pong)

ball = Ball()
score = Score()

screen.onkey(pong.up, 'Up')
screen.onkey(pong.down, 'Down')
screen.onkey(screen.bye, 'x')


on = True
while on:
    ball.move()
    
    for colision in P_GNS:

        # colisão p_ngs e parede
        if colision.ycor() > 250:
            colision.follow_down()
        elif colision.ycor() <= -250:
            colision.follow_up()

        if colision.ycor() <= -250:
            colision.up()
        elif colision.ycor() > 250:
            colision.down()
                    
        # colisão p_ngs e bola
        if colision.distance(ball.position()) <= 50 and ball.xcor() >= 330 or colision.distance(ball.position()) <= 50 and ball.xcor() <= -330:
            ball.setheading(int((ball.heading() + 95)))
            
    # colisão bola e parede
    if ball.ycor() > 260 or ball.ycor() <= -265:
        ball.setheading(-(ball.heading()))

    # segue bola
    if ball.xcor() > -50:
        if ball.ycor() > ping.ycor():
            ping.follow_up()
        else:
            ping.follow_down()

    # pontuação
    if ball.xcor() <= -365 or ball.xcor() >= 365:
        if ball.xcor() <= -365:
            score.ping += 1
        else:
            score.pong += 1
        score.update()
        
        # mudança bola        
        ball.hide()
        ball.set()
          
    screen.update()

'''
    # colisão bola com pong 
    if pong.distance(ball.position()) < 35:
        ball.setheading(ball.heading() - (ball.heading()))

    # move p_
    if ball.ycor() >= 0:
        p_.up()
    else:
        p_.down()


'''