from Accounts import accounts
from Log import log
from Comment import comment
from Verify import verify
from RequestData import requestData
import function
'''
url类型
comment
/api/sns/v5/note/comment/list?note_id=
/api/sns/v3/note/comment/sub_comments?note_id=
search
/api/sns/v10/search/notes?keyword=
/api/sns/v3/search/user?keyword=
/api/store/ps/products/v3?keyword=
feed
/api/sns/v1/note/feed?note_id=
/api/sns/v1/note/imagefeed
/api/sns/v4/note/videofeed
posted
/api/sns/v4/note/user/posted?user_id=
userinfo
/api/sns/v3/user/info?user_id=


'''
class ErrorInfo():
    def __init__(self):
        self.Error = {}
        self.requestType='comment'
        self.source=None
        self.countType='comment'
        self.err_count = 0
        self.err_msg = ""
    def get_requestType(self,url):
        try:
            if url.find("/comment")>=0:
                self.requestType='comment'
                return
            if url.find("/search")>=0:
                self.requestType='search'
                return
            if url.find("/feed")>=0 or url.find("/imagefeed")>=0 or url.find("/videofeed")>=0:
                self.requestType='feed'
                return
            if url.find("/posted")>=0:
                self.requestType='posted'
                return
            if url.find("/user/info")>=0:
                self.requestType='userinfo'
                return
            self.requestType = 'undefined'
        except Exception as e:
            print('get_requestType:error:', e)
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数

    def get_error(self,url):
        try:
            self.get_requestType(url)
            return None
            # if self.requestType in self.Error:
            #     return self.Error[self.requestType]
            # else:
            #     return None

        except Exception as e:
            print('get_error:error:', e)
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数

    def set_error(self,url,res):
        try:
            if res is not None and hasattr(res, 'status_code'):
                self.get_requestType(url)
                status_code=res.status_code
                if status_code == 461 or status_code == 471:
                    if self.source == 'register':
                        # comment.update_device(True)
                        self.err_count = 0
                        self.err_msg = ""
                        #return False
                    else:
                        if res.json()['code'] == 0:
                            verify.check_verify(url, res)
                            return False
                body=res.text
                if status_code==200 and len(body)>200:
                    #if self.requestType=='search' or self.requestType=='posted':
                    if self.countType.find(self.requestType)>=0:
                        accounts.save_count(self.requestType)

                # if res.text.find('设备异常')>0:
                #     accounts.switch_version()
                if len(res.text)>200:
                    self.err_count+=1
                    if self.source == 'register':
                        comment.update_active_devices()
                        # index=comment.devices_index
                        # comment.devices['accounts'][index]['err_count']=self.err_count
                        # comment.devices['accounts'][index]['err_msg'] = '成功'
                        # function.savejson2file(comment.devices,'devices.txt')

                else:
                    self.err_msg=res.text
                    if res.text.find('登录已过期') > 0 or res.text.find('请登录账号') > 0 or res.text.find('违规情形')>0:
                        if self.source == 'passive':
                            accounts.moveToDead()
                            return False
                    if res.text.find('设备异常')>0 or res.text.find('账号异常')>0 or res.text.find('当前账号存在异常')>0 or res.text.find('Account exception')>0 or res.text.find('Account abnormal')>0:           #res.text.find('设备异常')>0 or
                        if self.source == 'passive':
                            verify.update_version()
                            #accounts.switch_version()
                            #return False
                    if res.text.find('设备异常')>0 or res.text.find('账号异常')>0 or res.text.find('登录已过期')>0 or res.text.find('请登录账号')>0 or res.text.find('访问次数已达上限')>0 or res.text.find('访问频繁')>0 or res.text.find('违规情形')>0 or res.text.find('Account exception')>0 or res.text.find('Account abnormal')>0:           #res.text.find('设备异常')>0 or  违规情形
                        if self.source == 'passive':
                            accounts.save_error(self.requestType,res.text)
                            accounts.switch()
                        if self.source=='active':
                            accounts.get_account(2)
                            requestData.init_client()
                            return False
                    # or res.text.find('{"code":0,"success":true,"data":{}}')>0
                    if res.text.find('请登录账号')>0 or res.text.find('账号异常')>0 or res.text.find('访问次数已达上限')>0 or res.text.find('设备异常')>0 or res.text.find('服务异常')>0 or res.text.find('访问频繁')>0 or res.text.find('当前账号存在异常')>0 or res.text.find('登录已过期')>0 or res.text.find('检测到账号异常')>0 or res.text.find('Account exception')>0 or res.text.find('Account abnormal')>0 :
                        if self.source=='register':
                            comment.update_device()
                            self.err_count = 0
                            self.err_msg = ""
                            return False
                            # or res.text.find('设备异常')>0
                    if res.text.find('登录已过期')>0 or res.text.find('当前账号存在异常')>0 or res.text.find('检测到账号异常')>0 or res.text.find('访问频繁')>0 or res.text.find('Account exception')>0:
                        if self.source == 'register':
                            comment.update_device()
                            self.err_count = 0
                            self.err_msg = ""
                            return False
                    if res.text.find('Too many requests')>0 or res.text.find('当前账号存在异常')>0 or res.text.find('检测到账号异常')>0 or res.text.find('访问频繁')>0 or res.text.find('Account exception')>0:
                        if self.source == 'register':
                            comment.update_device()
                            self.err_count = 0
                            self.err_msg = ""
                            return False
                    if res.text.find('登录已过期') > 0 or res.text.find('请登录账号') > 0:
                        if self.source=='active':
                            accounts.get_account(0)
                            return False

            else:
                if res==None:
                    log.log('res==None restart')
                else:
                    print('res=str:'+res)
                return False

            return True
        except Exception as e:
            print('set_error:error:', e)
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
            return False

    def clear_error(self):
        try:
            self.Error.clear()
            return True
        except Exception as e:
            print('clear_error:error:', e)
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
            return False

errorInfo=ErrorInfo()
if __name__ == '__main__':
    try:
        print('errorinfo')


    except Exception as e:
        print("error:" + str(e))
        print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
        print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
