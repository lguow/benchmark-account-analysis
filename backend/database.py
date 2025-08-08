import pymysql
import os
from datetime import datetime
from dotenv import load_dotenv
from dbutils.pooled_db import PooledDB

load_dotenv()

class Database:
    # 类级别的连接池对象
    _connection_pool = None
    def __init__(self):
        # 初始化连接池（如果尚未创建）
        if Database._connection_pool is None:
            Database._initialize_pool()
        self.connection = Database._connection_pool.connection()
        self.init_tables()
    
    @classmethod
    def _initialize_pool(cls):
        """初始化数据库连接池"""
        cls._connection_pool = PooledDB(
            creator=pymysql,
            maxconnections=10,  # 连接池最大连接数
            mincached=2,        # 初始空闲连接数
            blocking=True,      # 连接池满时阻塞等待
            host=os.getenv('DB_HOST', 'localhost'),
            user=os.getenv('DB_USER', 'root'),
            password=os.getenv('DB_PASSWORD', 'root'),
            database=os.getenv('DB_NAME', 'benchmark_analysis'),
            charset='utf8mb4',
            cursorclass=pymysql.cursors.DictCursor
        )
    
    def _reconnect(self):
        """重新获取数据库连接"""
        if self.connection:
            self.connection.close()
        self.connection = Database._connection_pool.connection()
    
    def init_tables(self):
        """初始化数据库表，创建对标账号表和内容详情表"""
        try:
            with self.connection.cursor() as cursor:
                # 创建对标账号表
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS benchmark_accounts (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        platform VARCHAR(50) NOT NULL COMMENT '平台类型',
                        homepage_url VARCHAR(500) NOT NULL COMMENT '主页链接',
                        nickname VARCHAR(100) COMMENT '昵称',
                        followers_count INT DEFAULT 0 COMMENT '粉丝数',
                        likes_count INT DEFAULT 0 COMMENT '获赞数',
                        account_id VARCHAR(100) COMMENT '账号ID',
                        description TEXT COMMENT '简介',
                        works_count INT DEFAULT 0 COMMENT '作品数',
                        update_frequency VARCHAR(50) COMMENT '更新频率',
                        collect_date DATE COMMENT '采集日期',
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
                    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='对标账号表'
                """)
                
                # 创建内容详情表
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS content_details (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        benchmark_accounts_id INT COMMENT '对标账号ID',
                        account_id VARCHAR(100) COMMENT '账号ID',
                        content_url VARCHAR(500) COMMENT '内容页链接',
                        title TEXT COMMENT '标题',
                        description TEXT COMMENT '简介',
                        content_text TEXT COMMENT '文案',
                        likes_count INT DEFAULT 0 COMMENT '点赞数',
                        comments_count INT DEFAULT 0 COMMENT '评论数',
                        collects_count INT DEFAULT 0 COMMENT '收藏数',
                        shares_count INT DEFAULT 0 COMMENT '转发数',
                        publish_time DATETIME COMMENT '发布时间',
                        viral_reason_analysis TEXT COMMENT '爆款原因分析',
                        is_analysis BOOLEAN DEFAULT FALSE COMMENT '是否已AI分析',
                        collect_date DATE COMMENT '采集日期',
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                        FOREIGN KEY (benchmark_accounts_id) REFERENCES benchmark_accounts(id) ON DELETE CASCADE
                    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='内容详情表'
                """)
                # 外键约束,关联benchmark_accounts表的account_id字段,当主表记录删除时级联删除子表记录
                self.connection.commit()
        except pymysql.err.OperationalError as e:
            if e.args[0] in (2006, 2013):  # 连接断开错误码
                self._reconnect()
                self.init_tables()  # 重试初始化
    
    def _execute_query(self, sql, params=None):
        """执行查询并处理连接异常"""
        with self.connection.cursor() as cursor:
            try:
                cursor.execute(sql, params or ())
                return cursor
            except pymysql.err.OperationalError as e:
                if e.args[0] in (2006, 2013):  # 连接断开错误码
                    self._reconnect()
                    return self._execute_query(sql, params)  # 重试查询
                raise
    
    def add_account(self, platform, homepage_url):
        """新增对标账号，插入平台和主页链接"""
        with self.connection.cursor() as cursor:
            sql = """
                INSERT INTO benchmark_accounts (platform, homepage_url)
                VALUES (%s, %s)
            """
            cursor.execute(sql, (platform, homepage_url))
            self.connection.commit()
            return cursor.lastrowid
    
    def get_accounts(self, platform=None, nickname=None, min_followers=None, update_frequency=None, collect_date=None):
        # 强制刷新当前连接的事务视图
        self.connection.commit()
        """查询对标账号列表，支持多条件筛选"""
        sql = "SELECT * FROM benchmark_accounts WHERE 1=1"
        params = []
        
        if platform:
            sql += " AND platform = %s"
            params.append(platform)
        
        if nickname:
            sql += " AND nickname LIKE %s"
            params.append(f"%{nickname}%")
        
        if min_followers:
            sql += " AND followers_count >= %s"
            params.append(int(min_followers))
        
        if update_frequency:
            sql += " AND update_frequency = %s"
            params.append(update_frequency)
        
        if collect_date:
            sql += " AND collect_date = %s"
            params.append(collect_date)
        
        sql += " ORDER BY created_at DESC"
        
        cursor = self._execute_query(sql, params)
        return cursor.fetchall()
    
    def get_account(self, id):
        """查询单个对标账号，返回详细信息"""
        sql = "SELECT * FROM benchmark_accounts WHERE id = %s"
        cursor = self._execute_query(sql, (id,))
        return cursor.fetchone()
    
    def update_account(self, id, data):
        """更新对标账号信息，支持部分字段更新"""
        with self.connection.cursor() as cursor:
            fields = []
            params = []
            
            # 遍历传入的数据字典 
            # 比如data = {'platform': '抖音', 'homepage_url': 'https://www.douyin.com/user/123456'}
            for key, value in data.items():
                # 检查字段是否在允许更新的字段列表中
                # 允许更新的字段包括:
                # - platform: 平台类型
                # - homepage_url: 主页链接
                # - nickname: 昵称
                # - followers_count: 粉丝数
                # - likes_count: 获赞数
                # - account_id: 账号ID
                # - description: 简介
                # - works_count: 作品数
                # - update_frequency: 更新频率
                # - collect_date: 采集日期
                if key in ['platform', 'homepage_url', 'nickname', 'followers_count', 
                          'likes_count', 'account_id', 'description', 'works_count', 
                          'update_frequency', 'collect_date']:
                    # 构建SQL更新语句的字段部分
                    fields.append(f"{key} = %s")
                    # 将对应的值添加到参数列表
                    params.append(value)
            if fields:
                sql = f"UPDATE benchmark_accounts SET {', '.join(fields)} WHERE id = %s"
                params.append(id)
                cursor.execute(sql, params)
                self.connection.commit()
                return True
        return False    
    
    def delete_account(self, id):
        """删除对标账号及其关联内容"""
        with self.connection.cursor() as cursor:
            sql = "DELETE FROM benchmark_accounts WHERE id = %s"
            cursor.execute(sql, (id,))
            self.connection.commit()
            return True
    
    def get_account_contents(self, id):
        """获取指定账号的所有内容详情，按创建时间倒序"""
        # 强制刷新当前连接的事务视图
        self.connection.commit()
        # 查询指定账号的内容详情
        sql = "SELECT * FROM content_details WHERE benchmark_accounts_id = %s ORDER BY created_at DESC"
        cursor = self._execute_query(sql, (id,))
        results = cursor.fetchall()
        
        # 如果没有查询到数据,返回空列表
        if not results:
            return []
            
        return results
    
    def add_content(self, account_id, content_data):
        """新增内容详情，插入内容相关字段"""
        with self.connection.cursor() as cursor:
            sql = """
                INSERT INTO content_details (
                    account_id, content_url, title, content_text, likes_count,
                    comments_count, collects_count, shares_count, publish_time,
                    collect_date
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(sql, (
                account_id,
                content_data.get('content_url'),
                content_data.get('title'),
                content_data.get('content_text'),
                content_data.get('likes_count', 0),
                content_data.get('comments_count', 0),
                content_data.get('collects_count', 0),
                content_data.get('shares_count', 0),
                content_data.get('publish_time'),
                datetime.now().date()
            ))
            self.connection.commit()
            return cursor.lastrowid
    
    def add_contents(self, account_id, content_data_list): 
        """批量新增内容详情，插入内容相关字段
        Args:
            account_id (int): 账号ID
            content_data_list (List[Dict]): 内容数据列表，每个字典包含以下字段:
                {
                    'content_url': str,     # 内容链接，如 'https://example.com/video/123'
                    'title': str,           # 标题，如 '这是一个视频标题'
                    'content_text': str,    # 内容文本，如 '这是视频描述...'
                    'likes_count': int,     # 点赞数，如 1000
                    'comments_count': int,  # 评论数，如 100
                    'collects_count': int,  # 收藏数，如 50
                    'shares_count': int,    # 分享数，如 30
                    'publish_time': str,    # 发布时间，如 '2024-03-20 12:00:00'
                }
        Returns:
            int: 最后插入行的ID
        Example:
            content_list = [
                {
                    'content_url': 'https://douyin.com/video/123',
                    'title': '第一个视频',
                    'content_text': '视频描述...',
                    'likes_count': 1000,
                    'comments_count': 100,
                    'collects_count': 50,
                    'shares_count': 30,
                    'publish_time': '2024-03-20 12:00:00'
                }
            ]
            db.add_contents(1, content_list)
        """
        """批量新增内容详情，插入内容相关字段"""
        # 使用数据库连接创建游标对象
        with self.connection.cursor() as cursor:
            # 定义SQL插入语句，包含内容详情表的主要字段
            sql = """
                INSERT INTO content_details (
                    account_id, benchmark_accounts_id,content_url, title, description, content_text, likes_count,
                    comments_count, collects_count, shares_count, publish_time, collect_date
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            # 遍历内容数据列表，批量插入数据
            for content_data in content_data_list:
                # 执行SQL插入，使用get方法安全获取字典值，对于数值类型字段默认值为0
                cursor.execute(sql, (
                    account_id,                              # 关联的账号ID
                    content_data.get('benchmark_accounts_id'),  # 对标账号ID
                    content_data.get('content_url'),         # 内容链接
                    content_data.get('title'),               # 内容标题
                    content_data.get('description'),         # 内容简介
                    content_data.get('content_text'),        # 内容文本
                    content_data.get('likes_count', 0),      # 点赞数，默认0
                    content_data.get('comments_count', 0),   # 评论数，默认0
                    content_data.get('collects_count', 0),   # 收藏数，默认0
                    content_data.get('shares_count', 0),     # 分享数，默认0
                    content_data.get('publish_time'),        # 发布时间
                    datetime.now().date()                    # 当前采集日期
                ))
            # 提交事务，确保数据被保存
            self.connection.commit()
            # # 关闭事务
            # self.connection.close()
            # 返回最后插入行的ID
            return cursor.lastrowid

    # def update_content(self, id, content_data):
    #     """更新单个内容详情"""
    #     with self.connection.cursor() as cursor:
    #         sql = """
    #         UPDATE content_details 
    #         SET 
    #             description = %s,
    #             likes_count = %s,
    #             comments_count = %s,
    #             collects_count = %s,
    #             shares_count = %s,
    #             publish_time = %s 
    #         WHERE id = %s
    #         """
    #         # 执行SQL（自动转义特殊字符）
    #         cursor.execute(sql, (
    #                     content_data.get('description'),         # 描述
    #                     content_data.get('likes_count', 0),      # 点赞数，默认0
    #                     content_data.get('comments_count', 0),   # 评论数，默认0
    #                     content_data.get('collects_count', 0),   # 收藏数，默认0
    #                     content_data.get('shares_count', 0),     # 分享数，默认0
    #                     content_data.get('publish_time'),        # 发布时间
    #                     id,                                      # 内容ID
    #                 ))
    #         # 提交事务，确保数据被保存
    #         self.connection.commit()
    #         return True
    def update_content(self, id, content_data):
        """使用字典解构方式更新"""
        if not content_data:
            return False
            
        try:
            with self.connection.cursor() as cursor:
                # 过滤出有效字段
                valid_fields = {
                    k: v for k, v in content_data.items() 
                    if k in ['description', 'content_text', 'likes_count', 'comments_count', 
                            'viral_reason_analysis', 'collects_count', 'shares_count', 'publish_time']
                }
                
                if not valid_fields:
                    return False
                    
                # 构建SQL
                set_clause = ', '.join([f"{k} = %s" for k in valid_fields])
                sql = f"UPDATE content_details SET {set_clause} WHERE id = %s"
                
                # 执行
                cursor.execute(sql, (*valid_fields.values(), id))
                self.connection.commit()
                return True
                
        except Exception as e:
            self.connection.rollback()
            print(f"更新失败: {e}")
            return False    
    def get_content(self, content_id):
         # 强制刷新当前连接的事务视图
        self.connection.commit()
        """获取单个内容详情，返回详细信息"""
        sql = "SELECT * FROM content_details WHERE id = %s"
        cursor = self._execute_query(sql, (content_id,))
        return cursor.fetchone()
    
    def delete_content(self, id):
        """删除指定内容"""
        with self.connection.cursor() as cursor:
            sql = "DELETE FROM content_details WHERE id = %s"
            cursor.execute(sql, (id,))
            self.connection.commit()
            return True
    
    def batch_delete_content(self, ids):
        """批量删除指定内容"""
        if not ids:          # 防止空列表
            return False
        placeholders = ','.join(['%s'] * len(ids))   # MySQL 占位符
        sql = f"DELETE FROM content_details WHERE id IN ({placeholders})"

        with self.connection.cursor() as cursor:
            cursor.execute(sql, ids)   # 直接把 ids 作为参数，无需自己拼接
            self.connection.commit()
        return True



    def __del__(self):
        """归还连接到连接池"""
        if hasattr(self, 'connection') and self.connection:
            self.connection.close()