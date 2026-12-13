import pytest



class TestCourseDelete:
    @pytest.mark.smoke
    @pytest.mark.del_coursse
    def test_delete_course_success(self, logged_in_client, created_course_id):
        """用例1（正向）：正常删除课程"""
        course_id = created_course_id
        print(f"\n正在删除课程，ID: {course_id}")

        # 1. 发送删除请求
        response = logged_in_client.delete_course(course_id)
        data = response.json()

        # 2. 断言
        assert response.status_code == 200
        assert data["code"] == 200, f"删除失败: {data.get('msg')}"

        # 3. 查证：去查一下这个 ID，肯定查不到了
        query_res = logged_in_client.get_course_by_id(course_id)
        query_data = query_res.json()
        # 通常查询不到，后端的 code 会是非 200（比如 400/404），或者 rows 为空
        # 3. 查证：去查一下这个 ID


        # 打印出来看看后端到底回了啥（大概率能查出数据，但数据里多了一个 isDeleted: 1 的字段）
        print(f"删除后查询的结果：{query_data}")

        # 如果业务是软删除，通常查询结果里的状态会变
        # 或者直接断言查询失败（如果开发修了 bug 的话）
        assert query_data["code"] == 200
        assert query_data["data"].get("isDelete") == 1, f"删除标记未生效: {query_data}"

        # 再确认列表里查不到
        course_name = query_data["data"]["name"]
        list_data = logged_in_client.get_course_list(name=course_name).json()
        assert all(row.get("id") != course_id for row in list_data.get("rows", [])), "列表里还能查到已删除课程"
# import pytest
#
#
# class TestCourseDelete:
#     """删除课程 测试类。"""
#
#     # 先跳过：删除是不可逆操作，确认要执行时删掉下面这行 skip 即可
#     @pytest.mark.skip(reason="删除操作不可逆，确认后再运行（删掉本行即可执行）")
#     def test_delete_earliest_10_courses(self, logged_in_client):
#         """从最早创建时间开始，删除 10 条课程。"""
#         # 1) 查询所有课程（不传参数 = 查全部）
#         list_response = logged_in_client.get_course_list()
#         assert list_response.status_code == 200
#         list_data = list_response.json()
#         all_rows = list_data.get("rows", [])
#
#         # 2) 只保留「有创建时间」的课程，并按创建时间升序排序（最早的在最前面）
#         courses = [row for row in all_rows if row.get("createTime")]
#         courses.sort(key=lambda r: r.get("createTime", "")) #按创建时间升序排列
#
#         # 3) 只取最早的 10 条
#         to_delete = courses[:10]
#         print(f"\n 共 {len(courses)} 条有创建时间的课程，本次删除最早的 {len(to_delete)} 条")
#
#         # 4) 逐条删除
#         deleted = 0
#         for row in to_delete:
#             course_id = row["id"]
#             resp = logged_in_client.delete_course(course_id)
#             assert resp.status_code == 200
#             data = resp.json()
#             assert data["code"] == 200, f"删除课程 id={course_id} 失败：{data.get('msg')}"
#             print(f"   已删除 id={course_id}（创建时间 {row['createTime']}）")
#             deleted += 1
#
#         print(f"   成功删除 {deleted} 条课程")

