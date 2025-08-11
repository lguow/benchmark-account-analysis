# from bs4 import BeautifulSoup
# import requests
from doctest import debug
import json
from database import Database
from selenium import webdriver
from selenium.common import TimeoutException, NoSuchWindowException, NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time
from anti_detection import stealth_firefox
# 由于browser变量在globals中定义但在本文件中未直接使用,暂时注释此导入
from globals import browser
from utils import Utils

indexUrl = "https://www.doubao.com/chat"

class AIAnalyzer:
    # 分析类，负责分析不同平台账号数据
    def __init__(self):
        self.db = Database()  # 数据库操作实例
        self.account_info = {} # 对标账号信息 Dict
        self.content_data_list = [] # 内容数据 List[Dict]
    # 根据ID采集指定内容数据（抖音）
    def analyze_content(self, id,logger):
         # 从数据库获取账号信息
        content = self.db.get_content(id)
        if not content:
            logger.error(f"账号 {id} 不存在")
            return
        # 提取平台和主页URL
        content_url = content['content_url']
        # 初始化浏览器
        global browser
        if(browser is None):
            browser = stealth_firefox()
        # 加载登录页面
        browser.get(indexUrl)
        # browser.get('http://127.0.0.1:3000/test')
        # 等待页面加载完成
        try:
            # <div class="flow-web-root-outlet"></div>
            WebDriverWait(browser, 30).until(
                EC.presence_of_element_located((By.CLASS_NAME, 'semi-input-textarea-autosize'))
            )
        except TimeoutException:
            logger.error("页面加载超时")
            return
        # time.sleep(30) # 等待150秒
        try:
            search_text = content_url + "提取文案，给出爆款原因分析。以JSON格式返回{“文案”：“xxxx”,“爆款原因分析”:“XXX”}"
            # 通过name属性选择文本框元素，并设置内容
            browser.find_element(By.CLASS_NAME, 'semi-input-textarea-autosize').send_keys(search_text)
            # 查找id为flow-end-msg-send的元素，这是发送按钮
            send_button = browser.find_element(By.ID, "flow-end-msg-send")
            send_button.click()
            logger.info("等待AI回复中...")    
        
            time.sleep(30) # 等待30秒AI的思考时间
            # time.sleep(3) 
            anwer =  browser.find_element(By.CLASS_NAME, 'paragraph-element').text.strip()
            logger.info(f"回复内容-----1: {anwer}")
            # 这里等待AI回复，隔3秒获取一次，判断两次anwer_json的长度是否变化
            # 如果没变化了，说明回复结束了
            old_len = len(anwer)
            while True:
                time.sleep(3)
                anwer =  browser.find_element(By.CLASS_NAME, 'paragraph-element').text.strip()
                logger.info(f"回复内容-----2: {anwer}")
                if len(anwer) == old_len:
                    break
                old_len = len(anwer)

         # 把JSON 字符串转换为字典
            anwer_json = json.loads(anwer)
            logger.info(f"回复内容-----3: {anwer}")
            #  dict.get()、 # 获取键对应的值
            logger.info(f"文案: {anwer_json.get('文案')}")
            logger.info(f"爆款原因分析: {anwer_json.get('爆款原因分析')}")
            content_data = {
                'content_text': anwer_json.get('文案'),
                'viral_reason_analysis': anwer_json.get('爆款原因分析')
            }
             # 更新视频信息到数据库
            self.db.update_content(id, content_data)
            # 关闭浏览器
            # browser.get("http://127.0.0.1:3000")
        except NoSuchElementException:
            logger.error("描述元素未找到")


    # 关闭浏览器
    def close_browser(self):
        global browser
        browser.quit()
        # 重置浏览器实例
        browser = None

    # 关闭数据库连接
    def close(self):
        self.db.close()

    # 数据测试
    def test_data(self):
      
        # 测试数据插入
        self.db.add_content(account_id, self.content_data_list)
    
    

