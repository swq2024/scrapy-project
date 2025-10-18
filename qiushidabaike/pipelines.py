import pymongo

# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class QiushidabaikePipeline:
    def __init__(self):
        self.connection = pymongo.MongoClient('localhost', 27017) # 连接数据库
        self.db = self.connection.scrapy_db # 创建 scrapy_db 数据库
        self.collection = self.db.qiushidabaike_tb # 创建 qiushidabaike_tb 表


    def process_item(self, item, spider):
        if not self.connection or not item:
            return
        self.collection.insert_one(dict(item))

    def __del__(self):
        if self.connection:
            self.connection.close()

