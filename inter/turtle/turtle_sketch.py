import turtle as t

def forward():
    t.forward(20)

def backward():
    t.backward(10)

def turn_left():
    t.left(15)

def turn_right():
    t.right(15)

def clear():
    t.penup()
    t.clear()
    t.home()
    t.pendown()
    
t.shape('turtle')

s = t.Screen()
s.onkey(forward, 'w')
s.onkey(backward, 's')
s.onkey(turn_left, 'a')
s.onkey(turn_right, 'd')
s.onkey(clear, 'c')
s.listen()
s.exitonclick()
