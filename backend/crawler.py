from bs4 import BeautifulSoup
import time
import re
import requests
from bs4 import BeautifulSoup
from datetime import datetime
from database import Database

from flask import jsonify
from selenium import webdriver
from selenium.common import TimeoutException, NoSuchWindowException, NoSuchElementException
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import os
import time
import re


class Crawler:
    # 爬虫类，负责采集不同平台账号数据
    def __init__(self):
        self.db = Database()  # 数据库操作实例
        
        

     
    # 根据账号ID采集对应平台的账号数据
    def collect_account_data(self, account_id,logger):
        # 从数据库获取账号信息
        account = self.db.get_account(account_id)
        if not account:
            print(f"账号 {account_id} 不存在")
            return
        # 提取平台和主页URL
        platform = account['platform']
        homepage_url = account['homepage_url']
        current_dir = os.path.dirname(os.path.abspath(__file__))
        path = os.path.join(current_dir, 'geckodriver-v0.36.0-win64', 'geckodriver.exe')
        service = Service(executable_path=path)
        browser = webdriver.Firefox(service=service)
        # 加载登录页面
        browser.get(homepage_url)

        time.sleep(30)  # 等待页面加载完成
        try:
           # 用户名（通常 h1 是用户名）
           username = browser.find_element(By.CSS_SELECTOR, '[data-e2e="user-info"]').find_element(By.TAG_NAME, "h1").text

           fans = browser.find_element(By.CSS_SELECTOR, '[data-e2e="user-info-fans"]').text.split("\n")[-1]
           # 获赞数（通过 data-e2e="user-info-like" 定位）
           likes = browser.find_element(By.CSS_SELECTOR, '[data-e2e="user-info-like"]').text.split("\n")[-1]
           # 抖音号（通常包含 "抖音号：" 的 span）
           douyin_id = browser.find_element(By.XPATH, '//span[contains(text(), "抖音号：")]').text.replace("抖音号：", "")
           # 简介（通常在一个 div 里，可以找包含特定关键词的文本）
        #    bio_element = browser.find_element(By.CSS_SELECTOR, '[data-e2e="user-info"]').find_element(By.XPATH, '//div[contains(text(), "点击下方")]')
        #    bio = bio_element.text if bio_element else "暂无简介"
           # 返回数据
           logger.info(f"用户名: {username}")
           logger.info(f"粉丝数: {fans}")
           logger.info(f"获赞数: {likes}")
           logger.info(f"抖音号: {douyin_id}")
        #    logger.info(f"简介: {bio}")

        except Exception as e:
            logger.error(f"Error occurred while scraping data: {e}")
        # var lis = document.querySelector('[data-e2e="scroll-list"]').querySelectorAll('li')
        # document.querySelector('[data-e2e="scroll-list"]').querySelectorAll('li')[document.querySelector('[data-e2e="scroll-list"]').querySelectorAll('li').length-1].scrollIntoView({behavior: "smooth", block: "end"})
        # last_height = browser.execute_script("return document.body.scrollHeight")
        # logger.info(f"last_height: {last_height}")
        num = 0
        while True:
            # last_height = browser.execute_script("return document.body.scrollHeight")
            last_li = "document.querySelector('[data-e2e=\"scroll-list\"]').querySelectorAll('li')[document.querySelector('[data-e2e=\"scroll-list\"]').querySelectorAll('li').length-1].scrollIntoView({behavior: 'smooth', block: 'end'})"
            # 滚动到当前页面底部
            browser.execute_script(last_li)
            num += 1
            logger.info(f"第{num}次滚动")
            
            # 等待新内容加载
            time.sleep(3)  # 调整等待时间
            
            # 计算新的滚动高度，如果和上一次一样，说明到底了
            browser.execute_script(last_li)
            
            if num == 3:
                break
        lis = browser.find_element(By.CSS_SELECTOR, '[data-e2e="scroll-list"]').find_elements(By.TAG_NAME, 'li')
        list = []
        for li in lis:
            # 定位视频卡片元素
            video_card = li.find_element(By.CSS_SELECTOR, 'a[href^="/video/"]')

            # 1. 提取视频链接（相对路径）
            video_path = video_card.get_attribute("href")  # 获取完整路径需要拼接域名
            # full_url = f"https://www.douyin.com{video_path}"

            # 2. 提取获赞数 - 使用 author-card-user-video-like 定位
            like_count = video_card.find_element(
                By.CSS_SELECTOR, '[class*="author-card-user-video-like"] span:last-child'
            ).text

            # 3. 提取标题 - 不使用类名，改用结构定位
            title = video_card.find_elements(By.TAG_NAME, "p")[1].text
            # [2025-08-07 00:51:29,072] INFO in crawler: 视频链接: https://www.douyin.comhttps://www.douyin.com/video/7494258231431253287
            # [2025-08-07 00:51:29,073] INFO in crawler: 获赞数: 954
            # [2025-08-07 00:51:29,073] INFO in crawler: 标题:
            # 存list
            list.append({
                "视频链接": video_path,
                "获赞数": like_count,
                "标题": title,
            })
            logger.info(f"视频链接: {video_path}")
            logger.info(f"获赞数: {like_count}")
            logger.info(f"标题: {title}")


        # return jsonify({'success': True, 'data': list})
        # return {
        #     "用户名": username,
        #     "粉丝数": fans,
        #     "获赞数": likes,
        #     "抖音号": douyin_id,
        #     "简介": bio
        # } 
     

        
        # # 发送GET请求
        # response = requests.get(homepage_url, headers=headers)
        # response.raise_for_status()  # 检查请求是否成功
        # # 解析HTML内容
        # soup = BeautifulSoup(response.text, 'html.parser')
        # print(soup)
        # # 提取账号信息
        # # arnSiSbK
        # # 查找所有class为'arnSiSbK'的 span 元素（包含电影信息）
        # account_info = soup.find_all('span', class_='arnSiSbK')
        # # 打印提取到的元素
        # for item in account_info:
        #     print(item.text)

        # account_info = {
        #     'account_id': account_id,
        #     'platform': platform,
        #     'homepage_url': homepage_url,
        #     'username': None,
        #     'nickname': None,
        #     'avatar_url': None,
        #     'followers_count': None,
        #     'following_count': None,
        #     'total_likes_count': None,
        #     'total_posts_count': None,
        #     'bio': None,
        #     'created_at': datetime.now(),
        #     'updated_at': datetime.now()
        # }


        # account = self.db.get_account(account_id)
        # if not account:
        #     print(f"账号 {account_id} 不存在")
        #     return
        
        # platform = account['platform']
        # homepage_url = account['homepage_url']
        
        # print(f"开始采集账号数据: {platform} - {homepage_url}")
        
        # if platform == '抖音':
        #     self.collect_douyin_account(account_id, homepage_url)
        # elif platform == '快手':
        #     self.collect_kuaishou_account(account_id, homepage_url)
        # elif platform == '小红书':
        #     self.collect_xiaohongshu_account(account_id, homepage_url)
        # else:
        #     print(f"不支持的平台类型: {platform}")
        # self.db.close()
        # print(f"账号数据采集完成: {platform} - {homepage_url}")



    
    

