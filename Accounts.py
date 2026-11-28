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
    Desc:
"""
import json
import os.path
import urllib
import urllib.parse
import random
import requests
from PrintColor import PrintColor
import function
from Proxies import proxy
import datetime
import base64
##"http://helpnow.top:10070/xhs/account?key=234181402307&index=1&sid=session.1740618469090526179354&active=0"
ACCOUNTS_FILE="accounts.txt"
SIDS_FILE="sids.txt"
DEAD_FILE="dead.txt"
ACCOUNT_SERVER="154.221.18.62"
HMAC="EAFYAPUENJYh0djc2jOc0O40ZKbRy9VUz5ru+62VeNrScgCkKO9dncbNh+ysqg4ljMAhmxvOPjYcqXRN0++dHEo7+ELWzJx1qfri7kuqz+iSirnpYRSsn8MDUDEv6z6j"


class Accounts():
    def __init__(self):
        try:
            fullpathname = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'config.txt')
            config=function.jsonfromfile(fullpathname)
            self.index=config['index']
            self.device_server = config['device_server']['host']
            self.device_port = config['device_server']['port']
            self.device_index=config['device_server']['index']
            self.sid_server = config['sid_server']['host']
            self.sid_port = config['sid_server']['port']
            self.sid_index=config['sid_server']['index']
            self.source=config['source']
            self.update=config['update']
            self.version=None
            self.build=None
            self.Host=""
            self.deviceinfo=None
            self.index_version=0

            with open(ACCOUNTS_FILE, "r", encoding="utf8") as f:
                self.accounts = json.load(f)
                if self.source=='register':
                    self.index=0
                    self.accounts['index']=0
                    function.savejson2file(self.accounts,ACCOUNTS_FILE)
                self.index=self.accounts['index']
                self.account = self.accounts['accounts'][self.index]
                self.sid = self.account["headers"]["x-legacy-sid"]
                self.use_count = 0
                self.err_msg = ''
                self.get_version()


                #fullpathname = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hmacs.txt')
                self.hmacs = function.jsonfromfile('hmacs.txt')
            #fullpathname = os.path.join(os.path.dirname(os.path.abspath(__file__)), DEAD_FILE)
            with open(DEAD_FILE, "r", encoding="utf8") as f:
                self.deads = json.load(f)

        except Exception as e:
            print("__init__ error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #



    def get_account(self,active=1):
        try:
            if active==0:
                self.account['update_time']=function.timestr()
                self.deads['accounts'].append(self.account)
                self.deads['count']=len(self.deads['accounts'])
                function.savejson2file(self.deads,DEAD_FILE)
            sid=self.account['headers']['x-legacy-sid']
            url=f"http://{self.device_server}:{self.device_port}/xhs/account?key=234181402307&index={str(self.device_index)}&sid={sid}&active={active}"
            print(url)
            res=requests.get(url,timeout=10)
            if res.status_code==200:
                if res.text.lower().find('x-legacy-sid')>0:
                    self.account=res.json()
                    if 'hmac' not in self.account:
                        deviceId=self.account["headers"]["x-legacy-did"]
                        self.account['main_hmac']=self.get_hmac(deviceId)
                    if self.device_server!=self.sid_server or self.device_port!=self.sid_port:
                        self.update_sid(active)
                    self.accounts['accounts'][self.index]=self.account
                    self.sid = self.account["headers"]["x-legacy-sid"]
                    function.savejson2file(self.accounts,ACCOUNTS_FILE)
                    self.get_version()
                    print('已更新账号信息:'+str(self.device_index)+','+str(self.sid_index)+'----'+sid)
                    print(self.sid )
                    self.load_count()
                    return True
                else:
                    print(res.text)
                    self.update_sid(active)
                    self.accounts['accounts'][self.index]=self.account
                    self.sid = self.account["headers"]["x-legacy-sid"]
                    function.savejson2file(self.accounts,ACCOUNTS_FILE)
                    return True
            else:
                print('获取设备信息失败')
            print('获取设备信息失败(连接失败)')
            return False
        except Exception as e:
            print("get_account error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
            return False

    def get_account_from_tmp_server(self,port,index,active):
        try:
            if active==0:
                self.deads['accounts'].append(self.account)
                self.deads['count']=len(self.deads['accounts'])
                function.savejson2file(self.deads,DEAD_FILE)
            sid=self.account['headers']['x-legacy-sid']
            url=f"http://{ACCOUNT_SERVER}:{str(port)}/xhs/account?key=234181402307&index={str(index)}&sid={sid}&active={str(active)}"
            res=requests.get(url)
            if res.status_code==200:
                if res.text.find('main_hmac')>0:
                    self.account=res.json()
                    self.accounts['accounts'][0]=self.account
                    function.savejson2file(self.accounts,ACCOUNTS_FILE)
                    self.proxies = proxy.get_proxy()
                    print('已更新账号信息:'+str(index))
                    return True
            return False
        except Exception as e:
            print("get_account_from_tmp_server error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
            return False

    def set_headers(self, data):
        try:
            if data==None or len(data)<50:
                return
            function.appendtofile('data1.txt', data)
            lines=data.split('\n')
            headers={}
            sid=''
            deviceId=''
            user_id=""
            phone_info=""
            path=''
            for line in lines:
                if line=="":
                    continue
                fields=line.split(':')
                if len(fields)<2:
                    continue
                key=fields[0].strip()
                value = fields[1].strip()
                if key=='user_id':
                    user_id=value
                    if user_id.find('null')>=0:
                        print('set_headers:user_id=null')
                        #return
                elif key=='phone_info':
                    phone_info=":".join(fields[1:])
                elif key=='path':
                    path=":".join(fields[1:])
                elif key=='xy-tt':
                    continue
                elif key=='Content-Length':
                    PrintColor.red(f'Content-Length：{value}')
                else:
                    if key=="user-agent":
                        key="User-Agent"
                    if key=="Host":
                        if value.find("rnote")>0 and value!="edith.rnote.com":
                            value="edith.rnote.com"
                        if value.find("xiaohongshu")>0 and value!="edith.xiaohongshu.com":
                            value="edith.xiaohongshu.com"
                    if key in ["Host","Referer","User-Agent","X-B3-TraceId", "accept-encoding","shield","x-legacy-did", "x-legacy-fid","x-legacy-sid","x-mini-gid","x-mini-mua","x-mini-s1","x-mini-sig","x-xray-traceid","xy-common-params","xy-platform-info","xy-scene"]:
                        headers[key]=value

                if key=='x-legacy-sid':
                    sid=value
                if key=='x-legacy-did':
                    deviceId=value
            if sid=='':
                PrintColor.red(f'sid为空：{sid}')
                return 
            hmac=self.get_hmac(deviceId)
            account = {
                "index": 0,
                "headers": headers,
                "body":{
                    "user_id":user_id,
                    "phone_info":phone_info,
                    "path":path
                },
                "main_hmac":hmac
            }
            currunt_sid=self.account['headers']['x-legacy-sid']
            if currunt_sid==sid:
                PrintColor.red(f'已存在：{sid}')

            if self.update=='sid':
                host=headers['Host']
                self.update_sid_single(sid,host)
            else:
                #self.account=account
                self.update_account_current(account)
                #print('set_headers已更新：'+sid)
            self.get_version()
            #self.update_version('8.95.0','8950809')
            #self.switch_version()
            if hmac==HMAC:
                from RequestData import requestData
                requestData.get_user_me()
        except Exception as e:
            print("set_headers error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def update_account(self,account):
        try:
            user_id=account['body']['user_id']
            bUpdate=False
            j=0
            for i in range(0,len(self.accounts['accounts'])):
                account0=self.accounts['accounts'][i]
                if 'body' in account0:
                    user_id0=account0['body']['user_id']
                    if user_id==user_id0:
                        #self.index=i
                        #account['index']=i
                        self.accounts['accounts'][i]=account
                        self.accounts['accounts'][i]['update_time']=function.timestr()
                        bUpdate=True
                        j=i
            if bUpdate==False:
                account['create_time'] = function.timestr()
                account['update_time']=function.timestr()
                self.accounts['accounts'].append(account)
                j=len(self.accounts['accounts'])-1
                #self.index=len(self.accounts['accounts'])-1
                #account['index'] = self.index
                self.use_count=0
                self.err_msg=''
            #self.accounts['index']=self.index
            self.accounts['count'] = len(self.accounts['accounts'])
            function.savejson2file(self.accounts, ACCOUNTS_FILE)
            PrintColor.red('已更新：'+str(j))
        except Exception as e:
            print("update_account error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def update_account_current_userid(self,account):
        try:
            user_id=account['body']['user_id']
            bUpdate=False
            j=0
            for i in range(0,len(self.accounts['accounts'])):
                account0=self.accounts['accounts'][i]
                if 'body' in account0:
                    user_id0=account0['body']['user_id']
                    if user_id==user_id0:
                        self.index=i
                        account['index']=i
                        self.accounts['accounts'][i]=account
                        self.accounts['accounts'][i]['update_time']=function.timestr()
                        bUpdate=True
                        j=i
            if bUpdate==False:
                account['create_time'] = function.timestr()
                account['update_time']=function.timestr()
                self.accounts['accounts'].append(account)
                j=len(self.accounts['accounts'])-1
                self.index=len(self.accounts['accounts'])-1
                account['index'] = self.index
                self.use_count=0
                self.err_msg=''
            self.account=account
            self.accounts['index']=self.index
            self.accounts['count'] = len(self.accounts['accounts'])
            function.savejson2file(self.accounts, ACCOUNTS_FILE)
            PrintColor.red('已更新：'+str(j))
        except Exception as e:
            print("update_account error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
    def update_account_current(self,account):
        try:
            sid=account['headers']['x-legacy-sid']
            bUpdate=False
            j=0
            for i in range(0,len(self.accounts['accounts'])):
                account0=self.accounts['accounts'][i]
                sid0=account0['headers']['x-legacy-sid']
                if sid==sid0:
                    self.index = i
                    account['index'] = i
                    self.accounts['accounts'][i] = account
                    self.accounts['accounts'][i]['update_time'] = function.timestr()
                    bUpdate = True
                    j = i
            if bUpdate==False:
                account['create_time'] = function.timestr()
                account['update_time']=function.timestr()
                self.accounts['accounts'].append(account)
                j=len(self.accounts['accounts'])-1
                self.index=len(self.accounts['accounts'])-1
                account['index'] = self.index
                self.use_count=0
                self.err_msg=''
            self.account=account
            self.accounts['index']=self.index
            self.accounts['count'] = len(self.accounts['accounts'])
            function.savejson2file(self.accounts, ACCOUNTS_FILE)
            PrintColor.red('已更新：'+str(j))
        except Exception as e:
            print("update_account error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def update_account_old(self,data):
        try:
            # body=base64.b64decode(data)
            body = json.loads(data)
            main_hmac = body['main_hmac']
            url = body['url']
            url = base64.b64decode(url).decode('utf-8')
            method = body['method']
            headers = body['headers']
            headers = base64.b64decode(headers).decode('utf-8')
            requestBody = body['requestBody']
            responseBody = body['responseBody']
            responseBody = base64.b64decode(responseBody).decode('utf-8')
            # headers
            lines = headers.split('\n')
            headers = {}
            for i in range(0, len(lines)):
                line = str(lines[i]).strip()
                if line == '': continue
                fields = line.split(':')
                if len(fields) != 2:
                    continue
                key = str(fields[0]).strip()
                value = str(fields[1]).strip()
                headers[key] = value

            # responseBody
            body = json.loads(responseBody)
            userid = body["data"]["userid"]
            red_id = body["data"]["red_id"]
            nickname = body["data"]["nickname"]
            desc = body["data"]["desc"]
            sessionid = body["data"]["sessionid"]
            bind_phone = body["data"]["bind_phone"]
            body = {
                'userid': userid,
                'red_id': red_id,
                'nickname': nickname,
                'desc': desc,
                'sessionid': sessionid,
                'bind_phone': bind_phone
            }
            now = datetime.datetime.now()
            create_time = now.strftime("%Y-%m-%d %H:%M:%S")
            update_time = now.strftime("%Y-%m-%d %H:%M:%S")
            account = {
                "index": 0,
                "main_hmac": main_hmac,
                "url": url,
                "body": body,
                "headers": headers,
                "create_time": create_time,
                "update_time": update_time
            }
            if len(self.accounts['accounts']) > 0:
                self.accounts['accounts'][self.index] = account
            self.account=account
            self.proxies = proxy.get_proxy()
            function.savejson2file(self.accounts, ACCOUNTS_FILE)

        except Exception as e:
            print("update_account error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def set_hmac(self,hmac):
        try:
            self.account['main_hmac'] = hmac
            deviceId = self.account["headers"]["x-legacy-did"]
            self.update_hmac(deviceId,hmac)
            self.accounts['accounts'][self.index] = self.account
            function.savejson2file(self.accounts, ACCOUNTS_FILE)
        except Exception as e:
            print("set_hmac error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_hmac(self,deviceId):
        try:
            #self.hmacs=function.jsonfromfile('hmacs.txt')
            for cell in self.hmacs['hmacs']:
                if deviceId==cell['deviceId']:
                    return cell['hmac']
            return HMAC

        except Exception as e:
            print("set_hmac error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def update_hmac(self,deviceId,hmac):
        try:
            for d in self.hmacs['hmacs']:
                if d['deviceId']==deviceId:
                    return
            cell={
                'deviceId':deviceId,
                'hmac':hmac
            }
            self.hmacs['hmacs'].append(cell)
            self.hmacs['count']=len(self.hmacs['hmacs'])
            function.savejson2file(self.hmacs,'hmacs.txt')
        except Exception as e:
            print("update_hmac error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #


    def replace_account(self,account_sid):
        try:
            print(account_sid['sid'])
            #self.account['body']['sessionid'] = account_sid['sid']
            self.account['headers']['x-legacy-sid'] = account_sid['sid']
            xy_common_params = self.account['headers']["xy-common-params"]
            xy_platform_info = self.account['headers']["xy-platform-info"]
            params = dict(urllib.parse.parse_qsl(xy_common_params))
            params["device_fingerprint"] = account_sid['device_fingerprint']
            params["device_fingerprint1"] = account_sid['device_fingerprint']
            params["deviceId"] = account_sid['deviceId']
            params["sid"] = account_sid['sid']
            self.account['headers']["xy-common-params"] = urllib.parse.urlencode(params)

            params = dict(urllib.parse.parse_qsl(xy_platform_info))
            params["deviceId"] = account_sid['deviceId']
            self.account['headers']["xy-platform-info"] = urllib.parse.urlencode(params)

            if 'main_hmac' in account_sid:
                self.account['main_hmac'] = account_sid['main_hmac']
            # print(account)
        except Exception as e:
            print("replace_account error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #


    def load_count(self):
        try:
            filename='data/'+self.sid+'.txt'
            if os.path.exists(filename):
                txt=function.loadfromfile(filename)
                self.use_count=int(txt)
            else:
                self.use_count=0
        except Exception as e:
            print("load_count error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def save_count(self,requestType):
        try:
            self.use_count += 1
            print(requestType+'次数：' + str(self.use_count))
            filename = 'data/' +requestType+ self.sid + '.txt'
            function.savetofile(filename, str(self.use_count))
            r=self.use_count % 100
            if r==0:
                 filename='data/'+self.sid+'.txt'
                 function.savetofile(filename, str(self.use_count))

            return self.use_count
        except Exception as e:
            print("save_count error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
            return -1
    def save_error(self,requestType,err_msg):
        try:
            error={
                'requestType':requestType,
                'user_count':self.use_count,
                'err_msg':err_msg,
                'update_time':function.timestr()
            }
            self.accounts['accounts'][self.index]['error']=error
            function.savejson2file(self.accounts,ACCOUNTS_FILE)
        except Exception as e:
            print("save_error error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #


    def update_sid(self,active):
        try:
            url=f'http://{self.sid_server}:{self.sid_port}/xhs/account?key=234181402307&index={self.sid_index}&sid={self.sid}&active={active}'
            res=requests.get(url,timeout=30)
            if res!=None:
                account=res.json()
                if 'headers' in account:
                    if 'x-legacy-sid' in account['headers']:
                        sid=account['headers']['x-legacy-sid']
                        self.account['headers']['x-legacy-sid'] = sid
                        xy_common_params = self.account['headers']["xy-common-params"]
                        params = dict(urllib.parse.parse_qsl(xy_common_params))
                        params["sid"] = sid
                        self.account['headers']["xy-common-params"] = urllib.parse.urlencode(params)
                        print('已更新sid='+sid)
                        self.accounts['accounts'][self.index] = self.account
                        self.sid = self.account["headers"]["x-legacy-sid"]
                        function.savejson2file(self.accounts, ACCOUNTS_FILE)
                        return sid
                else:
                    print('获取账号失败')

            return None

        except Exception as e:
            print("get_sid error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def update_sid_single(self,sid,host):
        try:
            self.account['headers']['Host'] = host
            self.account['headers']['x-legacy-sid'] = sid
            xy_common_params = self.account['headers']["xy-common-params"]
            params = dict(urllib.parse.parse_qsl(xy_common_params))
            params["sid"] = sid
            self.account['headers']["xy-common-params"] = urllib.parse.urlencode(params)
            self.accounts['accounts'][self.index] = self.account
            self.sid = self.account["headers"]["x-legacy-sid"]
            function.savejson2file(self.accounts, ACCOUNTS_FILE)
            print(f'已更新sid={sid};host={host}')
            return sid

        except Exception as e:
            print("update_sid_single error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
            return None

    def parse_ua(self,ua):
        try:
            version = ""
            platform = "ios"
            build = ""
            brand = ""
            # ua=ua.lower()
            if ua.find("Android") > 0:
                platform = "Android"
            fields = ua.split(" ")
            for field in fields:
                if field.startswith('Version/'):
                    version = field.split("/")[1]
                if field.startswith('Build/'):
                    build = field.split("/")[1]
                if field.startswith('Device/'):
                    brand = field.split("/")[1]
                    brand = brand.strip("()")
                    brand = brand.split(";")[0]
            info = {
                "platform": platform,
                "version": version,
                "build": build,
                "brand": brand
            }

            return info
        except Exception as e:
            print("parse_ua error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
            return None

    def get_version(self):
        try:
            xy_common_params = self.account['headers']["xy-common-params"]
            params = dict(urllib.parse.parse_qsl(xy_common_params))
            self.version=params['versionName']
            self.build=params['build']
            self.deviceinfo=self.parse_ua(self.account['headers']["User-Agent"])
            self.brand=self.deviceinfo['brand']
            if "Host" not in self.account['headers']:
                self.account['headers']["Host"]="edith.xiaohongshu.com"
            self.Host = self.account['headers']["Host"]
            PrintColor.red('index='+str(self.index)+';version='+self.version+';build='+self.build+';brand='+self.brand+';Host='+self.Host)
            return True

        except Exception as e:
            print("get_version error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
            return False

    def update_version(self,version,build):
        try:
            xy_common_params = self.account['headers']["xy-common-params"]
            params = dict(urllib.parse.parse_qsl(xy_common_params))
            params['versionName']=version
            params['build']=build
            self.account['headers']["xy-common-params"] = urllib.parse.urlencode(params)

            xy_common_info = self.account['headers']["xy-platform-info"]
            info  = dict(urllib.parse.parse_qsl(xy_common_info))
            info['build']=build
            self.account['headers']["xy-platform-info"]=urllib.parse.urlencode(info)

            ua=self.account['headers']['User-Agent']
            ua=ua.replace(self.version,version)
            ua = ua.replace(self.build, build)
            self.account['headers']["User-Agent"]=ua

            self.accounts['accounts'][self.index] = self.account
            self.sid = self.account["headers"]["x-legacy-sid"]
            function.savejson2file(self.accounts, ACCOUNTS_FILE)
            PrintColor.green(f'已更新：[{version}][{build}]')
            return True

        except Exception as e:
            print("update_version error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
            return False

    def switch_version(self):
        try:
            lines=function.loadfromfile('version.txt')
            lines=lines.split('\n')
            index=random.randint(0, len(lines)-1)
            line=lines[index]
            line = line.replace('\r', '')
            fields = line.split('----')
            version = fields[0]
            build = fields[1]
            while version==self.version:
                index = random.randint(0, len(lines) - 1)
                line = lines[index]
                line = line.replace('\r', '')
                fields = line.split('----')
                version = fields[0]
                build = fields[1]
            self.update_version(version,build)
            self.version=version
            self.build=build
            print('version='+self.version+';build='+self.build)
            return True

        except Exception as e:
            print("switch_version error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
            return False

    def switch(self):
        try:
            self.index+=1
            if self.index>=len(self.accounts['accounts']):
                self.index=0
            self.account=self.accounts['accounts'][self.index]

            self.get_version()
            return True

        except Exception as e:
            print("switch error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
            return False

    def moveToDead(self):
        try:
            if len(self.accounts['accounts']) > 1:
                old=self.index
                account=self.accounts['accounts'].pop(self.index)
                self.deads['accounts'].append(account)
                self.index = 0
                self.account=self.accounts['accounts'][0]
                self.accounts['index']=0
                self.accounts['count']=len(self.accounts['accounts'])
                self.deads['count']=len(self.deads['accounts'])
                function.savejson2file(self.accounts, ACCOUNTS_FILE)
                function.savejson2file(self.deads, DEAD_FILE)
                PrintColor.red(f'已移除：{old}')
        except Exception as e:
            print("moveToDead error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #


accounts=Accounts()
if __name__ == '__main__':
    try:
        print('errorinfo')
        data=function.loadfromfile('data.txt')
        accounts=Accounts()
        accounts.set_headers(data)
    except Exception as e:
        print("error:" + str(e))
        print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
        print(e.__traceback__.tb_lineno)  # 发生异常所在的行数