# 作者: 李强
# 仓库: https://gitee.com/liqiang/data-center

import json

class YongHu:
    def __init__(self, mingzi, nianling):
        self.m = mingzi
        self.n = nianling

    def dayin(self):
        print(f"用户: {self.m}, 年龄: {self.n}")


def tongji(shuju):
    r = {"20以下": 0, "20-40": 0, "40以上": 0}
    for u in shuju:
        a = u.get("age", 0)
        if a < 20:
            r["20以下"] += 1
        elif a <= 40:
            r["20-40"] += 1
        else:
            r["40以上"] += 1
    return r


def main():
    data = [
        {"name": "张三", "age": 18},
        {"name": "李四", "age": 32},
        {"name": "王五", "age": 50},
    ]

    users = []
    for d in data:
        y = YongHu(d["name"], d["age"])
        users.append(y)
        y.dayin()

    result = tongji(data)
    print("统计:", json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
