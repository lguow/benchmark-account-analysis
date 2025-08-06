# Host: localhost  (Version: 5.7.26)
# Date: 2025-08-06 18:35:44
# Generator: MySQL-Front 5.3  (Build 4.234)

/*!40101 SET NAMES utf8 */;

#
# Structure for table "benchmark_accounts"
#

DROP TABLE IF EXISTS `benchmark_accounts`;
CREATE TABLE `benchmark_accounts` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `platform` varchar(50) NOT NULL COMMENT '平台类型',
  `homepage_url` varchar(500) NOT NULL COMMENT '主页链接',
  `nickname` varchar(100) DEFAULT NULL COMMENT '昵称',
  `followers_count` int(11) DEFAULT '0' COMMENT '粉丝数',
  `likes_count` int(11) DEFAULT '0' COMMENT '获赞数',
  `account_id` varchar(100) DEFAULT NULL COMMENT '账号ID',
  `description` text COMMENT '简介',
  `works_count` int(11) DEFAULT '0' COMMENT '作品数',
  `update_frequency` varchar(50) DEFAULT NULL COMMENT '更新频率',
  `collect_date` date DEFAULT NULL COMMENT '采集日期',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='对标账号表';

#
# Data for table "benchmark_accounts"
#

INSERT INTO `benchmark_accounts` VALUES (8,'快手','43243',NULL,0,0,NULL,NULL,0,NULL,NULL,'2025-08-06 13:57:19','2025-08-06 13:57:19'),(12,'抖音','.action-card {\r\n  margin-bottom: 20px;\r\n}',NULL,0,0,NULL,NULL,0,NULL,NULL,'2025-08-06 14:52:55','2025-08-06 14:52:55'),(13,'抖音','https://www.douyin.com/user/MS4wLjABAAAADGo3C_j-YjZ_mdQFXDVyGpp8OzwZZEWhsi_N3C_8LShenhHkheIt2niTxrZqhsEe',NULL,0,0,NULL,NULL,0,NULL,NULL,'2025-08-06 17:01:28','2025-08-06 17:01:28');

#
# Structure for table "content_details"
#

DROP TABLE IF EXISTS `content_details`;
CREATE TABLE `content_details` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `account_id` int(11) NOT NULL COMMENT '账号ID',
  `content_url` varchar(500) DEFAULT NULL COMMENT '内容页链接',
  `title` varchar(200) DEFAULT NULL COMMENT '标题',
  `content_text` text COMMENT '文案',
  `likes_count` int(11) DEFAULT '0' COMMENT '点赞数',
  `comments_count` int(11) DEFAULT '0' COMMENT '评论数',
  `collects_count` int(11) DEFAULT '0' COMMENT '收藏数',
  `shares_count` int(11) DEFAULT '0' COMMENT '转发数',
  `publish_time` datetime DEFAULT NULL COMMENT '发布时间',
  `viral_reason_analysis` text COMMENT '爆款原因分析',
  `is_analysis` tinyint(1) DEFAULT '0' COMMENT '是否已AI分析',
  `collect_date` date DEFAULT NULL COMMENT '采集日期',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `account_id` (`account_id`),
  CONSTRAINT `content_details_ibfk_1` FOREIGN KEY (`account_id`) REFERENCES `benchmark_accounts` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='内容详情表';

#
# Data for table "content_details"
#

