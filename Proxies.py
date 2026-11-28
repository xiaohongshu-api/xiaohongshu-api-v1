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
    Desc:  https://shiqi.monster/
"""
import json
import random
import os
import time

import httpx

PROXY_FILE='proxy.txt'


# http://aqjc16q1:wmVax96e@219.153.101.168:3535
class Proxies():
    def __init__(self):
        try:
            filename=os.path.join(os.path.abspath(os.path.dirname(__file__)),PROXY_FILE)
            if os.path.exists(filename):
                with open(filename, "r", encoding="utf-8") as f:
                    lines = f.readlines()
                    self.proxy_list = []
                    for line in lines:
                        fields=line.split(':')
                        pwd=fields[3].replace('\n','')
                        url=f'http://{fields[2]}:{pwd}@{fields[0]}:{fields[1]}'
                        self.proxy_list.append(url)
            # filename=os.path.join(os.path.abspath(os.path.dirname(__file__)),'socks5.txt')
            # if os.path.exists(filename):
            #     with open(filename, "r", encoding="utf-8") as f:
            #         lines = f.readlines()
            #         self.proxy_list = []
            #         for line in lines:
            #             line=line.replace('\n','')
            #             self.proxy_list.append(line)
        except Exception as e:
            print("__init__ error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_proxy(self,index=-1):

        try:
            if index == -1:
                index = random.randint(0, len(self.proxy_list) - 1)
            if index >= len(self.proxy_list):
                index = 0
            proxies = {
                "http": self.proxy_list[index],
                "https": self.proxy_list[index]
            }
            return proxies,index

        except Exception as e:
            print("get_proxy error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
            return None

    def get_proxy_httpx(self, index=-1):

        try:
            if index == -1:
                index = random.randint(0, len(self.proxy_list) - 1)
            if index >= len(self.proxy_list):
                index = 0
            proxies = {
                "http://": self.proxy_list[index],
                "https://": self.proxy_list[index]
            }
            return proxies
            #return None

        except Exception as e:
            print("get_proxy_httpx error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
            return None

    def httpx_test(self,index):
        try:
            print('test')
            url = 'http://httpbin.org/ip'
            # proxies = {
            #     "http://": "socks5://plgkhndv-rotate-US:bskf0ekzkaen@p.sunproxies.com:80",
            #     "https://": "socks5://plgkhndv-rotate-US:bskf0ekzkaen@p.sunproxies.com:80"
            # }
            if index>=len(self.proxy_list):
                index=0
            proxies=self.get_proxy_httpx(index)
            print(proxies)
            with httpx.Client(http2=True, verify=False, timeout=30,
                              proxies=proxies) as client:
                res = client.get(url=url)
                print(res.status_code)
                print(res.headers)
                print(res.text)
        except Exception as e:
            error = str(e)
            print("httpx_test error:" + error)
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def httpx_tests(self):
        try:
            for i in range(0,len(self.proxy_list)):
                self.httpx_test(i)
                time.sleep(1)
        except Exception as e:
            error = str(e)
            print("httpx_tests error:" + error)
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

proxy=Proxies()

if __name__ == '__main__':
    try:
        proxy.httpx_tests()
    except Exception as e:
        print("error:" + str(e))
        print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
        print(e.__traceback__.tb_lineno)  # 发生异常所在的行数