# -*- coding: UTF-8 -*-

import os
import sys

# 获取脚本自身所在的绝对路径
script_path = os.path.abspath(__file__)
# 获取脚本所在目录
script_dir = os.path.dirname(script_path)

# 关键：把工作目录切换到脚本所在目录
os.chdir(script_dir)

# 把当前目录加入环境变量（防止导包报错）
sys.path.insert(0, script_dir)

# 测试：打印当前工作目录
print("工作目录已切换为:", os.getcwd())
import socketserver
#from http.server import BaseHTTPRequestHandler, HTTPServer
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from os import system
import os
import sys
import time
import platform
import json
import socket
import function
from RequestData import requestData
from ErrorInfo import errorInfo
from Comment import comment
from Accounts import accounts
from Verify import verify
from PrintColor import PrintColor
from concurrent.futures import ThreadPoolExecutor
import traceback
config={}
# 全局状态变量
count = 0  # 请求计数器
last_request_time = time.time()  # 上次请求时间
busy_until = 0  # 服务器繁忙截止时间
COUNT_THRESHOLD = 100  # 计数阈值
BUSY_DURATION = 60  # 繁忙冷却时间(秒)
TIMEOUT_SECONDS = 10  # 10秒无请求清零计数器
INTERVAL_SECONDS=8   #请求间隔时间

MAX_WORKERS = 8  # 后台发送任务最大并发，防止线程爆炸
# 全局线程池，程序生命周期内复用
executor = ThreadPoolExecutor(max_workers=MAX_WORKERS)

class RequestHandler(BaseHTTPRequestHandler):
    # 关闭默认日志输出（可选）
    def log_message(self, format, *args):
        return

    def setup(self):
        BaseHTTPRequestHandler.setup(self)
        self.request.settimeout(30)  # 30秒没有处理完自动断开

    def do_GET(self):
        try:
            # 代理转发过来的真实ip
            xff = self.headers.get("X-Forwarded-For", "")
            client_ip= xff.split(",")[0].strip() if xff else self.client_address[0]
            client_port = self.client_address[1]
            print(f"客户端IP:{client_ip}, 端口:{client_port}")
            print(self.path)
            query = parse_qs(urlparse(self.path).query)
            if self.path.startswith("/app/switch"):
                self.send_body(200, '{"code":0,"msg":"重启"}')
                self.restart()
                return
            if self.path.startswith("/verify"):
                host = query.get('host', [''])[0]
                if len(host)>10:
                    verify.update_host(host)
                    self.send_body(200, '{"code":0,"msg":"更新成功"}')
                else:
                    self.send_body(200, '{"code":1,"msg":"host格式错误"}')
                return
            
            if self.busy():
                return


            if self.path.startswith("/app/user/info"):
                user_id = query.get('user_id', [''])[0]
                if (user_id == ''):
                    self.send_body(200, '{"code":1,"user_id":null,"msg":"user_id不能为空"}')
                    return

                res = requestData.get_user_info(user_id)
                #res = comment.get_user_info(user_id)
                self.send_res(self.path,res)
                return

            if self.path.startswith("/app/search?"):
                keyword = query.get('keyword', [''])[0]
                page = query.get('page', [''])[0]
                page_pos = query.get('page_pos', [''])[0]
                atype = query.get('type', [''])[0]
                sort = query.get('sort', [''])[0]
                filters = query.get('filters', [''])[0]
                print('page='+page)
                if (keyword == ''):
                    self.send_body(200, '{"code":1,"note_id":null,"msg":"keyword不能为空"}')
                    return
                res = requestData.get_search(keyword=keyword,page=page,page_pos=page_pos,atype=atype ,sort=sort ,filters=filters )
                self.send_res(self.path,res)
                return

            if self.path.startswith("/search?"):
                keyword = query.get('keyword', [''])[0]
                sort_type = query.get('sort_type', ['general'])[0]
                filter_note_type = query.get('filter_note_type', ['不限'])[0]
                filter_note_time = query.get('filter_note_time', ['不限'])[0]
                filter_note_range = query.get('filter_note_range', ['不限'])[0]
                page = query.get('page', ['1'])[0]

                if (keyword == ''):
                    self.send_body(200, '{"code":1,"note_id":null,"msg":"keyword不能为空"}')
                    return
                res = requestData.get_search_3(keyword=keyword,sort_type=sort_type,filter_note_type=filter_note_type, filter_note_time=filter_note_time,filter_note_range=filter_note_range, page=page )
                self.send_res(self.path,res)
                return

            if self.path.startswith("/search/products?"):
                keyword = query.get('keyword', [''])[0]
                sort = query.get('sort', [''])[0]
                scope = query.get('scope', [''])[0]
                service_guarantee = query.get('service_guarantee', [''])[0]
                page = query.get('page', ['1'])[0]

                if (keyword == ''):
                    self.send_body(200, '{"code":1,"note_id":null,"msg":"keyword不能为空"}')
                    return
                res = requestData.get_search_products(keyword=keyword,sort=sort,scope=scope, service_guarantee=service_guarantee, page=page )
                self.send_res(self.path,res)
                return

            if self.path.startswith("/app/feed"):
                note_id = query.get('note_id', [''])[0]
                if (note_id == ''):
                    self.send_body(200, '{"code":1,"note_id":null,"msg":"note_id不能为空"}')
                    return
                # body = '{"code":300023,"success":false,"msg":"需要升级应用才能查看此内容，请更新到最新版本","data":{}}'
                # self.send_body(200, body)
                # return
                res = requestData.get_feed(note_id)
                #res = comment.get_imagefeed(note_id)
                self.send_res(self.path, res)
                return

            if self.path.startswith("/app/imagefeed"):
                note_id = query.get('note_id', [''])[0]
                if (note_id == ''):
                    self.send_body(200, '{"code":1,"note_id":null,"msg":"note_id不能为空"}')
                    return

                res = requestData.get_imagefeed(note_id)
                #res = comment.get_feed(note_id)
                self.send_res(self.path, res)
                return

            if self.path.startswith("/app/videofeed"):
                note_id = query.get('note_id', [''])[0]
                if (note_id == ''):
                    self.send_body(200, '{"code":1,"note_id":null,"msg":"note_id不能为空"}')
                    return

                res = requestData.get_videofeed(note_id)
                self.send_res(self.path,res)
                return



            if self.path.startswith("/app/user/posted"):
                user_id = query.get('user_id', [''])[0]
                cursor = query.get('cursor', [''])[0]
                if (user_id == ''):
                    self.send_body(500, '{"code":1,"user_id":null,"msg":"user_id不能为空"}')
                    return
                if (len(user_id) != 24):
                    body={"code":1,"user_id":user_id,"msg":"user_id长度错误"}
                    body=json.dumps(body,ensure_ascii=False,separators=(',',':'))
                    self.send_body(500, body)
                    return
                if (len(cursor) != 24):
                    cursor=""
                res = requestData.get_user_posted(user_id,cursor)
                self.send_res(self.path,res)
                return



            if self.path.startswith("/app/user/me"):
                res = requestData.get_user_me()
                self.send_body(res.status_code, res.text)
                return

            if self.path.startswith("/app/comment"):
                note_id = query.get('note_id', [''])[0]
                start = query.get('start_id', [''])[0]
                sort_strategy = query.get('sort_strategy', [''])[0]
                if (note_id == ''):
                    self.send_body(200, '{"code":1,"note_id":null,"msg":"note_id不能为空"}')
                    return
                if accounts.source=="register":
                    #res = comment.get_comment_old(note_id, start, sort_strategy)
                    #res = comment.get_comment_old(note_id,'', '0', sort_strategy)
                    res = requestData.get_comment(note_id, start, sort_strategy)
                else:
                    res = requestData.get_comment(note_id,start,sort_strategy)
                self.send_res(self.path, res)
                return
            #comment_id
            if self.path.startswith("/app/sub_comment"):
                note_id = query.get('note_id', [''])[0]
                comment_id = query.get('comment_id', [''])[0]
                start = query.get('start_id', [''])[0]
                if (note_id == '' or comment_id==''):
                    self.send_body(200, '{"code":1,"note_id,comment_id":null,"msg":"note_id,comment_id不能为空"}')
                    return

                res = requestData.get_sub_comment(note_id,comment_id,start)
                self.send_res(self.path,res)
                #body='{"code":-100,"success":false,"msg":"登录已过期","data":{}}'
                #self.send_body(200,body)
                return


            if self.path.startswith("/app/search/recommend?"):
                keyword = query.get('keyword', [''])[0]
                if (keyword == ''):
                    self.send_body(200, '{"code":1,"keyword":null,"msg":"keyword不能为空"}')
                    return
                res = requestData.get_search_recommend(keyword)
                self.send_res(self.path,res)
                return

            if self.path.startswith("/app/topic?"):
                page_id = query.get('page_id', [''])[0]
                sort = query.get('sort', [''])[0]
                cursor = query.get('cursor', [''])[0]
                if (page_id == ''):
                    self.send_body(200, '{"code":1,"page_id":null,"msg":"page_id不能为空"}')
                    return
                res = requestData.get_topic(page_id,sort, cursor)
                self.send_res(self.path,res)
                return

            if self.path.startswith("/app/sku"):
                sku_id = query.get('sku_id', [''])[0]
                res=requestData.get_sku(sku_id)
                self.send_res(self.path,res)
                return



            if self.path.startswith("/app/shop"):
                seller_id = query.get('seller_id', [''])[0]
                res=requestData.get_shop(seller_id)
                self.send_res(self.path,res)
                return

            if self.path.startswith("/app/shop_new"):
                seller_id = query.get('seller_id', [''])[0]
                page = query.get('page', [''])[0]
                if page=='':
                    res=requestData.get_shop(seller_id)
                else:
                    res=requestData.get_shop2(seller_id,page)
                self.send_res(self.path,res)
                return


            if self.path.startswith("/app/account"):
                import Accounts
                port = query.get('port', [10072])[0]
                index = query.get('index', [0])[0]
                active = query.get('active', [1])[0]
                b=Accounts.accounts.get_account_from_tmp_server(port,index,active)
                body='{"code":0,"success":true,"result":1,"msg":"更换账号成功"}'
                errorInfo.clear_error()
                if not b:
                    body='{"code":1,"success":false,"result":0,"msg":"更换账号失败"}'
                self.send_body(200, body)

                return

            if self.path.startswith("/app/get/account"):
                import Accounts
                body=json.dumps(Accounts.accounts.account)
                self.send_body(200, body)
                return

            body = '{"code":500,"msg":"参数错误"}'
            status_code = 500
            self.send_body(status_code, body)
            return

        except socket.timeout:
            # 🔥 超时：自动返回超时信息
            print(f"请求超时：{self.path}")
            body = '{"code":1,"success":false,"result":0,"msg":"request timeout"}'
            self.send_body(504, body)

        except Exception as e:
            print('do_GET:error:', e)
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
            body = '{"code":1,"success":false,"result":0,"msg":"server error"}'
            self.send_body(500, body)



    def do_POST(self):
        try:
            print(f"收到请求：{self.path}")

            # 你自己的业务逻辑写这里
            query = parse_qs(urlparse(self.path).query)
            if self.path.startswith("/set/headers"):
                import Accounts
                data = self.rfile.read(int(self.headers['content-length']))
                data = data.decode('utf-8')
                function.savetofile('data.txt', data)
                Accounts.accounts.set_headers(data)
                if accounts.source == "register":
                    comment.update_device(False)
                self.send_body(200,  '{"code":0,"success":true,"result":0,"msg":"ok"}')
                errorInfo.clear_error()
                return

            if self.path.startswith("/backurl"):
                data = self.rfile.read(int(self.headers['content-length']))
                data = data.decode('utf-8')
                function.savetofile('data.txt', data)
                self.send_body(200, "ok")
                return

            if self.path.startswith("/update_account"):
                import Accounts
                data = self.rfile.read(int(self.headers['content-length']))
                data = data.decode('utf-8')
                fullpathname = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'body.txt')
                function.savetofile(fullpathname, data)
                Accounts.accounts.update_account(data)
                self.send_body(200, "ok")

                return
            if self.path.startswith("/check"):
                data = self.rfile.read(int(self.headers['content-length']))
                data = data.decode('utf-8')
                fullpathname = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'body.txt')
                function.savetofile('body.txt', data)
                res, hmac = requestData.get_me(data)
                if res == None:
                    body = '{"code":500,"msg":"参数错误"}'
                    self.send_body(500, body)
                    return
                if type(res) == str:
                    print(res)
                    self.send_body(500, res)
                    return
                self.send_body(res.status_code, res.text, hmac)
                return
            if self.path.startswith("/upload"):
                filename = query.get('filename', ['tmp.txt'])[0]
                data = self.rfile.read(int(self.headers['content-length']))
                data = data.decode('utf-8')
                fullpathname = os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)
                function.savetofile(fullpathname, data)
                print('保存：' + fullpathname + '成功！ok')
                body = '{"code":0,"success":true,"result":1,"msg":"保存成功"}'
                self.send_body(200, body)
                return

            body = '{"code":500,"msg":"参数错误"}'
            status_code = 500
            self.send_body(status_code, body)

        except socket.timeout:
            # 🔥 超时：自动返回超时信息
            print(f"请求超时：{self.path}")
            body = '{"code":1,"success":false,"result":0,"msg":"request timeout"}'
            self.send_body(504, body)

        except Exception as e:
            print(f"请求异常：{e}")
            body = '{"code":1,"success":false,"result":0,"msg":"server error"}'
            self.send_body(500, body)


    def send_body(self,statusCode=200,body="",hmac=None):
        try:
            self.send_response(statusCode)
            self.send_header('Content-type', 'application/json')
            self.send_header('charset', 'utf-8')
            self.send_header('Connection', 'close')  # 关键：避免长连接卡死
            if hmac!=None:
                self.send_header('Xy-Ter-Str', hmac)
            self.end_headers()
            # 安全写入，防止浏览器断开导致崩溃
            if not self.wfile.closed:
                self.wfile.write(bytes(body, "utf-8"))
                self.wfile.flush()
        except Exception as e:
            print('send:error:', e)
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数

    def send_res(self,url,res):
        global count
        global INTERVAL_SECONDS
        try:
            if res == None:
                body = '{"code":500,"msg":"系统错误"}'
                status_code = 500
                self.send_body(status_code, body)
                self.restart()
            else:
                if type(res) == str:
                    self.send_body(200, res)
                else:
                    text=res.text
                    if text.find('访问频繁') >= 0:
                        count=count+COUNT_THRESHOLD
                    self.send_body(res.status_code, text)
                    if config['source']=='register':
                        if len(text)>200:
                            INTERVAL_SECONDS = 8
                        else:
                            if res.text.find('请登录账号') > 0 or res.text.find('账号异常') > 0 or res.text.find(
                                '访问次数已达上限') > 0 or res.text.find('设备异常') > 0 or res.text.find(
                                '服务异常') > 0 or res.text.find('访问频繁') > 0 or res.text.find(
                                '当前账号存在异常') > 0 or res.text.find('登录已过期') > 0 or res.text.find(
                                '检测到账号异常') > 0 or res.text.find('Account exception') > 0:
                                INTERVAL_SECONDS = 30
                            else:
                                INTERVAL_SECONDS = 8
            PrintColor.red(f'INTERVAL_SECONDS={INTERVAL_SECONDS}')
            #errorInfo.set_error(url, res=res)
            task_payload = {
                "url": url,
                "res": res
            }
            # 提交任务到线程池，立刻返回，不阻塞http请求
            executor.submit(set_error_task, task_payload)
        except Exception as e:
            print('send_res:', e)
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数



    def restart(self,sec=3):
        try:
            print('程序重启...')
            time.sleep(sec)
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

    def busy(self):
        try:
            """处理所有GET请求"""
            global count, last_request_time, busy_until

            current_time = time.time()
            print(function.timestr())
            # 1. 判断服务器是否在繁忙冷却期
            if current_time < busy_until:
                # 冷却期内：直接返回服务器忙
                body = '{"code": 2, "msg": "服务器忙"}'
                self.send_body(500,body)
                print('冷却期内：直接返回服务器忙')
                return True

            # 2. 冷却期已结束：重置状态，恢复正常
            if busy_until != 0 and current_time >= busy_until:
                count = 0
                busy_until = 0
                last_request_time = current_time

            # 3. 处理计数器：10秒无请求清零，有请求+1
            if current_time - last_request_time > TIMEOUT_SECONDS:
                # 超时：计数器归零
                count = 0
            #
            if current_time - last_request_time < INTERVAL_SECONDS:
                #请求太快，直接返回服务器忙
                body = '{"code": 2, "msg": "服务器忙"}'
                self.send_body(500,body)
                print(f'请求太快，小于{INTERVAL_SECONDS}秒：直接返回服务器忙')
                return True
            # 无论是否清零，本次请求都让计数器+1
            count += 1
            # 更新最后请求时间
            last_request_time = current_time

            # 4. 判断是否触发繁忙阈值
            if count >= COUNT_THRESHOLD:
                # 达到阈值：进入60秒繁忙期
                busy_until = current_time + BUSY_DURATION
                body = '{"code": 2, "msg": "服务器忙"}'
                print('触发繁忙阈值')
                self.send_body(500,body)
                return True
            else:
                # 正常状态：返回早上好

                return False
        except Exception as e:
            print('busy:', e)
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数




def get_port(port):
    try:
        # 获取当前脚本的完整路径
        current_file_path = os.path.abspath(__file__)
        # 获取当前脚本所在目录的完整路径
        current_dir_path = os.path.dirname(current_file_path)
        # 提取目录名称（仅最后一级目录名）
        current_dir_name = os.path.basename(current_dir_path)
        if current_dir_name.isdigit():
            port=int(current_dir_name)

        print("当前脚本完整路径:", current_file_path)
        print("当前目录完整路径:", current_dir_path)
        print("当前目录名称:", current_dir_name)
        return port
    except Exception as e:
        print('get_port:', e)
        print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
        print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
        return 10001

def update_config(port,config):
    try:
        init_port=config['port']
        if init_port==10000:
            config['port']=port
        init_server_index=config['device_server']['index']
        if init_server_index==0:
            str_index=str(port)
            str_index=str_index[2:]
            index=int(str_index)
            config['device_server']['index']=index
            config['sid_server']['index'] = index
        fullpathname = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'config.txt')
        function.savejson2file(config,fullpathname)
    except Exception as e:
        print('update_server_index:', e)
        print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
        print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
        return 10001

def set_error_task(payload: dict):
    """
    你的耗时发送任务，在这里写发http、tcp、上报等逻辑
    自带异常捕获
    """
    try:
        errorInfo.set_error(url=payload['url'],res=payload['res'])
        print(f"[任务成功:set_error_task] ")
        return True
    except Exception as e:
        print(f"[任务失败] 异常：{e}")
        traceback.print_exc()
        return False


if __name__ == '__main__':
    try:
        osname=platform.platform()
        print(osname)
        print(sys.getdefaultencoding())
        print(sys.stdout.encoding)
        os.makedirs("data", exist_ok=True)
        fullpathname = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'config.txt')
        with open(fullpathname, 'r', encoding='utf-8') as f:
            config=json.load(f)
        host=config["host"]
        host = '0.0.0.0'  # 允许外部访问
        port=int(config["port"])
        port=get_port(port)
        update_config(port,config)
        verify.port=port
        accounts.device_index=config['device_server']['index']
        accounts.sid_index = config['sid_server']['index']
        errorInfo.source=config["source"]
        errorInfo.countType=config["countType"]

        if accounts.source == "active":
            accounts.get_account(1)
        # if accounts.source=="register":
        #     comment.update_device(True)
        #     INTERVAL_SECONDS = 20  # 请求间隔时间
        if osname.lower().find('windows')>=0:
            system("title "+str(port))
        print(f"v1.0规则：10秒无请求count清零，≥{COUNT_THRESHOLD}次请求繁忙{BUSY_DURATION}秒")

        # 端口复用，防止重启报错端口被占用
        ThreadingHTTPServer.allow_reuse_address = True
        ThreadingHTTPServer.allow_reuse_port = True

        with ThreadingHTTPServer((host, port), RequestHandler) as server:
            print(f"✅ 服务已启动：http://127.0.0.1:{port}")
            print(f"⏱  请求超时时间：30秒")
            server.serve_forever()
    except KeyboardInterrupt:
        print("\n收到停止信号，正在关闭服务...")
        server.shutdown()
        executor.shutdown(wait=True)  # 等待正在执行的任务跑完再退出
        print("服务已完全退出")
    except Exception as e:
        print("error:"+str(e))
        print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
        print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
