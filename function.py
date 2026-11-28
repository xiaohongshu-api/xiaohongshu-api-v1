# -*- coding: utf-8 -*-
"""
-------------------------------------------------
    Author: byc
    File: text2device.py
    Time: 2024/08/26 08:03
-------------------------------------------------
    Change Activity:2024/08/26 08:03
-------------------------------------------------
    Desc:
"""
import json
import random
import string
import datetime
import time
import codecs
import os
import sys
import re
# -------------------------------------------------功能函数区-------------------------------------
def loadfromfile(filename):
    try:
        file = open(filename, "r", encoding='utf-8')
        text = file.read()
        file.close()
    except IOError:
        print(f"Error: 没有找到文件或读取文件失败{filename}")
        print("error:" + str(e))
        print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
        print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
        return None
    else:
        return text

def jsonfromfile(filename):
    try:
        file = open(filename, "r", encoding='utf-8')
        text = json.load(file)
        file.close()
    except IOError:
        print(f"Error: 没有找到文件或读取文件失败{filename}")
        print("error:" + str(e))
        print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
        print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
        return None
    else:
        return text


def savetofile(filename, text):
    try:
        file = open(filename, "w", encoding='utf-8')
        file.write(text)
        file.close()
    except IOError:
        print("Error: 写入文件失败")

def appendtofile(filename, text):
    try:
        file = open(filename, "a", encoding='utf-8')
        file.write(text+'\n')
        file.close()
    except IOError:
        print("Error: 写入文件失败")


def cookies_raw_to_dic(cookie_raw_):
    """
    通过原始cookie转换cookie字典
    :param cookie_raw_: 浏览器原始cookie
    :return: 字典-cookies
    """
    cookies_dict = {}
    for line in cookie_raw_.strip("\n").split("; "):
        key, value = line.split("=", 1)
        cookies_dict[key] = value
    # print(cookies_dict)
    # return dict(line.split("=", 1) for line in cookie_raw.split("; "))
    return cookies_dict

def get_cookie(key,cookies):
    """
    从cookie中取值
    :param key: 键
    :return: 值
    """
    for line in cookies.strip("\n").split(";"):
        k, value = line.split("=", 1)
        if k==key:
            return value
    return None

def savejson2file(j,filename):
    try:
        with open(filename, "w", encoding="utf8") as f:
            json.dump(j, f, ensure_ascii=False, indent=4)
    except Exception as e:
        print("error:" + str(e))
        print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
        print(e.__traceback__.tb_lineno)  # 发生异常所在的行数


#数字+字母+符号
def getRandChar(n):
    l = []
    #sample = '0123456789abcdefghijklmnopqrstuvwxyz!@#$%^&*()-+=.'
    sample = random.sample(string.ascii_letters + string.digits, 62)## 从a-zA-Z0-9生成指定数量的随机字符： list类型
    sample = sample + list('!@#$%^&*()-+=.')#原基础上加入一些符号元素
    for i in range(n):
        char = random.choice(sample)#从sample中选择一个字符
        l.append(char)
    return ''.join(l)#返回字符串

def timestr():
    stamp = int(time.time())
    return str(datetime.datetime.fromtimestamp(stamp))

def restart():
    try:
        time.sleep(2)
        print('程序重启...')
            # 获取当前解释器路径
        p = sys.executable
            # 启动新程序(解释器路径, 当前程序)
        os.execl(p, p, *sys.argv)
            # 关闭当前程序
        sys.exit()
    except Exception as e:
        print('restart:', e)
        print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
        print(e.__traceback__.tb_lineno)  # 发生异常所在的行数

def del_bom(filename):
    try:
        with open(filename, 'r', errors='ignore',encoding='cp1252') as f:
            data=f.read()
            print(data[0:0])
            if data[:3]==codecs.BOM_UTF8:
                data=data[3:]
                with open(filename,'w',encoding='utf-8') as f:
                    f.write(data)
    except Exception as e:
        print("error:" + str(e))
        print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
        print(e.__traceback__.tb_lineno)  # 发生异常所在的行数

def extract_digits(text):
    try:
        pattern = r"\d{6}"
        result = re.findall(pattern, text)
        if len(result)>0:
            return result[0]
        else:
            return ''
    except Exception as e:
        print("error:" + str(e))
        print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
        print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
        return ''

if __name__ == '__main__':
    try:
        print('Excel')
        del_bom('userid_chengdu_1_000.txt')

    except Exception as e:
        print("error:" + str(e))
        print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
        print(e.__traceback__.tb_lineno)  # 发生异常所在的行数