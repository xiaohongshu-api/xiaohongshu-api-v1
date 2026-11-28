# 彩色打印工具
class PrintColor:
    # 重置颜色
    END = "\033[0m"
    # 基础颜色
    RED = "\033[31m"      # 红色
    GREEN = "\033[32m"    # 绿色
    YELLOW = "\033[33m"   # 黄色
    BLUE = "\033[34m"     # 蓝色
    PURPLE = "\033[35m"   # 紫色
    CYAN = "\033[36m"     # 青色
    WHITE = "\033[37m"    # 白色

    @staticmethod
    def red(msg):
        print(f"{PrintColor.RED}{msg}{PrintColor.END}")

    @staticmethod
    def green(msg):
        print(f"{PrintColor.GREEN}{msg}{PrintColor.END}")

    @staticmethod
    def yellow(msg):
        print(f"{PrintColor.YELLOW}{msg}{PrintColor.END}")

    @staticmethod
    def blue(msg):
        print(f"{PrintColor.BLUE}{msg}{PrintColor.END}")

    @staticmethod
    def purple(msg):
        print(f"{PrintColor.PURPLE}{msg}{PrintColor.END}")

    @staticmethod
    def cyan(msg):
        print(f"{PrintColor.CYAN}{msg}{PrintColor.END}")


# ========== 使用示例 ==========
if __name__ == "__main__":
    PrintColor.red("【错误提示】执行失败")
    PrintColor.green("【成功提示】运行正常")
    PrintColor.yellow("【警告提示】请注意")
    PrintColor.blue("【普通信息】日志内容")
    PrintColor.purple("紫色文字")
    PrintColor.cyan("青色文字")