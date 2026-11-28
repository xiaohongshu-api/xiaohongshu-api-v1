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
    Desc: pip3 install httpx==0.27.2                  pip3 install httpx[http2]
"""
import datetime
import time
import urllib.parse

import json

import os

import os.path


LOG_FILE='log.txt'

class Log():
    def __init__(self):
        try:
            print('Log start')
        except Exception as e:
            print("__init__ error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def log(self,message):
        try:
            stamp = int(time.time())
            timestr=str(datetime.datetime.fromtimestamp(stamp))
            file = open(LOG_FILE, "a", encoding='utf-8')
            file.write(timestr + '\n')
            file.write(message + '\n')
            file.close()
        except Exception as e:
            print("__init__ error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

log=Log()
if __name__ == '__main__':
    try:
        print('log')


    except Exception as e:
        print("error:" + str(e))
        print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
        print(e.__traceback__.tb_lineno)  # 发生异常所在的行数