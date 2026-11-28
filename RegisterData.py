# -*- coding: utf-8 -*-
"""
-------------------------------------------------
    Author: byc6352
    File: RegisterData.py
    Time: 2025-9-08 08:03
    Technical Support:wx:byc6352 or metabycf QQ:39848872 telegram:byc01
-------------------------------------------------
    Change : 2025-9-08 08:03
-------------------------------------------------
    Desc:生成设备注册数据

"""
from CryptData import cryptdata
import json


class RegisterData():
    def __init__(self):
        try:
            print('')
        except Exception as e:
            print("__init__:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数



    def get_data2(self,deviceId,user_agent,brand):
        try:
            d = {
                "x110": deviceId, # "cd606068-51e5-3935-84d2-008e6828f09c",
                "x123": user_agent, # "Dalvik/2.1.0 (Linux; U; Android 11; PFGM004883 Build/RP1A.200721.011)",
                "x128": r"config: mcc460-mnc7-zh-rCN-ldltr-sw360dp-w360dp-h616dp-normal-long-notround-nowidecg-lowdr-port-notnight-xhdpi-finger-keysexposed-qwerty-navexposed-dpad-1280x720-v30 nabi: arm64-v8a,armeabi-v7a,armeabi",
                "x137": "26a939b7dc77a2674109fa0766f4d5b4d860c8d1525f1dc89522f6b868da25b0",
                "x165": {
                    "1": "1758785522000000-32769-64560-d3609fe804970d6b-61267",
                    "10": "1758785522000000-119878-5-0000000000000000-16914836",
                    "11": "1758785522000000-119844-5-0000000000000000-16914836",
                    "12": "175878552200000000-49-64768-0000000000000000-1702057286",
                    "2": "1758785522000000-117104-102-0000000000000000-16914836",
                    "4": "1758785522000000-32998-64560-d3609fe804970d6b-61267",
                    "7": "1758785522000000-10502-23-0000000000000000-16914836",
                    "8": "1758785522000000-10456-23-0000000000000000-16914836",
                    "9": "1758785522000000-10410-23-0000000000000000-16914836"
                },
                "x169": deviceId, #"cd606068-51e5-3935-84d2-008e6828f09c",
                "x170": "id_provider",
                "x171": deviceId, #"cd606068-51e5-3935-84d2-008e6828f09c",
                "x173": deviceId, #"cd606068-51e5-3935-84d2-008e6828f09c",
                "x174": deviceId, #"cd606068-51e5-3935-84d2-008e6828f09c",
                "x175": deviceId, #"cd606068-51e5-3935-84d2-008e6828f09c",
                "x189": "1758785522000000-32998-64560-d3609fe804970d6b-61267",
                "x20": "realme",
                "x21": "arm64-v8a,armeabi-v7a,armeabi",
                "x231": 33610031922,
                "x232": 33610017750,
                "x236": 32910006835,
                "x237": 32910016174,
                "x25": brand, #"PFGM004883",
                "x46": "26a939b7dc77a2674109fa0766f4d5b4d860c8d1525f1dc89522f6b868da25b0",
                "x47": deviceId, # "cd606068-51e5-3935-84d2-008e6828f09c",
                "x49": "/data/app/~~_0v6Ojb1A-E6RQ2Yoae1MQ==/com.xingin.xhs-URd-67UpBG57nIY_P-CcwA==/base.apk",
                "x60": "8634255",
                "x61": deviceId, # "cd606068-51e5-3935-84d2-008e6828f09c",
                "x76": 8,
                "x77": "mt6853",
                "x86": "26a939b7dc77a2674109fa0766f4d5b4d860c8d1525f1dc89522f6b868da25b0"
            }
            d=json.dumps(d, separators=(",", ":"),ensure_ascii=False)
            d=cryptdata.crypt(d)
            data = {
                "a": "ECFAAF01",
                "c": 2,
                "d": d, # "7_cluu6tKjKpcWOJjEezDV_gZ_clE8z4QXkjLv5T-ImLR3m0tC5B-moPRKT-Ta7qdeWH3Me6RUH9vsJDBG5ktjBwsrw-xuSx98k1gsaziO6MKUX8KezXWVHWLYf03qKgHS_qb_HcxZ33lOfXeSPShgalCijhEhJ1bZaW2oxcogAWd7WIEsjSBy7fMkdNDtQWLf7w_0RkHUuQqHmR9FYrQLiehZ3dHLQUZu8q8QOEdE4w7Px6qhA9Dcpb1oMJkRunly3Bi3ATrc3Vuc563iAG8D1YRMz-leJe2DGvxEpgF6U6uCrh8tgDZ7LdFHu0IA6otqHjy3vPQTQ-3RtJftf1riEWlDMBXOATZjI7MVgF5q4H0eTgWM8_a8NlD6Rl7njlu49ClJmwUUlzIG9qJM6Z3p66d4yViFDMARROhDqicUEts_3kcQHR4uWhsjQwQkZFmmcjdMnBZ134oFQWvEZAGdL2V_dJ59EzQ0QRZvm3dzPaHRllHKPDBzd0hf2IWWJhBlhbfh2f2pDYm3w1x60joCuO7htnd2SMUSdzj-zjU6gV0iylCKKt1gnacZ0Kumz7MSYwojqCe6GkRlLSbzxx7vQRAzcwQPQLXTD3r6aPgaNKoAQoffgoHZPMC1TOTHA518osQTts4Y0Ubj7oImsAZg1uuCtb-qkP8HtcABEINquCVvjQV9IJNY80PWH8tmQVJx4M1cV0uCpQU3cnRKsqsomgTpB5kX12wdWxC7naSSHPcYd0njHQ9V9v9CqXi1n59UDWC5JiIe5yu-3BQcUInlLGZy7wSr7dnPmT1iJ92TKi9y3tjZ8OVJubIysmim9-N3Mb5KCPAqbVvf2Cs46gMCcRsIo3nq8EG6K8UDtZQEg1HZN_7zzBEgnx_b5_1ki-",
                "e": {
                    "device_id": deviceId, # "2e5ebd25-e5c4-3382-87d1-fa4a006dfa8c",
                    "sid": "",
                    "uid": ""
                },
                "k": "90d9f7aaa230a2ab2073557b1a771611855b218b8a852cd64d909daa3bfd9e6e",
                "e": {
                    "device_id": deviceId, # "2e5ebd25-e5c4-3382-87d1-fa4a006dfa8c",
                    "sid": "",
                    "uid": ""
                },
                "g": "",
                "k": "90d9f7aaa230a2ab2073557b1a771611855b218b8a852cd64d909daa3bfd9e6e",
                "p": "a",
                "s": "4b082f819297c1d8e7f0e1512c111b5f5afe2511939e70d96ff7e1eadcf65c60db6f1a1664c9224803349e0817847a98abb0c1caed31ac923bc85318537bd000",
                "u": "000000008873d9e976aada968dc7b7e2ee338e55",
                "v": "2.9.11"
            }
            data= json.dumps(data, separators=(",", ":"), ensure_ascii=False)
            return data
        except Exception as e:
            print("get_data:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
            return None

    def get_data(self, deviceId, user_agent, brand):
        try:
            d=r'{"x110":"2e5ebd25-e5c4-3382-87d1-fa4a006dfa8c","x123":"Dalvik/2.1.0 (Linux; U; Android 11; PFGM001645 Build/RP1A.200721.011)","x128":"config: mcc460-mnc7-zh-rCN-ldltr-sw360dp-w360dp-h616dp-normal-long-notround-nowidecg-lowdr-port-notnight-xhdpi-finger-keysexposed-qwerty-navexposed-dpad-1280x720-v30\nabi: arm64-v8a,armeabi-v7a,armeabi\n","x137":"afcf823a8f583a866e58b5ab1c4563dbd21bf28321d956dae40383357416ec64","x165":{"1":"1758785560000000-32769-64560-d3609fe804970d6b-61267","10":"1758785560000000-119878-5-0000000000000000-16914836","11":"1758785560000000-119844-5-0000000000000000-16914836","12":"175878556000000000-49-64768-0000000000000000-1702057286","2":"1758785560000000-117104-102-0000000000000000-16914836","4":"1758785560000000-32998-64560-d3609fe804970d6b-61267","7":"1758785560000000-10502-23-0000000000000000-16914836","8":"1758785560000000-10456-23-0000000000000000-16914836","9":"1758785560000000-10410-23-0000000000000000-16914836"},"x169":"2e5ebd25-e5c4-3382-87d1-fa4a006dfa8c","x170":"id_provider","x171":"2e5ebd25-e5c4-3382-87d1-fa4a006dfa8c","x173":"2e5ebd25-e5c4-3382-87d1-fa4a006dfa8c","x174":"2e5ebd25-e5c4-3382-87d1-fa4a006dfa8c","x175":"2e5ebd25-e5c4-3382-87d1-fa4a006dfa8c","x189":"1758785560000000-32998-64560-d3609fe804970d6b-61267","x20":"realme","x21":"arm64-v8a,armeabi-v7a,armeabi","x231":33610019970,"x232":33610006252,"x236":32910007002,"x237":32910025214,"x25":"PFGM001645","x46":"afcf823a8f583a866e58b5ab1c4563dbd21bf28321d956dae40383357416ec64","x47":"2e5ebd25-e5c4-3382-87d1-fa4a006dfa8c","x49":"/data/app/~~_0v6Ojb1A-E6RQ2Yoae1MQ==/com.xingin.xhs-URd-67UpBG57nIY_P-CcwA==/base.apk","x60":"8635220","x61":"2e5ebd25-e5c4-3382-87d1-fa4a006dfa8c","x76":8,"x77":"mt6853","x86":"afcf823a8f583a866e58b5ab1c4563dbd21bf28321d956dae40383357416ec64"}'
            d=d.replace('2e5ebd25-e5c4-3382-87d1-fa4a006dfa8c',deviceId)
            d = d.replace('PFGM001645', brand)
            d = cryptdata.crypt(d)
            data=r'{"a":"ECFAAF01","c":2,"d":"7_cluu6tKjKpcWOJjEezDV_gZ_clE8z4QXkjLv5T-ImLR3m0tC5B-moPRKT-Ta7qdeWH3Me6RUH9vsJDBG5ktjBwsrw-xuSx98k1gsaziO6MKUX8KezXWVHWLYf03qKgHS_qb_HcxZ33lOfXeSPShgalCijhEhJ1bZaW2oxcogAWd7WIEsjSBy7fMkdNDtQWLf7w_0RkHUuQqHmR9FYrQLiehZ3dHLQUZu8q8QOEdE4w7Px6qhA9Dcpb1oMJkRunly3Bi3ATrc3Vuc563iAG8D1YRMz-leJe2DGvxEpgF6U6uCrh8tgDZ7LdFHu0IA6otqHjy3vPQTQ-3RtJftf1riEWlDMBXOATZjI7MVgF5q4H0eTgWM8_a8NlD6Rl7njlu49ClJmwUUlzIG9qJM6Z3p66d4yViFDMARROhDqicUEts_3kcQHR4uWhsjQwQkZFmmcjdMnBZ134oFQWvEZAGdL2V_dJ59EzQ0QRZvm3dzPaHRllHKPDBzd0hf2IWWJhBlhbfh2f2pDYm3w1x60joCuO7htnd2SMUSdzj-zjU6gV0iylCKKt1gnacZ0Kumz7MSYwojqCe6GkRlLSbzxx7vQRAzcwQPQLXTD3r6aPgaNKoAQoffgoHZPMC1TOTHA518osQTts4Y0Ubj7oImsAZg1uuCtb-qkP8HtcABEINquCVvjQV9IJNY80PWH8tmQVJx4M1cV0uCpQU3cnRKsqsomgTpB5kX12wdWxC7naSSHPcYd0njHQ9V9v9CqXi1n59UDWC5JiIe5yu-3BQcUInlLGZy7wSr7dnPmT1iJ92TKi9y3tjZ8OVJubIysmim9-N3Mb5KCPAqbVvf2Cs46gMCcRsIo3nq8EG6K8UDtZQEg1HZN_7zzBEgnx_b5_1ki-","e":{"device_id":"2e5ebd25-e5c4-3382-87d1-fa4a006dfa8c","sid":"","uid":""},"k":"90d9f7aaa230a2ab2073557b1a771611855b218b8a852cd64d909daa3bfd9e6e","e":{"device_id":"2e5ebd25-e5c4-3382-87d1-fa4a006dfa8c","sid":"","uid":""},"g":"","k":"90d9f7aaa230a2ab2073557b1a771611855b218b8a852cd64d909daa3bfd9e6e","p":"a","s":"4b082f819297c1d8e7f0e1512c111b5f5afe2511939e70d96ff7e1eadcf65c60db6f1a1664c9224803349e0817847a98abb0c1caed31ac923bc85318537bd000","u":"000000008873d9e976aada968dc7b7e2ee338e55","v":"2.9.11"}'
            data=data.replace('7_cluu6tKjKpcWOJjEezDV_gZ_clE8z4QXkjLv5T-ImLR3m0tC5B-moPRKT-Ta7qdeWH3Me6RUH9vsJDBG5ktjBwsrw-xuSx98k1gsaziO6MKUX8KezXWVHWLYf03qKgHS_qb_HcxZ33lOfXeSPShgalCijhEhJ1bZaW2oxcogAWd7WIEsjSBy7fMkdNDtQWLf7w_0RkHUuQqHmR9FYrQLiehZ3dHLQUZu8q8QOEdE4w7Px6qhA9Dcpb1oMJkRunly3Bi3ATrc3Vuc563iAG8D1YRMz-leJe2DGvxEpgF6U6uCrh8tgDZ7LdFHu0IA6otqHjy3vPQTQ-3RtJftf1riEWlDMBXOATZjI7MVgF5q4H0eTgWM8_a8NlD6Rl7njlu49ClJmwUUlzIG9qJM6Z3p66d4yViFDMARROhDqicUEts_3kcQHR4uWhsjQwQkZFmmcjdMnBZ134oFQWvEZAGdL2V_dJ59EzQ0QRZvm3dzPaHRllHKPDBzd0hf2IWWJhBlhbfh2f2pDYm3w1x60joCuO7htnd2SMUSdzj-zjU6gV0iylCKKt1gnacZ0Kumz7MSYwojqCe6GkRlLSbzxx7vQRAzcwQPQLXTD3r6aPgaNKoAQoffgoHZPMC1TOTHA518osQTts4Y0Ubj7oImsAZg1uuCtb-qkP8HtcABEINquCVvjQV9IJNY80PWH8tmQVJx4M1cV0uCpQU3cnRKsqsomgTpB5kX12wdWxC7naSSHPcYd0njHQ9V9v9CqXi1n59UDWC5JiIe5yu-3BQcUInlLGZy7wSr7dnPmT1iJ92TKi9y3tjZ8OVJubIysmim9-N3Mb5KCPAqbVvf2Cs46gMCcRsIo3nq8EG6K8UDtZQEg1HZN_7zzBEgnx_b5_1ki-',d)
            data=data.replace('2e5ebd25-e5c4-3382-87d1-fa4a006dfa8c',deviceId)
            return data
        except Exception as e:
            print("get_data:" + str(e))
            print(e.__traceback__.tb_frame.f_globals["__file__"])  # 发生异常所在的文件
            print(e.__traceback__.tb_lineno)  # 发生异常所在的行数
            return None




registerData=RegisterData()
if __name__ == '__main__':
    deviceId='cd606068-51e5-3935-84d2-008e6828f09c'
    ua='Dalvik/2.1.0 (Linux; U; Android 11; PFGM004883 Build/RP1A.200721.011)'
    brand='PFGM004883'
    data=registerData.get_data(deviceId=deviceId,user_agent=ua,brand=brand)
    print(data)


