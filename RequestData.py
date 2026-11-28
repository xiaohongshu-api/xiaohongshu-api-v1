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
import requests
from requests.adapters import HTTPAdapter, Retry
import json
import urllib
import urllib.parse
import function
import shield
import httpx
import random
import time
import datetime
import parameters
import Accounts
from XRayTraceID import xray
from Proxies import proxy
from Verify import verify
from xhs_mini_crypto import generate_all_headers
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse
#import base64
#from RegisterSid import registerSid
class RequestData():
    def __init__(self):
        try:
            self.request_error = 0
            self.client=None
            self.init_client()
            self.proxies=proxy.get_proxy(-1)
        except Exception as e:
            print("__init__:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数

    def get_new_header_sid(self,header, hmac, url, data, sid):
        try:
            ##取参数
            xy_common_params = header["xy-common-params"]
            xy_platform_info = header["xy-platform-info"]
            xy_direction = ""
            if "xy-direction" in header:
                xy_direction = header["xy-direction"]
            ##解析参数
            params = dict(urllib.parse.parse_qsl(xy_common_params))

            deviceId = params["deviceId"]
            build = params["build"]

            shield.GlobalData.build_id = build
            shield.GlobalData.hmac = hmac
            shield.GlobalData.device_id = deviceId
            ##生成新的header
            ##url = "https://edith.xiaohongshu.com/api/sns/v3/user/me?profile_page_head_exp=1&first_show=1&fill_info_guide_exp=0"
            url_dict = urllib.parse.urlparse(url)
            if url_dict.query == '':
                path = url_dict.path
            else:
                path = url_dict.path + "?" + url_dict.query
            path_param = url_dict.path + url_dict.query
            new_url = url
            new_header = header.copy()
            params["t"] = str(int(time.time() * 1000))
            if sid != None:
                params["sid"] = sid
            new_xy_common_params = urllib.parse.urlencode(params)
            new_header["path"] = path
            # new_header["Host"] = url_dict.netloc.split(':')[0]
            if "Host" in new_header:
                host_headers = new_header["Host"]
                host_url = url_dict.netloc.split(':')[0]
                if host_url != host_headers:
                    if host_url.startswith("edith"):
                        new_url = new_url.replace(host_url, host_headers)
                    else:
                        if host_url=='search.rnote.com':
                            new_header["Host"] = host_url
                        if host_url=='so.rnote.com':
                            new_header["Host"] = host_url
                        if host_url=='so.xiaohongshu.com':
                            new_header["Host"] = host_url

                # if url.find('/search/user')>=0:
                #      new_header["Host"] = 'www.xiaohongshu.com'

            new_header["xy-common-params"] = new_xy_common_params
            # new_header["x-b3-traceid"] = shield.get_x_b3_tracid()#
            new_header["X-B3-TraceId"] = shield.get_x_b3_tracid()
            new_header["x-xray-traceid"] = xray.get_xray()
            if sid != None:
                new_header["x-legacy-sid"] = sid
            scene = ''
            if 'xy-scene' in new_header:
                scene = new_header["xy-scene"]
            text = path_param + new_xy_common_params + xy_direction + xy_platform_info + scene + data
            new_header["shield"] = shield.shield2(text)
            method = 'GET'
            if data != '':
                method = 'POST'
            new_header["method"] = method
            if '8950809'=='8950809':
                new_header.update(self.get_mini(
                    method=method,
                    url=url,
                    body=bytes(data, 'utf-8')
                ))
                print(f'已更新mua:{Accounts.accounts.build}')

            return new_url, new_header

        except Exception as e:
            print("get_new_header error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
            if str(e) == "Incorrect padding":
                Accounts.accounts.get_account(2)
                function.restart()
            return None

    def request_xhs_data(self,url, data="", sid=None, headers=None):
        try:
            # error=errorInfo.get_error(url)
            # if error!=None:
            #     return error
            self.request_error=0
            if headers == None:
                hmac=''
                headers = Accounts.accounts.account["headers"]
                if "main_hmac" in Accounts.accounts.account:
                    hmac = Accounts.accounts.account["main_hmac"]
                if "hmac" in Accounts.accounts.account:
                    hmac = Accounts.accounts.account["hmac"]
                if "main_hmac" in headers:
                    hmac = headers.pop("main_hmac")
                if hmac=='':
                    hmac = "RWGZzaUzs2TEYN0k4Acgd448MmaN6BrXrQxPamo7JshjIdIgYkWR5aElD3+wiNgh0K8ZgUhn8MtT6e4isb/sY3tlevC5L+NHM4NROAnALu9jeKQegM+qfbrMEESVyOhF"

            new_url, new_headers = self.get_new_header_sid(headers, hmac, url, data, sid)
            if new_headers == None:
                return None

            function.savejson2file(new_headers, "new_headers.txt")
            print(Accounts.accounts.account["headers"]["x-legacy-sid"])
            print(Accounts.accounts.account["headers"]["x-legacy-did"])
            print(new_url)
            res = self.request_safe(url=new_url, headers=new_headers, data=data)
            if res != None:
                print(res.status_code)
                print(res.headers)
                headers_dict = dict(res.headers)
                function.savejson2file(headers_dict,'headers_response.txt')
                m = len(res.text)
                if m > 200:
                    print(len(res.text))
                    function.savetofile('body.txt', res.text)
                else:
                    self.init_client()
                    print(res.text)

                if res.status_code == 406:
                    hmac = res.headers["Xy-Ter-Str"]
                    Accounts.accounts.set_hmac(hmac)
                    print(hmac)

            #print(function.timestr())
            return res
        except Exception as e:
            print("request_xhs_data error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
            return None

    def init_client(self):
        try:
            proxies=proxy.get_proxy_httpx(-1)
            print(proxies)
            self.client=httpx.Client( http2=True, verify=False, timeout=30,proxies=proxies)
            return True
        except Exception as e:
            self.client = httpx.Client(http2=True, verify=False, timeout=30)
            print("init_client error:", e)
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
            return False

    def request_safe(self,url, headers, data=None):
        try:
            if data == None or data=="":
                res = self.client.get(url=url,headers=headers,timeout=60)
            else:
                res = self.client.post(url=url, headers=headers, data=data.encode('utf-8'),timeout=60)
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

    def request_safe2(self,url, headers, data=None):
        try:
            if data == None or data=="":
                res=requests.get(url=url,headers=headers,timeout=30,proxies=self.proxies)
            else:
                res = requests.post(url=url, headers=headers, data=data.encode('utf-8'),timeout=30)
            res.encoding = "utf-8"
            self.request_error = 0
            return res

        except Exception as e:
            print("request_safe2 error:", e)
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #
            self.request_error += 1
            if self.request_error < 3:
                time.sleep(1)
                self.proxies=proxy.get_proxy(-1)
                return self.request_safe2(url=url, headers=headers, data=data)
            return None

    def get_me(self,headers):
        try:
            url = f'https://edith.rnote.com/api/sns/v3/user/me?profile_page_head_exp=1&first_show=0&fill_info_guide_exp=0'
            print(url)
            hmac = None
            headers = json.loads(headers)
            if "main_hmac" in headers:
                hmac = headers["main_hmac"]
            res = self.request_xhs_data(url=url, data="", headers=headers)
            if res != None:
                if res.status_code == 406:
                    hmac = res.headers['Xy-Ter-Str']
                    headers["main_hmac"] = hmac
                    print(headers)
                    time.sleep(1)
                    res = self.request_xhs_data(url=url, data="", headers=headers)

            return res, hmac
        except Exception as e:
            print("get_me error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_search_2(self, keyword):
        try:
            print('1')
            #url = "https://so.xiaohongshu.com/api/sns/v10/search/notes"
            url='https://so.rnote.com/api/sns/v10/search/notes?keyword=%E5%90%83%E6%BC%82%E4%BA%AE%E9%A5%AD%E6%8B%8D%E7%85%A7%E7%9A%84%E5%A7%BF%E5%8A%BF&filters=%5B%5D&sort=&page=1&page_size=20&source=explore_feed&search_id=2h0znynchkqxe2r8yjvgg&session_id=2h0zny4zrv3gmdfyb3aps&api_extra=&page_pos=0&pin_note_id=&allow_rewrite=1&geo=eyJsYXRpdHVkZSI6MS40ODU3OTAsImxvbmdpdHVkZSI6MTA0LjQxNzEwN30%3D%0A&loaded_ad=&query_extra_info=&rec_extra_params=&preview_ad=&scene=trending_new&is_optimize=0&location_permission=1&is_out_of_china=0&device_level=3&refresh_type=0&in_map_card_exp=0&search_tab=&recommend_info_extra=&api_merge_ab_flag=0&load_type=first_load&request_trigger_from=pre_request&note_ids=&exp_infos=%7B%22andr_dqa_stable_entrance_switch%22%3A2%2C%22andr_search_api_preload_enable%22%3A0%2C%22andr_search_api_preload_video_enable%22%3A0%2C%22Andr_note_pre_load_enable%22%3A1%7D&ext_params=%7B%22half_screen_container%22%3Afalse%2C%22is_first_frame%22%3Atrue%2C%22is_cut%22%3A0%2C%22show_single_col%22%3Afalse%7D&feed_oaid=&known_signal=%7B%22device_size%22%3A%7B%22width%22%3A720%2C%22height%22%3A1280%7D%2C%22device_info_type%22%3A320%2C%22device_level%22%3A4%2C%22device_model%22%3A%22X6837%22%2C%22nqe_level%22%3A6%2C%22brightness%22%3A16%2C%22battery%22%3A52%2C%22volume%22%3A0.33%7D&ai_mode=0'
            #url=f'https://so.rnote.com/api/sns/v10/search/notes?keyword=吃漂亮饭拍照的姿势&filters=[]&sort=&page=1&page_size=20&source=explore_feed&search_id=2h0znynchkqxe2r8yjvgg&session_id=2h0zny4zrv3gmdfyb3aps&api_extra=&page_pos=0&pin_note_id=&allow_rewrite=1&geo=eyJsYXRpdHVkZSI6MS40ODU3OTAsImxvbmdpdHVkZSI6MTA0LjQxNzEwN30=&loaded_ad=&query_extra_info=&rec_extra_params=&preview_ad=&scene=trending_new&is_optimize=0&location_permission=1&is_out_of_china=0&device_level=3&refresh_type=0&in_map_card_exp=0&search_tab=&recommend_info_extra=&api_merge_ab_flag=0&load_type=first_load&request_trigger_from=pre_request&note_ids=&exp_infos={"andr_dqa_stable_entrance_switch":2,"andr_search_api_preload_enable":0,"andr_search_api_preload_video_enable":0,"Andr_note_pre_load_enable":1}&ext_params={"half_screen_container":false,"is_first_frame":true,"is_cut":0,"show_single_col":false}&feed_oaid=&known_signal={"device_size":{"width":720,"height":1280},"device_info_type":320,"device_level":4,"device_model":"X6837","nqe_level":6,"brightness":16,"battery":52,"volume":0.33}&ai_mode=0'

            res = self.request_xhs_data(url=url)
            print(res.text)
        except Exception as e:
            print("get_search_2 error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_search_3(self,keyword,sort_type='general',filter_note_type='不限', filter_note_time='不限',filter_note_range='不限', page='1'):
        try:
            #keyword = urllib.parse.quote(keyword)
            if sort_type=='general' and filter_note_type=='不限' and filter_note_time=='不限' and filter_note_range=='不限':
                filters=[]
            else:
                filters = [{"tags": [sort_type], "type": "sort_type"}, {"tags": [filter_note_type], "type": "filter_note_type"},
                           {"tags": [filter_note_time], "type": "filter_note_time"},
                           {"tags": [filter_note_range], "type": "filter_note_range"}, {"tags": ["最新"], "type": "filter_hot"}]
            #filters_uri = urllib.parse.quote(filters)
            page=int(page)
            page_pos=(page-1)*20
            search_id = parameters.search_id()
            session_id = parameters.get_sessionId()


            params = {
                "keyword": keyword,
                "filters":filters,
                "sort": "",
                "page": page,
                "page_size": 20,
                "source": "explore_feed",
                "search_id": search_id,# "2gwlr2gu7ohk02pldh81s@2gwlr8hovcbsc367cofeo",
                "session_id": session_id,# "2gwlqx3wi0nwjvf03ckxs",
                "api_extra": "",
                "page_pos": page_pos,
                "ext_params": {
                    "half_screen_container": False,
                    "is_first_frame": False,
                    "is_cut": 0,
                    "show_single_col": False,
                    "is_dots": True
                },
                "pin_note_id": "",
                "allow_rewrite": 1,
                "geo": "",
                "loaded_ad": "",
                "query_extra_info": "",
                "rec_extra_params": "",
                "scene": "filter_options",
                "is_optimize": 0,
                "location_permission": 0,
                "device_level": 4,
                "refresh_type": 0,
                "exp_infos": {
                    "andr_dqa_stable_entrance_switch": 2,
                    "andr_search_api_preload_enable": 1,
                    "andr_search_api_preload_video_enable": 1,
                    "Andr_note_pre_load_enable": 0
                },
                "feed_oaid": "529ffdaf04fa28db",
                "known_signal": {
                    "device_size": {
                        "width": 1080,
                        "height": 2248
                    },
                    "device_info_type": 320,
                    "device_level": 2,
                    "device_model": "MI 5",
                    "nqe_level": 6,
                    "brightness": 5,
                    "battery": 51,
                    "volume": 0
                },
                "ai_mode": 0,
                "search_tab": "",
                "preview_ad": "",
                "note_ids": "",
                "is_out_of_china": 0,
                "request_trigger_from": "tag_search",
                "last_select_filter_from": "tag_search",
                "conversation_list": {
                    "id": "45f9f017c1204dba9dfe11c94e620458",
                    "turns": [
                        {
                            "index": 1,
                            "query": keyword,
                            "searchId": search_id,
                            "pageType": "1",
                            "conversationId": "",
                            "answerId": "",
                            "scene": "history",
                            "fromAsr": "",
                            "messageId": ""
                        }
                    ]
                }
            }
            params['filters']=json.dumps(filters,ensure_ascii=False)
            params['ext_params'] = json.dumps(params['ext_params'],ensure_ascii=False)
            params['exp_infos'] = json.dumps(params['exp_infos'],ensure_ascii=False)
            params['known_signal'] = json.dumps(params['known_signal'],ensure_ascii=False)
            params['conversation_list'] = json.dumps(params['conversation_list'],ensure_ascii=False)

            query_str = urllib.parse.urlencode(params)
            domain = 'so.rnote.com'
            url = f'https://{domain}?{query_str}'
            #print(url)
            raw_url = "https://so.rnote.com/api/sns/v10/search/notes?keyword=%E4%B8%8A%E6%B5%B7%E6%97%85%E6%B8%B8%E5%85%A8%E6%94%BB%E7%95%A5&filters=%5B%7B%22tags%22%3A%5B%22general%22%5D%2C%22type%22%3A%22sort_type%22%7D%2C%7B%22tags%22%3A%5B%22%E4%B8%8D%E9%99%90%22%5D%2C%22type%22%3A%22filter_note_type%22%7D%2C%7B%22tags%22%3A%5B%22%E4%B8%8D%E9%99%90%22%5D%2C%22type%22%3A%22filter_note_time%22%7D%2C%7B%22tags%22%3A%5B%22%E4%B8%8D%E9%99%90%22%5D%2C%22type%22%3A%22filter_note_range%22%7D%2C%7B%22tags%22%3A%5B%22%E6%9C%80%E6%96%B0%22%5D%2C%22type%22%3A%22filter_hot%22%7D%5D&sort=&page=1&page_size=20&source=explore_feed&search_id=2gwlr2gu7ohk02pldh81s%402gwlr8hovcbsc367cofeo&session_id=2gwlqx3wi0nwjvf03ckxs&api_extra=&page_pos=0&ext_params=%7B%22half_screen_container%22%3Afalse%2C%22is_first_frame%22%3Afalse%2C%22is_cut%22%3A0%2C%22show_single_col%22%3Afalse%2C%22is_dots%22%3Atrue%7D&pin_note_id=&allow_rewrite=1&geo=&loaded_ad=&query_extra_info=&rec_extra_params=&scene=filter_options&is_optimize=0&location_permission=0&device_level=4&refresh_type=0&exp_infos=%7B%22andr_dqa_stable_entrance_switch%22%3A2%2C%22andr_search_api_preload_enable%22%3A1%2C%22andr_search_api_preload_video_enable%22%3A1%2C%22Andr_note_pre_load_enable%22%3A0%7D&feed_oaid=529ffdaf04fa28db&known_signal=%7B%22device_size%22%3A%7B%22width%22%3A1080%2C%22height%22%3A2248%7D%2C%22device_info_type%22%3A320%2C%22device_level%22%3A2%2C%22device_model%22%3A%22MI%205%22%2C%22nqe_level%22%3A6%2C%22brightness%22%3A5%2C%22battery%22%3A51%2C%22volume%22%3A0.0%7D&ai_mode=0&search_tab=&preview_ad=&note_ids=&is_out_of_china=0&request_trigger_from=tag_search&last_select_filter_from=tag_search&conversation_list=%7B%22id%22%3A%2245f9f017c1204dba9dfe11c94e620458%22%2C%22turns%22%3A%5B%7B%22index%22%3A1%2C%22query%22%3A%22%E4%B8%8A%E6%B5%B7%E6%97%85%E6%B8%B8%E5%85%A8%E6%94%BB%E7%95%A5%22%2C%22searchId%22%3A%222gwlr2gu7ohk02pldh81s%22%2C%22pageType%22%3A%221%22%2C%22conversationId%22%3A%22%22%2C%22answerId%22%3A%22%22%2C%22scene%22%3A%22history%22%2C%22fromAsr%22%3A%22%22%2C%22messageId%22%3A%22%22%7D%5D%7D"
            # 1. 解析URL
            parsed = urlparse(raw_url)
            query_raw = parse_qs(parsed.query)
            # 把列表值转为单个字符串
            query = {k: v[0] for k, v in query_raw.items()}
            # 2. 将json字符串转成python对象（重点）
            #query["filters"] = json.loads(query["filters"])
            #query["ext_params"] = json.loads(query["ext_params"])
            #query["known_signal"] = json.loads(query["known_signal"])
            #query["exp_infos"] = json.loads(query["exp_infos"])
            query["conversation_list"] = json.loads(query["conversation_list"])
            # 3. 改完之后，把对象转回json字符串，用于url编码
            query["keyword"] = keyword
            query["page"] = page
            query["search_id"] = search_id
            query["session_id"] = session_id
            query["page_pos"] = page_pos
            query["conversation_list"]['turns'][0]['query'] = keyword
            query["conversation_list"]['turns'][0]['searchId'] = search_id

            query["filters"] = json.dumps(filters,ensure_ascii=False)
            #query["ext_params"] = json.dumps(query["ext_params"])
            #query["known_signal"] = json.dumps(query["known_signal"])
            #query["exp_infos"] = json.dumps(query["exp_infos"])
            query["conversation_list"] = json.dumps(query["conversation_list"],ensure_ascii=False)

            # 4. 拼接新URL
            new_query_str = urlencode(query)
            new_url = urlunparse((
                parsed.scheme,
                parsed.netloc,
                parsed.path,
                parsed.params,
                new_query_str,
                parsed.fragment
            ))
            print(new_url)
            res = self.request_xhs_data(url=new_url)
            return res
        except Exception as e:
            print("get_search_3 error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_search(self,keyword, page, page_pos, atype, sort, filters):
        try:
            keyword = urllib.parse.quote(keyword)
            if page == '':
                page = 1
            page = int(page)
            if page_pos == '':
                page_pos = (page - 1) * 20
            if sort == '':
                sort = ''
            filters_uri = '%5B%5D'
            # if filters == 'video':
            #     filters_uri = '[{"tags":["视频笔记"],"type":"filter_note_type"}]'
            #     filters_uri = urllib.parse.quote(filters_uri)
            # if filters == 'image':
            #     filters_uri = '[{"tags":["普通笔记"],"type":"filter_note_type"}]'
            #     filters_uri = urllib.parse.quote(filters_uri)
            # if sort == 'time_descending':
            #     filters_uri = '[{"type":"filter_hot","tags":["最新"]}]'
            #     filters_uri = urllib.parse.quote(filters_uri)
            # if sort == 'popularity_descending':
            #     filters_uri = '[{"type":"filter_hot","tags":["最热"]}]'
            #     filters_uri = urllib.parse.quote(filters_uri)
            filters_data=''
            if filters == 'video':
                filters_data = '{"tags":["视频笔记"],"type":"filter_note_type"}'
            if filters == 'image':
                filters_data = '{"tags":["普通笔记"],"type":"filter_note_type"}'
            sort_data=''
            if sort == 'time_descending':
                sort_data = '{"type":"filter_hot","tags":["最新"]}'
            if sort == 'popularity_descending':
                sort_data = '{"type":"filter_hot","tags":["最热"]}'
            if filters_data!='':
                filters_uri=filters_data
            if sort_data!='':
                if filters_data != '':
                    filters_uri=filters_uri+','+sort_data
                else:
                    filters_uri=sort_data
            if filters_uri!='%5B%5D':
                filters_uri='['+filters_uri+']'
                print(filters_uri)
                filters_uri = urllib.parse.quote(filters_uri)
            search_id = parameters.get_sessionId()
            session_id = parameters.get_sessionId()
            # geo = parameters.get_geo('{"latitude":20.982105,"longitude":111.313309}')
            geo = ''
            domain = 'so.rnote.com'
            if page == 1:
                loaded_ad = ''
            else:
                loaded_ad = '%7B%22ads_id_list%22%3A%5B%22109239251%22%2C%22855525265%22%2C%22905505898%22%5D%7D'
            if atype == None or atype == 'note' or atype == '':
                # path = f'/api/sns/v10/search/notes?keyword={keyword}&filters={filters_uri}&sort={sort}&page={page}&page_size=20&source=explore_feed&search_id={search_id}&session_id={session_id}&api_extra=&page_pos={page_pos}&pin_note_id=&allow_rewrite=1&geo={geo}&word_request_id=&clicked_card='
                path = f'/api/sns/v10/search/notes?keyword={keyword}&filters={filters_uri}&sort{sort}=&page={page}&page_size=20&source=explore_feed&search_id={search_id}&session_id={session_id}&api_extra=&page_pos={page_pos}&pin_note_id=&allow_rewrite=1&geo=&loaded_ad={loaded_ad}&query_extra_info=&rec_extra_params=&preview_ad=&scene=&is_optimize=0&location_permission=0&device_level=2'
            if atype == 'user':
                domain = 'www.xiaohongshu.com'
                path = f'/api/sns/v3/search/user?keyword={keyword}&page={page}&page_size=20&search_id={search_id}'
            if atype == 'products':
                domain = 'www.xiaohongshu.com'
                path = f'/api/store/ps/products/v3?keyword=${keyword}&filters=&page={page}&size=20&sort=&source=explore_feed&search_id={search_id}&page_pos={page_pos}&store_id=&geo={geo}'

            # url = f"https://edith.xiaohongshu.com/api/sns/v10/search/notes?keyword={keyword}&filters=%5B%5D&sort=&page=1&page_size=20&source=explore_feed&search_id=2dp7qfbhnph25zckdmsqo&session_id=2dp7qdow1ua1f4kzn0tfk&api_extra=&page_pos=0&pin_note_id=&allow_rewrite=1&geo=&loaded_ad=&query_extra_info=&rec_extra_params=&preview_ad=&scene=confirm&is_optimize=0&location_permission=0&device_level=3"
            # url=f"https://edith.xiaohongshu.com/api/sns/v10/search/notes?keyword={keyword}F&filters={filters}&sort={sort}&page={sort}&page_size=20&source=explore_feed&search_id=2e7q2bsqor94l5rzlagow&session_id=2e7q2bes32nidv4z7ri80&api_extra=&page_pos=0&pin_note_id=&allow_rewrite=1&geo=&word_request_id=&loaded_ad=&query_extra_info=&rec_extra_params=&preview_ad=&scene=trending_new&is_optimize=10&device_level=3"
            url = f'https://{domain}{path}'

            # 10048 session.1735392685038771905335  10049  session.1735392302211349999008  10059 session.1735392031302774763482
            # sid = "session.1735392031302774763482"
            res = self.request_xhs_data(url=url)
            return res
        except Exception as e:
            print("get_search error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_search_products(self,keyword,sort='', scope='',service_guarantee='', page='1'):
        try:
            #keyword = urllib.parse.quote(keyword)
            filters = []
            if scope!='':
                scope_item = {"tags": [scope], "type": "scope"}
                filters.append(scope_item)
            if service_guarantee!='':
                items=service_guarantee.split(',')
                service_item={"tags":items,"type":"service_guarantee"}
                filters.append(service_item)
            if filters==[]:
                filters=''
            else:
                filters=json.dumps(filters,ensure_ascii=False)
            page=int(page)
            page_pos=(page-1)*20

            params = {
                "keyword": keyword,
                "filters": filters,
                "page": page,
                "size": 20,
                "sort": sort,
                "source": "explore_feed",
                "search_id": parameters.get_search_id(),
                "page_pos": page_pos,
                "store_id": "",
                "geo": "",
                "sku_list": "",
                "note_list": "",
                "allow_rewrite": True,
                "extra_info": {
                    "filter_revision": True,
                    "onebox_seller_id": None
                }
            }
            params["extra_info"]=json.dumps(params["extra_info"])
            query_str = urllib.parse.urlencode(params)
            domain = 'search.rnote.com'
            path='/api/search/fls/products/v5'
            url = f'https://{domain}{path}?{query_str}'
            print(url)
            res = self.request_xhs_data(url=url)
            return res
        except Exception as e:
            print("get_search_products error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_feed(self,note_id):
        try:
            url = f'https://edith.rnote.com/api/sns/v1/note/feed?note_id={note_id}&page=1&has_ads_tag=false&num=5&fetch_mode=1&source=explore&ads_track_id=dssm_hf_search_rec_help_pool%402e7t8sllv2l913yxwz97f&from_rec_local=false'
            print(url)
            res = self.request_xhs_data(url=url)
            return res
        except Exception as e:
            print("get_feed error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_imagefeed(self,note_id):
        try:
            #url = f'https://edith.xiaohongshu.com/api/sns/v1/note/imagefeed?ads_track_id=dssmzerodefault_recall_base_new_user_test_7day%402eog387m5rsux4nuxb8bg&extra_params=%7B%22screen_height%22%3A667%2C%22is_out_of_china%22%3A0%2C%22screen_width%22%3A375%7D&fetch_mode=1&from_rec_local=0&has_ads_tag=0&note_id={note_id}&source=explore_feed%26homefeed_recommend&source_note_id={note_id}'
            url = f'https://edith.rnote.com/api/sns/v1/note/imagefeed?note_id={note_id}&page=1&has_ads_tag=false&num=5&fetch_mode=1&source=&source_scene=&ads_track_id=&ads_track_url=&from_rec_local=false&extra_params=%7B%22co_author_id%22%3A%22%22%2C%22is_out_of_china%22%3A0%2C%22longtext_collection%22%3A0%2C%22screen_height%22%3A1280%2C%22screen_width%22%3A720%7D'

            print(url)
            res = self.request_xhs_data(url=url)
            return res
        except Exception as e:
            print("get_imagefeed error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_videofeed(self,note_id):
        try:
            url = f'https://edith.rnote.com/api/sns/v4/note/videofeed?cursor_score=&fetch_mode=1&guide_params=%7B%22need_video_mute%22%3A1%2C%22cold_first%22%3A1%2C%22need_auto_play%22%3A1%7D&is_goods_seller=0&note_id={note_id}&num=5&rec_params=%7B%22isNiceNote%22%3A0%2C%22hfTrackId%22%3A%222eog387m5rsux4nuxb8bg%22%7D&source=explore_feed&source_params=%7B%22lazy_load_fail%22%3A0%2C%22device_params%22%3A%22%7B%5C%22network_level%5C%22%3A3%2C%5C%22device_level%5C%22%3A0%7D%22%2C%22channel_id%22%3A%22homefeed_recommend%22%2C%22ads_track_id%22%3A%22u2umf%402eog387m5rsux4nuxb8bg%22%2C%22loaded_ad%22%3A%22%22%2C%22lazy_load_score%22%3A0.50915160000000004%2C%22homefeed_track_id%22%3A%22u2umf%402eog387m5rsux4nuxb8bg%22%2C%22has_ads_tag%22%3Afalse%2C%22orientation%22%3A%22portait%22%2C%22is_out_of_china%22%3A0%2C%22lazy_load_mode%22%3A1%7D'
            print(url)
            res = self.request_xhs_data(url=url)
            return res
        except Exception as e:
            print("get_imagefeed error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_user_posted(self,user_id, cursor):
        try:
            #url = f'https://edith.xiaohongshu.com/api/sns/v4/note/user/posted?num=20&page={page}&page_size=15&pin_note_id=&show_empty_state_v3=false&source=user_profile&sub_tag_id=&use_cursor=1&user_id={user_id}'
            url=f'https://edith.rnote.com/api/sns/v4/note/user/posted?user_id={user_id}&sub_tag_id=public&cursor={cursor}&num=20&use_cursor=true&pin_note_id=&pin_note_ids=&source=user_page&privacy_type=2&show_empty_state_v3=false'
            print(url)
            res = self.request_xhs_data(url=url)
            return res
        except Exception as e:
            print("get_feed error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_user_info(self,user_id):
        try:
            url = f'https://edith.rnote.com/api/sns/v3/user/info?user_id={user_id}&profile_page_head_exp=1'
            print(url)
            res = self.request_xhs_data(url=url)
            return res
        except Exception as e:
            print("get_feed error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_user_me(self):
        try:
            url = f'https://edith.rnote.com/api/sns/v3/user/me?profile_page_head_exp=1&first_show=0&fill_info_guide_exp=0'
            print(url)
            res = self.request_xhs_data(url)
            return res
        except Exception as e:
            print("get_feed error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_comment(self,note_id, start_id,sort_strategy):
        try:
            url = f'https://edith.rnote.com/api/sns/v5/note/comment/list?note_id={note_id}&start=&num=15&show_priority_sub_comments=0&source=profile.userview&top_comment_id=&top_comment_id_v2=&exclude_comment_ids=&force_master=false&page_context=&preload_scene=&sort_strategy=latest_v2'
            url = f'https://edith.rnote.com/api/sns/v5/note/comment/list?note_id={note_id}&start=&num=15&show_priority_sub_comments=0&source=&top_comment_id=&top_comment_id_v2=&exclude_comment_ids=&force_master=false&page_context=&preload_scene=&sort_strategy='
            url = f'https://edith.rnote.com/api/sns/v5/note/comment/list?note_id={note_id}&start=&num=15&show_priority_sub_comments=0&source=&top_comment_id=&top_comment_id_v2=&exclude_comment_ids=&force_master=false&page_context=&preload_scene=note_detail_r10&sort_strategy=latest_v2&video_feed_type='
            url=f'https://edith.rnote.com/api/sns/v5/note/comment/list?note_id={note_id}&start={start_id}&num=15&show_priority_sub_comments=0&source=&top_comment_id=&top_comment_id_v2=&exclude_comment_ids=&force_master=false&page_context=&preload_scene=note_detail_r10&sort_strategy={sort_strategy}&video_feed_type='
            res = self.request_xhs_data(url)
            return res
        except Exception as e:
            print("get_comment error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_sub_comment(self,note_id, comment_id, start_id):
        try:
            url = f"https://edith.rnote.com/api/sns/v3/note/comment/sub_comments?note_id={note_id}&comment_id={comment_id}&start={start_id}&num=5&source=&filter_sub_comment_id=&top_comment_id="
            res = self.request_xhs_data(url)
            return res
        except Exception as e:
            print("get_sub_comment error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #


    def get_sku(self,sku_id):
        try:
            ext_query = {"goodsId": sku_id, "installedApp": "weixinXyhf,weixin",
                         "carouselTarget": "", "gdUuid": "ffb3e4ab-e322-44fa-9b66-4c7db0435ecf",
                         "goodsDetailType": "main_goods", "goodsFeedType": "homePageV2", "trackId": "", "shareFrom": "",
                         "loadSkuFromDB": False}
            ext_query=json.dumps(ext_query,ensure_ascii=False,separators=(",",":"))
            ext_query=urllib.parse.quote(ext_query)
            url = f'https://mall.rnote.com/api/store/jpd/edith/detail/vision/primary?sku_id={sku_id}&source=homePageV2&address_id=&cart_key=&pre_page=&trade_ext=eyJjaGFubmVsSW5mbyI6eyJjaGFubmVsIjoic2hvcCIsImV4dHJhSW5mbyI6Int9IiwiZXh0cmFJbmZvT2JqIjp7InNob3dQbGF5YmFjayI6ZmFsc2V9fSwiZHNUb2tlbkluZm8iOnsiZHNNYXRyaXgiOiJkaXN0cmlidXRpb25fUkVEX3NlbGxlcl9wcml2YXRlX3BhZ2UiLCJkc1Rva2VuIjoidjNfZDhkMmUyMzU3NWFmYjIyMjIyMmQ3MDMyMDRjMWE1M2ItODAwMSIsInNvdXJjZSI6ImhvbWVQYWdlVjIifX0%3D&move_ahead_pic_id=&auto_refresh=&ext_query={ext_query}'
            print(url)
            res = self.request_xhs_data(url=url)
            return res
        except Exception as e:
            print("get_sku error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_shop(self,seller_id):
        try:
            res = {"biz_identity": {"biz_type": "shop", "scene": "homePageV2", "template_id": "shopHomePageV2"},
                   "common_param": {"seller_id": seller_id},
                   "component_param": {"mix_card_component_param": [{"sort_type": "norm"}]},
                   "general_param": {"source": "goods_detail_store_icon"}}
            res=json.dumps(res,ensure_ascii=False,separators=(",",":"))
            res='res='+urllib.parse.quote(res)
            url = f'https://mall.rnote.com/api/store/guide/components/vision/core/shop'
            print(url)
            res = self.request_xhs_data(url=url,data=res)
            return res
        except Exception as e:
            print("get_shop error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_shop_new(self,seller_id):
        try:
            event_params = {"custom_info": {}, "event_code": "shop_detail_v2_main_filter",
                            "event_type": "vision_replace", "event_name": "",
                            "event_params": {"path": "/api/store/guide/components/vision/core/shop/loadmore",
                                             "method": "POST", "host": "mall",
                                             "pageKey": "private_traffic$shop_detail_main_filter$native"},
                            "componentId": "vision_waterflow_layout#SHOP_WATER_FLOW_LAYOUT"}
            event_params=json.dumps(event_params,ensure_ascii=False,separators=(",",":"))
            event_params='event_params='+urllib.parse.quote(event_params)

            res={"biz_identity":{"biz_type":"shop","scene":"homePageV2","template_id":"shopHomePageV2"},"common_param":{"seller_id":seller_id},"component_param":{"mix_card_component_param":[{"filter_param":"","sort_type":"new_arrival"}]}}
            res=json.dumps(res,ensure_ascii=False,separators=(",",":"))
            res='res='+urllib.parse.quote(res)
            data=event_params+'&'+res
            url = f'https://mall.rnote.com/api/store/guide/components/vision/core/shop/loadmore'
            print(url)
            res = self.request_xhs_data(url=url,data=data)
            return res
        except Exception as e:
            print("get_shop_new error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_shop_new2(self,seller_id,page):
        try:
            user_id="699b36fc000000002600089b"
            res = {
                "bizIdentity": {
                    "bizType": "shop",
                    "scene": "homePageV2",
                    "setBizType": True,
                    "setScene": True,
                    "setTemplateId": True,
                    "templateId": "shopHomePageV2"
                },
                "commonParam": {
                    "sellerId": seller_id,
                    "setHostId": False,
                    "setPropertyNamingStrategy": False,
                    "setSellerId": True,
                    "setTargetContentLanguage": False
                },
                "componentParam": {
                    "classificationComponentParamSize": 0,
                    "goodsCardComponentParamSize": 0,
                    "goodsCollectionComponentParamSize": 0,
                    "mixCardComponentParam": [
                        {
                            "filterParam": "",
                            "pageParam": {
                                "page": page,
                                "pageSize": 18,
                                "setCursor": False,
                                "setPage": True,
                                "setPageSize": True
                            },
                            "setFilterParam": True,
                            "setGoodsCardComponentParam": False,
                            "setId": False,
                            "setPageParam": True,
                            "setSortType": True,
                            "sortType": "new_arrival"
                        }
                    ],
                    "mixCardComponentParamIterator": [
                        {"$ref": "$.componentParam.mixCardComponentParam[0]"}
                    ],
                    "mixCardComponentParamSize": 1,
                    "searchComponentParamSize": 0,
                    "setClassificationComponentParam": False,
                    "setGoodsCardComponentParam": False,
                    "setGoodsCollectionComponentParam": False,
                    "setMixCardComponentParam": True,
                    "setSearchComponentParam": False,
                    "setShopEntranceComponentParam": False,
                    "shopEntranceComponentParamSize": 0
                },
                "refreshComponents": ["DefaultMixCardComponentV2"],
                "refreshComponentsIterator": ["DefaultMixCardComponentV2"],
                "refreshComponentsSize": 1,
                "setBizIdentity": True,
                "setCommonParam": True,
                "setComponentParam": True,
                "setContainerName": False,
                "setGeneralParam": False,
                "setGoodsDetailBizParam": False,
                "setHostId": False,
                "setPriorityUseContainerParam": False,
                "setRefreshComponents": True,
                "setUserId": True,
                "userId": user_id
            }
            res=json.dumps(res,ensure_ascii=False,separators=(",",":"))
            event_params = {"custom_info": {
                "res": res},
                            "event_code": "vision_waterflow_loadmore", "event_type": "vision_insert", "event_name": "",
                            "event_params": {"path": "/api/store/guide/components/vision/core/shop/loadmore",
                                             "method": "POST", "host": "mall",
                                             "pageKey": "private_traffic$shop_detail_main_load_more$native"},
                            "componentId": "vision_waterflow_layout#SHOP_WATER_FLOW_LAYOUT"}
            event_params=json.dumps(event_params,ensure_ascii=False,separators=(",",":"))
            event_params='event_params='+urllib.parse.quote(event_params)
            res = 'res=' + urllib.parse.quote(res)
            data=event_params+'&'+res
            url = f'https://mall.rnote.com/api/store/guide/components/vision/core/shop/loadmore'
            print(url)
            res = self.request_xhs_data(url=url,data=data)
            return res
        except Exception as e:
            print("get_shop_new error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_search_recommend(self,keyword):
        try:
            keyword = urllib.parse.quote(keyword)
            print(keyword)
            url = f"https://edith.rnote.com/api/sns/v4/search/recommend?keyword={keyword}&source=search_result_notes&word_request_id=&geo="
            res = self.request_xhs_data(url=url)
            return res
        except Exception as e:
            print("get_search_recommend error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #

    def get_topic(self,page_id,sort,cursor):
        try:
            if sort=='trend':
                url = f"https://edith.rnote.com/api/sns/v5/topic/trend/topicfeed?view_type=2&page_size=10&refresh_type=3&source=normal&last_note_ct=&last_note_id=&first_load_time=1&cursor_score={cursor}&insert_note_id=&page_id={page_id}&sort=trend"
            else:
                url = f"https://edith.rnote.com/api/sns/v5/topic/time/topicfeed?view_type=2&page_size=10&refresh_type=3&source=normal&last_note_ct=&last_note_id=&first_load_time=&cursor_score={cursor}&insert_note_id=&page_id={page_id}&sort=time"
            res = self.request_xhs_data(url=url)
            return res
        except Exception as e:
            print("get_topic error:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  #



    def get_data(self):
        try:
           print('')
        except Exception as e:
            print("get_data:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
            return None

    def get_mini(self, method, url, body):
        try:
            g=Accounts.accounts.account['headers']['x-mini-gid']
            ts = int(time.time() * 1000)  # 时间戳

            fingerprint_dict = {
                "x0": "com.xingin.xhs",
                "x1": Accounts.accounts.build,
                "x10": "ro.build.fingerprint",
                "x11": "ro.build.host",
                "x12": "ro.build.id",
                "x120": "1",
                "x13": "ro.build.tags",
                "x131": "1",
                "x14": "ro.build.type",
                "x146": g,
                "x15": "ro.build.version.incremental",
                "x16": "ro.build.version.release",
                "x18": "ro.build.version.security_patch",
                "x185": "IiGg",
                "x186": -1,
                "x187": -1,
                "x19": "ro.product.board",
                "x194": "0",
                "x2": Accounts.accounts.build,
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
                "x5": Accounts.accounts.brand,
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
            ts = int(time.time())  # 时间戳
            url_dict = urllib.parse.urlparse(url)
            path = url_dict.path
            query = url_dict.query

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





requestData=RequestData()
if __name__ == '__main__':
    print('purchased')
    #res=requestData.get_search_products('小学生书包',sort='sales_qty',scope='',service_guarantee='七天无理由,退货包运费')
    #print(res.text)
    res=requestData.get_search_2('小学生书包')


