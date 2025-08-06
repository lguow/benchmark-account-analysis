#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据库初始化脚本，创建数据库及表结构，并插入测试数据
"""

import pymysql
import os
from dotenv import load_dotenv

load_dotenv()

def init_database():
    # 初始化数据库，创建数据库和表，插入测试数据
    try:
        # 连接MySQL服务器（不指定数据库）
        connection = pymysql.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            user=os.getenv('DB_USER', 'root'),
            password=os.getenv('DB_PASSWORD', ''),
            charset='utf8mb4'
        )
        
        with connection.cursor() as cursor:
            # 创建数据库
            db_name = os.getenv('DB_NAME', 'benchmark_analysis')
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
            print(f"✓ 数据库 {db_name} 创建成功")
            
            # 使用数据库
            cursor.execute(f"USE {db_name}")
            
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
            print("✓ 对标账号表创建成功")
            
            # 创建内容详情表
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS content_details (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    account_id INT NOT NULL COMMENT '账号ID',
                    content_url VARCHAR(500) COMMENT '内容页链接',
                    title VARCHAR(200) COMMENT '标题',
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
                    FOREIGN KEY (account_id) REFERENCES benchmark_accounts(id) ON DELETE CASCADE
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='内容详情表'
            """)
            print("✓ 内容详情表创建成功")
            
            # 插入测试数据
            cursor.execute("""
                INSERT INTO benchmark_accounts (platform, homepage_url, nickname, followers_count, likes_count, works_count, update_frequency, collect_date, description)
                VALUES 
                ('抖音', 'https://www.douyin.com/user/example1', '测试账号1', 10000, 5000, 50, '每日', CURDATE(), '这是一个测试账号'),
                ('快手', 'https://www.kuaishou.com/user/example2', '测试账号2', 20000, 8000, 100, '每周', CURDATE(), '这是另一个测试账号'),
                ('小红书', 'https://www.xiaohongshu.com/user/example3', '测试账号3', 15000, 6000, 75, '每日', CURDATE(), '小红书测试账号')
                ON DUPLICATE KEY UPDATE updated_at = CURRENT_TIMESTAMP
            """)
            print("✓ 测试数据插入成功")
            
            connection.commit()
            print("\n🎉 数据库初始化完成！")
            print(f"数据库名称：{db_name}")
            print("已创建的表：")
            print("- benchmark_accounts (对标账号表)")
            print("- content_details (内容详情表)")
            print("\n测试数据已插入，可以开始使用系统了！")
            
    except Exception as e:
        print(f"❌ 数据库初始化失败：{e}")
        print("\n请检查：")
        print("1. MySQL服务是否正在运行")
        print("2. 数据库连接配置是否正确")
        print("3. 用户权限是否足够")
    finally:
        if 'connection' in locals():
            connection.close()

if __name__ == "__main__":
    print("=" * 50)
    print("对标账号数据分析系统 - 数据库初始化")
    print("=" * 50)
    print()
    
    # 检查环境变量
    db_host = os.getenv('DB_HOST', 'localhost')
    db_user = os.getenv('DB_USER', 'root')
    db_name = os.getenv('DB_NAME', 'benchmark_analysis')
    
    print(f"数据库配置：")
    print(f"- 主机：{db_host}")
    print(f"- 用户：{db_user}")
    print(f"- 数据库：{db_name}")
    print()
    
    # 确认操作
    confirm = input("是否继续初始化数据库？(y/N): ")
    if confirm.lower() in ['y', 'yes']:
        init_database()
    else:
        print("操作已取消")