from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time
from database import Database

class AIAnalyzer:
    def __init__(self):
        self.db = Database()
        self.setup_driver()
    
    def setup_driver(self):
        """设置Firefox浏览器驱动"""
        options = Options()
        # options.add_argument('--headless')  # AI分析时可能需要可视化
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')
        options.add_argument('--window-size=1920,1080')
        
        try:
            self.driver = webdriver.Firefox(options=options)
            self.driver.implicitly_wait(10)
        except Exception as e:
            print(f"AI分析器Firefox驱动初始化失败: {e}")
            self.driver = None
    
    def analyze_content(self, content_id):
        """AI分析内容"""
        if not self.driver:
            print("AI分析器浏览器驱动未初始化")
            return
        
        try:
            # 获取内容信息
            content = self.db.get_content(content_id)
            if not content:
                print(f"内容 {content_id} 不存在")
                return
            
            content_text = content.get('content_text', '')
            title = content.get('title', '')
            
            if not content_text and not title:
                print(f"内容 {content_id} 没有文案或标题")
                return
            
            print(f"开始AI分析内容: {title}")
            
            # 访问豆包AI
            self.driver.get("https://www.doubao.com/")
            time.sleep(3)
            
            # 等待页面加载
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
            
            # 构建分析提示词
            prompt = self.build_analysis_prompt(title, content_text)
            
            # 查找输入框并输入提示词
            try:
                # 尝试多种可能的输入框选择器
                input_selectors = [
                    'textarea[placeholder*="输入"]',
                    'textarea[placeholder*="prompt"]',
                    'textarea',
                    'input[type="text"]',
                    '.chat-input',
                    '.prompt-input'
                ]
                
                input_element = None
                for selector in input_selectors:
                    try:
                        input_element = self.driver.find_element(By.CSS_SELECTOR, selector)
                        if input_element.is_displayed() and input_element.is_enabled():
                            break
                    except:
                        continue
                
                if input_element:
                    # 清空输入框
                    input_element.clear()
                    
                    # 输入提示词
                    input_element.send_keys(prompt)
                    time.sleep(1)
                    
                    # 发送（按回车键）
                    input_element.send_keys(Keys.RETURN)
                    
                    # 等待AI回复
                    time.sleep(10)
                    
                    # 获取AI回复
                    analysis_result = self.extract_ai_response()
                    
                    if analysis_result:
                        # 更新数据库
                        self.db.update_content(content_id, {
                            'viral_reason_analysis': analysis_result,
                            'is_analysis': True
                        })
                        print(f"AI分析完成: {analysis_result[:100]}...")
                    else:
                        print("未能获取AI分析结果")
                else:
                    print("未找到输入框")
                    
            except Exception as e:
                print(f"AI分析过程出错: {e}")
                
        except Exception as e:
            print(f"AI分析内容失败: {e}")
    
    def build_analysis_prompt(self, title, content_text):
        """构建分析提示词"""
        prompt = f"""
请分析以下内容，从爆款原因的角度进行分析：

标题：{title}
文案：{content_text}

请从以下几个方面进行分析：
1. 内容主题和定位
2. 文案结构和表达方式
3. 情感共鸣点
4. 传播价值
5. 用户痛点解决
6. 爆款要素总结

请给出详细的分析报告，帮助理解这个内容为什么能够获得高关注度。
"""
        return prompt.strip()
    
    def extract_ai_response(self):
        """提取AI回复内容"""
        try:
            # 等待AI回复加载
            time.sleep(5)
            
            # 尝试多种可能的回复选择器
            response_selectors = [
                '.ai-response',
                '.chat-message:last-child',
                '.response-content',
                '.message-content',
                '.ai-message',
                'div[class*="response"]',
                'div[class*="message"]'
            ]
            
            for selector in response_selectors:
                try:
                    response_elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    if response_elements:
                        # 获取最后一个回复元素
                        last_response = response_elements[-1]
                        response_text = last_response.text.strip()
                        
                        if response_text and len(response_text) > 50:  # 确保有足够的内容
                            return response_text
                except:
                    continue
            
            # 如果上述选择器都失败，尝试获取页面中最后的大段文本
            try:
                all_text_elements = self.driver.find_elements(By.TAG_NAME, 'div')
                for element in reversed(all_text_elements):
                    text = element.text.strip()
                    if text and len(text) > 100 and '分析' in text:
                        return text
            except:
                pass
            
            return None
            
        except Exception as e:
            print(f"提取AI回复失败: {e}")
            return None
    
    def batch_analyze_contents(self, account_id=None):
        """批量分析内容"""
        try:
            # 获取未分析的内容
            if account_id:
                contents = self.db.get_account_contents(account_id)
            else:
                # 获取所有未分析的内容
                with self.db.connection.cursor() as cursor:
                    sql = "SELECT * FROM content_details WHERE viral_reason_analysis IS NULL OR viral_reason_analysis = ''"
                    cursor.execute(sql)
                    contents = cursor.fetchall()
            
            print(f"开始批量分析 {len(contents)} 个内容")
            
            for content in contents:
                try:
                    self.analyze_content(content['id'])
                    time.sleep(5)  # 避免请求过于频繁
                except Exception as e:
                    print(f"分析内容 {content['id']} 失败: {e}")
                    continue
            
            print("批量分析完成")
            
        except Exception as e:
            print(f"批量分析失败: {e}")
    
    def __del__(self):
        if hasattr(self, 'driver') and self.driver:
            self.driver.quit() 