from tkinter import *

ui=Tk()
ui.geometry('500x500')

expression=''

def settext(text):
    global expression
    expression+=str(text)
    display.insert(END,text)



display=Entry(ui,font='TkTextFont 15 bold')
display.pack()

keys=Frame(ui)
keys.pack()

def output():
    global display, expression
    print(expression)
    answer=eval(expression)
    display.delete(0,END)
    display.insert(END,answer)

def deleter():
    global expression, display
    expression=expression[:-1]
    display.delete(0,END)
    display.insert(END,expression)

seven=Button(keys,width=8,height=4,text='7',command=lambda:settext('7'))
seven.grid(row=0,column=0)
eight=Button(keys,width=8,height=4,text='8',command=lambda:settext('8'))
eight.grid(row=0,column=1)
nine=Button(keys,width=8,height=4,text='9',command=lambda:settext('9'))
nine.grid(row=0,column=2)
add=Button(keys,text='+',width=8,height=4,command=lambda:settext('+'))
add.grid(row=0,column=3)

four=Button(keys,text='4',width=8,height=4,command=lambda:settext('4'))
four.grid(row=1,column=0)
five=Button(keys,text='5',width=8,height=4,command=lambda:settext('5'))
five.grid(row=1,column=1)
six=Button(keys,text='6',width=8,height=4,command=lambda:settext('6'))
six.grid(row=1,column=2)
subtract=Button(keys,text='-',width=8,height=4,command=lambda:settext('-'))
subtract.grid(row=1,column=3)

one=Button(keys,text='1',width=8,height=4,command=lambda:settext('1'))
one.grid(row=2,column=0)
two=Button(keys,text='2',width=8,height=4,command=lambda:settext('2'))
two.grid(row=2,column=1)
three=Button(keys,text='3',width=8,height=4,command=lambda:settext('3'))
three.grid(row=2,column=2)
multiply=Button(keys,text='*',width=8,height=4,command=lambda:settext('*'))
multiply.grid(row=2,column=3)

zero=Button(keys,text='0',width=8,height=4,command=lambda:settext('0'))
zero.grid(row=3,column=0)
decimal=Button(keys,text='.',width=8,height=4,command=lambda:settext('.'))
decimal.grid(row=3,column=1)
equal=Button(keys,text='=',width=8,height=4,command=output)
equal.grid(row=3,column=2)
divide=Button(keys,text='/',width=8,height=4,command=lambda:settext('/'))
divide.grid(row=3,column=3)

delete=Button(keys,text='X',width=8,height=4,command=deleter)
delete.grid(row=4,column=3)



result=eval('5+4+3/2*3')
print(result)


print(equal['text'])

ui.mainloop()