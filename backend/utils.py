# 工具类
class Utils:
    @staticmethod
    def chinese_num_to_int(s):
        if '万' in s:
            return int(float(s.replace('万', '')) * 10000)
        return int(s)

# 示例用法
# if __name__ == "__main__":
#     print(Utils.chinese_num_to_int('176.6万'))  # 输出: 1766000 (小数部分会被保留)
