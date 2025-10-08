# Receiver.py
# This is the client

import time, socket, sys
import random

print("\nWelcome to Chat Room\n")
print("Initialising....\n")
time.sleep(1)

s = socket.socket()
shost = socket.gethostname()
ip = socket.gethostbyname(shost)
print(shost, "(", ip, ")\n")
host = input(str("Enter server address: "))
name = input(str("\nEnter your name: "))
port = 8888
print("\nTrying to connect to ", host, "(", port, ")\n")
time.sleep(1)
s.connect((host, port))
print("Connected...\n")

# The client sends its name to the server
s.send(name.encode())

# The first message from the server should be server's name
s_name = s.recv(1024)
s_name = s_name.decode()
print(s_name, "has joined the chat room\nYou will receie messages from", s_name)

while True:

    # message
    try:
        m = s.recv(1024)
    except:
        break
    m=m.decode()
    print('received message is ', m)
    b = 'received message: ' + m
    s.send(b.encode()) # tell sender that the message is received
    if m == "[e]":
        m = "Left chat room!\n"
        break
    
    # length of the message
    try:
        k = s.recv(1024)
    except:
        print('no message length is received.')
        break
    k=k.decode()
    try:
        k = int(k)
    except:
        print('The sender', s_name, 'has left the chat room. Terminating the program...')
        break
    print('the length of the message is ', str(k))
    b = 'received message length: ' + str(k)
    s.send(b.encode()) # tell sender that length is received
    
    # ready to receive byte by byte
    i=0
    a=""
    b=""
    f=random.randint(0,1)
    message=""
        
    while i!=k: # not the last byte
           
        # generate lost or success randomly
        f=random.randint(0,1)
        if(f==0):
            b="ACK Lost"
            try: 
                message = s.recv(1024)
            except:
                break
            message = message.decode()
            s.send(b.encode()) # tell sender that the bit is lost
              
      
        elif(f==1):
            b="ACK "+str(i)
            try:
                message = s.recv(1024)
            except:
                break
            message = message.decode()
            s.send(b.encode()) # tell sender that the bit is received
              
            a=a+message # assemble the message
            i=i+1
             
s.close()
