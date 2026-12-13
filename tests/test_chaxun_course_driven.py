import pytest

class TestCourseChaxun:
    SINGLE_QUERY_CASES = [
        ("按课程名称查询",{"name": "自动化测试实战课"}),
        ("按课程学科查询",{"subject": ""}),
        ("按适用人群查询",{"applicable_person": "2"}),
        ("按课程价格查询",{"price": 888}),
    ]
    # 2. 参数化装饰器（自动化跑多组数据的魔法）
    # @pytest.mark.parametrize：告诉 Pytest，把 SINGLE_QUERY_CASES 里的数据一条条喂给下面的测试函数
    # "desc, params"：对应测试函数的参数名（接收描述和字典）
    # ids=[case[0] for case in SINGLE_QUERY_CASES]：这是一个列表推导式，提取出所有的“描述”（比如"按课程名称查询"）。
    # 这样在测试报告里，就会显示这几句中文，而不是枯燥的 test_case0。
    @pytest.mark.parametrize(
        "desc, params",
        SINGLE_QUERY_CASES,
        ids=[case[0] for case in SINGLE_QUERY_CASES],
    )
    # 3. 测试函数
    # logged_in_client：Pytest 自动注入的夹具（已经自动登录并带着 Token 的客户端）
    # desc、params：Pytest 自动从上面的参数化列表里取出来喂给我们的
    def test_query_single_condition(self, logged_in_client, desc, params):
        print(f"\n {desc}")
    # 4. 发送请求（神仙操作：**params）
    # 这里的 **params 是 Python 的“字典解包”。
    # 如果 params 是 {"name": "自动课"}，那 get_course_list(**params) 就等于 get_course_list(name="自动课")
        response = logged_in_client.get_course_list(**params)
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["msg"] == "查询成功"
    # 第三层：数据断言（核心）
    # data.get("rows", []) 意思是：去 data 里找 rows 列表，如果没找到就返回空列表 [] 防报错
    # 断言：查出来的 rows 列表长度必须大于 0。如果等于 0，测试失败，并抛出后面的中文提示。
        assert len(data.get("rows", [])) > 0,f"{desc}, 没有查到数据"
        print(f" 查到{data.get('total')} 条")
