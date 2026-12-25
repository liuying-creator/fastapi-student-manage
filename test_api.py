import requests

base_url = "http://127.0.0.1:8000"

def test_add():
    resp = requests.post(f"{base_url}/student/add", json={
        "name": "张三",
        "age": 20,
        "major": "计算机科学"
    })
    print("新增：", resp.json())

def test_list():
    resp = requests.get(f"{base_url}/student/list")
    print("列表：", resp.json())

def test_get():
    resp = requests.get(f"{base_url}/student/1")
    print("查询单个：", resp.json())

def test_update():
    resp = requests.put(f"{base_url}/student/1", json={
        "name": "张三",
        "age": 21,
        "major": "软件工程"
    })
    print("修改：", resp.json())

def test_delete():
    resp = requests.delete(f"{base_url}/student/1")
    print("删除：", resp.json())

if __name__ == "__main__":
    test_add()
    test_list()
    test_get()
    test_update()
    test_list()
    test_delete()
    test_list()
