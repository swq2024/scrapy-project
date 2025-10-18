import scrapy
import uuid
from qiushidabaike.items import QiushidabaikeItem

class QiushiSpider(scrapy.Spider):
    name = 'qiushidabaike'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36 Edg/141.0.0.0'
    }

    def start_requests(self):
        """生成初始请求
        定义爬虫起始URL列表，并为每个URL创建Request对象
        需要返回一个 yield 生成的迭代 Request 对象
        而其中的参数 callback=self.parse 就是要让它去回调我们的数据解析方法 parse
        """
        urls = [
            'https://qiushidabaike.com/text_1.html',
            'https://qiushidabaike.com/text_2.html',
        ]
        for url in urls:
            yield scrapy.Request(url=url, headers=self.headers, callback=self.parse)
    
    def parse(self, response):
        """
        解析函数：从响应中提取数据
        """
        # 提取页码部分，拼接到文件名中
        # page = response.url.split("/")[-1]
        # filename = 'qiushidabaike-%s' % page
        # 写入到文件中
        # with open(filename, 'wb') as f:
        #     f.write(response.body)
        # self.log('Saved file %s' % filename)
        
        main_left_div = response.xpath('//*[@id="j-main-list"]')
        main_list_dl = main_left_div.xpath('./dl')

        for main_dl in main_list_dl:
            qiushi_item = QiushidabaikeItem()
            qiushi_item['author'] = main_dl.xpath('./dt/p/a[1]/text()').get()
            qiushi_item['content'] = main_dl.xpath('./dd[1]//text()').getall()
            qiushi_item['_id'] = str(uuid.uuid4())
            yield qiushi_item
        
        # 获取到所有页面的数据方法1：follow()
        # 获取下一页的链接 倒数第二个 a 标签的 href 属性
        next_page = response.xpath('//*[@id="j-main-list"]/div[4]/div/div/a[last()-1]').attrib['href']
        # print('next_page: ', next_page) # next_page:  /text_2.html; next_page:  /text_3.html
        # 如果存在下一页，则继续发送请求
        if next_page is not None:
            yield response.follow(next_page, callback=self.parse)
        else:
            print('没有下一页了')
            return

        # 获取到所有页面的数据方法2：urljoin()
        # 获取下一页的链接 倒数第二个 a 标签的 href 属性
        # next_page = response.xpath('//*[@id="j-main-list"]/div[4]/div/div/a[last()-1]').attrib['href']
        # print('next_page: ', next_page) # next_page:  /text_2.html; next_page:  /text_3.html
        # 如果存在下一页，则继续发送请求
        # if next_page is not None:
        #     next_page = response.urljoin(next_page)
        #     yield scrapy.Request(next_page, callback=self.parse)
        # else:
        #     print('没有下一页了')
        #     return

