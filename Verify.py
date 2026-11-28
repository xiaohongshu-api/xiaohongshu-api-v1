# -*- coding: utf-8 -*-
"""
-------------------------------------------------
    Author: byc6352
    File: Monitor.py
    Time: 2025/10/04 08:03
    Technical Support:wx:byc6352 or metabycf QQ:39848872 telegram:byc01
-------------------------------------------------
    Change : 2025/10/04 08:03
-------------------------------------------------
    Install: 
pip3 install httpx==0.27.2                  
pip3 install httpx[http2]
pip3 install httpx[socks]
pip3 install pycryptodome
pip3 install requests
"""
import json
import urllib
import requests
import time
import function
from Accounts import accounts

target_seconds = 5 * 60
class Verify():
    def __init__(self):
        try:
            self.host='154.221.18.62:10080'
            self.config=function.jsonfromfile('config.txt')
            if 'verify_host' in self.config:
                self.host=self.config['verify_host']
            self.port=self.config['port']
            self.update_time = 0
        except Exception as e:
            print("__init__:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数

    def get_data(self):
        try:
            print('')
        except Exception as e:
            print("get_data:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
            return None

    def check_verify(self, url, res):
        # res.status_code == 461
        # res.status_code == 471  {"code":300017,"success":true,"msg":"访问链接异常","data":{}}
        # res.status_code == 471  {"code":300013,"success":true,"msg":"访问频次异常，请勿频繁操作或重启试试","data":{}}
        # res.status_code == 471  {"code":300020,"success":true,"msg":"该笔记暂不可见，看看其他内容吧","data":{}}
        # res.status_code == 471   {"code":300031,"success":true,"msg":"当前笔记暂时无法浏览","data":{}}
        try:
            if res.status_code == 461 or res.status_code == 471:
                headers = accounts.account['headers']
                ua = headers['User-Agent']
                device = self.parse_ua(ua)

                data = {
                    'verifyBiz': res.status_code,
                    'verifyUuid': res.headers['verifyuuid'],
                    'verifyType': res.headers['verifytype'],
                    'platform': device["platform"],
                    'appVersion': device["build"],
                    'deviceId': headers['x-legacy-did'],
                    'sourceSite': urllib.parse.quote(url),
                    'reg_headers': headers,
                    'User-Agent': ua
                }
                data = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
                url = f'http://{self.host}/sm/verify?key=234181402307'
                res0 = requests.post(url=url, data=data.encode('utf-8'),timeout=15)
                print(res0.status_code)
                print(res0.text)
                if res0.status_code != 200:
                    return False
                else:
                    return True
                # time.sleep(2)
                # url = 'http://42.243.171.120:10080/sm/result?key=234181402307&deviceId=' + headers['x-legacy-did']
                # for i in range(0, 100):
                #     time.sleep(0.5)
                #     res0 = requests.get(url)
                #     print(res0.status_code)
                #     print(res0.text)
                #     result = res0.json()
                #     if result['result'] == 0:
                #         return False
                #     if result['result'] == 1:
                #         return True
                #     if result['result'] == 2:
                #         continue
                # return False
            return True
        except Exception as e:
            print("check_slide error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
            return False

    def parse_ua(self, ua):
        try:
            version = ""
            platform = "ios"
            build = ""
            ua = ua.lower()
            if ua.find("android") > 0:
                platform = "android"
            fields = ua.split(" ")
            for field in fields:
                if field.startswith('version/'):
                    version = field.split("/")[1]
                if field.startswith('build/'):
                    build = field.split("/")[1]
            device = {
                "platform": platform,
                "version": version,
                "build": build
            }

            return device
        except Exception as e:
            print("parse_ua error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
            return None
    def update_host(self,host):
        try:
            self.host=host
            self.config['verify_host']=host
            function.savejson2file(self.config,'config.txt')
        except Exception as e:
            print("get_data:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
            return None

    def update_version(self):
        try:
            if self.update_time>0:
                now = time.time()
                run_duration = now - self.update_time
                if run_duration < target_seconds:
                    return
            index=0
            if self.port>=10001 and self.port<=10050:
                index=0
            if self.port>=10051 and self.port<=10100:
                index=1
            if self.port>=20001 and self.port<=20050:
                index=2
            if self.port>=30001 and self.port<=30050:
                index=3
            url=f'http://154.221.18.62:30001/update?account_index={index}&padName={self.port}'
            print(url)
            res=requests.get(url=url,timeout=10)
            if res!=None:
                print(res.status_code)
                print(res.text)
                self.update_time = time.time()
                print(function.timestr())
        except Exception as e:
            print("update_version:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
            return None


verify = Verify()
if __name__ == '__main__':
    print('')
