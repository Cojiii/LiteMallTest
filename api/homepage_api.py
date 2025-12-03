"""
访问首页
"""
import requests
from config import PROJECT_DIR

# 定义 访问首页 接口 类
class HomePageApi(object):
    # 访问首页 - (不需要登录）
    @classmethod
    def visit_homepage(cls):
        resp = requests.get(url = PROJECT_DIR + "/wx/home/index")
        return resp

    # 测试 接口封装是否成功
if __name__ == '__main__':
    resp = HomePageApi.visit_homepage()
    print("访问首页：", resp.json())
