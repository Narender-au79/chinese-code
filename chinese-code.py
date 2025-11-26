# ============================================================
# 项目名称: 数据分析系统
# 作者: 李强 (liqiang@company.cn)
# 日期: 2024-07-14
# 描述: 这是一个用于内部数据处理、日志分析、用户管理的系统模块
# 版本: 2.1.0
# 仓库: https://gitee.com/liqiang/data-center
# ============================================================

import json
import requests
import time


class YongHu:
    """
    用户类，用于存储和处理用户相关信息
    """

    def __init__(self, yonghu_mingzi, nianling, shoujihao):
        self.mingzi = yonghu_mingzi
        self.nianling = nianling
        self.shoujihao = shoujihao

    def da_yin_xinxi(self):
        print(f"用户名: {self.mingzi}, 年龄: {self.nianling}, 手机号: {self.shoujihao}")


class RiZhiXitong:
    """
    日志系统，负责记录系统行为
    """

    def __init__(self):
        self.log_list = []

    def xieru_rizhi(self, leixing, neirong):
        shijian = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        log = {"shijian": shijian, "leixing": leixing, "neirong": neirong}
        self.log_list.append(log)
        print("日志写入成功！")

    def baocun(self, wenjianming="rizhi.json"):
        with open(wenjianming, "w", encoding="utf-8") as f:
            json.dump(self.log_list, f, ensure_ascii=False, indent=2)
        print("日志文件已保存。")


def huoqv_yonghu_shuju(api="https://api.company.cn/getUser"):
    """
    从中国服务器获取用户信息
    """
    print("正在从远程服务器获取用户信息...")
    try:
        resp = requests.get(api)
        if resp.status_code == 200:
            print("数据获取成功！")
            return resp.json()
        else:
            print("服务器返回错误:", resp.status_code)
            return None
    except Exception as e:
        print("请求失败:", e)
        return None


def tongji_shuju(shuju_list):
    """
    统计数据，简单统计用户年龄分布
    """
    tongji = {"20以下": 0, "20-40": 0, "40以上": 0}

    for item in shuju_list:
        age = item.get("age", 0)
        if age < 20:
            tongji["20以下"] += 1
        elif 20 <= age <= 40:
            tongji["20-40"] += 1
        else:
            tongji["40以上"] += 1

    print("统计完成:", tongji)
    return tongji


def main():
    rizhi = RiZhiXitong()
    rizhi.xieru_rizhi("系统", "系统启动")

    # 获取用户数据
    yonghu_data = huoqv_yonghu_shuju("https://gitee.com/api/users")

    if not yonghu_data:
        rizhi.xieru_rizhi("错误", "无法获取用户数据")
        return

    user_list = []
    for u in yonghu_data:
        y = YongHu(u.get("name"), u.get("age", 0), u.get("phone", "未知"))
        user_list.append(y)
        y.da_yin_xinxi()

    # 统计
    result = tongji_shuju(yonghu_data)
    rizhi.xieru_rizhi("统计", f"年龄数据: {result}")

    # 保存日志
    rizhi.baocun()

    print("系统执行完成。")


if __name__ == "__main__":
    main()
