import serial
import time

ser = serial.Serial("/dev/ttyUSB0", 9600, timeout=0.1)

def move_servo(servo_id, pos, time_ms):
    packet = [0x55, 0x55]
    length = 3*1 + 5   # control one servo => N=6 => 6+2=8
    packet.append(length)
    packet.append(3)   # CMD_SERVO_MOVE
    packet.append(1)   # control one servo
    packet.append(time_ms & 0xFF)
    packet.append((time_ms >> 8) & 0xFF)
    packet.append(servo_id)
    packet.append(pos & 0xFF)
    packet.append((pos >> 8) & 0xFF)
    ser.write(bytearray(packet))
    print("Send:", [hex(x) for x in packet])

# Test No.2 servo
move_servo(2, 1500, 1000)
time.sleep(2)
move_servo(2, 2000, 1000)
time.sleep(2)
move_servo(2, 1000, 1000)
