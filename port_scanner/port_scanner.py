import socket

target = input("Enter target IP:")
print("Scanning ports on:",target)

for port in range(1,101):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result = s.connect_ex((target,port))

    if result == 0:
        print("port",port,"is open")
    
    s.close()