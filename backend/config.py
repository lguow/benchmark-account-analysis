import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # 配置类，读取环境变量，提供数据库、Flask和浏览器驱动配置
    DB_HOST = os.getenv('DB_HOST', 'localhost')  # 数据库主机
    DB_USER = os.getenv('DB_USER', 'root')      # 数据库用户名
    DB_PASSWORD = os.getenv('DB_PASSWORD', 'root')  # 数据库密码
    DB_NAME = os.getenv('DB_NAME', 'benchmark_analysis')  # 数据库名
    
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')  # Flask环境
    FLASK_DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'  # 是否开启调试模式
    
    FIREFOX_DRIVER_PATH = os.getenv('FIREFOX_DRIVER_PATH', 'geckodriver-v0.36.0-win64/geckodriver.exe')  # Firefox驱动路径