import pytest
from api.user_login_api import UserLoginApi
from common.read_json_file import read_json_file
from config import BASE_DIR

class TestLiteMallUserLoginParams(object):
    # 读取json文件，获取[(),()]格式数据
    data = read_json_file(BASE_DIR + "/data/login_data.json")

    @pytest.mark.parametrize("desc,req_data,status_code,errno,errmsg", data)
    # 定义通用测试方法 - 测试litemall用户登录接口
    def test_user_login(self,desc,req_data,status_code,errno,errmsg):
        # 调用 自己封装的 api，获取响应结果
        resp = UserLoginApi.login(req_data)
        # 打印查看
        print(desc,":",resp.json())
        # 断言
        assert status_code == resp.status_code
        assert errno == resp.json().get("errno")
        assert errmsg in resp.json().get("errmsg")
