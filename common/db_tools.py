# 定义数据库工具类
import pymysql

class DBTools(object):
    # 创建连接 - 类方法。可以直接使用类名调用
    @classmethod
    def __create_conn(clscls):  # 双下划线表示私有方法
        conn = pymysql.connect(host = '192.168.228.130',
                               port = 3306,
                               user = 'litemall',
                               passwd = 'litemall123456',
                               database = 'litemall',
                               charset = 'utf8',
                               autocommit = False
                               )
        return conn

    # 查一条记录
    @classmethod
    def query_one(cls,sql):
        my_conn = None
        my_cursor = None
        try:
            # 创建连接。借助类名，调用 类方法 __create_conn
            my_conn = DBTools.__create_conn()
            my_cursor = my_conn.cursor()
            my_cursor.execute(sql) # 让游标对象 my_cursor 去 执行你传进来的那条 SQL 语句。
            res = my_cursor.fetchone()
        except Exception as err:
            print("查询sql失败:", err)
            res = None
        finally:
            my_cursor.close()
            my_conn.close()
            return res

    # 增删改记录
    @classmethod
    def db_uid(clscls,sql):
        my_conn = None
        my_cursor = None
        try:
            my_conn = DBTools.__create_conn()
            my_cursor  = my_conn.cursor()
            my_cursor.execute(sql)
            print(f'Affected rows:{my_conn.affected_rows()}')
            my_conn.commit() # 提交事务
        except Exception as err:
            print("执行sql失败:", err)
            my_conn.rollback()
        finally:
            my_cursor.close()
            my_conn.close()

if __name__ == '__main__':
    # result = DBTools.query_one("select * from litemall_user where username = 'user123';")
    # print(f'查询语句的结果：{result}')
    DBTools.db_uid("insert into litemall_user (username,password) values('','$2a$10$lTu9qi0hr19OC800Db.eludFr0AXuJUSrMHi/iPYhKRlPFeqJxlye');") # 增加用户
    # DBTools.db_uid("update litemall_user set password = '$2a$10$lTu9qi0hr19OC800Db.eludFr0AXuJUSrMHi/iPYhKRlPFeqJxlye' where username = 'user001';") # 修改用户密码 项目密码使用了加密，直接添加加密后的密码 user23
    # DBTools.db_uid("delete from litemall_user where username = '  ';") # 物理删除
    # DBTools.db_uid("update litemall_user set deleted = 1 where password = '123456';") # 逻辑删除