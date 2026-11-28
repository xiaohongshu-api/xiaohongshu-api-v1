# -*- coding: utf-8 -*-
"""
-------------------------------------------------
    Author: byc6352
    File: Comment.py
    Time: 2025/10/2 08:03
    Technical Support:wx:byc6352 or metabycf QQ:39848872 telegram:byc01
-------------------------------------------------
    Change Comment.py: 2025/10/2 08:03
-------------------------------------------------
    install:
pip3 install httpx==0.27.2
pip3 install httpx[http2]
pip3 install httpx[socks]
pip3 install pycryptodome
pip3 install requests
-------------------------------------------------
    Desc:
"""
import os.path

import requests
from requests.adapters import HTTPAdapter, Retry
import json
import urllib
import urllib.parse
import function
import httpx
#import proxy
import random
import time
import datetime
import parameters
from XRayTraceID import xray
from RegisterData import registerData
import hashlib
import uuid
import shield
from Proxies import proxy
from Accounts import accounts
import random
from xhs_mini_crypto import generate_all_headers
from PrintColor import PrintColor
from CryptData import cryptdata
PROXY_FILE='proxy.txt'
CONFIG_FILE='config.txt'

class Comment():
    def __init__(self):
        try:
            self.proxies=proxy.get_proxy_httpx(-1)
            self.isUpdate=True
            print(self.proxies)
            self.build="8950809"    #8960817   8950809
            self.versionName='8.95.0'   #  8.96.0        8.95.0
            self.Host='as.xiaohongshu.com'   #  edith.rnote.com    as.xiaohongshu.com
            self.Host2 = 'edith.xiaohongshu.com'  #  edith.rnote.com   edith.xiaohongshu.com
            self.fid=''

            self.X_Mini_Mua='eyJhIjoiRUNGQUFGMDEiLCJjIjo4NCwiayI6IjMzMmE2MGJkZDJmYWM5YjllZGRhYzQ0Y2IzYzIzZmQyNTVmYTg3NzE1NmE1ZWQxYjAwMjAwODgzOGM3Y2MzNTQiLCJwIjoiYSIsInMiOiJiZDRmMGFjMzViMGNkMjg5NWIzYmY3YmJiM2E4YjU4MDExOTRkNmIyMDRjM2E3ZTNiZmI5ZmU3YTRiNTViNTg1YTVmMzhiNzU1ZjMwYmNiZGNjNjEzODdiNGFhMDExNzkxMTA2MGViNWMyMzNmNDkzOTRmNjk5YWRkMjQ0MzczYyIsInQiOnsiYyI6MjksImQiOjUsImYiOjAsInMiOjQwOTgsInQiOjYyNTgxMzYzMCwidHQiOlsxXX0sInUiOiIwMDAwMDAwMDczMzg2OGQ1NmFmZjdkZDIzM2JlMDkyZDk3YTJiNzAxIiwidiI6IjIuOS4yNyJ9.hafWndlgsgB6oGMrPrjAVfL52lftfAMxpxNHBKWh3lksF3W7_ebc3aDKz6_vWxmbCvdqQsaAb6Zx9WznrFjlVElQKCQzoeZYgcgvjrUiWsItnQLCC7K-KVmUJtF2eKq3ipJxpxq7Kwx3M31ihdwPbOMeFlidmIEaCCLTDDFTg7CN15eS2V9PYUs91ADMYtSDeV_oEFIlBbwUJqZNSGBbgQe82eogmehPBPKO0EYf7E4uu4GEBkALcD9mx6X91gQzNzD5r_ADykeuI47ZLH-H7KA5IN_ohVqL1uv6NCTzuYhFmKL-LIGmLN8DMXrke-Vh8r1DR1GkTk2c8jD-BhIKcwKY29q970XIs9k-wIzGhwJAaVPiiuiD_9LnAPhE_I6VNJLxwp9VH5wNmIFJrPyxFhtd93NaOm-fMYSrXk2VGuxY3XcwtSFXowjuTbSpadXqdEZs8QfKwCZEqZnk1Ld4KxHAmFhbIjrTL_FJU3_4mAzqmNFrjRoc5X5eYmvSXx8gu_9tn3GcnYfwHIoHn_TdZFRkYifa2ySlLdqwHekIjmum4rHpgXqIkHuqLf9F7sV2xu_C0McjGJC73TfXts2fL7ou1A7dTn-_HDOuVon8Qon3NRIs-YopKmbPnWrBzELV8q2Io6qnbPT-TSizoHYzE7JGeMxuD97UDwk3tZ4chnmc21UfKD7rEBptMK8e8ZeTJwcba_AkATqsV7FSbZh1rnKFHXSKp3pgFWUtl_2GZPv_W-hPJjs0rXNkGOQrRk-Kz_DcrW-uLTXL5UNyxtMiXrhudWycXLg2fpLNXAimKkZB2UKWzUfJeLc2IpLgerj3mdSvAcrNpQ4Vtbb2dg71rgilaSX5Aahzn80Ap-84fVsaE1r7o_7sE4zO4hsq9J_GOPIiqaw31U__SBXZdbS3100HJ0lbBwHSl5rjVeoGHfF9ePG2Q58emWz_esBC4C72OHr2IUgaCX_1xXksHOVEQS4toU_0gJWM0Y5ejYC5jLFuslaGw1fU72WKjQQCnq1bRMP5xyaX31nXnKkjXIuXYSJqnDxiiO8LDlQqMwumwiqd8t2tZhDE6dWiwfO7hgThYR6p-i9gwCBc6Sk57r8hF7d3n_4fSKm4LBuaXDSzSYW-hNkXsZuuZbtsW28Zvs-WZTy54hR-WRpXpzKfD1c-lTj1V0fHNUVcle7fWi6blF6ab0F9XcB6lvJCAtNGW6d4uraW1UrFZsJzfFobfBMWupEffNXYxMuWsxEaJvkfEsPd9IpBueREEX1Bzgw8fO4BSram4OkIrDvm67_Dvtcp0BQlcsZuZmPPcs-LgIPdumI.'
            self.X_Mini_Sig='13f645df66bb36bfcd3a8a9231e61126b5849eff6545679cef9629e1527e4262'
            self.X_Mini_S1='AFQAAAABzwt+aFjR18XGddk5QMJhrSszjhsz1vlz0VErb/DtEedHe+Y+pMryXPTrKLidvgwsFcH2D2uP5qc='

            tmp=str(random.randint(1111,9999))
            self.brand=f'PFGM00{tmp}'
            self.User_Agent=f'Dalvik/2.1.0 (Linux; U; Android 11; PFGM00{tmp} 18 Pro Build/RKQ1.213716.008) Resolution/720*1280 Version/8.95.0 Build/8950809 Device/(PFGM00;PFGM00{tmp} 18 Pro) discover/8.95.0 NetType/WiFi'

            self.androidid=None
            self.deviceId=None
            self.hmac=None
            self.request_error = 0
            self.g=None
            self.sid=None
            self.did=None
            self.userid = None
            self.gdata=None
            self.busy=False
            self.count=0
            self.devices=function.jsonfromfile('devices.txt')
            self.devices_index =int(function.loadfromfile('devices_index.txt'))
            self.deviceinfo={
                "platform": "android",
                "version": self.versionName,
                "build": self.build,
                "brand": "PFGM00"
            }
            self.source='remote'
            self.config=function.jsonfromfile('config.txt')
            self.source_server=f'{self.config["comment_server"]["host"]}:{self.config["comment_server"]["port"]}'
            self.get_comment_data()
        except Exception as e:
            print("__init__ error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_comment_data(self):
        try:
            if os.path.exists('comment_account.txt'):
                account=function.jsonfromfile('comment_account.txt')
                headers=account['headers']
                body = account['body']
                self.X_Mini_Mua =headers['X-Mini-Mua']
                self.X_Mini_Sig = headers['X-Mini-Sig']
                self.X_Mini_S1= headers['X-Mini-S1']
                self.User_Agent =headers['User-Agent']

                self.brand =body['brand']
                self.deviceId =body['deviceId']
                self.g =body['g']
                self.sid = body['sid']
                self.did = body['did']
                self.userid = body['userid']

                self.hmac = account['main_hmac']
            else:
                self.update_device(True)
        except Exception as e:
            print("get_data error:", e)
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def save_comment_data(self):
        try:
            t = str(int(time.time()))
            headers={
                "Accept": "application/json, text/plain, */*",
                "Accept-Language": "zh-cn",
                "Host": "edith.xiaohongshu.com",
                "Xy-Direction": "90",
                "X-B3-TraceId": "c8981c57e4d864df",
                "X-Xray-Traceid": "",
                "X-Legacy-Did": self.deviceId,
                "X-Legacy-Fid": "",
                "X-Legacy-Sid": self.sid,
                "X-Mini-Gid":self.g,
                "X-Mini-Sig": self.X_Mini_Sig,
                "X-Mini-Mua":self.X_Mini_Mua,
                "X-Mini-S1":self.X_Mini_S1,
                "Xy-Common-Params": f"fid={self.fid}&gid={self.g}&device_model=phone&tz=Asia%2FShanghai&channel=Guanfang&versionName=8.95.0&deviceId={self.deviceId}&platform=android&sid={self.sid}&identifier_flag=4&project_id=ECFAAF&x_trace_page_current=login_full_screen_sms_page&lang=zh-Hans&app_id=ECFAAF01&uis=light&teenager=0&active_ctry=&cpu_name=Qualcomm+Technologies%2C+Inc+SDM778G&dlang=zh&data_ctry=CN&SUE=0&launch_id={t}&origin_channel=Guanfang&overseas_channel=0&mlanguage=zh_cn&folder_type=none&auto_trans=0&t={t}&build=8950809&holder_ctry=CN&did={self.did}",
                "User-Agent": self.User_Agent,
                "Referer": "https//app.xhs.cn/",
                "Shield": "",
                "Xy-Platform-Info": f"platform=android&build=8950809&deviceId={self.deviceId}",
            }
            body={
                "brand":self.brand,
                "deviceId":self.deviceId,
                "g":self.g,
                "sid":self.sid,
                "did":self.did,
                "userid":self.userid
            }
            account={
                "headers":headers,
                "body":body,
                "main_hmac":self.hmac,
                "create_time": function.timestr(),
                "update_time":function.timestr()
            }
            function.savejson2file(account,'comment_account.txt')
        except Exception as e:
            print("save_data error:", e)
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_headers_params(self):
        try:
            tmp=str(random.randint(1111,9999))
            self.brand=f'PFGM00{tmp}'
            self.User_Agent=f'Dalvik/2.1.0 (Linux; U; Android 11; PFGM00{tmp} 18 Pro Build/RKQ1.213716.008) Resolution/720*1280 Version/8.95.0 Build/8950809 Device/(PFGM00;PFGM00{tmp} 18 Pro) discover/8.95.0 NetType/WiFi'
        except Exception as e:
            print("get_headers_params error:", e)
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def name_uuid_from_bytes(self,name: bytes) -> uuid.UUID:
        """
        实现 Java UUID.nameUUIDFromBytes(byte[] name) 的 Python 版本
        输入：字节数组（如字符串需先 encode，例："test".encode('utf-8')）
        输出：uuid.UUID 对象（Version 3）
        """
        # 1. 计算输入字节数组的 MD5 哈希（16 字节）
        md5_hash = hashlib.md5(name).digest()

        # 2. 转换为可变字节列表（便于修改特定位）
        md5_bytes = list(md5_hash)

        # 3. 设置 Version 为 3（修改第 6 字节的高 4 位为 0011）
        # 原理：0x3F 是 00111111，先清除高 4 位，再用 0x30（00110000）设置高 4 位
        md5_bytes[6] = (md5_bytes[6] & 0x3F) | 0x30

        # 4. 设置 Variant 为 RFC 4122（修改第 8 字节的高 2 位为 10）
        # 原理：0xBF 是 10111111，清除高 2 位后保留低 6 位，高 2 位固定为 10
        md5_bytes[8] = (md5_bytes[8] & 0xBF) | 0x80

        # 5. 将修改后的字节数组转换为 UUID 对象
        result = uuid.UUID(bytes=bytes(md5_bytes))
        return str(result)

    def get_shield(self,url,xy_common_params,xy_direction,xy_platform_info,data):
        try:
            shield.GlobalData.build_id = self.build
            shield.GlobalData.hmac = self.hmac
            shield.GlobalData.device_id = self.deviceId
            url_dict = urllib.parse.urlparse(url)
            path_param = url_dict.path + url_dict.query
            text = path_param +xy_common_params + xy_direction + xy_platform_info + data
            shield_id = shield.shield2(text)
            return shield_id
        except Exception as e:
            print("get_shield error:", e)
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
            return ''


    def randomPhone(self):
        j = random.randint(1, 9)
        phone = str(j)
        for i in range(0, 9):
            j = random.randint(0, 9)
            phone += str(j)
        return phone


    def init_client(self):
        try:
            proxies = proxy.get_proxy_httpx(-1)
            print(proxies)
            self.client = httpx.Client(http2=True, verify=False, timeout=30, proxies=proxies)
            return True
        except Exception as e:
            self.client = httpx.Client(http2=True, verify=False, timeout=30)
            print("init_client error:", e)
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
            return False

    def request_safe(self, url, headers, data=None):
        try:
            if data == None or data == "":
                res = self.client.get(url=url, headers=headers, timeout=60)
            else:
                res = self.client.post(url=url, headers=headers, data=data.encode('utf-8'), timeout=60)
            res.encoding = "utf-8"
            self.request_error = 0
            return res

        except Exception as e:
            print("request_safe error:", e)
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
            self.request_error += 1
            if self.request_error < 3:
                time.sleep(1)
                self.init_client()
                return self.request_safe(url=url, headers=headers, data=data)
            return None

    def get_hmac(self):
        try:
            phone = self.randomPhone()
            url = f'https://edith.xiaohongshu.com/api/sns/v1/system_service/vfc_code?phone={phone}&zone=1&type=login'
            xy_direction="90"
            xy_platform_info =f"platform=android&build=8950809&deviceId={self.deviceId}"
            headers = {
                "Connection": "Keep-Alive",
                "Accept": "*/*",
                "Accept-Language": "zh-cn",
                "Host": "edith.xiaohongshu.com",
                "Referer": "https//app.xhs.cn/",
                "User-Agent": self.User_Agent, #"Dalvik/2.1.0 (Linux; U; Android 11; PFGM007796 18 Pro Build/RKQ1.213716.008) Resolution/720*1280 Version/8.95.0 Build/8950809 Device/(PFGM00;PFGM007796 18 Pro) discover/8.95.0 NetType/WiFi",
                "Shield": "XYAAAAAwAAAAEAAABTAAAAUzUWEe0xG1IbD9/c+aCLOlKGmTtFa+lG434GeeFfQKpElNW0mednT52p/+Jez8Mv28l+2KBhGQwbQmWOYLv32CNm0LCV0XzforuR6ZR7O0hWI/e7",
                "X-Legacy-Did": self.deviceId,
                "Xy-Direction": xy_direction, # "90",
                "Xy-Platform-Info": xy_platform_info, # f"platform=android&build=8850947&deviceId={self.deviceId}",
                "X-Xray-Traceid": xray.get_xray() ,
                "X-B3-TraceId": parameters.get_x_b3_tracid(),
                "X-Mini-S1": self.X_Mini_S1, #"AHIAAAABpuhGy3nSEQukgqZHf9fVlVtpfQ6+D9Q4hDr+O4ypkPXe4I4S0WcmSjR1XQUQJPDVYdaA46EfHeI=",
                "X-Legacy-Fid": self.fid, #"1758088201077e982d28f31e44e494be7770d87c5d121",
                "X-Mini-Sig": self.X_Mini_Sig, #"ce626c0ce7d2b34faa43aab3d0c6e67153d67256c268ab5e32868360998e05ea",
            }
            #url_dict = urllib.parse.urlparse(url)
            x_mini=self.get_mini(method='GET',url=url,body=b'')
            if x_mini!=None:
                headers["X-Mini-S1"]=x_mini['x-mini-s1']
                headers["X-Mini-Sig"] = x_mini['x-mini-sig']
                headers["X-Mini-Mua"] = x_mini['x-mini-mua']

            shield_id=self.get_shield(url=url,xy_common_params='',xy_direction=xy_direction,xy_platform_info=xy_platform_info,data='')
            headers["Shield"] = shield_id
            res = self.request_safe(url, headers)
            print(url)
            print(res.status_code)
            print(res.headers)
            print(len(res.text))
            self.hmac=res.headers['xy-ter-str']
            return res.headers['xy-ter-str']
        except Exception as e:
            print("get_hmac error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
            return None

    def register_android(self):

        try:
            t = str(int(time.time()))
            url = f'https://{self.Host}/api/v1/register/android'
            print(url)
            headers = {
                "Connection": "Keep-Alive",
                "Content-Type": "application/json; Charset=UTF-8",
                "Accept": "*/*",
                "Accept-Language": "zh-cn",
                "Host": self.Host,
                "Referer": f"https//{self.Host}/api/v1/register/android",
                "User-Agent": "okhttp/3.14.9.017",
                "X-Mini-Mua":self.X_Mini_Mua, # "eyJhIjoiRUNGQUFGMDEiLCJjIjozOSwiayI6IjhjN2U3ODc3NmZmNWQwZGNhODc5MTY3MDFkMTUzN2QxYzdlZTMzNDQ2MWNjNzk0MzI4ZDY3Mzk5MTA0ZDcwNzYiLCJwIjoiYSIsInMiOiI1MjQ1ZGJiNTU1NzlmMTc2NGNjN2ZiZTA3NTMwYzE3ZTVjZThmYzE2MTQ2YWJkNGRmZmQwMTFjMzIzNDY3ZmRiOTM1MDU2ODNhNDc0YTdjNTBhODJiNzFmNTA4YzRiMjZmN2I4NDk1MzVlNDkyOWUyZTM3N2ZhYTY2NzdkZTUyMSIsInQiOnsiYyI6MCwiZCI6MCwiZiI6MCwicyI6NDA5OCwidCI6MCwidHQiOltdfSwidSI6IjAwMDAwMDAwNzI1NjNmYjMzMGUzMGIwOTk3MzExZGU4M2QxZTNkOWQiLCJ2IjoiMi45LjI3In0.WWTukHUtceC7rivy43jucyKDZnxWFx-jd2WIGzaIyDt4PvKVVtYrHklnureuMcldP-FO5rWvkm2urg75LrseGnhQ0lz34_LrBo0iR0zN-8anRV5FZLY_Twwhl1IPd2_T2MLyiHF4v1NUH7INt-6DuwOWgemfbBsvgC3ZJpA_bmNeelRpw6uTMNyPvkJ2iIVXwiksDOVUvUCDQSsiSKrFU3cco6EdEqs9tarCfyf_Y3fPwboAQikS9_YVNa_cqpqCWRUwbIS6VrdKJ7ZC59cDTkjde_7HIySyFnzRcFuGwvWfQd-VbS-31m2VvzfLPpstCDNoIzsqao5E55IfneeRMaFafUB5xw_0H_0UBSIwtJtWYv5A-aR8mSPnQ0SwAzM_TA1CGC9ihV2p7TT-d38F8Gd3STf1FCl88MNXa0w8z_yRFxsR9RJwLmkWhGxyaRBCC2Suq7fbRHk4e_qVGYfiWT20L0NE651qL--cdgChN26vPvJyUH3KyHst04Du1whTL9s71PAxJSbH8FO-hRnqZGW9lDN3NbVi17LwblKH",
                "X-Mini-S1": self.X_Mini_S1, # "AAUAAAAB7Qt0vgXeqhIMqRfA7CwKID7JUQVUmdcftZIubFkWQRi0aXnYlDa4JpiuDEbNzdQ7zxrKsexhQDA=",
                "X-Mini-Sig": self.X_Mini_Sig, # "98ece9cc7559b8d0010d34d9d2144c1f363d618251960884b8e81fafc66e7950",
                "Xy-Common-Params": f"fid={self.fid}&gid=&device_model=phone&tz=Asia%2FShanghai&channel=Guanfang&versionName={self.versionName}&deviceId={self.deviceId}&platform=android&sid=&identifier_flag=0&project_id=ECFAAF&x_trace_page_current=&lang=zh-Hans&app_id=ECFAAF01&uis=light&teenager=0&active_ctry=&cpu_name=&dlang=zh&data_ctry=CN&SUE=0&launch_id={t}&origin_channel=Guanfang&overseas_channel=0&mlanguage=zh_cn&folder_type=none&auto_trans=0&t={t}&build={self.build}&holder_ctry=CN&did=",  #a14620eb53941df2206a07223ea20e5d
                "Content-Length": "1427",
            }

            #self.gdata=function.loadfromfile('g.txt')
            #j=json.loads(self.gdata)
            #old_deviceId=j['e']['device_id']
            #data = '{"a":"ECFAAF01","c":2,"d":"wj6rlSC0bLZEnCq1jpZ63fyelIjyIIoSo52cpwXBpDq2dQpzGEHV-4JF7aVA9J3CL4lHapWFzhRP3ZdHdOnPc5Ai0fe8mVActQBhXAxhzPXH6tc1rTxLCdRUV7dCkIhk4iMv_Va5iuR0Rj-qjG-ivfCAH2cNLTDDi-6jv6VVw4faikD6_KEv0x8MCt1Abc6Iup-_dojmcfW_IE-Swap5wlDOfZAf7oiJo8pjl8Ni7ilVBXXSW-wjX2gYTYJatjoJPOXKfCdRISJpa6vP9MgG7WH5BFsM0Y1iz_21dwVqSPyKdd8_FSnq-oy8SUxTSghq7GGsuSqfi-atgPL1yqbWUsaibJ7_-H_t18ajCD8LDnUjipnFWwIXrRNYxngU1t9n6KVSH2OHzHU_kDyT2cdHkzykRxg3_V59LXF2kIg0omQ9m5pa51DZ_MNBm9H-uoVc_Ux9o2crPcBUO68lN65jUVbjfPDrgTC_3VR3cIlIhj5bG1rBTVsvKsNWHg045iyYdUG97dUJ9mVQmVqSSHlPprhy5dQSz12P762H9f18asUp3jLgXxlSH_MSSwTTXo1Iw6Fr080jyzKx1YE-R9nt9Iex_m-dPCp7mA3Rc3qQLFvLHWQWZyceQjLIDAOtJJXcxkYnYJ8IAEf9QXFw2CZHrbBIRBMQeAjQDqlJxixUsCasqKycijZ6y1CHds7msKeizHv07xxV9OmCnwOSrhabR9Sob4vV4KnUzMk2oD1pK0lw5bh6WUh4osDwe7vB453OQ5JRaVHYaJWIOYX2k8AABQmrDJ_6ePq7HYmx8bJtMPQzqfF0zNMQJ-t1ZBjku9SJ7qY7Yy532FLWVbVlv2dGeLeXcIjO21JJXXBj4izLed3SgI407NWLHotCLHKLfB8R","e":{"device_id":"6aa47a03-a021-3574-92c9-ec06403486fd","sid":"","uid":""},"k":"90d9f7aaa230a2ab2073557b1a771611855b218b8a852cd64d909daa3bfd9e6e","e":{"device_id":"6aa47a03-a021-3574-92c9-ec06403486fd","sid":"","uid":""},"g":"","k":"90d9f7aaa230a2ab2073557b1a771611855b218b8a852cd64d909daa3bfd9e6e","p":"a","s":"4b082f819297c1d8e7f0e1512c111b5f5afe2511939e70d96ff7e1eadcf65c60db6f1a1664c9224803349e0817847a98abb0c1caed31ac923bc85318537bd000","u":"000000008873d9e976aada968dc7b7e2ee338e55","v":"2.9.11"}'

            #body=self.gdata.replace(old_deviceId,self.deviceId)
            body=registerData.get_data(deviceId=self.deviceId,user_agent=self.User_Agent,brand=self.brand)
            function.savetofile('g_body.txt',body)
            #print(body)
            #url_dict = urllib.parse.urlparse(url)
            x_mini = self.get_mini(method='POST', url=url, body=bytes(body, 'utf-8'))
            if x_mini != None:
                headers["X-Mini-S1"] = x_mini['x-mini-s1']
                headers["X-Mini-Sig"] = x_mini['x-mini-sig']
                headers["X-Mini-Mua"] = x_mini['x-mini-mua']
            function.savejson2file(headers, 'register_headers.txt')
            res=self.request_safe(url,headers,body)
            #res = requests.post(url=url, headers=headers,data=body.encode('utf-8'))
            print(res.status_code)
            print(res.headers)
            print(res.text)
            self.g=res.json()['data']['g']
            function.savejson2file(self.g,'g.txt')
            return self.g
        except Exception as e:
            print("register_android error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
            return None

    def activate(self):
        try:
            t = str(int(time.time()))
            url = f'https://{self.Host2}/api/sns/v1/user/activate'
            print(url)
            headers = {
                "Connection": "Keep-Alive",
                "Content-Type": "application/x-www-form-urlencoded; Charset=UTF-8",
                "Accept": "*/*",
                "Accept-Language": "zh-cn",
                "Host": self.Host2,
                "Referer": "https//app.xhs.cn/",
                "User-Agent": self.User_Agent,# "Dalvik/2.1.0 (Linux; U; Android 11; PFGM007796 18 Pro Build/RKQ1.213716.008) Resolution/720*1280 Version/8.95.0 Build/8950809 Device/(PFGM00;PFGM007796 18 Pro) discover/8.95.0 NetType/WiFi",
                "X-Legacy-Did": self.deviceId,
                "X-B3-TraceId": parameters.get_x_b3_tracid(),
                "X-Legacy-Fid": self.fid,# "1758088201077e982d28f31e44e494be7770d87c5d121",
                "Xy-Platform-Info": f"platform=android&build={self.build}&deviceId={self.deviceId}",
                "Shield": "XYAAQAAwAAAAEAAABTAAAAUzUWEe0xG1IbD9/c+qCLOlKGmTtFa+lG434HeeFeRKRElNW0mednT52p/+Jez8Mv28l+2KBhGQwbQmWOYLv32CNm0LC7nM6+RNdZtmgWMYcirBIL",
                "X-Mini-Mua": self.X_Mini_Mua,# "eyJhIjoiRUNGQUFGMDEiLCJjIjoxMCwiayI6IjkwZDlmN2FhYTIzMGEyYWIyMDczNTU3YjFhNzcxNjExODU1YjIxOGI4YTg1MmNkNjRkOTA5ZGFhM2JmZDllNmUiLCJwIjoiYSIsInMiOiJiMGM0ODhmMjA5ZTViMWZjYWI4MDY0ZDk5NDU3N2UyMjhkZDBhZjc2OTc1YjcyYjg5ZmIzNGJjZmU1YzJjN2VkNDE0OGNkZmFiOTM0OTE4M2ExOGRjM2MyMDdjZDNhMGM4Njg3NWZlMTlkYmM3YzcyYzhlZDg5MTkxZjIzNjY4MyIsInUiOiIiLCJ2IjoiMi45LjI3In0.QYTGvASxfd58yOvyKe61ldikwkcTK53AGBIsfHLlmq-WV90MrtKV3M-Rng7PVf6est8H34nzSIqrBgSanQDsifC4GISbDmT7zdd8k7MxuFV9c_C2EUrSzzG0RL6fJOLwdtvooYZPEk_5Vm8iudcCdGp6SlX2JNC09mGqjBq-cRVvVuvzD1TuckRws7LcV53Gv7G-yrJDFGKFYloMYb53ywBb6OO52D7hIRip5cxYiDxiB2TuV6eYRbdUHgpXW56ZaIKQK8rDD2XAFTNSzY1_83ykYLJ76SYQjgQoQz7dhz1sPS7qrejrN3RNUBr2jXlAVHQK4h_wIKhOnvebA7qxAyKq6erZHaWBjBmPdaX4VDwwnItnYRNPp5Y4EQO8M34tT8ssO0g2KfeKwBFDj9Qle3GuoN_VrFHc8pk7E2faG6HE7BCdDw8r-433D61m9LUj4IE5YYKm_ZLIntQ9Vp1UComwCWWBAgty4V5n8iTdQLGBD-HLx300jRYmy5slUZP7Avr3_IsHQJH12x3ymw9okNWEAMV3hE5dX1eNZjSCquFn5m-lwMtfcHjskbZ-5b2TidcbAKF9Pb0-N4wFspHQTqAQkRtenDKWMy-CLlrzCw00YGJAshoyb9kfmqnnSHQLfdFnXy0i6pKqMmi7K_dCaxwqCTSr",
                "X-Mini-Gid": self.g,
                "X-Xray-Traceid": xray.get_xray(),
                "X-Mini-S1": self.X_Mini_S1,# "AA0AAAAB/sJ1gliycddyISOjTcDBfEgZETOtghhSTZVIfgQfuIEhk6H0hJjKUWdn/OW62VZUFf641Foqj7Q=",
                "X-Mini-Sig": self.X_Mini_Sig,# "ce626c0ce7d2b34faa43aab3d0c6e67153d67256c268ab5e32868360998e05ea",
                "Xy-Direction":  "90",
                "Xy-Common-Params": f"fid={self.fid}&gid={self.g}&device_model=phone&tz=Asia%2FShanghai&channel=Guanfang&versionName={self.versionName}&deviceId={self.deviceId}&platform=android&sid=&identifier_flag=4&project_id=ECFAAF&x_trace_page_current=&lang=zh-Hans&app_id=ECFAAF01&uis=light&teenager=0&active_ctry=&cpu_name=&dlang=zh&data_ctry=CN&SUE=0&launch_id={t}&origin_channel=Guanfang&overseas_channel=0&mlanguage=zh_cn&folder_type=none&auto_trans=0&t={t}&build={self.build}&holder_ctry=CN&did=",
                #"Content-Length": "520",
            }
            param=headers["Xy-Common-Params"]
            xy_direction=headers["Xy-Direction"]
            xy_platform_info=headers["Xy-Platform-Info"]
            data=f'idfa=&idfv=&android_id={self.deviceId}&channel=&pasteboard=&category=%7C%7CVivo%3A%7B%22channel_info%22%3A%22YingYongBao%22%7D&oaid=2da67470d605dfe5a80afffe30a5d9c42e577be1aaba80538b011dab43b359cf&android_version=30&mac=&gaid=&attribution_id=&imei_encrypted=&install_time=2025-08-07%2011%3A38%3A20&install_first_open=true&open_url=&after_register=false&last_login_user_id=&extra_data=&source=0&did_cur_value=da90101d8244bc6795929a699eba2e81&did_last_value=default-currentDid&did_cur_source=LOCAL_GEN'
            #shield = self.postAutoShield895(param=param, deviceid=self.deviceId, hmac=self.hmac, req_url=url, direction=direction,body=data)
            shield_id=self.get_shield(url=url,xy_common_params=param,xy_direction=xy_direction,xy_platform_info=xy_platform_info,data=data)
            headers["Shield"] = shield_id
            #url_dict = urllib.parse.urlparse(url)
            x_mini = self.get_mini(method='POST', url=url, body=bytes(data, 'utf-8'))
            if x_mini != None:
                headers["X-Mini-S1"] = x_mini['x-mini-s1']
                headers["X-Mini-Sig"] = x_mini['x-mini-sig']
                headers["X-Mini-Mua"] = x_mini['x-mini-mua']
            res = self.request_safe(url=url, headers=headers, data=data)
            #print(url)
            print(res.status_code)
            print(res.headers)
            print(len(res.text))
            print(res.text)
            if res.text.find('账号激活异常')>0:
                return False
            #print(res.text)
            j=res.json()
            #function.savejson2file(j,'active.txt')
            self.sid='session.'+j['data']['session']
            did=j['data']['did_history_list_json']
            did=json.loads(did)
            self.did=did[0]['did']
            self.userid = j['data']['userid']
            print('注册成功：'+self.sid)
            return True
        except Exception as e:
            print("activate error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
            return False

    def get_comment_old(self,note_id,start,latest_v2):
        try:
            # cursor=''
            # index=0
            # #print('androidid='+self.androidid+',deviceId='+self.deviceId+',g='+self.g+',sid='+self.sid)
            # t = str(int(time.time()))
            # start = {"cursor": cursor, "index": index, "pageArea": "ALL"}
            # #start={"contextId":"75c1f9fb805143c49efa98b14204801b","index":1,"pageArea":"FOLDED"}
            # start=json.dumps(start,ensure_ascii=False,separators=(',',':'))
            # start=urllib.parse.quote(start)
            # start=''
            print(start)
            t = str(int(time.time()))
            url = f'https://edith.xiaohongshu.com/api/sns/v5/note/comment/list?note_id={note_id}&start={start}&num=15&show_priority_sub_comments=0&source=profile.userview&top_comment_id=&top_comment_id_v2=&exclude_comment_ids=&force_master=false&page_context=&preload_scene=&sort_strategy={latest_v2}'
            #url = f'https://edith.xiaohongshu.com/api/sns/v5/note/comment/list?note_id={note_id}&start=&num=15&show_priority_sub_comments=0&source=profile.userview&top_comment_id=&top_comment_id_v2=&exclude_comment_ids=&force_master=false&page_context=&preload_scene=&sort_strategy=latest_v2'
            print(url)
            headers = {
                "Connection": "Keep-Alive",
                "Accept": "application/json, text/plain, */*",
                "Accept-Language": "zh-cn",
                "Host": "edith.xiaohongshu.com",
                "Referer": "https//app.xhs.cn/",
                "User-Agent": self.User_Agent, # "Dalvik/2.1.0 (Linux; U; Android 11; PFGM007796 18 Pro Build/RKQ1.213716.008) Resolution/720*1280 Version/8.95.0 Build/8950809 Device/(PFGM00;PFGM007796 18 Pro) discover/8.95.0 NetType/WiFi",
                "Shield": "XYAAQAAwAAAAEAAABTAAAAUzUWEe0xG1IbD9/c+qCLOlKGmTtFa+lG434HeeFeRKRElNW0mednT52p/+Jez8Mv28l+2KBhGQwbQmWOYLv32CNm0LBq2f2SerA5RWYjN/NZkl4i",
                "X-Mini-Mua": self.X_Mini_Mua, # "eyJhIjoiRUNGQUFGMDEiLCJjIjoxMCwiayI6IjkwZDlmN2FhYTIzMGEyYWIyMDczNTU3YjFhNzcxNjExODU1YjIxOGI4YTg1MmNkNjRkOTA5ZGFhM2JmZDllNmUiLCJwIjoiYSIsInMiOiJiMGM0ODhmMjA5ZTViMWZjYWI4MDY0ZDk5NDU3N2UyMjhkZDBhZjc2OTc1YjcyYjg5ZmIzNGJjZmU1YzJjN2VkNDE0OGNkZmFiOTM0OTE4M2ExOGRjM2MyMDdjZDNhMGM4Njg3NWZlMTlkYmM3YzcyYzhlZDg5MTkxZjIzNjY4MyIsInUiOiIiLCJ2IjoiMi45LjI3In0.QYTGvASxfd58yOvyKe61ldikwkcTK53AGBIsfHLlmq-WV90MrtKV3M-Rng7PVf6est8H34nzSIqrBgSanQDsifC4GISbDmT7zdd8k7MxuFV9c_C2EUrSzzG0RL6fJOLwdtvooYZPEk_5Vm8iudcCdGp6SlX2JNC09mGqjBq-cRVvVuvzD1TuckRws7LcV53Gv7G-yrJDFGKFYloMYb53ywBb6OO52D7hIRip5cxYiDxiB2TuV6eYRbdUHgpXW56ZaIKQK8rDD2XAFTNSzY1_83ykYLJ76SYQjgQoQz7dhz1sPS7qrejrN3RNUBr2jXlAVHQK4h_wIKhOnvebA7qxAyKq6erZHaWBjBmPdaX4VDwwnItnYRNPp5Y4EQO8M34tT8ssO0g2KfeKwBFDj9Qle3GuoN_VrFHc8pk7E2faG6HE7BCdDw8r-433D61m9LUj4IE5YYKm_ZLIntQ9Vp1UComwCWWBAgty4V5n8iTdQLGBD-HLx300jRYmy5slUZP7Avr3_IsHQJH12x3ymw9okNWEAMV3hE5dX1eNZjSCquFn5m-lwMtfcHjskbZ-5b2TidcbAKF9Pb0-N4wFspHQTqAQkRtenDKWMy-CLlrzCw00YGJAshoyb9kfmqnnSHQLfdFnXy0i6pKqMmi7K_dCaxwqCTSr",
                "X-Legacy-Did": self.deviceId,
                "Xy-Common-Params": f"fid={self.fid}&gid={self.g}&device_model=phone&tz=Asia%2FShanghai&channel=Guanfang&versionName=8.95.0&deviceId={self.deviceId}&platform=android&sid={self.sid}&identifier_flag=4&project_id=ECFAAF&x_trace_page_current=login_full_screen_sms_page&lang=zh-Hans&app_id=ECFAAF01&uis=light&teenager=0&active_ctry=&cpu_name=Qualcomm+Technologies%2C+Inc+SDM778G&dlang=zh&data_ctry=CN&SUE=0&launch_id={t}&origin_channel=Guanfang&overseas_channel=0&mlanguage=zh_cn&folder_type=none&auto_trans=0&t={t}&build=8950809&holder_ctry=CN&did={self.did}",
                "X-Legacy-Sid":self.sid,
                "Xy-Direction": "90",
                "Xy-Platform-Info": f"platform=android&build=8950809&deviceId={self.deviceId}",
                "X-Mini-Gid": self.g,
                "X-Xray-Traceid": xray.get_xray(),
                "X-B3-TraceId": parameters.get_x_b3_tracid(),
                "X-Mini-S1": self.X_Mini_S1, # "AAEAAAAB8kbDjZXVRKj03DxsJZ9qlk/bZxG1Fai9QY/TzR32A7/x6xPMqkBJv7tkV9+zFGWvl7/YHIvVVT4=",
                "X-Legacy-Fid": self.fid, # "1758088201077e982d28f31e44e494be7770d87c5d121",
                "X-Mini-Sig": self.X_Mini_Sig, # "ce626c0ce7d2b34faa43aab3d0c6e67153d67256c268ab5e32868360998e05ea",
            }
            param=headers["Xy-Common-Params"]
            xy_direction=headers["Xy-Direction"]
            xy_platform_info=headers["Xy-Platform-Info"]
            # shield = self.getAutoShield895(param=param, deviceid=self.deviceId, hmac=self.hmac, req_url=url, direction=direction)
            shield_id=self.get_shield(url=url,xy_common_params=param,xy_direction=xy_direction,xy_platform_info=xy_platform_info,data='')
            headers["Shield"] = shield_id
            # url_dict = urllib.parse.urlparse(url)
            # #print(url_dict.path+';'+url_dict.query)
            # x_mini=get_mini(method='GET',path=url_dict.path,query=url_dict.query,body=b'',gid=self.g,deviceinfo=self.deviceinfo)
            x_mini=self.get_mini(method='GET',url=url,body=b'')
            if x_mini!=None:
                print(x_mini)
                headers["X-Mini-S1"]=x_mini['x-mini-s1']
                headers["X-Mini-Sig"] = x_mini['x-mini-sig']
                headers["X-Mini-Mua"] = x_mini['x-mini-mua']
            function.savejson2file(headers,'comment_old_headers.txt')
            #print(headers)
            res = self.request_safe( url, headers)

            if res!=None:
                print(res.status_code)
                print(res.headers)

                if len(res.text) < 200:
                    print(res.text)
                    if res.status_code == 406:
                        hmac = res.headers["Xy-Ter-Str"]
                        self.hmac=hmac
                        print(hmac)
                else:
                    print(len(res.text))
                    self.count += 1
                    if self.count % 100==0:
                        filename = 'data/devices.txt'
                        function.appendtofile(filename,self.deviceId+'----'+str(self.count))
                print(self.count)
                #return res.text
            else:
                print('res=None')

            return res
        except Exception as e:
            print("get_comment error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
            return None

    def get_feed_old(self,note_id):
        try:

            t = str(int(time.time()))
            url = f'https://edith.xiaohongshu.com/api/sns/v1/note/imagefeed?note_id=6abf45710000000018039231&page=1&has_ads_tag=false&num=5&fetch_mode=1&source=explore&source_scene=&ads_track_id=&ads_track_url=&from_rec_local=false&extra_params=%7B%22co_author_id%22%3A%22%22%2C%22is_out_of_china%22%3A0%2C%22longtext_collection%22%3A0%2C%22screen_height%22%3A2248%2C%22screen_width%22%3A1080%2C%22track_info%22%3A%22%22%7D'
            #url = f'https://edith.xiaohongshu.com/api/sns/v5/note/comment/list?note_id={note_id}&start=&num=15&show_priority_sub_comments=0&source=profile.userview&top_comment_id=&top_comment_id_v2=&exclude_comment_ids=&force_master=false&page_context=&preload_scene=&sort_strategy=latest_v2'
            print(url)
            headers = {
                "Connection": "Keep-Alive",
                "Accept": "application/json, text/plain, */*",
                "Accept-Language": "zh-cn",
                "Host": "edith.xiaohongshu.com",
                "Referer": "https//app.xhs.cn/",
                "User-Agent": self.User_Agent, # "Dalvik/2.1.0 (Linux; U; Android 11; PFGM007796 18 Pro Build/RKQ1.213716.008) Resolution/720*1280 Version/8.95.0 Build/8950809 Device/(PFGM00;PFGM007796 18 Pro) discover/8.95.0 NetType/WiFi",
                "Shield": "XYAAQAAwAAAAEAAABTAAAAUzUWEe0xG1IbD9/c+qCLOlKGmTtFa+lG434HeeFeRKRElNW0mednT52p/+Jez8Mv28l+2KBhGQwbQmWOYLv32CNm0LBq2f2SerA5RWYjN/NZkl4i",
                "X-Mini-Mua": self.X_Mini_Mua, # "eyJhIjoiRUNGQUFGMDEiLCJjIjoxMCwiayI6IjkwZDlmN2FhYTIzMGEyYWIyMDczNTU3YjFhNzcxNjExODU1YjIxOGI4YTg1MmNkNjRkOTA5ZGFhM2JmZDllNmUiLCJwIjoiYSIsInMiOiJiMGM0ODhmMjA5ZTViMWZjYWI4MDY0ZDk5NDU3N2UyMjhkZDBhZjc2OTc1YjcyYjg5ZmIzNGJjZmU1YzJjN2VkNDE0OGNkZmFiOTM0OTE4M2ExOGRjM2MyMDdjZDNhMGM4Njg3NWZlMTlkYmM3YzcyYzhlZDg5MTkxZjIzNjY4MyIsInUiOiIiLCJ2IjoiMi45LjI3In0.QYTGvASxfd58yOvyKe61ldikwkcTK53AGBIsfHLlmq-WV90MrtKV3M-Rng7PVf6est8H34nzSIqrBgSanQDsifC4GISbDmT7zdd8k7MxuFV9c_C2EUrSzzG0RL6fJOLwdtvooYZPEk_5Vm8iudcCdGp6SlX2JNC09mGqjBq-cRVvVuvzD1TuckRws7LcV53Gv7G-yrJDFGKFYloMYb53ywBb6OO52D7hIRip5cxYiDxiB2TuV6eYRbdUHgpXW56ZaIKQK8rDD2XAFTNSzY1_83ykYLJ76SYQjgQoQz7dhz1sPS7qrejrN3RNUBr2jXlAVHQK4h_wIKhOnvebA7qxAyKq6erZHaWBjBmPdaX4VDwwnItnYRNPp5Y4EQO8M34tT8ssO0g2KfeKwBFDj9Qle3GuoN_VrFHc8pk7E2faG6HE7BCdDw8r-433D61m9LUj4IE5YYKm_ZLIntQ9Vp1UComwCWWBAgty4V5n8iTdQLGBD-HLx300jRYmy5slUZP7Avr3_IsHQJH12x3ymw9okNWEAMV3hE5dX1eNZjSCquFn5m-lwMtfcHjskbZ-5b2TidcbAKF9Pb0-N4wFspHQTqAQkRtenDKWMy-CLlrzCw00YGJAshoyb9kfmqnnSHQLfdFnXy0i6pKqMmi7K_dCaxwqCTSr",
                "X-Legacy-Did": self.deviceId,
                "Xy-Common-Params": f"fid={self.fid}&gid={self.g}&device_model=phone&tz=Asia%2FShanghai&channel=Guanfang&versionName=8.95.0&deviceId={self.deviceId}&platform=android&sid={self.sid}&identifier_flag=4&project_id=ECFAAF&x_trace_page_current=login_full_screen_sms_page&lang=zh-Hans&app_id=ECFAAF01&uis=light&teenager=0&active_ctry=&cpu_name=Qualcomm+Technologies%2C+Inc+SDM778G&dlang=zh&data_ctry=CN&SUE=0&launch_id={t}&origin_channel=Guanfang&overseas_channel=0&mlanguage=zh_cn&folder_type=none&auto_trans=0&t={t}&build=8950809&holder_ctry=CN&did={self.did}",
                "X-Legacy-Sid":self.sid,
                "Xy-Direction": "90",
                "Xy-Platform-Info": f"platform=android&build=8950809&deviceId={self.deviceId}",
                "X-Mini-Gid": self.g,
                "X-Xray-Traceid": xray.get_xray(),
                "X-B3-TraceId": parameters.get_x_b3_tracid(),
                "X-Mini-S1": self.X_Mini_S1, # "AAEAAAAB8kbDjZXVRKj03DxsJZ9qlk/bZxG1Fai9QY/TzR32A7/x6xPMqkBJv7tkV9+zFGWvl7/YHIvVVT4=",
                "X-Legacy-Fid": self.fid, # "1758088201077e982d28f31e44e494be7770d87c5d121",
                "X-Mini-Sig": self.X_Mini_Sig, # "ce626c0ce7d2b34faa43aab3d0c6e67153d67256c268ab5e32868360998e05ea",
            }
            param=headers["Xy-Common-Params"]
            xy_direction=headers["Xy-Direction"]
            xy_platform_info=headers["Xy-Platform-Info"]
            # shield = self.getAutoShield895(param=param, deviceid=self.deviceId, hmac=self.hmac, req_url=url, direction=direction)
            shield_id=self.get_shield(url=url,xy_common_params=param,xy_direction=xy_direction,xy_platform_info=xy_platform_info,data='')
            headers["Shield"] = shield_id
            # url_dict = urllib.parse.urlparse(url)
            # #print(url_dict.path+';'+url_dict.query)
            # x_mini=get_mini(method='GET',path=url_dict.path,query=url_dict.query,body=b'',gid=self.g,deviceinfo=self.deviceinfo)
            x_mini=self.get_mini(method='GET',url=url,body=b'')
            if x_mini!=None:
                print(x_mini)
                headers["X-Mini-S1"]=x_mini['x-mini-s1']
                headers["X-Mini-Sig"] = x_mini['x-mini-sig']
                headers["X-Mini-Mua"] = x_mini['x-mini-mua']
            function.savejson2file(headers,'comment_old_headers.txt')
            #print(headers)
            res = self.request_safe( url, headers)

            if res!=None:
                print(res.status_code)
                print(res.headers)

                if len(res.text) < 200:
                    print(res.text)
                    if res.status_code == 406:
                        hmac = res.headers["Xy-Ter-Str"]
                        self.hmac=hmac
                        print(hmac)
                else:
                    print(len(res.text))
                    self.count += 1
                    if self.count % 100==0:
                        filename = 'data/devices.txt'
                        function.appendtofile(filename,self.deviceId+'----'+str(self.count))
                print(self.count)
                #return res.text
            else:
                print('res=None')

            return res
        except Exception as e:
            print("get_comment error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
            return None

    def get_androidid(self):
        try:
            url = f'http://154.221.18.62:12001/androidid?key=234181402307'
            res = requests.get(url, timeout=60)
            if res.status_code == 200:
                if res != None:
                    print(res.text)
                    data=res.json()
                    self.androidid=data['androidid']

        except Exception as e:
            print("get_deviceId error:", e)
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def update_sid(self):
        try:
            accounts.account['headers']['Host'] = 'edith.xiaohongshu.com'
            accounts.account['headers']['x-legacy-sid']=self.sid
            accounts.account['headers']['x-legacy-did'] = self.deviceId
            accounts.account['headers']['x-mini-gid'] = self.g
            xy_common_params = accounts.account['headers']["xy-common-params"]
            params = dict(urllib.parse.parse_qsl(xy_common_params))
            params["sid"] = self.sid
            params["did"] = self.did
            params["gid"] = self.g
            params["deviceId"] = self.deviceId
            accounts.account['headers']["xy-common-params"]= urllib.parse.urlencode(params)
            xy_platform_info = accounts.account['headers']["xy-platform-info"]
            info = dict(urllib.parse.parse_qsl(xy_platform_info))
            info["deviceId"] = self.deviceId
            accounts.account['headers']["xy-platform-info"] = urllib.parse.urlencode(info)
            accounts.set_hmac(self.hmac)
            accounts.accounts[accounts.index]=accounts.account
            function.savejson2file(accounts.accounts,'accounts.txt')
            accounts.load_count()
            print('已更新sid')
        except Exception as e:
            print("update_sid error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数


    def get_account(self):
        try:
            url = f'http://{self.source_server}/xhs/account?key=234181402307&index=-2'
            res = requests.get(url, timeout=30)
            if res.status_code == 200:
                index=res.json()['index']
                function.savejson2file(res.json(),'data.txt')
                PrintColor.red('下载成功：index='+str(index)+'----'+url)
                account=res.json()
                old=account['headers']
                new={}
                for key in old:
                    if key in ["Host", "Referer", "User-Agent", "X-B3-TraceId", "accept-encoding", "shield",
                               "x-legacy-did", "x-legacy-fid", "x-legacy-sid", "x-mini-gid", "x-mini-mua", "x-mini-s1",
                               "x-mini-sig", "x-xray-traceid", "xy-common-params", "xy-platform-info", "xy-scene"]:
                        value=old[key]
                        if key == "user-agent":
                            key = "User-Agent"
                        if key == "Host":
                            if value.find("rnote") > 0 and value != "edith.rnote.com":
                                value = "edith.rnote.com"
                            if value.find("xiaohongshu") > 0 and value != "edith.xiaohongshu.com":
                                value = "edith.xiaohongshu.com"
                        new[key] = value
                account['headers']=new
                return account
            PrintColor.red('下载失败：')
            return None
        except Exception as e:
            print("get_account error:", e)
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
            return None

    def update_device(self):
        try:
            self.proxies=proxy.get_proxy_httpx(-1)
            self.init_client()
            self.get_headers_params()
            #self.get_headers_params2()

            if self.source=='remote':
                account=self.get_account()
                if account!=None:
                    accounts.account=account
                    self.devices_index =account['index']
                    accounts.accounts['accounts'][0]=account
                    function.savejson2file(account, 'data.txt')
                    function.savejson2file(accounts.accounts,'accounts.txt')
            else:
                self.devices_index+=1
                if self.devices_index>=len(self.devices['accounts']):
                    self.devices_index=0
                self.devices_index = random.randint(0, len(self.devices['accounts'])-1)
                account=self.devices['accounts'][self.devices_index]
                function.savetofile('devices_index.txt', str(self.devices_index))
                function.savejson2file(account,'data.txt')
                accounts.account=function.jsonfromfile('data.txt')
                accounts.accounts['accounts'][0]=accounts.account
                function.savejson2file(accounts.accounts, 'accounts.txt')
            accounts.get_version()

            self.deviceId =accounts.account['headers']['x-legacy-did']
            # self.versionName=accounts.version
            # self.build=accounts.build
            # self.Host2=accounts.Host
            # if self.Host2=='edith.rnote.com':
            #     self.Host='as.rnote.com'
            print('初始化...', self.devices_index)
            if accounts.build!=self.build:
                #accounts.update_version(self.versionName,self.build)
                accounts.get_version()

            #self.deviceId = self.devices['accounts'][self.devices_index]['x-legacy-did']
            print(self.devices_index,'deviceId=' + self.deviceId)
            self.get_hmac()
            self.register_android()
            b=self.activate()
            if b:
                self.update_sid()
                self.save_comment_data()
                #self.profile_android()
            print('初始化完成v1.3')
            self.count=0

        except Exception as e:
            print("update_device error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数

        finally:
            self.busy = False

    def update_active_devices(self):
        try:
            account0=function.jsonfromfile('data.txt')
            if os.path.exists('active_devices.txt'):
                actives=function.jsonfromfile('active_devices.txt')
            else:
                actives={
                    'version':'1.0',
                    'count':0,
                    'accounts':[]
                }
            bUpdate=False
            for account in actives['accounts']:
                if account['headers']['x-legacy-did']==account0['headers']['x-legacy-did']:
                    account['success']+=1
                    bUpdate=True
                    break
            if bUpdate==False:
                account0['success']=1
                account0['create_time'] = function.timestr()
                account0['update_time'] = function.timestr()
                actives['accounts'].append(account0)
                actives['count']=len(actives['accounts'])
            function.savejson2file(actives,'active_devices.txt')
            PrintColor.blue('已更新active_device')
        except Exception as e:
            print("update_active_devices:", e)
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def update_deviceId(self,headers):
        try:
            deviceList=function.jsonfromfile('deviceIdList.json')
            i = random.randint(0, len(deviceList['deviceIdList'])-1)
            deviceId=deviceList['deviceIdList'][i]['deviceId']
            PrintColor.red(deviceId)
            headers['x-legacy-did']=deviceId

            xy_common_params = headers["xy-common-params"]
            xy_platform_info = headers["xy-platform-info"]
            params = dict(urllib.parse.parse_qsl(xy_common_params))
            params["deviceId"] = deviceId
            headers["xy-common-params"] = urllib.parse.urlencode(params)

            info = dict(urllib.parse.parse_qsl(xy_platform_info))
            info["deviceId"] = deviceId
            headers["xy-platform-info"] = urllib.parse.urlencode(params)
            return headers
        except Exception as e:
            print("update_deviceId error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数

    def get_data(self, url):
        try:
            print(url)
            t = str(int(time.time()))
            headers = {
                "Connection": "Keep-Alive",
                "Accept": "application/json, text/plain, */*",
                "Accept-Language": "zh-cn",
                "Host": "edith.xiaohongshu.com",
                "Referer": "https//app.xhs.cn/",
                "User-Agent": self.User_Agent,
                # "Dalvik/2.1.0 (Linux; U; Android 11; PFGM007796 18 Pro Build/RKQ1.213716.008) Resolution/720*1280 Version/8.95.0 Build/8950809 Device/(PFGM00;PFGM007796 18 Pro) discover/8.95.0 NetType/WiFi",
                "Shield": "XYAAQAAwAAAAEAAABTAAAAUzUWEe0xG1IbD9/c+qCLOlKGmTtFa+lG434HeeFeRKRElNW0mednT52p/+Jez8Mv28l+2KBhGQwbQmWOYLv32CNm0LBq2f2SerA5RWYjN/NZkl4i",
                "X-Mini-Mua": self.X_Mini_Mua,
                # "eyJhIjoiRUNGQUFGMDEiLCJjIjoxMCwiayI6IjkwZDlmN2FhYTIzMGEyYWIyMDczNTU3YjFhNzcxNjExODU1YjIxOGI4YTg1MmNkNjRkOTA5ZGFhM2JmZDllNmUiLCJwIjoiYSIsInMiOiJiMGM0ODhmMjA5ZTViMWZjYWI4MDY0ZDk5NDU3N2UyMjhkZDBhZjc2OTc1YjcyYjg5ZmIzNGJjZmU1YzJjN2VkNDE0OGNkZmFiOTM0OTE4M2ExOGRjM2MyMDdjZDNhMGM4Njg3NWZlMTlkYmM3YzcyYzhlZDg5MTkxZjIzNjY4MyIsInUiOiIiLCJ2IjoiMi45LjI3In0.QYTGvASxfd58yOvyKe61ldikwkcTK53AGBIsfHLlmq-WV90MrtKV3M-Rng7PVf6est8H34nzSIqrBgSanQDsifC4GISbDmT7zdd8k7MxuFV9c_C2EUrSzzG0RL6fJOLwdtvooYZPEk_5Vm8iudcCdGp6SlX2JNC09mGqjBq-cRVvVuvzD1TuckRws7LcV53Gv7G-yrJDFGKFYloMYb53ywBb6OO52D7hIRip5cxYiDxiB2TuV6eYRbdUHgpXW56ZaIKQK8rDD2XAFTNSzY1_83ykYLJ76SYQjgQoQz7dhz1sPS7qrejrN3RNUBr2jXlAVHQK4h_wIKhOnvebA7qxAyKq6erZHaWBjBmPdaX4VDwwnItnYRNPp5Y4EQO8M34tT8ssO0g2KfeKwBFDj9Qle3GuoN_VrFHc8pk7E2faG6HE7BCdDw8r-433D61m9LUj4IE5YYKm_ZLIntQ9Vp1UComwCWWBAgty4V5n8iTdQLGBD-HLx300jRYmy5slUZP7Avr3_IsHQJH12x3ymw9okNWEAMV3hE5dX1eNZjSCquFn5m-lwMtfcHjskbZ-5b2TidcbAKF9Pb0-N4wFspHQTqAQkRtenDKWMy-CLlrzCw00YGJAshoyb9kfmqnnSHQLfdFnXy0i6pKqMmi7K_dCaxwqCTSr",
                "X-Legacy-Did": self.deviceId,
                "Xy-Common-Params": f"fid={self.fid}&gid={self.g}&device_model=phone&tz=Asia%2FShanghai&channel=Guanfang&versionName=8.95.0&deviceId={self.deviceId}&platform=android&sid={self.sid}&identifier_flag=4&project_id=ECFAAF&x_trace_page_current=login_full_screen_sms_page&lang=zh-Hans&app_id=ECFAAF01&uis=light&teenager=0&active_ctry=&cpu_name=Qualcomm+Technologies%2C+Inc+SDM778G&dlang=zh&data_ctry=CN&SUE=0&launch_id={t}&origin_channel=Guanfang&overseas_channel=0&mlanguage=zh_cn&folder_type=none&auto_trans=0&t={t}&build=8950809&holder_ctry=CN&did={self.did}",
                "X-Legacy-Sid": self.sid,
                "Xy-Direction": "90",
                "Xy-Platform-Info": f"platform=android&build=8950809&deviceId={self.deviceId}",
                "X-Mini-Gid": self.g,
                "X-Xray-Traceid": xray.get_xray(),
                "X-B3-TraceId": parameters.get_x_b3_tracid(),
                "X-Mini-S1": self.X_Mini_S1,
                # "AAEAAAAB8kbDjZXVRKj03DxsJZ9qlk/bZxG1Fai9QY/TzR32A7/x6xPMqkBJv7tkV9+zFGWvl7/YHIvVVT4=",
                "X-Legacy-Fid": self.fid,  # "1758088201077e982d28f31e44e494be7770d87c5d121",
                "X-Mini-Sig": self.X_Mini_Sig,  # "ce626c0ce7d2b34faa43aab3d0c6e67153d67256c268ab5e32868360998e05ea",
            }
            param = headers["Xy-Common-Params"]
            xy_direction = headers["Xy-Direction"]
            xy_platform_info = headers["Xy-Platform-Info"]
            url_dict = urllib.parse.urlparse(url)
            x_mini = self.get_mini(method='GET', url=url, body=b'')
            if x_mini != None:
                headers["X-Mini-S1"] = x_mini['x-mini-s1']
                headers["X-Mini-Sig"] = x_mini['x-mini-sig']
                #headers["X-Mini-Mua"] = x_mini['x-mini-mua']
            shield_id = self.get_shield(url=url, xy_common_params=param, xy_direction=xy_direction,
                                        xy_platform_info=xy_platform_info, data='')
            headers["Shield"] = shield_id
            # print(headers)
            function.savejson2file(headers, 'new_headers_register.txt')
            res = self.request_safe('GET', url, headers, None, self.proxies)
            # print(url)
            if res != None:
                print(res.status_code)
                print(res.headers)
                if len(res.text) < 200:
                    print(res.text)
                else:
                    print(len(res.text))
                    self.count += 1
                print(self.count)
                # return res.text
            else:
                print('res=None')

            return res
        except Exception as e:
            print("get_data error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
            return None


    def get_feed(self, note_id):
        try:
            url=f'https://edith.xiaohongshu.com/api/sns/v1/note/imagefeed?note_id={note_id}&page=1&has_ads_tag=false&num=5&fetch_mode=1&source=explore&source_scene=&ads_track_id=&ads_track_url=&from_rec_local=false&extra_params='
            return self.get_data(url)
        except Exception as e:
            print("get_feed error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数

    def get_user_info(self,user_id):
        try:
            url = f'https://edith.xiaohongshu.com/api/sns/v3/user/info?user_id={user_id}&profile_page_head_exp=1'
            #print(url)
            return self.get_data(url)

        except Exception as e:
            print("get_user_info error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_comment(self,note_id, start_id,sort_strategy):
        try:
            url=f'https://edith.xiaohongshu.com/api/sns/v5/note/comment/list?note_id={note_id}&start={start_id}&num=15&show_priority_sub_comments=0&source=&top_comment_id=&top_comment_id_v2=&exclude_comment_ids=&force_master=false&page_context=&preload_scene=note_detail_r10&sort_strategy={sort_strategy}&video_feed_type='
            return self.get_data(url)
        except Exception as e:
            print("get_comment error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_sub_comment(self, note_id,comment_id,cursor,index):
        try:
            start=''
            if cursor!='':
                start = {"cursor": cursor, "index": index}
                start=json.dumps(start,ensure_ascii=False,separators=(',',':'))
                start=urllib.parse.quote(start)
            url=f'https://edith.xiaohongshu.com/api/sns/v3/note/comment/sub_comments?note_id={note_id}&comment_id={comment_id}&start={start}&num=5&source=&filter_sub_comment_id=&top_comment_id=&top_comment_id_v2=&page_context=&scene='
            return self.get_data(url)
        except Exception as e:
            print("get_feed error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数

    def get_search(self, keyword):
        try:
            keyword = urllib.parse.quote(keyword)
            url = f'https://so.xiaohongshu.com/api/sns/v10/search/notes?keyword={keyword}&filters=%5B%7B%22tags%22%3A%5B%22general%22%5D%2C%22type%22%3A%22sort_type%22%7D%2C%7B%22tags%22%3A%5B%22%E4%B8%8D%E9%99%90%22%5D%2C%22type%22%3A%22filter_note_type%22%7D%2C%7B%22tags%22%3A%5B%22%E4%B8%8D%E9%99%90%22%5D%2C%22type%22%3A%22filter_note_time%22%7D%2C%7B%22tags%22%3A%5B%22%E4%B8%8D%E9%99%90%22%5D%2C%22type%22%3A%22filter_note_range%22%7D%2C%7B%22tags%22%3A%5B%22%E7%BB%BC%E5%90%88%22%5D%2C%22type%22%3A%22filter_hot%22%7D%5D&sort=&page=1&page_size=20&source=explore_feed&search_id=2fczxiigx2u69hesnb37k%231&session_id=2fczxgoxzms526trydon4&api_extra=&page_pos=0&pin_note_id=&allow_rewrite=1&geo=&loaded_ad=%7B%22ads_id_list%22%3A%5B%5D%7D&query_extra_info=&rec_extra_params=&preview_ad=&scene=&is_optimize=0&location_permission=0&is_out_of_china=0&device_level=1&refresh_type=1&unread_begin_note_id=6661280d000000000d00c76a&unread_end_note_id=682c2f24000000000f032fee&unread_note_count=22&in_map_card_exp=0&search_tab=&request_trigger_from=pull_refresh&note_ids=&exp_infos=%7B%22andr_dqa_stable_entrance_switch%22%3A2%2C%22andr_search_api_preload_enable%22%3A0%2C%22andr_search_api_preload_video_enable%22%3A0%2C%22Andr_note_pre_load_enable%22%3A1%7D&ext_params=%7B%22is_first_frame%22%3Afalse%2C%22is_cut%22%3A0%7D&feed_oaid=noNeedOnCreate'
            return self.get_data(url)
        except Exception as e:
            print("get_search error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数

    def get_profile_data(self):
        try:
            self.k = '90d9f7aaa230a2ab2073557b1a771611855b218b8a852cd64d909daa3bfd9e6e'
            #self.k=self.g
            d = r"{'x0':'com.xingin.xhs','x1':'8.95.0','x10':'Vivo/PFGM007995/OP5232:11/RP1A.200720.011/1639661829784:user/release-keys','x100':'1','x102':'1','x103':'Qualcomm RIL 1.0','x104':'','x105':'ringtone_001.ogg','x11':'ubuntu-8-211','x110':'a5044d16-5582-3abe-ad6f-e39c607c7f65','x112':['114.114.114.114','119.29.29.19'],'x113':false,'x114':30.000001907348633,'x115':'2.9.27','x12':'RP1A.200720.011','x120':'0','x122':'1','x123':'Dalvik/2.1.0 (Linux; U; Android 11; PFGM007995 Build/RP1A.200720.011)','x125':2836229131,'x126':['/apex/com.android.art/javalib/bouncycastle.jar','/apex/com.android.art/javalib/core-icu4j.jar','/apex/com.android.art/javalib/core-libart.jar','/apex/com.android.art/javalib/core-oj.jar','/apex/com.android.art/javalib/okhttp.jar','/apex/com.android.conscrypt/javalib/conscrypt.jar','/apex/com.android.media/javalib/updatable-media.jar','/apex/com.android.mediaprovider/javalib/framework-mediaprovider.jar','/apex/com.android.os.statsd/javalib/framework-statsd.jar','/apex/com.android.permission/javalib/framework-permission.jar','/apex/com.android.sdkext/javalib/framework-sdkextensions.jar','/apex/com.android.tethering/javalib/framework-tethering.jar','/apex/com.android.wifi/javalib/framework-wifi.jar','/data/app/~~_0v6Ojb1A-E6RQ2Yoae1MQ==/com.xingin.xhs-URd-67UpBG57nIY_P-CcwA==/base.apk','/data/app/~~_0v6Ojb1A-E6RQ2Yoae1MQ==/com.xingin.xhs-URd-67UpBG57nIY_P-CcwA==/base.apk!classes10.dex','/data/app/~~_0v6Ojb1A-E6RQ2Yoae1MQ==/com.xingin.xhs-URd-67UpBG57nIY_P-CcwA==/base.apk!classes11.dex','/data/app/~~_0v6Ojb1A-E6RQ2Yoae1MQ==/com.xingin.xhs-URd-67UpBG57nIY_P-CcwA==/base.apk!classes12.dex','/data/app/~~_0v6Ojb1A-E6RQ2Yoae1MQ==/com.xingin.xhs-URd-67UpBG57nIY_P-CcwA==/base.apk!classes13.dex','/data/app/~~_0v6Ojb1A-E6RQ2Yoae1MQ==/com.xingin.xhs-URd-67UpBG57nIY_P-CcwA==/base.apk!classes14.dex','/data/app/~~_0v6Ojb1A-E6RQ2Yoae1MQ==/com.xingin.xhs-URd-67UpBG57nIY_P-CcwA==/base.apk!classes15.dex','/data/app/~~_0v6Ojb1A-E6RQ2Yoae1MQ==/com.xingin.xhs-URd-67UpBG57nIY_P-CcwA==/base.apk!classes16.dex','/data/app/~~_0v6Ojb1A-E6RQ2Yoae1MQ==/com.xingin.xhs-URd-67UpBG57nIY_P-CcwA==/base.apk!classes17.dex','/data/app/~~_0v6Ojb1A-E6RQ2Yoae1MQ==/com.xingin.xhs-URd-67UpBG57nIY_P-CcwA==/base.apk!classes18.dex','/data/app/~~_0v6Ojb1A-E6RQ2Yoae1MQ==/com.xingin.xhs-URd-67UpBG57nIY_P-CcwA==/base.apk!classes2.dex','/data/app/~~_0v6Ojb1A-E6RQ2Yoae1MQ==/com.xingin.xhs-URd-67UpBG57nIY_P-CcwA==/base.apk!classes3.dex','/data/app/~~_0v6Ojb1A-E6RQ2Yoae1MQ==/com.xingin.xhs-URd-67UpBG57nIY_P-CcwA==/base.apk!classes4.dex','/data/app/~~_0v6Ojb1A-E6RQ2Yoae1MQ==/com.xingin.xhs-URd-67UpBG57nIY_P-CcwA==/base.apk!classes5.dex','/data/app/~~_0v6Ojb1A-E6RQ2Yoae1MQ==/com.xingin.xhs-URd-67UpBG57nIY_P-CcwA==/base.apk!classes6.dex','/data/app/~~_0v6Ojb1A-E6RQ2Yoae1MQ==/com.xingin.xhs-URd-67UpBG57nIY_P-CcwA==/base.apk!classes7.dex','/data/app/~~_0v6Ojb1A-E6RQ2Yoae1MQ==/com.xingin.xhs-URd-67UpBG57nIY_P-CcwA==/base.apk!classes8.dex','/data/app/~~_0v6Ojb1A-E6RQ2Yoae1MQ==/com.xingin.xhs-URd-67UpBG57nIY_P-CcwA==/base.apk!classes9.dex','/data/plugin/class_dex.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@1256142184.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@127947434.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@1647133403.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@1748389093.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@1753500088.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@1899646524.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@1930377536.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@1939028348.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@1964788868.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@2052083051.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@2089957579.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@2136230616.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@2166901936.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@2321758336.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@2484227832.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@251607629.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@2812754703.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@2926005538.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@2936616954.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@3000646472.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@311441835.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@3647557784.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@3671478068.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@4112529001.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@4113781165.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@4137961540.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@459487562.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@584143060.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@649935295.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@705974118.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@730023879.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@843991167.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@851392168.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@884816129.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@943929604.jar','/data/user/0/com.xingin.xhs/Anonymous-DexFile@976108744.jar','/data/user/0/com.xingin.xhs/app_cache/c4d121c215evx1s51d.dex','/system/framework/ext.jar','/system/framework/framework-atb-backward-compatibility.jar','/system/framework/framework.jar','/system/framework/framework.jar!classes2.dex','/system/framework/framework.jar!classes3.dex','/system/framework/framework.jar!classes4.dex','/system/framework/ims-common.jar','/system/framework/telephony-common.jar','/system/framework/voip-common.jar','Anonymous-DexFile@1085162449','Anonymous-DexFile@1544573424','Anonymous-DexFile@243792957','Anonymous-DexFile@2514938905','Anonymous-DexFile@3059896226','Anonymous-DexFile@3803272513','Anonymous-DexFile@4055121563','Anonymous-DexFile@676155116','Anonymous-DexFile@888357276'],'x127':'.','x128':'config: mcc302-mnc37-zh-rCN-ldltr-sw360dp-w360dp-h616dp-normal-long-notround-nowidecg-lowdr-port-notnight-xhdpi-finger-keysexposed-qwerty-navexposed-dpad-1280x720-v30\nabi: arm64-v8a,armeabi-v7a,armeabi\n','x129':'Cannot bind netlink socket: Permission denied\n','x13':'release-keys','x131':'0','x135':{'1':'D0A6434F1A804AA847205FCC7577C4CB','7':'1CB30AAA8213C8A4F92B6C3A1BB52B85'},'x136':'1','x137':'DF320AABAA7BFD6811AAB024D9011273','x138':'8A655065357991E930FE20164D2EF44F','x14':'user','x143':'39253A7FEAD4B9686D2BC97A74A9A02E','x144':['Vivo/PFGM007995/OP5232:11/RP1A.200720.011/1639661829784:user/release-keys','Vivo/PFGM007995/OP5232:11/RP1A.200720.011/1639661829784:user/release-keys','Vivo/PFGM007995/OP5232:11/RP1A.200720.011/1639661829784:user/release-keys','Vivo/PFGM007995/OP5232:11/RP1A.200720.011/1639661829784:user/release-keys','Vivo/PFGM007995/OP5232:11/RP1A.200720.011/1639661829784:user/release-keys','Vivo/PFGM007995/OP5232:11/RP1A.200720.011/1639661829784:user/release-keys'],'x145':{'com.xingin.xhs':''},'x146':'7ce17d30798b54d760c6b4170d34754036160c59473593d57796e7ff','x15':'1639661829784','x16':'11','x165':{'1':'1756270339830000000-32769-64560-d3609fe804970d6b-61267','10':'1756270359140000000-1244804-5-0000000000000000-16914836','11':'1756270358530000000-1247839-5-0000000000000000-16914836','12':'1751267947000000000-49-64768-0000000000000000-1702057286','2':'1756270354290000000-1246493-98-0000000000000000-16914836','4':'1751268446280000000-32998-64560-d3609fe804970d6b-61267','7':'1756042074140000000-3348-23-0000000000000000-16914836','8':'1756042074130000000-3302-23-0000000000000000-16914836','9':'1756042074130000000-3256-23-0000000000000000-16914836'},'x169':'adcfbe21-00ee-3fe8-6ff2-ae3a034c480b','x17':30,'x170':'id_provider','x171':'563b5c4b52a6058b','x173':'ca68ef5af6b475ca','x174':'7fde4de9-f5cb-4c6d-6568-c0bc09acc085','x175':'56f56364ca730068','x18':'2021-12-05','x185':'IiGgSsKkCVvEePcp','x186':1760162670540,'x187':1760162670541,'x189':'1751268446280000000-32998-64560-d3609fe804970d6b-61267','x19':'Vivo6833','x193':{'1':''},'x194':'1','x198':{'com.xingin.xhs.index.v2.IndexActivityV2':['com.junge.algorithmAidePro']},'x199':'[]','x2':8950809,'x20':'Vivo','x202':'1','x203':'1','x205':{'x3':'1725DF601186DB87D3C3A69F02AA2C1009D2A275'},'x206':0,'x207':0,'x208':{'c':0,'d':0,'f':0,'s':4098,'t':0,'tt':[]},'x209':'Vivo','x21':'arm64-v8a,armeabi-v7a,armeabi','x210':'PFGM007995_11_A.07','x213':'locked','x214':'green','x215':'enforcing','x22':'OP5233','x226':'Cannot bind netlink socket: Permission denied\n','x227':['CN=edith.xiaohongshu.com','unknown','CN=www.xiaohongshu.com'],'x228':[],'x23':'Vivo','x230':[{'a':true,'d':'a718a782d34bc767f4689c232d64d527998ea7fd','e':false,'k':2,'n':'Virtual','pi':0,'s':'0x301','v':true,'vi':0},{'a':true,'d':'e9ac6dde47cf0ffa91b87f7b85e6f8de0933fc98','e':false,'k':2,'n':'qwerty2','pi':1,'s':'0x80000301','v':false,'vi':1575},{'a':true,'d':'485d69228e24f5e46da1598745890b214130dbc4','e':false,'k':1,'n':'gpio-keys','pi':1,'s':'0x101','v':false,'vi':1},{'a':true,'d':'2e0551d7b9b5fe49a7dcb3d025002cc8d92e9075','e':false,'k':0,'n':'input_multi_touch_3','pi':0,'s':'0x80005002','v':false,'vi':0},{'a':true,'d':'3b20232acda0b33e05fed277292f77ff9affe1f5','e':false,'k':0,'n':'input_multi_touch_6','pi':0,'s':'0x80005002','v':false,'vi':0},{'a':true,'d':'1d6fa760b3a4c4f42fed0d3518ed1292c47173d3','e':false,'k':0,'n':'input_multi_touch_10','pi':0,'s':'0x80005002','v':false,'vi':0},{'a':true,'d':'9e9a482584ceef7e5a13118f3af8f7bcd2237557','e':false,'k':0,'n':'input_multi_touch_2','pi':0,'s':'0x80005002','v':false,'vi':0},{'a':true,'d':'f6445bd31bc8e9e557b6709e370364832b2832be','e':false,'k':0,'n':'input_multi_touch_5','pi':0,'s':'0x80005002','v':false,'vi':0},{'a':true,'d':'a074e32d1fda389e10b536e1146be67ad6bfeb8a','e':false,'k':0,'n':'input_multi_touch_1','pi':0,'s':'0x80005002','v':false,'vi':0},{'a':true,'d':'84ae4708bbd80e4049c062b3522ea3d20901823f','e':false,'k':0,'n':'input_multi_touch_4','pi':0,'s':'0x80005002','v':false,'vi':0},{'a':true,'d':'1f3f08341fc54544ad420f21236b353ebddc401f','e':false,'k':0,'n':'input_multi_touch_9','pi':0,'s':'0x80005002','v':false,'vi':0},{'a':true,'d':'05f794adfc8ca8b7a7b6455bb23ac4c03876d1e5','e':false,'k':0,'n':'input_multi_touch_8','pi':0,'s':'0x80005002','v':false,'vi':0},{'a':true,'d':'04c0f71d9920e1e448166e8a4feebf80d1849c2f','e':false,'k':1,'n':'qwerty2','pi':0,'s':'0x80000101','v':false,'vi':0},{'a':true,'d':'759132bdac51859ac7e636fa8e3a7ea4f98f6aea','e':false,'k':0,'n':'input_multi_touch_7','pi':0,'s':'0x80005002','v':false,'vi':0},{'a':true,'d':'3194700166968464c40eedb9b5e8efa7a7847453','e':false,'k':0,'n':'input_multi_touch_11','pi':0,'s':'0x80005002','v':false,'vi':0}],'x231':34391552876,'x232':34391552876,'x234':{'1':1760162670541,'2':1760162670541,'3':1760162670541},'x235':3607000,'x236':34391552876,'x237':34391552876,'x238':'ca','x239':true,'x24':'PFGM007995','x240':{'wlan0':[{'i':'175.15.132.3','m':'55:55:ac:33:71:02'}]},'x241':{'1':'6DABEAA0CEE20F6E613C4DE9F22A7EA3','10':'76F27AFFFAF3E05E6FB0207CB64EEE08','11':'F34F519F8FA033AA8BC6C2182F37FD9F','12':'05844158CDFDB5349E8CD43E4A6DD762','2':'00D7B5A2B3185D63D9E68584EA297174','3':'D789BC74267B5A6897D5B92A38F8DDA6','4':'BF1368AE045E7B45ACCE6B6CF8BEF5E8','5':'76E9D1E7258C9BE0B012F13E28A9C386','6':'C05A8C700B74D991AA03718B270371B1','7':'388AE3364C39629D7EE93DD171640FE2','8':'B9F626908EEA2AAF0ED66DB9B2C33C96','9':'F5C8B46BDB3547E22F6755EFC5974B72'},'x242':[],'x243':1756270358495,'x244':1,'x247':{'0':60.0,'1':71.42857142857143,'2':71.42857142857143,'3':53.333333333333336,'4':85.71428571428571,'5':71.42857142857143},'x248':'{\'BOARD\':\'Vivo6833\',\'CPU_ABI2\':\'\',\'HOST\':\'ubuntu-8-211\',\'IS_TREBLE_ENABLED\':true,\'SUPPORTED_64_BIT_ABIS\':[\'arm64-v8a\'],\'CPU_ABI\':\'arm64-v8a\',\'PERMISSIONS_REVIEW_REQUIRED\':true,\'IS_USERDEBUG\':false,\'DISPLAY\':\'PFGM007995_11_A.07\',\'SUPPORTED_ABIS\':[\'arm64-v8a\',\'armeabi-v7a\',\'armeabi\'],\'FINGERPRINT\':\'Vivo/PFGM007995/OP5232:11/RP1A.200720.011/1639661829784:user/release-keys\',\'PRODUCT\':\'PFGM007995\',\'ID\':\'RP1A.200720.011\',\'TYPE\':\'user\',\'SERIAL\':\'unknown\',\'Partition\':{\'PARTITION_NAME_SYSTEM\':\'system\'},\'IS_CONTAINER\':false,\'IS_ENG\':false,\'DEVICE\':\'OP5231\',\'TIME\':1639663128000,\'IS_USER\':true,\'MODEL\':\'PFGM007995\',\'MANUFACTURER\':\'Vivo\',\'USER\':\'root\',\'BRAND\':\'Vivo\',\'VERSION_CODES\':{\'LOLLIPOP_MR1\':22,\'CUPCAKE\':3,\'JELLY_BEAN_MR1\':17,\'JELLY_BEAN_MR2\':18,\'JELLY_BEAN\':16,\'L\':21,\'N_MR1\':25,\'M\':23,\'N\':24,\'BASE\':1,\'O\':26,\'P\':28,\'Q\':29,\'R\':30,\'HONEYCOMB_MR2\':13,\'HONEYCOMB_MR1\':12,\'FROYO\':8,\'ECLAIR_0_1\':6,\'KITKAT_WATCH\':20,\'CUR_DEVELOPMENT\':10000,\'DONUT\':4,\'GINGERBREAD_MR1\':10,\'BASE_1_1\':2,\'ICE_CREAM_SANDWICH_MR1\':15,\'LOLLIPOP\':21,\'ECLAIR_MR1\':7,\'ECLAIR\':5,\'KITKAT\':19,\'O_MR1\':28,\'HONEYCOMB\':11,\'ICE_CREAM_SANDWICH\':14,\'GINGERBREAD\':9},\'SUPPORTED_32_BIT_ABIS\':[\'armeabi-v7a\',\'armeabi\'],\'HARDWARE\':\'mt6833\',\'IS_DEBUGGABLE\':false,\'BOOTLOADER\':\'unknown\',\'VERSION\':{\'ALL_CODENAMES\':[\'REL\'],\'ACTIVE_CODENAMES\':[],\'MIN_SUPPORTED_TARGET_SDK_INT\':23,\'RESOURCES_SDK_INT\':30,\'SECURITY_PATCH\':\'2021-12-05\',\'BASE_OS\':\'\',\'RELEASE\':\'11\',\'CODENAME\':\'REL\',\'RELEASE_OR_CODENAME\':\'11\',\'SDK_INT\':30,\'PREVIEW_SDK_FINGERPRINT\':\'REL\',\'FIRST_SDK_INT\':28,\'PREVIEW_SDK_INT\':0,\'SDK\':\'30\',\'INCREMENTAL\':\'1639661829784\'},\'RADIO\':\'PAN_GEN_PACK-1.303751.1.304885.8\',\'TAG\':\'Build\',\'UNKNOWN\':\'unknown\',\'IS_EMULATOR\':false,\'TAGS\':\'release-keys\'}','x249':'com.xingin.xhs','x25':'PFGM007995','x251':'','x256':'Linux localhost 5.4.191 #1 SMP PREEMPT Tue Mar 11 09:24:16 UTC 2025 aarch64\n','x258':1,'x259':1,'x26':'aarch64','x260':1756270372825,'x261':1,'x262':['a.a.a.a.a.e','to9.f','s69.a','if6.f','androidx.lifecycle.ProcessLifecycleOwner$3','fn.a$c','xj5.n','h39.a','ex1.d','ch8.p','com.xingin.xhs.hybird.HybridModuleApplication$k','com.xingin.component.ComponentLifecycleCallback','com.xingin.xhs.thread_monitor_lib.app.AppFrontBackHelper$1','a45.w0','com.xingin.robust.PatchRuntime$actLst$1','cn.jiguang.analytics.page.ActivityLifecycle','com.xingin.advert.download.libary.DownloadManager$a','vm8.f','sj1.q$a','io.sentry.core.a','xl1.c$a','ov4.l','pp3.a','pba.c','g76.a','bt9.a','ru.a','androidx.lifecycle.LifecycleDispatcher$DispatcherActivityCallback','k49.w','ll.c','ou6.b$a','wk.a$c','cn.jiguang.analytics.page.JOperateActivityLifecycle','com.getui.gtc.base.GtcProvider$1','wba.a','com.xingin.growth.GrowthDpSessionImpl$b','x39.t','t49.a','com.xingin.tiny.internal.r','g89.c','com.xingin.utils.XYUtilsCenter$a','wi2.f$a','b49.d','b22.d','zma.l','com.xingin.capa.withmatrix.feature.popguide.CapaNoteGuideManger$i','q39.a$a','fp9.d$c','com.tencent.msdk.dns.c.c.b$a','ria.f','com.xingin.xhs.floatactionbtn.floatingview.FloatActionButtonManager$activityLifecycleCallbacks$2$1','q49.c'],'x263':0,'x264':0,'x265':'53:26','x266':1751268490480,'x267':0,'x268':0,'x269':1751267092000,'x27':'5.4.191','x272':0,'x273':'0','x274':{'c':[{'k':'MIICizCCAjKgAwIBAgIJAKIFntEOQ1tXMAoGCCqGSM49BAMCMIGYMQswCQYDVQQGEwJVUzETMBEGA1UECAwKQ2FsaWZvcm5pYTEWMBQGA1UEBwwNTW91bnRhaW4gVmlldzEVMBMGA1UECgwMR29vZ2xlLCBJbmMuMRAwDgYDVQQLDAdBbmRyb2lkMTMwMQYDVQQDDCpBbmRyb2lkIEtleXN0b3JlIFNvZnR3YXJlIEF0dGVzdGF0aW9uIFJvb3QwHhcNMTYwMTExMDA0MzUwWhcNMzYwMTA2MDA0MzUwWjCBmDELMAkGA1UEBhMCVVMxEzARBgNVBAgMCkNhbGlmb3JuaWExFjAUBgNVBAcMDU1vdW50YWluIFZpZXcxFTATBgNVBAoMDEdvb2dsZSwgSW5jLjEQMA4GA1UECwwHQW5kcm9pZDEzMDEGA1UEAwwqQW5kcm9pZCBLZXlzdG9yZSBTb2Z0d2FyZSBBdHRlc3RhdGlvbiBSb290MFkwEwYHKoZIzj0CAQYIKoZIzj0DAQcDQgAE7l1ex+HA220Dpn7mthvsTWpdamguD/9/SQ59dx9EIm29sa/6FsvHrcV30lacqrewLVQBXT5DKyqO107sSHVBpKNjMGEwHQYDVR0OBBYEFMit6XdMRcOjzw0WEOR5QzohWjDPMB8GA1UdIwQYMBaAFMit6XdMRcOjzw0WEOR5QzohWjDPMA8GA1UdEwEB/wQFMAMBAf8wDgYDVR0PAQH/BAQDAgKEMAoGCCqGSM49BAMCA0cAMEQCIDUho++LNEYenNVg8x1YiSBq3KNlQfYNns6KGYxmSGB7AiBNC/NR2TB8fVvaNTQdqEcbY6WFZTytTySn502vQX3xvw==','n':'11674912229752527703','r':'','s':4,'t':-2},{'k':'MIICeDCCAh6gAwIBAgICEAEwCgYIKoZIzj0EAwIwgZgxCzAJBgNVBAYTAlVTMRMwEQYDVQQIDApDYWxpZm9ybmlhMRYwFAYDVQQHDA1Nb3VudGFpbiBWaWV3MRUwEwYDVQQKDAxHb29nbGUsIEluYy4xEDAOBgNVBAsMB0FuZHJvaWQxMzAxBgNVBAMMKkFuZHJvaWQgS2V5c3RvcmUgU29mdHdhcmUgQXR0ZXN0YXRpb24gUm9vdDAeFw0xNjAxMTEwMDQ2MDlaFw0yNjAxMDgwMDQ2MDlaMIGIMQswCQYDVQQGEwJVUzETMBEGA1UECAwKQ2FsaWZvcm5pYTEVMBMGA1UECgwMR29vZ2xlLCBJbmMuMRAwDgYDVQQLDAdBbmRyb2lkMTswOQYDVQQDDDJBbmRyb2lkIEtleXN0b3JlIFNvZnR3YXJlIEF0dGVzdGF0aW9uIEludGVybWVkaWF0ZTBZMBMGByqGSM49AgEGCCqGSM49AwEHA0IABOueefhCY1msyyqRTImGzHCtkGaTgqlzJhP+rMv4ISdMIXSXSir+pblNf2bU4GUQZjW8U7ego6ZxWD7bPhGuEBSjZjBkMB0GA1UdDgQWBBQ//KzWGrE6noEguNUlHMVlux6RqTAfBgNVHSMEGDAWgBTIrel3TEXDo88NFhDkeUM6IVowzzASBgNVHRMBAf8ECDAGAQH/AgEAMA4GA1UdDwEB/wQEAwIChDAKBggqhkjOPQQDAgNIADBFAiBLipt77oK8wDOHri/AiZi03cONqycqRZ9pDMfDktQPjgIhAO7aAV229DLp1IQ7YkyUBO86fMy9Xvsiu+f+uXc/WT/7','n':'4097','r':'','s':4,'t':-2},{'c':'Wed Aug 28 12:52:44 GMT+08:00 2025','k':'MIIC+jCCAqGgAwIBAgIBATAKBggqhkjOPQQDAjCBiDELMAkGA1UEBhMCVVMxEzARBgNVBAgMCkNhbGlmb3JuaWExFTATBgNVBAoMDEdvb2dsZSwgSW5jLjEQMA4GA1UECwwHQW5kcm9pZDE7MDkGA1UEAwwyQW5kcm9pZCBLZXlzdG9yZSBTb2Z0d2FyZSBBdHRlc3RhdGlvbiBJbnRlcm1lZGlhdGUwIBcNNzAwMTAxMDAwMDAwWhgPMjEwNjAyMDcwNjI4MTVaMB8xHTAbBgNVBAMMFEFuZHJvaWQgS2V5c3RvcmUgS2V5MFkwEwYHKoZIzj0CAQYIKoZIzj0DAQcDQgAER/bE+5bnMFPNQQX82yHOMUpPczgeQP+p8sDI87HsC84Cfg1wTGzVEqUdjcmSRDeiWGYraSBWtmTV3Ef9UL7xjqOCAWAwggFcMAsGA1UdDwQEAwIHgDCCASoGCisGAQQB1nkCAREEggEaMIIBFgIBBAoBAAIBKQoBAAQiV2VkIEF1ZyAyNyAxMjo1Mjo0NCBHTVQrMDg6MDAgMjAyNQQAMIHfoQUxAwIBAqIDAgEDowQCAgEApQUxAwIBBKoDAgEBv4N3AgUAv4U9CAIGAZjp3wVgv4U+AwIBAL+FQEwwSgQgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAABAQAKAQIEIAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAv4VBBQIDAa2wv4VCBQIDAxV+v4VFQgRAMD4xGDAWBA5jb20ueGluZ2luLnhocwIEAIiUGTEiBCDzdfD2r3yUw2SzXNb2pm1krvrmbjL5NbSHc8D6rQTBITAAMB8GA1UdIwQYMBaAFD/8rNYasTqegSC41SUcxWW7HpGpMAoGCCqGSM49BAMCA0cAMEQCIEq5lRw/vXACMk5yqmp7yIgY46qnzr9qaZYeniI4tHRfAiATT1P8tMgIpa53ennr9AHT/RiOmOwQ+E8dSippU9CqPA==','l':0,'n':'1','r':'','s':4,'t':0}],'f':1,'g':'Wed Aug 11 14:4:44 GMT+08:00 2025','k':'0000000000000000000000000000000000000000000000000000000000000000','l':0,'s':2,'t':0,'v':0,'z':1},'x276':'5:memory:/\n4:cpuset:/top-app\n3:cpuacct:/uid_11139/pid_25474\n2:cpu:/\n1:blkio:/\n0::/','x277':0.0,'x278':'0xd0b','x279':'0x48','x28':'#1 SMP PREEMPT Tue Mar 11 09:24:16 UTC 2025','x280':'0x00000000481fd010','x281':'0x0000000000000000','x282':{'x1':1756270358555,'x3':1756270364415,'x4':1756270370304},'x283':9,'x284':23,'x287':[],'x288':[],'x289':1756270372860,'x29':'PAN_GEN_PACK-1.303751.1.304885.8','x290':1,'x291':0,'x293':2226914,'x294':'','x295':'','x296':'','x3':1754537900133,'x30':'720,1280,320','x31':102,'x32':1,'x33':2,'x34':100,'x35':82,'x36':2,'x37':0,'x38':0,'x39':'mtp','x4':1754537900133,'x40':5,'x41':'Bell Mobility','x42':'30264','x43':'wifi','x44':1756270372825,'x45':12041,'x46':'1485286a2056b20f','x47':'a5044d16-5582-3abe-ad6f-e39c607c7f65','x48':'/data/user/0/com.xingin.xhs','x49':'/data/app/~~_0v6Ojb1A-E6RQ2Yoae1MQ==/com.xingin.xhs-URd-67UpBG57nIY_P-CcwA==/base.apk','x5':'Guanfang','x50':1,'x51':'com.iflytek.inputmethod.miui/.FlyIME','x52':'com.android.inputmethod.latin/.LatinIME:com.iflytek.inputmethod.miui/.FlyIME','x53':1,'x54':0,'x55':0,'x58':[{'n':'lsm6ds3c Accelerometer','t':1,'v':'STMicro','ve':140549},{'n':'lsm6ds3c Gyroscope','t':4,'v':'STMicro','ve':140549},{'n':'ak0991x Magnetometer','t':2,'v':'akm','ve':146953},{'n':'Orientation','t':3,'v':'qualcomm','ve':1},{'n':'ambient temperature','t':13,'v':'qualcomm','ve':1},{'n':'stk_stk3x3x Proximity Sensor','t':8,'v':'sensortek','ve':319},{'n':'tcs3707 Ambient Light Sensor','t':5,'v':'ams AG','ve':256},{'n':'Rotation Vector','t':11,'v':'qualcomm','ve':1},{'n':'gravity','t':9,'v':'qualcomm','ve':1},{'n':'pedometer','t':19,'v':'qualcomm','ve':1},{'n':'pedometer','t':18,'v':'qualcomm','ve':1},{'n':'ak0991x Magnetometer (uncalibrated)','t':14,'v':'akm','ve':146953},{'n':'lsm6ds3c Gyroscope (uncalibrated)','t':16,'v':'STMicro','ve':140549},{'n':'heart rate','t':21,'v':'qualcomm','ve':1},{'n':'pressure','t':6,'v':'qualcomm','ve':1},{'n':'relative humidity','t':12,'v':'qualcomm','ve':1},{'n':'significant motion','t':17,'v':'qualcomm','ve':1},{'n':'tilt detector','t':22,'v':'qualcomm','ve':1},{'n':'wake gesture','t':23,'v':'qualcomm','ve':1},{'n':'pickup gesture','t':25,'v':'qualcomm','ve':1},{'n':'stationary detect','t':29,'v':'qualcomm','ve':1},{'n':'motion detect','t':30,'v':'qualcomm','ve':1},{'n':'Game Rotation Vector Sensor','t':15,'v':'AOSP','ve':3},{'n':'GeoMag Rotation Vector Sensor','t':20,'v':'AOSP','ve':3},{'n':'Linear Acceleration Sensor','t':10,'v':'AOSP','ve':3}],'x59':0,'x6':1756042070998,'x60':'866792030599075','x61':'866792030599075','x65':0,'x66':'mtp','x67':'32c72322a11f2f1dee6abc07e04002f9724954cbeb9edb7de3380f2e60442545','x7':'mt6833','x70':817,'x71':1756270358555,'x72':1754537925749,'x73':1756270358555,'x76':8,'x77':'mt6833','x78':11139,'x79':25474,'x8':1639663128000,'x80':416,'x81':3132092416,'x82':1229795328,'x86':'5B8F7A90B577810CF15BED058A7E675EF839C5E7','x87':1760162670541,'x89':'172.16.113.166','x9':'PFGM007995_11_A.07','x90':3,'x92':34,'x93':3,'x97':'{\'d1\':\'59|62|63|126\',\'d10\':\'\',\'d11\':\'7|8|9\',\'d12\':\'\',\'d13\':\'\',\'d4\':\'\',\'d6\':\'\',\'d9\':\'\',\'s1\':\'1|-|1|1|0|0|0\',\'s10\':\'0|*|0|*|*\',\'s11\':\'*|-|0\',\'s2\':\'1|*|0\',\'s3\':\'*|0|0|1|0|0|0\',\'s4\':\'*|*|*|*\',\'s5\':\'0|*|*|*|0|0|0|0|0|*|0|0\',\'s6\':\'*|1|0|*|0|0|0|0|0|*|0|0\',\'s7\':\'0|0|0|0\',\'s8\':\'0|1|0|0|0|0|0\',\'s9\':\'*|1|0|1\'}','x98':'24','x99':'2819608715'}"
            d = d.replace('a5044d16-5582-3abe-ad6f-e39c607c7f65', self.deviceId)
            d = d.replace('PFGM007995', self.brand)
            d = cryptdata.crypt(d)
            data = r'{"a":"ECFAAF01","c":24,"d":"hfmCOhlKvAHRGHwHDDXIgPLyGcgNYTsQUe5bH7qh8v4JNVZ4isUwc0xE6ql_1HCocPnAuTdLmk3e4bLhyWybrwxqwQbtNOHsuBv7fkabar3QrfvUItx8qKxnb5dZpZW7U5PDSJbiAIwj7oFyQVlZ2ISs02W4JqtrO5rguvOVjoqopYVonNWbHY9sHYkg2kMK_u3s-3UDKV0-n5cU6qB06KtJtK0OEd6gAsuLYvbgvN3k_KpPEbYiU2J2HBXqQBq4DqNsg43Xu2fmqqrb_TCJCe82XXsMPGrqC5E991GTSa5p6FpJf6lAjnHpZI9onhdG6eRdcdWoZd6vgTE0ZnLyftKhHr6bjgNUh7bKiH4Z9M7FEZVw6UHuwCvWMdnA87J6_wMdJyjn1MSaanEqhF8uh3W6iIx7I3wweGjhNvYfIw-KBtYbhK0A3N-CXC33iSO4ijVNXX9XKJqea0NOmKYV-gyWZPWD1_0BPseyxMDpWak1YJIG722aaWgPEdCBNKlv00cri5NuqjtDdc15AHKtWSC75sUmCcG0nViJRk1QSCSHgGCDVP6yLW8kxItN_d_CAtbLwCsioKD2jA7jx4vNBBEOqToyfRhMoDhVbOsufKkytAfwiTDbHIK4s6gcOa9wiRqwo4E9hbXzDSCyXxrZisV5mO_3iniKaluD5blSfb5kJcd9GmKWCQQK2IeG7vuXujsZzkwIVrcV9zHIk5Pr4F05Wh5uKBYvVdJLTYD_ZnqLtU3ZcawYDU5tThDDavenOjs9INX1Dw2-t9akz7wjpgwTEySY6FE0lTj8DIiFuTJiZS7PDkQGfoskYODV7eTCpArBVIJZBt4FHkb-drEmzNM45h65hDGjYFBjFzt0JQQc6JZo0X-GPhBtgmK0EGFOZ2r9e99RXMB9kkQ-ivqudU4eZ3KXgyfq8-yOJi-bIv-YXnpJvnfq3uhtfiO9-PHbZY9h230TR30Vti6eMKnw3-FAVRgSpKniZ9sM09vI7_Do-dd535vawbDCWfp76oKjr4cTnAp5lb_86cy1gwGBlqTMBjiRiQOq7zE8aZQA7g5xxHBOkM4HyqSFTU4aMlN2BYolMwkrCz1s8EnKpI08emLOgo_0VaLrV_FKRFN-Q-IDsgkxddbM9qEg6mveJSaxPLTJHORme1WBXxVLHRIu3TlP3ak3MTxc1d61vy-xZfRKSyHt23Hu_KmORLtZOVN2qW6AzwSwqxO33Is-iJMgF_BvpTMOt-G06F3xlSvWE0zoOzRlJ_n9rHN-F8f79YdwUGUbgwgCOhurj8uxzZpxqtodKUSVEEuM-5Midy8dc4ahfd7WVleWVg13qJyOUvbS6Y33fNv1Uub85XIEj81FhMULOLkvoXEwsTdX6CkonBhYkFymWEs9qQNY0wKagRVPYhKntla9T6UWWJSQcZUrvqtvcZzAxCmOE4_XLS_UX4VuebOlJYPJG3c95bGjxYwd-vhh0V9NPvEb9xPRATWVuHmKL_7uI_eLFp2s19D1ZcvGn1WksIRjuORnh6Hp8NMo-cYgjOAZEThCIzlvR_gAOkiHTf7fza0lIFkLy20dEis4GE4DsTwyzLutubiARXhUa_jfvZ4Tbr5L978cCX4bW7eSP2JOKDLWYBerPs65XOXiNn9_2Ic6D_j22uW0e-1JZa_GEGnw3gPrHPxwzq6PBhgGPOR9ZCaPdeFHPC4GUvK1aNmZy-qKgHzcUA73K8j76gHGzX-WL-QiHbzfPVL9FXRmyzRfF7cgvOL8Dv9SBwIC8g6o2tb2llaiYSpQWF8T5RaGlLP-qEG2thSYIByT-DW9KDCsA427MUmS5rmM3Pxd51EJyUZgEmv20Sh3OJX1jppg-Y0oIX5IGe5lUMXMXXe-5M_yoXQXg_6Cgw80s6NxOEt7QJx5T9AaaJ0kSVgZbHWCrFZi5_SJnqZS3VCCbhv5ttcEk2LskFgaIzfmbzRPZcUfCYiVjbcZiDkt4xD3T6W2RHjgSW7aA_5n0rDw4o8P35D6nPUJMGq5wY9NfHLVwlaPA1ov7OOZtfxvLqAc1H1JvvYn1-HRgz4brTia9VqZVWCCgb7kPJNmHsMHoLbYKX42iKgybM67VU5CHZfDMN8LHJ4kN60Bbja7gykKDZg9gXgWQMcFVoA8CCHpFMgEzyDjSoBTVNZ8RrLxhTDzhF7ggyDvx3GRY0hi3j-m4R7fX24remm2k__T9HDINq5h8opQ5at-MPbha5UGlpTJG4HvWayGOsG-aBLoqdKdH8H7YjcP28Y8i4PZ6y9ZhlmftaA95Z7xIe-pPbUycxa5i5HT5QzldBh2xBMPxYDmiGg5H2qhpWpVXMFqsRCfo3cU08d8gsaR08iFV_a3pGbuztEdL0F4c4IHD5XLxtxXebpHuH6fK3gcPeKgRww9KO-Wz-ifNtfBoYpY-KKBX8bIZBjXcWizoUpY7t6-SfDCTydlCxg1JMtYoT1w-XQv89KorF_fMNBperBmoGO5f2hjaod4qbMWaHqXnpyLwv3Wfd9TmYuvj2PPlD5spyCTpogh64dHnwB-Gwj9Ub9QRK9TLrR70ZkSo0O_37ma5X6CpNuTR6U7KvfIiXNEdCYptO3wrKVXEGiOBnTyaPqJwx70JHq7RJQBnES4KwoYGxB0WsOvOz418pF3-QrDJkPT7v1BoxdQeR9pFrDco7sv7TmZ6dxQ_Kmkw2-lB2hj_4sLFnII5sNcvloL9lDtgOTrm2TISjGifTbJ7Ca_bkMmYbbgkJgF4-KXOewZUNwRNiqz_BsJB7UcSeldp8BCyjgCVtw-TdnrfipGlwxluy6GxPwu8O3KjVvD5iiCwmn8TmNqY0P33mBAFS-laTNV4ncKozD4ORx1d5J6IA6QEQOXl3Npdw5onVm5I_QsetorROErJ66fkLhn4UAE3IUz-DffYKzW59qeOI2x-esU7VcuvEV1BZPHJC5ESGkvZGQV5Ay_r85VMs0i80nHWT7jVP9ATbEAnunvoLWYT6B9wFjB_ZSetV9m9MOLL-2__HGEGXXuS-q8kOpRDR2U-LTDek6kGJ7ruusOI_MWXT0ja8Lu7vuq3TQacVEubnKXnTPe-LfBeuUloT8CfycW73eQyERsgEcbzrUseXsxREa0ju3Mp2WWfDlw642M2Ko2X9J_T3owqQ1OwmJsH8lTFrj2IecYtZFpPqiEQ4ajwMjktlzbdemZSGkyun-7yhCB_EhwQ01476OVcd52H8NSjwrNn_iprhJdu4KzA1N77v_d-KoeL1SYnVJOsGsqb9R3mbpptBd8L8mnUfpF8DKOspJe-LETX6GPbVd6qVdd8be8qEz0EHGDnPA2kzPgFZ4j1xO4237sK8ocI375qfPZ_w68bk34D25OOsJBkDLeA5n4upaurv4UDN-TAL1YuClEH8w1z-0f5WQkRaooxjGdC8x0OLYoKX5-E7TSzJec40Mtg4Mc16ZIU1vTFFZD-IkmmGA5L_v2fBnbxxutlbTLPybT1vh3_nEpaeGJR-ksp5ryWF5gGOrEQG2jQjAZ7lRpxCk7h69uyvWbsq5YE_6akA1ezobbeRl_O4Hxx5LuYlw3EW0DX734SCsSFLhhM0ZB4GdTilwAn5OqR9oio8gyhmfXkYV2MS2ux26aKf405gO4jXh7IqYY_daPCnDyH26JRk_nHkgRWwng1U_2cHbStfqZi9fDAgQF-rABpGRTr41LBo81nN_JaUEeOXxNYVgLGDouOfFzIOKV55YO1Os2UTMHnDOwncpn1TP68BXpdAOgoKrYOwM1PCk9rFwij25zgH3DeehwdBPHJn_LMHDlzg4vU0QzfPW7yn8EY5w7_B28W9YchvW06RaIAF4au1qEMXcaqEaJQA4fqaQHep3kidowUZvvAuKaWGY3e9qYsDqW8-CME6Zo1WNO24FyGigPs6eVJ6xb0wQwbNHxW2-V2nwa63omnRMaLDrD29XGz337SuVDjLAHKIAz8sUEso1QhjKKx9s2xMO8Yo2ugTOL7vN2a4-uymk14xymUX2KasLFPPbNInxcJdUMjudiY_uqtR5AtjApl6V7wQjXjsn_ZOnndAFCEH3EYvq2PFN0EoZCF4bhpooAED0sKK5G8zMLJWLGhLkYqFPY_HyMoeMbIyl2v_qXejQnTsKjPl9mczz46m2NB8LSYaQ9ZUSGvtQB3asU0vzH6zEK6NEkxee-ESyJcuUyB7CNKHSi9aRRvCWXdcLKMXzFlefUb4KkBB17HO_kykcCUYPuCBmj34QNS1B0muGcrLRi4ZuOiVG4JdCgheEek2XiZ4i2TR--KmF5Gf71SFat4WzT_1DkEyW5DkJ1WLmxv3fKKKqdS_4Cf618zLJC8fEO1h2k40e5Px_FnlI6vmgzzXPjrxUSXWxwFWzZ0_6IX6obw6NZjGtACn7-T9CBQnlJIUOlc_eIBoD-nMiUdjkkQ-21QYP5wdSLLK2MRQRRGi_bHRYuey7254vfuEWsvUcGvVvQIAKrxAIQxCGxgn0n259FC80jIohaH0DnlSjPT0xqQkyB8U4W43q5NcxmktXlqA5yROj8DgprjbTznCbRroIQM7v1N2MHvzj0XVzcyhKT9XGyGI0UFzdsAIcb10LsP9b-vCe77HH-RN34jZYeeZUE4LbdbOHCkyz6H5OEqJ1rrTIBKAV5I2fuagEMUljALw_Sr0i7_aZLtz7F0XRsPD7XSXc-oOx8omQcBwyYCAJwcXPlmaIe-WqVTkNOcSAle_r-O8bDkvolcVI5vU5tXnysu2kpzvMOOc8Ii_sGxLDhSxL9SkKmuqfdWm_0d3ppfK0J3jbsAIhowcAdVMNRSsDpZzAvSSGHGH9OUMJTxOrGQqKVBaP0VW6Ndli6YsCBQLABTqONX9E5fycQXbwESas798-3GDVxuVLhZTlLBjXSNxMH7MKEYZj7_zF2A5hKMiscCJp9b2PfVV1zYu7_LH6G0kkE9DI7tqB7cpMFaU9ixflb7Mz0Rf-GMaYyxPwncyxuaJsO8nYJE9OAl8YTkkdehJckWwRFqyRfMWV01JYUKtgFH0KUAjR97AOyH6ysPyL50QQFk0w_3RnzL61Ak0LO0VbWZepkoVJaDsfPx3v73yMy0tjxmjhY8W7klNASv-RT8_VYYzO2dCG1820ICm3kpVXfmY0nh2pQ8dGrSV-T5asEnZSVNIKaXCxocrXQcXcnkOiXGsZDLPyZutNzr88uhx7i94w_EHT749O3Bqhc4_nYRZlUtvKvx6ojr8_ZCGoy9gRu9ltxsfv0rMYNl1nGkczXJr5vZ3xiUOTq72A9ZCYrCFC3Q002Z2NEjUnkpXaUK88vabYchRIWf41H1T4rpAgPtGYVAdDF7DWtGsOUKEw_1oitmHN7dtGOS0gP2MQfp1vWcUfKgPu1G-LFt6L6Dy6cPvrUUGkqMr9MFV0F02or1OLhSEuVFgR5NOo5k2MWNd_MGfRVnJQ9-uGB4qVHl-5yzEPSiMcfenSbinrRi37ke2Nyqzsia6Wx9AwIUILWyRvJ69rhXOGneGmqmoW3yNQUxQpPGv-6GlhBUjRgIvmCwwmCHNZ59c3-zk-IdJ0x5nvbaDM_QQnYLe3y1DgbzTqiFcZScwYWu7t9wcm9N79sePMKBtbuJ2vEevVhomq_GwePwtIk4dh_ETlLrzrlTqkLuWZlskvrSLPGl5FbR6zg-uf-t5teiZTAHkpwmWQ1nlknUYQ-Hqn_wTqqvj24Bq4CVztR0bRaq3URvoOGftCM33c22i-irpvrGwQbIiqARO_NinlcLolUbQ2qhpI5m7AGbXES8KukXNP2zRJNJIVn9WCNTVQhjhVrySbAZbXu0s_3RrbvuvEts_jAWG5SOGTuyg04gq_vwEARnC__iaDkh4Ky4JpiekSlfdlNcJ9Q7eJuCFXdne0lHCDkIHupm6MgEMkwfyAhTss0dGtwRrYZYvVkS6oDA4dMEy-oBZvJfu22zujK_Uu8ie_OzhU12DEeMNz29KqbRnrc5ESHtshgqhe8HFKk2bjMP1Vl5H-9i_7JhnEe9MQVVn1X1t5xAFVfkQqKKAyFzFPGeJ4rJoaQsFi9pPkExSOid_w8JCOnjgvFT-FMzapE8ewkT3zEhHCTfIQBbp6Zwna7s_EtE8DkIOJJonPHq2WBfaffroNDOwet4Tz8K1LS-zg5zBsCEoEqnOl_CQSuwQVU3TTjUFdPr8Cvs9oYMKdXw7wO_3RqWFQJKKm-g7VlkuHAm30wAbafdlVBzi1BTZdNOI1EdtG2YEl5i4wWA7cxAYpyd8fOl0IDZTtZ3LUncvaiYQt9Elm3GYz73Ja-gJoZmPimonlaQPC0AtQvWp0vWkYr-tkqw8GgmED65ZtXUhN3fcMuCmXi00H0fTazOJyhl1wQsXuX7qfZ4mXu34uisVJocVrPo7DjtbxiRPMTUkPNPv-3Ay62QtTlUIdnjsR960danDexr26k7bBan8gCg_iBJUVTIkN70LhfyOegZnSX4uMermKlMN_qYPBxvxJIPykeiZCps7AfY6gV-oAORl0Un83kR9qOWrDOwxsKaIXacPXlRcxN66rTFOudJQ6G3SbsShZlfpK4IYWd9qYZXjmzHhrQ1JTxYtWG2SnA5-AoVXDn1423vrGo_H-3yLDhIfxRMEAeYR-b8wQZUWsznmiNDNiFDIsFXGXOK-ooEpdUbCmOslZ6aJ7CnQf9jnpIU4CThOSbMlwjulGwoWkthgIhZZbFVKLKWtlZ8tUgWNcU1-cFf7dFRagqrJO5Cq4xJPdSS-rck7Y4vZOm-AOnW55_bdoGIF7gGCX4ESJqie9jksojBYyqRX3T09X4WALdf_J6VDtRBjPm5yve9sPJHje3tXa6_-LUbAMyYyfJcquf8ikZonjsbkd7V6RVzSGEWcZ60V6zJoKSzEgR2NjXQkQz-on3FeTQyuK_X4Qz6CZWzJFodNDJyYgnvZiBRNlphDQPP-bz0YiCXUEu1cJ8j9t5gYKAkgb6FbEHwE5xLLopUKAPbi037eP0zNsKvEG9KcbFsxLZQitlZgTLInmWhtDvwhoe4Iqb2bZ54lZl-kcFc8e2Vu1batiMywgsosp76Jhq5aInDgNDHUYkawegwQD2scSzAEn_AXJ2k1LzS57dICSBgx8WDToe9PitAUEoziDJ51BWgRSPdVqQeQtT3exeuP8seybnh2wmaW21UqKAP0IV-eCzAibcmPcU1eyC44qeWxDvambbTgwjKQq9vBpFByl4biggqftG59Z8ANV_cJZRFlySMHa3-2b0EsDfTTe1APd6mb9c1Cnw_T4iKyAWAnkxV44mL_YG8-m6vQOdmRKYg2jBKtL19mb8FSkHkCpdPtBH0d-7e69k5kTjEKSvVj5rw8N5GQCgTMR1lCR1roUPsXnEfmJVf8tOyRrqfXAsv-hdEmV5No54WCJftnvU19rQBANWcxfP1fb6z1op4jmB8k33uxaOkPPgPzsROs-UL7y3Z_71jWd1buhR219_uhFAkcVZGIMWFBsFHFn2bW983xGkzshJhCpiXPYjc8cjGOdbxAvM1aiMsqMaXhBud5LbvJi-Ez8ldLrdwRiUsEmrIHiA1uRoDivtzjqI23JOCzKQqJDk_mbDTgALkov3uQ11QBGcXNVt_B4XpthBHoQ2vXqEXHtOD95smojpO4xBrxtqBkU1qpV4tmAGP-ZplTJkrXgX6q3JJbGelfPwBFf4-uMlg7AmjOKJMZs43fm5QYeh28V0vMfh_uFop3QoPkTdIODYwMNOTSx50okOQAOSo_zGqpUSzwK8LYJ2SLP54quJ9zid3EQPdlefVNRHCRCMESgX60m9CSdy-9Ch3PKNPmd9TRy7XDqdF70Nlf0Syajud9WMPPr2Em8X0keqYMEyixfLz17jtgLOlPfPxDO_owvQyz9HrTA-oV2uCwh1ywr_ObUR4NgQh4A7Qy-aeRrPK2PXbIOeeSQHsKobWEGDQli-WFWxlNVN7yA8PUGMR7hrMroDT9jGL-j42XJC-xIaUifPgzx5HCZWKXzVg2jzx5kQkHcnybmzWYiix29SRi25GxNcIMZB6ABNp4cVcYSfO3ijb-98_8_yElUgcqPbHm_oAqOc4DZWyoVjhWEN7-qxjsJfLh2yNtQfTsG-dI2SWV-AD-3-NraskY6rrslSLQ5nTEHS8ZXgZUuN-U3D13Vhr0zAKcrWFnh1p-fblGmjJ_94EtySdF07Z6vRfL0GGvPqsK7jxDQ84UkQc9gqaBpx75Zv4v0rk2Fad7P1A4SljSGNdW1jY51lb0kGbzNHOMt4A_jZ_kuJjLuijOMTYxmhRp2dvMVswOesJa4jeb6-v7L85TFS2_vSRvQIKSF0oapO3UgRLW0vUqS0wlCTsyoN04uV6_Q35d12egu1PIxHmMKpfaYYlfgY4dbzHEKRDRgoS_U-1XleZeusijpdfmxmmoSS87Hmf2Jk8zG6NlvlCNueJLWcEHfJUKGLzsMHlKUXC-BUvRj9UGzvEDYg5Ig-HfGZ53rSprDxp4AWR2KoUM7BRK9L5oYFkH8PlF8ze3Wy7eBoUESzP9nRHLnc2H5bwg2miv1S1F6bztMCpuJNs8NDsDFUbHtk0XKEQvbdVHOV_3izZYXG7q8Q_sWhRlTBLPRVKQD4-2-7kf_DJpWrKxtglksm4wvXzr7Svt9z0oMTxCo91oZfwHm37VqHWnaU61f4iOxAarCeIMDUZrkGcof0uE-apisVJP7GdT066ygVgsZGr2DFfplMSFBNB-Ofcnl17CutEWO9EPRT8qx1Lz2TjhyVl2Xb77ITggSvPWI5augTTwFo59jbwH1e1cvCdUZI7kJGv4z3FBcabjloUb86FnZJ8YgeTb4GCINvWQV-lUWU7WNLrxczJegqgfIlXR7dCpc-JkuaZKRofIlGUvoAEt2cHMfzemq3Nkh2_dYvfIQXK1L5SaA-wv5993cI1l8jeqBFwmOOu4p4yniS_I2pvxxyztEqkS47r6fonyrPTCBGVI1utW4cXsdY4wg0TBctEnzSi3D_-0seK9N0xsuHYi3Vr6BJPLDPsQRc9uvXDThmYfJ95E1KRqmZBVgNsvk4mEKgbO6jaEbkuRRT0AdXAxVRoLGEXwYOYMbtIeyLu-326nWtv4YMielbNRrXyyJoE-Z-OGhl4yCd61HKt6UrNTWPDC1cUAcTkgnKNgiXaksNyMF8rWQSRD0t8Q13XyptfPGd0frTuOjCtr9Ud5HxR12y7_D8UMMwS0zeLTuQQdZkMKAfo89f06RC2ibGveeYQHAW33zW9YetpFFsaX-rbp3SVePh6fgNLQGgwaWLU46NmZ4nRy0obfYolmXZ_DtZNv3C7A0Z7iVLQ89y28bcvQ3XDch1b8NquGd_9VCAKerWn6jYMZl6TIWP8q8qQ5hgX2nYt0oBG5kYSG-bcPfqj4kOmSqx1jAQDcnZcQFO6bnhc7mepszjEmF-DFPBllnQkAOiy6yMi1chsa10WH_sGtcHP2HaV9QBOm30D1qg7kPScZVY_6hs9wWO4gQ0XVYMBuhH1HJvhdlHv3VWUYVFoRchlXojIJAIrYNhmWLwhpNMjyC4IHsGm5R7im-hp5_sh7zcekKsusehfxY5IWdtQIQRWeH9ITtUI-7HOVQZ5gJOpdeai_2Ockh7e7NvrqhBA7G9fJZ5gT_JJV3mscOLVp8anPDyeLzNuJ2--D19rvDoYNiTicdo98GL86BGUwmLWtqqgocyAWEWiGeJ9lzd4R6vYhgSjaY1AduLWIidZczxkQUCFl4pZJsrTI30lgC7jPVqKUn087SsUIMTfLEkVDBzdLa078jV6lW3eokUzk7H5BCiyd7GGVp8wa6yw-Yr6MBW8TqkU2mET3eHOekcv4kouRfW3RRxiTOP5DNqJFFzTUrq6CLUNg5R6Ke1gQUYf-iQz7zDV-CeFjUo_VhoXxn8Cckv1CZLI4pqxBN3P2BfkliidOpo891BbE4NQVFYu08yQUdfuOeU2DnDn5j1YRp5FPHUun7rQDsiQgvHnFvO_EEE3KLkZwi7n-YEc-H7M7ZXImukPRihUUQqNqp165T5x7HOE8Q5eXcTDQiFtUxYwKcmeaBgbWVGtt7Lt1wJDWCHOvp554XEk4vMzWoSLIz2V6QbGPwqcDHDtsH0Q2DivE0HP69hgjUJJhgINkl6yiBCTYNsJVkrAF1lqLyoZIgjyR3t2VdstHiUNtcqf8uJnA-hXuOGT_XiSFeCAoIy6jAHaczBQ1zQkEOCGZIby-wthN_zJUtslA7zoXt5r7leQ1sAfAjHEkrrqDsimEnQlEcdvKaTuRhSyLoLpmzYOALQeBKABz6vQWs-WLXOM9HvMeXKKH7_4zeRbTP1oJop3Eu6qZHzm-INfJOECeIePSFfzmYYQ6qkW8whFpKV7X4q1eRd-UKc_F8iAsWhuiMHWpWFlNaFDnAyE-aMKSL71xi4Q1D6SF6XqNrxdT8YeMQRksTq_w_D8snQ_kamA7X913rH85MopvIfe52b0hvdR1TYleJU-wplnQ","e":{"device_id":"a5044d16-5582-3abe-ad6f-e39c607c7f65","sid":"session.1760162670365059952644","uid":"68e9e58a0000000037031bc2"},"g":"","k":"90d9f7aaa230a2ab2073557b1a771611855b218b8a852cd64d909daa3bfd9e6e","p":"a","s":"b0c488f209e5b1fcab8064d994577e228dd0af76975b72b89fb34bcfe5c2c7ed4148cdfab9349183a18dc3c207cd3a0c86875fe19dbc7c72c8ed89191f236683","u":"","v":"2.9.27"}'
            data = data.replace(
                r'hfmCOhlKvAHRGHwHDDXIgPLyGcgNYTsQUe5bH7qh8v4JNVZ4isUwc0xE6ql_1HCocPnAuTdLmk3e4bLhyWybrwxqwQbtNOHsuBv7fkabar3QrfvUItx8qKxnb5dZpZW7U5PDSJbiAIwj7oFyQVlZ2ISs02W4JqtrO5rguvOVjoqopYVonNWbHY9sHYkg2kMK_u3s-3UDKV0-n5cU6qB06KtJtK0OEd6gAsuLYvbgvN3k_KpPEbYiU2J2HBXqQBq4DqNsg43Xu2fmqqrb_TCJCe82XXsMPGrqC5E991GTSa5p6FpJf6lAjnHpZI9onhdG6eRdcdWoZd6vgTE0ZnLyftKhHr6bjgNUh7bKiH4Z9M7FEZVw6UHuwCvWMdnA87J6_wMdJyjn1MSaanEqhF8uh3W6iIx7I3wweGjhNvYfIw-KBtYbhK0A3N-CXC33iSO4ijVNXX9XKJqea0NOmKYV-gyWZPWD1_0BPseyxMDpWak1YJIG722aaWgPEdCBNKlv00cri5NuqjtDdc15AHKtWSC75sUmCcG0nViJRk1QSCSHgGCDVP6yLW8kxItN_d_CAtbLwCsioKD2jA7jx4vNBBEOqToyfRhMoDhVbOsufKkytAfwiTDbHIK4s6gcOa9wiRqwo4E9hbXzDSCyXxrZisV5mO_3iniKaluD5blSfb5kJcd9GmKWCQQK2IeG7vuXujsZzkwIVrcV9zHIk5Pr4F05Wh5uKBYvVdJLTYD_ZnqLtU3ZcawYDU5tThDDavenOjs9INX1Dw2-t9akz7wjpgwTEySY6FE0lTj8DIiFuTJiZS7PDkQGfoskYODV7eTCpArBVIJZBt4FHkb-drEmzNM45h65hDGjYFBjFzt0JQQc6JZo0X-GPhBtgmK0EGFOZ2r9e99RXMB9kkQ-ivqudU4eZ3KXgyfq8-yOJi-bIv-YXnpJvnfq3uhtfiO9-PHbZY9h230TR30Vti6eMKnw3-FAVRgSpKniZ9sM09vI7_Do-dd535vawbDCWfp76oKjr4cTnAp5lb_86cy1gwGBlqTMBjiRiQOq7zE8aZQA7g5xxHBOkM4HyqSFTU4aMlN2BYolMwkrCz1s8EnKpI08emLOgo_0VaLrV_FKRFN-Q-IDsgkxddbM9qEg6mveJSaxPLTJHORme1WBXxVLHRIu3TlP3ak3MTxc1d61vy-xZfRKSyHt23Hu_KmORLtZOVN2qW6AzwSwqxO33Is-iJMgF_BvpTMOt-G06F3xlSvWE0zoOzRlJ_n9rHN-F8f79YdwUGUbgwgCOhurj8uxzZpxqtodKUSVEEuM-5Midy8dc4ahfd7WVleWVg13qJyOUvbS6Y33fNv1Uub85XIEj81FhMULOLkvoXEwsTdX6CkonBhYkFymWEs9qQNY0wKagRVPYhKntla9T6UWWJSQcZUrvqtvcZzAxCmOE4_XLS_UX4VuebOlJYPJG3c95bGjxYwd-vhh0V9NPvEb9xPRATWVuHmKL_7uI_eLFp2s19D1ZcvGn1WksIRjuORnh6Hp8NMo-cYgjOAZEThCIzlvR_gAOkiHTf7fza0lIFkLy20dEis4GE4DsTwyzLutubiARXhUa_jfvZ4Tbr5L978cCX4bW7eSP2JOKDLWYBerPs65XOXiNn9_2Ic6D_j22uW0e-1JZa_GEGnw3gPrHPxwzq6PBhgGPOR9ZCaPdeFHPC4GUvK1aNmZy-qKgHzcUA73K8j76gHGzX-WL-QiHbzfPVL9FXRmyzRfF7cgvOL8Dv9SBwIC8g6o2tb2llaiYSpQWF8T5RaGlLP-qEG2thSYIByT-DW9KDCsA427MUmS5rmM3Pxd51EJyUZgEmv20Sh3OJX1jppg-Y0oIX5IGe5lUMXMXXe-5M_yoXQXg_6Cgw80s6NxOEt7QJx5T9AaaJ0kSVgZbHWCrFZi5_SJnqZS3VCCbhv5ttcEk2LskFgaIzfmbzRPZcUfCYiVjbcZiDkt4xD3T6W2RHjgSW7aA_5n0rDw4o8P35D6nPUJMGq5wY9NfHLVwlaPA1ov7OOZtfxvLqAc1H1JvvYn1-HRgz4brTia9VqZVWCCgb7kPJNmHsMHoLbYKX42iKgybM67VU5CHZfDMN8LHJ4kN60Bbja7gykKDZg9gXgWQMcFVoA8CCHpFMgEzyDjSoBTVNZ8RrLxhTDzhF7ggyDvx3GRY0hi3j-m4R7fX24remm2k__T9HDINq5h8opQ5at-MPbha5UGlpTJG4HvWayGOsG-aBLoqdKdH8H7YjcP28Y8i4PZ6y9ZhlmftaA95Z7xIe-pPbUycxa5i5HT5QzldBh2xBMPxYDmiGg5H2qhpWpVXMFqsRCfo3cU08d8gsaR08iFV_a3pGbuztEdL0F4c4IHD5XLxtxXebpHuH6fK3gcPeKgRww9KO-Wz-ifNtfBoYpY-KKBX8bIZBjXcWizoUpY7t6-SfDCTydlCxg1JMtYoT1w-XQv89KorF_fMNBperBmoGO5f2hjaod4qbMWaHqXnpyLwv3Wfd9TmYuvj2PPlD5spyCTpogh64dHnwB-Gwj9Ub9QRK9TLrR70ZkSo0O_37ma5X6CpNuTR6U7KvfIiXNEdCYptO3wrKVXEGiOBnTyaPqJwx70JHq7RJQBnES4KwoYGxB0WsOvOz418pF3-QrDJkPT7v1BoxdQeR9pFrDco7sv7TmZ6dxQ_Kmkw2-lB2hj_4sLFnII5sNcvloL9lDtgOTrm2TISjGifTbJ7Ca_bkMmYbbgkJgF4-KXOewZUNwRNiqz_BsJB7UcSeldp8BCyjgCVtw-TdnrfipGlwxluy6GxPwu8O3KjVvD5iiCwmn8TmNqY0P33mBAFS-laTNV4ncKozD4ORx1d5J6IA6QEQOXl3Npdw5onVm5I_QsetorROErJ66fkLhn4UAE3IUz-DffYKzW59qeOI2x-esU7VcuvEV1BZPHJC5ESGkvZGQV5Ay_r85VMs0i80nHWT7jVP9ATbEAnunvoLWYT6B9wFjB_ZSetV9m9MOLL-2__HGEGXXuS-q8kOpRDR2U-LTDek6kGJ7ruusOI_MWXT0ja8Lu7vuq3TQacVEubnKXnTPe-LfBeuUloT8CfycW73eQyERsgEcbzrUseXsxREa0ju3Mp2WWfDlw642M2Ko2X9J_T3owqQ1OwmJsH8lTFrj2IecYtZFpPqiEQ4ajwMjktlzbdemZSGkyun-7yhCB_EhwQ01476OVcd52H8NSjwrNn_iprhJdu4KzA1N77v_d-KoeL1SYnVJOsGsqb9R3mbpptBd8L8mnUfpF8DKOspJe-LETX6GPbVd6qVdd8be8qEz0EHGDnPA2kzPgFZ4j1xO4237sK8ocI375qfPZ_w68bk34D25OOsJBkDLeA5n4upaurv4UDN-TAL1YuClEH8w1z-0f5WQkRaooxjGdC8x0OLYoKX5-E7TSzJec40Mtg4Mc16ZIU1vTFFZD-IkmmGA5L_v2fBnbxxutlbTLPybT1vh3_nEpaeGJR-ksp5ryWF5gGOrEQG2jQjAZ7lRpxCk7h69uyvWbsq5YE_6akA1ezobbeRl_O4Hxx5LuYlw3EW0DX734SCsSFLhhM0ZB4GdTilwAn5OqR9oio8gyhmfXkYV2MS2ux26aKf405gO4jXh7IqYY_daPCnDyH26JRk_nHkgRWwng1U_2cHbStfqZi9fDAgQF-rABpGRTr41LBo81nN_JaUEeOXxNYVgLGDouOfFzIOKV55YO1Os2UTMHnDOwncpn1TP68BXpdAOgoKrYOwM1PCk9rFwij25zgH3DeehwdBPHJn_LMHDlzg4vU0QzfPW7yn8EY5w7_B28W9YchvW06RaIAF4au1qEMXcaqEaJQA4fqaQHep3kidowUZvvAuKaWGY3e9qYsDqW8-CME6Zo1WNO24FyGigPs6eVJ6xb0wQwbNHxW2-V2nwa63omnRMaLDrD29XGz337SuVDjLAHKIAz8sUEso1QhjKKx9s2xMO8Yo2ugTOL7vN2a4-uymk14xymUX2KasLFPPbNInxcJdUMjudiY_uqtR5AtjApl6V7wQjXjsn_ZOnndAFCEH3EYvq2PFN0EoZCF4bhpooAED0sKK5G8zMLJWLGhLkYqFPY_HyMoeMbIyl2v_qXejQnTsKjPl9mczz46m2NB8LSYaQ9ZUSGvtQB3asU0vzH6zEK6NEkxee-ESyJcuUyB7CNKHSi9aRRvCWXdcLKMXzFlefUb4KkBB17HO_kykcCUYPuCBmj34QNS1B0muGcrLRi4ZuOiVG4JdCgheEek2XiZ4i2TR--KmF5Gf71SFat4WzT_1DkEyW5DkJ1WLmxv3fKKKqdS_4Cf618zLJC8fEO1h2k40e5Px_FnlI6vmgzzXPjrxUSXWxwFWzZ0_6IX6obw6NZjGtACn7-T9CBQnlJIUOlc_eIBoD-nMiUdjkkQ-21QYP5wdSLLK2MRQRRGi_bHRYuey7254vfuEWsvUcGvVvQIAKrxAIQxCGxgn0n259FC80jIohaH0DnlSjPT0xqQkyB8U4W43q5NcxmktXlqA5yROj8DgprjbTznCbRroIQM7v1N2MHvzj0XVzcyhKT9XGyGI0UFzdsAIcb10LsP9b-vCe77HH-RN34jZYeeZUE4LbdbOHCkyz6H5OEqJ1rrTIBKAV5I2fuagEMUljALw_Sr0i7_aZLtz7F0XRsPD7XSXc-oOx8omQcBwyYCAJwcXPlmaIe-WqVTkNOcSAle_r-O8bDkvolcVI5vU5tXnysu2kpzvMOOc8Ii_sGxLDhSxL9SkKmuqfdWm_0d3ppfK0J3jbsAIhowcAdVMNRSsDpZzAvSSGHGH9OUMJTxOrGQqKVBaP0VW6Ndli6YsCBQLABTqONX9E5fycQXbwESas798-3GDVxuVLhZTlLBjXSNxMH7MKEYZj7_zF2A5hKMiscCJp9b2PfVV1zYu7_LH6G0kkE9DI7tqB7cpMFaU9ixflb7Mz0Rf-GMaYyxPwncyxuaJsO8nYJE9OAl8YTkkdehJckWwRFqyRfMWV01JYUKtgFH0KUAjR97AOyH6ysPyL50QQFk0w_3RnzL61Ak0LO0VbWZepkoVJaDsfPx3v73yMy0tjxmjhY8W7klNASv-RT8_VYYzO2dCG1820ICm3kpVXfmY0nh2pQ8dGrSV-T5asEnZSVNIKaXCxocrXQcXcnkOiXGsZDLPyZutNzr88uhx7i94w_EHT749O3Bqhc4_nYRZlUtvKvx6ojr8_ZCGoy9gRu9ltxsfv0rMYNl1nGkczXJr5vZ3xiUOTq72A9ZCYrCFC3Q002Z2NEjUnkpXaUK88vabYchRIWf41H1T4rpAgPtGYVAdDF7DWtGsOUKEw_1oitmHN7dtGOS0gP2MQfp1vWcUfKgPu1G-LFt6L6Dy6cPvrUUGkqMr9MFV0F02or1OLhSEuVFgR5NOo5k2MWNd_MGfRVnJQ9-uGB4qVHl-5yzEPSiMcfenSbinrRi37ke2Nyqzsia6Wx9AwIUILWyRvJ69rhXOGneGmqmoW3yNQUxQpPGv-6GlhBUjRgIvmCwwmCHNZ59c3-zk-IdJ0x5nvbaDM_QQnYLe3y1DgbzTqiFcZScwYWu7t9wcm9N79sePMKBtbuJ2vEevVhomq_GwePwtIk4dh_ETlLrzrlTqkLuWZlskvrSLPGl5FbR6zg-uf-t5teiZTAHkpwmWQ1nlknUYQ-Hqn_wTqqvj24Bq4CVztR0bRaq3URvoOGftCM33c22i-irpvrGwQbIiqARO_NinlcLolUbQ2qhpI5m7AGbXES8KukXNP2zRJNJIVn9WCNTVQhjhVrySbAZbXu0s_3RrbvuvEts_jAWG5SOGTuyg04gq_vwEARnC__iaDkh4Ky4JpiekSlfdlNcJ9Q7eJuCFXdne0lHCDkIHupm6MgEMkwfyAhTss0dGtwRrYZYvVkS6oDA4dMEy-oBZvJfu22zujK_Uu8ie_OzhU12DEeMNz29KqbRnrc5ESHtshgqhe8HFKk2bjMP1Vl5H-9i_7JhnEe9MQVVn1X1t5xAFVfkQqKKAyFzFPGeJ4rJoaQsFi9pPkExSOid_w8JCOnjgvFT-FMzapE8ewkT3zEhHCTfIQBbp6Zwna7s_EtE8DkIOJJonPHq2WBfaffroNDOwet4Tz8K1LS-zg5zBsCEoEqnOl_CQSuwQVU3TTjUFdPr8Cvs9oYMKdXw7wO_3RqWFQJKKm-g7VlkuHAm30wAbafdlVBzi1BTZdNOI1EdtG2YEl5i4wWA7cxAYpyd8fOl0IDZTtZ3LUncvaiYQt9Elm3GYz73Ja-gJoZmPimonlaQPC0AtQvWp0vWkYr-tkqw8GgmED65ZtXUhN3fcMuCmXi00H0fTazOJyhl1wQsXuX7qfZ4mXu34uisVJocVrPo7DjtbxiRPMTUkPNPv-3Ay62QtTlUIdnjsR960danDexr26k7bBan8gCg_iBJUVTIkN70LhfyOegZnSX4uMermKlMN_qYPBxvxJIPykeiZCps7AfY6gV-oAORl0Un83kR9qOWrDOwxsKaIXacPXlRcxN66rTFOudJQ6G3SbsShZlfpK4IYWd9qYZXjmzHhrQ1JTxYtWG2SnA5-AoVXDn1423vrGo_H-3yLDhIfxRMEAeYR-b8wQZUWsznmiNDNiFDIsFXGXOK-ooEpdUbCmOslZ6aJ7CnQf9jnpIU4CThOSbMlwjulGwoWkthgIhZZbFVKLKWtlZ8tUgWNcU1-cFf7dFRagqrJO5Cq4xJPdSS-rck7Y4vZOm-AOnW55_bdoGIF7gGCX4ESJqie9jksojBYyqRX3T09X4WALdf_J6VDtRBjPm5yve9sPJHje3tXa6_-LUbAMyYyfJcquf8ikZonjsbkd7V6RVzSGEWcZ60V6zJoKSzEgR2NjXQkQz-on3FeTQyuK_X4Qz6CZWzJFodNDJyYgnvZiBRNlphDQPP-bz0YiCXUEu1cJ8j9t5gYKAkgb6FbEHwE5xLLopUKAPbi037eP0zNsKvEG9KcbFsxLZQitlZgTLInmWhtDvwhoe4Iqb2bZ54lZl-kcFc8e2Vu1batiMywgsosp76Jhq5aInDgNDHUYkawegwQD2scSzAEn_AXJ2k1LzS57dICSBgx8WDToe9PitAUEoziDJ51BWgRSPdVqQeQtT3exeuP8seybnh2wmaW21UqKAP0IV-eCzAibcmPcU1eyC44qeWxDvambbTgwjKQq9vBpFByl4biggqftG59Z8ANV_cJZRFlySMHa3-2b0EsDfTTe1APd6mb9c1Cnw_T4iKyAWAnkxV44mL_YG8-m6vQOdmRKYg2jBKtL19mb8FSkHkCpdPtBH0d-7e69k5kTjEKSvVj5rw8N5GQCgTMR1lCR1roUPsXnEfmJVf8tOyRrqfXAsv-hdEmV5No54WCJftnvU19rQBANWcxfP1fb6z1op4jmB8k33uxaOkPPgPzsROs-UL7y3Z_71jWd1buhR219_uhFAkcVZGIMWFBsFHFn2bW983xGkzshJhCpiXPYjc8cjGOdbxAvM1aiMsqMaXhBud5LbvJi-Ez8ldLrdwRiUsEmrIHiA1uRoDivtzjqI23JOCzKQqJDk_mbDTgALkov3uQ11QBGcXNVt_B4XpthBHoQ2vXqEXHtOD95smojpO4xBrxtqBkU1qpV4tmAGP-ZplTJkrXgX6q3JJbGelfPwBFf4-uMlg7AmjOKJMZs43fm5QYeh28V0vMfh_uFop3QoPkTdIODYwMNOTSx50okOQAOSo_zGqpUSzwK8LYJ2SLP54quJ9zid3EQPdlefVNRHCRCMESgX60m9CSdy-9Ch3PKNPmd9TRy7XDqdF70Nlf0Syajud9WMPPr2Em8X0keqYMEyixfLz17jtgLOlPfPxDO_owvQyz9HrTA-oV2uCwh1ywr_ObUR4NgQh4A7Qy-aeRrPK2PXbIOeeSQHsKobWEGDQli-WFWxlNVN7yA8PUGMR7hrMroDT9jGL-j42XJC-xIaUifPgzx5HCZWKXzVg2jzx5kQkHcnybmzWYiix29SRi25GxNcIMZB6ABNp4cVcYSfO3ijb-98_8_yElUgcqPbHm_oAqOc4DZWyoVjhWEN7-qxjsJfLh2yNtQfTsG-dI2SWV-AD-3-NraskY6rrslSLQ5nTEHS8ZXgZUuN-U3D13Vhr0zAKcrWFnh1p-fblGmjJ_94EtySdF07Z6vRfL0GGvPqsK7jxDQ84UkQc9gqaBpx75Zv4v0rk2Fad7P1A4SljSGNdW1jY51lb0kGbzNHOMt4A_jZ_kuJjLuijOMTYxmhRp2dvMVswOesJa4jeb6-v7L85TFS2_vSRvQIKSF0oapO3UgRLW0vUqS0wlCTsyoN04uV6_Q35d12egu1PIxHmMKpfaYYlfgY4dbzHEKRDRgoS_U-1XleZeusijpdfmxmmoSS87Hmf2Jk8zG6NlvlCNueJLWcEHfJUKGLzsMHlKUXC-BUvRj9UGzvEDYg5Ig-HfGZ53rSprDxp4AWR2KoUM7BRK9L5oYFkH8PlF8ze3Wy7eBoUESzP9nRHLnc2H5bwg2miv1S1F6bztMCpuJNs8NDsDFUbHtk0XKEQvbdVHOV_3izZYXG7q8Q_sWhRlTBLPRVKQD4-2-7kf_DJpWrKxtglksm4wvXzr7Svt9z0oMTxCo91oZfwHm37VqHWnaU61f4iOxAarCeIMDUZrkGcof0uE-apisVJP7GdT066ygVgsZGr2DFfplMSFBNB-Ofcnl17CutEWO9EPRT8qx1Lz2TjhyVl2Xb77ITggSvPWI5augTTwFo59jbwH1e1cvCdUZI7kJGv4z3FBcabjloUb86FnZJ8YgeTb4GCINvWQV-lUWU7WNLrxczJegqgfIlXR7dCpc-JkuaZKRofIlGUvoAEt2cHMfzemq3Nkh2_dYvfIQXK1L5SaA-wv5993cI1l8jeqBFwmOOu4p4yniS_I2pvxxyztEqkS47r6fonyrPTCBGVI1utW4cXsdY4wg0TBctEnzSi3D_-0seK9N0xsuHYi3Vr6BJPLDPsQRc9uvXDThmYfJ95E1KRqmZBVgNsvk4mEKgbO6jaEbkuRRT0AdXAxVRoLGEXwYOYMbtIeyLu-326nWtv4YMielbNRrXyyJoE-Z-OGhl4yCd61HKt6UrNTWPDC1cUAcTkgnKNgiXaksNyMF8rWQSRD0t8Q13XyptfPGd0frTuOjCtr9Ud5HxR12y7_D8UMMwS0zeLTuQQdZkMKAfo89f06RC2ibGveeYQHAW33zW9YetpFFsaX-rbp3SVePh6fgNLQGgwaWLU46NmZ4nRy0obfYolmXZ_DtZNv3C7A0Z7iVLQ89y28bcvQ3XDch1b8NquGd_9VCAKerWn6jYMZl6TIWP8q8qQ5hgX2nYt0oBG5kYSG-bcPfqj4kOmSqx1jAQDcnZcQFO6bnhc7mepszjEmF-DFPBllnQkAOiy6yMi1chsa10WH_sGtcHP2HaV9QBOm30D1qg7kPScZVY_6hs9wWO4gQ0XVYMBuhH1HJvhdlHv3VWUYVFoRchlXojIJAIrYNhmWLwhpNMjyC4IHsGm5R7im-hp5_sh7zcekKsusehfxY5IWdtQIQRWeH9ITtUI-7HOVQZ5gJOpdeai_2Ockh7e7NvrqhBA7G9fJZ5gT_JJV3mscOLVp8anPDyeLzNuJ2--D19rvDoYNiTicdo98GL86BGUwmLWtqqgocyAWEWiGeJ9lzd4R6vYhgSjaY1AduLWIidZczxkQUCFl4pZJsrTI30lgC7jPVqKUn087SsUIMTfLEkVDBzdLa078jV6lW3eokUzk7H5BCiyd7GGVp8wa6yw-Yr6MBW8TqkU2mET3eHOekcv4kouRfW3RRxiTOP5DNqJFFzTUrq6CLUNg5R6Ke1gQUYf-iQz7zDV-CeFjUo_VhoXxn8Cckv1CZLI4pqxBN3P2BfkliidOpo891BbE4NQVFYu08yQUdfuOeU2DnDn5j1YRp5FPHUun7rQDsiQgvHnFvO_EEE3KLkZwi7n-YEc-H7M7ZXImukPRihUUQqNqp165T5x7HOE8Q5eXcTDQiFtUxYwKcmeaBgbWVGtt7Lt1wJDWCHOvp554XEk4vMzWoSLIz2V6QbGPwqcDHDtsH0Q2DivE0HP69hgjUJJhgINkl6yiBCTYNsJVkrAF1lqLyoZIgjyR3t2VdstHiUNtcqf8uJnA-hXuOGT_XiSFeCAoIy6jAHaczBQ1zQkEOCGZIby-wthN_zJUtslA7zoXt5r7leQ1sAfAjHEkrrqDsimEnQlEcdvKaTuRhSyLoLpmzYOALQeBKABz6vQWs-WLXOM9HvMeXKKH7_4zeRbTP1oJop3Eu6qZHzm-INfJOECeIePSFfzmYYQ6qkW8whFpKV7X4q1eRd-UKc_F8iAsWhuiMHWpWFlNaFDnAyE-aMKSL71xi4Q1D6SF6XqNrxdT8YeMQRksTq_w_D8snQ_kamA7X913rH85MopvIfe52b0hvdR1TYleJU-wplnQ',
                d)
            data = data.replace('a5044d16-5582-3abe-ad6f-e39c607c7f65', self.deviceId)
            data = data.replace('session.1760162670365059952644', self.sid)
            data = data.replace('68e9e58a0000000037031bc2', self.userid)
            #data = data.replace('90d9f7aaa230a2ab2073557b1a771611855b218b8a852cd64d909daa3bfd9e6e', self.k)
            return data
        except Exception as e:
            print("get_data:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
            return None

    def profile_android(self):

        try:
            t = str(int(time.time()))
            url = 'https://as.xiaohongshu.com/api/v1/profile/android'
            print(url)
            headers = {
                "Connection": "Keep-Alive",
                "Content-Type": "application/json; Charset=UTF-8",
                "Accept": "*/*",
                "Accept-Language": "zh-cn",
                "Host": "as.xiaohongshu.com",
                "Referer": "https://as.xiaohongshu.com/api/v1/profile/android",
                "User-Agent": "okhttp/3.14.9.017",
                "X-Mini-Mua": self.X_Mini_Mua,
                "X-Mini-Sig": self.X_Mini_Sig,  # "98ece9cc7559b8d0010d34d9d2144c1f363d618251960884b8e81fafc66e7950",
                "Xy-Common-Params": f"fid={self.fid}&gid={self.g}&device_model=phone&tz=Asia%2FShanghai&channel=Guanfang&versionName={self.versionName}&deviceId={self.deviceId}&platform=android&sid=&identifier_flag=4&project_id=ECFAAF&x_trace_page_current=&lang=zh-Hans&app_id=ECFAAF01&uis=light&teenager=0&active_ctry=&cpu_name=&dlang=zh&data_ctry=CN&SUE=0&launch_id={t}&origin_channel=Guanfang&overseas_channel=0&mlanguage=zh_cn&folder_type=none&auto_trans=0&t={t}&build={self.build}&holder_ctry=CN&did={self.did}",
                # "Content-Length": "10918",
            }

            body = self.get_profile_data()
            function.savetofile('profile.txt', body)
            url_dict = urllib.parse.urlparse(url)
            #url_dict = urllib.parse.urlparse(url)
            x_mini = self.get_mini(method='POST', url=url, body=bytes(body, 'utf-8'))
            if x_mini != None:
                headers["X-Mini-S1"] = x_mini['x-mini-s1']
                headers["X-Mini-Sig"] = x_mini['x-mini-sig']
                headers["X-Mini-Mua"] = x_mini['x-mini-mua']
            function.savetofile('profile_body.txt',body)
            res = self.request_safe('POST', url, headers, body, self.proxies)
            print(res.status_code)
            print(res.headers)
            print(res.text)
        except Exception as e:
            print("profile_android error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
            return None

    def get_mini(self, method, url, body):
        try:
            ts = int(time.time() * 1000)  # 时间戳
            # print(ts)
            fingerprint_dict = {
                "x0": "com.xingin.xhs",
                "x1": self.build,
                "x10": "ro.build.fingerprint",
                "x11": "ro.build.host",
                "x12": "ro.build.id",
                "x120": "1",
                "x13": "ro.build.tags",
                "x131": "1",
                "x14": "ro.build.type",
                "x146": self.g,
                "x15": "ro.build.version.incremental",
                "x16": "ro.build.version.release",
                "x18": "ro.build.version.security_patch",
                "x185": "IiGg",
                "x186": -1,
                "x187": -1,
                "x19": "ro.product.board",
                "x194": "0",
                "x2": self.build,
                "x20": "ro.product.brand",
                "x202": "1",
                "x203": "1",
                "x206": 0,
                "x207": 0,
                "x21": "ro.product.cpu.abilist",
                "x22": "ro.product.device",
                "x23": "ro.product.manufacturer",
                "x234": {"1": 0, "2": 0, "3": 0},
                "x235": 0,
                "x24": "ro.product.model",
                "x242": [],
                "x243": ts,  # 当前时间戳 (ms)
                "x247": None,
                "x25": "ro.product.name",
                "x258": 0,
                "x259": 0,
                "x26": "armv8l",
                "x260": ts,  # 当前时间戳 (ms)
                "x261": 0,
                "x263": 0,
                "x264": 0,
                "x267": 1,
                "x27": "1.0.0-unidbg",
                "x272": 0,
                "x28": "#1 SMP PREEMPT Thu Apr 19 14:36:58 CST 2018",
                "x29": "gsm.version.baseband",
                "x3": 1680307200000,  # firstInstallTime
                "x30": "1080,2400,420",
                "x31": 200,
                "x32": 1,
                "x33": 2,
                "x34": 22,
                "x35": 90,
                "x36": 1,
                "x37": 0,
                "x38": 0,
                "x39": "sys.usb.state",
                "x4": 1704067200000,  # lastUpdateTime
                "x40": 0,
                "x41": "",
                "x42": "",
                "x43": "wifi",
                "x44": ts,  # 当前时间戳 (ms)
                "x5": self.brand,
                "x6": 1769500575230,
                "x7": "ro.board.platform",
                "x70": 302,
                "x72": 1772186501384,
                "x73": 1776320466675,
                "x87": 0,
                "x9": "ro.build.display.id",
                "x92": 34,
                "x93": 0,
                "x98": "0",
            }
            ts = int(time.time() )  # 时间戳
            url_dict = urllib.parse.urlparse(url)
            path = url_dict.path
            query = url_dict.query
            #print(path+';'+query)
            if method == 'GET':
                body = b""
            headers = generate_all_headers(
                method=method,
                path=path,
                query=query,
                body=body,
                fingerprint=fingerprint_dict,
                timestamp_sec=ts,
                counter=1,
                # 可选: salt_16B_hex=..., u_16B_hex=..., device_id_a=..., version=..., private_key_hex=...
            )
            return headers
        except Exception as e:
            print("get_mini:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
            return None







comment=Comment()
if __name__ == '__main__':
    try:
        note_id='68a9a887000000001c00c644'
        cursor='68cbbbfb00000000300279b9'
        index='2'
        cursor=''
        index='1'
        comment.update_device()
        time.sleep(5)
        res=comment.get_feed_old(note_id)
        #res=comment.get_comment(note_id, cursor, index)
        print(res.text)

    except Exception as e:
        print("__name__ error:" + str(e))
        print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
        print(e.__traceback__.tb_lineno)  # 发生异常所在的行数