import requests

from api.cart_api import CartApi
from common.get_token import GetToken
from config import PROJECT_DIR


class OrderApi(object):
    # 获取订单列表
    @classmethod
    def order_list(cls, token):
        # params参数说明：
        # showType: 订单类型，0表示全部订单，1表示待付款，2表示待发货，3表示待收货，4表示待评价
        # page: 请求页码
        # limit: 每页数量
        # sort: 排序字段
        # order: 排序方式，asc表示升序，desc表示降序
        resp = requests.get(url = PROJECT_DIR + "/wx/order/list",
                            headers = {"X-Litemall-Token": token},
                            params = {"showType":0,"page":1,"limit":10})
        return resp

    # 获取订单详情
    @classmethod
    def order_detail(cls, token, orderId):
        resp = requests.get(url = PROJECT_DIR + "/wx/order/detail",
                            headers = {"X-Litemall-Token": token},
                            params = {"orderId":orderId})
        return resp

    # 创建订单 - 将购物车中选中的物品
    @classmethod
    def order_submit(cls, token):
        resp = requests.post(url = PROJECT_DIR + "/wx/order/submit",
                             headers = {"X-Litemall-Token": token},
                             json = {"cartId": 0,"addressId": 3,"couponId": -1,
                                     "message": "","grouponRulesId": 0,"grouponLinkId": 0})
        return resp

    # 取消订单
    @classmethod
    def order_cancel(cls, orderId):
        resp = requests.post(url = PROJECT_DIR + "/wx/order/cancel",
                            headers = {"X-Litemall-Token": token},
                            json = {"orderId":orderId})
        return resp

    # 删除订单
    @classmethod
    def order_delete(cls, token, orderId):
        resp = requests.post(url = PROJECT_DIR + "/wx/order/delete",
                             headers = {"X-Litemall-Token": token},
                             json = {"orderId":orderId})
        return resp



# 测试 接口封装是否成功
if __name__ == '__main__':
    user_data = {"username": "user123", "password": "user123"}
    token = GetToken.get_token(user_data)
    # # 获取用户的订单列表
    # resp = OrderApi.order_list(token)
    # print(resp)
    # # 获取订单号为203的订单详情
    # resp = OrderApi.order_detail(token,203)
    # print(resp)
    # 添加购物车 并 创建订单
    data = {"goodsId":1009024,"number":1,"productId":16}
    resp = CartApi().cart_add(data,token)
    print(resp.json())
    resp1 = OrderApi.order_submit(token)
    print(resp1.json())

