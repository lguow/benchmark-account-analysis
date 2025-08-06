from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from bs4 import BeautifulSoup
import time
import re
from datetime import datetime
from database import Database

class Crawler:
    # 爬虫类，负责采集不同平台账号数据
    def __init__(self):
        self.db = Database()  # 数据库操作实例
        self.setup_driver()   # 初始化浏览器驱动
    
    def setup_driver(self):
        # 配置并启动Firefox无头浏览器驱动
        options = Options()
        options.add_argument('--headless')  # 无头模式
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')
        options.add_argument('--window-size=1920,1080')
        
        # 设置用户代理
        options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:130.0) Gecko/20100101 Firefox/130.0')
        
        try:
            self.driver = webdriver.Firefox(options=options)
            self.driver.implicitly_wait(10)
        except Exception as e:
            print(f"Firefox驱动初始化失败: {e}")
            self.driver = None
    
    def collect_account_data(self, account_id):
        # 根据账号ID采集对应平台的账号数据
        if not self.driver:
            print("浏览器驱动未初始化")
            return
        
        try:
            account = self.db.get_account(account_id)
            if not account:
                print(f"账号 {account_id} 不存在")
                return
            
            platform = account['platform']
            homepage_url = account['homepage_url']
            
            print(f"开始采集账号数据: {platform} - {homepage_url}")
            
            if platform == '抖音':
                self.collect_douyin_account(account_id, homepage_url)
            elif platform == '快手':
                self.collect_kuaishou_account(account_id, homepage_url)
            elif platform == '小红书':
                self.collect_xiaohongshu_account(account_id, homepage_url)
            else:
                print(f"不支持的平台类型: {platform}")
                
        except Exception as e:
            print(f"采集账号数据失败: {e}")
    
    def collect_douyin_account(self, account_id, homepage_url):
        """采集抖音账号数据"""
        try:
            self.driver.get(homepage_url)
            time.sleep(3)
            
            # 等待页面加载
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
            
            # 获取页面源码
            page_source = self.driver.page_source
            soup = BeautifulSoup(page_source, 'html.parser')
            
            # 提取账号信息
            account_data = {}
            
            # 昵称
            try:
                nickname_elem = soup.find('h1', class_='account-name') or soup.find('span', class_='nickname')
                if nickname_elem:
                    account_data['nickname'] = nickname_elem.get_text().strip()
            except:
                pass
            
            # 粉丝数
            try:
                followers_elem = soup.find('span', string=re.compile(r'粉丝'))
                if followers_elem:
                    followers_text = followers_elem.get_text()
                    followers_count = re.search(r'(\d+)', followers_text)
                    if followers_count:
                        account_data['followers_count'] = int(followers_count.group(1))
            except:
                pass
            
            # 获赞数
            try:
                likes_elem = soup.find('span', string=re.compile(r'获赞'))
                if likes_elem:
                    likes_text = likes_elem.get_text()
                    likes_count = re.search(r'(\d+)', likes_text)
                    if likes_count:
                        account_data['likes_count'] = int(likes_count.group(1))
            except:
                pass
            
            # 作品数
            try:
                works_elem = soup.find('span', string=re.compile(r'作品'))
                if works_elem:
                    works_text = works_elem.get_text()
                    works_count = re.search(r'(\d+)', works_text)
                    if works_count:
                        account_data['works_count'] = int(works_count.group(1))
            except:
                pass
            
            # 简介
            try:
                desc_elem = soup.find('div', class_='account-desc') or soup.find('p', class_='description')
                if desc_elem:
                    account_data['description'] = desc_elem.get_text().strip()
            except:
                pass
            
            # 计算更新频率（这里简化处理）
            account_data['update_frequency'] = '每日'
            account_data['collect_date'] = datetime.now().date()
            
            # 更新数据库
            self.db.update_account(account_id, account_data)
            
            # 采集内容详情
            self.collect_douyin_contents(account_id)
            
        except Exception as e:
            print(f"采集抖音账号数据失败: {e}")
    
    def collect_kuaishou_account(self, account_id, homepage_url):
        """采集快手账号数据"""
        try:
            self.driver.get(homepage_url)
            time.sleep(3)
            
            # 等待页面加载
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
            
            page_source = self.driver.page_source
            soup = BeautifulSoup(page_source, 'html.parser')
            
            account_data = {}
            
            # 提取快手账号信息（类似抖音的处理方式）
            try:
                nickname_elem = soup.find('h1', class_='user-name') or soup.find('span', class_='nickname')
                if nickname_elem:
                    account_data['nickname'] = nickname_elem.get_text().strip()
            except:
                pass
            
            # 其他字段类似处理...
            account_data['update_frequency'] = '每日'
            account_data['collect_date'] = datetime.now().date()
            
            self.db.update_account(account_id, account_data)
            self.collect_kuaishou_contents(account_id)
            
        except Exception as e:
            print(f"采集快手账号数据失败: {e}")
    
    def collect_xiaohongshu_account(self, account_id, homepage_url):
        """采集小红书账号数据"""
        try:
            self.driver.get(homepage_url)
            time.sleep(3)
            
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
            
            page_source = self.driver.page_source
            soup = BeautifulSoup(page_source, 'html.parser')
            
            account_data = {}
            
            # 提取小红书账号信息
            try:
                nickname_elem = soup.find('h1', class_='user-name') or soup.find('span', class_='nickname')
                if nickname_elem:
                    account_data['nickname'] = nickname_elem.get_text().strip()
            except:
                pass
            
            # 其他字段类似处理...
            account_data['update_frequency'] = '每日'
            account_data['collect_date'] = datetime.now().date()
            
            self.db.update_account(account_id, account_data)
            self.collect_xiaohongshu_contents(account_id)
            
        except Exception as e:
            print(f"采集小红书账号数据失败: {e}")
    
    def collect_douyin_contents(self, account_id):
        """采集抖音内容详情"""
        try:
            # 查找内容列表
            content_elements = self.driver.find_elements(By.CSS_SELECTOR, '.video-item')
            
            for element in content_elements[:10]:  # 限制采集前10个内容
                try:
                    content_data = {}
                    
                    # 获取内容链接
                    link_elem = element.find_element(By.CSS_SELECTOR, 'a')
                    content_data['content_url'] = link_elem.get_attribute('href')
                    
                    # 获取标题
                    title_elem = element.find_element(By.CSS_SELECTOR, '.title')
                    content_data['title'] = title_elem.text.strip()
                    
                    # 获取点赞数
                    try:
                        likes_elem = element.find_element(By.CSS_SELECTOR, '.likes-count')
                        likes_text = likes_elem.text
                        likes_count = re.search(r'(\d+)', likes_text)
                        if likes_count:
                            content_data['likes_count'] = int(likes_count.group(1))
                    except:
                        content_data['likes_count'] = 0
                    
                    # 其他数据类似处理...
                    content_data['comments_count'] = 0
                    content_data['collects_count'] = 0
                    content_data['shares_count'] = 0
                    content_data['publish_time'] = datetime.now()
                    
                    # 保存到数据库
                    self.db.add_content(account_id, content_data)
                    
                except Exception as e:
                    print(f"采集单个内容失败: {e}")
                    continue
                    
        except Exception as e:
            print(f"采集抖音内容失败: {e}")
    
    def collect_kuaishou_contents(self, account_id):
        """采集快手内容详情"""
        # 类似抖音的处理方式
        pass
    
    def collect_xiaohongshu_contents(self, account_id):
        """采集小红书内容详情"""
        # 类似抖音的处理方式
        pass
    
    def __del__(self):
        if hasattr(self, 'driver') and self.driver:
            self.driver.quit()