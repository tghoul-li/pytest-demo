import requests
import json

# 1. 定义接口地址
url_captchaImage = "https://kdtx-test.itheima.net/api/captchaImage"

# 2. 定义请求头（如果接口不需要 token，可以省略 headers）
headers = {
    "User-Agent": "Mozilla/5.0 (Linux; Android 16; Pixel 10) AppleWebKit/537.36 (KHTML, like Gecko) Edg/156.0.0.0 Mobile Safari/537.36",
}

# 3. 发送请求（GET请求）
response = requests.get(url=url_captchaImage, headers=headers)

# 4. 检查响应状态码（可选，但建议加上，防报错）
if response.status_code == 200:
    # 【核心步骤】将返回的 JSON 字符串转换为 Python 字典 (dict)
    res_dict = response.json()

    print("转换成功！数据类型是：", type(res_dict))
    print("打印字典内容：", res_dict)

    # 5. 从字典中提取你想要的字段
    # 假设返回的数据结构是 {"code": 200, "msg": "操作成功", "data": {...}}
    if res_dict.get("code") == 200:
        # 提取具体的业务数据
        data = res_dict.get("uuid")
        print("具体业务数据：", data)
else:
    print("请求失败，状态码：", response.status_code)

url_login = "https://kdtx-test.itheima.net/api/login"

# 3. 准备登录的请求头（要告诉后端我们传的是 JSON）
login_headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0 Safari/537.36",
    "Content-Type": "application/json"
}

# 4. 准备登录的数据 (Payload)

login_data = {
    "username": "admin",  # 你的测试账号
    "password": "HM_2023_test",  # 你的测试密码
    "code": "2",  # 这里填万能验证码或者真实的验证码
    "uuid": data  # 把第一步拿到的 uuid 传进去
}

# 5. 发送 POST 请求 (注意用 json= 参数，不用 data=)
res_login = requests.post(url=url_login, headers=login_headers, json=login_data)

# 6. 判断并提取结果
if res_login.status_code == 200:
    try:
        res_login_dict = res_login.json()
        print("登录接口返回的数据：", res_login_dict)
    #     # 提取后端返回的 token
        token = res_login_dict.get("token")
        print(f"登录成功！提取到的 token 是: {token[:20]}")
    except:
        print(f"登录业务失败，提示信息: {res_login_dict.get('msg')}")
#新增课程
url_addcos = "https://kdtx-test.itheima.net/api/clues/course"

addcos_headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0 Safari/537.36",
    "Content-Type": "application/json",
    "Authorization": token
}
addcos_data = {
    "name": "测试提升课101",
    "subject": "6",
    "price": 899,
    "applicablePerson": "2",
    "info": "测试提升课101"
}
res_addcos = requests.post(url=url_addcos,json=addcos_data,headers=addcos_headers)
if res_addcos.status_code == 200:
    try:
        add_data = res_addcos.json()
        print(f"code:{add_data["code"]}")
        print(f"msg:{add_data["msg"]}")
        add_name = addcos_data["name"]
        add_subject = addcos_data["subject"]
    except Exception as e:
        print(f"新增失败,提示信息:{e}")

#查询新增
utl_selcos = "https://kdtx-test.itheima.net/api/clues/course/list"
selcos_headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0 Safari/537.36",
    "Content-Type": "application/json",
    "Authorization": token
}
selcos_data = {
    "name":add_name,
    "subject":add_subject
}
res_selcos = requests.get(url=utl_selcos,json=selcos_data,headers=selcos_headers)
if res_selcos.status_code == 200:
    try:
        sel_data = res_selcos.json()
        print(f"code:{sel_data["code"]}")
        print(f"msg:{sel_data["msg"]}")
        print(f"查询新增的课程是:{sel_data["rows"]}")
    except:
        print(f"")