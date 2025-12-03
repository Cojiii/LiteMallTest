"""
获取登录用户的token
"""
from api.user_login_api import UserLoginApi


# 返回 token
class GetToken(object):
    @classmethod
    def get_token(cls, req_data):
        resp = UserLoginApi.login(req_data)
        resp_json = resp.json()
        if resp_json.get("errno") == 0:
            token = resp_json.get("data").get("token")
            return token
        else:
            raise Exception(f"登录失败：{resp_json}")

# 测试 获取 token 方法
if __name__ == '__main__':
    user_data = {"username": "user123", "password": "user123"}
    token = GetToken.get_token(user_data)
    print("获取的 token：", token)