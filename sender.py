# Sender.py
# This is the server

import time, socket, sys

def decimalToBinary(n):  
    return n.replace("0b", "")

# convert s to binary sequence
def binarycode(s):
    a_byte_array = bytearray(s, "utf8")

    byte_list = []

    for byte in a_byte_array:
        binary_representation = bin(byte)
        byte_list.append(decimalToBinary(binary_representation))

    #print(byte_list)
    a=""
    for i in byte_list:
        a=a+i
    return a

print("\nWelcome to Chat Room\n")
print("Initialising....\n")
time.sleep(1)

# create a socket object
s = socket.socket()
host = ''
ip = socket.gethostbyname(host)
port = 8888
s.bind((host, port))
print(host, "(", ip, ")\n")

name = input(str("Enter your name: "))   

# puts the socket into listening mode and the maximum number of queued connection is 1
s.listen(1)
print("\nWaiting for incoming connections...\n")

# conn is a new socket object that represents the specific connection established with the client
conn, addr = s.accept()
print("Received connection from ", addr[0], "(", addr[1], ")\n")

# the first message sent from the client is its name
s_name = conn.recv(1024)
s_name = s_name.decode()
print(s_name, "has connected to the chat room\nEnter [e] to exit chat room\n")

# now the sender sends its name to the client.
conn.send(name.encode())

while True:
    message = input(str("Me : "))
    if message == "[e]":
        message = "Left chat room!\n"
        break
    try:
        conn.send(message.encode())
    except:
        print('Entire message sent to receiver.')
        break
    print('Sent message: ', message)   
    b=conn.recv(1024)
    b=b.decode()
    print(b)
    
    message = binarycode(message)
    f = str(len(message))
    try:
        conn.send(f.encode())
    except:
        print('Failed to send the length of the message.')
        break
    print('Sent length: ', f)
    b=conn.recv(1024)
    b=b.decode()
    print(b)
    
    i=0
    j=0
    j=int(input("Enter the window size -> "))# sliding window
    
    b=""
   
    j=j-1 # from 0 to win-1
    f=int(f)
    k=j
    print('Start sending packet by packet')
    while i!=f: # send byte by byte
        while(i!=(f-j)): # not in the last window
            # send one bit
            conn.send(message[i].encode())
            
            # receive the feedback from client
            b=conn.recv(1024)
            b=b.decode()
            print(b)
            if(b!="ACK Lost"):
                time.sleep(1)
                print("Acknowledgement Received! The sliding window is in the range "+(str(i+1))+" to "+str(k+1)+" Now sending the next packet")
                i=i+1 # next packet
                k=k+1
                time.sleep(1)
            else:
                time.sleep(1)
                print("Acknowledgement of the data bit is LOST! The sliding window remains in the range "+(str(i+1))+" to "+str(k+1)+" Now Resending the same packet")
                time.sleep(1)
                
        while(i!=f): # not the last byte
            
            conn.send(message[i].encode())
            b=conn.recv(1024)
            b=b.decode()
            print(b)
            if(b!="ACK Lost"):
                time.sleep(1)
                print("Acknowledgement Received! The sliding window is in the range "+(str(i+1))+" to "+str(k)+" Now sending the next packet")
                i=i+1 # next packet
                time.sleep(1)
            else:
                time.sleep(1)
                print("Acknowledgement of the data bit is LOST! The sliding window remains in the range "+(str(i+1))+" to "+str(k)+" Now Resending the same packet")
                time.sleep(1)
            
     
s.close()