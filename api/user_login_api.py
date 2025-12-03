"""
litemall 用户 登录接口 对象层
"""

import requests
from config import PROJECT_DIR

# 定义 litemall 用户 登录接口 类
class UserLoginApi(object):
    # 定义方法
    @classmethod
    def login(cls,req_data):
        resp = requests.post(url = PROJECT_DIR + "/wx/auth/login",
                             json = req_data)
        return resp


    # 测试 接口封装是否成功
if __name__ == '__main__':
    # 准备请求体数据
    user_data = {"username":"user123", "password":"user123"}
    resp = UserLoginApi.login(user_data)
    print("登录成功：", resp.json())


