# -*- coding: utf-8 -*-
"""
-------------------------------------------------
    Author: byc6352
    File: shield.py
    Time: 2024/08/26 08:03
    Technical Support:wx:byc6352 or metabycf QQ:39848872 telegram:byc01
-------------------------------------------------
    Change Activity: 2024/08/26 08:03
-------------------------------------------------
    Desc:pip install JPype1

"""
import time
import base64
import ctypes
import uuid
import random
import math



def int_overflow(val):
    maxint = 2147483647
    if not -maxint - 1 <= val <= maxint:
        val = (val + (maxint + 1)) % (2 * (maxint + 1)) - maxint - 1
    return val


def unsigned_right_shitf(n, i):
    # 数字小于0，则转为32位无符号uint
    if n < 0:
        n = ctypes.c_uint32(n).value
    # 正常位移位数是为正数，但是为了兼容js之类的，负数就右移变成左移好了
    if i < 0:
        return -int_overflow(n << abs(i))
    # print(n)
    return int_overflow(n >> i)


def base36_encode(number):
    num_str = '0123456789abcdefghijklmnopqrstuvwxyz'
    if number == 0:
        return '0'

    base36 = []

    while number != 0:
        number, i = divmod(number, 36)
        base36.append(num_str[i])

    return ''.join(reversed(base36))

def get_sessionId():
    v9 = int(time.time() * 1000)
    v4 = 0
    v7 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    v9_1 = v9 & 0x7FFFFFFFFFFFFFFF
    v4_1 = v4 & 0x7FFFFFFFFFFFFFFF

    for i in range(8):
        v6 = 56 - (i << 3)
        v7[i] = unsigned_right_shitf(v9_1, v6)
        v7[i + 8] = unsigned_right_shitf(v4_1, v6)

    bytes_array = bytes(i % 256 for i in v7)
    bytes_to_int = int.from_bytes(bytes_array, byteorder='big', signed=False)

    return base36_encode(bytes_to_int)

# {"latitude":19.982105,"longitude":110.313309}
def get_geo(lat = '{"latitude":20.982105,"longitude":111.313309}'):
    result = base64.b64encode(str(lat).encode())
    return result


def get_mac():
    alphabet = ''.join(str(uuid.uuid1()).split('-'))
    deviceId = alphabet[:16]

    mac = f"{random.choice(alphabet) + random.choice(alphabet)}:{random.choice(alphabet) + random.choice(alphabet)}:{random.choice(alphabet) + random.choice(alphabet)}:{random.choice(alphabet) + random.choice(alphabet)}:{random.choice(alphabet) + random.choice(alphabet)}:{random.choice(alphabet) + random.choice(alphabet)}"
    device={
        "android_id":deviceId,
        "mac":mac
    }
    return device


###------------------------------------------------------------------------------------------
def get_search_id():
    v9 = int(time.time() * 1000)
    v4 = 0
    v7 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    v9_1 = v9 & 0x7FFFFFFFFFFFFFFF
    v4_1 = v4 & 0x7FFFFFFFFFFFFFFF

    for i in range(8):
        v6 = 56 - (i << 3)
        v7[i] = unsigned_right_shitf(v9_1, v6)
        v7[i + 8] = unsigned_right_shitf(v4_1, v6)

    bytes_array = bytes(i % 256 for i in v7)
    search_id = base36_encode(int.from_bytes(bytes_array, byteorder='big', signed=False))
    return search_id


def get_xhs_session_id(time_str=None):
    time_str = time_str or int(time.time() * 1000)
    time_str = time_str & 0x7fffffffffffffff
    random_num = int((random.random() * float(0x7fffffffffffffff))) & 0x7fffffffffffffff

    big_integer = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    for i2 in range(8):
        i3 = 56 - (i2 << 3)
        big_integer[i2] = unsigned_right_shitf(time_str, i3)
        big_integer[i2 + 8] = unsigned_right_shitf(random_num, i3)
    bytes_array = bytes(i % 256 for i in big_integer)
    session_id = base36_encode(int.from_bytes(bytes_array, byteorder='big', signed=0))
    return session_id

def get_x_b3_tracid():
    e = ""
    for t in range(16):
        e += "abcdef0123456789"[math.floor(16 * random.random())]
    ##print(e)
    return e

def search_id():
    return get_search_id()


def session_id():
    return get_xhs_session_id()

if __name__ == '__main__':
    try:
        device=get_mac()
        print(device)


    except Exception as e:
        print("error:"+str(e))
        print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
        print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
