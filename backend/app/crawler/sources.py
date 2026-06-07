import httpx
from bs4 import BeautifulSoup
from typing import List

from app.crawler.base import BaseCrawler
from app.schemas import AIAppCreate

PREDEFINED_APPS = [
    AIAppCreate(
        name="文心一言",
        description="百度推出的通用大语言模型，支持文本生成、对话、翻译、写作等",
        url="https://yiyan.baidu.com",
        category="通用对话",
        tags="对话,写作,翻译,代码,百度",
        logo_url="https://nlp-eb.cdn.bcebos.com/logo/favicon.ico",
        provider="百度",
        api_available=1,
        api_docs_url="https://cloud.baidu.com/doc/WENXINWORKSHOP/s/Fm2vrveyu",
    ),
    AIAppCreate(
        name="通义千问",
        description="阿里云推出的通用大语言模型，支持文本生成、代码、翻译、创意写作",
        url="https://tongyi.aliyun.com",
        category="通用对话",
        tags="对话,写作,代码,翻译,阿里",
        logo_url="https://img.alicdn.com/imgextra/i4/O1CN01ZbDkDh1d3Z9C9P6uS_!!6000000003686-2-tps-200-200.png",
        provider="阿里巴巴",
        api_available=1,
        api_docs_url="https://help.aliyun.com/zh/dashscope/",
    ),
    AIAppCreate(
        name="Kimi",
        description="月之暗面推出的长文本对话AI，支持超长上下文、文档分析",
        url="https://kimi.moonshot.cn",
        category="通用对话",
        tags="长文本,文档分析,对话",
        logo_url="https://statics.moonshot.cn/kimi-chat/favicon.ico",
        provider="月之暗面",
        api_available=1,
        api_docs_url="https://platform.moonshot.cn/docs",
    ),
    AIAppCreate(
        name="豆包",
        description="字节跳动推出的AI对话助手，支持文本生成、翻译、写作辅助",
        url="https://www.doubao.com",
        category="通用对话",
        tags="对话,写作,翻译,字节跳动",
        logo_url="https://lf-flow-web-cdn.doubao.com/obj/flow-doubao/doubao/web/logo.png",
        provider="字节跳动",
        api_available=0,
    ),
    AIAppCreate(
        name="讯飞星火",
        description="科大讯飞推出的认知大模型，支持文本生成、语音交互、代码生成",
        url="https://xinghuo.xfyun.cn",
        category="通用对话",
        tags="对话,语音,代码,讯飞",
        logo_url="https://xinghuo.xfyun.cn/static/img/favicon.ico",
        provider="科大讯飞",
        api_available=1,
        api_docs_url="https://www.xfyun.cn/doc/spark/Web.html",
    ),
    AIAppCreate(
        name="智谱清言",
        description="智谱AI推出的对话式AI助手，基于GLM模型，支持多轮对话",
        url="https://chatglm.cn",
        category="通用对话",
        tags="对话,GLM,智谱AI",
        logo_url="https://chatglm.cn/favicon.ico",
        provider="智谱AI",
        api_available=1,
        api_docs_url="https://open.bigmodel.cn/dev/api",
    ),
    AIAppCreate(
        name="腾讯混元",
        description="腾讯推出的通用大语言模型，支持对话、代码、翻译",
        url="https://hunyuan.tencent.com",
        category="通用对话",
        tags="对话,代码,翻译,腾讯",
        logo_url="https://hunyuan.tencent.com/favicon.ico",
        provider="腾讯",
        api_available=1,
        api_docs_url="https://cloud.tencent.com/product/hunyuan",
    ),
    AIAppCreate(
        name="天工AI",
        description="昆仑万维推出的AI搜索与对话助手",
        url="https://www.tiangong.cn",
        category="通用对话",
        tags="搜索,对话,昆仑万维",
        logo_url="https://www.tiangong.cn/favicon.ico",
        provider="昆仑万维",
        api_available=0,
    ),
    AIAppCreate(
        name="Gamma",
        description="AI驱动的PPT制作工具，快速生成精美演示文稿",
        url="https://gamma.app",
        category="PPT制作",
        tags="PPT,演示文稿,设计",
        logo_url="https://gamma.app/favicon.ico",
        provider="Gamma",
        api_available=1,
        api_docs_url="https://gamma.app/docs/api",
    ),
    AIAppCreate(
        name="Beautiful.ai",
        description="AI自动设计PPT的演示文稿工具，智能排版",
        url="https://www.beautiful.ai",
        category="PPT制作",
        tags="PPT,演示文稿,设计,排版",
        logo_url="https://www.beautiful.ai/favicon.ico",
        provider="Beautiful.ai",
        api_available=0,
    ),
    AIAppCreate(
        name="剪映",
        description="抖音推出的AI视频剪辑工具，支持AI文案生成、自动剪辑、数字人播报",
        url="https://www.capcut.cn",
        category="视频制作",
        tags="视频剪辑,短视频,数字人,抖音",
        logo_url="https://lf3-faceucdn-tos.pstatp.com/obj/faceu-images/icon/app_icon_capcut.png",
        provider="字节跳动",
        api_available=0,
    ),
    AIAppCreate(
        name="Runway",
        description="AI视频生成与编辑平台，支持文生视频、图生视频、视频编辑",
        url="https://runwayml.com",
        category="视频制作",
        tags="视频生成,AI视频,编辑",
        logo_url="https://runwayml.com/favicon.ico",
        provider="Runway",
        api_available=1,
        api_docs_url="https://docs.runwayml.com",
    ),
    AIAppCreate(
        name="可灵AI",
        description="快手推出的AI视频生成工具，文生视频、图生视频",
        url="https://kling.kuaishou.com",
        category="视频制作",
        tags="视频生成,文生视频,快手",
        logo_url="https://kling.kuaishou.com/favicon.ico",
        provider="快手",
        api_available=0,
    ),
    AIAppCreate(
        name="Pika",
        description="AI视频生成平台，输入文字即可生成高质量视频",
        url="https://pika.art",
        category="视频制作",
        tags="视频生成,文生视频,AI视频",
        logo_url="https://pika.art/favicon.ico",
        provider="Pika",
        api_available=0,
    ),
    AIAppCreate(
        name="讯飞智文",
        description="科大讯飞推出的AI文档写作平台，自动生成各类文档和方案",
        url="https://zw.xfyun.cn",
        category="文档写作",
        tags="文档,写作,方案,报告",
        logo_url="https://zw.xfyun.cn/favicon.ico",
        provider="科大讯飞",
        api_available=0,
    ),
    AIAppCreate(
        name="秘塔AI",
        description="AI搜索与知识管理平台，支持深度搜索、学术研究",
        url="https://metaso.cn",
        category="AI搜索",
        tags="搜索,知识管理,学术",
        logo_url="https://metaso.cn/favicon.ico",
        provider="秘塔科技",
        api_available=0,
    ),
    AIAppCreate(
        name="纳米搜索",
        description="360推出的AI搜索引擎，聚合多模型结果",
        url="https://www.n.cn",
        category="AI搜索",
        tags="搜索,聚合,360",
        logo_url="https://www.n.cn/favicon.ico",
        provider="360",
        api_available=0,
    ),
    AIAppCreate(
        name="WPS AI",
        description="金山办公推出的AI办公助手，集成在WPS中，支持文档生成、PPT制作、表格处理",
        url="https://ai.wps.cn",
        category="办公辅助",
        tags="文档,PPT,表格,办公,金山",
        logo_url="https://ai.wps.cn/favicon.ico",
        provider="金山办公",
        api_available=0,
    ),
    AIAppCreate(
        name="通义听悟",
        description="阿里云推出的AI音视频转写与分析工具，支持会议记录、视频摘要",
        url="https://tingwu.aliyun.com",
        category="音视频处理",
        tags="转写,会议记录,视频摘要,阿里",
        logo_url="https://img.alicdn.com/imgextra/i2/O1CN01HQ7N0o1FHGihT7QHU_!!6000000000458-2-tps-200-200.png",
        provider="阿里巴巴",
        api_available=1,
        api_docs_url="https://help.aliyun.com/product/2581160.html",
    ),
    AIAppCreate(
        name="Designer (Bing)",
        description="微软推出的AI设计工具，支持AI生成图像、设计模板",
        url="https://designer.microsoft.com",
        category="图像设计",
        tags="设计,图像生成,模板,微软",
        logo_url="https://designer.microsoft.com/favicon.ico",
        provider="微软",
        api_available=0,
    ),
    AIAppCreate(
        name="稿定设计",
        description="AI驱动的在线设计平台，支持智能抠图、AI生成设计",
        url="https://www.gaoding.com",
        category="图像设计",
        tags="设计,抠图,模板,在线设计",
        logo_url="https://www.gaoding.com/favicon.ico",
        provider="稿定科技",
        api_available=0,
    ),
    AIAppCreate(
        name="即梦",
        description="字节跳动推出的AI创意平台，支持AI生图、AI视频、AI音乐",
        url="https://jimeng.jianying.com",
        category="创意生成",
        tags="生图,视频生成,音乐,创意",
        logo_url="https://jimeng.jianying.com/favicon.ico",
        provider="字节跳动",
        api_available=0,
    ),
    AIAppCreate(
        name="DeepSeek",
        description="深度求索推出的通用大语言模型，推理能力强，支持代码、数学、对话",
        url="https://chat.deepseek.com",
        category="通用对话",
        tags="推理,代码,数学,对话",
        logo_url="https://chat.deepseek.com/favicon.ico",
        provider="深度求索",
        api_available=1,
        api_docs_url="https://platform.deepseek.com/docs",
    ),
    AIAppCreate(
        name="Suno",
        description="AI音乐生成平台，输入文字即可生成完整歌曲",
        url="https://suno.com",
        category="音乐生成",
        tags="音乐,歌曲生成,AI音乐",
        logo_url="https://suno.com/favicon.ico",
        provider="Suno",
        api_available=0,
    ),
    AIAppCreate(
        name="通义万相",
        description="阿里云推出的AI视觉创作平台，支持文生图、图生图、虚拟模特",
        url="https://tongyi.aliyun.com/wanxiang",
        category="图像设计",
        tags="文生图,设计,视觉,阿里",
        logo_url="https://img.alicdn.com/imgextra/i1/O1CN01nGFSH81xUH6Y7QTOS_!!6000000006451-2-tps-200-200.png",
        provider="阿里巴巴",
        api_available=1,
        api_docs_url="https://help.aliyun.com/zh/dashscope/",
    ),
    AIAppCreate(
        name="百度文库AI",
        description="百度文库集成AI能力，支持AI生成文档、PPT、方案等",
        url="https://wenku.baidu.com",
        category="文档写作",
        tags="文档,PPT,方案,百度",
        logo_url="https://wenku.baidu.com/favicon.ico",
        provider="百度",
        api_available=0,
    ),
]

CATEGORIES = [
    "通用对话",
    "PPT制作",
    "视频制作",
    "文档写作",
    "AI搜索",
    "办公辅助",
    "音视频处理",
    "图像设计",
    "创意生成",
    "音乐生成",
]


class PredefinedCrawler(BaseCrawler):
    async def crawl(self) -> List[AIAppCreate]:
        return PREDEFINED_APPS


class WebCrawler(BaseCrawler):
    async def crawl(self) -> List[AIAppCreate]:
        results = list(PREDEFINED_APPS)
        sources = [
            "https://www.topai.tools",
            "https://aitoolsdirectory.com",
        ]
        async with httpx.AsyncClient(timeout=15) as client:
            for url in sources:
                try:
                    resp = await client.get(url)
                    if resp.status_code == 200:
                        soup = BeautifulSoup(resp.text, "lxml")
                        for item in soup.select("a[href*='ai'], .tool-item, .app-card"):
                            name_el = item.select_one("h3, h4, .name")
                            desc_el = item.select_one("p, .desc")
                            if name_el:
                                results.append(AIAppCreate(
                                    name=name_el.get_text(strip=True)[:100],
                                    description=desc_el.get_text(strip=True)[:300] if desc_el else "",
                                    url=item.get("href", "") if item.name == "a" else "",
                                    category="通用",
                                ))
                except Exception:
                    pass
        return results
