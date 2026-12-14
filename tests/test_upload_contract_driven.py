# import time
# import pytest
#
#
# class TestContract:
#     """合同管理 测试类。"""
#
#     @pytest.mark.smoke
#     def test_add_and_query_contract(self, logged_in_client, created_course_id):
#         """新增合同 + 查询新增的合同。"""
#         # create_course_id 夹具已创建好一门课，拿它的 id（合同必须挂在一门课上）
#         course_id = created_course_id
#
#         # 1) 准备合同数据（合同编号、手机号用时间戳保证唯一，避免重复）
#         contract_no = f"HT{int(time.time())}"
#         phone = f"138{str(int(time.time()))[-8:]}"  # 拼成 11 位手机号
#
#         print(f"\n 合同编号={contract_no}，手机号={phone}，课程id={course_id}")
#
#         # 2) 新增合同（调用封装好的 add_contract 方法）
#         response = logged_in_client.add_contract(
#             contract_no=contract_no,
#             phone=phone,
#             name="测试客户",
#             subject="6",            # 意向学科
#             course_id=course_id,    # 课程 id（必填）
#             file_name="/profile/upload/test.png",  # 文件名称（必填，占位）
#             channel="0",            # 渠道来源：0=线上活动
#         )
#         assert response.status_code == 200
#         data = response.json()
#         assert data["code"] == 200, f"新增合同失败：{data.get('msg')}"
#         print("   新增合同成功")
#
#         # 3) 按手机号查询，验证合同真的新增成功（调用封装好的 get_contract_list 方法）
#         list_response = logged_in_client.get_contract_list(phone=phone)
#         assert list_response.status_code == 200
#         list_data = list_response.json()
#         assert list_data["code"] == 200
#         assert list_data.get("total", 0) >= 1, "新增的合同没查到"
#         found = list_data["rows"][0]
#         assert found["contractNo"] == contract_no, f"合同编号不对：{found['contractNo']} != {contract_no}"
#         print(f"   查询到合同：合同编号={found['contractNo']}，客户={found['name']}")
#
import os
import time
import pytest


class TestContract:

    @pytest.mark.smoke
    @pytest.mark.add_contract
    def test_add_and_query_contract(self, logged_in_client, created_course_id):
        course_id = created_course_id

        # ==========================================
        # 核心改变在这里：你要上传哪个文件？
        # ==========================================
        # 方法A：直接写死你电脑上的绝对路径（比如放在D盘）
        # my_file_path = r"D:\my_test_files\test_contract.pdf"

        # 方法B：推荐写法！利用当前代码所在的目录，找到同目录下的 data 文件夹里的文件


        # 获取当前测试文件所在目录 (test01/tests)
        current_dir = os.path.dirname(os.path.abspath(__file__))

        # 往上跳一级到根目录，再进入 data 目录
        my_file_path = os.path.join(current_dir, "..", "data", "upload.pdf")

        # 最好转成绝对路径，看起来更清晰（可选）
        my_file_path = os.path.abspath(my_file_path)

        assert os.path.exists(my_file_path), f"找不到你要上传的文件，请检查路径：{my_file_path}"

        # 1. 真实调用上传接口
        upload_response = logged_in_client.upload_file(my_file_path)


        if upload_response.status_code != 200:
            print("\n❌ 上传失败，服务器返回：", upload_response.text)

        assert upload_response.status_code == 200, "上传请求发送失败"
        upload_data = upload_response.json()
        assert upload_data.get("code") == 200, f"上传业务失败：{upload_data.get('msg')}"

        # 👇 拿到服务器返回的真实地址！
        real_file_name = upload_data["fileName"]
        print(f"\n✅ 文件真实上传成功，服务器返回地址：{real_file_name}")

        # 2. 准备合同数据
        contract_no = f"HT{int(time.time())}"
        phone = f"138{str(int(time.time()))[-8:]}"

        # 3. 新增合同（注意：这里传的是 real_file_name，不再是假的！）
        response = logged_in_client.add_contract(
            contract_no=contract_no,
            phone=phone,
            name="测试客户",
            subject="6",
            course_id=course_id,
            file_name=real_file_name,
            channel="0",
        )
        assert response.status_code == 300
        data = response.json()
        assert data["code"] == 200, f"新增合同失败：{data.get('msg')}"
        print("✅ 新增合同成功")

        # 4. 查询验证（代码和之前一样）
        list_response = logged_in_client.get_contract_list(phone=phone)
        list_data = list_response.json()
        assert list_data.get("total", 0) >= 1
        found = list_data["rows"][0]
        assert found["contractNo"] == contract_no
        print(f"✅ 查询到合同，且关联的文件是：{found.get('fileName')}")

# import time
# import os
# import base64
# import tempfile
# import pytest
#
#
# class TestContract:
#     """合同管理 测试类。"""
#
#
#     def test_add_and_query_contract(self, logged_in_client, created_course_id):
#         """上传文件 + 新增合同 + 查询验证。"""
#         # create_course_id 夹具已创建好一门课，拿它的 id（合同必须挂在一门课上）
#         course_id = created_course_id
#
#         # 1) 生成一个临时图片文件用于上传（1x1 PNG）
#         png = base64.b64decode(
#             'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNkYAAAAAYAAjCB0C8AAAAASUVORK5CYII='
#         )
#         with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as f:
#             f.write(png)
#             temp_file = f.name
#
#         # 2) 上传文件，拿到 fileName（上传返回的真实文件地址）
#         upload_response = logged_in_client.upload_file(temp_file)
#         assert upload_response.status_code == 200
#         upload_data = upload_response.json()
#         assert upload_data["code"] == 200, f"上传失败：{upload_data.get('msg')}"
#         file_name = upload_data["fileName"]  # 如 /profile/upload/2026/09/28/xxx.png
#         print(f"\n 上传成功，fileName={file_name}")
#
#         # 3) 准备合同数据（合同编号、手机号用时间戳保证唯一）
#         contract_no = f"HT{int(time.time())}"
#         phone = f"138{str(int(time.time()))[-8:]}"  # 拼成 11 位手机号
#
#         # 4) 新增合同（fileName 用上传返回的真实地址，不再是写死的占位）
#         response = logged_in_client.add_contract(
#             contract_no=contract_no,
#             phone=phone,
#             name="测试客户",
#             subject="6",            # 意向学科
#             course_id=course_id,    # 课程 id（必填）
#             file_name=file_name,    # 文件名称（上传返回的真实地址）
#             channel="0",            # 渠道来源：0=线上活动
#         )
#         assert response.status_code == 200
#         data = response.json()
#         assert data["code"] == 200, f"新增合同失败：{data.get('msg')}"
#         print("   新增合同成功")
#
#         # 5) 按手机号查询，验证合同真的新增成功
#         list_response = logged_in_client.get_contract_list(phone=phone)
#         assert list_response.status_code == 200
#         list_data = list_response.json()
#         assert list_data["code"] == 200
#         assert list_data.get("total", 0) >= 1, "新增的合同没查到"
#         found = list_data["rows"][0]
#         assert found["contractNo"] == contract_no, f"合同编号不对：{found['contractNo']} != {contract_no}"
#         print(f"   查询到合同：合同编号={found['contractNo']}，客户={found['name']}")
#
#         # 6) 清理临时文件
#         os.remove(temp_file)