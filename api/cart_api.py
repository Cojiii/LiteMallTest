"""
购物车 接口 对象层
"""

import requests

from common.get_token import GetToken
from config import PROJECT_DIR

# 定义购物车 接口 类
class CartApi(object):
    # 添加商品进购物车
    @classmethod
    def cart_add(cls,goods_data,token):
        headers = {"X-Litemall-Token": token}
        resp = requests.post(url = PROJECT_DIR + "/wx/cart/add",
                             headers = headers,
                             json = goods_data)
        return resp
    # 更新 购物车商品数量
    @classmethod
    def cart_update(cls,goods_data,token):
        headers = {"X-Litemall-Token": token}
        resp = requests.post(url = PROJECT_DIR + "/wx/cart/update",
                             headers = headers,
                             json = goods_data)
        return resp

    # 删除 购物车商品
    @classmethod
    def cart_delete(cls,goods_data,token):
        headers = {"X-Litemall-Token": token}
        resp = requests.post(url = PROJECT_DIR + "/wx/cart/delete",
                             headers = headers,
                             json = goods_data)
        return resp

    # 测试 接口封装是否成功
if __name__ == '__main__':
    user_data = {"username":"user123", "password":"user123"}
    # 添加购物车
    data = {"goodsId":1009024,"number":1,"productId":16}
    token = GetToken.get_token(user_data)
    resp = CartApi().cart_add(data,token)
    print(resp.json())

    # # 更新购物车
    data = {"number":2,"goodsId":1009024,"id":212,"productId":16} # id 购物车里“某一条记录”的主键 id（数据库里那一行的 id），是会变化的
    token = GetToken.get_token(user_data)
    resp = CartApi().cart_update(data,token)
    print(resp.json())

    # 删除购物车商品
    data = {"productIds":[16]}
    token = GetToken.get_token(user_data)
    resp = CartApi().cart_delete(data,token)
    print(resp.json())
