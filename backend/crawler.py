# from bs4 import BeautifulSoup
# import requests
from datetime import datetime
from database import Database
from flask import jsonify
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


class Crawler:
    # 爬虫类，负责采集不同平台账号数据
    def __init__(self):
        self.db = Database()  # 数据库操作实例
        self.account_info = {} # 对标账号信息 Dict
        self.content_data_list = [] # 内容数据 List[Dict]

    # 根据账号ID采集对应平台的账号数据（抖音）
    def collect_account_data(self, account_id,logger):
        # 从数据库获取账号信息
        account = self.db.get_account(account_id)
        if not account:
            print(f"账号 {account_id} 不存在")
            return
        # 提取平台和主页URL
        id = account['id']
        platform = account['platform']
        homepage_url = account['homepage_url']
        # 初始化浏览器
        global browser
        if(browser is None):
            browser = stealth_firefox()
        # 加载登录页面
        browser.get(homepage_url)
        # 等待页面加载完成
        try:
            WebDriverWait(browser, 30).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, '[data-e2e="user-info"]'))
            )
        except TimeoutException:
            logger.error("页面加载超时")
            return
        try:
           # 提取用户信息
           user_info = browser.find_element(By.CSS_SELECTOR, '[data-e2e="user-info"]')
           # 用户名
           nickname = user_info.find_element(By.TAG_NAME, "h1").text
           # 粉丝数
           followers_count = user_info.find_element(By.CSS_SELECTOR, "div[data-e2e='user-info-fans'] > div:nth-child(2)").text
           # 获赞数
           likes_count = user_info.find_element(By.CSS_SELECTOR, '[data-e2e="user-info-like"]').text.split("\n")[-1]
           # 抖音号
           account_id = user_info.find_element(By.XPATH, '//span[contains(text(), "抖音号：")]').text.replace("抖音号：", "")
           # 简介
           description = user_info.find_element(By.CSS_SELECTOR, '[data-e2e="user-info"] > div:nth-of-type(3)').text
           # description = description.text if description else "暂无简介"
           # 作品数
           works_count = browser.find_element(By.CSS_SELECTOR, '[data-e2e="user-tab-count"]').text.split("\n")[-1]
           # 打印数据
           logger.info(f"用户名: {nickname}")
           logger.info(f"粉丝数: {followers_count}")
           logger.info(f"获赞数: {likes_count}")
           logger.info(f"抖音号: {account_id}")
           logger.info(f"作品数: {works_count}")
           logger.info(f"简介: {description}")
           self.account_info = {
               "nickname": nickname,
               "followers_count": Utils.chinese_num_to_int(followers_count),
               "likes_count": Utils.chinese_num_to_int(likes_count),
               "works_count": Utils.chinese_num_to_int(works_count),
               "account_id": account_id,    
               "description": description,
               "collect_date": datetime.now().strftime("%Y-%m-%d"),
           }
           # 保存账号信息到数据库
           self.db.update_account(id, self.account_info)

        except Exception as e:
            logger.error(f"Error occurred while scraping data: {e}")
        # 等待用户手动登录
        time.sleep(6)
        scroll_count = 0
        while True:
            # 最后一个视频位置
            last_pos = "document.querySelector('[data-e2e=\"scroll-list\"]').querySelectorAll('li')[document.querySelector('[data-e2e=\"scroll-list\"]').querySelectorAll('li').length-1].scrollIntoView({behavior: 'smooth', block: 'end'})"
            # 滚动到当前页面底部
            browser.execute_script(last_pos)
            scroll_count += 1
            logger.info(f"第{scroll_count}次滚动")
            # 等待新内容加载
            time.sleep(2)  # 调整等待时间
            browser.execute_script(last_pos)
            # 滚动30次
            if scroll_count == 2:
                break
        time.sleep(2)
        # 提取视频列表DOM
        video_list_doms = browser.find_element(By.CSS_SELECTOR, '[data-e2e="scroll-list"]').find_elements(By.TAG_NAME, 'li')
        # 提取视频信息结果列表
        for li in video_list_doms:
            try:
                # 定位视频卡片元素
                video_card = li.find_element(By.CSS_SELECTOR, 'a[href^="/video/"]')
                # 1. 提取视频链接（相对路径）
                content_url = video_card.get_attribute("href")  # 获取完整路径需要拼接域名
                # 2. 提取获赞数 - 使用 author-card-user-video-like 定位
                likes_count = video_card.find_element(
                    By.CSS_SELECTOR, '[class*="author-card-user-video-like"] span:last-child'
                ).text
                # 3. 提取标题 - 不使用类名，改用结构定位
                title = video_card.find_elements(By.TAG_NAME, "p")[1].text
                # 存list
                self.content_data_list.append({
                    "benchmark_accounts_id": id,
                    "content_url": content_url,
                    "title": title,
                    "likes_count": Utils.chinese_num_to_int(likes_count),
                })
                logger.info(f"视频链接: {content_url}")
                logger.info(f"获赞数: {likes_count}")
                logger.info(f"标题: {title}")
            except Exception as e:
                logger.error(f"Error occurred while scraping data: {e}")
                pass

        # 保存视频信息到数据库
        self.db.add_contents(account_id, self.content_data_list)
        # 关闭浏览器
        browser.get("http://127.0.0.1:3000")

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
    
    

