                #stack
l=[]
while True:
    c=int(input('''
    1 push the value
    2 pop the value
    3 peek element
    4 display stack
    5 exit
    '''))
    if c==1:
        n=input("enter the value")
        l.append(n)
        print(l)
    elif c==2:
        if len(l)==0:
            print("stack empty")
        else:
            p=l.pop()
            print(p)
            print(l)
    elif c==3:
        if len(l)==0:
            print('empty')
        else:
            print("last element",l[-1])
    elif c==4:
        print("display stack",l)
    elif c==5:
        breakpoint;
    else:
        print("invalid value")
#
            #queue
s=[]
while True:
    f=int(input('''
    1 push element
    2 pop first element
    3 front elememt 
    4 last element
    5 display element
    6 exit
    '''))
    if f==1:
        n=input("enter the value")
        s.append(n)
        print(s)
    elif f==2:
        if len(s)==0:
            print("empty queue")
        else:
            del s[0]
            print(s)
    elif f==3:
        if len(s)==0:
            print("empty queue")
        else:
            print("first element",s[0])
    elif f==4:
        print("last element",s[-1])
    elif f==5:
        print("display queue",s)
    elif f==6:
        break;

