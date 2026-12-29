# port scanner
import os
import socket
import errno



ip = "127.0.0.1"

ports = {"FTP":21,
         "SSH":22,
         "TELNET":23,
         "SMTP":25,
         "DNS":53,
         "HTTP":80,
         "HTTPS":443,
         "MY-SQL":3306,
         "RDP":3389,
         "HTTP-ALT":8080}

for key,value in ports.items():
    with socket.socket() as s:
        s.settimeout(1)
        print("=============================================")
        print(f"Trying On {key} Port {value} .............. ")
        try:
            res = s.connect_ex((ip,value))
        except OSError as e:
            print(f"Socket Error : {e} ")
            continue   
        if res == 0:
            print("Open")
        elif res == errno.ETIMEDOUT:   
            print("Filtered / No Response")
        elif res == errno.ECONNREFUSED :
            print("Closed") 
        elif res == errno.EHOSTUNREACH:
            print("The destination host cannot be reached.")
        elif res == errno.ENETUNREACH:
            print("The destination network cannot be reached.")      
        else:
            print(os.strerror(res))         
     




