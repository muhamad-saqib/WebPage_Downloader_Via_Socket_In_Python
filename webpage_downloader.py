# Web Page Downlaoder Using Socket

import socket

host = input('Enter Host Name :')
page_url = input('Enter Page URL :')

mysocket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
try:
    mysocket.connect((host,80))
    print('Connection Built Successfully...')
except:
    print('Error!!!')
    quit()
    
req = f'GET /{page_url} HTTP/1.1\r\nHost: {host}\r\n\r\n'
mysocket.send(req.encode())
print('Request Sent...')

full_resp = b''
while True:
    resp = mysocket.recv(1024)
    if len(resp)<1:
        print('All data Received...')
        break
    full_resp += resp
full_resp = full_resp.decode()    
print(full_resp)
    
body_text = full_resp.split('\r\n\r\n')[1]

with open('webpage.txt','w') as page:
    page.write(body_text)