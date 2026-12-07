import serial,datetime
port     = "COM11"                        # Windows
baudRate = 9600
ser      = serial.Serial(port, baudRate)
f        = open("serialdump.txt", "a+")   # Filen, som data bliver gemt til

while True:
    s     = ser.readline()
    #now   = str(datetime.datetime.now()) # Timestamp, der skrives til filen
    line  = str()                         # Tilføj timestamp
    #line += ","                           # Tilføj komma
    line += s.decode()                    # Dekod data og fjern overflødige linjeskift
    
    print(line, end='')                   # Print til terminal
    f.write(line)                         # Sender data til bufferen til at skrive til filen
    f.flush()                             # Skriver det rent faktisk til filen


